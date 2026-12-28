"""按各自的有理系数，逐一复核五种支撑半径的目标差和能量差。"""
from contact_check import run, BASE
import csv
def scan():
    values=[]
    for kind in ('disk','mixed'):
        for radius in (8,16,32,64,128):
            name=kind+'.json' if radius==64 else f'{kind}_{radius}.json'
            a,b=run(name)
            values.append(dict(kind=kind,radius=radius,target_gap=a.str(18),energy_signed=b.str(18)))
    from flint import arb
    with (BASE/'radius_check.csv').open(encoding='utf-8-sig',newline='') as fp:
        for v,q in zip(values,csv.DictReader(fp),strict=True):
            assert v['kind']==q['kind'] and v['radius']==int(q['radius'])
            for key in ['target_gap','energy_signed']:assert arb(v[key]).overlaps(arb(q[key]))
    print('全部半径的十组误差区间相交')
    out=BASE.parent/'rebuilt'/'numerics'
    out.mkdir(parents=True,exist_ok=True)
    with (out/'radius_check.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        f=csv.DictWriter(fp,fieldnames=values[0].keys())
        f.writeheader()
        f.writerows(values)
if __name__=='__main__':scan()
