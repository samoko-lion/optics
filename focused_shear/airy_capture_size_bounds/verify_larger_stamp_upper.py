from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import comb, factorial

# Frozen coefficients for the one x-covariance score. Reflect-swap for y.
# Integer units 10^-10, on ONE representative per mirror orbit.
weights0=[
 (0,0,-24690975456),(0,1,-49559378546),(0,2,-51420105854),(0,3,-50424005937),
 (0,4,-50823724579),(0,5,-121453418781),
 (1,0,-43242962164),(1,1,-85293585657),(1,2,-80995486978),(1,3,-86645130799),(1,4,-98988263282),
 (2,0,-19874618479),(2,1,-47243335618),(2,2,-48740671961),(2,3,-24582320863),(2,4,-1382127339),(2,7,-48330869300),
 (3,0,864092623),(3,1,54899008789),
 (4,0,24068481922),(4,1,180382655540),(4,2,171145995526),(4,3,68017042383),(4,5,68833827994),
 (5,0,87930000074),(5,1,240908824617),(5,2,474438896149),(5,3,93608401290),(5,4,46881113941),
 (6,0,69119386184),(6,1,477742691530),(6,2,7468599844)]
M,N=64,34                     # two cosine orders 0..M-1; source J0 orders 1..N
amax,R=F(5106,5000),F(7,2)
U0,U1,V=1/amax**2,amax**2,R**2
W=sum(abs(F(w,10**10)) for i,j,w in weights0)
assert W<301 and all(0<=i<=7 and 0<=j<=7 for i,j,w in weights0)
FAC=[factorial(i) for i in range(2*(2*M+N+2))]
def airyrad(n):
    return F(comb(2*n+2,n+1), (n+2)*(2*n+2)*4**(n+1))

# Signed spatial cosine coefficients as exact rationals. Weight locations
# are representative top-hat pixel centres, not free broadband copies.
PM=[[ (2*p+1)**(2*k+1)-(2*p-1)**(2*k+1) for k in range(M)] for p in range(8)]
B=[]
for i in range(M):
    bri=[]
    for j in range(M):
        mn=sum(w*PM[x][i]*PM[y][j] for x,y,w in weights0)
        bri.append(F((-1)**(i+j)*25**(i+j)*mn,10**10*2**(2*(i+j)+2)*(2*i+1)*(2*j+1)*FAC[2*i]*FAC[2*j]))
    B.append(bri)
def posdec(v):
    return D(v.numerator)/D(v.denominator)
def directional(direction):
    # All FP ops are nonnegative, both runs sharing exact term signs.
    with localcontext() as ctx:
        ctx.prec=96; ctx.rounding=direction
        angular=[posdec(F(FAC[2*i],4**i*FAC[i])) for i in range(M+N)]
        radial=[posdec(airyrad(n)/FAC[n]) for n in range(2*M+N)]
        Babs=[[posdec(abs(z)) for z in row] for row in B]
        Bsign=[[int(z<0) for z in row] for row in B]
        out=[]
        for n in range(1,N+1):
            rt=[radial[n+i:n+i+M] for i in range(M)]
            layer=[]
            for k in range(n+1):
                an1=angular[k:k+M];an2=angular[n-k:n-k+M]
                acc=[D(0),D(0)]
                for i in range(M):
                    ai=an1[i]; vv,ss,rr=Babs[i],Bsign[i],rt[i]
                    for j in range(M):
                        acc[ss[j]] += vv[j]*ai*an2[j]*rr[j]
                scale=posdec(F(25,2)*F(25,4)**n*F(comb(n,k),FAC[n]**2))
                pp,nn=(F(z*scale) for z in acc)
                layer.append((nn,pp) if n%2 else (pp,nn))
            out.append(layer)
        return out

p0,p1=directional(ROUND_FLOOR),directional(ROUND_CEILING)
S=10**70
def lfix(x): return (x.numerator*S)//x.denominator
def hfix(x): return -lfix(-x)
Z=(0,0)
P=[[Z for j in range(N)] for i in range(2*N+1)]
for n in range(1,N+1):
    for k in range(n+1):
        ev0,od0=p0[n-1][k]; ev1,od1=p1[n-1][k]
        l,h=lfix(ev0-od1),hfix(ev1-od0)
        assert l<=h and (h-l)<10
        P[N+2*k-n][n-1]=(l,h)
l,h=P[N+1][0]; P[N+1][0]=(l-S//2,h-S//2)

# Each P entry encloses the ordinary-power coefficient of
# u^N (normalized x-score error), with u=a², v=r².
def positive_monomial_to_bern(deg,l,h):
    a=[[comb(i,k)*l**(i-k)*(h-l)**k if k<=i else F(0)
         for i in range(deg+1)] for k in range(deg+1)]
    out=[]
    for j in range(deg+1):
        row=[]
        for i in range(deg+1):
            z=sum(a[k][i]*F(comb(j,k),comb(deg,k)) for k in range(min(i,j)+1))
            row.append((lfix(z),hfix(z)))
        out.append(row)
    return out
def apply_pos(M,Z):
    # Z is a matrix of signed true intervals. Weights in M are nonnegative.
    cols=len(Z[0]); n=len(Z)
    out=[]
    for m in M:
        z=[]
        for c in range(cols):
            lo=hi=0
            for i in range(n):
                x,y=Z[i][c]; a,b=m[i]
                lo+=(a if x>=0 else b)*x
                hi+=(b if y>=0 else a)*y
            z.append((lo//S,-((-hi)//S)))
        out.append(z)
    return out
def T(Z): return [list(z) for z in zip(*Z)]
def split_first(Z):
    D=[Z[0]]; E=[Z[-1]]
    while len(Z)>1:
        Z=[[((ll+rl)//2,-((-(lu+ru))//2)) for (ll,lu),(rl,ru) in zip(x,y)] for x,y in zip(Z,Z[1:])]
        D.append(Z[0]);E.append(Z[-1])
    return D,E[::-1]
BU=positive_monomial_to_bern(2*N,U0,U1)
BV=positive_monomial_to_bern(N-1,F(0),V)
bern=T(apply_pos(BV,T(apply_pos(BU,P))))

def ubound(Z,lo,hi):
    def div_v(A,depth):
        if not depth:
            return max(max(abs(l),abs(h)) for row in A for l,h in row)
        x,y=split_first(T(A))
        return max(div_v(T(x),depth-1),div_v(T(y),depth-1))
    def div_u(A,l,h,depth):
        if not depth: return F(div_v(A,4),S)/(l**N)
        x,y=split_first(A);m=(l+h)/2
        return max(div_u(x,l,m,depth-1),div_u(y,m,h,depth-1))
    return div_u(Z,lo,hi,3)

ec=F(75,2)**(2*M)/FAC[2*M]
eb=(5*amax*R/2)**(2*N+2)/(FAC[N+1]**2*R**2)
assert (F(75,2)**2 < (2*M+1)*(2*M+2)
        and (5*amax*R/2)**2 < (N+2)**2)
trunc=F(25,16)*W*((2*ec+ec**2)*(5*amax)**2/4+(1+ec)**2*eb)
e=ubound(bern,U0,U1)+trunc
print("x and y normalized second-moment adjoint error",float(e),"analytic truncation",float(trunc))
assert e<F(3276,10**10)
# Difference-over-sum uses D_true=2g/(1+g²), matrix ratio as in proof.
dg=4*e*(1+F(43,1000))/((1-2*e)*F(199,100))
assert dg < F(6867,10**10)
print("all equal-native-law shear gaps bounded by",float(dg))
