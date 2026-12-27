# Preregistered vertical outward test only: 54 terms, 64 Decimal digits.
# Constants transcribed as rationals from the sealed original endpoint fixture,
# not an import or execution of its checker. No optimization or input data.
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import comb, factorial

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
# Rectangle-to-face units, independent of profile and shear:
# area/line zeroth factors are unity; first face moment difference is -2,
# and the image-shift odd quotient coefficient is twice the face difference.
assert interval_even_moment(1,0)==F(1,2)**0==F(3,2)**0==1
assert cm(0)==F(25,16) and I(1)==F(1,32)
assert -2*cm(1)*(F(1,2)**2-F(3,2)**2)==F(625,64)

# Face gradient/peak debit covers the actual smoothed disks and common
# decreasing floor. Centered area debit is independently archived.
assert (F(kap**3,32)*a1*max(R)+F(22,7)) < 18
assert 4*F(kap**3,32)*a1*max(R)+F(kap**2,4) < 64
def pos(v):
    assert v>=0
    return D(v.numerator)/D(v.denominator)

# The finite loop has 8 geometries (4 rectangles and 4 unit-length line
# segments), each at two fixed shear endpoints and two rounding directions.
def integrate(a,rounding):
    with localcontext() as ctx:
        ctx.prec=PREC;ctx.rounding=rounding
        ap=[pos(a**(2*j)) for j in range(N)]
        am=[pos(a**(-2*j)) for j in range(N)]
        em=[[pos(F(fac[2*k]*fac[2*l],4**(k+l)*fac[k]*fac[l]*fac[k+l+1])) *
              ap[k]*am[l] for l in range(N-k)] for k in range(N)]
        ypanels = tuple(tuple(interval_even_moment(i,n) for n in range(N)) for i in (0,1))
        xpanels = list(ypanels)+[tuple(x**(2*n) for n in range(N)) for x in (F(1,2),F(3,2))]
        tensors=[[[pos(c[m-k]*comb(2*m,2*k)) for k in range(m+1)]
                  for m in range(N)] for c in xpanels]
        rr=[[pos(r**(2*n)) for n in range(N)] for r in R]
        scales=[pos(cm(n)) for n in range(N)]
        out={}
        for x,y in cells+((2,0),(3,0),(2,1),(3,1)):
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
        return out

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
def make(a):
    # Swap coordinates without swapping physical worlds or their profiles.
    l,r=integrate(1/a,ROUND_FLOOR),integrate(1/a,ROUND_CEILING)
    out={}
    for p in l:
        row=[]
        for (ev0,od0),(ev1,od1) in zip(l[p],r[p]):
            z=(ev0-od1-tail,ev1-od0+tail)
            assert 0<z[0]<=z[1] and z[1]-z[0]<F(1,10**17)
            row.append(z)
        out[p]=row
    # Transpose both worlds' centered cells back to the original row order.
    centers=[[(F(1),F(1))]*len(R)]+[[pad(z,18*eps) for z in out[y,x]] for x,y in cells]
    faces=[]
    for k in (0,1):
        faces.append([pad(mul(2,minus(a,b)),64*eps) for a,b in zip(out[2,k],out[3,k])])
    return centers,faces
def MM(Q,row):
    return [sum(row[i]*Q[i][j] for i in range(len(row))) for j in range(len(row))]
def classify(v):
    return "positive" if v[0]>0 else "negative" if v[1]<0 else "unresolved"
def fmt(iv):
    # Decimal display is not the proof. Fixed rational outward formatting.
    scale=10**13
    l=(iv[0].numerator*scale)//iv[0].denominator
    h=-((-iv[1].numerator*scale)//iv[1].denominator)
    return "[%s, %s] × 10^-13"%(l,h)

A0,L0=make(a0)
A1,L1=make(a1)
B=[[row[j] for j in Jset] for row in A1]
Q=matinv([[mid(x) for x in row] for row in B])
normQ=max(sum(map(abs,row)) for row in Q)
erB=max(sum((z[1]-z[0])/2 for z in row) for row in B)
assert normQ*erB<1
rr=[minus(dot(u,a),dot(v,b)) for a,b in zip(A0,A1)]
ub=normQ*max(map(ab,rr))/(1-normQ*erB)
# Re-enclosure pins the same archived normalized profile tube. Use its
# separately certified upper, slightly looser than the above enclosure.
oldcap=F(2645,10**8)
assert ub<oldcap and min(v)-oldcap>F(3,100)
print("verified archived centered right correction cap",fmt((0,ub)))
any_nonzero=False
for j in (0,1):
    lam=MM(Q,[mid(L1[j][k]) for k in Jset])
    def reduce(A,row):
        return [minus(z,dot(lam,c)) for z,c in zip(row,zip(*A))]
    l0,l1=reduce(A0,L0[j]),reduce(A1,L1[j])
    seed=minus(dot(u,l0),dot(v,l1))
    rem=oldcap*sum(ab(l1[k]) for k in Jset)
    exact=pad(seed,rem)
    direct=pad(minus(dot(u,L0[j]),dot(v,L1[j])),oldcap*sum(ab(L1[j][k]) for k in Jset))
    print("column",j,"full pi J_y difference (lambda enclosure)",fmt(exact),classify(exact))
    print("   direct enclosure",fmt(direct),classify(direct),
          "projected repair debit",fmt((F(0),rem)),"lambda_inf",float(max(map(abs,lam))))
    any_nonzero |= classify(exact)!="unresolved" or classify(direct)!="unresolved"
print("ENDPOINT DECISION", "NONZERO CONTRAST CERTIFIED" if any_nonzero else "UNRESOLVED IN FIRST PRECISION")
