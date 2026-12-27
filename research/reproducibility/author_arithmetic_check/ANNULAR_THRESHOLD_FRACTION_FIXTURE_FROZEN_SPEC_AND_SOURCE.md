# Frozen annular threshold exact-Fraction fixture (inert source and acceptance spec)

**No execution, optical propagation, simulation or numerical fitting is authorized here.** Independent static audit required before any separate root-run authorization. This hand-fixed algebraic fixture is distinct from the earlier connected-mask/Hankel checkers and the full analytic optical proofs. It verifies exact geometry and coefficient identities only. It neither verifies PSF values nor establishes actual optical-law equality, positivity, weak edge regularity, covariance pullback, finite-count KL, or a minimax rate.

## Fixed exact inputs and hand acceptance

Take reciprocal outer cutoff [L,U]=[1,3], uniform density q=1/2, unit gain, known zero phase, normalized cubic target s³/10 (uniform cubic mass 10). Reference sources:
- optics_annular_broad_summed_clear_boundary_split_s3_recovery_20261223.md and both audits;
- optics_annular_strict_circle_cutoff_overlap_general_cubic_target_vector_alias_20261223.md and independent audit;
- optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md and its two audits;
- optics_annular_contact_cubic_null_fixed_pair_rho_derivative_obstruction_20261223.md and independent audit;
- optics_annular_contact_moving_source_endpoint_flux_quadratic_compensation_20261223.md and arbitrary fixed-order counterpart, both independently audited. No joint statistical rate or numerical output is tested.

**Geometry.** Obstruction ratios 1/4,1/3,1/2 give exact signed margins ρU−L=−1/4,0,1/2 and signed synthesized separating widths 1/U−ρ/L=1/12,0,−1/6. Strict negative is disjoint, equality is touch, strict positive is overlap; a negative width is not an actual measured interval. For the strict-half vector construction choose s0=5/4, ε=1/8, I=(9/8,11/8), scaled I/ρ=(9/4,11/4); these are disjoint compact-inside-bracket interiors with the prescribed strict margin. This fixture checks support geometry, not whether synthetic collars are physically isolated in the entire annular field.

**Six-row cubic determinant.** At ρ=1/2, s=5/4, A=1/10, evaluate the literal order-1-through-3 jets of s, log s, s³ as (1,0,0), (4/5,−16/25,128/125), (75/16,15/2,6). Component determinant −288/25. The limiting vector row order is s(1,0), s(0,1), −c s³(1,−ρ^-4), log s(1,0), log s(0,1), A s³(1,ρ^-3), c=(1−ρ²)/6=1/8. The last high target factor is ρ^-3, not ρ^-4, because the spectral Jacobian is already included in the high signed amplitude. The exact independent 6×6 determinant is 324 c A(ρ^-3+ρ^-4)/s^4 =124416/3125. The cleared pairing is s^13/(s^-2) times this determinant, i.e. 486 s^11/5=2373046875/2097152 at s=5/4. The source computes the literal determinant by permutation expansion, not by substituting the expected closed formula.

**Touching DC endpoint flux.** At ρ=1/3, δ=8, M0(s²)=−6/s gives A(0)=−8, B(0)=24. Since M0 D_s(s³)=3 M0(s²)=−18/s, B_U=−144, B_L=432 (retain A/ρ), and −(B_U−B_L)=576. Separately π c1=−6, π c3=3, c3/c1=−1/2 and its ρ derivative=3/2. Signed real order-five and imaginary order-four derivative multipliers with π included are 9/2 and 9. These are coefficient identities only; their extension to the actual spectral integral is in the proofs.

**Moving cutoff compensation.** Fix a new arithmetic-only rational subcritical ρ=3/10, X=1−9z, D=19z/9. For m=1,2,3, P_U=X^m; P_L=Σ_{j=0}^{m−1} binom(2j,j)D^jX^{m−j}/4^j. Ascending z-coefficients expected:
- P_U: (1,−9), (1,−18,81), (1,−27,243,−729).
- P_L: (1,−9), (1,−305/18,143/2), (1,−467/18,48745/216,−15805/24).

