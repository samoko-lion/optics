# Known chromatic efficiency: exact incident versus throughput-weighted Airy tensor (analytic donor)

**Reviewed scope:** normalized continuous nonnegative target τ, known strictly positive continuous scalar η and known continuous displacement, compact fixed connected positive incident spectrum and uniformly compact independently variable conditionals with strict local baseline reserves. On this broad class the two span guards are necessary and sufficient for exact target aggregate covariance; target-specific isotropy is needed to translate to that target's shear. Negative branch is an existential admissible equal-law pair, not a claim about every source or general calibrated device. Throughput weighting is before window, not conditioned on HIT. No finite-noise or priority claim.

**Analytic classification independently reviewed.** Preserve the previous normalized clear circular Airy pupil family; a fixed known connected positive incident spectrum ν(dκ)=q(κ)dκ on a compact interval I⊂(0,∞); independent unrecorded wavelength per true incident; actual fixed translated square and known registered mean on an open 2D patch. Add a fixed **known scalar wavelength efficiency** η(κ)∈(0,1] positive and continuous and a known continuous displacement d(κ). Color, loss channel, independent source spectral measurements and post-image coordinates are not additional observations. As in the unit-gain proof, admit independently variable conditional spatial profiles with one uniform compact support bound and the actual strictly positive local support reservation for the lower. No data, simulations or real instrument claim.

## Claim and why incident versus throughput need different guards

Put V=span{1,κ⁻¹}. For a desired **pre-optical** normalized weighting τ relative to incident ν, set a=τ/η with τ nonnegative and ∫τ dν=1. For continuous nonnegative τ, on the broad class admitting the positive perturbations below:

**The selected aggregate covariance is exactly identifiable iff a∈V and both coordinates of a d belong to V.** If the selected aggregate intrinsic covariance is isotropic with unknown positive scale, the corresponding determinant-one SPD shear is identified under those conditions, and an admitted physical pair has different actual shear when the condition fails. This concerns the observation map and broad prior, not any narrower spectral tying or radial/fixed-size prior.

- **Incident aggregate:** τ=1. Require η⁻¹∈V and d/η∈V coordinatewise. In wavelength units for the same ideal angular scale κ∝1/λ, reciprocal efficiency must be affine in λ, and displacement can be a quotient of affine functions of λ under the exact gain/shift model. Both functions are supplied and known. Generic independently shaped broadband sources outside this condition have an exact law ambiguity, even at the pure ideal clear-Airy optics model and unlimited repeat dose.
- **Throughput-weighted pre-window aggregate:** τ=η/Z, Z=∫η dν. Here a=1/Z is constant so require only d∈V. This conditional spectral weighting is by throughput **before square capture**, not by observed HIT, which depends on pose and unknown source morphology. If the physical isotropy assumption is on the incident population only, an identified throughput-weighted covariance is not automatically physical incident shear.

## 1. Positive proof, including the extra real cubic jet

As in the unit-gain proof, the real analytic square mean is fixed globally by any nonempty open real 2D patch. Divide the known square transform only near DC, where it has nonzero area. The un-apertured Fourier field is

```
F(k) = ∫ η(κ) H_κ(|k|) exp(−ik·d(κ)) f̂_κ(k) ν(dκ).
```

Let μ̃_κ and M̃_κ be the first and raw second moments after the known shift but before blur. Write ⟨v⟩=∫η v dν. Uniform compact shifted support and κ>0 bounded away from zero allow Taylor expansion uniformly in κ. With C=4/π, D=2/(3π), the normalized Airy OTF is 1−C r/κ+D r³/κ³+O(r⁵) for one-sided r>0 near zero. For any unit e, the relevant coefficients are

```
Re F(re) = ⟨1⟩ − C r⟨κ⁻¹⟩ − (r²/2)eᵀ⟨M̃⟩e
           + r³[D⟨κ⁻³⟩ + (C/2)eᵀ⟨κ⁻¹ M̃⟩e] + O(r⁴),
Im F(re) = −r eᵀ⟨μ̃⟩ + C r² eᵀ⟨κ⁻¹ μ̃⟩ + O(r³).
```

The pure optical real cubic term D⟨κ⁻³⟩ is known, since every conditional profile has unit flux and η and ν are supplied. The remaining real cubic term gives the additional row ⟨κ⁻¹ M̃⟩, alongside ⟨M̃⟩, ⟨μ̃⟩ and ⟨κ⁻¹ μ̃⟩. These are directional spatial **Fourier jets**, not spatial moments of an Airy intensity. Dependence on r>0 matters: odd powers in the real expression come from the radial cusp and are not a smooth extension across signed zero.

If the two guards hold, the following true pre-shift target rows are then exactly available, with known constants and ordinary matrix multiplication:

```
m_τ = ⟨a μ̃⟩ − ⟨a d⟩,
S_τ = ⟨a M̃⟩ − ⟨ μ̃(ad)ᵀ + (ad)μ̃ᵀ ⟩ + ⟨a ddᵀ⟩,
Σ_τ = S_τ − m_τ m_τᵀ .
```

If every true conditional centroid is supplied independently, the displacement correction in S_τ is known and the a d guard is unnecessary when a∈V; the second-derivative efficiency obstruction below still preserves every conditional centroid. No global spectral unmixing, covariance finiteness of the PSF, division at non-DC zeros, or finite-noise recovery is asserted.

## 2. Common exact null, and necessity when the efficiency guard fails

For each r=|k|, the earlier clear-Airy cutoff ODE holds in κ distributionally:

