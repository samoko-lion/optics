# Canonical continuous compact radial apodization: actual quadratic DC coefficient obstructs the signed odd-parity proof

**Exact physical coefficient, limited method boundary only.** Consider one fixed known real radial normalized pupil whose amplitude before intensity/energy normalization is

    A(ξ)=(1−|ξ|²)_+,

with calibrated outer radius1. This is continuous and globally Lipschitz, polynomial inside the disk and zero outside, not an infinitely differentiable amplitude across the rim. Known normalized shape assumed under the same calibrated wavelength dilation. No arbitrary smooth apodizer, device or real material claim.

## 1. Exact normalized physical autocorrelation

The genuine incoherent normalized radial OTF is the pupil autocorrelation at relative pupil displacement 2y e:

    H(y)=E^-1 int_{R²} A(ξ) A(ξ+2y e) dξ,
    E=int A(ξ)^2 dξ=pi/3,

where e any unit vector and y≥0 is the normalized radial optical argument (later y=s|k|). Energy computed exactly:

    E=2pi int_0^1 (1−r²)^2 r dr = pi int_0^1(1−u)^2 du=pi/3.

H(0)=1, radial continuous and compactly supported in y≤1, actual nonnegative radial autocorrelation because pupil amplitude nonnegative. Actual normalized real PSF is squared modulus of amplitude transform with unit integral as usual. If separately counting entrance illumination through a unit clear outer disk, this amplitude's energy differs by factor1/3; that throughput convention is **not** included in the conditional normalized optical transfer claim. We keep same known admitted normalization, no assertion of equal upstream photons or actual fabricated apodizer.

For real translation length d, translation invariance of total L2 energy gives the exact identity

    2E[1−H(|d|/2)] = int |A(ξ+d e)−A(ξ)|² dξ.                (1)

Rotate e to first coordinate axis. Since A continuous, zero exactly on boundary, its weak directional derivative is simply −2ξ1 on the open unit disk and zero outside, without a boundary delta. Difference quotients along d converge in L² to this derivative as d→0: A globally 2-Lipschitz, quotients pointwise converge off rim, uniformly bounded by2 and supported in a fixed enlarged disk for small |d|, so dominated convergence suffices. Its squared L² norm is

    int |∂_1 A|² =4 int_D ξ1² dξ
                 =4 (int_0^{2pi}cos²θ dθ)(int_0^1 r³ dr)
                 =pi.

Thus (1) gives rigorously

    H(y)=1−6 y²+o(y²)             as y↓0.

The error can be sharpened here to O(y³) without numerical evaluation: on the intersection of the two translated disks, quotient is exactly −2ξ1−d, whose square differs uniformly from 4ξ1² by O(|d|). The omitted and gained disk strips have symmetric-difference area O(|d|) (interval slice translation bound), with both quotient and derivative uniformly bounded. Therefore the squared quotient integral is pi+O(|d|), and finally

    **H(y)=1−6 y²+O(y³),   y≥0 small.**                       (2)

In particular there is no linear cusp term for this amplitude. The first nonconstant even coefficient is nonzero and negative in the actual normalized physical overlap. The factor6 uses the parent optical convention displacement d=2y, not an alternative cycles-frequency or pupil-radius unit.

## 2. Why the established finite disk-step odd-parity method does not transfer

For the accepted finite concentric step pupil, true common central unequal disk overlaps are saturated constants and native clear self overlaps supply a normalized signed primitive with only nonconstant odd powers. Consequently H_nat(z)+H_nat(−z)=2, whose same-source signed-germ average identifies the actual **entire total unweighted spatial aggregate**, an essential step of v155 singular-world joint proof and the one-point DC parity resolvent arguments.

For the present polynomial apodized pupil, any holomorphic native branch at zero agreeing with the actual positive real transfer would necessarily have Taylor coefficient −6 at y² by (2); hence its signed parity sum would start

    H_nat(z)+H_nat(−z)=2−12 z²+...,

not 2. This conclusion does not rely on asserting a full native holomorphic expansion through all orders; the rigorous first even coefficient already forbids the required purely odd germ. If such a branch did not exist, the old analytic parity step would likewise be unavailable. At actual calibrated color s the even coefficient is −6s². For a common true source joint law with compact positions, or a signed difference Δ, even if the requisite holomorphic branch exists, averaging the two same-source signed native germs would introduce a term −6z² int s² exp(−iz e·x)dΔ in addition to G_e(z)=int exp(−iz e·x)dΔ. It cannot be declared the pure total aggregate G_e by old parity. With unknown spectrum that weighted row is not independently provided; even knowing spectral unit masses does not give the entire weighted spatial aggregate.

This is a concrete **method obstruction** for a known physically normalized compact radial pupil. It proves neither a full-law alias nor nonidentifiability of a singular true source, one-point spectrum, or target covariance for this apodizer. A different exact inversion could exploit quadratic/even terms, additional native branch information or actual whole-field structure. No carrying over of prior pure-odd coefficient/diagonal native clear exterior induction, one-line parity proof, or finite-N sharp exponents without a separate proof. No arbitrary-apodizer theorem, optical experiment, material implementation, new data, numerical computation or dose claim.