The formal (1−t)(Σ_{j<m}a_jt^j)² coefficient vectors are (1,−1), (1,0,−3/4,−1/4), (1,0,0,−5/8,−15/64,−9/64); the nonconstant coefficients below respective order m cancel exactly. Multiplying through by X^(2m+1) gives the cleared polynomial squared residual identity, checked exactly at the coefficient level. This formal square identity is not itself an estimate of the physical difference of root amplitudes. At the marker z=1/10 the actual activity arguments are X=1/10, D=19/90, X−D=−1/9: only the outer root is active, so its squared weighted value is 10^(-2m−1) and the lower squared weighted value is zero. Also verify both DC polynomial values one and exact contact identity D=0. No square-root evaluation or inverse transform is performed.

## Frozen normal and mutation acceptance

The source below is inert ASCII, terminal LF included; source byte pin and SHA supplied immediately before the code fence. A later runner must check source identity before an independently authorized execution; no execution has occurred. All expected outputs fixed by the hand arithmetic above. Use only standard Python 3 and standard library Fraction, permutations, comb. All checks are explicit exceptions (not Python assert). No files, network, dependencies or parameter scans.

Normal exit 0, stderr empty, exact stdout (five LF-terminated lines):

ANNULAR_GEOMETRY PASS margins=-1/4,0,1/2 quarter_collar=1/12
ANNULAR_VECTOR_DC PASS basis=-288/25 det=124416/3125 cleared=2373046875/2097152
ANNULAR_TOUCH_DC PASS A0=-8 B0=24 BU=-144 BL=432 cubic=576 pi_derivative_rows=9/2,9
ANNULAR_COMPENSATION PASS m=1,2,3 marker=1/10 X=1/10 X-D=-1/9
PASS exact rational coefficient and geometry fixture only

Four separately named intentional negative modes, each with empty stdout and the exact single LF-terminated stderr line. These are deliberate local mutations solely inside the checker, not altered optical realizations:
- --mutate-touch-as-disjoint: exit 41, FAIL GEOMETRY: strict support classification. Makes the equality case enter strict separation.
- --mutate-target-jacobian: exit 42, FAIL VECTOR_DC: derivative-jet determinant. Incorrectly charges another 1/ρ in the high target.
- --mutate-touch-flux: exit 43, FAIL TOUCH_DC: endpoint flux. Omits the necessary factor 1/ρ on the low endpoint row.
- --mutate-binomial-sign: exit 44, FAIL COMPENSATION: lower polynomial coefficients. Changes the first nonconstant reciprocal square-root coefficient from +1/2 to −1/2.

Any mutation surviving all named checks exits 99, not success. Incorrect arguments exit 64. Normal expected text is emitted only after all checks pass, so negative modes cannot emit misleading partial normal PASS lines. This artifact is a small exact algebra regression gate and not a replay of an optical theorem or a substitute for independent analytic proof review.

Frozen source: 8558 ASCII bytes including terminal LF; SHA-256 fef320cbf86ab0c7b6a880fc83e561ab83cb10673395697353d04854d22f5fcb (computed on inert ASCII transport only, no Python evaluation).

