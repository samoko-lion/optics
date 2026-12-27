# One authorized fixed a_L / mean-half smoothing chart verifier; no inputs.
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import factorial,comb
import json,sys
if hasattr(sys,"set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

N=80; PREC=64; kap=5
eps=F(1,10**10); anchor=F(51,50); amax=F(2553,2500)
J=(0,1,2,3,5,7,9,10,11,12); ref=12
cells=tuple((i,j) for j in range(3) for i in range(3))
baseR=tuple(F(j+2,4) for j in J)
meanR=tuple(r*(1-eps/2) for r in baseR)
assert J[-1]==ref and len(J)==10 and len(cells)==9
b=F(18)
assert F(18,5)**2>F(25,2) and F(kap,2)*(F(18,5)+anchor*max(baseR))<b and b*b<(N+1)**2
fac=[factorial(i) for i in range(2*N+3)]
T=F(25,16)*b**(2*N)/fac[N]**2
Hess=F(625,128)
M2=Hess*(anchor**2+anchor**(-2))/4
rho=tuple(M2*eps**2*r*r/8 for r in baseR)
c=F(1,160); alpha=F(100,51)
seed=[F(1,80)]*13
seed[2]=F(17,20)
assert sum(seed)==1 and min(seed)>c
cdf_low=seed[2]*F(59,100)**2+(1-seed[2])+4*eps+5*c
cdf_high=seed[2]-4*eps-5*c
assert cdf_low<F(1,2)<cdf_high

def I(n):
    return F(comb(2*n+2,n+1),(n+2)*(2*n+2)*4**(n+1))
assert I(0)==F(1,8) and I(1)==F(1,32)
def opcoef(n):
    return F(kap**2,2)*F(kap**2,4)**n*I(n)/fac[n]**2
def pmom(pos,k):
    a=F(pos)-F(1,2); z=F(pos)+F(1,2)
    return (z**(2*k+1)-a**(2*k+1))/(2*k+1)
pexact=[[pmom(j,k) for k in range(N)] for j in range(3)]
tes=[[[pexact[j][n-i]*comb(2*n,2*i) for i in range(n+1)]
      for n in range(N)] for j in range(3)]
binoms=[[comb(n,i) for i in range(n+1)] for n in range(N)]
emexact=[[F(fac[2*u]*fac[2*v],4**(u+v)*fac[u]*fac[v]*fac[u+v+1])*anchor**(2*(u-v))
          for v in range(N-u)] for u in range(N)]
cexact=[opcoef(n) for n in range(N)]
rpsexact=[[r**(2*k) for k in range(N)] for r in meanR]

def integrate(mode):
    with localcontext() as ctx:
        ctx.prec=PREC
        ctx.rounding=mode
        def pd(q):
            assert q>=0
            return D(q.numerator)/D(q.denominator)
        ten=[[[pd(q) for q in row] for row in X] for X in tes]
        em=[[pd(q) for q in row] for row in emexact]
        scales=[pd(q) for q in cexact]
        rps=[[pd(q) for q in row] for row in rpsexact]
        zero=D(0)
        ans=[]
        for j,k in cells:
            X=ten[j]; Y=ten[k]; co=[]
            for n in range(N):
                row=[zero]*(n+1)
                for i,choose in enumerate(binoms[n]):
                    YY=Y[n-i]
                    for u,xu in enumerate(X[i]):
                        w=xu*choose
                        eu=em[u]
                        for v,yv in enumerate(YY):
                            row[u+v]+=w*yv*eu[v]
                co.append(tuple(z*scales[n] for z in row))
            panel=[]
            for rp in rps:
                out=[zero,zero]
                for n,zs in enumerate(co):
                    out[n%2]+=sum((a*r for a,r in zip(zs,rp)),zero)
                panel.append(tuple(map(F,out)))
            ans.append(panel)
        return ans

def grid_lo(x,scale):
    return x.numerator*scale//x.denominator
def grid_hi(x,scale):
    return -((-x.numerator*scale)//x.denominator)
def show(x,d=30):
    s=10**d
    return "[%s,%s] x 10^-%s"%(grid_lo(x,s),grid_hi(x,s),d)
def mnorm(A):
    return max(sum(map(abs,r)) for r in A)
def matmat(A,B):
    BT=list(zip(*B))
    return [[sum(a*b for a,b in zip(r,c)) for c in BT] for r in A]
def matvec(A,v):
    return [sum(a*b for a,b in zip(r,v)) for r in A]
def augsolve(A,RHS):
    n=len(A)
    Z=[list(a)+list(b) for a,b in zip(A,RHS)]
    det=F(1)
    for k in range(n):
        p=max(range(k,n),key=lambda i:abs(Z[i][k]))
        if Z[p][k]==0: return None,F(0)
        if p!=k:
            det=-det
            Z[k],Z[p]=Z[p],Z[k]
        x=Z[k][k]; det*=x
        Z[k]=[a/x for a in Z[k]]
        for i in range(n):
            if i!=k:
                x=Z[i][k]
                Z[i]=[a-x*b for a,b in zip(Z[i],Z[k])]
    assert [r[:n] for r in Z]==[[F(i==j) for j in range(n)] for i in range(n)]
    return [r[n:] for r in Z],det
def gdiff(a,h):
    return 2*h*(2*a+h)/((1+a*a)*(1+(a+h)**2))

print("J80 radii geometry",anchor,J,ref,cells,flush=True)
print("mean-shrunk radii",*[str(z) for z in meanR],flush=True)
print("half-argument bound",b,"T80 outward",show(T,60),"M2",M2,flush=True)
print("rho_j outward x10^-60",json.dumps([[grid_lo(z,10**60),grid_hi(z,10**60)] for z in rho],separators=(",",":")),flush=True)
print("CDF low upper",cdf_low,"high lower",cdf_high,"coefficient minimum",min(seed)-c,flush=True)
directed_lo=integrate(ROUND_FLOOR)
directed_hi=integrate(ROUND_CEILING)
SCALE=10**60
packet=[]; mid=[]; rad=[]
for prow,qrow in zip(directed_lo,directed_hi):
    rpacket=[]; rm=[]; re=[]
    for (elo,olo),(ehi,ohi) in zip(prow,qrow):
        lower=elo-ohi-T; upper=ehi-olo+T
        assert 0<lower<=upper
        l,u=grid_lo(lower,SCALE),grid_hi(upper,SCALE)
        rpacket.append([l,u])
        rm.append(F(l+u,2*SCALE)); re.append(F(u-l,2*SCALE))
    packet.append(rpacket);mid.append(rm);rad.append(re)
assert len(packet)==9 and all(len(p)==10 for p in packet)
print("J80 probability interval packet x10^-60 (includes T80)",json.dumps(packet,separators=(",",":")),flush=True)

M=[[(1-eps)*(rr[j]-rr[-1]) for j in range(9)] for rr in mid]
E=[[(1-eps)*(rr[j]+rr[-1]+rho[j]+rho[-1]) for j in range(9)] for rr in rad]
ident=[[F(i==j) for j in range(9)] for i in range(9)]
Q,det=augsolve(M,ident)
print("chart midpoint determinant outward",show(det,95),flush=True)
if Q is None:
    print("DECISION UNRESOLVED SINGULAR MIDPOINT",flush=True); sys.exit(0)
assert matmat(Q,M)==ident
Qabs=[[abs(x) for x in r] for r in Q]
U0=matmat(Qabs,E)
theta0=mnorm(U0)
print("theta0 outward",show(theta0),flush=True)
if theta0>=1:
    print("DECISION UNRESOLVED THETA0 NOT BELOW ONE",flush=True); sys.exit(0)
q=mnorm(Q)/(1-theta0)
h=min(amax-anchor,c/(2*q*alpha*(9+18*c)))
assert h>0
Uh=matmat(Qabs,[[x+2*alpha*h for x in r] for r in E])
thetah=mnorm(Uh)
print("theta_h outward",show(thetah),flush=True)
if thetah>=1:
    print("DECISION UNRESOLVED THETAH NOT BELOW ONE",flush=True); sys.exit(0)
bvec=matvec(Qabs,[alpha*h]*9)
R=[[a-x for a,x in zip(i,u)] for i,u in zip(ident,Uh)]
out,rdet=augsolve(R,[[x] for x in bvec])
assert out is not None and rdet!=0
v=[r[0] for r in out]
assert matvec(R,v)==bvec and min(v)>=0
refdebit=sum(v)
print("componentwise correction upper outward",",".join(show(x,40) for x in v),flush=True)
print("reference correction upper outward",show(refdebit,40),flush=True)
if not max(v)<c or not refdebit<c:
    print("DECISION UNRESOLVED CORRECTION CAP",flush=True); sys.exit(0)
gg=gdiff(anchor,h)
assert gg>0 and anchor+h<=amax
print("exact q",q,flush=True)
print("exact h",h,"outward",show(h,45),flush=True)
print("analytic residual alpha*h outward",show(alpha*h,45),flush=True)
print("exact true reduced-shear gap",gg,"outward",show(gg,45),flush=True)
assert grid_lo(gg,10**45)>0
print("DECISION CERTIFIED POSITIVE MEAN-HALF FINITE TEMPLATE WIDTH",flush=True)
