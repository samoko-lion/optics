from pathlib import Path
import numpy as np
from astropy.io import fits
L=np.array([1.6008749049157425,1.6163469414743499]); shifts=[-.00704005,.00281250]; sigmas=[.00444640,.00496303]
for d in ['', '2']:
 J=[]; D=[]
 for g,shift,sigma,ax in zip('cr',shifts,sigmas,[1,0]):
  z=np.load(g+d+'jac.npz');p=z['p']-z['xy_start']+1
  key=Path(g+'2.fits') if d else Path('/tmp/slitless387')/(g+'.fits')
  with fits.open(key) as h:
   k=next(e.header['EXTVER'] for e in h if e.name=='SCI' and e.header.get('SOURCEID')==624)
   arrays=[h[a,k].data for a in ['SCI','ERR','DQ','WAVELENGTH']]
  v,e,dq,w=arrays if g=='c' else [a.T for a in arrays]
  x=np.arange(len(v),dtype=float)
  rates=[]
  for shrink in [0.,.004]:
   coef=np.full((len(x),4),np.nan)
   for j in range(len(x)):
    m=(w[j]>=1.565875+shrink)&(w[j]<=1.651347-shrink)&np.isfinite(v[j])&np.isfinite(e[j])&(e[j]>0)&(dq[j]==0)
    if sum(m)<8:continue
    ww=w[j,m]; design=np.column_stack([np.ones(len(ww)),(ww-1.61)/.04,*[np.exp(-.5*((ww-q-shift)/sigma)**2) for q in L]])
    b,_,rank,_=np.linalg.lstsq(design/e[j,m,None],v[j,m]/e[j,m],rcond=None)
    if rank==4:coef[j]=b
   for radius in [4,5,6]:
    m=(abs(x-p[ax])<=radius)&np.isfinite(coef[:,3]);y=coef[m,3]
    assert y.sum()>0 and m.sum()>=6
    rates.append(x[m]@y/y.sum()-p[ax])
  print('dither',d or '1','grism',g,'trace in stamp',p,'cross offsets',rates)
  D.append(rates)
  J.append(np.column_stack((z['A'][:,:2]@np.linalg.inv(z['B']),z['A'][:,2])))
 A=np.stack([J[0][1,:2],J[1][0,:2]]); Y=np.linalg.solve(A,np.array(D))
 pred=np.stack([J[0][0,:2]@Y/J[0][0,2],J[1][1,:2]@Y/J[1][1,2]])*1000
 print('dither',d or '1','inferred sky displacement arcsec',Y.min(axis=1),Y.max(axis=1),'along predicted nm',pred.min(axis=1),pred.max(axis=1),'central',pred[:,1], 'cross matrix cond',np.linalg.cond(A))
