# INERT draft. Do not import, compile, test or execute without a separate GO.
if __name__ != "__main__":
    raise SystemExit("HOLD: inert draft cannot be imported")
_pin = globals().get("WIDE15_PRODUCER_PIN")
if (type(_pin) is not dict or set(_pin) != {"source_bytes", "source_sha256"}
        or type(_pin["source_bytes"]) is not int or _pin["source_bytes"] <= 0
        or type(_pin["source_sha256"]) is not str or len(_pin["source_sha256"]) != 64
        or any(ch not in "0123456789abcdef" for ch in _pin["source_sha256"])):
    raise SystemExit("HOLD: independent source authentication required")

from fractions import Fraction as F
from hashlib import sha256
from math import comb, factorial, lcm
import json
import sys

ZERO, ONE = F(0), F(1)
L = F(15, 2)
AREA = F(225)
BETA = F(5, 2)
WORLDS = (("L", F(51, 50)), ("H", F(2553, 2500)))
RADII = tuple(F(j, 4) for j in range(2, 15))
Z = F(36)
RAW_TARGET = F(1, 10**18)
PI_LOWER = F(3)
SEARCH_GUARD = 128

PRELOCK_LITERAL = '{"aperture":{"area_pitch2":"225","beta_radian_per_pitch":"5/2","center":[0,0],"half_width_pitch":"15/2","incidence":"unit prewindow incident; complete square, no crop normalization","kappa_radian_per_pitch":"5","operator":"nominal centered normalized circular clear Airy; aligned area-preserving shear"},"provenance":{"j80_prior_core_sha256":"49b52c6067eddc5c25171f8e22c8871e668fc1866378240933824b5360133441","j80_use":"unchanged archival core receipt; not sourced/evaluated by this producer","source_chart_commit":"1d3071c706209fdd47eac940d88d79a194b10857","source_chart_git_blob":"835a32d92a504bed2184765de9a2ac1c86c12f3a","source_chart_path":"focused_shear/airy_chromatic_effective_operator/CANONICAL_PROSPECTIVE_PROFILE.md","source_chart_sha256":"1d6b3442b15f58cc052a91435dd70daebc5b807f087b7c04e96d65aaa5f5cee2"},"row_order":{"indexing":"world-major L then H; ascending radii; exactly 26 outward pi-scaled unsmoothed disk capture rows","radii_pitch":["1/2","3/4","1","5/4","3/2","7/4","2","9/4","5/2","11/4","3","13/4","7/2"],"worlds":[{"name":"L","stretch_a":"51/50"},{"name":"H","stretch_a":"2553/2500"}]},"schema":"airy-clear-full15x15-unsmoothed-26-aperture-rows-prelock-v1","scope":"unsmoothed disk optical aperture only; no floor, smoother, core repair, LP, cell scan, contrast or selection","tail":{"geometry_z":"36","order_rule":"smallest m >= 0 with finite geometric amplitude bound and raw aperture remainder upper <= raw_target; no row-dependent precision","pi_lower":"3","raw_target":"1/1000000000000000000","receiver_radius_bound":"107/10","search_guard_m":128,"sheared_source_bound":"18/5"}}'
PRELOCK_SHA256 = "388063f5092e257604b74f068334721b657e56662956b9d2a2ead532271b8b70"


def require(ok, why):
    if not ok:
        raise SystemExit("HOLD: " + why)


def canonical(obj):
    return json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",", ":"))


def load_prelock():
    raw = PRELOCK_LITERAL.encode("ascii")
    require(sha256(raw).hexdigest() == PRELOCK_SHA256, "prelock digest")
    out = json.loads(PRELOCK_LITERAL)
    require(canonical(out) == PRELOCK_LITERAL, "manifest canonical bytes")
    require([{"name": name, "stretch_a": str(a)} for name, a in WORLDS]
            == out["row_order"]["worlds"], "endpoint order")
    require([str(r) for r in RADII] == out["row_order"]["radii_pitch"],
            "radius order")
    ap = out["aperture"]
    tail = out["tail"]
    require(ap["center"] == [0, 0] and F(ap["half_width_pitch"]) == L
            and F(ap["area_pitch2"]) == AREA == (2*L)**2
            and F(ap["beta_radian_per_pitch"]) == BETA
            and F(ap["kappa_radian_per_pitch"]) == 2*BETA,
            "full aperture and cutoff pin")
    corner_up = F(tail["receiver_radius_bound"])
    source_up = F(tail["sheared_source_bound"])
    require(F(tail["geometry_z"]) == Z
            and F(tail["raw_target"]) == RAW_TARGET
            and F(tail["pi_lower"]) == PI_LOWER
            and tail["search_guard_m"] == SEARCH_GUARD,
            "tail order prelock")
    require(2*L*L < corner_up**2
            and all(a >= ONE for _, a in WORLDS)
            and max(a for _, a in WORLDS)*max(RADII) < source_up
            and BETA*(corner_up + source_up) < Z,
            "fixed geometry argument cap")
    require(len(WORLDS) == 2 and len(RADII) == 13, "26-row topology")
    return out


