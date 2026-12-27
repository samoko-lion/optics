# Exact continuous-spectral shear: reciprocal-affine shift classification (analytic donor)

**Reviewed scope:** Connected fixed known continuous spectral density q continuous positive (test interval positive floor), unit/scalar fixed gain, uniformly compact conditionals and bounded C² known shift. Broad class with local strict positive baseline and full determinant-normalized pullback: reciprocal-affine phase d=d0+d1/κ exactly identifies incident aggregate shear from the open-patch law; nonlinear d admits exact equal-law distinct shears. Individually known centroids or tied finite shapes can evade the converse. No finite sample rate, arbitrary efficiency or calibrated physical passband claim.

**Theorem and exact counterexample, independently reviewed; not submission prose, prior-art priority, or instrument evidence.** Pure normalized clear circular Airy, known common unit gain (or a known achromatic scalar removed), exact untagged continuum means on a registered open two-dimensional patch, one fixed actual square. A normalized **incident** spectrum ν has known strictly positive continuous density q on the interior of a fixed compact cutoff interval I⊂(0,∞). Each wavelength may have an independently varying positive compact post-shear/pre-optical conditional profile f_κ. Known physical translations d(κ) are C²; the source class must permit the explicitly constructed local support/interior perturbations and an aggregate intrinsic isotropic tensor of unknown positive scale. No real calibration packet or continuous-spectral data is used.

**Result.** Every true pre-optical first and second aggregate moment, hence determinant-one shear under that aggregate isotropy prior, is exactly identified when d(κ)=d₀+d₁/κ. In the other direction, if d is not of this form and the broad class admits the local strictly positive baseline below, there are physically positive compact alternatives with **every** conditional flux preserved and different true shear, yet identical untagged intensity over the entire plane and identical raw hit law for every pose of the actual square. This is stronger than finite-noise bad conditioning. It is not an impossibility for other measurement laws or for fixed tied spectral morphology.

## 1. Exact patch to near-DC: sufficiency

Use Fourier transform ∫exp(−i k·z). Put F(k) = ∫ H_κ(|k|) exp(−ik·d(κ)) f̂_κ(k) ν(dκ), the pre-square observed intensity spectrum. The square law is its convolution with the actual square aperture. The aperture transform is nonzero near zero with value |Q|. Compact optical support and bounded F make the square mean real analytic. Exact equality on a nonempty open real 2D patch forces equality on the plane, and then equality of F near zero by division by the known aperture there. No noisy analytic-continuation guarantee.

Write tildes for the conditional moments **after adding the supplied optical shift but before Airy blur**, and let E denote incident-spectrum averaging. On r>0 in any unit direction e, normalized Airy has the uniform expansion H_κ(r)=1−C r/κ+O(r³), C=4/π in cutoff-normalized frequency, with **zero r² coefficient**. The shifted conditional distributions are uniformly compact. Hence

```
Re F(re) = 1 − C r E(κ⁻¹) − (r²/2) eᵀ E(M̃_κ) e + O(r³),
Im F(re) = −r eᵀ E(μ̃_κ) + C r² eᵀ E(κ⁻¹ μ̃_κ) + O(r³).
```

The second imaginary term is a **one-sided** coefficient (from r|r| on a signed line), not an ordinary spatial Airy moment. Thus the observed near-DC jets recover S̃=E M̃_κ, m̃=E μ̃_κ and ũ=E(κ⁻¹ μ̃_κ). If d=d₀+d₁/κ, the true incident pre-shift rows are

```
m = m̃ − E d,
S = S̃ − sym(m̃ d₀ᵀ + ũ d₁ᵀ) + E(ddᵀ),
Σ = S − mmᵀ,       sym(B) = B+Bᵀ .
```

The stated aggregate isotropy prior and positive Σ give physical det-one SPD shear A=Σ^(1/2)/(det Σ)^(1/4), with any convention-specific shear coordinates obtained from A. This neither deblends every f_κ nor yields uniform finite-dose performance. Constant shifts and d=0 are special cases. On the same ideal fixed angular pupil scale κ∝1/λ, so this exception is displacement affine in physical wavelength, not a claim about real dispersive instruments.

