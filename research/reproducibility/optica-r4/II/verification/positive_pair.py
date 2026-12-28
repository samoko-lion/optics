"""第二篇补充三的正源下界。只用标准库进行有理数检查。"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
G={1:9415,3:325,5:78,7:34,9:19,11:12}
A=Q(27,50)
EDGES=[Q(1,2),Q(117,200),Q(83,100),Q(1)]
B=[[0,0,55037,146314,262184,394369,537050],
   [537050,948307,973792,869313,700963,510091,314140],
   [314140,178174,92521,40602,11985,0,0]]
SCALE=10**9
U=Q(2161,1000)
V=Q(38008,1000)
def atansum(q,n):
    return sum((-1)**k*q**(2*k+1)/(2*k+1) for k in range(n))
def log_check():
    # 直接从 log(3/2) 的双曲反正切级数核对分母范围。
    v=Q(1,5)
    t=2*sum(v**(2*j+1)/(2*j+1) for j in range(10))
    assert Q(59453489,10**8)<1-t-2*v**21/(21*(1-v**2))<1-t<Q(594535,10**6)
def mul(x,y):
    m,n=len(x)-1,len(y)-1
    # Bernstein 基的精确乘积。
    return [sum(x[i]*y[k-i]*Q(comb(m,i)*comb(n,k-i),comb(n+m,k))
             for i in range(max(0,k-n),min(k,m)+1)) for k in range(m+n+1)]
def elevate(x,n):return mul(x,[Q(1)]*(n-len(x)+2))
def der(x,h):return [(len(x)-1)*(b-a)/h for a,b in zip(x,x[1:])]
def plus(*args):return [sum(c) for c in zip(*args,strict=True)]
@lru_cache(None)
def T(j):
    # Chebyshev 递推，返回按幂次升序的系数。
    if j==0:return [1]
    if j==1:return [0,1]
    return [u-v for u,v in zip([0]+[2*x for x in T(j-1)],T(j-2)+[0,0],strict=True)]
def envelope():
    g={k:Q(t,10000) for k,t in G.items()}
    assert g[1]>sum(k*abs(t) for k,t in g.items() if k>1)
    # 检查复多项式边界落在两个平移圆盘内，余量包括卷积半径。
    w=Q(1,12)
    n=max(g)
    poly=[Q(0)]*(n+1)
    poly[0]=(1-Q(1,5000))**2-w**2
    for j,a in g.items():
        for k,t in enumerate(T(j)):
            poly[k]-=2*w*a*(-1)**((j-1)//2)*t
        for i,b in g.items():
            for k,t in enumerate(T(abs(i-j))):
                poly[k]-=a*b*(-1)**(abs(i-j)//2)*t
    bounds=[]
    for l in range(-16,16):
        powers=[sum(poly[j]*comb(j,i)*Q(l**(j-i),16**j) for j in range(i,n+1)) for i in range(n+1)]
        bounds.extend(sum(powers[k]*Q(comb(i,k),comb(n,k)) for k in range(i+1)) for i in range(n+1))
    assert min(bounds)>Q(4,100000)
    p=sum(v*A**j for j,v in g.items())
    H=sum(f*u*v*A**abs(i+j-k) for i,f in g.items() for j,u in g.items() for k,v in g.items())
    C=4/(H-p**3)
    assert C>0 and p>0
    pi0=16*atansum(Q(1,5),12)-4*atansum(Q(1,239),5)
    L2=C*(2+8*atansum(A,21)/pi0)
    # 用 |y| 的一次二次型估计总变差，奇次矩由 Poisson 公式给出。
    t=Q(7,8)
    L0=C*((t*p+(p**3+3/C)/t)/2-p**2)
    assert pi0>Q(314159265,10**8) and L0<U and L2<V
    print('最小支撑余量下界',float(min(bounds)),'极点',float(p),'归一系数',float(C))
    print('两个变差上界',float(L0),float(L2))
    return p,C
def spectrum():
    last=None
    ratios=[]
    J=Q(0)
    for lo,hi,co in zip(EDGES,EDGES[1:],B):
        h=hi-lo
        b=[Q(c,SCALE) for c in co]
        assert min(b)>=0
        dx=der(b,h)
        if last is None:assert b[0]==dx[0]==0
        else:assert (b[0],dx[0])==last
        last=(b[-1],dx[-1])
        d2=der(dx,h)
        s=[lo,hi]
        r=mul(s,s)
        m=mul(r,[1+lo,1+hi])
        z=plus(mul(d2,r),[5*t for t in mul(dx,s)],[3*t for t in b])
        u=elevate(mul(m,d2),9)
        v=mul(m,z)
        ratios.append(max(U*abs(a)+V*abs(c) for a,c in zip(u,v,strict=True)))
        # (1+s) 的负三次幂在右端展开，省略项全部非负。
        for k in range(10):
            integ=sum(mul(b,[Q(1)]+[Q(0)]*k))/(7+k)
            J+=h*comb(k+2,2)*h**k*integ/(1+hi)**(k+3)
    assert last==(0,0)
    L=4*J/Q(594535,1000000)
    print('各谱段变差上界',[float(v) for v in ratios])
    print('积分下界',float(J),'交叉协方差绝对差下界',float(L))
    assert max(ratios)<1 and L>Q(282,10**6)
    return L,ratios
if __name__=='__main__':
    log_check()
    envelope()
    spectrum()
