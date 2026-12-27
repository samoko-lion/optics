import hashlib
import json
import math
import sys
import warnings
from fractions import Fraction as F

sep = "\n!FARKAS5_INPUT_SPLIT!\n"
cache_bytes, target_line = sys.stdin.read().split(sep,1)
target_bytes = target_line[:-1] if target_line.endswith("\n") else target_line
sha = lambda b: hashlib.sha256(b.encode("ascii")).hexdigest()
cache_sha = "49b52c6067eddc5c25171f8e22c8871e668fc1866378240933824b5360133441"
target_sha = "e4fe515e04cbb8fbecd80adc0a3522f77ec4617c9530a86cb4938a403f375117"
assert sha(cache_bytes) == cache_sha and sha(target_bytes) == target_sha
cache = json.loads(cache_bytes)
target = json.loads(target_bytes)
assert cache["normalization"] == "pi times per-incident native probability, nominal unsmoothed uniform disk"
assert (cache["J"],cache["decimal_precision"],cache["dimensionless_cutoff"]) == (80,64,"5")
assert [F(v) for v in cache["shears"]] == [F(51,50),F(2553,2500)]
radii=[F(v) for v in cache["radii"]]
assert radii == [F(i,4) for i in range(2,15)]
S=int(cache["interval_endpoint_denominator"])
assert S==10**30
cells=[(i,j) for j in range(3) for i in range(3)]
assert [tuple(c) for c in cache["cells"]] == [(i,j) for j in range(4) for i in range(4)]
assert target["size"]==5 and [tuple(c) for c in target["cells"]]==cells
assert target["cache_sha256"] == cache_sha
zero,one,half=F(0),F(1),F(1,2)
Alo=[]; Ahi=[]
for i,j in cells:
    k=4*j+i
    left=cache["intervals_shear_cell_radius"][0][k]
    right=cache["intervals_shear_cell_radius"][1][k]
    assert len(left)==len(right)==13
    assert all(0<l<=u and u-l<10**13 for l,u in left+right)
    Alo.append([F(l,S) for l,u in left]+[F(-u,S) for l,u in right])
    Ahi.append([F(u,S) for l,u in left]+[F(-l,S) for l,u in right])
for side in (0,1):
    flux=[zero]*26
    flux[13*side:13*(side+1)] = [one]*13
    Alo.append(flux[:]); Ahi.append(flux[:])
A=[[ (l+u)/2 for l,u in zip(lr,ur)] for lr,ur in zip(Alo,Ahi)]
b=[zero]*9+[one,one]
assert A==[[F(v) for v in row[:-1]] for row in target["A_eq"]]
assert b==list(map(F,target["b_eq"]))
assert all(F(row[-1])==0 for row in target["A_eq"])
F_lo=[min(one,(F(59,100)/r)**2) for r in radii]
F_hi=[min(one,(F(7,5)/r)**2) for r in radii]
C=[]; d=[]
for side in (0,1):
    for vec,rhs in (([-v for v in F_lo],-half),(F_hi,half)):
        row=[zero]*26
        row[13*side:13*(side+1)]=vec
        C.append(row);d.append(rhs)
assert C==[[-F(v) for v in row[:-1]] for row in target["A_ub"][26:]]
assert d==[-F(v) for v in target["b_ub"][26:]]
assert all(F(row[-1])==1 for row in target["A_ub"][26:])
EPS=F(1,10**10)
assert F(500,135)<F(125,32)
assert F(125,32)*F(2553,2500)*max(radii)+F(22,7)<18
assert one/(one-EPS)**2-one<3*EPS
def jdump(v):
    return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=True)
base={"cache_sha256":cache_sha,"target_sha256":target_sha,"size":5,
      "variables_proposer":26,"closed_primal_columns":26,"equalities":11,"cdf_rows":4,
      "norm_constraint":"sum(y_plus)+sum(y_minus)+sum(eta)<=1","t":0}
try:
    import numpy as np
    import scipy
    from scipy.optimize import linprog
