import csv
import xml.etree.ElementTree as E
from pathlib import Path
from collections import Counter
from decimal import Decimal
q=Path('/tmp/gaia381')
old=list(csv.DictReader(open('/tmp/gaia378/139724391470489472-EPOCH_SPECTRUM_XP-ok.dat')))
t=E.parse(q/'j024854-vot.dat').find('.//{*}TABLE')
names=[el.get('name') for el in t.findall('{*}FIELD')]
rows=[dict(zip(names,(x.text or '' for x in tr.findall('{*}TD')),strict=True)) for tr in t.findall('.//{*}TR')]
index={int(x['transit_id']):x for x in rows}
locked={int(x['transit_id']) for x in csv.DictReader(open('/tmp/gaia380/locked_epoch.csv'))}
assert len(index)==len(rows)==len(old) and set(index)=={int(x['transit_id']) for x in old}
assert len(locked)==60 and locked<=index.keys()
diff=Counter(); maximum=Counter(); cells=Counter(); shown=[]
array_names={el.get('name') for el in t.findall('{*}FIELD') if el.get('arraysize')}
for r in old:
 i=int(r['transit_id'])
 z=index[i]
 for name in names:
  a=r[name]; b=z[name]
  if name in array_names:
   a=[] if not a.strip('()[]{}') else a.strip('()[]{}').split(',')
   b=b.split()
  else:
   a=[a];b=[b]
  assert len(a)==len(b),(i,name,len(a),len(b))
  for u,v in zip(a,b):
   u=u.strip();v=v.strip()
   if i in locked:cells[name]+=1
   if u==v or (u.lower() in ('nan','') and v.lower() in ('nan','')):continue
   d=abs(Decimal(u)-Decimal(v))
   if i in locked and d:
    diff[name]+=1;maximum[name]=max(d,maximum[name])
    if len(shown)<10:shown.append((i,name,u,v))
print('all rows',len(rows),'locked transits',len(locked),'locked cells',cells)
print('locked numeric differences',dict(diff),'maximum',dict(maximum),'examples',shown)
