# A fixed calibrated Hölder tag can make exact chromatic shear recovery arbitrarily slow

**Reviewed scope:** each prescribed eventually positive nonincreasing vanishing rate r has its own one fixed calibrated probability h, independent of n, with globally 1/2-Hölder or log-Lipschitz behavior and no locally Lipschitz interval, exact law injective by the separate audited result. On the same admitted fixed broad positive compact source class, actual n-shot adaptive minimax RMSE/r(n) grows without bound at all large n; no uniform nonvanishing floor, no simultaneously all-rates h, and no hardware or practical dose. All point records are identical independent factors or conditional kernels.

**Analytic donor, subsequently independently reviewed.** Finite incident-shot lower proved below. Combining it with the separate exact Volterra theorem requires that theorem's independent acceptance; the testing proof does not use the Volterra argument or the smooth one-tag cofactor theorem. No measured data, run, or realized hardware is involved.

## Statement and observation law

Fix a positive cutoff interval I=[a,b], a<b, the uniform probability ν(dκ)=q dκ on it, and the known signed shift d(κ)=(κ^{-2},κ^{-4}). Assume unit incident gain, clear incoherent Airy, and the same true translated square aperture as in the continuum model. Science conditionals are nonnegative normalized profiles with uniform compact support; the aggregate intrinsic distribution is centered and tensor-isotropic with a positive strict size floor, but band-dependent shapes/centroids are permitted. The profile class can be fixed with one uniform positivity reserve on the perturbation region, common compact support and strict size/parameter bounds, independently of the rate or tag below. The constructed source subfamily, chosen once, is smooth in κ and spatial position within each member; no uniform bounds of all spectral derivatives are asserted.

Each science photon pays one incident trial, a pose may be chosen by any common causal policy, and the result is tagged HIT, complementary HIT, or true pooled MISS. At κ the tag is Bernoulli with calibrated h(κ), independent of position conditional on κ; it classifies the hit and does not create another photon. For every prescribed eventually positive nonincreasing rate r(n)→0 there is a **single fixed known h**, monotone, 1/2-Hölder, with 1/2≤h≤9/16 and no locally Lipschitz a.e. representative on any interior interval, for which the minimax Euclidean shear RMSE is ≥r(n) for every sufficiently large n. In fact the ratio can be made divergent. The infimum can include every n-shot causal pose policy and estimator, and any accompanying independent same-law point data; no rate-dependent source prior, finite reference approximation, or per-n retuned tag is used. If the exact irregular-tag theorem is invoked, this same h identifies the full conditional source laws given exact continuous square means on any open 2D patch. There is no contradiction: the distributions only approach equality at finite precision.

## 1. Exact ordinary aliases supported in a shrinking cutoff interval

Let ℓ_m=(b−a)2^{-m}, m≥1. Fix a nonnegative nonzero B∈C_c^∞((1/4,3/4)); set b_m(x)=B((x−a)/ℓ_m), x=κ. This is supported inside (a,a+ℓ_m). Write w=|k|². As a function of cutoff x the Airy OTF H_x(|k|), zero for x≤|k|, satisfies
[
[L_w H](x)=x(x^2-w)H''(x)+(2x^2-3w)H'(x)=0
]
as a distribution on the positive cutoff axis. For x>|k| one differentiates the Airy overlap to obtain H'=(4/π)|k|x^{-2}√(1−w/x²), which obeys the displayed equation. At a positive edge H=O((x−|k|)^{3/2}), H'=O((x−|k|)^{1/2}), with both zero to the left, and H'' is locally integrable without a delta. At k=0, H=1. Thus compact-support integration by parts gives
[
int H_x(|k|)(A_{0m}(x)+w A_{1m}(x)),dx=0,quad
A_{0m}=(x^3b_m)''-(2x^2b_m)',quad
A_{1m}=-(xb_m)''+3b_m'.
]
In particular ∫A_{0m}=0. With the stated d, another integration by parts gives the vector
[
v_m=int A_{0m}(x)d(x)dx
    =int b_m(x)(2/x,12/x^3),dx,qquad
|v_m|ge (2/b)ell_mint B>0.
]
Also sup_x(|A_{0m}|+|A_{1m}|)≤C ℓ_m^{-2} for the fixed a,b,B. All constants are independent of m.

