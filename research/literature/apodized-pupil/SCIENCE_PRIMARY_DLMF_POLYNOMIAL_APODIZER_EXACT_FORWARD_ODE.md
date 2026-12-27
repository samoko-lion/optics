# Polynomial radial amplitude pupil: classical Bessel identities and exact clipped OTF ODE

Status: bounded forward-optics literature check and an elementary analytical specialization of verified standard identities. No optical inverse theorem or priority claim. The derivation is independent of a Stieltjes computation, and is provided for static mathematical review. Nothing numerical was run.

## Exact source credit

The held optical primary is A. J. E. M. Janssen, *New analytic results for the Zernike circle polynomials from a basic result in the Nijboer-Zernike diffraction theory*, JEOS: Rapid Publications 6 (2011), 11028, [primary PDF](https://jeos.edpsciences.org/articles/jeos/pdf/2011/01/jeos20110611028.pdf), §1 Eq. (5) and §4 Eqs. (58)–(60), Theorem 4.1. It supplies Zernike transform and pupil cross-basis autocorrelation identities, hence a general finite radial-polynomial forward representation. See the held parabolic-apodizer normalization note for the m=1 gradient-energy reference. Its general basis result is not a claim of a printed identical clipped ODE or an inverse-positive-alias theorem.

The most direct exact classical identities for the present specialization are the authoritative NIST DLMF:

- [10.22.19](https://dlmf.nist.gov/10.22.E19), finite Bessel integral, with real parts of both Bessel order and the cosine-weight parameter greater than −1. After x=sin θ this is the Sonine-type Hankel transform of the radial polynomial taper.
- [10.9.26](https://dlmf.nist.gov/10.9.E26), J_μ(t)J_ν(t)=(2/π)∫_0^{π/2} J_{μ+ν}(2t cos θ) cos((μ−ν)θ)dθ, valid Re(μ+ν)>−1. Equal orders remove the cosine factor.
- [10.22.62](https://dlmf.nist.gov/10.22.E62), discontinuous Weber–Schafheitlin integral ∫_0^∞ t^{μ−ν+1}J_μ(at)J_ν(bt)dt = 0 when 0<b<a, and 2^{μ−ν+1}a^μ(b²−a²)^{ν−μ−1}/(b^ν Γ(ν−μ)) when 0<a≤b, for Re ν>Re μ>−1. This is the directly useful clipped identity, alternatively the corresponding specialization of [10.22.56](https://dlmf.nist.gov/10.22.E56). DLMF annotations attribute the classical integrals to Watson's Bessel treatise (1944); these are established mathematical ingredients.
- [15.6.1](https://dlmf.nist.gov/15.6.E1), Euler integral; note the DLMF displayed function is the regularized (Olver) hypergeometric function, so multiplication by Γ(c) gives the ordinary ₂F₁ used below. [15.10.1–2](https://dlmf.nist.gov/15.10.E1), its differential equation and second local solution.

Bounded searches for OSA/JOSA-type optical polynomial radial apodization, aperture autocorrelation and exact OTF differential equation returned forward autocorrelation/phase apodization and Bessel identities, without a directly verified published copy of the exact specialized ODE below. One must not infer priority from that limitation; the following is a straightforward specialization of old formulas.

## Derivation, fixed known polynomial amplitude

Let m be a nonnegative integer and A_m(x)=(1−|x|²)_+^m on the unit disk, with m=0 interpreted as the indicator of that disk, not the value 0^0 outside. The amplitude is the actual complex field amplitude (here real nonnegative), not intensity transmission. Set d=actual distance between pupil centers in unit radius coordinates, y=d/2≥0 (cutoff-normalized displacement). The normalized full-plane incoherent OTF is

H_m(y) = E_m^{-1} ∫_{R²} A_m(x) A_m(x+2y e_1) dx,     E_m=π/(2m+1).

In the Fourier convention exp(−i k·x), the finite radial Hankel transform by DLMF 10.22.19 with order zero and weight parameter m is

Ahat_m(k)=2π 2^m m! J_{m+1}(|k|)/|k|^{m+1}.

Consequently radial inverse Fourier synthesis of the autocorrelation gives

H_m(y)=2(2m+1)2^{2m}(m!)² ∫_0^∞ J_{m+1}(t)^2 J_0(2yt) t^{−(2m+1)} dt.

Using the product identity 10.9.26 with equal orders, and then 10.22.62 with μ=0,ν=2m+2,a=2y,b=2cos θ, gives the inner integral

∫_0^∞ t^{−(2m+1)} J_0(2yt) J_{2m+2}(2t cos θ) dt
= [cos^{2m} θ/(2 Γ(2m+2))] (1−y²/cos² θ)^{2m+1}

when 0<y≤cos θ, and zero when 0<cos θ<y. The θ=π/2 endpoint is harmless. For fixed y>0 the interchange is absolutely justified: as t→0, J_{2m+2}(2t cos θ)=O(t^{2m+2}) uniformly in θ, so the product integrand is O(t); at t→∞, J_{2m+2} on positive real arguments is bounded, and J_0(2yt)=O_y(t^−1/2), giving integrable O_y(t^−(2m+3/2)). For y=0 use continuity of the literal autocorrelation.

For 0<y<1 this yields the exact real expression

H_m(y)=K_m ∫_0^{arccos y} cos^{2m} θ (1−y²/cos² θ)^{2m+1} dθ,
K_m=2^{2m+1}(m!)²/[π(2m)!].

It is zero for y≥1. At y=0 the integral is ∫_0^{π/2} cos^{2m}θ dθ=π(2m)!/[2^{2m+1}(m!)²], giving exactly H_m(0)=1. For m=0 it reduces to the conventional H_0=(2/π)(arccos y−y√(1−y²)), confirming the factor-of-two convention.

Substitute u=sin²θ and w=1−y², then u=w t. The same expression becomes

H_m(y)=C_m w^{2m+3/2} ₂F₁(m+3/2, 1/2; 2m+5/2; w),
C_m=(K_m/2) B(1/2,2m+2),     0<w<1.

Indeed the Euler integrand after the substitutions is t^{−1/2}(1−t)^{2m+1}(1−w t)^{−m−3/2}; all Euler integral conditions hold. For example C_1=64/(35π); this is a symbolic normalization, not a measured value.

Apply the standard hypergeometric differential equation 15.10.1 with the local solution form 15.10.2. Writing Q(w)=H_m(√(1−w)), the parameters for Q are a'=−m, b'=−2m−1 and c'=−2m−1/2. Since the second solution w^{1−c'}F(a'−c'+1,b'−c'+1;2−c';w) equals the displayed representation up to C_m, it satisfies

w(1−w) Q'' + [−2m−1/2+3m w] Q' − m(2m+1)Q=0.

Now Q'=−H'_m/(2y) and Q''=H''_m/(4y²)−H'_m/(4y³). Multiplying out gives the exact ordinary ODE on 0<y<1:

**y(1−y²) H''_m + ((6m+1)y²−2m) H'_m − 4m(2m+1)y H_m = 0.**

For m=1 this reads y(1−y²) H''+(7y²−2)H'−12yH=0. The corresponding variable d is actual center separation, so one must substitute y=d/2 along with both derivative scale factors if another convention is used.

## Endpoint and clipping guards

At y↑1 from below, F is analytic in w about zero with F(0)=1. In particular H_m=C_m(1−y²)^{2m+3/2}(1+O(1−y²)); differentiation of the analytic factor gives H'_m=O((1−y²)^{2m+1/2}), H''_m=O((1−y²)^{2m−1/2}). For m≥1 all three H,H',H'' tend to zero. The extension by literal zero on y≥1 is therefore C² across the edge and the ODE continues in the real/distributional sense on (0,∞). For m=0 only H and H' tend to zero; H'' has the integrable inverse-square-root edge divergence and the clipping is C¹, not C². In that case the second distributional derivative has no edge Dirac term because H and H' match; use a weak/L¹ derivative reading only, not an extrapolated C² statement.

At y=0 the positive radial argument uses continuity/normalization. For m≥1 the amplitude is in H¹ and the translated correlation has a continuous second derivative in d by its squared Fourier density and finite directional derivative energy. Direct integration gives ∫|∂_1 A_m|² dx=π m/(2m−1), so H_m(y)=1−[2m(2m+1)/(2m−1)]y²+o(y²), and H_m''(0)=−4m(2m+1)/(2m−1). Thus its even real extension is C² at zero (m≥1). For m=0 it has the clear circular cusp at zero and no even C¹ extension. These central assertions are separate from outer-cutoff clipping. The ODE itself on positive y is not a statement about arbitrary analytic continuation through both signs.

The normalization is conditional on the full transmitted image plane. The pupil transmitted energy relative to a unit clear outer disk is 1/(2m+1), a separate gain convention. Applying any spectral scaling, change of pupil state or detector acceptance requires consistent known normalization and exact compact support.

## Boundary of inverse implications

None of these classical identities by itself proves that a signed spectral/spatial differential perturbation has zero actual complete capture law, can be lifted to two positive physical source laws with the required spectral marginals, or changes a specific intrinsic covariance or trace while preserving harmonic moments. Those are separate model-specific inverse claims requiring independent proof and physical scope review. Fixed known pupil, compact support, true incident normalization, and finite/noisy observation distinction remain necessary. No optical inverse claim, priority guarantee, actual photon dose or practical device performance asserted here.
