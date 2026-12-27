import numpy as np
from pathlib import Path
from scipy.special import ndtr
from scipy.optimize import minimize_scalar, lsq_linear
from astropy.io import fits
base=Path('/tmp/slitless388'); sky=np.load('/tmp/slitless389/train_sky.npy').mean(axis=0); trained=np.load('/tmp/slitless389/train.npy')
order=np.arange(5)
def native(g,i,width):
 key=g+('' if i==0 else '2'); z=np.load(base/(key+'jac.npz'))
 p=z['p']-z['xy_start']+1; J=z['A']; vsky=J[:,:2]@np.linalg.inv(z['B']); vlam=J[:,2]/1000
 f=(Path('/tmp/slitless387')/(g+'.fits')) if i==0 else base/(key+'.fits')
 with fits.open(f) as h:
  k=next(e.header['EXTVER'] for e in h if e.name=='SCI' and e.header.get('SOURCEID')==624)
  v,e,dq,w=[h[a,k].data for a in ('SCI','ERR','DQ','WAVELENGTH')]
  eff=h[0].header['EFFEXPTM']
 y,x=np.indices(v.shape,dtype=float); idx=0 if g=='c' else 1
 m=(dq==0)&np.isfinite(v)&np.isfinite(e)&(e>0)&(w>=1.565875)&(w<=1.651347)
 m&=(abs((y if idx==0 else x)-p[1-idx])<=6)
 V=v[m]/e[m]; X=x[m];Y=y[m];E=e[m]
 ctr=p+vsky@sky
 widths=np.full(2,width);widths[idx]=abs(J[idx,2])*trained[2+idx]
 def T(dt):
  p0=ctr+dt
  P=np.vstack([p0,p0+vlam*(-15.47203656)])
  def g(u,a,s):return ndtr((u[:,None]+.5-a)/s)-ndtr((u[:,None]-.5-a)/s)
  return g(X,P[:,0],widths[0])*g(Y,P[:,1],widths[1])/E[:,None]
 t=T(np.zeros(2)); nuisance=np.column_stack((np.ones(len(E))/E,(X-p[0])/E,(Y-p[1])/E,t))
 fit=lsq_linear(nuisance,V,bounds=([-np.inf]*3+[0]*2,[np.inf]*5),tol=1e-12)
 assert fit.success; amp=fit.x[-2:];qx=np.linalg.qr(nuisance)[0]
 def deriv(d):
  return ((T(d)-T(-d))/(2*np.linalg.norm(d)))@amp
 dx=np.column_stack([deriv(d) for d in np.eye(2)*.002]); dx-=qx@(qx.T@dx)
 ds=np.column_stack([deriv(d) for d in np.eye(2)*.001]);ds-=qx@(qx.T@ds)
 assert np.allclose(ds,dx,rtol=.0001,atol=.00001)
 L=np.zeros((2,5));L[:,0]=vlam;L[:,1:3]=vsky;L[:,3+idx]=vlam
 Qc=dx.T@dx
 along=Qc[idx,idx]-Qc[idx,1-idx]**2/Qc[1-idx,1-idx]
 F=L.T@Qc@L; H=np.outer(L[idx],L[idx])*along
 print('STAMP',g,i+1,width,'N',len(E),'amp',amp,'RMS',np.linalg.norm(fit.fun)/np.sqrt(len(E)),'centroid Fisher',Qc.tolist(),'eff',eff)
 return F,H,eff
def var(w,F,s,z,infl):
 I=(w*F[0]+(1-w)*F[1])/infl**2
 if s>0:I[1,1]+=1/s**2;I[2,2]+=1/s**2
 if z>0:I[3,3]+=1/z**2;I[4,4]+=1/z**2
 k=[0,1,2] if z==0 else list(range(5)); I=I[np.ix_(k,k)]
 return np.linalg.solve(I,np.eye(len(k))[:,0])[0]
def values(F,s,z,infl):
 a,b,c=[var(w,F,s,z,infl) for w in (1,0,.5)]
 u=minimize_scalar(lambda w:var(w,F,s,z,infl),bounds=(0,1),method='bounded',options={'xatol':1e-11})
 grid=min(var(w,F,s,z,infl) for w in np.linspace(0,1,11))
 opt=min([(a,1),(b,0),(u.fun,u.x)])
 assert opt[0]<=grid+1e-9
 return np.sqrt([a,b,c,opt[0]]),1-c/min(a,b),1-opt[0]/min(a,b),opt[1]
all_grid=[]
for width in (1.,1.5,2.5):
 obs=[[native(g,i,width) for i in (0,1)] for g in 'cr']
 eff=np.array([[x[2] for x in obs_i] for obs_i in obs])
 assert np.max(eff)-np.min(eff)<1e-3,eff
 F,H=[np.array([np.mean([x[j] for x in obs_i],axis=0) for obs_i in obs]) for j in (0,1)]
 for name,M in [('2D',F),('along',H)]:
  for infl in [1,3]:
   rows=[]
   for s in [.001,.01,.03,.10,.15,.3]:
    for z in [0,.25,1,2]:
     v,h,b,w=values(M,s,z,infl)
     rows.append((s,z,h,b,w))
     if (s,z) in [(.001,.25),(.01,.25),(.03,.25),(.10,1),(.15,1),(.30,2)]:
      print('CASE',width,name,infl,s,z,'sigmas',v,'gains',h,b,'wC',w)
     if name=='2D' and .03<=s<=.15 and .25<=z<=1:
      all_grid.append((h,b,width,infl,s,z,w))
   print('grid min max',width,name,infl,min(x[2] for x in rows),max(x[2] for x in rows))
 print('F eig half',np.linalg.eigvalsh((F[0]+F[1])/2), 'geometry identifiable ranks without zero points: C/R/mix',*[np.linalg.matrix_rank(M[:3,:3],tol=1e-6) for M in (F[0],F[1],(F[0]+F[1])/2)])
print('robust grid half',min(all_grid),max(all_grid), 'optimized worst',min(all_grid,key=lambda u:u[1]))
