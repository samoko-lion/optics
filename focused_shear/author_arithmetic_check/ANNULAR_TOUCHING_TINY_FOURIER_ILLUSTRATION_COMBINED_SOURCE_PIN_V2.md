# One final combined inert source pin: annular touching Fourier-transfer illustration, compliance v2

**Execution HOLD.** This is the exact byte concatenation of the independently instructed single preflight-repaired generator and single compliance-repaired integration runner. No Python compile, import, test, or execution has been done. The JS operation only extracted ASCII fence bytes, concatenated and calculated SHA256 for transport identity. Require independent full source static PASS and separate root GO before at most one execution.

## Frozen component and combined identities

- Generator: optics_annular_touching_half_1_2_factorized_rational_generator_preflight_revision_inert_source_20261223.md, exact 16951 ASCII bytes including one final LF, SHA256 51848aded54b13a70cc559e4996543af8643ad19130d7755e2aec5ae4168c2e1. This matches Lower's sealed post-guard-repair byte pin.
- Runner: optics_annular_touching_fourier_transfer_illustration_inert_exact_fraction_runner_v2_source_20261223.md, exact 16301 ASCII bytes including one initial separator LF and terminal LF, SHA256 305e88f2c4aa6d5e8ccbd4cb9c8d8dc4ae78e21396f4c1f755762a15cf04b67d. This matches the stored inert v2 runner string byte for byte.
- Combined exact file interior below: **33252 ASCII bytes, SHA256 5b4dca65b98e8d8215093dacc4a43443fdea227fbd45a195a343ab145000256f**. Order is generator then runner, no bytes added or removed; their specified LF boundary is retained. Use this entire fence body only, without a prose/header/final-fence alteration.

The two mathematical prelocks are optics_annular_touching_half_1_2_actual_positive_witness_factorized_generator_math_prelock_20261223.md and optics_annular_touching_single_witness_fourier_transfer_illustration_strict_preregistered_integration_spec_20261223.md; their joint independent math/error audit is optics_annular_touching_single_witness_fourier_transfer_illustration_joint_math_prelock_independent_redteam_audit_20261223.md. Neither is a prior numerical result. The final component revisions only implement bit-limit preflight, exact interval sign/zero checks, and the required fixed-slice coefficient norm guard. The physical witness, single amplitude, two calibration-free fixed transfer probes, active branches, exact bounds, negative control and numeric acceptance are unchanged. This is a normalized true-incidence signed Fourier-transfer illustration, not a sampled square HIT record or a proof of optical equality from numerical tolerance.

## External execution contract, not asserted available here

If later independently approved, materialize the exact combined ASCII bytes in the one authorized fixed scratch path selected and recorded by root, proposed filename verify_annular_touching_fourier_transfer.py; no repo edit is implied by this note. Check exact file bytes and SHA against the above **before launch**, and pin the actual source absolute path, interpreter path/version, work directory and one fresh receipt capture. Invocation must be normal Python 3 with environment ignored and bytecode writes disabled, no arguments (python3 -E -B <pinned-source-path>), standard library only. No network, external data, package install, alternate source or background numerical job. The supervisor must enforce a single process-tree wall limit **25 s hard** and memory **128 MiB hard**, including generator and integration, output/receipt completion and child/descendant cleanup on deadline. If an available authorized environment cannot independently enforce those controls, HOLD. Runner's secondary 23 s soft checks and 65,536-bit preflight guards do not replace a hard watchdog; generator's rational operations have their own matching caps. Output bounded to 16 KiB; no raw giant arrays. The external source guard and preauthorized once-only reservation are authoritative, not a self-reported hash or a successful return status.

There is at most one invocation after separate root GO; consume the authorization at launch and preserve exact stdout/stderr, exit/time/termination status. No retry after timeout/guard/acceptance failure, precision change, fallback, alternative frequency or parameter, source edit, partial run replay, or recovery by collecting a second stream. If no verified guard/source/runtime is available, simply record HOLD with actual blocker without launching. Normal exact intervals and negative sign gate are in the locked math spec; dynamic rational coefficients and residuals are deliberately not predicted here. PASS, FAIL, and HOLD have different meanings. Any exception/resource limit or mismatch remains a failed illustration/HOLD, not a scientific feasibility verdict. Even a valid PASS is only the specified tiny direct-transfer illustration of the analytically established witness.

## Exact inert combined source

