"""Exact finite arithmetic checks only, no diffraction or data, Python stdlib."""
from fractions import Fraction as F

def ck(ok, label):
    if not ok:
        raise AssertionError(label)

def poly(*xs):
    return tuple(map(F, xs)) + (F(0),) * (9-len(xs))

def add(*ps):
    return tuple(sum(p[i] for p in ps) for i in range(9))

def scale(c, p):
    return tuple(F(c)*x for x in p)

def mul(p, q):
    a = [F(0)]*17
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            a[i+j] += x*y
    ck(not any(a[9:]), "polynomial degree overflow")
    return tuple(a[:9])

def ev(p,s):
    return sum(x*s**i for i,x in enumerate(p))

def rational_equal(a,b,c,d):
    return mul(a,d)==mul(c,b)

def delta(n,d):
    x,y,z = (ev(n,s)/ev(d,s) for s in (F(1,2),F(3,4),F(1)))
    return x-2*y+z

def det(m):
    a = [list(map(F,r)) for r in m]
    v=F(1)
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None: return F(0)
        if j!=i:
            a[i],a[j]=a[j],a[i];v=-v
        q=a[i][i];v*=q
        for j in range(i+1,len(a)):
            c=a[j][i]/q
            for k in range(i,len(a)):a[j][k]-=c*a[i][k]
    return v

ONE,S,Z=poly(1),poly(0,1),poly(0)
# a=target/eta and ad, dropping the positive normalization factor Z for throughput target.
# Construct from eta and d (represented by numerator/denominator).
def target_rows(eta,d,incident):
    en,ed=eta
    an,ad=(ed,en) if incident else (ONE,ONE)
    return [(an,ad)]+[(mul(an,n),mul(ad,q)) for n,q in d]
def test_target():
    aa=(S,ONE); da=[(Z,ONE),(Z,ONE)]
    bb=(ONE,poly(1,1)); db=[(S,poly(1,1)),(Z,ONE)]
    cases=[target_rows(aa,da,True),target_rows(aa,da,False),
           target_rows(bb,db,True),target_rows(bb,db,False)]
    expected=[[(ONE,S),(Z,ONE),(Z,ONE)],[(ONE,ONE),(Z,ONE),(Z,ONE)],
              [(poly(1,1),ONE),(S,ONE),(Z,ONE)],[(ONE,ONE),(S,poly(1,1)),(Z,ONE)]]
    for i,(a,b) in enumerate(zip(cases,expected)):
        for j,((n,q),(u,v)) in enumerate(zip(a,b)):
            ck(rational_equal(n,q,u,v),f"exact rational identity {i},{j}")
    ds=[[delta(*x) for x in row] for row in cases]
    ck(ds==[[F(1,3),0,0],[0,0,0],[0,0,0],[0,F(-1,42),0]],"target nonspan witnesses")
    for i in (1,2):
        ck(all(v==ONE and not any(u[2:]) and rational_equal(n,q,u,v) for (n,q),(u,v) in zip(cases[i],expected[i])),f"case {i} exact affine")
    print("PASS TARGET_SPAN A=NO/YES B=YES/NO DELTAS=1/3,-1/42")

D=poly(1,0,2,0,1)
L=F(5601,4507); E=F(1,1200)
cells=[(s,k) for s in (1,-1) for k in (0,1,2,3,"r")]
def v(s,k,j): return s**(j%2)*(24*(k==j)-2)
def raw_col(s,k,perturb=False):
    f=[v(s,k,0)+v(s,k,1),v(s,k,1)+v(s,k,2),v(s,k,3)-L*v(s,k,0)]
    f.append(-sum(f))
    if perturb:
        q=F(v(s,k,0),10); f[0]+=q; f[3]-=q
    return [F(1,4)+E*x for x in f]
def raw_rows(s):
    base=[add(scale(F(1,12),D),scale(F(s**(j%2),24),poly(*([0]*j+[1])))) for j in range(4)]
    return base+[add(D,scale(-1,add(*base)))]
def effective(s,perturb=False):
    hs=raw_rows(s)
    return [add(*(scale(raw_col(s,k,perturb)[i],h) for k,h in zip((0,1,2,3,"r"),hs))) for i in range(4)]
