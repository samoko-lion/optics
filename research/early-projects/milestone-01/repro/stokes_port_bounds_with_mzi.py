#!/usr/bin/env python3
"""Reproduce the two-, three-, and four-port Stokes readout comparison.

Run: python3 stokes_port_bounds_with_mzi.py
     python3 stokes_port_bounds_with_mzi.py --mzi --efficiency 0.85
     python3 stokes_port_bounds_with_mzi.py --verify

Uses only Python's standard library. No files, data, or network are needed
to run. All quantities used in comparisons are exact fractions. Printed
decimals are for readability only.

Model: fixed, single-exposure passive route; independent photons; eight
mutually incoherent spectral bands; H/V intensities only. The normalized
spectral flux is u_i = d_i*(1 + z*t_i), abs(z) <= DELTA, and the normalized
per-band Stokes component is q_i, abs(q_i) <= B. The target is
T = sum_i d_i*sign(t_i)*q_i. Detector ports are outcome categories, not
necessarily distinct detector chips. Optional loss is independently and
identically distributed and does not depend on spectral band or H/V.
These are mathematical model bounds, not hardware measurements.
"""

import argparse
from fractions import Fraction as F
from math import factorial


B = F(3, 5)
DELTA = F(1, 20)
TILT_COORDINATES = tuple(F(i, 7) for i in (-7, -5, -3, -1, 1, 3, 5, 7))
WEIGHT = F(1, len(TILT_COORDINATES))
A = WEIGHT * sum(abs(t) for t in TILT_COORDINATES)
S = WEIGHT * sum(t * t for t in TILT_COORDINATES)
D = DELTA * A

# C2: lower bound on the worst absolute error for any fixed two-port
# readout, even with infinite photons. Pair the fiber ambiguities at the
# two endpoints z=+/-DELTA and exploit the t -> -t symmetry.
C2 = B * DELTA * WEIGHT * sum(
    abs(t) / (1 + DELTA * abs(t)) ** 2 for t in TILT_COORDINATES
)

# C4: worst noiseless remainder after first-order compensation.
C4 = B * S * DELTA**2

# C3: lower bound for any fixed three-port readout from a linear null
# direction on a physical three-dimensional subfamily. The absolute
# target is approximated on that subfamily by Lx*X - D*Ly*Y*Z;
# Lx+Ly=B*(1-DELTA), Lx=D*Ly/2. Subtract the C4 remainder.
C3 = max(F(0), B * (1 - DELTA) * D / (2 + D) - C4)

# With Y=sign(t_i)*H and E[R|i]=t_i, let U=Y, V=R, W=YR.
# Write mu=E[U], nu=z*S, and omega=E[W]. The projection of the
# U-statistic has influence phi=U-mu-(omega/S)*(V-nu)-z*(W-omega).
# The quadratic term -mu^2+(4+2/S)*z*omega*mu is at most
# ((2+1/S)*z*omega)^2, and abs(omega)<=B*A by symmetry.
V_MAX = (
    1
    + max(F(0), 1 / S**2 - 2 / S) * (B * A) ** 2
    + max(F(0), 1 - 2 * S) * DELTA**2
    + DELTA**2 * (B * A) ** 2 * ((2 + 1 / S) ** 2 - 4)
)
DEGENERATE_MAX = 2 / S**2
LINEAR_ANALYZER = (C4, V_MAX, DEGENERATE_MAX)


def sin_interval(x):
    """Enclose sin(x) using alternating Taylor terms with rational inputs."""
    if not 0 <= x <= F(6, 5):
        raise ValueError("The certified series is used only on [0, 6/5].")
    lower = sum((-1)**j * x**(2*j + 1) / factorial(2*j + 1) for j in range(10))
    upper = lower + x**21 / factorial(21)
    return lower, upper