except ImportError as exc:
    print(jdump(dict(base,status="UNRESOLVED_SCIPY_UNAVAILABLE",message=str(exc))))
    sys.exit(0)
rows=[]
for col in range(26):
    v=[row[col] for row in A]
    rows.append([-x for x in v]+v+[row[col] for row in C])
rows.append([one]*26)
rhs=[zero]*26+[one]
obj=b+[-v for v in b]+[-v for v in d]
options={"presolve":True,"threads":1,"time_limit":60.0,"primal_feasibility_tolerance":1e-10,"dual_feasibility_tolerance":1e-10}
meta=dict(base,scipy=scipy.__version__,numpy=np.__version__,method="highs-ds",options=options)
try:
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result=linprog(np.asarray(obj,dtype=float),A_ub=np.asarray(rows,dtype=float),
                       b_ub=np.asarray(rhs,dtype=float),bounds=(0,None),method="highs-ds",options=options)
except Exception as exc:
    print(jdump(dict(meta,status="UNRESOLVED_PROPOSER_ERROR",message=str(exc))))
    sys.exit(0)
meta.update(solver_status=int(result.status),solver_success=bool(result.success),
            solver_message=str(result.message),nit=int(result.nit),
            warnings=[str(x.message) for x in caught])
if not result.success or result.x is None or not all(math.isfinite(float(x)) for x in result.x):
    print(jdump(dict(meta,status="UNRESOLVED_NO_FINITE_DUAL_PROPOSAL")))
    sys.exit(0)
wires=[repr(float(z)) for z in result.x]
v=list(map(F,wires))
y=[v[j]-v[11+j] for j in range(11)]
eta=v[22:]
assert len(eta)==4
meta.update(solver_objective=float(result.fun),decimal_split_proposal=wires,
            unshifted_y=list(map(str,y)),eta=list(map(str,eta)),
            rational_split_total=str(sum(v)),rational_signed_norm=str(sum(map(abs,y))+sum(eta)))
if min(eta)<0:
    print(jdump(dict(meta,status="UNRESOLVED_RATIONALIZED_ETA_NEGATIVE")))
    sys.exit(0)

dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def proof(label,epix,ecdf):
    def scores(yy):
        col=[]
        for j in range(26):
            physics=sum(q*(Alo[i][j] if q>=0 else Ahi[i][j])-abs(q)*epix
                        for i,q in enumerate(yy[:9]))
            flux=yy[9+j//13]
            cdf=sum(eta[i]*(C[i][j]+(ecdf if i//2==j//13 else zero)) for i in range(4))
            col.append(physics+flux-cdf)
        return col
    lows=scores(y)
    shift=[max(zero,-min(lows[:13])),max(zero,-min(lows[13:]))]
    yy=y[:9]+[y[9]+shift[0],y[10]+shift[1]]
    lower=scores(yy)
    for j in range(26):
        assert lower[j]==lows[j]+shift[j//13]
    rhs0=dot(y,b)-dot(eta,d)
    rhs1=dot(yy,b)-dot(eta,d)
    assert rhs1==rhs0+sum(shift)
    certified=min(lower)>=0 and rhs1<0
    return {"scope":label,"certified":certified,"pixel_tube":str(epix),"cdf_tube":str(ecdf),
            "unshifted_block_minima":[str(min(lows[:13])),str(min(lows[13:]))],
            "flux_shift":list(map(str,shift)),"y_shifted":list(map(str,yy)),
            "outward_column_lowers":list(map(str,lower)),"rhs_unshifted":str(rhs0),
            "rhs_shifted":str(rhs1),"rhs_shifted_decimal":float(rhs1),
            "strict_margin":str(-rhs1) if certified else None}
proofs=[proof("nominal_uniform_disks",zero,zero),
        proof("archived_smoothed_disks_with_common_floor",18*EPS,4*EPS)]
print(jdump(dict(meta,status="CERTIFIED_FINITE_ENDPOINT_TEMPLATE_EXCLUSION" if proofs[0]["certified"] else "UNRESOLVED_OUTWARD_GUARD",
                 proofs=proofs)))
