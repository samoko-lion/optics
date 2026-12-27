import numpy as np
from astropy.io import fits
from scipy.optimize import curve_fit
l=np.array([1.6008749049157425,1.6163469414743499])
for g,k,shift,sigma in [('c',85,-.00704005,.00444640),('r',86,.00281250,.00496303)]:
 with fits.open(g+'.fits') as h:
  arrays=[h[a,k].data for a in ('SCI','ERR','DQ','WAVELENGTH')]
  v,e,dq,w=arrays if g=='c' else [v.T for v in arrays]
 x=np.arange(v.shape[0],dtype=float); mu=shift+l
 base=(w>=1.565875)&(w<=1.651347)&np.isfinite(v)&np.isfinite(e)&(e>0)&(dq==0)
 print(g,'profile pass bins',base.sum(axis=1),'median local slope nm/pix',1e3*np.nanmedian(np.diff(w,axis=1)))
 for shrink in (0,.004):
  out=np.full((len(x),4),np.nan); sig=out.copy()
  for j in range(len(x)):
   m=base[j]&(w[j]>=1.565875+shrink)&(w[j]<=1.651347-shrink)
   wj=w[j,m]; a=np.column_stack([np.ones(m.sum()),(wj-1.61)/.04,*[np.exp(-.5*((wj-q)/sigma)**2) for q in mu]])
   if len(a)<8:continue
   a=a/e[j,m,None]; y=v[j,m]/e[j,m]
   b,_,rank,_=np.linalg.lstsq(a,y,rcond=None)
   if rank!=4:continue
   out[j]=b; sig[j]=np.sqrt(np.diag(np.linalg.inv(a.T@a)))
  c0=x[np.nanargmax(out[:,0])]
  for radius in (4,5,6):
   m=(abs(x-c0)<=radius)&np.isfinite(out[:,0])
   cent=(x[m]@out[m][:,[0,2,3]])/out[m][:,[0,2,3]].sum(axis=0)
   rel=cent[1:]-cent[0]
   scale=out[m][:,[0,2,3]].sum(axis=0)
   print('shrink',shrink,'radius',radius,'c0',c0,'n',sum(m),'cent',cent,'offset4959/5007',rel,'sum',scale)
 if g=='c':print('C serialized extensions available')