def mzi_analyzer():
    """Certified statistics for an ideal sinusoidal two-path analyzer.

    Set r(t)=sin((6/5)*t), the normalized difference of complementary
    ideal Mach-Zehnder output powers with a quadrature phase setting.
    The two binary output labels are Y=sign(t)*H/V and the analyzer port.
    This model includes no component excess loss or phase errors.
    """
    positive = [t for t in TILT_COORDINATES if t > 0]
    bands = [(t, *sin_interval(F(6, 5) * t)) for t in positive]
    # Both t*r and abs(r) are symmetric under t -> -t.
    h_lo = 2 * WEIGHT * sum(t * lo for t, lo, hi in bands)
    r_hi = 2 * WEIGHT * sum(hi for t, lo, hi in bands)
    # For q bounded by B, pair +/-t in abs(t-r-z*t*r). The pair
    # average is max(abs(t-r),abs(z*t*r)); maximize over |z|<=DELTA.
    bias_hi = 2 * WEIGHT * B * DELTA * sum(
        max(abs(t - lo), abs(t - hi), DELTA * t * hi)
        for t, lo, hi in bands
    )
    # The coefficient factors are nonincreasing in H=E_d[t*r] in
    # (0,1]; replace H by its certified lower bound. |E[YR]|<=B*r_hi.
    variance_hi = (
        1
        + max(F(0), 1 / h_lo**2 - 2 / h_lo) * (B * r_hi) ** 2
        + max(F(0), 1 - 2 * h_lo) * DELTA**2
        + DELTA**2 * (B * r_hi) ** 2 * ((2 + 1 / h_lo) ** 2 - 4)
    )
    return bias_hi, variance_hi, 2 / h_lo**2

MZI_ANALYZER = mzi_analyzer()


def estimate_four_port(n_pp, n_pm, n_mp, n_mm):
    """One-shot estimate from counts (Y,R)=(++,+-,-+,--), exactly rational."""
    cells = (n_pp, n_pm, n_mp, n_mm)
    if any(type(x) is not int or x < 0 for x in cells):
        raise ValueError("Counts must be nonnegative integers.")
    n = sum(cells)
    if n < 2:
        return F(0)
    sum_y = n_pp + n_pm - n_mp - n_mm
    sum_r = n_pp - n_pm + n_mp - n_mm
    sum_yr = n_pp - n_pm - n_mp + n_mm
    # Sum over ordered pairs of distinct photons. The diagonal to remove
    # is sum R*(YR) = sum Y.
    product = F(sum_r * sum_yr - sum_y, n * (n - 1))
    return F(sum_y, n) - product / S


def lossless_upper(n, analyzer=LINEAR_ANALYZER):
    """Four-port worst-case MSE upper bound for exactly n detected photons."""
    if n < 2:
        raise ValueError("A threshold comparison needs at least two photons.")
    bias, variance, degenerate = analyzer
    return bias**2 + variance / n + degenerate / (n * (n - 1))


def incident_upper(m, eta, analyzer=LINEAR_ANALYZER):
    """Conservative four-port MSE upper bound for m incident photons.

    K~Binomial(m,eta). For K>=2, 1/K <= 1/(K+1)+2/[(K+1)(K+2)]
    and 1/[K(K-1)] <= 6/[(K+1)(K+2)]. Binomial integration bounds
    the reciprocal factorial moments by 1/[(m+1)*eta] and
    1/[(m+1)*(m+2)*eta^2] respectively. When K<2 the fallback
    is zero, with square error at most B^2.
    """
    if m < 2 or not 0 < eta <= 1:
        raise ValueError("Require m >= 2 and 0 < eta <= 1.")
    if eta == 1:
        return lossless_upper(m, analyzer)
    bias, variance, degenerate = analyzer
    p_few = (1 - eta) ** (m - 1) * (1 - eta + m * eta)
    return (
        bias**2
        + variance / ((m + 1) * eta)
        + (2 * variance + 6 * degenerate) / ((m + 1) * (m + 2) * eta**2)
        + B**2 * p_few
    )


def first_strict_crossing(lower_mse, upper, max_photons=250_000):
    """First n>=2 where the monotone sufficient MSE bound is strictly lower."""
    if max_photons < 2:
        return None
    lo, hi = 1, 2
    # Both supplied upper bounds decrease with the photon count.
    while upper(hi) >= lower_mse:
        lo = hi
        if hi == max_photons:
            return None
        hi = min(hi * 2, max_photons)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if upper(mid) < lower_mse:
            hi = mid
        else:
            lo = mid
    return hi


