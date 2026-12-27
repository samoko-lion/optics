# Prelocked B2 J54/64 exact attempt. Audit as inert text; importing executes it.
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import comb, factorial
from hashlib import sha256
import json

N=54; PREC=64; kap=5; eps=F(1,10**10)
a0,a1=F(51,50),F(5106,5000)
R=[F(i,4) for i in range(2,15)]
cells=((0,0),(1,0),(0,1),(1,1))
Jset=(0,2,6,10,12)
u=[F(i,10**11) for i in (3478654367,3478654367,17476504847,3478654367,3478654367,3478654367,3478654367,3478654367,3478654367,44258297114,3478654367,3478654367,3478654367)]
v=[F(i,10**11) for i in (9275910167,3478654367,3478654367,3478654367,3478654367,21222227006,10067310042,3478654367,3478654367,3478654367,3478654367,3478654367,28126663480)]
u[9]+=1-sum(u);v[12]+=1-sum(v)
assert sum(u)==sum(v)==1 and u[9]==F(44258297116,10**11) and v[12]==F(28126663482,10**11)
fac=[factorial(i) for i in range(2*N+3)]
def I(m): return F(comb(2*m+2,m+1),(m+2)*(2*m+2)*4**(m+1))
def cm(m): return F(kap**2,2)*F(kap**2,4)**m*I(m)/fac[m]**2
arg2=F(57,4)
tail=F(kap**2,16)*arg2**(2*N)/fac[N]**2
assert F(2122,1000)**2>F(9,2)
assert F(2122,1000)+a1*max(R)<2*arg2/kap
assert arg2*arg2<(N+1)**2 and tail<F(13,10**19)
def interval_even_moment(i,m):
    lo,hi=F(i)-F(1,2),F(i)+F(1,2)
    return (hi**(2*m+1)-lo**(2*m+1))/(2*m+1)

assert cm(0)==F(25,16) and I(1)==F(1,32)
assert F(kap**3,32)*a1*max(R)+F(22,7)<18
assert 16*(F(kap**3,32)*a1*max(R)+F(kap**2,16))<256
assert u[9]==F(44258297116,10**11) and v[12]==F(28126663482,10**11)

# Normal positions 2 and 3, tangential weighted position 4.
faces=((3,4),(2,4),(4,3),(4,2))
signs=(1,-1,-1,1)
def weighted_moment(n):
    return (F(3,2)**(2*n+2)-F(1,2)**(2*n+2))/(2*n+2)
assert weighted_moment(0)==1 and weighted_moment(1)==F(5,4)

def pos(v):
    assert v>=0
    return D(v.numerator)/D(v.denominator)

def integrate(a,rounding):
    with localcontext() as ctx:
        ctx.prec=PREC;ctx.rounding=rounding
        ap=[pos(a**(2*j)) for j in range(N)]
        am=[pos(a**(-2*j)) for j in range(N)]
        em=[[pos(F(fac[2*k]*fac[2*l],4**(k+l)*fac[k]*fac[l]*fac[k+l+1])) *
              ap[k]*am[l] for l in range(N-k)] for k in range(N)]
        ypanels = tuple(tuple(interval_even_moment(i,n) for n in range(N)) for i in (0,1))
        xpanels = list(ypanels)+[tuple(x**(2*n) for n in range(N)) for x in (F(1,2),F(3,2))]
        xpanels.append(tuple(weighted_moment(n) for n in range(N)))
        tensors=[[[pos(c[m-k]*comb(2*m,2*k)) for k in range(m+1)]
                  for m in range(N)] for c in xpanels]
        rr=[[pos(r**(2*n)) for n in range(N)] for r in R]
        scales=[pos(cm(n)) for n in range(N)]
        out={}; ctr={}
        for x,y in cells+faces:
            X,Y=tensors[x],tensors[y]
            coeff=[]
            for n in range(N):
                row=[D(0)]*(n+1)
                for i in range(n+1):
                    xs,ys=[a0*comb(n,i) for a0 in X[i]],Y[n-i]
                    for k,z in enumerate(xs):
                        sr=em[k]
                        for l,w in enumerate(ys):
                            row[k+l]+=z*w*sr[l]
                coeff.append([v*scales[n] for v in row])
            line=[]
            for pr in rr:
                pn=[D(0),D(0)]
                for n,co in enumerate(coeff):
                    pn[n%2]+=sum((z*pr[m] for m,z in enumerate(co)),D(0))
                line.append(tuple(map(F,pn)))
            out[x,y]=line
            if a==a0 and (x,y) in faces:
                pr=rr[0]
                ctr[x,y]=tuple(F(sum((z*pr[m] for m,z in enumerate(coeff[n])),D(0)))
                               for n in range(3))
        return out,ctr

def minus(x,y): return x[0]-y[1],x[1]-y[0]
def plus(x,y): return x[0]+y[0],x[1]+y[1]
def mul(c,x): return (c*x[0],c*x[1]) if c>=0 else (c*x[1],c*x[0])
def dot(w,intervals):
    o=(F(0),F(0))
    for wi,v in zip(w,intervals): o=plus(o,mul(wi,v))
    return o
