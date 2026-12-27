# Inert source only. A separate authorization and authenticated wrapper are required.
if __name__ != "__main__":
    raise SystemExit("HOLD: source is not authorized for import")
_pin = globals().get("TWO_BAND_D_PRODUCER_PIN")
if (type(_pin) is not dict or set(_pin) != {"source_bytes", "source_sha256"}
        or type(_pin["source_bytes"]) is not int or _pin["source_bytes"] <= 0
        or type(_pin["source_sha256"]) is not str or len(_pin["source_sha256"]) != 64
        or any(c not in "0123456789abcdef" for c in _pin["source_sha256"])):
    raise SystemExit("HOLD: authenticated source metadata required")

from fractions import Fraction as F
from math import isqrt
import json
import sys

ZERO = F(0)
ONE = F(1)
S = F(1, 4)
A_WRONG = F(51, 50)
A_TRUE = F(2553, 2500)
ROW_THETAS = ("0", "pi/4", "pi/2")
ROW_SQUARES = ((ONE, ZERO), (F(1, 2), F(1, 2)), (ZERO, ONE))
BANDS = ((4, F(1671, 2000), F(1, 2)), (5, F(6, 5), F(1, 2)))
SQRT_DEN = 10**30
ATAN_TERMS = 32
AIRY_LAST = 24
DISK_TERMS = 24
AIRY_U_MAX = F(1, 8)
DISK_ARG_MAX = F(1, 2)


def require(ok, message):
    if not ok:
        raise SystemExit("HOLD: " + message)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def mul(x, y):
    values = tuple(a * b for a in x for b in y)
    return (min(values), max(values))


def scale(c, x):
    return mul((F(c), F(c)), x)


def div_positive(x, y):
    require(ZERO < y[0] <= y[1], "positive denominator enclosure")
    values = tuple(a / b for a in x for b in y)
    return (min(values), max(values))