```python
from fractions import Fraction as _RGQ
from math import comb as _rg_comb, factorial as _rg_fact, gcd as _rg_gcd
from functools import lru_cache as _rg_cache

_RG_MAX_DEG = 276
_RG_MAX_BITS = 65536
# All large rational arithmetic below passes integer preflight; remaining
# literal integer products/powers are small fixed index/binomial operations.
_RG_ZERO = (_RGQ(0),)
_RG_ONE = (_RGQ(1),)
_RG_X = (_RGQ(0), _RGQ(1))


def _rg_need(ok, msg):
    if not ok:
        raise RuntimeError("annular witness HOLD: " + msg)


def _rg_q(x):
    v = _RGQ(x)
    _rg_need(v.numerator.bit_length() <= _RG_MAX_BITS and
             v.denominator.bit_length() <= _RG_MAX_BITS, "fraction bit cap")
    return v


def _rg_imul(a, b):
    if not a or not b:
        return 0
    _rg_need(a.bit_length() + b.bit_length() <= _RG_MAX_BITS,
             "integer product preflight")
    return a*b


def _rg_iadd(a, b):
    if not a:
        return b
    if not b:
        return a
    _rg_need(max(a.bit_length(), b.bit_length()) + 1 <= _RG_MAX_BITS,
             "integer sum preflight")
    return a+b


def _rg_qadd(a, b):
    a, b = _rg_q(a), _rg_q(b)
    if not a:
        return b
    if not b:
        return a
    g = _rg_gcd(a.denominator, b.denominator)
    u, v = a.denominator//g, b.denominator//g
    t = _rg_iadd(_rg_imul(a.numerator, v), _rg_imul(b.numerator, u))
    r = _rg_gcd(abs(t), g)
    return _rg_q(_RGQ(t//r, _rg_imul(u, b.denominator//r)))


def _rg_qmul(a, b):
    a, b = _rg_q(a), _rg_q(b)
    if not a or not b:
        return _RGQ(0)
    g = _rg_gcd(abs(a.numerator), b.denominator)
    h = _rg_gcd(abs(b.numerator), a.denominator)
    n = _rg_imul(a.numerator//g, b.numerator//h)
    d = _rg_imul(a.denominator//h, b.denominator//g)
    return _rg_q(_RGQ(n, d))


def _rg_qdiv(a, b):
    b = _rg_q(b)
    _rg_need(bool(b), "rational division by zero")
    n = b.denominator if b.numerator > 0 else -b.denominator
    return _rg_qmul(a, _RGQ(n, abs(b.numerator)))


def _rg_qpow(a, n):
    _rg_need(isinstance(n, int), "bad rational power")
    a = _rg_q(a)
    if n < 0:
        a, n = _rg_qdiv(1, a), -n
    ans = _RGQ(1)
    while n:
        if n & 1:
            ans = _rg_qmul(ans, a)
        n >>= 1
        if n:
            a = _rg_qmul(a, a)
    return ans


def _rg_qlt(a, b):
    a, b = _rg_q(a), _rg_q(b)
    g = _rg_gcd(a.denominator, b.denominator)
    return _rg_imul(a.numerator, b.denominator//g) < _rg_imul(
        b.numerator, a.denominator//g)


def _rg_qsum(seq):
    v = _RGQ(0)
    for u in seq:
        v = _rg_qadd(v, u)
    return v


def _rg_poly(seq):
    p = [_rg_q(v) for v in seq]
    _rg_need(bool(p), "empty polynomial")
    while len(p) > 1 and not p[-1]:
        p.pop()
    _rg_need(len(p) - 1 <= _RG_MAX_DEG, "polynomial degree cap")
    return tuple(p)


def _rg_add(a, b):
    n = max(len(a), len(b))
    return _rg_poly(_rg_qadd(a[i] if i < len(a) else 0,
                              b[i] if i < len(b) else 0) for i in range(n))


def _rg_scale(a, u):
    u = _rg_q(u)
    return _rg_poly(_rg_qmul(v, u) for v in a)


def _rg_sub(a, b):
    return _rg_add(a, _rg_scale(b, -1))


def _rg_mul(a, b):
    if a == _RG_ZERO or b == _RG_ZERO:
        return _RG_ZERO
    _rg_need(len(a) + len(b) - 2 <= _RG_MAX_DEG, "product degree cap")
    out = [_RGQ(0)] * (len(a) + len(b) - 1)
    for i, av in enumerate(a):
        if av:
            for j, bv in enumerate(b):
                if bv:
                    out[i+j] = _rg_qadd(out[i+j], _rg_qmul(av, bv))
    return _rg_poly(out)


def _rg_prod(seq):
    ans = _RG_ONE
    for p in seq:
        ans = _rg_mul(ans, p)
    return ans


@_rg_cache(maxsize=64)
def _rg_pow(p, n):
    _rg_need(isinstance(n, int) and n >= 0, "bad polynomial power")
    ans = _RG_ONE
    for _ in range(n):
        ans = _rg_mul(ans, p)
    return ans


def _rg_diff(p, n=1):
    for _ in range(n):
        p = _rg_poly([_rg_qmul(i, p[i])
                      for i in range(1, len(p))] or [0])
    return p


def _rg_varscale(p, a):
    a = _rg_q(a)
    out, power = [], _RGQ(1)
    for i, v in enumerate(p):
        out.append(_rg_qmul(v, power))
        if i+1 < len(p):
            power = _rg_qmul(power, a)
    return _rg_poly(out)


def _rg_eval(p, x):
    x = _rg_q(x)
    v = _RGQ(0)
    for a in reversed(p):
        v = _rg_qadd(_rg_qmul(v, x), a)
    return v


def _rg_drop(p):
    _rg_need(p[0] == 0, "nonremovable common variable factor")
    return _rg_poly(p[1:] or [0])


def _rg_det2(cols, rows):
    a, b = cols
    i, j = rows
    return _rg_sub(_rg_mul(a[i], b[j]), _rg_mul(a[j], b[i]))


def _rg_det3(cols, rows):
    a, b, c = cols
    i, j, k = rows
    t0 = _rg_mul(a[i], _rg_det2((b, c), (j, k)))
    t1 = _rg_mul(a[j], _rg_det2((b, c), (i, k)))
    t2 = _rg_mul(a[k], _rg_det2((b, c), (i, j)))
    return _rg_add(_rg_sub(t0, t1), t2)


def _rg_fall(n, k):
    if k > n:
        return 0
    v = 1
    for j in range(k):
        v = _rg_imul(v, n-j)
    return v


def _rg_normalized_nums(bg, n1):
    # g^(n)/g = s^(-n) N_n(x)/bg(x)^n, x=z*s^2.
    ns = [_RG_ONE]
    for n in range(3):
        v = ns[-1]
        a = _rg_mul(_rg_sub(n1, _rg_scale(bg, n)), v)
        b = _rg_sub(_rg_mul(_rg_diff(v), bg),
                    _rg_scale(_rg_mul(v, _rg_diff(bg)), n))
        ns.append(_rg_add(a, _rg_scale(_rg_mul(_RG_X, b), 2)))
    _rg_need(ns[1] == n1, "normalized derivative recurrence")
    return tuple(ns)


def _rg_scaled_column(bg, nums, power, a=None):
    # Clear bg^power per branch. Without endpoint a, omit row s^-n
    # factors; they are included algebraically in c_j's s exponent.
    out = []
    for n in range(power+1):
        p = _rg_mul(nums[n], _rg_pow(bg, power-n))
        if a is not None:
            p = _rg_scale(_rg_varscale(p, _rg_qmul(a, a)),
                          _rg_qpow(a, -n))
        out.append(p)
    return tuple(out)


def _rg_c_endpoint(poly_x, j, a, deriv):
    # c_j(s,z) = s^(j-2) poly_x(z*s^2).
    out = []
    for m, v in enumerate(poly_x):
        n = j-2+2*m
        if not v or n < deriv:
            out.append(_RGQ(0))
        else:
            _rg_need(n >= 0, "negative s exponent")
            out.append(_rg_qmul(_rg_qmul(v, _rg_fall(n, deriv)),
                                    _rg_qpow(a, n-deriv)))
    return _rg_poly(out)


def _rg_c_at_z(poly_x, j, z):
    out = [_RGQ(0)] * (60+j+1)
    for m, v in enumerate(poly_x):
        if v:
            n = j-2+2*m
            _rg_need(0 <= n <= 60+j, "c_j s degree")
            out[n] = _rg_qmul(v, _rg_qpow(z, m))
    return _rg_poly(out)


def _rg_c_sdegree(poly_x, j):
    return max((j-2+2*m for m, v in enumerate(poly_x) if v),
               default=0)


def _rg_c_weight(poly_x, j):
    ans = _RGQ(0)
    for m, v in enumerate(poly_x):
        if v:
            n = j-2+2*m
            _rg_need(n >= 0, "negative s exponent in norm")
            ans = _rg_qadd(ans, _rg_qmul(abs(v), _rg_qpow(2, n)))
    return ans


def _rg_poly_weight(p):
    ans = _RGQ(0)
    for a in p:
        ans = _rg_qadd(ans, abs(a))
    return ans


def _rg_endpoint_green(cs, a):
    # G[ell][t] = coefficient multiplying f^(ell)*b^(t).
    deriv = {j: [_rg_c_endpoint(cs[j-1], j, a, k)
                 for k in range(4)] for j in range(1, 5)}
    g = []
    for ell in range(4):
        row = []
        for t in range(4):
            acc = _RG_ZERO
            for j in range(1, 5):
                k = j-1-ell
                if k >= t:
                    coeff = (-1)**k * _rg_comb(k, t)
                    acc = _rg_add(acc,
                                  _rg_scale(deriv[j][k-t], coeff))
            row.append(acc)
        g.append(row)
    c4 = deriv[4][0]
    _rg_need(c4[0] != 0, "endpoint c4 DC zero")
    for j in range(4):
        ell = 3-j
        _rg_need(g[ell][j] == _rg_scale(c4, (-1)**j) and
                 all(g[ell][t] == _RG_ZERO for t in range(j+1, 4)),
                 "triangular Green matrix")
    return g, c4


def _rg_jet_nums(g, c4, row_num):
    # Unscaled b^(j) = N_j/(D_a*c4^(j+1)).
    n = []
    for j in range(4):
        ell = 3-j
        acc = _rg_mul(row_num[ell], _rg_pow(c4, j))
        for t in range(j):
            term = _rg_prod((g[ell][t], n[t],
                             _rg_pow(c4, j-t-1)))
            acc = _rg_sub(acc, term)
        n.append(_rg_scale(acc, (-1)**j))
        _rg_need(len(n[-1])-1 <= 14+31*j, "jet numerator degree")
    return tuple(n)


def _rg_hermite(low, high):
    # s polynomial with z-polynomials as coefficients. y=s-1,t=s-2.
    out = [_RG_ZERO for _ in range(8)]
    y = (_RGQ(-1), _RGQ(1))
    t = (_RGQ(-2), _RGQ(1))

    def add_outer(sp, zp):
        _rg_need(len(sp) <= 8, "Hermite s degree")
        for i, v in enumerate(sp):
            out[i] = _rg_add(out[i], _rg_scale(zp, v))

    def jet(a, k):
        acc = _RG_ZERO
        for i in range(k, 8):
            acc = _rg_add(acc, _rg_scale(
                out[i], _rg_qmul(_rg_fall(i, k), _rg_qpow(a, i-k))))
        return acc

    for j in range(4):
        add_outer(_rg_pow(y, j),
                  _rg_scale(low[j], _RGQ(1, _rg_fact(j))))
    # Tail = y^4 * a(t), determine a's Taylor coefficients at t=0.
    # Compute all residual derivatives before adding the tail.
    residual = [_rg_scale(_rg_sub(high[j], jet(2, j)),
                          _RGQ(1, _rg_fact(j))) for j in range(4)]
    for k in range(4):
        acc = _RG_ZERO
        for j in range(k+1):
            n = k-j
            acc = _rg_add(acc, _rg_scale(
                residual[j], (-1)**n * _rg_comb(3+n, n)))
        add_outer(_rg_mul(_rg_pow(y, 4), _rg_pow(t, k)), acc)
    for j in range(4):
        _rg_need(jet(1, j) == low[j] and jet(2, j) == high[j],
                 "Hermite endpoint mismatch")
    while len(out) > 1 and out[-1] == _RG_ZERO:
        out.pop()
    return tuple(out)


def _rg_F_at_z(cs, b, z):
    b_at = _rg_poly(_rg_eval(p, z) for p in b)
    ans = _RG_ZERO
    for j in range(1, 5):
        c_at = _rg_c_at_z(cs[j-1], j, z)
        term = _rg_diff(_rg_mul(c_at, b_at), j)
        ans = _rg_add(ans, _rg_scale(term, (-1)**j))
    _rg_need(len(ans) <= 68, "F_s degree")
    return ans


def make_witness():
    # Hard annulus, rho=1/2, s=[1,2], q=1, tau=4*s^3/15.
    e = (_RGQ(1), _RGQ(1, 2), _RGQ(1, 4), _RGQ(3, 4))
    slopes = tuple(_rg_qdiv(-1, _rg_qmul(v, v)) for v in e)
    clear = tuple(_rg_poly((1, v)) for v in slopes)
    n1_clear = tuple(_rg_poly((0, v)) for v in slopes)
    bo, bi, bl, bu = clear
    bx = _rg_mul(bl, bu)
    n1x = _rg_add(_rg_scale(bx, -1),
                  _rg_add(_rg_mul(n1_clear[2], bu),
                          _rg_mul(n1_clear[3], bl)))
    branches = (bo, bi, bx)
    nums = tuple(_rg_normalized_nums(bg, n1)
                 for bg, n1 in zip(branches,
                                   (n1_clear[0], n1_clear[1], n1x)))

    # Scaled normalized branch Wronskian -> polynomials P_j(x).
    cols = tuple(_rg_scaled_column(bg, nn, 3)
                 for bg, nn in zip(branches, nums))
    edge = _rg_prod(_rg_pow(_rg_poly((-_rg_qmul(v, v), 1)), 5)
                    for v in e)
    cs = []
    for m in range(4):
        rows = tuple(i for i in range(4) if i != m)
        p = _rg_scale(_rg_det3(cols, rows), (-1)**(m+1))
        p = _rg_mul(_rg_drop(p), edge)
        j = m+1
        _rg_need(len(p)-1 <= 31, "c_j z degree")
        _rg_need(all(j-2+2*i >= 0 for i, v in enumerate(p) if v)
                 and _rg_c_sdegree(p, j) <= 60+j,
                 "c_j s polynomial")
        cs.append(p)
    cs = tuple(cs)

    ec = {a: tuple(_rg_scaled_column(bg, nn, 2, a)
                   for bg, nn in zip(branches, nums)) for a in (1, 2)}
    # A_e from (inner,cross,outer) at U; B_e from (outer,cross,inner) at L.
    An = _rg_drop(_rg_det3((ec[2][1], ec[2][2], ec[2][0]), (0, 1, 2)))
    Bn = _rg_drop(_rg_det3((ec[1][0], ec[1][2], ec[1][1]), (0, 1, 2)))
    _rg_need(An[0] == _RGQ(-9, 2) and Bn[0] == 9,
             "endpoint derivative DC functions")
    _rg_need(len(An) <= 8 and len(Bn) <= 8, "endpoint A/B degree")

    def Mnum(a, first, n):
        rows = tuple(i for i in range(3) if i != n)
        return _rg_scale(_rg_det2((ec[a][first], ec[a][2]), rows),
                         (-1)**n)

    row_U = [_RG_ZERO] + [_rg_mul(Bn, Mnum(2, 1, n))
                          for n in range(3)]
    row_L = [_RG_ZERO] + [_rg_scale(_rg_mul(An, Mnum(1, 0, n)), 2)
                          for n in range(3)]
    _rg_need(all(len(p)-1 <= 14 for p in row_L+row_U),
             "endpoint row degree")
    _rg_need(_rg_qsum(_rg_qmul(row_U[j][0], _rg_qmul(
                 _rg_fall(3, j), _rg_qpow(2, 3-j)))
                 for j in range(4)) == -81 and
             _rg_qsum(_rg_qmul(row_L[j][0], _rg_fall(3, j))
                      for j in range(4)) == 162,
             "endpoint cubic DC rows")

    q_all = {a: _rg_varscale(_rg_pow(_rg_prod(clear), 2), _rg_qmul(a, a))
             for a in (1, 2)}
    q_ix_U = _rg_varscale(_rg_pow(_rg_mul(bi, bx), 2), 4)
    q_ox_L = _rg_pow(_rg_mul(bo, bx), 2)
    dl = _rg_mul(q_all[2], q_ox_L)
    du = _rg_mul(q_all[1], q_ix_U)
    _rg_need(dl[0] == 1 and du[0] == 1 and
             len(dl)-1 <= 14 and len(du)-1 <= 14, "literal row denominators")
    gl, cl = _rg_endpoint_green(cs, 1)
    gu, cu = _rg_endpoint_green(cs, 2)
    nl = _rg_jet_nums(gl, cl, row_L)
    nu = _rg_jet_nums(gu, cu, row_U)
    d0 = _rg_prod((dl, du, _rg_pow(cl, 4), _rg_pow(cu, 4)))
    _rg_need(d0[0] != 0, "D0 at zero")
    d0_value = d0[0]
    inv = _rg_qdiv(1, d0_value)
    D = _rg_scale(d0, inv)
    _rg_need(D[0] == 1, "clearing not normalized")

    def cleared(nums_a, other_d, own_c, other_c):
        ans = []
        other = _rg_mul(other_d, _rg_pow(other_c, 4))
        for j in range(4):
            p = _rg_scale(_rg_prod((nums_a[j], other,
                                    _rg_pow(own_c, 3-j))), inv)
            _rg_need(len(p)-1 <= 245, "cleared jet degree")
            ans.append(p)
        return tuple(ans)

    low = cleared(nl, du, cl, cu)
    high = cleared(nu, dl, cu, cl)
    # Independent direct polynomial verification of the endpoint equations.
    common_cl4_cu4 = _rg_mul(_rg_pow(cl, 4), _rg_pow(cu, 4))
    for g, jets, row, other_d in ((gl, low, row_L, du),
                                  (gu, high, row_U, dl)):
        D_over_Da = _rg_scale(_rg_mul(other_d, common_cl4_cu4), inv)
        for ell in range(4):
            left = _RG_ZERO
            for t in range(4):
                left = _rg_add(left, _rg_mul(g[ell][t], jets[t]))
            _rg_need(left == _rg_mul(row[ell], D_over_Da),
                     "cleared Green endpoint identity")
    b = _rg_hermite(low, high)
    _rg_need(len(b)-1 <= 7 and max(len(p)-1 for p in b) <= 245,
             "Hermite polynomial degree")

    z_low, z_high = _RGQ(1, 256), _RGQ(49, 64)
    for z in (z_low, z_high):
        _rg_need(all(_rg_eval(p, z) != 0 for p in (D, dl, du, cl, cu)),
                 "fixed probe denominator zero")
    F0 = _rg_F_at_z(cs, b, _RGQ(0))
    F_low = _rg_F_at_z(cs, b, z_low)
    F_high = _rg_F_at_z(cs, b, z_high)
    _rg_need(F_low != _RG_ZERO and F_high != _RG_ZERO,
             "zero signed contrast at diagnostic")
    dc = _RGQ(0)
    for a, v in enumerate(F0):
        dc = _rg_qadd(dc, _rg_qmul(v, _rg_qdiv(
            _rg_qadd(_rg_qpow(2, a+4), -1), a+4)))
    _rg_need(dc == 243, "DC true cubic moment")

    Wb = _RGQ(0)
    for a, p in enumerate(b):
        Wb = _rg_qadd(Wb, _rg_qmul(_rg_qpow(2, a), _rg_poly_weight(p)))
    B_F = _RGQ(0)
    for j in range(1, 5):
        B_F = _rg_qadd(B_F, _rg_qmul(
            _rg_qdiv(_rg_fall(67+j, j), _rg_qpow(2, j)),
            _rg_qmul(_rg_c_weight(cs[j-1], j), Wb)))
    _rg_need(B_F.numerator > 0, "positive coefficient norm")
    N = 556
    C_N = _RGQ(2)
    for j in range(1, N+1):
        C_N = _rg_qmul(C_N, _RGQ(2*j+1, 2*j))
    B_space = _rg_qmul(_rg_qmul(C_N, C_N), _rg_qmul(
        _rg_qpow(2, 2*N+277), _rg_qpow(8*N, 554)))
    B = _rg_qmul(B_space, B_F)
    A_D = _RGQ(324, 5)  # (4/15)*243
    epsilon = _rg_qdiv(1, _rg_qmul(64, _rg_qsum((1, B, B_space, A_D))))
    pnormal, pneg = _rg_qmul(epsilon, B), _rg_qmul(epsilon, B_space)
    spin = _rg_qmul(2, _rg_qmul(epsilon, A_D))
    _rg_need(pnormal.numerator > 0 and _rg_qlt(pnormal, _RGQ(1, 64))
             and pneg.numerator > 0 and _rg_qlt(pneg, _RGQ(1, 64))
             and _rg_qlt(spin, _RGQ(1, 32)),
             "positive physical source guard")

    return {
        "F0": F0, "F_low": F_low, "F_high": F_high,
        "epsilon": epsilon, "D0_value": d0_value, "dc": dc,
        "B_F": B_F, "B_space": B_space,
        "degree_metadata": {
            "c_s": [_rg_c_sdegree(p, j+1) for j, p in enumerate(cs)],
            "c_z": [len(p)-1 for p in cs],
            "b_s": len(b)-1, "b_z": max(len(p)-1 for p in b),
            "F_s_bound": 67, "F_z_bound": 276,
        },
        "normalization_ok": True, "endpoint_guards_ok": True,
    }

# BEGIN INERT INTEGRATION RUNNER (append once after the sealed make_witness generator)
import hashlib as _ix_hashlib
import json as _ix_json
import math as _ix_math
import sys as _ix_sys
import time as _ix_time
from fractions import Fraction as _ix_F

_IX_MAX_BITS = 65536
_IX_SOFT_WALL = 23
_IX_OUTPUT_LIMIT = 16 * 1024
_IX_M = 256
_IX_SCALE = 10**18
_IX_START = None
_IX_WORK = 0
_IX_FIXTURE = "annular-touching-half-1-2-fourier-transfer-v1"


class _IXHold(Exception):
    pass


def _ix_need(ok, label):
    if not ok:
        raise _IXHold(label)


def _ix_tick(force=False):
    global _IX_WORK
    _IX_WORK += 1
    if force or _IX_WORK % 256 == 0:
        _ix_need(_IX_START is not None, "missing start guard")
        _ix_need(_ix_time.monotonic() - _IX_START < _IX_SOFT_WALL,
                 "soft time guard; independent hard watchdog still required")


def _ix_bits(n):
    return abs(n).bit_length()


def _ix_q(x):
    _ix_tick()
    _ix_need(type(x) in (int, _ix_F), "non-exact rational value")
    f = _ix_F(x)
    _ix_need(_ix_bits(f.numerator) <= _IX_MAX_BITS and
             _ix_bits(f.denominator) <= _IX_MAX_BITS,
             "rational bit-length cap")
    return f


def _ix_iprod(a, b):
    if not a or not b:
        return 0
    _ix_need(_ix_bits(a) + _ix_bits(b) <= _IX_MAX_BITS,
             "integer product preflight cap")
    return a * b


def _ix_iadd(a, b):
    _ix_need(max(_ix_bits(a), _ix_bits(b)) + 1 <= _IX_MAX_BITS,
             "integer sum preflight cap")
    return a + b


def _ix_mul(a, b):
    a, b = _ix_q(a), _ix_q(b)
    if not a or not b:
        return _ix_F(0)
    g = _ix_math.gcd(abs(a.numerator), b.denominator)
    h = _ix_math.gcd(abs(b.numerator), a.denominator)
    n = _ix_iprod(a.numerator // g, b.numerator // h)
    d = _ix_iprod(a.denominator // h, b.denominator // g)
    return _ix_q(_ix_F(n, d))


def _ix_add(a, b):
    a, b = _ix_q(a), _ix_q(b)
    if not a:
        return b
    if not b:
        return a
    g = _ix_math.gcd(a.denominator, b.denominator)
    u = a.denominator // g
    v = b.denominator // g
    n = _ix_iadd(_ix_iprod(a.numerator, v),
                 _ix_iprod(b.numerator, u))
    d = _ix_iprod(a.denominator, v)
    return _ix_q(_ix_F(n, d))


def _ix_sub(a, b):
    return _ix_add(a, -_ix_q(b))


def _ix_div(a, b):
    b = _ix_q(b)
    _ix_need(b != 0, "rational division zero")
    return _ix_mul(a, _ix_F(b.denominator, b.numerator))


def _ix_cmp(a, b):
    # Compare exact rationals without an unguarded denominator cross product.
    a, b = _ix_q(a), _ix_q(b)
    g = _ix_math.gcd(a.denominator, b.denominator)
    left = _ix_iprod(a.numerator, b.denominator // g)
    right = _ix_iprod(b.numerator, a.denominator // g)
    return (left > right) - (left < right)


def _ix_pow(x, n):
    _ix_need(type(n) is int and n >= 0, "power index")
    x = _ix_q(x)
    out = _ix_F(1)
    while n:
        if n & 1:
            out = _ix_mul(out, x)
        n >>= 1
        if n:
            x = _ix_mul(x, x)
    return out


def _ix_powers(x, n):
    out = [_ix_F(1)]
    for _ in range(n):
        out.append(_ix_mul(out[-1], x))
    return out


def _ix_pairadd(p, q):
    return (_ix_add(p[0], q[0]), _ix_add(p[1], q[1]))


def _ix_pairscale(p, c):
    return (_ix_mul(p[0], c), _ix_mul(p[1], c))


def _ix_atan_bounds(x):
    x = _ix_q(x)
    xx = _ix_mul(x, x)
    power = x
    total = _ix_F(0)
    # Exactly 32 terms, ending with a negative term for x > 0.
    for j in range(32):
        term = _ix_div(power, 2*j+1)
        total = _ix_add(total, term if j % 2 == 0 else -term)
        power = _ix_mul(power, xx)
    return total, _ix_add(total, _ix_div(power, 65))


def _ix_pi_bounds():
    a, b = _ix_atan_bounds(_ix_F(1, 5)), _ix_atan_bounds(_ix_F(1, 239))
    lo = _ix_sub(_ix_mul(16, a[0]), _ix_mul(4, b[1]))
    hi = _ix_sub(_ix_mul(16, a[1]), _ix_mul(4, b[0]))
    _ix_need(_ix_cmp(lo, 3) > 0 and _ix_cmp(lo, hi) < 0 and
             _ix_cmp(hi, 4) < 0, "Machin pi interval")
    _ix_need(_ix_cmp(_ix_sub(hi, lo), _ix_F(1, 10**30)) < 0,
             "Machin pi width")
    return lo, hi


def _ix_series():
    # Coefficients in H_M(y) = 1 + (4/pi) sum h_j y^(2j+1).
    h = [_ix_F(-1)]
    for j in range(1, _IX_M+1):
        denominator = _ix_iprod(_ix_iprod(4**j, 2*j-1), 2*j+1)
        c = _ix_q(_ix_F(_ix_math.comb(2*j, j), denominator))
        _ix_need(_ix_cmp(c, 0) > 0 and _ix_cmp(c, 1) <= 0,
                 "clear series coefficient")
        h.append(c)
    tail = _ix_mul(_ix_F(128, 15), _ix_pow(_ix_F(7, 8), 515))
    _ix_need(_ix_cmp(tail, _ix_F(1, 10**18)) < 0, "fixed clear-series tail")
    return tuple(h), tail


def _ix_coeffs(seq, label):
    _ix_need(type(seq) is tuple and 1 <= len(seq) <= 68,
             label + " s-degree cap")
    _ix_need(all(type(x) is _ix_F for x in seq),
             label + " coefficient type")
    out = tuple(_ix_q(x) for x in seq)
    _ix_need(len(out) == 1 or out[-1] != 0, label + " untrimmed polynomial")
    return out


def _ix_integral_poly(p, a, b, k=0):
    # Exact monomial integral of s^k p(s) on [a,b].
    n = len(p) + k
    pa, pb = _ix_powers(a, n), _ix_powers(b, n)
    total = _ix_F(0)
    for j, x in enumerate(p):
        if x:
            t = j+k+1
            term = _ix_div(_ix_sub(pb[t], pa[t]), t)
            total = _ix_add(total, _ix_mul(x, term))
    return total


def _ix_weight(p):
    powers = _ix_powers(_ix_F(2), len(p)-1)
    s = _ix_F(0)
    for j, x in enumerate(p):
        s = _ix_add(s, _ix_mul(abs(x), powers[j]))
    return s


def _ix_normalize(p):
    s = _ix_weight(p)
    _ix_need(_ix_cmp(s, 0) > 0, "zero diagnostic coefficient normalizer")
    scaled = tuple(_ix_div(x, s) for x in p)
    _ix_need(_ix_weight(scaled) == 1, "diagnostic coefficient norm")
    return scaled, s


def _ix_moments(p, a, b):
    # M+1 odd powers plus mass; exact arithmetic, powers cached.
    max_power = len(p) + 2*_IX_M + 1
    pa, pb = _ix_powers(a, max_power), _ix_powers(b, max_power)
    moments = {}
    for k in [0] + list(range(1, 2*_IX_M+2, 2)):
        total = _ix_F(0)
        for j, x in enumerate(p):
            if x:
                t = j+k+1
                v = _ix_div(_ix_sub(pb[t], pa[t]), t)
                total = _ix_add(total, _ix_mul(x, v))
        moments[k] = total
        _ix_tick(True)
    return moments


def _ix_clear_low(moments, v, h):
    # Exact A+B/pi for integral of the fixed clear series.
    power = _ix_q(v)
    vv = _ix_mul(power, power)
    b = _ix_F(0)
    for j, c in enumerate(h):
        b = _ix_add(b, _ix_mul(_ix_mul(c, power), moments[2*j+1]))
        power = _ix_mul(power, vv)
    return moments[0], _ix_mul(4, b)


def _ix_low_pair(p, h):
    # r=1/16, all clear branches active and cross saturated.
    moments = _ix_moments(p, _ix_F(1), _ix_F(2))
    first = _ix_clear_low(moments, _ix_F(1, 16), h)
    second = _ix_clear_low(moments, _ix_F(1, 8), h)
    out = _ix_pairadd(first, _ix_pairscale(second, _ix_F(1, 4)))
    out = _ix_pairadd(out, (_ix_mul(_ix_F(-1, 2), moments[0]), _ix_F(0)))
    return _ix_pairscale(out, _ix_F(4, 3))


def _ix_beta_full(p):
    # M_n = rational + pi * rational. B_j = rational + rational/pi.
    moments = [(_ix_F(0), _ix_F(1, 4)), (_ix_F(1, 3), _ix_F(0))]
    for n in range(2, len(p)+1):
        moments.append(_ix_pairscale(moments[n-2], _ix_F(n-1, n+2)))
    inv_r = _ix_F(8, 7)
    power = inv_r
    out = (_ix_F(0), _ix_F(0))
    for j, x in enumerate(p):
        m = moments[j+1]
        bj = _ix_pairscale((m[1], m[0]), _ix_F(4, j+1))
        out = _ix_pairadd(out, _ix_pairscale(bj, _ix_mul(x, power)))
        power = _ix_mul(power, inv_r)
    return out


def _ix_high_pair(p, h):
    # r=7/8, outer only: full [0,8/7] minus low [0,1].
    full = _ix_beta_full(p)
    moments = _ix_moments(p, _ix_F(0), _ix_F(1))
    low = _ix_clear_low(moments, _ix_F(7, 8), h)
    return _ix_pairscale(_ix_pairadd(full, _ix_pairscale(low, -1)),
                         _ix_F(4, 3))


def _ix_enclose(pair, debit, pi):
    a, b = pair
    # Explicit fixed compact-series/full-moment coefficient sanity bound.
    _ix_need(_ix_cmp(abs(b), 30) < 0, "reciprocal-pi coefficient bound")
    u, v = _ix_div(b, pi[0]), _ix_div(b, pi[1])
    smaller, larger = (u, v) if _ix_cmp(u, v) <= 0 else (v, u)
    lo = _ix_sub(_ix_add(a, smaller), debit)
    hi = _ix_add(_ix_add(a, larger), debit)
    _ix_need(_ix_cmp(lo, hi) <= 0, "interval ordering")
    return lo, hi


def _ix_hex(q):
    q = _ix_q(q)
    return [format(q.numerator, "x"), format(q.denominator, "x")]


def _ix_pack(obj):
    return _ix_json.dumps(obj, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=True).encode("ascii")


def _ix_digest_rows(rows):
    return _ix_hashlib.sha256(_ix_pack([_ix_hex(q) for q in rows])).hexdigest()


def _ix_decimal(ticks):
    sign = "-" if ticks < 0 else ""
    n = abs(ticks)
    return sign + str(n // _IX_SCALE) + "." + format(n % _IX_SCALE, "018d")


def _ix_print_interval(interval):
    # Exact outward decimal endpoints with 18 places; acceptance on those endpoints.
    lo, hi = interval
    x = _ix_mul(lo, _IX_SCALE)
    y = _ix_mul(hi, _IX_SCALE)
    l = x.numerator // x.denominator
    u = -((-y.numerator) // y.denominator)
    lq, uq = _ix_F(l, _IX_SCALE), _ix_F(u, _IX_SCALE)
    _ix_need(_ix_cmp(lq, lo) <= 0 and _ix_cmp(lo, hi) <= 0 and
             _ix_cmp(hi, uq) <= 0, "outward decimal enclosure")
    width = _ix_sub(uq, lq)
    record = {
        "lower": _ix_decimal(l),
        "upper": _ix_decimal(u),
        "exact_display_width": _ix_decimal(u-l),
        "exact_rational_interval_sha256": _ix_digest_rows(interval),
    }
    return lq, uq, width, record


def _ix_check_metadata(w):
    _ix_need(type(w) is dict, "generator result type")
    for k in ("F0", "F_low", "F_high", "epsilon", "D0_value", "dc",
              "B_F", "B_space", "degree_metadata", "normalization_ok",
              "endpoint_guards_ok"):
        _ix_need(k in w, "missing generator field " + k)
    _ix_need(w["normalization_ok"] is True and w["endpoint_guards_ok"] is True,
             "normalization/divisibility/endpoint guards")
    for k in ("epsilon", "D0_value", "dc", "B_F", "B_space"):
        _ix_need(type(w[k]) is _ix_F, "generator exact type " + k)
        _ix_q(w[k])
    _ix_need(w["D0_value"] != 0 and w["dc"] == 243, "generator DC guards")
    md = w["degree_metadata"]
    _ix_need(type(md) is dict, "degree metadata")
    for k in ("c_s", "c_z"):
        _ix_need(type(md.get(k)) in (list, tuple) and len(md[k]) == 4 and
                 all(type(x) is int for x in md[k]), "degree list " + k)
    _ix_need(all(0 <= x <= 61+j for j, x in enumerate(md["c_s"])) and
             all(0 <= x <= 31 for x in md["c_z"]), "operator degree cap")
    for key, cap in (("b_s",7), ("b_z",245), ("F_s_bound",67), ("F_z_bound",276)):
        _ix_need(type(md.get(key)) is int and 0 <= md[key] <= cap,
                 "degree cap " + key)
    f0 = _ix_coeffs(w["F0"], "F0")
    fl = _ix_coeffs(w["F_low"], "F_low")
    fh = _ix_coeffs(w["F_high"], "F_high")
    _ix_need(max(len(f0),len(fl),len(fh))-1 <= md["F_s_bound"],
             "reported F degree bound")
    _ix_need(_ix_integral_poly(f0, _ix_F(1), _ix_F(2), 3) == 243,
             "independent exact cubic DC pairing")
    _ix_need(_ix_cmp(w["B_F"], 0) > 0 and _ix_cmp(w["B_space"], 0) > 0,
             "positivity norm bound")
    B = _ix_mul(w["B_F"], w["B_space"])
    mass = _ix_F(4,15)*243
    denom = _ix_mul(64, _ix_add(_ix_add(_ix_add(1,B),w["B_space"]),mass))
    eps = _ix_div(1, denom)
    _ix_need(w["epsilon"] == eps and _ix_cmp(eps, 0) > 0,
             "global amplitude identity")
    _ix_need(_ix_cmp(_ix_mul(eps,B), _ix_F(1,64)) < 0 and
             _ix_cmp(_ix_mul(eps,w["B_space"]), _ix_F(1,64)) < 0 and
             _ix_cmp(_ix_mul(_ix_mul(2,eps),mass), _ix_F(1,32)) < 0,
             "positive baseline/tensor and negative-control reserves")
    return f0, fl, fh, md, eps


def _ix_emit(record):
    record["elapsed_ms"] = int((_ix_time.monotonic() - _IX_START) * 1000)
    line = _ix_pack(record) + b"\n"
    if len(line) > _IX_OUTPUT_LIMIT:
        small = {"fixture": _IX_FIXTURE, "status": "HOLD", "reason": "receipt size cap"}
        _ix_sys.stdout.buffer.write(_ix_pack(small)+b"\n")
        return False
    _ix_sys.stdout.buffer.write(line)
    return True


def _ix_main():
    global _IX_START
    _IX_START = _ix_time.monotonic()
    record = {"fixture": _IX_FIXTURE, "status": "HOLD",
              "scope": "true-normalized-signed-Fourier-transfer-only",
              "rho": "1/2", "band": ["1", "2"], "q": "1", "tau": "4*s^3/15",
              "probes": ["1/16", "7/8"], "M": _IX_M,
              "hard_watchdog_required": True}
    try:
        _ix_need(len(_ix_sys.argv) == 1, "no alternate invocation arguments")
        # Historical source identity is checked independently before launch.
        with open(__file__, "rb") as src:
            record["combined_source_sha256"] = _ix_hashlib.sha256(src.read()).hexdigest()
        _ix_tick(True)
        w = make_witness()
        _ix_tick(True)
        f0, fl, fh, md, eps = _ix_check_metadata(w)
        pl, sl = _ix_normalize(fl)
        ph, sh = _ix_normalize(fh)
        s0 = _ix_weight(f0)
        _ix_need(all(_ix_cmp(v, w["B_F"]) <= 0 for v in (s0, sl, sh)),
                 "factorized norm dominates three fixed slices")
        record["coefficient_norm_guard"] = True
        record["degree_metadata"] = md
        record["coefficient_pair_encoding"] = "reduced signed lowercase hexadecimal numerator, denominator"
        record["F0_sha256"] = _ix_digest_rows(f0)
        record["F_low_sha256"] = _ix_digest_rows(fl)
        record["F_high_sha256"] = _ix_digest_rows(fh)
        record["S_low"] = _ix_hex(sl)
        record["S_high"] = _ix_hex(sh)
        record["global_epsilon"] = _ix_hex(eps)
        record["positivity_metadata_sha256"] = _ix_digest_rows(
            (w["D0_value"], w["B_F"], w["B_space"], eps))
        record["dc"] = "243"
        record["covariance_difference_axis"] = _ix_hex(_ix_mul(eps, _ix_F(1296,5)))
        _ix_tick(True)
        pi = _ix_pi_bounds()
        h, tail = _ix_series()
        record["pi_interval_sha256"] = _ix_digest_rows(pi)
        record["tail_bound_sha256"] = _ix_digest_rows((tail,))
        record["intervals"] = {}
        limit = _ix_F(1, 10**12)
        probes = (
            ("low", pl, _ix_low_pair, _ix_F(5,3)),
            ("high", ph, _ix_high_pair, _ix_F(4,3)),
            ("negative_constant_spin", (_ix_F(1),), _ix_low_pair, _ix_F(5,3)),
        )
        # Fixed sequence. Preserve evaluated intervals; no fallback on any failure.
        for name, p, evaluator, debit_factor in probes:
            _ix_tick(True)
            pair = evaluator(p, h)
            enclosed = _ix_enclose(pair, _ix_mul(debit_factor, tail), pi)
            # Test the exact rational interval before any outward decimal enlargement.
            exact_good = (_ix_cmp(enclosed[0], _ix_F(2,3)) > 0
                          if name == "negative_constant_spin" else
                          _ix_cmp(enclosed[0], 0) <= 0 and _ix_cmp(enclosed[1], 0) >= 0)
            lo, hi, width, info = _ix_print_interval(enclosed)
            info["exact_rational_acceptance"] = exact_good
            info["exact_endpoint_signs"] = [_ix_cmp(v, 0) for v in enclosed]
            record["intervals"][name] = info
            _ix_need(_ix_cmp(width, limit) <= 0, "interval width guard " + name)
            good = (_ix_cmp(lo, _ix_F(2,3)) > 0
                    if name == "negative_constant_spin" else
                    _ix_cmp(lo, 0) <= 0 and _ix_cmp(hi, 0) >= 0)
            if not exact_good or not good:
                record["status"] = "FAIL"
                record["reason"] = "predetermined transfer acceptance " + name
                return 2 if _ix_emit(record) else 3
        _ix_tick(True)
        record["status"] = "PASS"
        return 0 if _ix_emit(record) else 3
    except _IXHold as err:
        record["reason"] = str(err)
    except Exception as err:
        record["reason"] = "unexpected generator/consumer exception: " + type(err).__name__
    _ix_emit(record)
    return 3


if __name__ == "__main__":
    _ix_sys.exit(_ix_main())
# END INERT INTEGRATION RUNNER
```
