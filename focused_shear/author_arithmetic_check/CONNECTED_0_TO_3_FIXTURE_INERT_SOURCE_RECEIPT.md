# Inert Python source: companion connected 0-3 rational fixture

**No executable run, compile or import has been performed.** Private durable source for independent Redteam pre-run audit. The parent authorizes any later staging/execution separately. This fixture uses only argparse, json and fractions in the Python standard library. It computes polynomial coefficients, not optics, photon data or a Hankel replay. The ASCII Python fence body is the exact materialization source, including one final LF.

Locked derivations: CONNECTED_0_TO_3_FIXTURE_SPEC.md.

## Expected exact CLI receipts (hand-derived, not observed)

Apply the source as fixture.py. All displayed JSON records terminate in one LF. No output has been collected.

- python3 fixture.py → exit 0; stdout:
{"fixed_chart":[5,6,4],"fixture":"connected-0-3-fractions-v1","intrinsic_negative_controls":"PASS","one":[2,3,4,4],"scope":"coefficient-algebra-only","selected":{"l_map_rank":5,"l_normal_rank":1,"q_det":"-10/19","quotient_rank":3,"redesigned":[6,6,7]},"status":"PASS","three":{"design_rank":8,"l_map_rank":6,"q_map_rank":8,"q_normal_rank":2,"q_nullity":1,"quotient_rank":3},"zero":[2,2]}
- python3 fixture.py --negative confluence-sign → exit 41; stdout:
{"check":"fixed_confluent_numerator","fixture":"connected-0-3-fractions-v1","negative":"confluence-sign","status":"EXPECTED_REJECTION"}
- python3 fixture.py --negative redesign-coordinate → exit 42; stdout:
{"check":"redesign_coordinate","fixture":"connected-0-3-fractions-v1","negative":"redesign-coordinate","status":"EXPECTED_REJECTION"}

An unexpected comparison failure returns exit 1, not an expected negative result. Nonzero mutation exits are distinct by design. Neither the success case nor the mutation controls may be described as a general proof or as any optical/device test.

## Exact source