## 2. Airy cutoff differential equation and exact continuum null

For fixed spatial radius r≥0 the normalized radial Airy OTF in the **cutoff variable κ** is zero for κ<r and
H_κ(r)=(2/π)[acos(r/κ)−(r/κ) sqrt(1−r²/κ²)] for κ≥r. For κ>r its derivative is (4/π) r κ^(−3) sqrt(κ²−r²). Consequently, as a distribution on κ>0,

```
L_r H_κ(r) = 0,
L_r = κ(κ²−r²) ∂_κ² + (2κ²−3r²) ∂_κ .
```

H_κ and its first κ derivative are continuous across κ=r; its second derivative is locally integrable there. The zero extension contributes no delta or boundary correction. At r=0 H is constant. Pick a real b∈C_c^∞(int I). The Lebesgue adjoint is the polynomial in r² given by

```
L_r* b = A₀(κ) + r² B₀(κ),
A₀ = (κ³ b)″ − (2κ² b)′,        B₀ = −(κ b)″ + (3b)′.
```

Thus ∫ H_κ(r) [A₀(κ)+r²B₀(κ)] dκ=0 for **every** r, even at cutoffs; ∫A₀ dκ=0. Pick a real centered smooth even unit-mass compact bump χ, and a nonzero vector u. Choose an optical center x₀. At each κ define the signed pre-optical spatial perturbation by supporting the differential bump about s_κ=x₀−d(κ):

```
δf_κ(z) = q(κ)⁻¹ [ A₀(κ) ∂_u χ(z−s_κ) + B₀(κ) (−Δ)∂_u χ(z−s_κ) ] .
```

Take zero outside the compact spectral support of b. Since q has a positive lower bound there, this is a bounded family of compact signed perturbations. Its Fourier transform is q⁻¹ exp(−ik·s_κ) i(k·u) χ̂(k)[A₀+r²B₀]. The true physical shift exp(−ik·d) gives a common optical phase; multiplication by H_κ and integration against q dκ then returns zero exactly via the adjoint equation. This is an actual same-output pair for the **entire spectrum**, not an approximate discrete-bin cancellation, spatial Taylor truncation, or assumed equality of support.

## 3. Positive source realization and nonzero true shear

Each conditional mass perturbation is zero. The odd derivative χ has first moment −u and zero centered second moment; the third derivative term has all moments of degree ≤2 zero. Upon translating, true incident aggregate centroid perturbation is −u∫A₀=0 and the true aggregate covariance perturbation is

```
δΣ = u m_*ᵀ + m_* uᵀ,
m_* = ∫ A₀(κ) d(κ) dκ = ∫ b(κ) [κ³ d″(κ) + 2κ² d′(κ)] dκ .
```

The kernel of κ³ d″+2κ² d′ on the connected interval is exactly d₀+d₁/κ. Otherwise choose nonnegative b supported in a small interior interval near one κ₀ where a fixed component of the vector in brackets is strictly signed; then m_*≠0. The positive realization needs only a **local** support reservation: choose x₀=d(κ₀), shrink that spectral interval by continuity so all participating s_κ lie inside a strict positive disk of a baseline, and take χ with support small enough that all shifted bumps lie inside this disk. Outside that spectral interval the perturbations are zero. For instance choose a centered compact baseline common to all κ with a strict positive interior disk, tensor and support slack. Then f_κ^0 and f_κ^1=f_κ^0+ε δf_κ are individually normalized nonnegative compact densities for sufficiently small ε>0, and the source spectra are exactly the original fixed ν. Both post-shear sources can retain the baseline's **same compact support** (perturbations strictly interior, uniform positive margin); the intrinsic pullbacks need an admitted common support **bound** with slack, not exact equality of intrinsic support sets.

