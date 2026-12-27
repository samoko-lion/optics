# Exact finite-stamp aperture comparison under a broad radial source prior

**Decision.** Under the same explicitly ideal Airy optics/known photometry, broad physical radial class and aligned reduced-shear interval, a centered **3×3** detector can yield **identical complete native laws at the interval's two endpoints**, while **15×15** guarantees that any identical-law pair is separated by less than **6.867×10^-7** in true reduced shear. The 3×3 gap is exactly the allowed interval width, **.00117529023184516**, over 1700 times the larger-stamp upper. The earlier 3×3 result (4.90×10^-5 pair and larger-gap exclusion) used a much narrower nine-template polynomial profile cone; that exclusion does not survive relaxation to smooth monotone radial profiles. This is a noisy-law **identification-width** contrast, not a claim of finite-count precision, galaxy shear calibration, validated hardware, survey-level performance, or a preference between spectral instruments.

## Shared contract and size bounds

Pixels are square exact top hats, pitch .10 arcsec, registered origin at a pixel center, same known monochromatic unobscured circular-pupil Airy PSF with dimensionless radian cutoff p k_c=5 and no varying PSF/selection. Assume known total source flux, not just fitted per-pixel flux. For the upper bound retain full unsaturated native counts, or a calibrated native record whose mean is an injective known function of the latent mean (for example count plus independent read noise of known finite mean with nonzero calibrated gain). A common but censoring or erasing read kernel alone does not suffice for the upper. The lower alias survives arbitrary common downstream noise or coarsening. Input source density is nonnegative, intrinsically fully radial with \(r\le.35\) arcsec, and half-light radius between .059 and .140 arcsec; strict smooth monotone sources are allowed. Source populations may be deterministic radial profiles. Use aligned area-preserving S(a)=diag(a,1/a), \(a\in[1.0200,1.0212]\), conventional reduced shear g(a)=(a²−1)/(a²+1)>0. No other shear directions or orientation/registration uncertainty included. Only the fixed rectangular native stamp is recorded; no independent pixels from outside it enter either proof.

We work in pitch units henceforth. The known Airy OTF is H(s)=(2/π)(acos s−s sqrt(1−s²)) for 0≤s≤1, zero beyond. Its moments \(I_n=\int_0^1H(s)s^{2n+1}ds=C_{n+1}/[(2n+2)4^{n+1}]\) are rational (Catalan C from a beta integral after integrating H′). Each score uses **π-scaled** unit-incident native mean, only for arithmetic convenience. Reflection makes each measured quadrant class equivalent to any reflected representative; nothing is reconstructed for free from crossing an aperture boundary.

## 3×3: full interval width attained even for smooth monotone sources

Use 13 unit-flux uniform discs of radii R/p=.5,.75,…,3.5. First replace every disc by a common normalized, smooth-in-radius average over R(1−εt), 0<t<1, ε=10^-10, with a density infinitely flat at both interval endpoints. Add to every template a common ε fraction of a normalized, smooth, strictly decreasing radial reference of radius 3.5 (replace fraction ε of the smoothed template). This yields C∞ intrinsic profiles strictly decreasing throughout the source support: the smoothed steps contribute no positive derivatives and the common floor contributes a strict negative derivative away from the origin. Support cap remains exact, half-light constraints stay strict, and both worlds use the same template family. The unsmoothed-disc row moments are exact, \(E[X_1^{2k}X_2^{2l}]=R^{2(k+l)}(2k)!(2l)!/[4^{k+l}k!l!(k+l+1)!]\). Four native means plus the unit-flux row are computed with the finite Airy/Bessel expansion and directed-decimal plus rational tail checks. Average translations and the common floor cost at most 18ε per π-scaled pixel entry. Each source CDF changes by at most 4ε from these smoothings; the code uses strict CDF tests at .59 and 1.4 pitch units after allowing for the exact weight correction.

