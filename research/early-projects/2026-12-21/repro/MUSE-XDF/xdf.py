from pathlib import Path
import re, subprocess
from astropy.io import fits
from astropy.wcs import WCS
import numpy as np
from hashlib import sha256
for f in sorted(Path('.').glob('hlsp*.head')):
 q=f.read_bytes()
 e=next(i for i in range(0,len(q),80) if q[i:i+8]==b'END     ')
 skip=(e//2880+1)*2880
 h=fits.Header.fromstring(q[:skip].decode('ascii'))
 w=WCS(h).celestial
 x,y=w.world_to_pixel_values(53.187823,-27.794047)
 x,y=int(round(float(x))),int(round(float(y)))
 n,m=h['NAXIS1'],h['NAXIS2']
 assert h['NAXIS']==2 and h['BITPIX']==-32 and n==m
 assert h.get('BSCALE',1)==1 and h.get('BZERO',0)==0
 y0,y1=y-70,y+71
 assert 0<=y0 and y1<=m and 0<=x-70 and x+71<=n
 a,b=skip+4*n*y0,skip+4*n*y1-1
 name=f.name.removesuffix('.head')
 print(name,skip,n,m,x,y,a,b,sha256(q).hexdigest(),flush=True)
 target=Path(name+'.stripe'); rec=Path(name+'.stripe.http')
 subprocess.run(['curl','-fLsS','--max-time','18','--max-filesize',str(b-a+1),'-H',f'Range: bytes={a}-{b}',
                 '-D',str(rec),f'https://archive.stsci.edu/pub/hlsp/xdf/{name}?slice=scout397','-o',str(target)],check=True)
 raw=target.read_bytes()
 assert len(raw)==b-a+1 and re.search(fr'content-range: bytes {a}-{b}/110255040',rec.read_text(),re.I)
 z=np.frombuffer(raw,dtype='>f4').reshape(y1-y0,n)[:,x-70:x+71]
 wh=w.slice((slice(y0,y1),slice(x-70,x+71))).to_header()
 fits.PrimaryHDU(z,header=wh).writeto(name+'.cut.fits',overwrite=True)
 print('stripe sha',sha256(raw).hexdigest(),'cut finite/positive',np.isfinite(z).sum(),(np.isfinite(z)&(z>0)).sum(),
       'value percentiles',np.round(np.nanpercentile(z,[0,10,50,90,100]),6).tolist(),flush=True)
files=sorted(Path('.').glob('hlsp*.cut.fits'))
assert len(files)==4
ims=[fits.getdata(p) for p in files]
wins=[WCS(fits.getheader(p)) for p in files]
sc=([0,70,140],[0,70,140])
one=wins[0].pixel_to_world(*sc)
print('same-grid max separations (arcsec)',[one.separation(g.pixel_to_world(*sc)).arcsec.max() for g in wins])
common=np.logical_and.reduce([np.isfinite(t) for t in ims]+[(ims[1]>0),(ims[3]>0)])
print('common valid px',common.sum(),'out of',common.size)
