"""用整数和有理数在连续区域核查第二篇补充三的上界。无外部数值库依赖。"""
from math import comb,factorial,lcm,isqrt
from fractions import Fraction as Q
from functools import lru_cache
from positive_pair import log_check
A=[34509002,53603380,16620904,-330651631,1994440478,-6951239973,14913512641,-19892740234,16032523465,-7135170604,1344620304]
B=[648694931,1070198710,5125739353,38646372074,243957708197,-6836463283980,34542195853844,-80118204603589,97834076675473,-61213245887526,15507398752934]
CENTER=Q(41,100)
N=10
NS=144
NU=24
NV=48
def polynomial():
    # 行为谱变量 s 的幂次，列为半径 r 的奇次幂，从 r 开始。
    M=[[Q(0)]*(N+1) for _ in range(2*N+3)]
    M[1][0]=1
    for n in range(N+1):
        M[0][n]-=Q(A[n],10**9)
        M[1][n]-=Q(A[n],10**9)
        t=Q(1)
        for j in range(n+1):
            if j:t*=Q(2*j-3,2*j)
            k=n-j
            g=t*Q((-1)**k,4**k*factorial(k)*factorial(k+1)*(2*j+1))
            for i in (2*j+1,2*j+2):
                M[i][k]-=g*Q(B[n],10**9)
    den=lcm(*(v.denominator for row in M for v in row))
    return [[int(v*den) for v in r] for r in M],den
@lru_cache(None)
def base(d):
    big=lcm(*(comb(d,j) for j in range(d+1)))
    return big,[[comb(i,k)*(big//comb(d,k)) for k in range(i+1)] for i in range(d+1)]
def block(l,h,den,d,orders):
    # 在 x=(l+h*t)/den 上把各单项式换到 d 次 Bernstein 基，统一成整数尺度。
    c,Z=base(d)
    T=[[comb(j,k)*l**(j-k)*h**k*den**(d-j) if j>=k else 0 for k in range(d+1)] for j in orders]
    M=[[sum(x*y for x,y in zip(row,t)) for t in T] for row in Z]
    return M,c*den**d
def transform(A,rows):
    cols=list(zip(*rows))
    return [[sum(x*y for x,y in zip(row,col,strict=True)) for col in cols] for row in A]
def rootup(q):
    # 整数平方根向上取整。
    return isqrt((q.numerator*10**16)//q.denominator)+1
def weight(x):return 1/(x*(1+x))**2
def bound(n_s=NS,n_i=NU,n_o=NV):
    d=2*N+2;e=2*N+1
    p,dp=polynomial()
    odd=range(1,e+1,2)
    inner=[]
    for k in range(n_i):
        T,di=block(k,1,n_i,e,odd)
        inner.extend(T[:-1])
    inner.append(T[-1])
    val=Q(0)
    for i in range(n_s):
        ls=n_s+i
        l=Q(ls,2*n_s)
        h=Q(ls+1,2*n_s)
        H=max(abs(x/(1+x)-CENTER) for x in (l,h))
        T,ds=block(ls,1,2*n_s,d,range(d+1))
        P=transform(T,p)
        a,b=H.numerator,H.denominator
        denom=b*n_o
        scaled=[]
        for k in range(n_o):
            # 只在 r>1 的外层才需要修正竖直方向的幅度。
            r=1+Q(k,n_o)*H
            sq=1/r**2 if r*r-1<=H*H else 1-((r*r-1+H*H)/(2*r*H))**2
            fac=min(10**8,rootup(sq))
            Y,db=block(denom+k*a,a,denom,e,odd)
            scaled.extend([[w*fac for w in row] for row in (Y[1:] if k else Y)])
        # 共享端点已经由前一子段覆盖，单调性保证使用前段较大的上界。
        db*=10**8
        maxima=[]
        for row in P:
            m=max(abs(sum(a*b for a,b in zip(row,v))) for v in inner)
            z=max(abs(sum(a*b for a,b in zip(row,v))) for v in scaled)
            maxima.append(max(Q(m,di),Q(z,db)))
        part=sum((weight(l)*(d+1-j)+weight(h)*(j+1))*x for j,x in enumerate(maxima))
        val+=part*(h-l)/(dp*ds*(d+1)*(d+2))
    return 2*val/Q(59453489,10**8)
if __name__=='__main__':
    log_check()
    top=bound()
    print('连续区域的有理上界',float(top))
    assert top<Q(432,1000000)