```python
#!/usr/bin/env python3
"""Inert exact coefficient checker; see associated acceptance specification."""
import argparse
import json
from fractions import Fraction as F


NAME = "connected-0-3-fractions-v1"
MAX_DEG = 12
FAIL_MODES = {
    "confluence-sign": ("fixed_confluent_numerator", 41),
    "redesign-coordinate": ("redesign_coordinate", 42),
}


class CheckFailed(Exception):
    pass


def require(condition, check):
    if not condition:
        raise CheckFailed(check)


def p(*coeffs):
    out = [F(c) for c in coeffs] or [F(0)]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


ZERO, ONE, S = p(0), p(1), p(0, 1)
BASE = (ONE, S)
LO, HI = F(1, 2), F(1)


def cf(a, j):
    return a[j] if 0 <= j < len(a) else F(0)


def deg(a):
    return -1 if a == ZERO else len(a) - 1


def mono(j):
    return p(*([0] * j + [1]))


def scale(c, a):
    return p(*(c * v for v in a))


def add(*a):
    return p(*(sum(cf(b, j) for b in a)
               for j in range(max((len(b) for b in a), default=0))))


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return p(*out)


def divmod_poly(a, b):
    require(b != ZERO, "nonzero_polynomial_denominator")
    quo = ZERO
    while a != ZERO and deg(a) >= deg(b):
        tip = scale(a[-1] / b[-1], mono(deg(a) - deg(b)))
        quo = add(quo, tip)
        a = sub(a, mul(tip, b))
    return quo, a


def rows_from_cols(cols):
    return list(zip(*cols))


def rref(rows, ncols):
    mat = [[F(v) for v in row] for row in rows]
    require(all(len(row) == ncols for row in mat), "matrix_shape")
    pivots = []
    for col in range(ncols):
        here = len(pivots)
        pivot = next((j for j in range(here, len(mat)) if mat[j][col]), None)
        if pivot is None:
            continue
        mat[here], mat[pivot] = mat[pivot], mat[here]
        pivot_value = mat[here][col]
        mat[here] = [v / pivot_value for v in mat[here]]
        for j, row in enumerate(mat):
            if j != here and row[col]:
                factor = row[col]
                mat[j] = [x - factor * y for x, y in zip(row, mat[here])]
        pivots.append(col)
    return mat, pivots


def rank_rows(rows, ncols):
    return len(rref(rows, ncols)[1])


def canonical_nonzero(vec):
    first = next(v for v in vec if v)
    return tuple(v / first for v in vec)


def kernel_rows(rows, ncols):
    mat, pivots = rref(rows, ncols)
    basis = []
    for c in range(ncols):
        if c in pivots:
            continue
        v = [F(0)] * ncols
        v[c] = F(1)
        for j, pivot in enumerate(pivots):
            v[pivot] = -mat[j][c]
        basis.append(canonical_nonzero(v))
    return basis


def rank_poly(cols):
    require(all(deg(a) <= MAX_DEG for a in cols), "ambient_degree")
    rows = [tuple(cf(a, j) for a in cols) for j in range(MAX_DEG + 1)]
    return rank_rows(rows, len(cols))


def in_span(cols, a):
    return rank_poly(cols + (a,)) == rank_poly(cols)


def pair_span(base, generators):
    return base + tuple(a for g in generators for a in (g, mul(S, g)))


def normal_constraint_rows(nums, denominator, normal_deg, guard_deg):
    cols = []
    for n in nums:
        for j in range(normal_deg + 1):
            quo, rem = divmod_poly(mul(n, mono(j)), denominator)
            require(deg(quo) <= MAX_DEG, "normal_ambient_degree")
            cols.append(tuple(cf(rem, k) for k in range(deg(denominator))) +
                        tuple(cf(quo, k)
                              for k in range(guard_deg + 1, MAX_DEG + 1)))
    return rows_from_cols(cols)


def coefficient_rows(normal, normal_deg):
    return [tuple(cf(a, j) for j in range(normal_deg + 1)) for a in normal]


def det3(a):
    (a0, a1, a2), (b0, b1, b2), (c0, c1, c2) = a
    return (a0 * (b1*c2 - b2*c1) - a1 * (b0*c2 - b2*c0)
            + a2 * (b0*c1 - b1*c0))


def residual_lower(bounds):
    require(all(0 <= l <= u <= 1 for l, u in bounds), "mask_probability_bounds")
    result = 1 - sum(u for _, u in bounds)
    require(result >= 0, "mask_exclusive_sum")
    return result


def fixtures(negative):
    # Zero and one use the actual target rows, not samples of them.
    zero = [rank_poly(BASE), rank_poly(BASE + (ONE, ZERO, ZERO))]
    require(zero == [2, 2], "zero_ranks")
    a1 = add(ONE, scale(F(1, 8), mono(3)))
    h1 = add(p(F(1, 4)), scale(F(1, 8), mono(3)))
    w1 = pair_span(BASE, (h1,))
    one = [rank_poly(BASE), rank_poly(BASE + (a1,)),
           rank_poly(w1), rank_poly(w1 + (a1,))]
    require(one == [2, 3, 4, 4], "one_ranks")
    require(a1 == add(p(F(3, 4)), h1), "one_target_identity")
    lo1, hi1 = (F(1, 4) + t**3 / 8 for t in (LO, HI))
    require((lo1, hi1) == (F(17, 64), F(3, 8)), "one_mask_bounds")
    require(residual_lower(((lo1, hi1),)) == F(5, 8), "one_residual_bound")

    # Fixed chart: analytic probability bounds via exact factorizations.
    P = p(0, 1, 1)
    Pmin, Pmax = F(3, 4), F(2)
    b, c = F(9, 19), F(10, 19)
    Q = add(mono(6), scale(b, mono(5)))
    require(sub(P, p(Pmin)) == mul(p(-LO, 1), p(F(3, 2), 1)),
            "denominator_lower_factor")
    require(sub(p(Pmax), P) == mul(p(1, -1), p(2, 1)),
            "denominator_upper_factor")
    require(sub(add(ONE, S), scale(2, mono(2))) == mul(p(1, -1), p(1, 2)),
            "fixed_second_selector_bound_factor")
    require(2 * LO == 1 and HI == 1, "fixed_first_selector_bound")
    require(residual_lower(((F(1, 6), F(1, 3)),
                            (F(0), F(1, 12)))) == F(7, 12),
            "fixed_residual_bound")
    bp = (P, mul(S, P))
    np, nh = p(1, 1), mono(3)
    wf = pair_span(bp, (scale(F(1, 6), np), scale(F(1, 6), nh)))
    require(wf == (P, mul(S, P), scale(F(1, 6), np), scale(F(1, 6), P),
                   scale(F(1, 6), mono(3)), scale(F(1, 6), mono(4))),
            "fixed_chart_numerators")
    require(scale(6, wf[3]) == P, "fixed_chart_exact_redundancy")
    Wlow = tuple(mono(j) for j in range(5))
    W = Wlow + (Q,)
    rank_fixed = rank_poly(wf)
    rank_fixed_q = rank_poly(wf + (Q,))
    require(rank_fixed == 5 and rank_poly(wf + Wlow) == 5
            and rank_fixed_q == 6, "fixed_chart_ranks")
    require(not in_span(wf, Q), "fixed_dc_excludes_q")

    # One held confluence only, not the separate Hankel checker.
    require(mul(mono(3), np) == add(nh, mul(S, nh)), "confluence_subtracted_row")
    alpha1, alpha2 = F(-1, 6), F(-1, 40)
    def confluence(a2):
        return sub(scale(a2 / alpha1, mul(mono(5), np)),
                   scale(alpha1, mul(mono(3), nh)))
    expected = add(scale(F(3, 20), mono(5)), scale(F(19, 60), mono(6)))
    wrong = confluence(-alpha2)
    require(wrong == add(scale(F(-3, 20), mono(5)), scale(F(1, 60), mono(6)))
            and wrong != expected, "confluence_negative_control")
    require(expected == scale(F(19, 60), Q), "fixed_q_normalization")
    applied_alpha2 = -alpha2 if negative == "confluence-sign" else alpha2
    require(confluence(applied_alpha2) == expected, "fixed_confluent_numerator")

    pair_rows = rows_from_cols([
        (cf(mul(S, a), 7), cf(mul(S, a), 5)-b*cf(mul(S, a), 6))
        for a in W
    ])
    Wkernel = kernel_rows(pair_rows, 6)
    require(rank_rows(pair_rows, 6) == 2 and
            Wkernel == [tuple(F(i == j) for i in range(6)) for j in range(4)],
            "whole_space_pairability")
    require(in_span(W, mono(4)) and not in_span(W, mono(5)) and
            not in_span(W, mul(S, Q)) and in_span(W, mul(S, mono(3))),
            "whole_space_probe_controls")

    # Selected r=3 target from the fixed chart, with independent legal redesign.
    T2 = (ONE, mul(mono(2), P), Q)
    target_rank2 = rank_poly(bp + T2) - rank_poly(bp)
    require(target_rank2 == 3 and rank_poly(wf + T2) == 6
            and rank_poly(W + T2) == 6, "selected_target_ranks")
    L2 = normal_constraint_rows(T2, P, 1, 2)
    L2_rank = rank_rows(L2, 6)
    L2_ker = kernel_rows(L2, 6)
    require(L2_rank == 5 and L2_ker == [(0, 0, 1, 0, 0, 0)],
            "selected_l_full_kernel")
    L2_normal = tuple(p(*L2_ker[0][j:j+2]) for j in (0, 2, 4))
    L2_normal_rank = rank_rows(coefficient_rows(L2_normal, 1), 2)
    require(L2_normal_rank == 1, "selected_l_normal_rank")
    normal = (scale(c, S), scale(-1, mono(2)), ONE)
    numerator = add(*(mul(a, t) for a, t in zip(normal, T2)))
    require(divmod_poly(numerator, P) == (p(c, -c, c, -c), ZERO),
            "selected_q_quotient")
    q_det = det3(coefficient_rows(normal, 2))
    require(q_det == F(-10, 19), "selected_q_det")

    n1 = add(p(c, c), scale(-b, mono(4)), scale(-1, mono(5)))
    n2 = add(scale(-c, S), scale(-b, mono(3)), scale(-1, mono(4)))
    g2 = p(-c, c, -1)
    require(divmod_poly(n2, P) == (g2, ZERO) and
            n1 == add(p(c), scale(c, P), mul(S, n2)), "locked_redesign_numerators")
    y = (Q, p(c), scale(-1, T2[1]))
    beta = (scale(c, P), scale(-c, P), mul(p(c, -c), P))
    correct_mid = add(beta[1], n1, scale(-1, mul(S, n2)))
    wrong_mid = add(beta[1], n1)
    require(sub(wrong_mid, y[1]) == mul(S, n2) != ZERO,
            "redesign_negative_control")
    applied_mid = wrong_mid if negative == "redesign-coordinate" else correct_mid
    actual = (sub(beta[0], mul(S, n1)), applied_mid, add(beta[2], n2))
    require(actual == y, "redesign_coordinate")
    g2_bound = HI**2 + c*(1-LO)
    g1_bound = c/Pmin + c + HI*g2_bound
    require((g2_bound, g1_bound) == (F(24, 19), F(142, 57))
            and max(g1_bound, g2_bound) < 3, "redesign_scale_bound")
    mask_bounds = ((F(1, 6)-F(3, 36), F(1, 6)+F(3, 36)),) * 2
    require(mask_bounds == ((F(1, 12), F(1, 4)),) * 2
            and residual_lower(mask_bounds) == F(1, 2), "redesign_mask_bounds")
    redesigned = pair_span(bp, (n1, n2))
    actual_redirect = pair_span(bp, tuple(add(scale(F(1, 6), P), scale(F(1, 36), n))
                                          for n in (n1, n2)))
    redesign_ranks = [rank_poly(redesigned), rank_poly(redesigned+T2),
                      rank_poly(redesigned+W)]
    require(redesign_ranks == [6, 6, 7] and not in_span(W, n1)
            and rank_poly(actual_redirect + redesigned) == rank_poly(actual_redirect) == 6,
            "redesign_target_not_whole_chart")

    # Three: full polynomial normal ranks and legal direct mask cover.
    T3 = tuple(mono(j) for j in (4, 6, 10))
    target_rank3 = rank_poly(BASE + T3) - rank_poly(BASE)
    L3 = normal_constraint_rows(T3, ONE, 1, 2)
    Q3 = normal_constraint_rows(T3, ONE, 2, 3)
    L3_rank, Q3_rank = rank_rows(L3, 6), rank_rows(Q3, 9)
    Q3_ker = kernel_rows(Q3, 9)
    require(target_rank3 == 3 and L3_rank == 6
            and kernel_rows(L3, 6) == [] and Q3_rank == 8
            and Q3_ker == [(0, 0, 1, -1, 0, 0, 0, 0, 0)],
            "three_normal_kernels")
    q3_normal = tuple(p(*Q3_ker[0][j:j+3]) for j in (0, 3, 6))
    Q3_normal_rank = rank_rows(coefficient_rows(q3_normal, 2), 3)
    require(q3_normal == (mono(2), p(-1), ZERO) and Q3_normal_rank == 2,
            "three_quadratic_rank_not_three")
    h3 = tuple(add(p(F(1, 8)), scale(F(1, 16), g)) for g in T3)
    require(all(g == sub(scale(16, h), p(2)) for g, h in zip(T3, h3)),
            "three_exact_mask_readout")
    require(all(0 <= LO**j <= HI**j == 1 for j in (4, 6, 10))
            and residual_lower(((F(1, 8), F(3, 16)),) * 3) == F(7, 16),
            "three_probability_bounds")
    design3 = pair_span(BASE, h3)
    design3_rank = rank_poly(design3)
    require(design3_rank == 8 and rank_poly(design3+T3) == 8, "three_designed_rank")
    return {
        "fixture": NAME, "status": "PASS",
        "zero": zero, "one": one,
        "fixed_chart": [rank_fixed, rank_fixed_q, len(Wkernel)],
        "selected": {"quotient_rank": target_rank2, "l_map_rank": L2_rank,
                     "l_normal_rank": L2_normal_rank, "q_det": str(q_det),
                     "redesigned": redesign_ranks},
        "three": {"quotient_rank": target_rank3, "l_map_rank": L3_rank,
                  "q_map_rank": Q3_rank, "q_nullity": len(Q3_ker),
                  "q_normal_rank": Q3_normal_rank, "design_rank": design3_rank},
        "scope": "coefficient-algebra-only",
        "intrinsic_negative_controls": "PASS",
    }


def emit(obj):
    print(json.dumps(obj, sort_keys=True, separators=(",", ":")))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative", choices=tuple(FAIL_MODES), default=None)
    args = parser.parse_args()
    try:
        result = fixtures(args.negative)
        require(args.negative is None, "negative_switch_unexpected_pass")
    except CheckFailed as exc:
        check = str(exc)
        match = FAIL_MODES.get(args.negative)
        if match is not None and check == match[0]:
            emit({"fixture": NAME, "status": "EXPECTED_REJECTION",
                  "negative": args.negative, "check": check})
            return match[1]
        emit({"fixture": NAME, "status": "FAIL", "check": check})
        return 1
    emit(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```
