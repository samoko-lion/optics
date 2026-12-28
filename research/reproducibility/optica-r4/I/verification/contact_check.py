"""核验两套环形孔径系数。逐个多项式代回，另由径向多项式重算精确平方范数。"""
import json,sys
from pathlib import Path
from flint import fmpq as Q,fmpq_poly as Poly,arb,ctx
BASE=Path(__file__).resolve().parent.parent/'evidence'
ctx.prec=384
X=Poly([0,1])
ZERO=Poly([])
def exact(f,g):
    h,e=divmod(f,g)
    assert e.is_zero()
    return h
def product(terms):
    r=Poly([1])
    for t in terms:r=r*t
    return r
def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),ZERO)
def unfold(p,den,lo,hi,al,be):
    # D(p+2j) 的两个乘子统一清分母，在正负两个方向递推。
    a={0:den,1:ZERO}
    b={0:ZERO,1:den}
    for v in [a,b]:
        for j in range(2,hi+1):
            t=p+2*j-4
            v[j]=exact((t+3)*(al+be)*v[j-1]-t*(al*be)*v[j-2],t+6)
        for j in range(-1,lo-1,-1):
            t=p+2*j
            v[j]=exact((t+3)*(al+be)*v[j+1]-(t+6)*v[j+2],t*(al*be))
    return [[v[j] for j in range(lo,hi+1)] for v in [a,b]]
def optics(p,J,rho,al,be):
    den=product((p+2*j)**2 for j in range(1,J+2))
    a,b=unfold(p,den,0,J,al,be)
    q=[den]
    for j in range(J):
        z=p+2*j
        q.append(exact(q[-1]*z*(z+1),(z+2)*(z+4)))
    t=[r*rho**(2*j+2) for j,r in enumerate(q)]
    c,d=[[exact(z*p,p+2*j) for j,z in enumerate(row)] for row in (a,b)]
    return q,t,c,d
def spectral(C,disk,rho,al,be,off):
    m=len(C[0])
    if disk:
        den=product(X-i for i in range(1,m+1))
        a=[exact(den,X-i) for i in range(1,m+1)]
        b=[r*rho**(-j-1) for j,r in enumerate(a)]
    else:
        lo,hi=-off,m-1-off
        den=product(X+2*j+2 for j in range(2,hi+1))*product(X-2*j for j in range(1,off+1))
        a,b=unfold(X,den,lo,hi,al,be)
    return [dot(a,row) for row in C],[dot(b,row) for row in C],den
def exact_norm(C,p,R,disk,al,be,off,B):
    J=len(C)-1
    m=len(C[0])
    K=[(1-X)**p*(p+1)]
    for _ in range(J):
        K.append((X*K[-1].derivative()).derivative()*Q(-4,R**2))
    def integrate01(f):
        return f.integral()(1)
    assert [integrate01(q) for q in K]==[Q(1)]+[Q(0)]*J
    polys=[]
    for j,row in enumerate(C):
        if disk:polys.append(Poly(row)*X**(2*j))
        else:
            poly=[Q(0)]*(2*(j+m-1)+1)
            for l,g in enumerate(row):poly[2*(j+m-1-l)]=g*be**(l-off)
            polys.append(Poly(poly))
    T=ZERO
    for i,f in enumerate(polys):
        for j,h in enumerate(polys[:i+1]):
            T+=f*h*integrate01(K[i]*K[j])*(1 if i==j else 2)
    if not disk:
        T*=(be-al*X**2)*(be*X**2-be)
    shift=0 if disk else 2*(2*(m-1-off)+1)+4
    value=Q(0)
    for k,x in enumerate(T.coeffs()):
        j=k-shift+1
        if j==0:assert not x
        else:value+=x*(B**j-1)/j
    return value
