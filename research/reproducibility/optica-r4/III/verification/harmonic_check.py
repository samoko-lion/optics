"""第三篇补充二的谐波尾界。含无穷理想标签的精确有理值和区间三角函数。"""
from pathlib import Path
import csv
def check(ok,label):
    if not ok:raise ArithmeticError(label)
from fractions import Fraction as Q
from flint import arb,ctx
def point_check(a,n):
    # 取 x=1/(3·2^N)。从第 N 项开始，所有三角波的值均严格等于 2/3。
    x=Q(1,3*(2**n))
    exact=(1-a)*sum(a**j*2*x*2**j for j in range(n))+a**n*Q(2,3)
    aa=arb(a.numerator)/a.denominator
    xx=arb(x.numerator)/x.denominator
    h=arb(exact.numerator)/exact.denominator
    pi=arb.pi()
    g=arb(0)
    for j in range(n):
        f=2*xx*2**j
        g+=aa**j*sum((1-(f*k).cos_pi())/k**2 for k in range(1,2**(n-j),2))
    g*=4*(1-aa)/pi**2
    base=2*aa**n/3
    origin=2*(1-aa)/(pi**2*(2*aa-1))
    old=base+origin*aa**n
    old_tight=old-origin/2**n
    new=base+2*origin*aa**n
    refined=new-2*origin/2**n
    diff=h-g
    proof_min=base+2*(1-aa)/(9*(2*aa-1))*(aa**n-arb(2)**(-n))
    check(0<g<h and old_tight<proof_min<diff<refined<new,'谐波非二进点的概率与修正界')
    return dict(a=float(a),N=n,x=str(x),true_h=str(exact),gN=float(g),gap=float(diff),new_lower=float(proof_min),gap_arb=diff.str(32),
        R2_finite=float(old_tight),R2_envelope=float(old),exceeds_R2_finite=bool(diff>old_tight),
        exceeds_R2_envelope=bool(diff>old),new_finite=float(refined),new_envelope=float(new),new_margin_lower=float((refined-diff).lower()))
def main():
    ctx.prec=200
    order=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
    rows=[]
    for a in [Q(3,5),Q(3,4),Q(9,10)]:
        vals=[point_check(a,n) for n in order]
        print('比率',str(a),'旧有限界失效数量',sum(t['exceeds_R2_finite'] for t in vals),'旧简化界失效数量',sum(t['exceeds_R2_envelope'] for t in vals))
        rows+=vals
    # 首个反例只需要 π²>9。再复核 R2 简写常数在第八层的反例。
    t=next(r for r in rows if r['a']==.75 and r['N']==1)
    check(t['exceeds_R2_finite'] and arb.pi()**2>9,'第一层手算反例')
    t=next(r for r in rows if r['a']==.75 and r['N']==8)
    check(t['exceeds_R2_envelope'] and t['gap']>.07960 and t['R2_envelope']<.07690,'第八层原简化常数反例')
    root=Path(__file__).resolve().parents[1]/'evidence'
    with (root/'nondyadic.csv').open(encoding='utf-8-sig') as fp:refs=list(csv.DictReader(fp))
    for q,t in zip(rows,refs,strict=True):
        check(str(q['true_h'])==t['true_h'] and abs(q['gap']-float(t['gap']))<1.e-13,'重算非二进点误差')
if __name__=='__main__':
    main()
