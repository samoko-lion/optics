from pathlib import Path
import numpy as np
from scipy.signal import savgol_filter
from math import prod
import json,hashlib
from fractions import Fraction

def fits(p):
 b=p.read_bytes(); off=0; out={}
 while off<len(b):
  d={}
  for i in range(off,len(b)-79,80):
   c=b[i:i+80].decode('ascii','strict'); k=c[:8].strip()
   if k=='END':break
   if c[8:10]=='= ':d[k]=c[10:].split(' / ',1)[0].strip().strip("'").strip()
  else: raise ValueError('unterminated header')
  n=int(d['NAXIS']); typ={8:'u1',16:'>i2',32:'>i4',-32:'>f4',-64:'>f8'}[int(d['BITPIX'])]
  shape=tuple(int(d[f'NAXIS{k}']) for k in range(n,0,-1))
  s=(i//2880+1)*2880
  if not n: out[('PRIMARY',0)]=(d,None);off=s;continue
  a=np.frombuffer(b,dtype=typ,count=prod(shape),offset=s).reshape(shape)
  out[(d['EXTNAME'],int(d.get('EXTVER',1)))]=(d,a.astype(float)*float(d.get('BSCALE',1))+float(d.get('BZERO',0)))
  off=s+((a.nbytes+2879)//2880)*2880
 assert off==len(b),p
 print(p.name,len(b),hashlib.sha256(b).hexdigest(),flush=True)
 return out

def cut(obj,j,kind,ref=False):
 h0=obj['PRIMARY',0][0]
 h,a=obj[kind,j]
 assert a.shape in ((512,1024),(1024,1024))
 # CalSTIS can store WCS geometry in the SCI header only. Assert the SCI mapping and apply to paired DQ.
 q=obj['SCI',j][0]
 off=-int(float(q['LTV2']))
 assert float(q['LTV1'])==0 and all(float(q.get(k,1))==1 for k in ('LTM1_1','LTM2_2'))
 assert off==(256 if a.shape[0]==512 else 0)
 if not ref:
  assert h0['OPT_ELEM']=='G750L' and h0['CENWAVE']=='7751' and h0['CCDGAIN']=='4'
  assert h0['PFLTFILE'].endswith('x6417096o_pfl.fits') and h0['LFLTFILE'].endswith('pcc2026ko_lfl.fits')
  assert abs(float(q['EXPTIME'])-(218.1 if off else 25))<.001
 return a[382-off:642-off,680:920]

def norm(a,m):
 out=np.full_like(a,np.nan)
 for ii,row in enumerate(a):
  g=m[ii]
  if sum(g)<180:continue
  cont=savgol_filter(np.interp(np.arange(row.size),np.flatnonzero(g),row[g]),101,2,mode='interp')
  ok=g&(cont>0)
  out[ii,ok]=row[ok]/cont[ok]-1
 return out

def main():
 refs=[fits(Path(q+'.fits')) for q in ('x6417096o_pfl','pcc2026ko_lfl')]
 rg=np.ones((260,240),bool); div=np.ones((260,240))
 for ref in refs:
  x=cut(ref,1,'SCI',True); g=(cut(ref,1,'DQ',True)==0)&np.isfinite(x)&(x>0)
  rg &= g;div*=np.where(g,x,1)
 lamps=[]
 for root in ('odqf11050','odqf11070'):
  obj=fits(Path('../optics366',root+'_flt.full')); n=[]
  assert obj['PRIMARY',0][0]['FLATCORR']=='OMIT'
  for j in (1,2):
   a=cut(obj,j,'SCI')/div; d=cut(obj,j,'DQ')
   n.append(norm(a,rg&(d==0)&np.isfinite(a)&(a>0)))
  lamps.append((n[0]+n[1])/2)
 plan=[('11tsq','11tuq','11tvq','11twq'),('11ufq','11ugq','11uhq','11uiq')]
 xx=np.arange(70,170); V=np.polynomial.legendre.legvander((xx-119.5)/49.5,5)
 def proj(y,ok):
  v=V[ok];return y-v@np.linalg.lstsq(v,y,rcond=None)[0]
 shifts=np.arange(-10,6)/10
 scales=np.arange(20,31)/25
 banks=[]
 for y in lamps:
  z=[]
  for shift in shifts:
   d=xx+shift;j=np.floor(d).astype(int);u=d-j
   z.append(y[:,j]*(1-u)+y[:,j+1]*u)
  banks.append(np.array(z))
 safe=np.logical_and.reduce([np.isfinite(b).all(axis=0)&(np.abs(b)<.5).all(axis=0) for b in banks])
 verdict={}
 for orbit,roots in enumerate(plan,2):
  images=[]; mask=safe.copy()
  for root in roots:
   obj=fits(Path('odqf'+root+'.fits'));assert obj['PRIMARY',0][0]['FLATCORR']=='COMPLETE'
   a=cut(obj,1,'SCI'); dq=cut(obj,1,'DQ'); b=norm(a,(dq==0)&np.isfinite(a)&(a>0))[:,xx]
   mask &= np.isfinite(b)
   images.append(b)
  rows=mask.sum(axis=0); ok=rows>=180
  print('support',orbit,int(ok.sum()),np.quantile(rows,[0,.25,.5,.75,1]),flush=True)
  if ok.sum()<80:
   verdict[orbit]={'status':'ABSTAIN','cols':int(ok.sum())};continue
  den=rows[ok]; fits_=[]
  for B in banks:
   scores=[]
   for j,shift in enumerate(shifts):
    for scale in scales:
     q=np.where(mask,1+scale*B[j],1)
     corr=np.where(mask[None,:,:],(1+np.array(images))/q-1,0).sum(axis=1)[:,ok]/den
     residual=proj(corr.mean(axis=0),ok)
     scores.append((float(np.mean(residual**2)),abs(shift),abs(scale-1),float(shift),float(scale)))
   fits_.append(min(scores))
  verdict[orbit]={'status':'FROZEN','cols':int(ok.sum()),'plans':fits_}
  np.savez_compressed('freeze-'+str(orbit)+'.npz',mask=mask,banks=np.array(banks),shifts=shifts,score=ok,plans=np.array(fits_))
 Path('verdict.json').write_text(json.dumps(verdict,indent=2))
 print(json.dumps(verdict))
if __name__=='__main__':main()

