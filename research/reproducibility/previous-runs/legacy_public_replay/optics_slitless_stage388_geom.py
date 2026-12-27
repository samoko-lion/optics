import sys,numpy as np
from astropy.io import fits
from stdatamodels.jwst import datamodels
key=sys.argv[1]; k=85 if key=='c' else 86
f='/tmp/slitless387/'+key+'.fits'; lam=1.61634694147435
with datamodels.open(f) as m, fits.open(f) as h:
 s=next(x for x in m.slits if x.source_id==624); w=s.meta.wcs
 trans=w.get_transform('grism_detector','detector')
 sky=w.get_transform('detector','world'); x,y=s.source_xpos,s.source_ypos
 def disp(x,y,z):
  return np.asarray(trans.inverse(x,y,z,1),dtype=float)[:2]
 p=disp(x,y,lam); print(key,'origin',x,y,'trace at line',p,flush=True)
 chk=trans(*p,x,y,1); print('roundtrip',chk, 'delta_nm',(chk[2]-lam)*1000,flush=True)
 def J(step):
  e=np.eye(3)*step
  q=np.array([x,y,lam])
  return np.array([(disp(*(q+d))-disp(*(q-d)))/(2*u) for d,u in zip(e,step)]).T
 a=J(np.array([.05,.05,.0001])); b=J(np.array([.025,.025,.00005]))
 print('J_XY_lambda',a,'half difference max',abs(a-b).max(),flush=True)
 sl=h['WAVELENGTH',k].data
 iy,ix=np.indices(sl.shape); valid=np.isfinite(sl) & (ix%9==0) & (iy%6==0)
 pos=np.array([ix[valid],iy[valid]],float)
 for off in [0,1]:
  pred=np.asarray(w(pos[0],pos[1])[2]); det=pos+np.array([[s.xstart-off],[s.ystart-off]])
  test=np.asarray([trans(xx,yy,x,y,1)[2] for xx,yy in det.T])
  print('offset',off,'world-vs-plane max nm',1e3*np.max(abs(pred-sl[valid])),'direct-transform-vs-plane max nm',1e3*np.max(abs(test-sl[valid])),flush=True)
 def ang(u,v):
  A,B,*_=sky(u,v,lam,1); 
  return np.array([(A-np.asarray(s.source_ra))*np.cos(np.deg2rad(s.source_dec))*3600,(B-s.source_dec)*3600])
 hstep=.05
 bsky=np.column_stack([(ang(x+hstep,y)-ang(x-hstep,y))/(2*hstep),(ang(x,y+hstep)-ang(x,y-hstep))/(2*hstep)])
 print('Jsky',bsky,'origin',ang(x,y),flush=True)
 np.savez(key+'jac.npz',A=a,B=bsky,p=p,x=x,y=y,xy_start=[s.xstart,s.ystart],roundtrip=float(chk[2]-lam))