For actual positivity choose a fixed compact smooth centered radial density φ, positive on a closed neighborhood of the support of a fixed compact smooth centered unit-mass bump χ. Put c(x)=E_ν[d]−d(x). The common baseline before the optical shift and after the true shear is ρ_{0,x}(z)=φ(z−c(x)). Choose a unit vector e_m perpendicular to v_m and define the signed perturbation
[
psi_{m,x}(z)=q^{-1},[A_{0m}(x)+A_{1m}(x)(-Delta_z)],
                     partial_{e_m}chi(z-c(x)).
]
The two conditional preoptical densities are ρ_{m,±,x}=ρ_{0,x}±t_m ψ_{m,x}, with t_m=t_0 ℓ_m² and a fixed sufficiently small t_0>0. Every conditional flux is one and both densities are nonnegative: all signed terms lie inside one translated compact strict positivity region and the unscaled sup is ≤C' ℓ_m^{-2}. The total centroid is unchanged because only ∂χ can contribute to a linear moment and ∫A_{0m}=0. Moments and supports are uniformly bounded and the baseline covariance has positive eigenvalue reserve. Taking t_0 smaller if needed puts all perturbations within fixed strict operator/size and compact support admissions. The post-phase shifted perturbations have a common spatial center c(x)+d(x)=E_ν[d]; in Fourier space their common factors are i(k·e_m) χ̂(k) exp(−ik·E_ν[d]), taking χ centered. The adjoint identity therefore makes the ordinary broadband full optical images identical, hence every true square HIT probability and MISS are identical. This is not an approximate or finite-pose cancellation.

The aggregate preoptical tensors are Σ_{m,±}=Σ_0±t_m(e_mv_m^T+v_me_m^T), using the sign from integrating ∂χ against zz^T; the Laplacian derivative contributes zero to quadratic moments. Their trace T=tr Σ_0 is common. For each world set S=(Σ/√det Σ)^{1/2} and pull every conditional density back through S. This is an actual common determinant-one SPD shear of an aggregate intrinsic centered isotropic tensor √det Σ I, with a uniformly positive floor and a uniform intrinsic compact support guard; no equality of individual band centroids or exact fixed intrinsic size is imposed. In the standard two-component reduced shear chart,
[
D(Σ)=((Σ_{11}-Σ_{22}),,2Σ_{12})/T=2g/(1+|g|^2).
]
The forward map has Jacobian operator norm at most 2 on |g|<1. Since e_m⊥v_m, the D gap is 4t_m|v_m|/T. Therefore the actual shear gap satisfies
[
Delta_m=|g_{m,+}-g_{m,-}|ge 2t_m|v_m|/T ge c_0 2^{-3m}
]
for one c_0>0 fixed before choosing the rate or tag. The alternatives vary with m, as permitted for minimax lower bounds in a fixed source class. A fixed additional finite-order κ-derivative guard, if needed, can instead be preserved by reducing t_m by the corresponding power of ℓ_m; the argument only needs a fixed positive geometric gap sequence, not its particular cubic exponent.

## 2. One fixed calibration with tiny tails on an entire sequence of resolution blocks

Use u=(x−a)/(b−a). For k≥1, define the kth dyadic cusp layer
[
G_k(u)=2^{-(k-1)}sum_{i=1,3,ldots,2^k-1}(u-i,2^{-k})_+^{1/2}.
]
Each layer is nondecreasing, bounded by 1, and has 1/2-Hölder seminorm at most 1. Choose strictly increasing integers N_m→∞ beforehand so r(N_m)≤(c_0/(4m))2^{-3m}, and then define the single response law
[
h(x)=	frac12+sum_{kge1}omega_k G_k(u),qquad
omega_k=rac{2^{-k}}{16sqrt{N_k}}.
]
It is uniformly convergent, monotone, and 1/2-Hölder with the stated range. Each dyadic cusp enforces an unbounded right difference quotient, since all other terms are nondecreasing. The dyadic knots are dense, so there is no interval where h is Lipschitz. A locally Lipschitz a.e. representative would coincide with the continuous h there because ν has positive density, so none exists. The kth weight is positive, however small; regularity is not inferred from amplitude alone.

