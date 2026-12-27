#!/usr/bin/env python3
"""INERT REVIEW DRAFT. Do not run absent the separately approved exact command."""
import argparse
import hashlib
import importlib.metadata
import json
import math
import os
import sys
import time
from fractions import Fraction as F

SCIPY_VERSION = "1.17.0"
CORE_BYTES = 26412
CORE_SHA = "49b52c6067eddc5c25171f8e22c8871e668fc1866378240933824b5360133441"
CORE_KEYS = frozenset({
    "J", "analytic_argument_cap", "analytic_tail_upper_scaled", "cells",
    "decimal_precision", "dimensionless_cutoff", "interval_endpoint_denominator",
    "intervals_shear_cell_radius", "normalization", "pitch_arcsec", "radii",
    "schema", "shears",
})
EPS = F(1, 10**10)
PI_UP = F(22, 7)
CORE_PAD = 18 * EPS
WIDE_PAD = 2 * EPS * PI_UP
CDF_PAD = 4 * EPS
PIVOT_CAP = F(66125, 9)
ROUND_DEN = 2**40
ANCHOR = 1
K = 13
PIVOT = (0, 2, 6, 10, 12)
RADII = tuple(F(1, 2) + F(i, 4) for i in range(K))
SCALES = (F(51, 50), F(2553, 2500))
CORE_CELLS = ((0, 0), (1, 0), (0, 1), (1, 1))
LANDMARKS = (F(59, 100), F(7, 5))
HIST_CORE_DIM = 5
SOLVE_SECONDS = 30.0
TOTAL_SECONDS = 120.0

class Hold(Exception):
    pass

def check(test, reason):
    if not test:
        raise Hold(reason)

def reject_number(_):
    raise Hold("noninteger JSON number")

def unique_pairs(items):
    out = {}
    for key, value in items:
        check(key not in out, "duplicate JSON key")
        out[key] = value
    return out

def pinned_json(path, wanted_sha, wanted_bytes, forbid_float=True):
    check(type(wanted_bytes) is int and wanted_bytes > 0 and len(wanted_sha) == 64,
          "manifest pin unavailable")
    with open(path, "rb") as stream:
        blob = stream.read(wanted_bytes + 1)
    check(len(blob) == wanted_bytes, "input byte length")
    check(hashlib.sha256(blob).hexdigest() == wanted_sha, "input digest")
    return json.loads(blob.decode("utf-8"), object_pairs_hook=unique_pairs,
                      parse_float=reject_number if forbid_float else float,
                      parse_constant=reject_number)

def rat(x):
    check(type(x) is int or type(x) is str, "expected rational string or integer")
    return F(x)

def exact_pair(lo, hi):
    check(lo <= hi, "inverted interval")
    return lo, hi

def integer_pair(entry, denominator):
    check(type(entry) is list and len(entry) == 2 and
          all(type(x) is int for x in entry), "bad scaled interval")
    return exact_pair(F(entry[0], denominator), F(entry[1], denominator))

def pad(pair, width):
    return pair[0] - width, pair[1] + width

def flip(pair):
    return -pair[1], -pair[0]

def dot(left, right):
    check(len(left) == len(right), "dot shape")
    return sum((a * b for a, b in zip(left, right)), F(0))

def weighted_box(weights, boxes):
    check(len(weights) == len(boxes) and all(w >= 0 for w in weights),
          "interval sum requires nonnegative weights")
    return (dot(weights, [a for a, _ in boxes]),
            dot(weights, [b for _, b in boxes]))

def subtract_box(left, right):
    return left[0] - right[1], left[1] - right[0]

def osc_box(boxes):
    check(len(boxes) >= 2, "oscillation needs two columns")
    return max(F(0), max(upper - lower for j, (_, upper) in enumerate(boxes)
                         for k, (lower, _) in enumerate(boxes) if j != k))

def abs_box(box):
    return max(abs(box[0]), abs(box[1]))

