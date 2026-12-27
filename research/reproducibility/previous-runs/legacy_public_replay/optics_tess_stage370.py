from pathlib import Path
from struct import unpack_from
from hashlib import sha256
from fractions import Fraction
import json,statistics
def header(b,o=0):
 d={}
 for i in range(o,len(b)-79,80):
  s=b[i:i+80].decode('ascii','strict');k=s[:8].strip()
  if k=='END':return d,(i//2880+1)*2880
  if s[8:10]=='= ':d[k]=s[10:].split(' / ',1)[0].strip().strip("'").strip()
 raise ValueError('incomplete FITS header')
def provenance(root,block,readouts,filename):
 b=Path(root+'.prefix').read_bytes(); h,o=header(b); c,o=header(b,o)
 assert h['CRBLKSZ']==str(block) and h['TICID']=='33878688' and h['SECTOR']=='27' and h['CAMERA']=='4' and h['CCD']=='1'
 assert c['NAXIS1']=='2448' and c['TDIM4']=='(11,11)' and c['TFORM4']=='121J' and c['TTYPE4']=='RAW_CNTS'
 assert c['TNULL4']=='-1' and float(c.get('TSCAL4',1))==1 and float(c.get('TZERO4',0))==0 and c['NREADOUT']==str(readouts)
 assert c['1CRV4P']=='1705' and c['2CRV4P']=='328' and all(float(c[x])==1 for x in ['1CRP4P','2CRP4P','1CDL4P','2CDL4P'])
 assert o==25920
 a=Path(root+'.ap').read_bytes(); m,o=header(a)
 assert m['EXTNAME']=='APERTURE' and m['BITPIX']=='32' and m['NAXIS1']==m['NAXIS2']=='11'
 assert m['CRVAL1P']=='1705' and m['CRVAL2P']=='328' and all(float(m[x])==1 for x in ['CRPIX1P','CRPIX2P','CDELT1P','CDELT2P'])
 mask=unpack_from('>121i',a,o)
 b=Path(root+'.mid').read_bytes()
 assert sha256(b).hexdigest()==filename
 frames=[]
 for j in range(0,len(b),2448):
  t,c,k=unpack_from('>dfi',b,j)
  q=unpack_from('>i',b,j+2436)[0]
  frames.append((t-c,k,q,unpack_from('>121i',b,j+16)))
 return mask,frames
def bounds(F,T):
 U=[8*f//9 for f in F]
 if T<0 or T>sum(U):return None
 high=max(f-max(0,T-(sum(U)-u)) for f,u in zip(F,U))
 l,r=0,max(F)
 while l<r:
  p=(l+r)//2
  E=[(max(0,(8*(f-p)+8)//9),min(8*p,u)) for f,u in zip(F,U)]
  if all(a<=b for a,b in E) and sum(a for a,_ in E)<=T<=sum(b for _,b in E):r=p
  else:l=p+1
 assert l<=high
 return l,high
r='tess2020186164531-s0027-0000000033878688-0189'
mf,fast=provenance(r+'-a_fast-tp.fits',0,10,'f5ae5a3991acddda1fd9670d822e1628b48a40fdb465285ff76f81ddc285024a')
ms,slow=provenance(r+'-s_tp.fits',10,48,'54858ab1ccc65c55e28fdf9498b3b354cd4c0a809766eb99d46c95c3ecf75639')
common=[ix for ix in range(121) if mf[ix]&3==ms[ix]&3==3]
assert len(common)==10 and len(slow)==8
rows=[]
for t,k,q,S in slow:
 a=[x for x in fast if abs((x[0]-t)*86400)<55]
 assert len(a)==6 and q==0 and all(x[2]==0 for x in a)
 assert all(abs((x[0]-t)*86400-(20*j-50))<.001 for j,x in enumerate(a))
 for ix in common:
  F=[x[3][ix] for x in a];T=S[ix]
  assert min(F+[T])>=0
  R=bounds(F,T)
  rows.append({'cad':k,'ccd_xy':[1705+ix%11,328+ix//11],'F':F,'T':T,'bounds':R})
Path('stage370_raw_bounds.json').write_text(json.dumps(rows,indent=2)+'\n')
rr=[r for r in rows if r['bounds']]
fr=[Fraction(r['T'],sum(r['F'])) for r in rr]; span=[Fraction(r['bounds'][1],r['bounds'][0]) for r in rr]
print('feasible,total',len(rr),len(rows),'slow/fast ratios',list(map(float,(min(fr),statistics.median(fr),max(fr)))),'bounds ratios',list(map(float,(min(span),statistics.median(span),max(span)))))
print('first',rr[0]);print('worst',rr[span.index(max(span))]);print('sha',sha256(Path('stage370_raw_bounds.json').read_bytes()).hexdigest())

