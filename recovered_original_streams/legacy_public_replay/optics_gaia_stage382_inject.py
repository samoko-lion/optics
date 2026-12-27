from pathlib import Path
import hashlib
import numpy as np
from gaiaxpy.xp_epoch_spectra import evaluate_aij,evaluate_design,load_epoch_spectra,load_calibration_libraries
p=Path('/tmp/gaia380')
def check(f, h):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
path=p/'locked_epoch.csv'
check(path,'5cb3ccee55f96b3ba38c925c9caf47962092f265baa3cc826302882012232e81')
check(p/'fit.npz','7c550847c6f6ab87a8bba695e40ffb143a3bee66cba6b6c3687414e5d3481a17')
f=p/'deps/gaiaxpy/config/dispersion/TabulatedDispersionFunction-DR4-v461zv198u.csv'
check(f,'fc89df8651e81e9d0bf7d0fa4a09bc2fc780385529f8367c95204281278a00ac')
wl,b,r=np.genfromtxt(f,delimiter=',',skip_header=2).T
good=np.isfinite(r); u0=np.interp(656.28,wl[good],r[good]); print('center',u0)
ws=[.35,.70,1.40]
by=load_epoch_spectra(path)
tab=evaluate_design(evaluate_aij(path,load_calibration_libraries(p/'xp.h5'),full=True))
X=[];V=[]
for _,z in tab.iterrows():
    s=next(s for s in by.get_transit(int(z['transit_id']))[1] if s.xp.name=='RP')
    m=(~s.outlier_mask)&np.isfinite(s.flux)&np.isfinite(s.pwl)&np.isfinite(s.flux_error)&(s.flux_error>0)
    a=z['rp_a_ij']; b=z['rp_design']; u=np.asarray(z['rp_pwl_neighbour'])-u0
    aw=a[m,:]/s.flux_error[m,None]
    assert np.isfinite(aw).all() and np.isfinite(u).all() and u.ndim==1
    X.append((a@b)[m]/s.flux_error[m,None])
    h=[np.ones_like(u),u/30]
    for w in ws:
        g=np.exp(-.5*(u/w)**2);h.extend([g,g*u/w**2])
    V.append(aw@np.column_stack(h))
x=np.vstack(X);v=np.vstack(V)
assert x.shape==(3573,55) and np.allclose(x,np.load(p/'fit.npz')['x'],rtol=1e-12,atol=1e-13)
q,R=np.linalg.qr(x,mode='reduced')
E=np.eye(55)[:,:14]
q14=q@np.linalg.qr(np.linalg.solve(R.T,E),mode='reduced')[0]
u,s,vt=np.linalg.svd(x,full_matrices=False)
a14=(E.T@vt.T/s)@u.T
qalt=np.linalg.qr(a14.T,mode='reduced')[0]
assert np.linalg.norm(q14-qalt@(qalt.T@q14))<1e-10
def res(t,N):
    h,d,k=np.linalg.svd(N,full_matrices=False)
    assert d[-1]/d[0]>1e-10, d
    return t-h@(h.T@t)
def infos(t,N):
    r=res(t,N); i=r@r; vals=[]
    for Q in [q,q14]:
        qr=Q.T@r; r_comp=res(qr,Q.T@N)
        val=r_comp@r_comp
        miss=np.linalg.norm(r-Q@qr)**2+np.linalg.norm(qr-r_comp)**2
        assert abs(i-val-miss)<=1e-10*i and val<=i*(1+1e-10)
        vals.append(val)
    return i,*vals
control=infos(x[:,7],x[:,[0,1,5]])
print('control',control)
assert abs(control[1]/control[0]-1)<1e-12
for j,w in enumerate(ws):
    a,b,c=infos(v[:,2+2*j],v[:,[0,1,3+2*j]])
    print('sigma',w,'information',a,b,c,'loss55',1-b/a,'loss14',1-c/a)
