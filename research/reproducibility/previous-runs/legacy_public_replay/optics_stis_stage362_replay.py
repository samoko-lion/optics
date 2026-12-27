import argparse, io, urllib.request as U
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import numpy as np
from scipy.signal import savgol_filter
M='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/'
C='https://hst-crds.stsci.edu/unchecked_get/references/hst/'
star=M+'o3tt46040_flt.fits'
lamps=[M+'o3tt46030_flt.fits',M+'o3tt47030_flt.fits']
ref=C+'h4s1351lo_pfl.fits'
rows=np.arange(513,516)
x=np.arange(1024)
band=(x>=640)&(x<935)
def fetch(url,s,n):
 e=s+n-1
 with U.urlopen(U.Request(url,headers={'Range':f'bytes={s}-{e}'}),timeout=16) as f:
  assert f.status==206 and f.headers['Content-Range'].startswith(f'bytes {s}-{e}/')
  b=f.read(n+1);assert len(b)==n
 return b
def header(u,o):
 b=fetch(u,o,17280); h={}
 assert b.startswith(b'XTENSION')
 for i in range(0,len(b),80):
  c=b[i:i+80].decode('ascii')
  if c.startswith('END     '):return h,o+2880*(i//2880+1)
  if c[8:10]=='= ':h[c[:8].strip()]=c[10:].split('/')[0].strip().strip("'").strip()
 raise RuntimeError('END')
def load(u,o,v,t):
 out={}
 cache=__import__('pathlib').Path('cache-'+u.split('/')[-1]+'-'+str(v)+'.npz');
 if cache.exists():return dict(np.load(cache))
 for name in ('SCI','ERR','DQ'):
  h,d=header(u,o)
  assert (h['EXTNAME'],int(h['EXTVER']),int(h['NAXIS1']),int(h['NAXIS2']))==(name,v,1024,1024)
  assert float(h['LTV1'])==float(h['LTV2'])==0
  if name=='SCI':
   if t is not None: assert float(h['EXPTIME'])==t
   print(u.split('/')[-1],v,'wcs',[h.get(k) for k in ('CRPIX1','CRVAL1','CD1_1')],flush=True)
  typ={-32:'>f4',16:'>i2'}[int(h['BITPIX'])]
  width=np.dtype(typ).itemsize
  if name!='ERR':
   b=fetch(u,d+width*1024*rows[0],width*1024*len(rows))
   out[name]=np.frombuffer(b,typ).reshape(len(rows),1024)
   print(name,v,sha256(b).hexdigest(),flush=True)
  o=d+((width*1024*1024+2879)//2880)*2880
 np.savez("cache-"+u.split("/")[-1]+"-"+str(v)+".npz",**out)
 return out
def loadset(args):
 with ThreadPoolExecutor(max_workers=2) as pool:return list(pool.map(lambda z:load(*z),args))
def smooth(y,good):
 if np.count_nonzero(good)<350:raise RuntimeError(('insufficient continuum support',np.count_nonzero(good)))
 return savgol_filter(np.interp(x,x[good],y[good]),101,2)
def high(y,good):
 v=np.polynomial.legendre.legvander(np.linspace(-1,1,1024),5)
 k=np.linalg.lstsq(v[good],y[good],rcond=None)[0]
 return y-v@k
def setup():
 s,a,b,p=loadset([(star,23040,1,550),*((u,20160,1,120) for u in lamps),(ref,5760,1,None)])
 refgood=(p['DQ']==0)&np.isfinite(p['SCI'])&(p['SCI']>0)
 good0=np.all((s['DQ']==0)&np.isfinite(s['SCI']),axis=0)
 for w in [s,a,b,p]:print('DQ TRAIN', np.unique(w['DQ'][:,band],return_counts=True),'goodcol',sum(np.all(w['DQ'][:,band]==0,axis=0)),flush=True)
 sci=s['SCI'].astype(float); y=sci.sum(axis=0); cont=smooth(y,good0)
 assert np.min(cont[band])>0
 rowwt=np.maximum(np.array([smooth(z,good0) for z in sci]),0)
 rowwt/=np.maximum(rowwt.sum(axis=0),1)
 allgood=good0.copy()
 ts=[]
 for d in (a,b):
  gd=(d['DQ']==0)&refgood&np.isfinite(d['SCI'])&(d['SCI']>0)
  allgood &= np.all(gd,axis=0)
  cal=d['SCI'].astype(float)/p['SCI']
  t=np.array([z/smooth(z,q)-1 for z,q in zip(cal,gd)])
  ts.append(np.sum(rowwt*t,axis=0))
 mb=band&np.logical_and.reduce([np.roll(allgood,d) for d in range(-4,5)])
 assert np.count_nonzero(mb)>=180, np.count_nonzero(mb)
 # Shared search grid, fixed before any held-out pixels.
 prep=[np.ones(1024)]
 for t in ts:
  clean=np.interp(x,x[allgood],t[allgood])
  best=(float('inf'),None)
  for shift in np.arange(-3,3.01,.1):
   dst=np.interp(x+shift,x,clean)
   for scale in np.arange(.5,1.501,.05):
    model=1+scale*dst
    if np.min(model[mb])<.5: continue
    er=high(y/(cont*model)-1,mb)
    score=np.mean(er[mb]**2)
    if score<best[0]:best=(score,(shift,scale,model))
  print('TRAIN fit', best[0], best[1][:2],'n=',mb.sum(),flush=True)
  prep.append(best[1][2])
 np.savez('frozen-train.npz',models=np.array(prep),den=cont,mask=mb,train=y)
 print('training frozen digest',sha256(open('frozen-train.npz','rb').read()).hexdigest())
def evaluate():
 z=np.load('frozen-train.npz'); a,b=loadset([(star,23040+10514880,2,550),(star,23040+2*10514880,3,550)])
 ys=[d['SCI'].astype(float).sum(axis=0) for d in (a,b)]
 q=z['mask']&np.logical_and.reduce([np.all((d['DQ']==0)&np.isfinite(d['SCI']),axis=0) for d in (a,b)])
 # Additional predeclared sensitivity to unflagged cosmic rays; threshold set by fixed ratio to training.
 clean=q.copy()
 for y in ys: clean &= abs((y-z['train'])/z['den'])<.35
 for mask in (q,clean):
  assert mask.sum()>=170, mask.sum()
  out=[]
  for model in z['models']:
   ab=[high(y/(z['den']*model)-1,mask) for y in ys]
   out.append(ab)
  print('n=',mask.sum(),'all score (unadjusted, June18, June25):',[float(np.mean((u*v)[mask])) for u,v in out])
  print('block scores for 640:740,740:840,840:935:',
        [[float(np.mean((u*v)[mask&(x>=j)&(x<k)])) for u,v in out] for j,k in ((640,740),(740,840),(840,935))])
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('phase',choices=['train','score']);(setup if p.parse_args().phase=='train' else evaluate)()
