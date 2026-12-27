# Inert producer body. Do not import or execute without a later explicit GO.
if __name__ != "__main__" or type(globals().get("MIDPOINT_PRODUCER_PIN")) is not dict:
    raise SystemExit("HOLD: authenticated producer context required")
_pin=globals()["MIDPOINT_PRODUCER_PIN"]
if set(_pin)!={"source_sha256","source_bytes"} or type(_pin["source_bytes"]) is not int or _pin["source_bytes"]<=0 or type(_pin["source_sha256"]) is not str or len(_pin["source_sha256"])!=64 or any(x not in "0123456789abcdef" for x in _pin["source_sha256"]):
    raise SystemExit("HOLD: malformed authenticated producer pin")

from fractions import Fraction as F
from math import comb, factorial, lcm
from hashlib import sha256
import json
import sys

ONE=F(1)
ZERO=F(0)
RADIUS=F(1671,2000)
SUPPORT=F(209,250)
A_L=F(51,50)
A_H=F(2553,2500)
BETA=F(5,2)
Z=F(22)
PI_KERNEL_ALLOWANCE=F(1,10**13)
PI_MACHIN_TERMS=36
FROZEN_ROWS_SHA="6ed3fb4c4c4bfd49e23724e14bf75dfbb7613c48cbb1417c07c2c34d6fd2f8f8"
FROZEN_ROWS_LITERAL='[[0,0,-24690975456],[0,1,-49559378546],[0,2,-51420105854],[0,3,-50424005937],[0,4,-50823724579],[0,5,-121453418781],[1,0,-43242962164],[1,1,-85293585657],[1,2,-80995486978],[1,3,-86645130799],[1,4,-98988263282],[2,0,-19874618479],[2,1,-47243335618],[2,2,-48740671961],[2,3,-24582320863],[2,4,-1382127339],[2,7,-48330869300],[3,0,864092623],[3,1,54899008789],[4,0,24068481922],[4,1,180382655540],[4,2,171145995526],[4,3,68017042383],[4,5,68833827994],[5,0,87930000074],[5,1,240908824617],[5,2,474438896149],[5,3,93608401290],[5,4,46881113941],[6,0,69119386184],[6,1,477742691530],[6,2,7468599844]]'
LOCKED_NATIVE_LABELS=((0,0),(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(1,0),(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(2,0),(2,1),(2,2),(2,3),(2,4),(2,5),(2,6),(2,7),(3,0),(3,1),(3,2),(3,4),(3,5),(4,0),(4,1),(4,2),(4,3),(4,5),(5,0),(5,1),(5,2),(5,3),(5,4),(6,0),(6,1),(6,2),(7,2))

def must(ok,msg):
    if not ok:
        raise SystemExit("HOLD: "+msg)


def optical_identity():
    raw=FROZEN_ROWS_LITERAL.encode("ascii")
    must(len(raw)==596 and sha256(raw).hexdigest()==FROZEN_ROWS_SHA,
         "frozen native row identity")
    w=json.loads(raw)
    must(len(w)==32 and all(type(i) is int and type(j) is int and type(v) is int and v!=0
                            for i,j,v in w),"frozen native row types")
    S={(i,j) for i,j,_ in w}
    J=S|{(j,i) for i,j in S}
    must(len(S)==32 and len(S&{(j,i) for i,j in S})==23 and len(J)==41,
         "native support cardinalities")
    must(tuple(sorted(J))==LOCKED_NATIVE_LABELS,"immutable physical x-then-y order")
    must(max((F(x)+F(1,2))**2+(F(y)+F(1,2))**2
             for x,y in LOCKED_NATIVE_LABELS)==F(125,2),"native far-corner radius")
    must(F(791,100)**2>F(125,2) and A_H*SUPPORT<F(86,100)
         and BETA*(F(791,100)+F(86,100))<Z and RADIUS<=SUPPORT,
         "global argument bound")


def choose_bessel_cutoff():
    # Terms 0,...,m-1; m is the first order passing the one fixed majorant.
    q=Z*Z/4
    term=ONE
    for m in range(49):
        ratio=q/F((m+1)*(m+2))
        if ratio<ONE:
            e=term/(ONE-ratio)
            err_pi=(BETA*BETA/4)*e*(2+e)
            if err_pi<=PI_KERNEL_ALLOWANCE:
                must(m>0,"positive cutoff")
                return m,ratio,e,err_pi
        term*=ratio
    raise SystemExit("HOLD: analytic cutoff guard failed")


def atan_bracket(d):
    n=PI_MACHIN_TERMS
    S=sum((F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(n)),ZERO)
    step=F((-1)**n,(2*n+1)*d**(2*n+1))
    return min(S,S+step),max(S,S+step)


def pi_bounds():
    l5,u5=atan_bracket(5)
    l239,u239=atan_bracket(239)
    lo=16*l5-4*u239
    hi=16*u5-4*l239
    must(3<lo<hi<F(22,7),"Machin outward pi interval")
    return lo,hi


def coeffs(m):
    # Exactly the square of the truncated amplitude, in powers of distance^2.
    scale=BETA*BETA/4
    c=[F((-1)**k,factorial(k)*factorial(k+1))*scale**k for k in range(m)]
    d=2*(m-1)
    k=[ZERO for _ in range(d+1)]
    for i,u in enumerate(c):
        for j,v in enumerate(c):
            k[i+j]+=u*v
    return [scale*x for x in k]


def clear_table(rows):
    d=1
    for row in rows:
        for q in row:
            d=lcm(d,q.denominator)
    return [[q.numerator*(d//q.denominator) for q in row] for row in rows],d


def pixel_axis_moment(label,k):
    t=2*k+1
    return F((2*label+1)**t-(2*label-1)**t,t*2**t)


def axes(d):
    labels=tuple(sorted({v for key in LOCKED_NATIVE_LABELS for v in key}))
    vals=[[pixel_axis_moment(x,k) for k in range(d+1)] for x in labels]
    ints,den=clear_table(vals)
    X={x:[[comb(2*i,2*k)*r[i-k] for k in range(i+1)] for i in range(d+1)]
       for x,r in zip(labels,ints)}
    return X,den


def kernel_fold(c,X):
    # K[i,j] = binom(i+j,i) c[i+j], with shared denominator.
    d=len(c)-1
    cint,den=clear_table([c])
    K=[[comb(i+j,i)*cint[0][i+j] for j in range(d-i+1)] for i in range(d+1)]
    T={}
    for y in sorted({j for _,j in LOCKED_NATIVE_LABELS}):
        Y=X[y]
        T[y]=[[sum(K[i][j]*Y[j][ell] for j in range(ell,d-i+1))
               for ell in range(d-i+1)] for i in range(d+1)]
    return T,den


def disk_moments(a,d):
    # Exact normalized uniform-disk even moments in pitch units after S(a).
    fac=[factorial(k) for k in range(2*d+3)]
    rp=[RADIUS**(2*m) for m in range(d+1)]
    ap=[a**(2*k) for k in range(d+1)]
    am=[a**(-2*k) for k in range(d+1)]
    return [[F(fac[2*k]*fac[2*l],4**(k+l)*fac[k]*fac[l]*fac[k+l+1])
             *rp[k+l]*ap[k]*am[l] for l in range(d-k+1)] for k in range(d+1)]


def world_integrals(a,d,X,xden,T,kden):
    C,cden=clear_table(disk_moments(a,d))
    V={}
    for x in sorted({i for i,_ in LOCKED_NATIVE_LABELS}):
        Xx=X[x]
        V[x]=[[sum(Xx[i][k]*C[k][ell] for k in range(i+1))
               for ell in range(d-i+1)] for i in range(d+1)]
    den=cden*xden*xden*kden
    out=[]
    for x,y in LOCKED_NATIVE_LABELS:
        Ux,Ty=V[x],T[y]
        num=sum(Ux[i][ell]*Ty[i][ell] for i in range(d+1) for ell in range(d-i+1))
        must(num>=0,"negative integral of squared truncated amplitude")
        out.append(F(num,den))
    return out


def divide_by_pi(iv,pi):
    vals=[x/y for x in iv for y in pi]
    return min(vals),max(vals)


def native_raw(z,pi):
    l,h=divide_by_pi((z-PI_KERNEL_ALLOWANCE,z+PI_KERNEL_ALLOWANCE),pi)
    # Predetermined intersection with the physical probability range.
    a,b=max(ZERO,l),min(ONE,h)
    must(a<=b,"native probability enclosure invalid")
    return a,b


def complement(rows):
    lo=max(ZERO,ONE-sum((v[1] for v in rows),ZERO))
    hi=min(ONE,ONE-sum((v[0] for v in rows),ZERO))
    must(lo<=hi,"incomplete/invalid probability partition")
    return lo,hi


def canonical(x):
    if isinstance(x,F): return str(x)
    if isinstance(x,(tuple,list)): return [canonical(y) for y in x]
    if isinstance(x,dict): return {k:canonical(y) for k,y in x.items()}
    return x


def encode(x):
    return json.dumps(canonical(x),sort_keys=True,separators=(",",":"),ensure_ascii=True)


def main():
    optical_identity()
    pi=pi_bounds()
    m,ratio,e,err_pi=choose_bessel_cutoff()
    c=coeffs(m)
    d=len(c)-1
    X,xden=axes(d)
    T,kden=kernel_fold(c,X)
    left=world_integrals(A_L,d,X,xden,T,kden)
    right=world_integrals(A_H,d,X,xden,T,kden)
    pL=[native_raw(z,pi) for z in left]
    pH=[native_raw(z,pi) for z in right]
    delta=[divide_by_pi((u-v-2*PI_KERNEL_ALLOWANCE,u-v+2*PI_KERNEL_ALLOWANCE),pi)
           for u,v in zip(left,right)]
    # One true complement per law; shared signed closure, no aperture normalization.
    pL.append(complement(pL))
    pH.append(complement(pH))
    delta.append((-sum((v[1] for v in delta),ZERO),-sum((v[0] for v in delta),ZERO)))
    must(len(pL)==len(pH)==len(delta)==42,"complete 42-mark partition")
    labels=list(LOCKED_NATIVE_LABELS)+["miss"]
    payload={
        "schema":"airy-paid-41-midpoint-disc-raw-42-v1",
        "producer_pin":_pin,
        "scope":"midpoint disc anchor only in selected componentized uniform-symmetric route",
        "profile":"one normalized uniform disc, no smoother or floor evaluated",
        "nominal_psf":"centered normalized circular clear Airy",
        "pitch_arcsec":F(1,10),
        "kappa_radian":F(5),
        "beta":BETA,
        "radius_pitch":RADIUS,
        "support_bound_pitch":SUPPORT,
        "shears_a":[A_L,A_H],
        "world_order":["L","H"],
        "sign":"L_minus_H",
        "unit_incident":True,
        "labels_order":"lexicographic x then y of frozen physical native union, then miss",
        "frozen_rows_sha256":FROZEN_ROWS_SHA,
        "labels_sha256":sha256(encode(labels).encode("ascii")).hexdigest(),
        "labels":labels,
        "pi_enclosure":pi,
        "bessel_Z":Z,
        "amplitude_terms_m0":m,
        "tail_ratio_upper":ratio,
        "amplitude_tail_upper":e,
        "kernel_tail_pi_upper":err_pi,
        "kernel_pi_pad_used":PI_KERNEL_ALLOWANCE,
        "probability_units":"raw probability per incident photon, not pi-scaled",
        "complement_identity":"each p_miss=1-sum(41 physical mark probabilities)",
        "signed_complement_identity":"delta_miss=-sum(41 physical L_minus_H differences)",
        "p_L":pL,
        "p_H":pH,
        "delta_L_minus_H":delta,
    }
    raw=encode(payload).encode("ascii")
    envelope={
        "status":"MIDPOINT_DISC_ANCHOR_ONLY",
        "canonical_payload_bytes_no_lf":len(raw),
        "canonical_payload_sha256_no_lf":sha256(raw).hexdigest(),
        "payload":payload,
    }
    print(encode(envelope),flush=True)


if hasattr(sys,"set_int_max_str_digits"):
    sys.set_int_max_str_digits(30000)  # Fixed exact serialization guard, not arithmetic precision.
if __name__=="__main__":
    main()