def core_input(path):
    obj = pinned_json(path, CORE_SHA, CORE_BYTES)
    check(type(obj) is dict and set(obj) == CORE_KEYS, "J80 key schema")
    check(obj["schema"] == "airy-j80-quadrant-disk-interval-v1" and
          obj["J"] == 80 and obj["decimal_precision"] == 64 and
          rat(obj["analytic_argument_cap"]) == F(43, 2) and
          rat(obj["pitch_arcsec"]) == F(1, 10) and
          rat(obj["dimensionless_cutoff"]) == 5, "J80 method metadata")
    check(tuple(map(rat, obj["radii"])) == RADII and
          tuple(map(rat, obj["shears"])) == SCALES, "J80 geometry")
    denominator = rat(obj["interval_endpoint_denominator"])
    check(denominator == 10**30, "J80 denominator")
    denominator = denominator.numerator
    tail_num = obj["analytic_tail_upper_scaled"]
    check(type(tail_num) is int and F(25, 16)*F(43, 2)**160 / math.factorial(80)**2
          <= F(tail_num, denominator), "J80 tail cap")
    cells = [tuple(item) for item in obj["cells"]]
    check(cells == [(x, y) for y in range(4) for x in range(4)], "J80 cells")
    values = obj["intervals_shear_cell_radius"]
    check(type(values) is list and len(values) == 2 and
          all(len(group) == len(cells) for group in values), "J80 axes")
    out = []
    for arm in range(2):
        rows = []
        for cell in CORE_CELLS:
            entries = values[arm][cells.index(cell)]
            check(len(entries) == K, "J80 radius dimension")
            rows.append(tuple(pad(integer_pair(v, denominator), CORE_PAD) for v in entries))
        out.append(tuple(rows))
    return tuple(out)

WIDE_BYTES = 202363
WIDE_SHA = "f35e626fa0b895c7747556d66fb2f0e512b2e82156c4f90c080cadadbb4bbc86"
WIDE_PAYLOAD_BYTES = 202211
WIDE_PAYLOAD_SHA = "e8da4dda41434f94413af89d3eb1612de858cf54db743f031e1667026abedcb0"
WIDE_MANIFEST_SHA = "388063f5092e257604b74f068334721b657e56662956b9d2a2ead532271b8b70"
WIDE_SOURCE_SHA = "8e1c3f134a8d5d38b97f030d43bfabdb2b3155e9706b896bc62d6afa5f19082d"
WIDE_OUTER_KEYS = frozenset({
    "canonical_payload_bytes_no_lf", "canonical_payload_sha256_no_lf", "payload",
})
WIDE_ROW_KEYS = frozenset({"world", "a", "radius_pitch", "pi_capture_lower", "pi_capture_upper"})