Let h_m be the partial sum through level m. All its cusps are at u≥2^{-m}; hence h_m=1/2 on the support of the signed cutoff perturbations, exactly. Outside that support the two profiles coincide. The ordinary exact alias from §1 consequently gives equality for *both* hit labels under the auxiliary h_m and for pooled MISS. The calibrated experiment always uses h, not h_m. Its tail obeys
[
	au_m=|h-h_m|_inftyle sum_{k>m}omega_k
                 le 1/(16sqrt{N_{m+1}}).
]

## 3. True incident KL, full adaptive histories, and all-n conclusion

At an arbitrary pose let p be the common ordinary HIT probability of the two worlds. If p=0 the conditional outcomes agree. Otherwise the tagged-hit difference under h is bounded by 2τ_m p: subtract the identically matching partial-tag integral and bound the absolute difference of the two nonnegative conditional hit responses by their sum before integrating. The opposite signed difference occurs in the complementary HIT and the actual MISS is exactly equal. Both hit cell probabilities in either world are at least ηp, η=1/4, independent of pose or whether p is tiny. Accordingly the conditional KL, bounded by χ², is at most
[
2(2	au_m p)^2/(eta p)le32	au_m^2.
]
The equality of MISS allows a zero MISS cell if applicable. No arbitrary positive floor for a native or off-axis cell is assumed.

Condition on the same realized history before each choice. The policy makes the same pose kernel in both worlds, so the KL chain rule charges at most 32τ_m² per paid science incidence. An exact matched point stream uses the same q, d, clear Airy, h, frame and incident/reference rules in both worlds. Its conditional observation law at the same pose is therefore equal, for independent matched reference or interleaved reference choices under the same causal policy, and contributes zero divergence. It supplies no world-dependent side information.

For all N_m≤n≤N_{m+1}, KL≤1/8 and TV≤1/4 by Pinsker. The nearest-shear two-point decision test gives squared minimax risk at least Δ_m²(1−TV)/8, hence RMSE≥Δ_m/4≥m r(N_m)≥m r(n). These tests apply to all policies and estimators at each n using the same h, and cover every large n by adjacent blocks. The quantifier is “for each prescribed rate there exists one fixed calibrated tag”; it is not one tag literally violating every possible vanishing sequence, nor a claim of a dose for a given instrument. For example, taking N_m=2^(2^(2^m)) directly gives a single specified law and RMSE ≥c/(log log n)^3 for all sufficiently large n by the block bound, without a prescribed-r recursion.

This result rules out a rate depending only on a common upper 1/2-Hölder constant, positivity of h, and its qualitative nowhere-Lipschitz exact-observability property. No physical filter implementation, uniform recoverability over narrower coupled morphologies, uncalibrated tag, unknown point mismatch, or optimal rate is claimed. Exact observability should be invoked only under the separately audited clear-Airy Volterra hypotheses (continuous open-patch means, fixed known ν and phase, and uniformly compact source conditionals).

### Optional regularity refinement, without changing the proof

The square root in each dyadic layer is not required. Any fixed nondecreasing concave continuous cusp `ϑ:[0,1]→[0,1]` with ϑ(0)=0 and ϑ(t)/t→∞ as t↓0 gives the same theorem. Concavity implies `|ϑ(s)−ϑ(t)|≤ϑ(|s−t|)` by decreasing increments, so the resulting fixed h has global modulus at most `(Σω_k)ϑ(|x−x'|/(b−a))`. At every chosen knot the positive cusp still forces an unbounded right secant, and all partial tags retain the same exact left-edge plateau. For instance ϑ(t)=t(1−log t) yields one nearly Lipschitz, log-Lipschitz tag (in particular globally Hölder of every strict exponent below one) with any prescribed all-n slow lower as above. An arbitrary fixed concave modulus of this kind works, so the slow-rate example is not due specifically to a square-root regularity exponent. No claim is made for Lipschitz tags with no locally smoother interval.