For independently fixed endpoints a0 and a1, exact outward intervals bound the initial rational-weight mismatch. A verified five-column pivot and inverse perturbation bound certify that a real correction of infinity norm ≤2.64403×10^-5 to the second mixture weights makes all augmented rows exactly equal, preserving every component weight above .03476. Explicitly, for midpoint inverse Q of the correction block, ||Q||∞ ||B−B_mid||∞<1, and the correcting shifts are the unique exact linear solution on that block (the code certifies its existence, not just small residual). Flux equality makes those shifts sum to zero. Every individual native pixel, total lost/unrecorded flux, and any common independently calibrated downstream law therefore match. The exact shared captured fraction is around **49.88%**, with π times fraction enclosed in [1.5670114378,1.5670114704] (outward at displayed precision); this pair is not evidence under a different prior requiring substantially higher 3×3 captured fraction. Since shear endpoints exhaust the specified range, the maximum equal-law gap within it is attained. This also gives fixed-pair noiseless/any-photon minimax reduced-shear RMS half-gap ≈.00058764512. It is not a claim outside the specified shear interval.

## 15×15: optimizer-independent continuum upper using just native rows

Construct a signed native score w_X on fixed pixels, and w_Y by transposing its pixel coordinates. No labels or additional latent detections. Let \(\mathcal K(a,r)\) be the vector of **π times** predicted unit-flux pixel probabilities from a circular intrinsic source shell of radius r; \(\mathcal K(a,0)=\mathcal K_0\) is the known point-source mean, independent of a. The two scores use the affine term \(-w\cdot\mathcal K_0\), which is legitimate only with the stated known normalization. For all r∈[0,3.5] and all a∈[1/1.0212,1.0212], the verifier certifies
\[
\left|\frac{w_X\cdot[\mathcal K(a,r)-\mathcal K_0]}{r^2}-\frac{a^2}{2}\right| \le e,\qquad
e<3.276\times10^{-7}.
\]
The shell r=0 means the continuous divided limit. The same bound for Y follows by exact x↔y symmetry, replacing a by 1/a. Thus for **any** nonnegative radial unit-flux profile supported in this radius, not only monotone disc mixtures, with intrinsic \(M_2=E[r^2]>0\), the two measured affine scores X,Y equal \(M_2(a^2/2,a^{-2}/2)\) componentwise to error at most \(e M_2\). The known radial profile or M_2 itself is not supplied as data. The half-light lower bound is unnecessary for exact equality except excluding a point source, but it supplies \(M_2\ge(.59)^2/2\) for a perturbed-data bound.