```
L_r H_κ(r)=0,   L_r=κ(κ²−r²)∂_κ²+(2κ²−3r²)∂_κ,
L_r* b = A₀+r² B₀,   A₀=(κ³ b)″−(2κ² b)′,   B₀=−(κb)″+(3b)′ .
```

Here b is any real smooth compact interior spectral bump. There is no cutoff atom in the second derivative because H and its first κ derivative are continuous through κ=r. Let χ be smooth, centered, even, compact and unit mass. For any fixed real constant-coefficient spatial derivative operator T with zero mass action, put s_κ=x₀−d(κ) and perturb the true unit conditional density by ε times

```
δf_κ(z) = (q(κ) η(κ))⁻¹ [
     A₀(κ) Tχ(z−s_κ) + B₀(κ) (−Δ)Tχ(z−s_κ) ] .
```

On the compact spectral support qη is bounded below. The pre-optical translation exp(−ik·s_κ) with the supplied physical exp(−ik·d(κ)) becomes exp(−ik·x₀) independent of κ. The physical factor qη cancels; Fourier transformation in z makes the rest a fixed multiplier times ∫H_κ(r)L_r*b dκ=0 **for every k**. Same raw optical intensity over the plane, hence the full equal square law and unchanged independent point law, for any ε small enough for positivity. Spectral ν remains fixed, and each conditional mass is unchanged.

The common DC auxiliary identity is that annihilating all A₀ tests forces h∈V: if ∫h A₀=0 for all compact interior b, then L₀h=κ(κ² h′)′=0 distributionally on the connected interval, so h=h₀+h₁/κ. If h∉V there is a local compact spectral bump with ∫h A₀≠0. No differentiability of η or d beyond the stated conditions is required to obtain these weak equalities.

**Case 1: a∉V.** Choose b with ∫a A₀≠0 and T=∂_E²−∂_N². Each perturbed conditional first moment is zero, as is its mass. The conditional second-moment change before weighting is 2 A₀ diag(1,−1)/(qη) times ε; the order-four term and translations do not affect it. Thus true target covariance changes by

```
2 ε diag(1,−1) ∫ a(κ) A₀(κ) dκ ,
```

a nonzero trace-free update at unchanged centroid and flux. This gives different aligned physical shears on a strict aligned baseline, independent of the shape of d. **Known nontrivial efficiency can cause exact incident ambiguity even at d=0.**

**Case 2: a∈V but some component of a d∉V.** Choose b so m_* = ∫A₀ a d dκ is nonzero and use T=∂_u, directional derivative. The perturbed conditional first moment is −A₀ u/(qη) times ε, but true weighted aggregate centroid perturbation vanishes because ∫a A₀=0. Its true covariance change is ε(u m_*ᵀ+m_*uᵀ); the x₀ term vanishes by the same identity and the third-order correction contributes no second moment. Choose u⊥m_* for a trace-free nonzero SPD update, or u=(m_{*,E},−m_{*,N}) for a diagonal aligned update with varying allowed trace. No equality of η-weighted and incident centroid corrections was assumed.

**Positive realization, shear and resource.** In either case choose a small active spectral interval witnessing the weak nonzero functional, x₀=d(κ₀), and χ so all s_κ-supported derivative bumps there fit inside one strict positive baseline disk by continuity of d. Outside that interval the perturbations are zero; global common overlap at all wavelengths is not needed. Take ε fixed sufficiently small for nonnegativity, exact conditional unit masses, compact support in the prior with slack, and positive Σ. Since bumps are strictly interior the post-shear support can remain exactly that of the baseline. In each world lift the physical shear by A=Σ_τ^(1/2)/(det Σ_τ)^(1/4), and pull back every conditional profile by its own same-world A⁻¹, which gives aggregate intrinsic covariance (det Σ_τ)^(1/2)I and respects the existing support/shape slack. Isotropy here is for the stated target weighting; no extra wavelengthwise or fixed-exact-size prior. Both worlds share the incident spectral law and throughput metadata, and all poses see identical true HIT/MISS. Equal point marginals alone are not enough under different coupling; independent same point law or same conditional kernel is the stipulated comparison. This construction remains an exact law obstruction if n is arbitrarily large, not merely a one-sided statistical lower.

## 3. Two separating synthetic logical examples

- On κ∈[1,2], η=1/κ, d=0 obeys physical 0<η≤1. Incident a=κ is not in V so incidence covariance/shear has an exact law alias. Throughput-weighted a=1/Z and d=0 do satisfy the conditions.
- On the same interval take η=κ/(1+κ) and d=v/(1+κ) with known fixed v≠0. Incident a=1+1/κ, a d=v/κ, so the true incident tensor is identified through the real cubic and imaginary jets. In contrast d∉V; the throughput-weighted covariance under independently variable profiles has an exact alias. A physical shear inference from the latter covariance still needs the appropriate throughput-weighted isotropy prior.

**Review gates:** check the expansion coefficients/signs at r>0, the known constant real cubic subtraction, exact adjoint formula and distributional kernel, conditional mass and second moment of trace-free derivative branches, and the target-specific aggregate shear lift. A merely known passband is not a guarantee of the algebraic guard. No inference for efficiency zeros or efficiencies lacking local positivity/regularity, arbitrary pupils, unbounded shape/phase, hidden fixed per-color batch quotas, spectral marks, a matched point that reveals morphology, strictly tied wavelength shapes, survey calibration, or finite-sample conditioning. Existing external calibration HOLD unchanged. No new data, optics runs, repository action or human sign-off performed.
