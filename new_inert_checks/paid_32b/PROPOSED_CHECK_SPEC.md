# Fresh inert checker: paid 32B exact arithmetic

**Identity and status.** This is new software, not an original paid-point module, historical replay, proof of the optical input premises, or runtime result. Suggested name: `check_paid_32b_fences.py`. The exact source is the single Python fence below, from the shebang through one final LF and with no leading LF. It is 6,410 ASCII bytes (137 lines), SHA-256 `74447ada076869392b14c5546248310ec92852bd51493c74517722ae4d2c37fb`.

An earlier exact read-only extraction preserved `fixtures/frozen_rows.json`: 596 ASCII bytes without LF, SHA-256 `6ed3fb4c4c4bfd49e23724e14bf75dfbb7613c48cbb1417c07c2c34d6fd2f8f8`. Its exact line from the retained row receipt is embedded verbatim; the two hashes were checked over inert ASCII only. The historical source pin for the literal is commit `565d50fd488c5f22f2ced04d89b7554de32e42b9`, `focused_shear/airy_capture_size_bounds/verify_larger_stamp_upper.py`, blob SHA-256 `8ba3ce4405b9dabc0f241bfaf5816cf014c3a705048860820272ab098b2ea8d4`. Those identity claims are not a paid-module replay.

The retained author/independent paid arithmetic receipts and historical crosswalk match the two fixed counts, .07 proof event, and relative bound. The nominal-source files and row identity are a separate recovered layer. No verified original paid-module bytes, exact serialized floor, full moment table, or standalone original 32B executable were found in these receipts. The exact envelope inputs are the archived nine pivot/CDF slack, nominal shell error, nominal science-and-point contrast second moments and same-PSF total-variation transport; the source comments name them as premises. The variance antecedent is the retained relative-L2 argument with coefficient `10(22+36M2+4.6264)+1e-7*303^2`, not the different 10^13 absolute variance gate.

After independent static audit and separate authorization, a user may materialize only the exact fence, verify its hash, and run `python3 -I -B check_paid_32b_fences.py` in an ordinary offline CPython environment. Only standard library Fraction, hashlib and JSON are imported; there is no path, file, network, optics, photon generator or solver input. Expected stdout is the five print lines at the end of the source; a missing premise is not established by these PASS lines. No Python execution, compile or test was performed here. Exact release claims about the historical floor should retain the symbolic positive-floor convention; the explicit .087 value is only a fresh alternative whose algebraic risk proof uses the same good event.

