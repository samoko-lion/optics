"""给固定位置的光滑正谱对做带余项的球算术复核。系数定义为完整方窗矩阵的解。"""
from functools import lru_cache
from pathlib import Path
import json
def check(ok,label):
    if not ok:raise ArithmeticError(label)
from flint import arb,arb_mat,ctx
from math import factorial,comb
from fractions import Fraction
def toball(q):
    return arb(q.numerator)/q.denominator
def leg_coef(M):
    # Rodrigues 公式。代入 (s−1) 后逐幂展开，独立于主程序递推。
    result=[]
    for j in range(1,M+1):
        t=[0]*(j+1)
        for k in range(j+1):
            u=(-1)**(j-k)*comb(j,k)*comb(j+k,k)
            for r in range(k+1):t[r]+=u*comb(k,r)*(-1)**(k-r)
        result.append(t)
    return result
@lru_cache(None)
def power(j):
    if j==-1:return arb(2).log()
    return (arb(2)**(j+1)-1)/(j+1)
def logint(i):
    return (arb(2)**(i+1)*arb(2).log()-power(i))/(i+1)
@lru_cache(None)
def kernel_coeffs(L):
    rho=arb(2)/5
    a=[(1-rho**(2*j+2))/(factorial(j)*factorial(j+1)) for j in range(L)]
    constant=1/(16*arb.pi()*(1-rho*rho))
    return [constant*sum(a[i]*a[m-i] for i in range(m+1))/((-16)**m) for m in range(L)]
@lru_cache(None)
def even_integrals(q,L):
    u=toball(q)
    h=arb(3)/2
    return [((u+h)**(2*j+1)-(u-h)**(2*j+1))/(2*j+1) for j in range(L)]
@lru_cache(None)
def row(x,y,L,M):
    f=even_integrals(x,L)
    g=even_integrals(y,L)
    coeff=[c*sum(f[i]*g[k-i]*comb(k,i) for i in range(k+1)) for k,c in enumerate(kernel_coeffs(L))]
    col=[sum(c*power(i-2*k-2) for k,c in enumerate(coeff)) for i in range(M+1)]
    # 丢弃的 m≥L 项在 |P_j|≤1 下按几何比求和，包含真实积分。
    b=((abs(toball(x))+arb(3)/2)**2+(abs(toball(y))+arb(3)/2)**2)/4
    check(b<(L+1)**2,'尾项递减')
    err=9/(16*arb.pi()*(1-arb(4)/25))*b**L/factorial(L)**2/(1-b/(L+1)**2)
    result=[]
    for p in leg_coef(M):
        result.append(sum(a*v for a,v in zip(col,p))+arb(0,err))
    return result,err
def full_row(p,L,M):
    return row(Fraction(p[0]),Fraction(p[1]),L,M)
def certificate(d,L):
    n=d['orbits']
    rows=[full_row(p,L,n+1) for p in d['positions']]
    A=arb_mat([r[0][:n] for r in rows])
    b=arb_mat([[-r[0][n]] for r in rows])
    check(0 not in A.det(),'完整方窗方程非奇异')
    x=A.solve(b)
    check(all(0 in t for t in (A*x-b).entries()),'完整方窗方程的球算术残差')
    v=x.entries()+[arb(1)]
    norm=sum(map(abs,v))
    v=[u/norm for u in v]
    # 归一化谱差与初版高精度系数分别独立核算。
    poly=leg_coef(n+1)
    def gap(f):
        return abs(arb(9)/5*sum(t*sum(a*f(i) for i,a in enumerate(p)) for p,t in zip(poly,v)))
    cg=gap(lambda i:(power(i+3)-power(i))/7)
    lg=gap(lambda i:logint(i)/arb(2).log())
    mg=gap(lambda i:power(i+1))
    unseen=[abs(arb(9)/5*sum(a*t for a,t in zip(full_row(p,L,n+1)[0],v))) for p in d['offgrid']]
    off=max(unseen,key=float)
    check(cg>0 and lg>0 and mg>0 and off>0 and 0 in gap(power),'单位质量与严格非零矩差')
    check(max((abs(a-arb(b)) for a,b in zip(v,d['coefficients'])),key=float)<arb('1e-80'),'初版截断解与含尾项的完整解相合')
    for a,h in [(cg,d['contrast'][2]),(lg,d['contrast'][3])]:
        check(abs(a-abs(arb(h)))<arb('1e-60'),'原始对比度与包围核对')
    # 尾项可能低于双精度可表示范围，直接保存十进字符串与上端点对数。
    largest=max((r[1] for r in rows),key=lambda y:float(y.log()))
    check(largest>0 and largest<arb('1e-100'),'统一尾项上界')
    pairs=dict(n_side=d['N'],orbits=n,bits=ctx.prec,order=L,grid_tail_max=largest.str(24),grid_tail_log10_upper=float((largest.log()/arb(10).log()).upper()),
        mean_gap=mg.str(32),cubic_gap=cg.str(32),log_gap=lg.str(32),one_unseen_gap=off.str(32),
        max_coeff_radius=max(float(t.rad()) for t in v))
    return pairs,dict(n=d['N'],coef=[a.str(88) for a in v],extra=[a.str(46) for a in unseen],**pairs)
def main():
    ctx.prec=832
    root=Path(__file__).resolve().parent.parent/'evidence'
    data=json.loads((root/'coefficients.json').read_text('utf-8'))
    assert [d['N'] for d in data]==[1,3,5,7,9,11]
    for d in data:
        r,_=certificate(d,156)
        print('方窗系数矩阵可逆，单位质量与正性通过',d['N'],'×',d['N'],'三次矩差',r['cubic_gap'],'对数矩差',r['log_gap'])
if __name__=='__main__':main()
