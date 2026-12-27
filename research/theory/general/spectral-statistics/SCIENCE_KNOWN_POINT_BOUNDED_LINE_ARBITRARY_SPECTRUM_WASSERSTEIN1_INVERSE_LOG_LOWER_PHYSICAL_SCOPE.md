# Physical analytic admission: uniform complex reciprocal-cutoff ellipse for actual finite-square capture on a bounded pose line

**PASS for the approximation premise only.** Fixed known normalized clear disk, hard annulus, or admitted fixed finite concentric complex radial pupil with wavelength-independent normalized shape, under the same known calibrated dilation. Unit admitted gain, zero shift, known finite registered square W, known fixed spatial point x_0 (or any fixed compact position set). True reciprocal cutoff s in known nondegenerate compact positive bracket [L,S], L>0. Real poses p in a fixed bounded line interval D (closure compact). Ordinary one actual HIT or pooled MISS per true incident, unknown arbitrary spectral probability. No numerical execution or finite-count/risk claim.

## 1. Actual real capture and legitimate holomorphic extension

For real s>0, the literal normalized monochromatic PSF obeys pi_s(y)=s^-2 pi_1(y/s) by 2D inverse Fourier scaling of actual H(s|k|). The fixed physical radial normalized OTF H is continuous bounded and clipped to |k|≤1 after the calibrated outer-radius rescaling. It may change sign for complex radial pupil; no positivity of H needed. Reference spatial PSF has joint entire extension in complex spatial coordinate z∈C²,

    pi_1(z)=(2pi)^-2 int_{|k|≤1} H(|k|) exp(i k·z) dk,

and |pi_1(z)|≤C_H exp(|Im z|) with finite C_H=(2pi)^-2 int |H| dk (≤1/(4pi) for normalized pupil by autocorrelation modulus≤1). This extension has no requirement of complex positivity; real physical pi_s nonnegative normalized.

Actual real capture for the fixed known point is

    K_p(s)=int_W s^-2 pi_1((p+u−x_0)/s)du.

For complex s≠0 use the same spatial scaling formula as holomorphic continuation, not evaluation of physically clipped Fourier cutoff at complex s. Fixed finite aperture integration preserves holomorphy on any compact complex s domain bounded away from0, uniformly for p in closure D. With M=max_{p∈closure D,u∈W}|p+u−x_0| finite, absolute bound on argument ≤M/|s| and finite square area. No unknown spectrum/q derivatives or q analytic assumption; no color observation or extra spatial channel.

## 2. Explicit fixed Bernstein ellipse and Taylor/Chebyshev tail guard

Write m=(L+S)/2, d=(S−L)/2>0, r=(1+m/d)/2>1, and R_E=r+sqrt(r²−1)>1. The closed affine Bernstein ellipse E of parameter R_E about [L,S] is centered m with semimajor axis d(R_E+R_E^-1)/2=dr=(m+d)/2; its leftmost real coordinate m−dr=(m−d)/2=L/2>0. Hence |s|≥L/2 on entire ellipse and its interior. A fixed open neighborhood of this compact ellipse still avoids0. The actual capture continuation is therefore holomorphic throughout that neighborhood and satisfies the uniform finite bound

    sup_{p∈D,s∈E}|K_p(s)| ≤ (4 area(W)/L²) C_H exp(2M/L) = M_K.

No positivity off real color required.

For every n≥1, the standard Laurent/Joukowski argument gives a real polynomial q_{p,n−1}(s) of degree≤n−1 with

    sup_{p∈D,s∈[L,S]} |K_p(s)−q_{p,n−1}(s)|
        ≤ 2 M_K R_E^-n / (1−R_E^-1).

Indeed compose K_p(m+d z) with z=(ζ+ζ^-1)/2; holomorphic on an annulus containing |ζ|=R_E and its reciprocal circle, symmetric in ζ↔ζ^-1. Cauchy yields Laurent coefficients ≤M_K R_E^-j for j≥0; on |ζ|=1, equal positive/negative coefficients combine to degree-j Chebyshev terms at most 2M_K R_E^-j. Truncating j<n gives the geometric tail uniformly in real p. Since actual real s capture is real, real coefficient polynomial may be used. MISS=1−HIT has same approximation tail after constant adjustment. Thus any true signed spectral difference on [L,S] annihilating degree<n polynomial moments has actual bounded-line HIT field discrepancy at most this tail times its finite total variation. This is the physically qualified input for a separate binomial alternating-node deterministic W1 lower; no claim about that lower or statistical acquisition is needed here.

## 3. Scope

The estimate is explicitly for a **fixed bounded real pose interval** (or other fixed compact pose set); M grows with pose diameter, and the complex continuation bound above does not imply a uniform bound over an unbounded entire line. Real capture ≤1 is not a complex bound. Fixed known pupil, calibrated s dilation, finite true square area, positive bracket and known position are essential. Multiplying actual capture by arbitrary known Borel survival eta(s) may destroy analytic s dependence; no such transfer asserted. No unknown pupil/phase, device, spectral implementation, finite photon count, risk or numerical optical result.
