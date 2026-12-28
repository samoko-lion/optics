"""在 Q(√2) 中复核双接触的两对源、零场恒等式和正源归一化。"""
import json
from pathlib import Path
from functools import lru_cache
from flint import fmpq as mpq, fmpq, fmpq_mat, fmpq_poly, arb, ctx
ROOT=Path(__file__).resolve().parents[1]/'evidence'
def check(value,label):
    if not value:raise ArithmeticError(label)
def spatial_G(J,p):
    # 直接用微分形式核验径向面积多项式的平方内积，半径因子留到谱向矩阵中计入。
    x=fmpq_poly([0,1])
    K=[(1-x)**p*(p+1)]
    for _ in range(J):K.append((x*K[-1].derivative()).derivative()*(-4))
    return {(i,j):(f*g).integral()(1) for i,f in enumerate(K) for j,g in enumerate(K)}
class V:
    __slots__=('x','y')
    def __init__(self,x=0,y=0):
        self.x=mpq(x);self.y=mpq(y)
    def __add__(a,b):
        if not isinstance(b,V):return V(a.x+b,a.y)
        return V(a.x+b.x,a.y+b.y)
    __radd__=__add__
    def __neg__(a):return V(-a.x,-a.y)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,V):return V(a.x*b,a.y*b)
        return V(a.x*b.x+2*a.y*b.y,a.x*b.y+a.y*b.x)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,V):return V(a.x/b,a.y/b)
        return (a*V(b.x,-b.y))/(b.x*b.x-2*b.y*b.y)
    def __rtruediv__(a,b):return V(b)/a
    def __pow__(a,k):
        if k<0:return V(1)/(a**(-k))
        if k==0:return V(1)
        if k==1:return a
        t=a**(k//2)
        return t*t if k%2==0 else t*t*a
    def ball(a):return arb(a.x)+arb(a.y)*arb(2).sqrt()
    def zero(a):return not a.x and not a.y
def rational(t):
    return fmpq(int(t.numerator),int(t.denominator))
def rectangular(rows):
    return tuple(fmpq_mat([[rational(getattr(z,k)) for z in row] for row in rows]) for k in ['x','y'])
def pairmul(a,b):
    return (a[0]*b[0]+2*a[1]*b[1],a[1]*b[0]+a[0]*b[1])
def T(a):return (a[0].transpose(),a[1].transpose())
def scale(a,r):
    x,y=rational(r.x),rational(r.y)
    return (a[0]*x+a[1]*(2*y),a[1]*x+a[0]*y)
def value(a,i,j):
    return V(str(a[0][i,j]),str(a[1][i,j]))
def iszero(a):return all(q==fmpq_mat(q.nrows(),q.ncols()) for q in a)
R0=V(-1,1)
B0=V(1,1)
al=((1-R0)/2)**2
be=((1+R0)/2)**2
def coeff(p,n):
    a=[V(1),V()]
    b=[V(),V(1)]
    for j in range(2,n):
        x=p+2*j-4
        for v in (a,b):v.append(((al+be)*(x+3)*v[-1]-al*be*x*v[-2])/(x+6))
    D=[V(1)]
    for j in range(1,n):
        x=p+2*j-2
        D.append(D[-1]*x*(x+1)/((x+2)*(x+4)))
    return D,[q*R0**(2*j+2) for j,q in enumerate(D)],a,b
def equations(kind,J,m,pvalues):
    rows=[]
    for p in pvalues:
        D,E,a,b=coeff(p,max(J+1,m))
        c=[k*p/(p+2*j) for j,k in enumerate(a)]
        d=[k*p/(p+2*j) for j,k in enumerate(b)]
        def outer(F,G):
            return [F[j]*G[i] for j in range(J+1) for i in range(m)]
        if kind=='disk':
            v=[V(1)/(p-l-1) for l in range(m)]
            z=[B0**(l+1)*u for l,u in enumerate(v)]
            rows+= [outer(D,v),outer(E,z),[a1-b1 for a1,b1 in zip(outer(E,v),outer(D,z))],outer(c,v),outer(d,v),outer(c,z),outer(d,z)]
        else:
            rows+=[outer(D,a),outer(E,a),outer(D,b),outer(E,b),outer(c,a),outer(d,b),[a1+b1 for a1,b1 in zip(outer(c,b),outer(d,a))]]
    return rectangular(rows)
def response(kind,J,m):
    if kind=='disk':ans=[(B0**(i+4)-1)/(i+4) for i in range(m)]
    else:
        d=[R0**2,R0**2/4]
        g=[V(),V()]
        for j in range(2,m):
            q=2*j-4
            d.append(((al+be)*(q+3)*d[-1]-al*be*q*d[-2])/(q+6))
            g.append(((al+be)*(d[-2]+(q+3)*g[-1])-al*be*(d[-3]+q*g[-2])-d[-1])/(q+6))
        ans=[-t for t in g]
    return rectangular([ans+[V()]*(J*m)])
def quadratic(kind,J,m,R,p):
    G=spatial_G(J,p)
    def integral(t):
        check(t!=-1,'谱积分指数')
        return (B0**(t+1)-1)/(t+1)
    @lru_cache(None)
    def cross(a,b):
        if kind=='disk':return integral(2*a+b)
        q=2*a-2-2*b
        return be**b*(-be**2*integral(q-4)+(al+be)*be*integral(q-2)-al*be*integral(q))
    rows=[]
    for j in range(J+1):
        for i in range(m):
            row=[]
            for k in range(J+1):
                fac=V(str(G[j,k]))/(R**(2*j+2*k))
                row.extend([fac*cross(j+k,i+t) for t in range(m)])
            rows.append(row)
    return rectangular(rows)

def run(kind):
    d=json.loads((ROOT/('double_'+kind+'.json')).read_text('utf-8'))
    J,m,R=d['J'],d['cols'],d['R']
    C=[[V(*v) for v in row] for row in d['exact_pair']]
    mat=rectangular([[a] for row in C for a in row])
    # 光学及谱分母清除后次数不超过 2(J+1)+m。用多于该次数的非整数节点检查。
    n=2*(J+1)+m+4
    test=equations(kind,J,m,[mpq(3*i+1,3) for i in range(n)])
    check(iszero(pairmul(test,mat)),'光学恒等式验证')
    if kind=='log':
        for p in [0,-1,-3]:
            a,b=coeff(p,m)[2:]
            for w in (a,b):check(sum(x*y for x,y in zip(C[0],w)).zero(),'两项系数均消去')
    else:
        for k in [0,1]:
            check(sum(v*(B0**(i+k+1)-1)/(i+k+1) for i,v in enumerate(C[0])).zero(),'谱质量和均值')
        check(sum(v*B0**(j+1)/(j+1) for j,v in enumerate(C[0])).zero(),'对数中的系数')
        check(sum(v*(1-B0**(j+1))/(j+1)**2 for j,v in enumerate(C[0])).zero(),'对数中的常数')
    check((value(pairmul(response(kind,J,m),mat),0,0)-1).zero(),'指定谱权重归一')
    val=V(*d['norm_square_quadratic'])
    H=quadratic(kind,J,m,R,d['p'])
    check((value(pairmul(T(mat),pairmul(H,mat)),0,0)-val).zero(),'二次范数')
    norm=val.ball().sqrt()*(1 if kind=='disk' else 4/arb.pi())
    b=B0.ball()
    gap=arb(9)/(5*norm*(b-1).sqrt()*(b**3-1 if kind=='disk' else b.log()))
    assert gap>0
    print('双接触的七个光学恒等式、目标与平方范数已验证',kind,'节点数',n,'归一间距',gap.str(16))
if __name__=='__main__':
    ctx.prec=768
    for k in ['disk','log']:run(k)
