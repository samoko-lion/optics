import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
coords = SkyCoord([53.1872597,53.1873703,53.1878090,53.1876869,53.1879768,53.1877136]*u.deg,
                  [-27.7943401,-27.7942238,-27.7939053,-27.7943954,-27.7943249,-27.7942200]*u.deg)
def get(f):
    with fits.open(f) as h:
        a=h['DATA'].data.astype(float);s=h['STAT'].data.astype(float); H=h['DATA'].header
        assert H['CTYPE3']=='AWAV' and H['CUNIT3'].lower()=='angstrom'
        w=H['CRVAL3']+(np.arange(a.shape[0])+1-H['CRPIX3'])*H['CD3_3']
        xy=WCS(H).celestial.pixel_to_world(*np.indices(a.shape[1:])[::-1])
        D=np.array([xy.separation(p).arcsec for p in coords])
        return a,s,w,D
def moments(a,s,w,L,H,linear):
    mid=(L+H)/2
    on=(w>=L)&(w<=H)
    sd=(np.abs(w-mid)>=13)&(np.abs(w-mid)<=25)
    bas=np.c_[np.ones(sd.sum()), (w[sd]-mid)] if linear else np.ones((sd.sum(),1))
    beta=np.linalg.pinv(bas)
    z=np.zeros(len(w))
    z[on]=1.25
    Z=np.array([on.sum(),(w[on]-mid).sum()]) if linear else np.array([on.sum()])
    z[sd]=-1.25*(Z@beta)
    m=(on|sd)
    good=np.all(np.isfinite(a[m])&np.isfinite(s[m])&(s[m]>0),axis=0)
    l=np.einsum('l,lyx->yx', z[m],a[m]); v=np.einsum('l,lyx->yx',z[m]**2,s[m]);c=np.einsum('l,lyx->yx',beta[0],a[sd])
    return l,v,c,good
for filename,intervals,name in [
 ('../../data/MUSE-XDF/host-660-680.fits',[(6669.1,6678.4,-40),(6733.6,6742.9,40)],'host'),
 ('../../data/MUSE-XDF/interloper.fits',[(7798.9,7806.1,-40),(7874.3,7881.6,-40)],'interloper')]:
 a,s,w,D=get(filename)
 for L,H,off in intervals:
    for lin in [True,False]:
        l,v,c,g=moments(a,s,w,L,H,lin); p,_,_,gp=moments(a,s,w,L+off,H+off,lin)
        for r in [.40,.55]:
            ap=(D<=r)&(g&gp)
            for dim in [l,c,v,p]:
                assert np.all(np.isfinite(dim[g&gp]))
            total=np.array([[q[b].sum() for b in ap] for q in (l,c,v,p)])
            print(name,L,lin,r,ap.sum((1,2)).tolist(),'flux cont var placebo',np.round(total,3).tolist(),
                  'EW',np.round(total[0]/total[1],3).tolist())
