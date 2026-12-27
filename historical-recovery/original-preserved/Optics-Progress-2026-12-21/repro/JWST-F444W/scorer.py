import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, binary_dilation
from scipy.optimize import least_squares
import warnings
warnings.filterwarnings('ignore',message='All-NaN slice')
Y,X=np.mgrid[-46:47,-46:47]; R=np.hypot(X-.2,Y-.6)
def read(f, sl=slice(None)):
    with fits.open(f) as h:
        s=h['SCI'].header
        assert (s['CRPIX1'],s['CRPIX2'])==(150.2,174.6)
        sec=(sl,slice(127,220),slice(103,196))
        a=h['SCI'].data[sec].astype(float); e=h['ERR'].data[sec]; q=h['DQ'].data[sec]
        good=np.isfinite(a)&np.isfinite(e)&(e>0)&((q&3)==0)
        a[~good]=np.nan
        return np.nanmedian(a,axis=0), (h[0].header['XOFFSET'],h[0].header['YOFFSET']), WCS(s,naxis=2)
def safe(a,n=3):return ~binary_dilation(~np.isfinite(a),iterations=n)
def warp(a,dx,dy,order):
    ys,xs=np.indices(a.shape,dtype=float)
    return map_coordinates(np.nan_to_num(a),[ys-dy,xs-dx],order=order,prefilter=order>1)
def fit(t,a,region,order):
    mask=region&safe(t)&safe(a)
    den=np.sqrt(np.mean(t[mask]**2))
    def resid(p):return ((warp(a,p[0],p[1],order)[mask]*p[2]+p[3])-t[mask])/den
    opt=least_squares(resid,[0,0,1,0],bounds=([-2,-2,.01,-np.inf],[2,2,100,np.inf]),max_nfev=60,ftol=1e-8)
    p=opt.x
    return p,warp(a,*p[:2],order)*p[2]+p[3],np.sqrt(np.mean(opt.fun**2))
def score(t,a,m):return np.linalg.norm((t-a)[m])/np.linalg.norm(t[m])
def path(obj,i):
    if obj=='HD':return f'jw02780031001_03109_0000{i}_nrcalong_calints.fits'
    pre=f'jw01411026001_03109_0000{i}_nrcalong'
    return f'../beta394/{pre}.fits' if i in [1,5] else f'{pre}_calints.fits'
for obj in ['HD','Beta']:
    imgs=[];rep=[]; cmds=[]
    for i in range(1,6):
        p=path(obj,i)
        a,c,_=read(p); imgs.append(a); cmds.append(c)
        rep.append([read(p,slice(0,1))[0],read(p,slice(1,None))[0]])
    T=imgs[0]
    M=(R>=20)&(R<36)&np.logical_and.reduce([safe(a) for a in imgs+rep[0]])
    print(obj,'command mas:',np.round(np.array(cmds)*1000,3).tolist(),'score n=',M.sum())
    for order in [1,3]:
        for lo,hi in [(9,18),(36,44)]:
            F=(R>=lo)&(R<hi); v=[fit(T,a,F,order) for a in imgs[1:]]
            z=fit(rep[0][0],rep[0][1],F,order)
            shifts=np.array([p[:2] for p,a,e in v])
            # Translate+scale is fit to withheld center's training annulus only. Test pixels remain withheld.
            avg=np.mean([a for p,a,e in v],axis=0)
            # Repeat all fits without shifts for a stricter command-interpolation comparator.
            base=(F & np.logical_and.reduce([safe(a) for a in imgs]))
            def flat(a):
                gain,off=np.linalg.lstsq(np.c_[a[base],np.ones(base.sum())],T[base],rcond=None)[0]
                return gain*a+off
            un=np.mean([flat(a) for a in imgs[1:]],axis=0)
            print(order,lo,'shifts pix',np.round(shifts,5).tolist(),
                  'test fracL2',np.round([score(T,a,M) for p,a,e in v],6).tolist(),
                  'average',round(score(T,avg,M),6),'no shift average',round(score(T,un,M),6),
                  'repeat',round(score(rep[0][0],z[1],M),6),'repeat shift',np.round(z[0][:2],5).tolist())
    # Compare two integrations with two integrations. All targets are center integration 1.
    # Four available corner pairs are not four trials: same held-out center, same visit.
    target=rep[0][0]
    middle23=np.mean([read(path(obj,1),slice(i,i+1))[0] for i in [1,2]],axis=0)
    indiv=[r[0] for r in rep[1:]]
    pairs=[(0,1),(2,3)] if obj=='HD' else [(0,2),(1,3)]
    m=(R>=20)&(R<36)&np.logical_and.reduce([safe(x) for x in [target,middle23]+indiv])
    for order in [1,3]:
        for lo,hi in [(9,18),(36,44)]:
            f=(R>=lo)&(R<hi)
            single=fit(target,middle23,f,order)[1]
            scaled=[fit(target,x,f,order)[1] for x in indiv]
            print(obj,'equal n=2: order/fitLo/n',order,lo,m.sum(),'center',round(score(target,single,m),6),
                  'symmetric pair', [round(score(target,(scaled[j]+scaled[k])/2,m),6) for j,k in pairs])

def sky_axis_mask(w,pa,half):
    mat=w.pixel_scale_matrix
    e,n=(mat @ np.array([X.ravel(),Y.ravel()])).reshape(2,*X.shape)
    ang=(np.rad2deg(np.arctan2(e,n))-pa+90)%180-90
    return np.abs(ang)>half
for obj,s1,s2,pa in [
 ('HD','jw02780029001_03109_00001_nrcalong_calints.fits','jw02780030001_03106_00001_nrcalong_calints.fits',68.11),
 ('Beta','../beta394/jw01411024001_08101_00001_nrcalong.fits','../beta394/jw01411025001_04106_00001_nrcalong.fits',30.)]:
    a,_,w1=read(s1,slice(3,9 if obj=='HD' else 11))
    b,_,w2=read(s2,slice(6,9) if obj=='HD' else slice(15,19))
    d1=read(path(obj,1))[0]; d5=read(path(obj,5))[0]
    for h in [45,55]:
        m=sky_axis_mask(w1,pa,h)&sky_axis_mask(w2,pa,h)
        mscore=(R>=20)&(R<36)&m&np.logical_and.reduce([safe(z) for z in (a,b,d1,d5)])
        for k in [1,3]:
            for lo,hi in [(9,18),(36,44)]:
                z=[fit(a,r,(R>=lo)&(R<hi)&m,k) for r in (b,d1,d5)]
                print('science',obj,h,k,lo,'n',mscore.sum(),'B/d1/A shifts',np.round([q[:2] for q,_,_ in z],6).tolist(),
                'B/d1/A fraction',np.round([score(a,r,mscore) for _,r,_ in z],6).tolist())