If two complete native laws are identical, equality of the calibrated means gives the same ratio D=(X−Y)/(X+Y). Its model ideal is \(D_a=(a^2-a^{-2})/(a^2+a^{-2})=2g/(1+g^2)\). Per world \(|D-D_a|\le 2e(1+.043)/(1-2e)\), since |D_a|<.043 and ideal normalized sum ≥1. On the stipulated g interval, dD_a/dg>1.99. Triangle and inverse-Lipschitz therefore give \(|g-g'|\le 4e(1+.043)/[(1-2e)1.99]<6.867×10^{-7}\). This applies to every pair in the interval, not just a known baseline or a finite profile grid. It is an upper on exact equivalence, not a proof of point identification.

### Why the continuum fit is a certificate

The PSF integral separates the symmetric pixel part into angular cosines and source J_0(5s r |S(a)u|). Expand each spatial cosine through index M−1 (M=64), and expand [J_0−1]/r² through n=N (N=34). Because the physical k and detector coordinates are bounded, cosine remainder \(\tau_c=(75/2)^{2M}/(2M)!\), radial remainder \(\tau_r=(5a_{\max}R/2)^{2N+2}/[((N+1)!)^2 R^2]\) are uniform in the box (radius-normalized worst at R). The Airy spectral mass constant is 25/16 and \(|(J_0-1)/r^2|\le(5a_{\max})^2/4\). Therefore total truncation is at most \((25/16)\|w\|_1[(2\tau_c+\tau_c^2)(5a_{\max})^2/4+(1+\tau_c)^2\tau_r]\), expected replay <4.878×10^-11. Multiply the remaining Laurent polynomial error in u=a² and v=r² by u^N to get an ordinary signed bivariate polynomial. The analytically integrated coefficient from j,k angular exponents uses \(\int \cos^{2j}\theta\sin^{2k}\theta\,d\theta/(2π)=(2j)!(2k)!/[4^{j+k}j!k!(j+k)!]\), combined with I_n and exact pixel spatial moments. Signed terms are split into positive piles using directed 96-digit Decimal arithmetic; all conversion and Bernstein operations are outward integer intervals. Transform to tensor Bernstein coefficients on the closed u/v box, de Casteljau subdivide that box, bound the polynomial by the convex hull of enclosed coefficients on **every** rectangle, then divide by the lower value of u^N there. There is no reliance on optimizer tolerance, finite-node interpolation without remainder, or floating Airy quadrature. Code reports final normalized enclosure 3.275179624140467×10^-7 and applied g-gap upper 6.86636097606187×10^-7; strict rational fences in the script carry the claims.

## What a real or finite-photon claim would additionally require

The native l1 score norm is about 300; small rigorous noiseless profile approximation does not imply a low-variance or stable survey estimator. With calibrated score errors or two-vector normalized native mean disagreement bounded per channel by δ, each projected score changes by at most π||w||_1δ. Using known half-light lower bound, a sufficient perturbed ratio bound adds at most \(2.088\,\pi\|w\|_1\delta/[(1-2e)(.59)^2/2]\) in D units for two same-normalization records with per-channel mismatch δ; divide by 1.99 to translate to g. A *per-channel* uncertainty of 10^-9 per incident photon thus already contributes order 6×10^-6 in the worst sufficient fence, and it should not be mistaken for a required individual pixel tolerance if a narrower independent **projected** calibration is available. For raw independent shot noise alone, score variance at mean incident N would be \(\pi^2\sum_j w_j^2 K_j^\mathrm{prob}/N\); read, normalization, registration, pixel transport/finite spectral passband, masks and PSF uncertainties add separate terms and were not certified. The operator knows the support radius and phase exactly; actual spectra, tails, dither and hardware are not bound here. Strong proof of aperture information, weak justification for headline instrument changes.

## Two standalone exact-certificate replays

First fence is the broad 3×3 endpoint alias, not the prior nine-template polynomial fixture. Second fence is the independent 15×15 adjoint upper. Both use only the standard library.

```python
from fractions import Fraction as F
from decimal import Decimal as D, localcontext, ROUND_FLOOR as DOWN, ROUND_CEILING as UP
from math import comb, factorial

J = 54                          # sum n = 0,...,J-1
a0, a1 = F(51,50), F(5106,5000)
aC, h = F(5106,5000), F(1,100000)
radius = [F(i,4) for i in range(2,15)]
cells = ((0,0),(1,0),(0,1),(1,1))
fac = [factorial(i) for i in range(2*J+2)]
zeros = F(0)
coef = [F(25,2)*F(25,4)**n*F(comb(2*n+2,n+1), (n+2)*(2*n+2)*4**(n+1)*fac[n]**2) for n in range(J)]
tail = F(25,16)*F(57,4)**(2*J)/fac[J]**2
assert F(57,4)**2 < (J+1)**2 and F(2122,1000)+aC*radius[-1] < F(57,10)
assert F(2122,1000)**2 > F(9,2) and tail < F(13,10**19)

def dec(v):
    return D(v.numerator)/D(v.denominator)

# Every operation in the directed approximation is positive (separate even/odd).
def directed(a, rounding):
    with localcontext() as ctx:
        ctx.prec=64; ctx.rounding=rounding
        ap=[dec(a**(2*k)) for k in range(J)]
        am=[dec(a**(-2*k)) for k in range(J)]
        sr = [[dec(F(fac[2*k]*fac[2*l],4**(k+l)*fac[k]*fac[l]*fac[k+l+1]))*ap[k]*am[l] for l in range(J-k)] for k in range(J)]
        M={}
        for i0 in (0,1):
            px = [((F(i0)+F(1,2))**(2*n+1)-(F(i0)-F(1,2))**(2*n+1))/(2*n+1) for n in range(J)]
            M[i0]=[[dec(comb(2*i,2*k)*px[i-k]) for k in range(i+1)] for i in range(J)]
        powers = [[dec(R**(2*m)) for m in range(J)] for R in radius]
        scale = [dec(z) for z in coef]
        answer=[]
        for i0,j0 in cells:
            X,Y=M[i0],M[j0]
            Q=[[D(0) for _ in range(n+1)] for n in range(J)]
            for n in range(J):
                qi=Q[n]
                for i in range(n+1):
                    xs,ys=[q*comb(n,i) for q in X[i]],Y[n-i]; lim=n-i+1
                    for k,x in enumerate(xs):
                        s=sr[k]
                        for l in range(lim):
                            qi[k+l] += x*ys[l]*s[l]
                for m in range(n+1): qi[m] *= scale[n]
            row=[]
            for r in powers:
                eo=[D(0),D(0)]
                for n,q in enumerate(Q):
                    eo[n%2] += sum((x*r[m] for m,x in enumerate(q)),D(0))
                row.append(tuple(map(F,eo)))
            answer.append(row)
        return answer

def operator(a):
    lo,hi=directed(a,DOWN),directed(a,UP)
    op=[[(F(1),F(1))]*len(radius)]
    for r in range(len(cells)):
        row=[]
        for c in range(len(radius)):
            ev0,od0=lo[r][c]; ev1,od1=hi[r][c]
            z=(ev0-od1-tail,ev1-od0+tail)
            assert 0<z[0] <= z[1] and z[1]-z[0] < F(1,10**17)
            row.append(z)
        op.append(row)
    return op

def sm(v,w):
    return sum(vv*ww for vv,ww in zip(v,w))
def av(A,x):
    return [(sm(x,(u[0] for u in row)),sm(x,(u[1] for u in row))) for row in A]
def signed(v,r):
    return (sum(vv*row[0 if vv>=0 else 1] for vv,row in zip(v,r)),
            sum(vv*row[1 if vv>=0 else 0] for vv,row in zip(v,r)))
def column(A,j):
    return [row[j] for row in A]

def inv(B):
    n = len(B); C=[row[:]+[F(i==j) for j in range(n)] for i,row in enumerate(B)]
    for k in range(n):
        i=max(range(k,n),key=lambda i:abs(C[i][k]))
        assert C[i][k]!=0
        C[k],C[i]=C[i],C[k]
        z=C[k][k]; C[k]=[v/z for v in C[k]]
        for i in range(n):
            if i!=k:
                z=C[i][k]; C[i]=[a-z*b for a,b in zip(C[i],C[k])]
    assert [row[:n] for row in C]==[[F(i==j) for j in range(n)] for i in range(n)]
    return [row[n:] for row in C]

A0,A1=(operator(a) for a in (a0,a1))
u=[F(i,10**11) for i in (3478654367,3478654367,17476504847,3478654367,3478654367,3478654367,3478654367,3478654367,3478654367,44258297114,3478654367,3478654367,3478654367)]
v=[F(i,10**11) for i in (9275910167,3478654367,3478654367,3478654367,3478654367,21222227006,10067310042,3478654367,3478654367,3478654367,3478654367,3478654367,28126663480)]
u[9]+=1-sum(u);v[12]+=1-sum(v)
def dsz(p,q): return max(abs(p[0]-q[1]),abs(p[1]-q[0]))
# Also certifies smoothed disks and an independently common strictly
# decreasing radial baseline of weight epsilon (same for every template).
epsilon=F(1,10**10)
entry=18*epsilon
assert F(125,32)*a1*radius[-1]+F(22,7)<18
rbound=max(dsz(p,q) for p,q in zip(av(A0,u),av(A1,v)))+2*entry
jset=(0,2,6,10,12)
B0=[[(row[j][0]+row[j][1])/2 for j in jset] for row in A1]
Q=inv(B0)
qbound=max(sum(map(abs,row)) for row in Q)
berr=max(sum((row[j][1]-row[j][0])/2 + (entry if r else 0) for j in jset)
          for r,row in enumerate(A1))
assert qbound*berr<1
ub=qbound*rbound/(1-qbound*berr)
assert ub<F(2645,10**8)
assert min(u)>F(3,100) and min(v)-ub>F(3,100)
assert 1/(1-epsilon)**2-1 < 3*epsilon
for b,rad,spread in ((u,F(59,100),0),(u,F(7,5),0),(v,F(59,100),5*ub),(v,F(7,5),5*ub)):
    cdf=sm(b,[min(F(1),rad**2/R**2) for R in radius])
    if rad<1: assert cdf+spread+4*epsilon<F(1,2)
    else: assert cdf-spread-4*epsilon>F(1,2)
g=lambda a:(a*a-1)/(a*a+1)
assert F(11752,10**7)<g(a1)-g(a0)<F(11753,10**7)
mass=signed([F(1),F(2),F(2),F(4)],av(A0,u)[1:])
print("3x3 matched capture pi times fraction enclosing endpoints",float(mass[0]-9*entry),float(mass[1]+9*entry))
print("3x3 exact endpoint shear gap",float(g(a1)-g(a0)),"correction bound",float(ub),"min weight",float(min(v)-ub))
```

```python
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
```
