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