def canonical(obj):
    return json.dumps(obj, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("ascii")

def verify_metadata_file(path, sha):
    # No execution/import of the historical producer; hash bounded byte content only.
    cap = 4 * 1024 * 1024
    with open(path, "rb") as stream:
        blob = stream.read(cap + 1)
    check(0 < len(blob) <= cap, "manifest/source byte guard")
    check(hashlib.sha256(blob).hexdigest() == sha, "manifest/source digest")
    return len(blob)

def wide_input(path):
    obj = pinned_json(path, WIDE_SHA, WIDE_BYTES, forbid_float=False)
    check(type(obj) is dict and set(obj) == WIDE_OUTER_KEYS, "wide outer key schema")
    check(obj["canonical_payload_bytes_no_lf"] == WIDE_PAYLOAD_BYTES and
          obj["canonical_payload_sha256_no_lf"] == WIDE_PAYLOAD_SHA, "wide embedded pins")
    payload = obj["payload"]
    encoded = canonical(payload)
    check(len(encoded) == WIDE_PAYLOAD_BYTES and
          hashlib.sha256(encoded).hexdigest() == WIDE_PAYLOAD_SHA, "wide nested digest")
    check(type(payload) is dict and
          payload.get("artifact_schema") == "airy-clear-full15x15-unsmoothed-26-intervals-v1" and
          payload.get("status") == "UNSMOOTHED_APERTURE_INTERVALS_ONLY", "wide qualified schema")
    rows = payload.get("rows")
    check(type(rows) is list and len(rows) == 2*K, "wide row count")
    out = []
    for arm, label in enumerate(("L", "H")):
        group = []
        for i, radius in enumerate(RADII):
            row = rows[arm*K+i]
            check(type(row) is dict and set(row) == WIDE_ROW_KEYS and
                  all(type(v) is str for v in row.values()), "wide row fields")
            check(row["world"] == label and rat(row["a"]) == SCALES[arm] and
                  rat(row["radius_pitch"]) == radius, "wide geometry/order")
            ci = exact_pair(rat(row["pi_capture_lower"]), rat(row["pi_capture_upper"]))
            # The frozen bank already encloses the unsmoothed true pi aperture.
            # Add the one qualified canonical source smoothing+floor cap only.
            group.append(pad(ci, WIDE_PAD))
        out.append(tuple(group))
    return tuple(out)


def cdf_rows():
    return tuple(tuple(pad((value, value), CDF_PAD) for value in
                       (min(F(1), (mark / r)**2) for r in RADII))
                 for mark in LANDMARKS)

def make_outer(core, cdf):
    zero = (F(0),) * K
    one = (F(1),) * K
    B = (one + zero, zero + one)
    b = (F(1), F(1))
    G, h = [], []
    for i in range(len(CORE_CELLS)):
        cols = core[0][i] + tuple(flip(v) for v in core[1][i])
        G.append(tuple(-lo for lo, _ in cols)); h.append(F(0))
        G.append(tuple(hi for _, hi in cols)); h.append(F(0))
    near, far = cdf
    for arm in (0, 1):
        a = tuple(-lo for lo, _ in near)
        z = tuple(hi for _, hi in far)
        G.append(a + zero if arm == 0 else zero + a); h.append(-F(1, 2))
        G.append(z + zero if arm == 0 else zero + z); h.append(F(1, 2))
    return B, b, tuple(G), tuple(h)

def contrast(wide):
    cols = wide[0] + tuple(flip(v) for v in wide[1])
    return tuple(lo for lo, _ in cols), tuple(hi for _, hi in cols)

def rounded(value):
    f = float(value)
    check(math.isfinite(f), "nonfinite proposal entry")
    # round(Fraction) gives exact integer nearest, ties to even.
    return F(round(F.from_float(f) * ROUND_DEN), ROUND_DEN)

def seed(x):
    check(len(x) == 2*K, "proposal primal length")
    arms = []
    for arm in (0, 1):
        # Even the overwritten entry must be finite and conforming.
        a = [rounded(v) for v in x[arm*K:(arm+1)*K]]
        a[ANCHOR] = 1 - sum((a[j] for j in range(K) if j != ANCHOR), F(0))
        check(all(v >= 0 for v in a), "rounded seed has negative weight")
        arms.append(tuple(a))
    return tuple(arms)

def dual_bound(result, c, B, b, G, h):
    y = tuple(rounded(v) for v in result.eqlin.marginals)
    lam = tuple(max(F(0), rounded(-float(v))) for v in result.ineqlin.marginals)
    check(len(y) == len(B) and len(lam) == len(G), "solver dual length")
    r = tuple(c[j] - dot(y, [row[j] for row in B])
              - dot(lam, [row[j] for row in G]) for j in range(2*K))
    m = (min(r[:K]), min(r[K:]))
    y_paid = tuple(y[i] + m[i] for i in (0, 1))
    check(all(c[j] - dot(y_paid, [row[j] for row in B])
              - dot(lam, [row[j] for row in G]) >= 0 for j in range(2*K)),
          "exact dual residual check")
    bound = dot(y_paid, b) + dot(lam, h)
    return {"bound": bound, "y": y, "lambda": lam, "paid_flux": y_paid,
            "block_minima": m, "strict": bound > 0}

def inv_exact(matrix):
    n = len(matrix)
    rows = [list(row) + [F(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for col in range(n):
        p = next((j for j in range(col, n) if rows[j][col] != 0), None)
        check(p is not None, "pivot midpoint singular")
        rows[col], rows[p] = rows[p], rows[col]
        divisor = rows[col][col]
        rows[col] = [u / divisor for u in rows[col]]
        for row in range(n):
            if row == col:
                continue
            q = rows[row][col]
            if q:
                rows[row] = [u - q*v for u, v in zip(rows[row], rows[col])]
    return tuple(tuple(row[n:]) for row in rows)

def pivot_tube(core):
    n = HIST_CORE_DIM
    boxes = [tuple((F(1), F(1)) for _ in PIVOT)]
    boxes += [tuple(row[j] for j in PIVOT) for row in core[1]]
    check(len(boxes) == len(PIVOT) == n, "historical pivot shape")
    mid = tuple(tuple((lo+hi)/2 for lo, hi in row) for row in boxes)
    rad = tuple(tuple((hi-lo)/2 for lo, hi in row) for row in boxes)
    inverse = inv_exact(mid)
    q0 = max(sum(map(abs, row), F(0)) for row in inverse)
    tau = max(sum((abs(inverse[i][k])*rad[k][j] for j in range(n)
                   for k in range(n)), F(0)) for i in range(n))
    check(tau < 1, "historical pivot interval inverse")
    upper = q0 / (1-tau)
    check(upper <= PIVOT_CAP, "historical pi pivot cap not reverified")
    return {"midpoint_inverse_norm": q0, "neumann_radius": tau,
            "certified_upper": upper, "used_cap": PIVOT_CAP}

def inner_bracket(result, core, wide, cdf):
    u, v = seed(result.x)
    residual = ((F(0), F(0)),) + tuple(
        subtract_box(weighted_box(u, core[0][i]), weighted_box(v, core[1][i]))
        for i in range(len(CORE_CELLS))
    )
    beta = PIVOT_CAP * max(map(abs_box, residual))
    physical = all(v[j] > beta for j in PIVOT)
    near, far = cdf
    near_l_upper = weighted_box(u, near)[1]
    far_l_lower = weighted_box(u, far)[0]
    near_r_upper = weighted_box(v, near)[1] + 2*beta*osc_box([near[j] for j in PIVOT])
    far_r_lower = weighted_box(v, far)[0] - 2*beta*osc_box([far[j] for j in PIVOT])
    cdf_ok = (near_l_upper < F(1,2) and far_l_lower > F(1,2) and
              near_r_upper < F(1,2) and far_r_lower > F(1,2))
    center = subtract_box(weighted_box(u, wide[0]), weighted_box(v, wide[1]))
    debit = 2*beta*osc_box([wide[1][j] for j in PIVOT])
    lo, hi = pad(center, debit)
    sign = ("positive" if lo > 0 else "negative" if hi < 0 else "unresolved")
    return {"seed": (u, v), "raw_status": int(result.status),
            "core_residual": residual, "beta": beta, "pivot_weights_strict": physical,
            "cdf": (near_l_upper, far_l_lower, near_r_upper, far_r_lower),
            "cdf_strict": cdf_ok, "center_pi": center, "repair_pi": debit,
            "repaired_pi": (lo, hi), "signed_witness": sign if physical and cdf_ok else "unresolved"}

def serialized(o):
    if isinstance(o, F):
        return str(o)
    raise TypeError("unserializable receipt")

EXPECTED_FORWARD_WARNING = (
    "Unrecognized options detected: {'threads': 1, 'random_seed': 0}. "
    "These will be passed to HiGHS verbatim."
)
VERIFY_SECONDS = 60.0
REAP_SECONDS = 2.0
MAX_WIRE = 1024 * 1024

def call_exact(fn, *args):
    try:
        return fn(*args)
    except (Hold, TypeError, ValueError, AttributeError, IndexError, OverflowError) as exc:
        return {"rejected": str(exc)}

def wire(obj):
    data = json.dumps(obj, default=serialized, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii") + b"\n"
    check(len(data) <= MAX_WIRE, "worker wire cap")
    return data

def unwire(data):
    check(0 < len(data) <= MAX_WIRE and data.endswith(b"\n"), "worker wire size or LF")
    obj = json.loads(data.decode("ascii"), object_pairs_hook=unique_pairs,
                     parse_float=reject_number, parse_constant=reject_number)
    check(type(obj) is dict and wire(obj) == data, "worker wire not canonical single record")
    return obj

def exact_nest(obj):
    if type(obj) is list:
        return tuple(exact_nest(v) for v in obj)
    return rat(obj)

def clean_float(value):
    f = float(value)
    check(math.isfinite(f), "solver returned nonfinite number")
    return f.hex()

def vector_number(hex_text):
    check(type(hex_text) is str, "solver number is not exact binary string")
    f = float.fromhex(hex_text)
    check(math.isfinite(f) and f.hex() == hex_text, "solver binary word not canonical finite")
    return f

def solver_worker(payload):
    # Future approved child only. No bank files are opened in this role.
    import warnings
    seen = []
    category_expected = None
    def gate(message, category, filename, lineno, file=None, line=None):
        if category is not category_expected or str(message) != EXPECTED_FORWARD_WARNING or seen:
            raise Hold("unexpected backend warning: " + category.__name__ + ": " + str(message))
        seen.append(str(message))
    B, b, G, h, c = (exact_nest(payload[k]) for k in ("B", "b", "G", "h", "c"))
    with warnings.catch_warnings():
        warnings.simplefilter("always")
        warnings.showwarning = gate
        from scipy.optimize import linprog, OptimizeWarning
        category_expected = OptimizeWarning
        check(importlib.metadata.version("scipy") == SCIPY_VERSION, "unpinned child SciPy")
        item = linprog(
            [float(x) for x in c],
            A_ub=[[-float(x) for x in row] for row in G],
            b_ub=[-float(x) for x in h],
            A_eq=[[float(x) for x in row] for row in B],
            b_eq=[float(x) for x in b],
            bounds=(0, None),
            method="highs-ds",
            options={"presolve": False, "time_limit": SOLVE_SECONDS,
                     "threads": 1, "random_seed": 0},
        )
    status = int(item.status)
    d = {"status": status, "optimal": bool(item.success and status == 0), "warnings": seen}
    if not d["optimal"]:
        d["message"] = str(item.message)
        return d
    d["x"] = [clean_float(v) for v in item.x]
    d["eqlin"] = [clean_float(v) for v in item.eqlin.marginals]
    d["ineqlin"] = [clean_float(v) for v in item.ineqlin.marginals]
    return d

def verify_worker(payload):
    # Future approved pure rational child only. It never imports a solver.
    from types import SimpleNamespace
    core, wide = (exact_nest(payload[k]) for k in ("core", "wide"))
    cdf = cdf_rows()
    B, b, G, h = make_outer(core, cdf)
    lo, hi = contrast(wide)
    orientations = (("min_optimistic_lower", lo), ("max_optimistic_upper", tuple(-x for x in hi)))
    results = []
    for p in payload["proposals"]:
        check(p["status"] == 0 and p["optimal"] is True, "nonoptimal input to verifier")
        results.append(SimpleNamespace(
            status=0, x=tuple(map(vector_number, p["x"])),
            eqlin=SimpleNamespace(marginals=tuple(map(vector_number, p["eqlin"]))),
            ineqlin=SimpleNamespace(marginals=tuple(map(vector_number, p["ineqlin"]))),
        ))
    check(len(results) == 2, "verifier requires the two locked proposals")
    inverse = call_exact(pivot_tube, core)
    proof = {"historical_interval_pivot": inverse, "disposition": "HOLD", "proposals": []}
    for k, (label, c) in enumerate(orientations):
        record = {"orientation": label, "outer": call_exact(dual_bound, results[k], c, B, b, G, h)}
        if "rejected" in inverse:
            record["inner"] = {"rejected": "historical pi pivot cap not verified"}
        else:
            record["inner"] = call_exact(inner_bracket, results[k], core, wide, cdf)
        proof["proposals"].append(record)
    signs = {r["inner"].get("signed_witness") for r in proof["proposals"]}
    exists = {"positive", "negative"} <= signs
    exclusions = [r["orientation"] for r in proof["proposals"] if r["outer"].get("strict")]
    min_lb, negmax_lb = [r["outer"].get("bound") for r in proof["proposals"]]
    contradict = (min_lb is not None and negmax_lb is not None and min_lb+negmax_lb > 0)
    for record in proof["proposals"]:
        inner = record["inner"]
        if not (inner.get("pivot_weights_strict") and inner.get("cdf_strict")):
            continue
        low, high = inner["repaired_pi"]
        contradict |= (min_lb is not None and min_lb > high)
        contradict |= (negmax_lb is not None and negmax_lb > -low)
    if contradict or (exists and exclusions) or len(exclusions) == 2:
        proof["reason"] = "contradictory proof branches"
    elif exists:
        proof["disposition"] = "EXISTS"
    elif exclusions:
        proof["disposition"] = "EXCLUDED_CANONICAL_FINITE_BANK"
        proof["exclusion_orientation"] = exclusions[0]
    else:
        proof["reason"] = "no strict exact certificate"
    return proof

def kill_reap(proc):
    import subprocess
    if proc.poll() is None:
        try:
            proc.kill()
        except ProcessLookupError:
            pass
    try:
        proc.wait(timeout=REAP_SECONDS)
    except subprocess.TimeoutExpired:
        raise Hold("worker reap failed; external process-group watchdog required")
    finally:
        for stream in (proc.stdin, proc.stdout, proc.stderr):
            if stream is not None:
                stream.close()

def bounded_worker(phase, payload, ceiling, t0):
    import subprocess
    begin = time.monotonic()
    deadline = min(begin + ceiling, t0 + TOTAL_SECONDS)
    check(begin < deadline, "external worker budget exhausted")
    data = wire(payload)
    check(time.monotonic() < deadline, "worker input budget exhausted")
    check(os.path.isabs(sys.executable), "unpinned Python executable path")
    # Inherit launcher's process group; the external hard watchdog then covers
    # parent and both worker roles. No shell, detached process, or external spawn.
    cmd = (sys.executable, "-B", os.path.abspath(__file__), "--internal-worker", phase)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, bufsize=0, close_fds=True)
    try:
        remain = deadline - time.monotonic()
        check(remain > 0, "child launch consumed phase deadline")
        out, err = proc.communicate(input=data, timeout=remain)
        check(time.monotonic() <= deadline, "worker passed its hard phase deadline")
    except subprocess.TimeoutExpired:
        kill_reap(proc)
        raise Hold(phase + " hard phase timeout; child killed and reaped")
    except BaseException:
        kill_reap(proc)
        raise
    check(proc.returncode == 0, phase + " child exit " + str(proc.returncode))
    check(not err, phase + " unexpected backend stderr")
    result = unwire(out)
    # Output parsing/transport must fit the phase budget too.
    check(time.monotonic() <= deadline, "worker output parse exceeded phase deadline")
    if result.get("worker_error"):
        raise Hold(phase + " " + result["worker_error"])
    return result

def child_main(phase):
    import signal
    def expired(signum, frame):
        raise Hold("child self-deadline")
    signal.signal(signal.SIGALRM, expired)
    limit = SOLVE_SECONDS if phase == "proposal" else VERIFY_SECONDS
    signal.setitimer(signal.ITIMER_REAL, limit)
    try:
        try:
            raw = sys.stdin.buffer.read(MAX_WIRE + 1)
            payload = unwire(raw)
            if phase == "proposal":
                result = solver_worker(payload)
            elif phase == "verify":
                result = verify_worker(payload)
            else:
                raise Hold("unrecognized worker phase")
            sys.stdout.buffer.write(wire(result))
        except (Hold, OSError, RuntimeError, ArithmeticError, ValueError,
                TypeError, KeyError, IndexError, AttributeError, ImportError) as err:
            sys.stdout.buffer.write(wire({"worker_error": str(err)}))
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    return 0

def run(args, t0):
    check(args.protocol == "2032439", "protocol selector")
    check(importlib.metadata.version("scipy") == SCIPY_VERSION, "unpinned SciPy version")
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        check(os.environ.get(key) == "1", "nonserial numeric runtime setting")
    man_bytes = verify_metadata_file(args.wide_manifest, WIDE_MANIFEST_SHA)
    src_bytes = verify_metadata_file(args.wide_source, WIDE_SOURCE_SHA)
    core = core_input(args.core)
    wide = wide_input(args.wide)
    cdf = cdf_rows()
    B, b, G, h = make_outer(core, cdf)
    lo, hi = contrast(wide)
    orientations = (("min_optimistic_lower", lo), ("max_optimistic_upper", tuple(-x for x in hi)))
    receipt = {"schema": "airy2032439-two-proposal-exact-range-v2",
               "scope": "canonical finite 13-template raw-core-plus-wide gate only",
               "inputs": {"core": {"sha256": CORE_SHA, "bytes": CORE_BYTES},
                          "wide": {"sha256": WIDE_SHA, "bytes": WIDE_BYTES,
                                   "payload_sha256": WIDE_PAYLOAD_SHA,
                                   "payload_bytes": WIDE_PAYLOAD_BYTES},
                          "wide_manifest": {"sha256": WIDE_MANIFEST_SHA, "bytes": man_bytes},
                          "wide_source": {"sha256": WIDE_SOURCE_SHA, "bytes": src_bytes}},
               "solver": {"distribution": "scipy", "version": SCIPY_VERSION,
                          "method": "highs-ds", "threads": 1, "random_seed": 0,
                          "presolve": False, "external_worker_seconds": SOLVE_SECONDS,
                          "pure_verifier_worker_seconds": VERIFY_SECONDS},
               "repair": {"pi_scale": True, "five_slots": PIVOT, "cap": PIVOT_CAP,
                          "gauge": "zero", "round_den": ROUND_DEN, "flux_anchor": ANCHOR},
               "enclosures": {"eps": EPS, "pi_upper": PI_UP, "wide_pad_pi": WIDE_PAD,
                              "core_pad_pi": CORE_PAD, "cdf_pad": CDF_PAD},
               "proposals": [], "disposition": "HOLD"}
    results = []
    try:
        for label, c in orientations:
            item = bounded_worker("proposal", {"B": B, "b": b, "G": G, "h": h, "c": c},
                                  SOLVE_SECONDS, t0)
            receipt["proposals"].append({"orientation": label, "status": item["status"],
                                          "optimal": item["optimal"], "warnings": item["warnings"]})
            check(item["status"] == 0 and item["optimal"] is True, "nonoptimal proposal; stop")
            check(item["warnings"] in ([], [EXPECTED_FORWARD_WARNING]), "nonpermitted solver warning; stop")
            results.append(item)
        proof = bounded_worker("verify", {"core": core, "wide": wide, "proposals": results},
                               VERIFY_SECONDS, t0)
        check(len(proof["proposals"]) == 2, "wrong verifier receipt shape")
        receipt["historical_interval_pivot"] = proof["historical_interval_pivot"]
        for public, cert in zip(receipt["proposals"], proof["proposals"]):
            check(public["orientation"] == cert["orientation"], "verifier orientation mismatch")
            public["outer"], public["inner"] = cert["outer"], cert["inner"]
        check(proof["disposition"] in ("HOLD", "EXISTS", "EXCLUDED_CANONICAL_FINITE_BANK"),
              "unrecognized proof disposition")
        receipt["disposition"] = proof["disposition"]
        if "reason" in proof:
            receipt["reason"] = proof["reason"]
        if "exclusion_orientation" in proof:
            receipt["exclusion_orientation"] = proof["exclusion_orientation"]
    except (Hold, OSError, KeyError, TypeError, ValueError) as err:
        receipt["disposition"] = "HOLD"
        receipt["reason"] = str(err)
    return receipt

def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--internal-worker":
        return child_main(sys.argv[2])
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", required=True)
    parser.add_argument("--wide", required=True)
    parser.add_argument("--wide-manifest", required=True)
    parser.add_argument("--wide-source", required=True)
    parser.add_argument("--protocol", required=True, choices=("2032439",))
    args = parser.parse_args()
    t0 = time.monotonic()
    try:
        out = run(args, t0)
        out["elapsed_monotonic_seconds"] = time.monotonic()-t0
        check(out["elapsed_monotonic_seconds"] <= TOTAL_SECONDS, "overall wall budget")
    except (Hold, OSError, RuntimeError, ArithmeticError, ValueError,
            TypeError, KeyError, IndexError, AttributeError, ImportError) as err:
        out = {"schema": "airy2032439-two-proposal-exact-range-v2",
               "disposition": "HOLD", "reason": str(err),
               "elapsed_monotonic_seconds": time.monotonic()-t0}
    print(json.dumps(out, default=serialized, sort_keys=True, separators=(",", ":"), allow_nan=False))
    return 0 if out["disposition"] != "HOLD" else 2

if __name__ == "__main__":
    raise SystemExit(main())