In the two-component SPD class take u⊥m_* so the nonzero update is trace-free, and a strict interior baseline with sufficiently small ε. This changes the determinant-normalized covariance, hence shear. In an aligned E/N model with freely varying scalar intrinsic size, one can take u=(m_{*,E},−m_{*,N}) to make the covariance change diagonal with nonzero contrast and remain in its interior. Each world may define A from its own positive aggregate Σ, pulling **every** conditional post-shear profile back by A⁻¹ to satisfy the aggregate-isotropic intrinsic prior; its intrinsic scalar tensor is (det Σ)^(1/2)I. This does not assert fixed exact intrinsic size or per-color intrinsic isotropy. For a concrete aligned **fixed-trace** example, ν uniform on [1,2], v=(E−N)/√2, u=(E+N)/√2, d(κ)=δ κ v, δ>0 small, b a nonzero nonnegative interior bump. Then m_*=2δv∫κ²b and uvᵀ+vuᵀ=diag(1,−1), with true center unchanged. Fixed δ may be arbitrarily small but nonzero; the effect is a fixed positive gap in the given model, not an n-dependent line or pose. Source classes requiring joint wavelength smoothness can use the explicit uniform density/smooth shift example; for nonsmooth known q the generic construction only uses its continuity/strict positivity and does not imply extra wavelength regularity.

With untagged independent wavelengths per true incident, identical full optical intensity gives identical HIT/MISS kernel at every causal pose. A reference with identical independent law or identical conditional kernel adds nothing to distinguish these alternatives. Wavelength tags, different known batch quotas by color, multiple independent spectral outputs, or otherwise linked reference data can break the result. This is not a claim that the same law persists when spectral marks are retained.

## 4. Why this does not undo the finite-shape cases

- **Two fixed subband shapes:** if f_κ=fⱼ within each of the two known spectral supports (no unknown third component) of strictly ordered maximum cutoffs, with positive spectral mass arbitrarily close to each band's maximum, the observed transform is K₋(k) f̂₋(k)+K₊(k) f̂₊(k). Here Kⱼ includes the known spectral average of H_κ exp(−ik·d(κ)) and positive band mass. Only the high K survives in an annulus above the lower maximum. For continuous d, sufficiently near the high maximum all contributing κ are close to it, so after rephasing by its limiting d the integrand has strictly positive real part on positive high spectral mass, and K₊≠0 on an open annulus. Once f̂₊ agrees there, compact source support gives agreement everywhere by real analyticity. Subtract; the same nonzero argument at the low edge determines f̂₋. The actual square W is known and has no open zero set; one may avoid its zeros, or first recover F by continuity from the region W≠0. This is exact deblending, not a finite-noise rate. It assumes actual shared subband shapes; our spectral derivative perturbation is not in that tied class. An exact finite list of known distinct cutoffs is likewise a separate peeling experiment, not the continuum adjoint class.
- **Prior/public scope:** the earlier moderate fixed-width theorem is a one-sided statistical lower for an allowed shape/morphology subclass, not an identifiability assertion for all continuous spectra. A global achromatic source and a fixed measured modulation prior are still distinct. The reciprocal-affine positive result above contrasts with an exact alias for generic non-affine known shifts, at known spectrum and unit optical gain; the key extra `κ⁻¹` centroid row is available from the imaginary cusp, not from a per-color calibration joined to the source. Do not extend this classification to wavelength-dependent throughput of an incident target, arbitrary pupil/apodization, unknown phase, noncompact source tails, arbitrary nondifferentiable shifts, or actual calibration. The existing external HOLD gate is unchanged.

**Human checks:** verify L_r in distribution including κ=r, the precise Fourier shift sign, two band-statement/continuum distinction, q division only where positive, normalized source and reference units, compact positivity and moments before versus after shift, and the actual physical shear pullback. If only the centered/reciprocal-affine proof is admitted, say so and do not generalize exact identification to all known chromatic phases. No simulations, data, artifact staging or independent human verification performed.
