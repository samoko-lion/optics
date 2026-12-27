from pathlib import Path
from collections import Counter
import csv,hashlib,ast
import numpy as np
from gaiaxpy.xp_epoch_spectra import evaluate_aij,evaluate_design,load_epoch_spectra,load_calibration_libraries
P=Path('/tmp/gaia381')
Q=Path('/tmp/gaia378')
id=3944400490365194368
ep=Q/f'{id}-EPOCH_SPECTRUM_XP-ok.dat'; me=Q/f'{id}-MEAN_SPECTRUM_XP-ok.dat'
for x,sha in ((ep,'d081f1fe4dc69e9c9859f0e13f01a5424adbf9c32b4710f8c704c9751b679f8d'),(me,'a79b4f6932a32b8285bfd6785947bfbe8a456233712763242e49fb4fe591170e')):
 assert hashlib.sha256(x.read_bytes()).hexdigest()==sha
def arr(x):
 return [a.strip() for a in x.strip('()[]{}').split(',')] if x.strip('()[]{}') else []
with ep.open() as f:
 reader=csv.DictReader(f)
 kept=[r for r in reader if int(r['rp_ccd_proc_flags'])&0x3ff==0 and r['rp_ccd_info_flags']=='0' and r['rp_gate']=='4' and r['rp_flux']]
 assert len(kept)==71
 assert Counter(r['window_class'] for r in kept)=={'0':70,'1':1}
 path=P/'locked_epoch.csv'
 with path.open('w') as out:
  w=csv.DictWriter(out,fieldnames=reader.fieldnames);w.writeheader();w.writerows(kept)
raw={int(x['transit_id']):x for x in kept}
by=load_epoch_spectra(path)
print('loaded',[(k,len(v)) for k,v in by.items()],flush=True)
assert int(next(iter(by)))==id
cal=load_calibration_libraries(Path('/tmp/gaia380/xp.h5'))
print('calibration loaded',flush=True)
tab=evaluate_design(evaluate_aij(path,cal,full=True))
assert set(map(int,tab['transit_id']))==set(raw)
with me.open() as f: r=next(csv.DictReader(f))
beta=np.array(ast.literal_eval(r['rp_coefficients']),dtype=float)
serr=np.array(ast.literal_eval(r['rp_coefficient_errors']),dtype=float)
assert beta.shape==serr.shape==(55,) and (serr>0).all()
X=[];Y=[]; aih=[]
for _,o in tab.iterrows():
 t=int(o['transit_id'])
 _, ss=by.get_transit(t)
 z=next(z for z in ss if z.xp.name=='RP')
 A=o['rp_a_ij']; B=o['rp_design']
 if A is None or B is None:
  raise AssertionError(('missing calibration',t))
 a=np.asarray(A)@np.asarray(B)
 y,e,p=(np.asarray(x,dtype=float) for x in (z.flux,z.flux_error,z.pwl))
 rawmask=set(map(int,arr(raw[t]['rp_masked_samples'])))
 mask=~np.asarray(z.outlier_mask,dtype=bool)&np.isfinite(y)&np.isfinite(e)&np.isfinite(p)&(e>0)
 assert np.array_equal(np.asarray(z.outlier_mask,dtype=bool),[j in rawmask for j in range(60)])
 assert a.shape==(60,55) and np.isfinite(a[mask]).all()
 X.append(a[mask]/e[mask,None]);Y.append(y[mask]/e[mask])
 print(t,'n',int(mask.sum()),'matrix',a.shape) if len(X)<=2 else None
x=np.vstack(X);y=np.concatenate(Y);print('shapes',len(X),x.shape,y.shape)
assert len(X)==71 and x.shape==(4251,55)
coef,_,rank,sv=np.linalg.lstsq(x,y,rcond=None)
q,rq=np.linalg.qr(x,mode='reduced')
qcoef=np.linalg.solve(rq,q.T@y)
print('rank',rank,'condition',sv[0]/sv[-1],'QR agreement',np.max(abs(coef-qcoef)/serr))
v=x@(coef-beta); rfit=y-x@coef; rcat=y-x@beta
print('coeff abs max',max(abs(coef-beta)),'normalised RMS',np.sqrt(np.mean(((coef-beta)/serr)**2)),'normalised max',max(abs(coef-beta)/serr))
print('chi2 catalogue quoted',r['rp_chi_squared'],'stddev',r['rp_standard_deviation'],'catalogue via same design',rcat@rcat,'refit',rfit@rfit,'excess prediction per-sample sigma RMS',np.linalg.norm(v)/np.sqrt(len(y)))
print('catalogue-standardized first 46 RMS and last 9 RMS', *(np.sqrt(np.mean(z*z)) for z in np.split((coef-beta)/serr,[46])))
print('whitened catalogue penalty, Pythagorean delta and orthogonality',v@v,(rcat@rcat)-(rfit@rfit),rfit@v)
np.savez(P/'fit.npz',x=x,y=y,coef=coef,cat=beta,err=serr)