def at_energy(k,al,be):
    # 在 v=β 处展开，尾部相邻项绝对比小于 1-α/β。
    r=arb(1-al/be)
    v=arb(1)
    total=arb(0)
    for n in range(1200):
        total+=v
        v*=r*arb(Q((2*n+2-k)*(2*n+3),4*(n+1)*(n+3)))
    total+=arb(0,abs(v)/(1-r))
    return total*arb((be-al)**2/4)*arb(be)**(k//2)/arb(be).sqrt()
def run(filename):
    data=json.loads((BASE/filename).read_text('utf8'))
    disk=data['kind']=='disk'
    analytic=data.get('case')=='analytic'
    rho=Q(2,3) if data.get('case')=='step' else Q(1,2)
    be=((1+rho)/2)**2
    al=((1-rho)/2)**2
    B=1/rho if disk else (1+rho)/(1-rho)
    C=[[Q(x) for x in row] for row in data['exact_coeff']]
    J=len(C)-1
    p=data['p'];R=data['R']
    off=int(data.get('offset',0))
    A,H,den=spectral(C,disk,rho,al,be,off)
    q,t,c,d=optics(X,J,rho,al,be)
    if disk:
        tests=[dot(q,A),dot(t,H),dot(t,A)-dot(q,H)]+[dot(row,w) for w in [A,H] for row in [c,d]]
    else:
        tests=[dot(row,w) for row in [q,t] for w in [A,H]]+[dot(c,A),dot(d,H),dot(c,H)+dot(d,A)]
    if analytic:tests+=[dot(row,w) for row in optics(X+3,J,rho,al,be) for w in [A,H]]
    assert all(f.is_zero() for f in tests)
    if disk:
        for k,ref in [(0,0),(1,0),(3,1)]:
            assert sum(v*(B**(j+k+1)-1)/(j+k+1) for j,v in enumerate(C[0]))==ref
        log1=sum(v*B**(j+1)/(j+1) for j,v in enumerate(C[0]))
        log2=sum(v*(1-B**(j+1))/(j+1)**2 for j,v in enumerate(C[0]))
        assert log1==log2==0
        e=arb(C[0][0])*arb(B).log()+arb(sum(v*(B**j-1)/j for j,v in enumerate(C[0]) if j))
    else:
        for k in [0,1,3]:assert den(-k) and A[0](-k)==H[0](-k)==0
        assert -rho**2*(A[0].derivative()(0)+H[0].derivative()(0)/4)/den(0)==1
        e=(arb(A[0](1))*at_energy(1,al,be)+arb(H[0](1))*at_energy(3,al,be))/(arb(den(1))*arb(be).sqrt())
    # 空间边缘逐阶一致。负偶数处直接反向递推，避免误用公分母的零点。
    if disk:
        for j,row in enumerate(C):
            assert sum(v*(B**(l+2*j+1)-1)/(l+2*j+1) for l,v in enumerate(row))==0
    else:
        D={0:rho**2,1:rho**2/4}
        for j in range(-1,-J-off-1,-1):
            t=Q(2*j)
            D[j]=((t+3)*(al+be)*D[j+1]-(t+6)*D[j+2])/(t*al*be)
        for j in range(2,len(C[0])-off):
            t=Q(2*j-4)
            D[j]=((t+3)*(al+be)*D[j-1]-t*(al*be)*D[j-2])/(t+6)
        for j,row in enumerate(C):
            assert sum(v*D[l-off-j] for l,v in enumerate(row))==0
    norm=exact_norm(C,p,R,disk,al,be,off,B)
    assert norm>0 and norm==Q(data['norm_square_base'])
    norm=arb(norm).sqrt()*(arb(1) if disk else 4/arb.pi())
    delta=arb(Q(9,5))/(arb(B-1).sqrt()*norm)
    nominal=arb(Q(7,2) if analytic else Q(3)) if 'nominal' in data else arb(B)
    delta*=arb(Q(17,20)) if 'case' in data else arb(1)
    gap=delta/((nominal**3-1) if disk else nominal.log())
    assert gap>0
    print('多项式恒等式逐项为零',filename,'总数',len(tests),'平方范数精确一致，归一化差',gap.str(16))
    if 'case' not in data:
        if R==64:assert abs(e*delta)>arb('0.0009')
        assert 0 not in e*delta
        print('能量权重的带符号差',(e*delta).str(16))
    return gap,e*delta
if __name__=='__main__':
    if (BASE/'disk.json').exists():cases=['disk.json','mixed.json']
    else:cases=['analytic.json','step.json']
    for case in cases:run(case)
