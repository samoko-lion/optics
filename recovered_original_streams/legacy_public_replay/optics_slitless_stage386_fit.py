from pathlib import Path
import hashlib
import numpy as np
from scipy.special import ndtr
from scipy.optimize import differential_evolution, nnls
from astropy.io import fits
roots=Path('/tmp/slitless385')
lines=np.array([1.6008749049157425,1.6163469414743499])
obs=[]
for name,sha in [('c','f4008f918b36ce353a4db3c5222a7d9dbb8b0da15f4805088cd733c137ae789e'),('r','b2f5eae29465bb07560676529593ca76f68c607485273d8802bf8bcd755b77bc')]:
 p=roots/(name+'.fits')
 assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
 with fits.open(p) as h:
  for ext in h[1:4]:
   d=ext.data; m=d['SOURCE_ID']==624; assert m.sum()==1
   t=d[m][0]; w=t['WAVELENGTH'].astype(float); j=np.flatnonzero(np.isfinite(w))
   xx=j[np.argsort(w[j])]; ww=w[xx]; assert np.all(np.diff(ww)>0)
   mid=(ww[:-1]+ww[1:])/2; edge=np.r_[ww[0]-(mid[0]-ww[0]),mid,ww[-1]+(ww[-1]-mid[-1])]
   f=t['FLUX'][xx];err=t['FLUX_ERROR'][xx];ok=(t['DQ'][xx]==0)&np.isfinite(f)&np.isfinite(err)&(err>0)&(ww>=1.565875)&(ww<=1.651347)
   l=edge[:-1][ok];r=edge[1:][ok];e=err[ok]; y=f[ok]/e
   q=np.linalg.qr(np.column_stack([np.ones(sum(ok)),(ww[ok]-1.61)/.04])/e[:,None])[0]
   obs.append((l,r,e,q,y-q@(q.T@y)))
print('counts',list(map(lambda t:len(t[-1]),obs)))
ratio=np.array([1.,2.98])
def loss(x, sep, free, details=False, mask=range(6)):
 if sep: c,r,wc,wr=x
 else: c,wc,wr=x;r=c
 lev=[]; amps=[]
 for i in mask:
  l,h,e,q,y=obs[i];mu=lines+(c if i<3 else r);s=wc if i<3 else wr
  g=(ndtr((h[:,None]-mu)/s)-ndtr((l[:,None]-mu)/s))/(h-l)[:,None]/e[:,None]
  g-=q@(q.T@g)
  if free: b,f=nnls(g,y); lev.append(f*f);amps.append(b.tolist())
  else:
   v=g@ratio; b=max(0.,(v@y)/(v@v)); rr=y-v*b; lev.append(rr@rr);amps.append((b*ratio).tolist())
 return (sum(lev),lev,amps) if details else sum(lev)
def run(sep,free,mask=range(6),seed=0):
 res=differential_evolution(lambda x:loss(x,sep,free,mask=mask),[(-.018,.018)]*(1+sep)+[(.0015,.014)]*2,seed=seed,tol=1e-9)
 assert res.success,res.message
 print('result',sep,free,tuple(mask),res.x,loss(res.x,sep,free,True,mask))
 return res
for free in [False,True]:
 for sep in [False,True]:
  a=run(sep,free);b=run(sep,free,seed=13)
  assert abs(a.fun-b.fun)<1e-3
for j in range(3):
 run(True,False,mask=[i for i in range(6) if i not in (j,j+3)])
