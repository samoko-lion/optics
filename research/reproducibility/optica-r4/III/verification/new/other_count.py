"""改按长波命中数条件化，独立核对固定方窗两源判别率。"""
from pathlib import Path
import csv,json,math
import numpy as np
from scipy.stats import binom
data=Path(__file__).resolve().parents[2]/'rebuilt'/'checks'/'R4'
raw=json.loads((data/'comparison.json').read_text(encoding='utf-8'))
all_hits,short=np.array(raw['center_field']).T
p=all_hits.mean()
a,b=short
# 长波计数为 m 时短波计数的门槛直接由两类联合似然之比给出。
slope=math.log((p-a)/(p-b))/math.log(b/a)
def error(n,l,plus):
    long=p-l
    stop=min(n,int(binom.isf(1e-16,n,long))+5)
    m=np.arange(stop+1)
    cut=np.floor(m*slope)
    r=l/(1-long)
    v=binom.sf(cut,n-m,r) if plus else binom.cdf(cut,n-m,r)
    return float(np.dot(v,binom.pmf(m,n,long)))
worst=0.
with (data/'photon_test.csv').open(encoding='utf-8-sig') as fp:
    for row in csv.DictReader(fp):
        n=int(row['n'])
        q=(error(n,a,True)+error(n,b,False))/2
        worst=max(worst,abs(q-float(row['with_label'])))
        assert worst<1e-11
print('改按长波计数条件化后，七组平均误判率最大差为',worst)