def cutoff_proof():
    # This loop uses only the sealed geometry majorant, no capture row.
    q = Z*Z/4
    omitted = ONE
    previous = None
    for m in range(SEARCH_GUARD + 1):
        ratio = q / ((m+1)*(m+2))
        step = {"m": m, "geometric_ratio_upper": str(ratio)}
        if ratio < ONE:
            e = omitted/(ONE-ratio)
            pad_pi = AREA*(BETA*BETA/4)*e*(2+e)
            upper_raw = pad_pi/PI_LOWER
            step.update({
                "first_excluded_amplitude_term": str(omitted),
                "amplitude_tail_upper": str(e),
                "aperture_tail_pi_scaled": str(pad_pi),
                "raw_tail_upper_using_pi_gt_3": str(upper_raw),
            })
            if upper_raw <= RAW_TARGET:
                require(m > 0 and previous is not None, "positive cutoff witness")
                return m, pad_pi, step, previous
        previous = step
        omitted *= ratio
    raise SystemExit("HOLD: the fixed analytic termination guard failed")


def common_den(row):
    den = 1
    for r in row:
        den = lcm(den, r.denominator)
    return [r.numerator*(den//r.denominator) for r in row], den


def signed_kernel_coefficients(m):
    # Square the signed field polynomial; these coefficients are of pi*P.
    pref = BETA*BETA/4
    amplitude = [F((-1)**j, factorial(j)*factorial(j+1))*pref**j
                 for j in range(m)]
    c = [ZERO for _ in range(2*m-1)]
    for i, x in enumerate(amplitude):
        for j, y in enumerate(amplitude):
            c[i+j] += x*y
    return [pref*v for v in c]


def full_square_fold(c):
    # All integrals are over the entire width-15 aperture, never cells.
    d = len(c)-1
    xmoment = [2*L**(2*j+1)/(2*j+1) for j in range(d+1)]
    xi, xden = common_den(xmoment)
    X = [[comb(2*i,2*k)*xi[i-k] for k in range(i+1)]
         for i in range(d+1)]
    ci, cden = common_den(c)
    K = [[comb(i+j,i)*ci[i+j] for j in range(d-i+1)]
         for i in range(d+1)]
    T = [[sum(K[i][j]*X[j][ell] for j in range(ell,d-i+1))
          for ell in range(d-i+1)] for i in range(d+1)]
    E = [[sum(X[i][k]*T[i][ell] for i in range(k,d-ell+1))
          for ell in range(d-k+1)] for k in range(d+1)]
    return E, xden*xden*cden


def aperture_radius_polynomial(a, E, aperture_den):
    # Powers of r**2; average over the unit-probability transformed disk.
    d = len(E)-1
    fac = [factorial(i) for i in range(2*d+3)]
    ap = [a**(2*k) for k in range(d+1)]
    am = [a**(-2*k) for k in range(d+1)]
    by_power = [ZERO for _ in range(d+1)]
    for k in range(d+1):
        for ell in range(d-k+1):
            p = k+ell
            disk = F(fac[2*k]*fac[2*ell],4**p*fac[k]*fac[ell]*fac[p+1])
            by_power[p] += E[k][ell]*disk*ap[k]*am[ell]
    return [v/aperture_den for v in by_power]


def polynomial_at_r2(co, r2):
    out = ZERO
    for c in reversed(co):
        out = out*r2+c
    return out


def main():
    prelock = load_prelock()
    m, pad_pi, passed, previous = cutoff_proof()
    co = signed_kernel_coefficients(m)
    E, den = full_square_fold(co)
    rows = []
    for name, a in WORLDS:
        p = aperture_radius_polynomial(a, E, den)
        for r in RADII:
            value = polynomial_at_r2(p, r*r)
            require(value >= ZERO, "nonnegative whole-aperture squared polynomial")
            rows.append({"world": name, "a": str(a), "radius_pitch": str(r),
                         "pi_capture_lower": str(value-pad_pi),
                         "pi_capture_upper": str(value+pad_pi)})
    require(len(rows) == 26, "complete 26-row packet")
    payload = {
        "artifact_schema": "airy-clear-full15x15-unsmoothed-26-intervals-v1",
        "cutoff_witness": {"selected": passed, "previous": previous},
        "manifest": prelock,
        "manifest_sha256_no_lf": PRELOCK_SHA256,
        "source_pin": _pin,
        "status": "UNSMOOTHED_APERTURE_INTERVALS_ONLY",
        "rows": rows,
    }
    enc = canonical(payload).encode("ascii")
    report = {
        "canonical_payload_bytes_no_lf": len(enc),
        "canonical_payload_sha256_no_lf": sha256(enc).hexdigest(),
        "payload": payload,
    }
    print(canonical(report), flush=True)


if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(30000)  # Fixed exact-output serialization guard.
if __name__ == "__main__":
    main()
