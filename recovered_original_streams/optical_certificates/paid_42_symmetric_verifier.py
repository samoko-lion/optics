# Inert verifier source. Not authorized for execution by this note.
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
import json
import re
import sys

SOURCE_SHA = "b5e79ac71b97d3116fe5f1441653a587c48bf7acf8e2c0d6c31543017410963e"
SOURCE_BYTES = 9688
LABEL_SHA = "cb8e241d8fde048d8af4cf282d995f2d265900199c9e11e8e397730a3537c3dc"
ROWS_SHA = "6ed3fb4c4c4bfd49e23724e14bf75dfbb7613c48cbb1417c07c2c34d6fd2f8f8"
NATIVE = (
    (0,0),(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),
    (1,0),(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),
    (2,0),(2,1),(2,2),(2,3),(2,4),(2,5),(2,6),(2,7),
    (3,0),(3,1),(3,2),(3,4),(3,5),(4,0),(4,1),(4,2),(4,3),(4,5),
    (5,0),(5,1),(5,2),(5,3),(5,4),(6,0),(6,1),(6,2),(7,2),
)
ZERO, ONE = F(0), F(1)
ABS_DEBIT = F(1, 4_000_000)
DELTA_DEBIT = F(3, 2_000_000_000)
DISC_CAP = F(2216, 10**10)
DISC_WEIGHT = F(999, 1000)
FLOOR_CAP = F(1573, 10**12)
PHYSICAL_CAP = F(223, 10**9)
ROOT_GRID = 10**15
ROOT_GRID_SQ = ROOT_GRID * ROOT_GRID
PRINT_GRID = 10**18
MAX_BYTES = 16 * 1024 * 1024
MAX_RATIONAL_DIGITS = 30_000
FRAC_FORM = re.compile(r"(0|-?[1-9][0-9]*)(?:/([1-9][0-9]*))?")
HEX_FORM = re.compile(r"[0-9a-f]{64}")

STATIC = {
    "schema": "airy-paid-41-midpoint-disc-raw-42-v1",
    "producer_pin": {"source_sha256": SOURCE_SHA, "source_bytes": SOURCE_BYTES},
    "scope": "midpoint disc anchor only in selected componentized uniform-symmetric route",
    "profile": "one normalized uniform disc, no smoother or floor evaluated",
    "nominal_psf": "centered normalized circular clear Airy",
    "pitch_arcsec": "1/10",
    "kappa_radian": "5",
    "beta": "5/2",
    "radius_pitch": "1671/2000",
    "support_bound_pitch": "209/250",
    "shears_a": ["51/50", "2553/2500"],
    "world_order": ["L", "H"],
    "sign": "L_minus_H",
    "unit_incident": True,
    "labels_order": "lexicographic x then y of frozen physical native union, then miss",
    "frozen_rows_sha256": ROWS_SHA,
    "labels_sha256": LABEL_SHA,
    "bessel_Z": "22",
    "kernel_pi_pad_used": "1/10000000000000",
    "probability_units": "raw probability per incident photon, not pi-scaled",
    "complement_identity": "each p_miss=1-sum(41 physical mark probabilities)",
    "signed_complement_identity": "delta_miss=-sum(41 physical L_minus_H differences)",
}
DYNAMIC = {
    "labels", "pi_enclosure", "amplitude_terms_m0", "tail_ratio_upper",
    "amplitude_tail_upper", "kernel_tail_pi_upper", "p_L", "p_H",
    "delta_L_minus_H",
}
ENVELOPE = {
    "status", "canonical_payload_bytes_no_lf", "canonical_payload_sha256_no_lf",
    "payload",
}


class Rejected(ValueError):
    pass


def require(ok, msg):
    if not ok:
        raise Rejected(msg)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def exact_keys(obj, keys, msg):
    require(type(obj) is dict and set(obj) == keys, msg)


def pairs_hook(items):
    ret = {}
    for key, value in items:
        require(key not in ret, "duplicate JSON key")
        ret[key] = value
    return ret


def forbidden_token(_value):
    raise Rejected("noninteger JSON number")