def dot(l,p):return sum(a*b for a,b in zip(l,p))
def test_private():
    for s in (1,-1):
        hs=raw_rows(s)
        ck(add(*hs)==D,"original H rows sum D")
        for j in range(4):
            got=add(*(scale(v(s,k,j),h) for k,h in zip((0,1,2,3,"r"),hs)))
            ck(got==poly(*([0]*j+[1])),f"original score polynomial {s},{j}")
    ps=[poly(1,1),poly(0,1,1),poly(-L,0,0,1)]
    ps.append(scale(-1,add(*ps)))
    mat=[raw_col(*cell) for cell in cells]
    for c,col in enumerate(mat):
        ck(sum(col)==1 and all(F(1,8)<x<F(3,8) for x in col),f"Q column {c}")
    ck(min((v,i,cells[c]) for c,col in enumerate(mat) for i,v in enumerate(col))==((262-2*L)/1200,3,(1,1)),"min column")
    ck(max((v,i,cells[c]) for c,col in enumerate(mat) for i,v in enumerate(col))==((346-2*L)/1200,3,(-1,1)),"max column")
    expected=[add(scale(F(1,4),D),scale(E,p)) for p in ps]
    got=effective(1)
    ck(got==expected==effective(-1),"both signs effective rows")
    ck(add(*got)==D,"effective total")
    ck(det([list(p[1:5]) for p in ps[:3]+[D]])==1,"basis rank minor")
    ck(det([list(p[1:5]) for p in got])==E**3,"effective rank minor")
    ell=(1,-1,1,L,-3)
    ck(all(dot(ell,p)==0 for p in got),"tuned annihilator")
    a1,a2,a3=F(-1,6),F(-1,40),F(-1,112)
    a=-a2/a1; beta=a3-a2*a2/a1; gamma=a2-a1*a1; delta0=a3-a1*a2; b=-delta0/gamma
    ck((a,beta,gamma,delta0,b)==(F(-3,20),F(-29,5600),F(-19,360),F(-11,840),F(-33,133)),"cusp algebra")
    ck(L==(3*(a+a1)-b)/(a+b+a1),"tuned L")
    u=F(1)
    ck((ell[1],ell[2],ell[4])==(-u,u*u,-1-2*u*u) and b*u**4+(a+b+a1)*u*ell[3]==(a+a1)*(1+2*u*u),"locus equation")
    ck(mul(D,poly(0,0,1))==poly(0,0,1,0,2,0,1),"Dd1")
    ck(mul(D,poly(0,0,0,0,1))==poly(0,0,0,0,1,0,2,0,1),"Dd2")
    for c in cells:
        p=raw_col(*c,True)
        ck(sum(p)==1 and all(F(1,8)<x<F(3,8) for x in p),"perturbed Q column")
    pert=effective(1,True)
    ck(pert==effective(-1,True) and add(*pert)==D,"perturbed effective total/sign")
    ck(pert[0]==add(got[0],scale(E/10,ONE)) and pert[3]==add(got[3],scale(-E/10,ONE)) and pert[1:3]==got[1:3],"perturbed rows")
    lp=(1,F(-11,10),F(11,10),L,F(-16,5))
    ck(det([list(p[1:5]) for p in pert])==E**3 and all(dot(lp,p)==0 for p in pert),"perturbed basis rank/annihilator")
    ck(lp[2]-lp[1]**2==F(-11,100),"off-locus residual")
    print("PASS PRIVATE4 POSITIVE_COLUMNS=10 SCALAR_RANK=4 TUNED=YES PERTURBED_RESIDUAL=-11/100")
def test_records():
    hit=dict(zip(cells,map(lambda x:F(x,100),(1,2,3,4,5,6,7,8,10,9))))
    miss=F(45,100)
    ck(sum(hit.values())==F(55,100) and sum(hit.values())+miss==1,"input fixture normalization")
    fixed=[hit[c] for c in cells if c[1]!="r"]+[hit[1,"r"]+hit[-1,"r"]]
    ck(fixed[-1]==F(14,100) and len(fixed)==9 and sum(fixed)+miss==1,"fixed9")
    priv=[sum(raw_col(*c)[i]*p for c,p in hit.items()) for i in range(4)]
    expect=[F(55,400)+F(x)/120000 for x in (-12,84,-94-58*L,22+58*L)]
    ck(priv==expect and sum(priv)+miss==1,"private4 fixture")
    plus={(1,k) for k in (0,1,2,3,"r")}
    masks=[plus,plus-{(1,1)}|{(-1,1)},plus-{(1,3)}|{(-1,3)},{(1,0),(-1,0)},{(1,2),(-1,2)}]
    first=[sum(hit[c] for c in g) for g in masks];second=[sum(hit.values())-p for p in first]
    ck(first==[F(x,100) for x in (15,20,21,7,11)] and second==[F(x,100) for x in (40,35,34,48,44)],"announced masks")
    joint=[p/5 for a,b in zip(first,second) for p in (a,b,miss)]
    pooled=[p/5 for a,b in zip(first,second) for p in (a,b)]+[miss]
    ck(len(joint)==15 and len(pooled)==11 and sum(joint)==sum(pooled)==1 and sum(joint[2::3])==miss,"announced setting/MISS ledger")
    singles=[{c} for c in cells[:-1]]
    full_mark=[sum(hit[c] for c in g) for g in singles]
    ck(sum(hit.values())-sum(full_mark)==hit[cells[-1]],"full-law singleton residual")
    q=[p/9 for r in full_mark for p in (r,sum(hit.values())-r,miss)]
    qp=[p/9 for r in full_mark for p in (r,sum(hit.values())-r)]+[miss]
    ck(len(q)==27 and len(qp)==19 and sum(q)==sum(qp)==1,"9 setting ledger")
    print("PASS RECORDS STATIC=10 PRIVATE=5 ANNOUNCED5=15/11 FULL_LAW9=27/19")
if __name__=="__main__":
    test_target()
    test_private()
    test_records()