```python
#!/usr/bin/env python3
"""Exact rational coefficient/geometry fixture only; no optical evaluation."""
from fractions import Fraction as F
from itertools import permutations
from math import comb
import sys


class CheckFailure(Exception):
    def __init__(self, code, group, detail):
        self.code = code
        self.group = group
        self.detail = detail


def check(ok, code, group, detail):
    if not ok:
        raise CheckFailure(code, group, detail)


def det(rows):
    """Literal Leibniz determinant over exact Fractions."""
    n = len(rows)
    total = F(0)
    for perm in permutations(range(n)):
        term = F(1)
        for i, j in enumerate(perm):
            term *= rows[i][j]
        inversions = sum(perm[i] > perm[j]
                         for i in range(n) for j in range(i + 1, n))
        total += -term if inversions % 2 else term
    return total


def vscale(v, a):
    return tuple(a * x for x in v)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p)


def padd(p, q):
    out = [F(0)] * max(len(p), len(q))
    for i, a in enumerate(p):
        out[i] += a
    for i, a in enumerate(q):
        out[i] += a
    return trim(out)


def pscale(p, c):
    return trim(tuple(c * a for a in p))


def pmul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def ppow(p, n):
    out = (F(1),)
    for _ in range(n):
        out = pmul(out, p)
    return out


def peval(p, z):
    out = F(0)
    for a in reversed(p):
        out = out * z + a
    return out


def binom_coeff(j, mode):
    a = F(comb(2*j, j), 4**j)
    if mode == "--mutate-binomial-sign" and j == 1:
        a = -a
    return a


def lower_poly(m, x, d, mode):
    out = (F(0),)
    for j in range(m):
        term = pmul(ppow(d, j), ppow(x, m-j))
        out = padd(out, pscale(term, binom_coeff(j, mode)))
    return out


def geometry(mode):
    code, group = 41, "GEOMETRY"
    L, U = F(1), F(3)
    rhos = (F(1,4), F(1,3), F(1,2))
    margins = tuple(rho*U-L for rho in rhos)
    check(margins == (F(-1,4), F(0), F(1,2)),
          code, group, "signed support margins")
    def classify(h):
        if h < 0 or (mode == "--mutate-touch-as-disjoint" and h == 0):
            return "strict-disjoint"
        return "strict-overlap" if h > 0 else "touch"
    check(tuple(classify(h) for h in margins) ==
          ("strict-disjoint", "touch", "strict-overlap"),
          code, group, "strict support classification")
    widths = tuple(1/U-rho/L for rho in rhos)
    check(widths == (F(1,12), F(0), F(-1,6)),
          code, group, "signed separating-collar widths")
    s0, eps, rho = F(5,4), F(1,8), rhos[2]
    lo, hi = s0-eps, s0+eps
    check((lo, hi, lo/rho, hi/rho) ==
          (F(9,8), F(11,8), F(9,4), F(11,4)),
          code, group, "paired strict-overlap intervals")
    check(L < lo < hi < rho*U and hi < lo/rho
          and L < lo/rho < hi/rho < U
          and eps < min(s0-L, rho*U-s0, (1-rho)*s0/(1+rho)),
          code, group, "strict interval reserves")
    target_mass = (U**4-L**4)/(4*(U-L))
    check(target_mass == F(10), code, group, "uniform cubic target mass")
    return ("ANNULAR_GEOMETRY PASS margins=" +
            ",".join(map(str, margins)) + " quarter_collar=" + str(widths[0]))


def vector_dc(mode):
    code, group = 42, "VECTOR_DC"
    s, rho, A = F(5,4), F(1,2), F(1,10)
    lin = (F(1),F(0),F(0))
    log = (1/s,-1/s**2,2/s**3)
    cub = (3*s**2,6*s,F(6))
    ze = (F(0),)*3
    basis = det((lin, log, cub))
    check(basis == F(-288,25), code, group, "single-component jet determinant")
    c = (1-rho**2)/6
    high_target = A/rho**(4 if mode == "--mutate-target-jacobian" else 3)
    rows = (
        lin + ze,
        ze + lin,
        vscale(cub, -c) + vscale(cub, c/rho**4),
        log + ze,
        ze + log,
        vscale(cub, A) + vscale(cub, high_target),
    )
    result = det(rows)
    check(result == F(124416,3125), code, group, "derivative-jet determinant")
    E0 = s
    scale_product = 1/s**2
    cleared = E0**13 * result / scale_product
    check(cleared == F(2373046875,2097152),
          code, group, "cleared cubic target pairing")
    return ("ANNULAR_VECTOR_DC PASS basis=" + str(basis) +
            " det=" + str(result) + " cleared=" + str(cleared))


def touch_dc(mode):
    code, group = 43, "TOUCH_DC"
    L, U, rho = F(1), F(3), F(1,3)
    delta = rho**(-2)-1
    def M0_s2(s):
        # M_0 = -(1/s) D_s^2 -(2/s^2) D_s, applied to s^2.
        return -(1/s)*2-(2/s**2)*(2*s)
    A0 = delta*M0_s2(U)/2
    B0 = -delta*M0_s2(L)/2
    BU = B0*3*M0_s2(U)
    BL = A0*3*M0_s2(L)/(1 if mode == "--mutate-touch-flux" else rho)
    check((A0,B0,BU,BL) == (F(-8),F(24),F(-144),F(432)),
          code, group, "endpoint flux")
    cubic = -(BU-BL)
    check(cubic == F(576), code, group, "cubic Green pairing")
    c1pi = -4/(1-rho)
    c3pi = 2/(3*rho*(1-rho))
    ratio = c3pi/c1pi
    ratio_prime = 1/(6*rho**2)
    real_row = -c1pi*ratio_prime/2
    imag_row = -c1pi*ratio_prime
    check((c1pi,c3pi,ratio,ratio_prime,real_row,imag_row) ==
          (F(-6),F(3),F(-1,2),F(3,2),F(9,2),F(9)),
          code, group, "signed derivative DC rows")
    return ("ANNULAR_TOUCH_DC PASS A0=" + str(A0) + " B0=" + str(B0) +
            " BU=" + str(BU) + " BL=" + str(BL) + " cubic=" + str(cubic) +
            " pi_derivative_rows=" + str(real_row) + "," + str(imag_row))


def compensation(mode):
    code, group = 44, "COMPENSATION"
    L, U, rho = F(1), F(3), F(3,10)
    x = (F(1), -U**2)
    d = (F(0), (L/rho)**2-U**2)
    check(x == (F(1),F(-9)) and d == (F(0),F(19,9)),
          code, group, "subcritical X and D")
    upper = (
        (F(1),F(-9)),
        (F(1),F(-18),F(81)),
        (F(1),F(-27),F(243),F(-729)),
    )
    lower = (
        (F(1),F(-9)),
        (F(1),F(-305,18),F(143,2)),
        (F(1),F(-467,18),F(48745,216),F(-15805,24)),
    )
    formal = (
        (F(1),F(-1)),
        (F(1),F(0),F(-3,4),F(-1,4)),
        (F(1),F(0),F(0),F(-5,8),F(-15,64),F(-9,64)),
    )
    marker = F(1,10)
    vx, vd = peval(x, marker), peval(d, marker)
    check((vx,vd,vx-vd) == (F(1,10),F(19,90),F(-1,9)),
          code, group, "true single-active gap marker")
    for m in (1,2,3):
        pu = ppow(x,m)
        pl = lower_poly(m,x,d,mode)
        check(pu == upper[m-1], code, group, "upper polynomial coefficients")
        check(pl == lower[m-1], code, group, "lower polynomial coefficients")
        check(pu[0] == pl[0] == F(1), code, group, "DC multipliers")
        check(lower_poly(m,x,(F(0),),mode) == pu,
              code, group, "exact contact polynomial identity")
        series = tuple(binom_coeff(j, mode) for j in range(m))
        sq = pmul((F(1),F(-1)),pmul(series,series))
        check(sq == formal[m-1], code, group, "formal square coefficient cancellation")
        # X^(2m+1) - (X-D) P_L^2, an exact polynomial identity only.
        actual = padd(ppow(x,2*m+1),
                      pscale(pmul(padd(x,pscale(d,F(-1))),pmul(pl,pl)),F(-1)))
        expected = (F(0),)
        for j in range(m,len(formal[m-1])):
            term = pmul(ppow(d,j),ppow(x,2*m+1-j))
            expected = padd(expected,pscale(term,-formal[m-1][j]))
        check(actual == expected, code, group, "cleared polynomial residual")
        check(peval(pu,marker)**2 * max(vx,F(0)) == F(1,10**(2*m+1))
              and peval(pl,marker)**2 * max(vx-vd,F(0)) == 0,
              code, group, "single-active squared branch")
    return ("ANNULAR_COMPENSATION PASS m=1,2,3 marker=" + str(marker) +
            " X=" + str(vx) + " X-D=" + str(vx-vd))


MODES = ("--mutate-touch-as-disjoint", "--mutate-target-jacobian",
         "--mutate-touch-flux", "--mutate-binomial-sign")


def main():
    args = sys.argv[1:]
    if args and (len(args) != 1 or args[0] not in MODES):
        sys.stderr.write("usage: annular_exact_fraction_fixture.py [one named mutation]\n")
        return 64
    mode = args[0] if args else ""
    try:
        lines = (geometry(mode),vector_dc(mode),touch_dc(mode),compensation(mode))
    except CheckFailure as err:
        sys.stderr.write("FAIL " + err.group + ": " + err.detail + "\n")
        return err.code
    if mode:
        sys.stderr.write("FAIL mutation survived\n")
        return 99
    for line in lines:
        print(line)
    print("PASS exact rational coefficient and geometry fixture only")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
