"""同一中心方窗的双源等先验判别。对命中数条件化后直接累加二项概率，无蒙特卡洛采样。"""
from pathlib import Path
import json,math,csv
import numpy as np
from scipy.stats import binom

ROOT=Path(__file__).resolve().parent
OUT=ROOT.parents[1]/'rebuilt'/'checks'/'R4'

def check(cond,reason):
    if not cond:
        raise ArithmeticError(reason)

def binary_error(n,p,l0,l1):
    # 所有普通命中数同分布。在 h 次命中内，低波段端口的计数按二项式分布。
    r0,r1=l0/p,l1/p
    check(0<r0<r1<1,'条件概率顺序不符')
    a=math.log((1-r0)/(1-r1))
    slope=a/(a+math.log(r1/r0))
    low=max(0,int(binom.ppf(1e-15,n,p))-2)
    high=min(n,int(binom.isf(1e-15,n,p))+2)
    h=np.arange(low,high+1)
    weights=binom.pmf(h,n,p)
    leftover=binom.cdf(low-1,n,p)+binom.sf(high,n,p)
    check(leftover<4e-15 and abs(weights.sum()-1)<2e-11,'命中数概率质量不完整')
    cut=np.floor(slope*h)
    # 似然比为一时两种决定有相同平均风险，故把等号归给第一种源。
    err0=binom.sf(cut,h,r0)
    err1=binom.cdf(cut,h,r1)
    risk=float(.5*np.dot(weights,err0+err1))
    bc=1-p+math.sqrt(l0*l1)+math.sqrt((p-l0)*(p-l1))
    ub=.5*bc**n
    lb=.5*(1-math.sqrt(max(0.,1-bc**(2*n))))
    check(lb-1e-12<=risk<=ub+1e-12,'错误概率与亲和系数界不符')
    return [n,0.5,risk,float(weights@err0),float(weights@err1),lb,ub,float(leftover)]

def run():
    data=json.loads((OUT/'comparison.json').read_text(encoding='utf-8'))
    ordinary,low=np.array(data['center_field']).T
    check(abs(ordinary[0]-ordinary[1])<1e-13,'普通中心命中概率不符')
    p=ordinary.mean()
    print('中心方窗内短波端口的命中占比',low/p)
    rows=[]
    for n in [10000,30000,100000,200000,300000,500000,1000000]:
        row=binary_error(n,p,*low)
        # 用两路实空间光学计算替换低端口数值，比较检验误判率的变化。
        gaps=[abs(row[2]-binary_error(n,p,*data['realspace_check_'+s]['values'])[2]) for s in ('64','112')]
        check(max(gaps)<1e-10,'光学数值差异影响判别率')
        print('入射光子数',n,'中心单窗两源误判率',format(row[2],'.7g'))
        rows.append(row+[max(gaps)])
    with (OUT/'photon_test.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow(['n','no_label','with_label','error_under_plus','error_under_minus',
                         'lower_bound','upper_bound','omitted_hit_count_mass','max_realspace_change'])
        writer.writerows(rows)
if __name__=='__main__':
    run()