def verify():
    expected = ((C2, 4335), (C3, 20261))
    for lower, threshold in expected:
        target = lower**2
        if first_strict_crossing(target, lossless_upper) != threshold:
            raise RuntimeError(f"Unexpected threshold for {target}.")
        if not lossless_upper(threshold) < target <= lossless_upper(threshold - 1):
            raise RuntimeError(f"Boundary not verified at {threshold}.")
    # At 85% four-port efficiency the conservative incident-photon bound
    # still beats the two- and three-port bounds with 100% efficiency.
    upper = lambda n: incident_upper(n, F(17, 20))
    if first_strict_crossing(C2**2, upper) != 5158:
        raise RuntimeError("Efficiency check failed for two-port comparison.")
    if first_strict_crossing(C3**2, upper) != 23895:
        raise RuntimeError("Efficiency check failed for three-port comparison.")
    if estimate_four_port(1, 1, 1, 1) != 0:
        raise RuntimeError("Balanced-count estimator check failed.")
    if estimate_four_port(1, 1, 0, 0) != 1 + 1 / S:
        raise RuntimeError("Ordered-pair estimator check failed.")
    mz_upper = lambda n: lossless_upper(n, MZI_ANALYZER)
    if first_strict_crossing(C3**2, mz_upper) != 21146:
        raise RuntimeError("Mach-Zehnder efficiency check failed.")
    if not mz_upper(21146) < C3**2 <= mz_upper(21145):
        raise RuntimeError("Mach-Zehnder threshold boundary not verified.")
    print("Verified exact constants, threshold boundaries, and estimator checks.")


def format_constant(name, value):
    v = str(value)
    if len(v) > 60:
        print(f"{name}: approximately {float(value):.10g} (evaluated with rational bounds)")
    else:
        print(f"{name}: {v} (approximately {float(value):.10g})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--efficiency", type=F, default=F(1),
        help="four-port efficiency, e.g. 0.85 or 17/20; comparison assumes lossless rivals",
    )
    parser.add_argument(
        "--max-photons", type=int, default=250_000,
        help="maximum searched incident photon count (default 250000)",
    )
    parser.add_argument("--verify", action="store_true", help="run exact built-in checks")
    parser.add_argument("--mzi", action="store_true", help="use a certified sinusoidal analyzer")
    args = parser.parse_args()
    if not 0 < args.efficiency <= 1:
        parser.error("--efficiency must lie in (0, 1].")
    if args.max_photons < 2:
        parser.error("--max-photons must be at least 2.")

    if args.verify:
        verify()

    format_constant("A", A)
    format_constant("S", S)
    format_constant("Two-port lower absolute error bound", C2)
    format_constant("Three-port lower absolute error bound", C3)
    analyzer = MZI_ANALYZER if args.mzi else LINEAR_ANALYZER
    print("Four-port analyzer: " + ("ideal sinusoidal Mach-Zehnder" if args.mzi else "ideal linear"))
    format_constant("Four-port worst-case absolute bias bound", analyzer[0])
    format_constant("Four-port leading variance coefficient bound", analyzer[1])
    if args.mzi:
        margin = lossless_upper(21146, MZI_ANALYZER) - C3**2
        print(f"At 21,146 lossless photons, MSE upper minus three-port lower: {float(margin):.10g}")
    print(f"Four-port efficiency: {args.efficiency}")

    for ports, lower in ((2, C2), (3, C3)):
        threshold = first_strict_crossing(
            lower**2, lambda n: incident_upper(n, args.efficiency, analyzer), args.max_photons
        )
        label = f"Sufficient incident photon count to beat the {ports}-port minimax lower bound"
        if threshold is None:
            print(f"{label}: not found at or below {args.max_photons:,}")
        else:
            print(f"{label}: {threshold:,}")


if __name__ == "__main__":
    main()