def sqrt_interval(q):
    require(q >= ZERO, "nonnegative radicand")
    k = isqrt((q.numerator * SQRT_DEN**2) // q.denominator)
    lo = F(k, SQRT_DEN)
    if lo * lo == q:
        return (lo, lo)
    hi = F(k + 1, SQRT_DEN)
    require(lo * lo < q < hi * hi, "square-root grid invariant")
    return (lo, hi)


def atan_reciprocal_interval(d):
    n = ATAN_TERMS
    partial = sum((F((-1)**j, (2*j + 1) * d**(2*j + 1))
                   for j in range(n)), ZERO)
    first_omitted = F((-1)**n, (2*n + 1) * d**(2*n + 1))
    return (min(partial, partial + first_omitted),
            max(partial, partial + first_omitted))


def pi_interval():
    lo, hi = sub(scale(16, atan_reciprocal_interval(5)),
                 scale(4, atan_reciprocal_interval(239)))
    require(F(3) < lo < hi < F(22, 7), "Machin enclosure")
    return (lo, hi)


def overlap_primitive_interval(u):
    # Integral from 0 to u of sqrt(1 - v**2); b_n are positive.
    require(ZERO <= u <= AIRY_U_MAX, "Airy overlap argument")
    b = F(1, 2)
    partial = u
    for n in range(1, AIRY_LAST + 1):
        partial -= b * u**(2*n + 1) / (2*n + 1)
        b *= F(2*n - 1, 2*n + 2)
    n = AIRY_LAST + 1
    first_omitted = b * u**(2*n + 1) / (2*n + 1)
    tail = first_omitted / (ONE - AIRY_U_MAX**2)
    lo = partial - tail
    require(ZERO <= lo <= partial, "overlap primitive enclosure")
    return (lo, partial)


def airy_otf_from_r2(r2, kappa, pi):
    u_lo, u_hi = sqrt_interval(r2 / (kappa*kappa))
    # The primitive is increasing; use its lower and upper endpoint bounds.
    j_lo = overlap_primitive_interval(u_lo)[0]
    j_hi = overlap_primitive_interval(u_hi)[1]
    interval = sub((ONE, ONE), div_positive(scale(4, (j_lo, j_hi)), pi))
    require(ZERO <= interval[0] <= interval[1] <= ONE, "normalized Airy OTF")
    return interval


def disc_fourier_from_z2(z2):
    # Exact unit-probability disc factor 2*J_1(z)/z.
    require(ZERO <= z2 <= DISK_ARG_MAX**2, "disc Bessel argument")
    q = z2 / 4
    term = ONE
    partial = ZERO
    for n in range(DISK_TERMS):
        partial += term if n % 2 == 0 else -term
        term *= q / ((n + 1) * (n + 2))
    n = DISK_TERMS
    ratio_cap = (DISK_ARG_MAX**2 / 4) / ((n + 1) * (n + 2))
    require(ZERO <= ratio_cap < ONE, "disc tail ratio")
    tail = term / (ONE - ratio_cap)
    return (partial - tail, partial + tail)


def wrong_ellipse_rows(pi):
    rows = []
    for cos2, sin2 in ROW_SQUARES:
        r2 = S*S * (cos2 / A_WRONG**2 + sin2 * A_WRONG**2)
        intrinsic2 = S*S * (cos2 * (A_TRUE / A_WRONG)**2
                             + sin2 * (A_WRONG / A_TRUE)**2)
        # Stay in the common alias-free central ball on the whole native lattice.
        alias_radius_lo = 2*pi[0] - max(b[0] for b in BANDS)
        require(alias_radius_lo > ZERO and r2 < alias_radius_lo**2,
                "native low-frequency alias guard")
        otf = []
        image = (ZERO, ZERO)
        for kappa, radius, weight in BANDS:
            h = airy_otf_from_r2(r2, kappa, pi)
            f = disc_fourier_from_z2(radius*radius*intrinsic2)
            otf.append(h)
            image = add(image, scale(weight, mul(h, f)))
        rows.append((otf[0], otf[1], image))
    return rows


def det3(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return add(sub(mul(a, sub(mul(e, i), mul(f, h))),
                   mul(b, sub(mul(d, i), mul(f, g)))),
               mul(c, sub(mul(d, h), mul(e, g))))


def main():
    require(sum((w for _, _, w in BANDS), ZERO) == ONE, "admitted weights")
    pi = pi_interval()
    lo, hi = det3(wrong_ellipse_rows(pi))
    require(lo <= hi, "ordered determinant enclosure")
    status = ("PASS_POSITIVE" if lo > ZERO else
              "CERTIFIED_OPPOSITE_SIGN" if hi < ZERO else "HOLD_UNRESOLVED")
    payload = {
        "arithmetic": {
            "airy_last_series_index": AIRY_LAST,
            "airy_u_cap": str(AIRY_U_MAX),
            "atan_terms": ATAN_TERMS,
            "disk_argument_cap": str(DISK_ARG_MAX),
            "disk_terms": DISK_TERMS,
            "sqrt_grid_denominator": SQRT_DEN,
        },
        "determinant": {"lower": str(lo), "upper": str(hi)},
        "gate": "airy-two-band-wrong-ellipse-three-row-raw-d-v1",
        "inputs": {
            "admission": "unit admitted; independent photonwise bands",
            "bands": [{"admitted_weight": str(weight), "disc_radius_pitch": str(radius),
                       "kappa_radian_per_pitch": kappa} for kappa, radius, weight in BANDS],
            "columns": ["H_4", "H_5", "real_image_M_truth_a_H"],
            "geometry": "centered whole native lattice, unit square, analytic sinc removal",
            "rows_theta": list(ROW_THETAS),
            "s_radian_per_pitch": str(S),
            "truth_a_H": str(A_TRUE),
            "wrong_candidate_a_L": str(A_WRONG),
        },
        "source_pin": _pin,
        "status": status,
        "true_ellipse": "zero by algebraic column dependence; not evaluated",
    }
    print(json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True))


if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(30000)  # Fixed exact-output serialization guard.
if __name__ == "__main__":
    main()