```python
#!/usr/bin/env python3
"""Fresh exact algebraic checker for the ideal paid 9-vs-41 bound.

This assumes the historical optical, shape and exact nominal witness
certificates listed below. It does not compute or replay those certificates.
"""
from fractions import Fraction as F
from hashlib import sha256
import json

ROWS_JSON = b"[[0,0,-24690975456],[0,1,-49559378546],[0,2,-51420105854],[0,3,-50424005937],[0,4,-50823724579],[0,5,-121453418781],[1,0,-43242962164],[1,1,-85293585657],[1,2,-80995486978],[1,3,-86645130799],[1,4,-98988263282],[2,0,-19874618479],[2,1,-47243335618],[2,2,-48740671961],[2,3,-24582320863],[2,4,-1382127339],[2,7,-48330869300],[3,0,864092623],[3,1,54899008789],[4,0,24068481922],[4,1,180382655540],[4,2,171145995526],[4,3,68017042383],[4,5,68833827994],[5,0,87930000074],[5,1,240908824617],[5,2,474438896149],[5,3,93608401290],[5,4,46881113941],[6,0,69119386184],[6,1,477742691530],[6,2,7468599844]]"
ROWS_SHA = "6ed3fb4c4c4bfd49e23724e14bf75dfbb7613c48cbb1417c07c2c34d6fd2f8f8"


def require(ok, name):
    if not ok:
        raise SystemExit("FAIL: " + name)


def osc(values):
    return max(values) - min(values)


# Historical source premises, not optical results computed by this checker.
# Fixed registered nominal Airy, pitch-scaled cutoff 5; common normalized
# x/y-even P, TV<=DELTA; original compact radial, half-light and shear prior.
# Nominal exact repaired witness; its CDF and coefficient slack; raw pivot
# inverse below q_inv; one-row nominal shell error e*M2. For the nominal
# science and point photon marks q-rho*s, abs(rho)<=.044, second moments
# before multiplying by pi^2 are <22+36*M2 and <4.6264, respectively.
DELTA = F(1, 20_000_000)
pi_hi = F(22, 7)
e = F("0.0000003276")
m_min = F("0.17405")
q_inv = F(23100)
n = 16_000_000_000
eta = F("0.07")
rho_cap = F("0.044")
dprime_lb = F("1.99")
trace_mark_cap = F(205)

require(len(ROWS_JSON) == 596 and sha256(ROWS_JSON).hexdigest() == ROWS_SHA,
        "historical canonical row bytes")
rows = json.loads(ROWS_JSON)
require(len(rows) == 32 and
        all(len(row) == 3 and all(type(v) is int for v in row)
            and 0 <= row[0] <= 7 and 0 <= row[1] <= 7 and row[2] != 0
            for row in rows), "native index/weight schema")
keys = [(i, j) for i, j, _ in rows]
require(keys == sorted(set(keys)), "native row ordering and uniqueness")
wx = {(i, j): F(w, 10**10) for i, j, w in rows}
wy = {(j, i): w for (i, j), w in wx.items()}
support = set(wx) | set(wy)
require(len(support) == 41 and len(set(wx) & set(wy)) == 23,
        "physical 41-label support")
scores = [(wx.get(p, 0) + wy.get(p, 0), wx.get(p, 0) - wy.get(p, 0))
          for p in support] + [(F(0), F(0))]
s_osc = osc([s for s, _ in scores])
r_ends = [[q - u*s for s, q in scores] for u in (-rho_cap, rho_cap)]
# Range and absolute maximum of an affine mark family are convex in u.
r_osc = max(osc(v) for v in r_ends)
require(s_osc == F("64.8329862844") and r_osc == F("95.548538306"),
        "exact trace and endpoint-contrast ranges including MISS")
require(pi_hi*s_osc < trace_mark_cap and
        pi_hi*max(abs(v) for row in r_ends for v in row) < 303,
        "scaled historical mark bounds")

a_lo, a_hi = F(51, 50), F(2553, 2500)
g_lo, g_hi = ((a*a-1)/(a*a+1) for a in (a_lo, a_hi))
W = g_hi-g_lo
require(0 < g_lo < g_hi < 1 and W == F(76545000, 65128593709),
        "exact shear interval")
# d'(g)=2(1-g^2)/(1+g^2)^2 decreases for 0<=g<1.
d_hi = 2*g_hi/(1+g_hi*g_hi)
require(2*(1-g_hi*g_hi)/(1+g_hi*g_hi)**2 > dprime_lb,
        "inverse distortion Lipschitz guard")

den = 1-5*q_inv*DELTA
require(den > 0 and 2*q_inv*DELTA/den < F("0.002324"),
        "robust nine-cell pivot correction")
cdf_debit = 2*F("0.002324")
require(F("0.50485")-cdf_debit > F(1, 2) and
        F("0.323")+cdf_debit < F(1, 2) and
        F("0.03")-F("0.002324") > F("0.0276"),
        "robust nine-cell retained coefficient and CDF slack")
# Conditional on the exact optical witness, all nine means and MISS match;
# the same independent point contributes no information to that pair.

b0 = 2*e/(1-2*e)
t_debit = 2*DELTA*pi_hi*s_osc
t_lb = (1-2*e)*m_min-t_debit
t_rel_lb = (1-2*e)-t_debit/m_min
require(t_lb > F("0.174") and t_rel_lb > F("0.999"),
        "absolute and relative trace guards")
require(d_hi+b0 < rho_cap, "nominal ratio is in endpoint contrast range")
bias = b0+2*DELTA*pi_hi*r_osc/t_lb
bias_cap = F("0.000175")
require(bias < bias_cap and d_hi+bias < rho_cap,
        "true ratio bias and admitted contrast range")

# Reproduce the historical conservative variance-envelope arithmetic.
require(pi_hi*pi_hi < 10 and
        10*(22+F("4.6264"))+2*DELTA*303**2 < 267,
        "two-arm nominal plus PSF-TV variance coefficient")
# (267+360*M)/M^2 decreases for M>0. This is a relative bound, not
# an absolute 330/n variance cap over the whole source class.
require(267+360*m_min < 330, "variance at lower source moment")
require(F(330, n) < F("0.000144")**2 and
        F("0.999")*m_min > F("0.1738"),
        "relative variance square-root/debit bound")
sigma_cap = F("0.000829")
require(F("0.000144") < sigma_cap*F("0.1738"), "relative sigma ceiling")

# The proof-only event is |T_hat-T|<=eta*T. The original rule was documented
# with floor T_star/2 (T>=T_star>0), not recovered original floor bytes.
# A newly explicit alternative floor of .087 also suffices for this fence.
fresh_floor = F("0.087")
require(eta < F(1, 2) and (1-eta)*t_lb > fresh_floor,
        "floor inactive on the good event")
require(bias_cap**2+sigma_cap**2 < F("0.000848")**2 and
        eta*sigma_cap/(1-eta) < F("0.000063"),
        "good-event quadrature and ratio remainder")
good_rmse = F("0.000458")
require((F("0.000848")+F("0.000063"))/dprime_lb < good_rmse,
        "good-event shear error")
require(n*(eta*F("0.174"))**2 > 20*trace_mark_cap**2 and
        F(20**4, 24) > 2000, "two-sided trace Hoeffding tail is <.001")
target = F("0.000460")
require(W < F("0.00118") and
        good_rmse**2+F("0.001")*F("0.00118")**2 < target**2 and
        target < F(2, 5)*W, "unconditional risk and margin")

print("PASS: exact algebraic fences conditional on historical optical premises")
print("fixed incident science=16000000000 point=16000000000 total=32000000000")
print("nine RMSE=W/2; frozen 41 RMSE<0.000460<0.4W")
print("canonical row bytes=596 sha256=" + ROWS_SHA)
print("fresh alternative floor=0.087; original floor serialization not checked")
```