def frac(value):
    require(type(value) is str, "rational must be a canonical string")
    hit = FRAC_FORM.fullmatch(value)
    require(hit is not None, "bad rational grammar")
    ns, ds = hit.groups()
    require(len(ns.lstrip("-")) <= MAX_RATIONAL_DIGITS and
            (ds is None or len(ds) <= MAX_RATIONAL_DIGITS), "rational size")
    x = F(int(ns), 1 if ds is None else int(ds))
    require(str(x) == value, "noncanonical rational")
    return x


def interval(value):
    require(type(value) is list and len(value) == 2, "interval shape")
    lo, hi = (frac(x) for x in value)
    require(lo <= hi, "backward interval")
    return lo, hi


def cut(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    require(lo <= hi, "inconsistent interval constraints")
    return lo, hi


def crosses(left, right):
    # Always L minus H, matching the pinned wire order and the sign pin.
    return left[0] - right[1], left[1] - right[0]


def cap_prob(anchor):
    return cut((anchor[0] - ABS_DEBIT, anchor[1] + ABS_DEBIT), (ZERO, ONE))


def comp_probability(first):
    return cut((ONE - sum((x[1] for x in first), ZERO),
                ONE - sum((x[0] for x in first), ZERO)), (ZERO, ONE))


def comp_delta(first):
    return (-sum((x[1] for x in first), ZERO),
            -sum((x[0] for x in first), ZERO))


def read_table(value):
    require(type(value) is list and len(value) == 42, "42-interval table")
    return [interval(v) for v in value]


def spans_sum(rows, target):
    return sum((x[0] for x in rows), ZERO) <= target <= sum(
        (x[1] for x in rows), ZERO)


def authenticated_input(wire, auth):
    exact_keys(auth, {"source_sha256", "source_bytes", "payload_sha256"},
               "missing external authenticated context")
    require(auth["source_sha256"] == SOURCE_SHA and
            type(auth["source_bytes"]) is int and
            auth["source_bytes"] == SOURCE_BYTES and
            type(auth["payload_sha256"]) is str and
            HEX_FORM.fullmatch(auth["payload_sha256"]) is not None,
            "authenticated producer source or payload pin")
    require(0 < len(wire) <= MAX_BYTES, "input size")
    if wire.endswith(b"\n"):
        wire = wire[:-1]
    box = json.loads(wire.decode("ascii"), object_pairs_hook=pairs_hook,
                     parse_float=forbidden_token, parse_constant=forbidden_token)
    exact_keys(box, ENVELOPE, "envelope schema")
    require(canonical(box) == wire, "noncanonical envelope")
    require(box["status"] == "MIDPOINT_DISC_ANCHOR_ONLY", "producer status")
    p = box["payload"]
    exact_keys(p, set(STATIC) | DYNAMIC, "payload schema")
    raw = canonical(p)
    require(type(box["canonical_payload_bytes_no_lf"]) is int and
            box["canonical_payload_bytes_no_lf"] == len(raw),
            "canonical payload length")
    digest = sha256(raw).hexdigest()
    require(box["canonical_payload_sha256_no_lf"] == digest and
            auth["payload_sha256"] == digest, "authenticated payload digest")
    for key, expected in STATIC.items():
        require(type(p[key]) is type(expected) and p[key] == expected,
                "fixed payload metadata: " + key)
    require(type(p["producer_pin"]["source_bytes"]) is int, "producer pin type")
    labels = p["labels"]
    require(type(labels) is list and len(labels) == 42 and labels[-1] == "miss",
            "complete label partition")
    for got, expected in zip(labels[:41], NATIVE):
        require(type(got) is list and len(got) == 2 and
                all(type(z) is int for z in got) and tuple(got) == expected,
                "physical label order or identity")
    require(sha256(canonical(labels)).hexdigest() == LABEL_SHA,
            "physical label digest")
    pi_lo, pi_hi = interval(p["pi_enclosure"])
    require(F(3) < pi_lo < pi_hi < F(22, 7), "producer pi metadata")
    m = p["amplitude_terms_m0"]
    require(type(m) is int and 1 <= m <= 48, "producer cutoff metadata")
    require(ZERO <= frac(p["tail_ratio_upper"]) < ONE and
            ZERO <= frac(p["amplitude_tail_upper"]) and
            ZERO <= frac(p["kernel_tail_pi_upper"]) <= F(1, 10**13),
            "producer enclosure metadata")
    left = read_table(p["p_L"])
    right = read_table(p["p_H"])
    delta = read_table(p["delta_L_minus_H"])
    for side in (left, right):
        require(all(ZERO <= lo <= hi <= ONE for lo, hi in side),
                "raw incident probability interval")
        require(side[41] == comp_probability(side[:41]),
                "true probability complement does not close")
        require(spans_sum(side, ONE), "unit incident closure")
    require(delta[41] == comp_delta(delta[:41]) and spans_sum(delta, ZERO),
            "true signed complement does not close")
    for left_i, right_i, delta_i in zip(left, right, delta):
        cut(delta_i, crosses(left_i, right_i))  # Check only; do not tighten anchor.
    return digest, left, right, delta


def floor_root_integer(q):
    require(ZERO <= q <= ONE, "root argument")
    scaled_n, den = q.numerator * ROOT_GRID_SQ, q.denominator
    k = isqrt(scaled_n // den)
    require(k*k*den <= scaled_n < (k+1)*(k+1)*den,
            "integer root bracket")
    return k


def root_interval(v):
    lo, hi = v
    k = floor_root_integer(lo)
    j = floor_root_integer(hi)
    if j*j*hi.denominator != hi.numerator * ROOT_GRID_SQ:
        j += 1
    s, t = F(k, ROOT_GRID), F(j, ROOT_GRID)
    require(ZERO <= s <= t <= ONE and s*s <= lo <= hi <= t*t,
            "outward fixed root grid")
    return s, t


def term(left, right, delta):
    a, b = cap_prob(left), cap_prob(right)
    dl, dh = cut((delta[0] - DELTA_DEBIT, delta[1] + DELTA_DEBIT),
                 crosses(a, b))
    magnitude = max(abs(dl), abs(dh))
    a_lo, a_hi = root_interval(a)
    b_lo, b_hi = root_interval(b)
    root_width = max(abs(a_hi - b_lo), abs(b_hi - a_lo))
    ans = min(magnitude, root_width * root_width)
    lower_sum = a_lo + b_lo
    if lower_sum > ZERO:
        ans = min(ans, (magnitude / lower_sum)**2)
    return ans


def print_upper_grid(q):
    return (q.numerator * PRINT_GRID + q.denominator - 1) // q.denominator


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(MAX_RATIONAL_DIGITS)
    try:
        require(DISC_WEIGHT * DISC_CAP + FLOOR_CAP < PHYSICAL_CAP,
                "fixed mixture margin")
        auth = globals().get("MIDPOINT_VERIFIER_AUTHENTICATED")
        wire = sys.stdin.buffer.read(MAX_BYTES + 1)
        digest, left, right, delta = authenticated_input(wire, auth)
        upper = sum((term(l, h, d) for l, h, d in zip(left, right, delta)), ZERO)
        physical_upper = DISC_WEIGHT * upper + FLOOR_CAP
        passed = upper <= DISC_CAP
        outcome = {
            "status": "PASS_DISC_BOUND" if passed else "UNRESOLVED_BOUND",
            "tested_marks": 42,
            "payload_sha256": digest,
            "reported_denominator": PRINT_GRID,
            "disc_upper_ceil_numerator": print_upper_grid(upper),
            "physical_upper_ceil_numerator": print_upper_grid(physical_upper),
        }
        print(canonical(outcome).decode("ascii"), flush=True)
        return 0 if passed else 1
    except (ValueError, TypeError, OverflowError, RecursionError, OSError) as err:
        rejected = {"status": "REJECTED_INPUT", "reason": str(err)}
        print(canonical(rejected).decode("ascii"), flush=True)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