def pad(v,t): return v[0]-t,v[1]+t
def mid(v): return (v[0]+v[1])/2
def ab(v): return max(map(abs,v))
def matinv(A):
    n=len(A); B=[row[:]+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for k in range(n):
        p=max(range(k,n),key=lambda i:abs(B[i][k]))
        assert B[p][k]!=0
        B[k],B[p]=B[p],B[k]
        z=B[k][k]; B[k]=[x/z for x in B[k]]
        for i in range(n):
           if i!=k:
               z=B[i][k];B[i]=[x-z*y for x,y in zip(B[i],B[k])]
    assert [row[:n] for row in B]==[[F(i==j) for j in range(n)] for i in range(n)]
    return [row[n:] for row in B]

def assemble(parts):
    assert len(parts)==4
    return mul(4,dot(signs,parts))

def make(a):
    lo,cl=integrate(a,ROUND_FLOOR)
    hi,ch=integrate(a,ROUND_CEILING)
    out={}
    for p in cells+faces:
        row=[]
        for (ev0,od0),(ev1,od1) in zip(lo[p],hi[p]):
            assert 0<=ev0<=ev1 and 0<=od0<=od1
            z=(ev0-od1-tail,ev1-od0+tail)
            assert 0<z[0]<=z[1] and z[1]-z[0]<F(1,10**17)
            row.append(z)
        assert len(row)==len(R)
        out[p]=row
    if a==a0:
        expected=(F(0),F(0),8*cm(2)*R[0]**2*(a**2-a**(-2)))
        for n,target in enumerate(expected):
            box=mul((-1)**n,assemble([(cl[p][n],ch[p][n]) for p in faces]))
            assert box[0]<=target<=box[1],("angle sentinel",n)
    else:
        assert not cl and not ch
    areas=[[(F(1),F(1))]*len(R)]+[[pad(z,18*eps) for z in out[p]] for p in cells]
    L=[pad(assemble([out[p][i] for p in faces]),256*eps) for i in range(len(R))]
    return areas,L

def canon(obj):
    if isinstance(obj,F): return str(obj)
    if isinstance(obj,(list,tuple)): return [canon(v) for v in obj]
    if isinstance(obj,dict): return {k:canon(v) for k,v in obj.items()}
    return obj
def encode(obj):
    return json.dumps(canon(obj),sort_keys=True,separators=(',',':'),ensure_ascii=True)
def digest(obj):
    return sha256(encode(obj).encode('ascii')).hexdigest()
def fmt(iv):
    z=10**13
    l=(iv[0].numerator*z)//iv[0].denominator
    h=-((-iv[1].numerator*z)//iv[1].denominator)
    return [l,h]

A0,L0=make(a0)
A1,L1=make(a1)
B=[[row[k] for k in Jset] for row in A1]
Q=matinv([[mid(z) for z in row] for row in B])
normQ=max(sum(map(abs,row)) for row in Q)
errB=max(sum((z[1]-z[0])/2 for z in row) for row in B)
assert normQ*errB<1
rr=[minus(dot(u,a),dot(v,b)) for a,b in zip(A0,A1)]
ub=normQ*max(map(ab,rr))/(1-normQ*errB)
oldcap=F(2645,10**8)
assert ub<oldcap and min(v)-oldcap>F(3,100)
lam=[sum(mid(L1[k])*Q[i][j] for i,k in enumerate(Jset)) for j in range(5)]
def reduce(A,L):
    return [minus(z,dot(lam,col)) for z,col in zip(L,zip(*A))]
l0=reduce(A0,L0)
l1=reduce(A1,L1)
deb=oldcap*sum(ab(l1[k]) for k in Jset)
r0=dot(u,l0)
r1=pad(dot(v,l1),deb)
gap=minus(r0,r1)
common=dot(lam,[dot(u,row) for row in A0])
world0=plus(common,r0)
world1=plus(common,r1)
assert all(z[0]<=z[1] for z in (gap,world0,world1))
decision=("POSITIVE" if gap[0]>0 else "NEGATIVE" if gap[1]<0 else "HOLD_ZERO_NOT_EXCLUDED")
print(encode({
    "decision":decision,"quantity":"pi times physical CCW C2 derivative per radian",
    "strategy":"single fixed pivot projection","area_pad":18*eps,"rotation_pad":256*eps,
    "weighted_face_tail":tail,"rotation_total_optical_tail":16*tail,
    "n":N,"decimal_precision":PREC,"endpoints":[a0,a1],"radii":R,"pivot":Jset,
    "source_constant_digest":digest([a0,a1,R,cells,Jset,u,v,eps]),
    "area_input_intervals_sha256":digest([A0,A1]),"rotation_input_intervals_sha256":digest([L0,L1]),
    "source_correction_reenclosure":ub,"projection_lambda":lam,"projected_correction_debit":deb,
    "world0":world0,"world1":world1,"world0_minus_world1":gap,
    "world0_display_1e13":fmt(world0),"world1_display_1e13":fmt(world1),
    "world0_minus_world1_display_1e13":fmt(gap),
}),flush=True)
