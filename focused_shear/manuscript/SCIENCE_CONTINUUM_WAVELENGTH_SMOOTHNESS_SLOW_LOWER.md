# Arbitrarily slow fixed-tag recovery within uniform wavelength-smooth source priors

**Reviewed scope:** Actual fixed irregular h per prescribed rate and all sufficiently large n, fixed admitted source C^{k,α} bounds or one uniform C∞ sequence or joint Gevrey σ>1. Common compact intrinsic bound not identical exact support; analytic σ=1 excludes localized bump proof only. No universal h or finite nonzero floor.

**Analytic donor, pending independent scope and proof audit.** Extension of the fixed irregular-tag all-n donor, with the same actual incident categorical experiment and no new test or optical evaluation. Exact identification, when stated jointly with the lower, uses the separate irregular-tag Volterra result.

## Claim and precise admissions

Keep the fixed known uniform positive spectrum on I=[a,b], the known shift d(κ)=(κ⁻²,κ⁻⁴), clear Airy and the native translated square. Science conditionals are positive on an interior spatial reserve, normalized and supported in a common compact set; the common intrinsic center and isotropic aggregate tensor with strictly positive size floor are enforced. Permit band-dependent shape and centroid. Restrict the intrinsic conditional profiles further to any one of the **fixed, uniform** classes below:
1. a C^{k,α} envelope in κ, for any fixed finite k≥0 and 0≤α≤1 (α=0 means C^k, not a seminorm);
2. a C∞ class with one fixed derivative-bound sequence;
3. a Gevrey envelope of order σ for any fixed σ>1, namely sup_{κ,z}|∂_κ^j f(κ,z)|≤M A^j(j!)^σ for every integer j≥0.

There exist regular positive baselines and such compact support/regularity envelopes, all independent of the target rate. The construction also fits an already specified envelope when the chosen baseline is admitted with a strict margin in its relevant norm, and the source class allows perturbations inside that margin. It does not purport to fit a class with no slack, a prescribed equality constraint on every conditional shape, or an arbitrary fixed sequence of derivative bounds. In each of these classes, for every prescribed decreasing r(n)→0, a single fixed known monotone calibrated tag, bounded away from 0 and 1 and optionally log-Lipschitz, has minimax Euclidean shear RMSE/r(n)→∞ over the actual bounded-pose adaptive true incident observations. Identical independently paid point laws factor out. The tag may depend on the prescribed rate, not on the sample, realized counts, or n. The lower is not uniform over arbitrary fixed tags.

## Exact signed direction and norm scaling

Write ρ_m=2^-m and u=(κ−a)/(b−a). The earlier exact ordinary Airy alias places a nonnegative cutoff test b_m(κ)=B(u/ρ_m) inside a+((b−a)ρ_m/4,3(b−a)ρ_m/4), with fixed B smooth, supported in (1/4,3/4), nonzero. Its adjacent ordinary/partial-tag Fourier null perturbation is

```
Ψ_{m,κ}(z) = q⁻¹ [A_{0m}(κ)+A_{1m}(κ)(−Δ_z)] ∂_{e_m}χ(z−c(κ)),
c(κ) = E_ν[d]−d(κ).
```

where A_{0m}=(κ³b_m)''−(2κ²b_m)', A_{1m}=−(κ b_m)''+3b_m', q=(b−a)^−1, and e_m is a unit vector. Thus each coefficient is a fixed linear combination, with polynomial weights on a compact interval, of b_m and its first two κ derivatives. The ordinary Airy adjoint cancellation holds identically for this direction, independent of its amplitude or smoothness bound. The aggregate preoptical trace-free tensor gap for the two perturbation signs is proportional to t_m v_m, where

```
v_m = ∫ b_m(κ)(2/κ,12/κ³) dκ,     c₁ ρ_m ≤ |v_m| ≤ c₂ ρ_m.
```

Use e_m⊥v_m, preserving both aggregate center and common observed trace exactly. The reduced-shear gap is at least c_3 t_m ρ_m for every positive amplitude t_m which keeps the uniformly bounded positive baseline and covariance reserve; constants do not depend on m.

The fixed post-shear baseline is φ(z−c(κ)), with φ strictly positive on the support of χ and its derivatives; φ and χ are compact smooth bumps, and χ is centered with unit integral. The two worlds add ±t_m Ψ_{m,κ}. For a fixed spatial derivative cutoff, polynomial product and κ-chain rules give

```
||∂_κ^j Ψ_m||∞ ≤ C_j ρ_m^(−2−j).
```

The same holds in a fixed spatial L¹ or C^r norm, with changed fixed constants, since support is uniform. For Hölder exponent α∈(0,1], use the minimum of twice the j=k sup bound and the j=k+1 Lipschitz bound times |κ−κ'|. Dividing by |κ−κ'|^α gives the seminorm bound C_{k,α}ρ_m^{-2-k-α}; at α=1 use the derivative directly. Taking t_m=ε ρ_m^{2+k+α} gives a uniformly O(ε) perturbation in the fixed C^{k,α} norm, and every gap is at least c ε ρ_m^{3+k+α}. For C∞ alone, take t_m=ε ρ_m² exp(−1/ρ_m). The elementary inequality e^{-1/ρ_m}ρ_m^{-j}≤j! gives `sup_m ||t_m ∂_κ^j Ψ_m||≤ε C_j j!` simultaneously for every j. The same ε works for all j against the chosen sequence; no claim that it achieves an arbitrary preassigned infinite sequence.

For both cases true intrinsic profiles are obtained by pulling back with the respective determinant-one SPD S_m from the aggregate post-shear covariance, not by declaring the post-shear conditional to be intrinsic. The matrices stay in one compact positive definite neighborhood and are constant in κ. Since S_m−S_0=O(t_m|v_m|), the baseline change caused by pullback is uniformly O(t_m|v_m|) in every fixed C^{k,α} norm (κ derivatives and one spatial derivative of the baseline evaluated on a common compact set; the κ Hölder seminorm can use one further derivative). Compact intrinsic support expands by only a fixed bound on S_m^{-1}. Positivity and band flux persist since det S_m=1.

## Gevrey envelopes arbitrarily close to the analytic threshold

Fix σ>1 and choose 1<β<σ, then P=1/(β−1). Pick the compact cutoff bump B and the compact spatial φ,χ of Gevrey order β. One explicit brick is the product of x↦exp(−x^{-P}) on x>0, extended by zero, and its reflection across the desired interval; products over two spatial coordinates are permitted, normalized and chosen centered with strict positivity reserve. For completeness, on the complex disk |z−x|≤c_P x about any real x>0 choose c_P>0 so the principal branch satisfies Re z^{-P}≥c'_P x^{-P}. Cauchy's estimate gives j!(c_P x)^{-j} exp(−c'_P x^{-P}). Maximizing the x-dependent factor yields ≤C^{j+1}(j!)^{1+1/P} using (j/e)^j≤j!, with the estimate at j=0 direct. Derivatives tend to 0 as x↓0, so the zero extension is smooth and has the same bounds. Products preserve this order by Leibniz. A radially symmetric bump is not needed for this spectral-bound argument: centered compact products with equal coordinate factors have scalar spatial covariance, and the determinant-normalizing shear pullback is what enforces aggregate tensor isotropy. The post-shear baseline can also be chosen radial if desired.

On the closed positive cutoff interval the shift c is real analytic and `||c^{(j)}||≤C A_0^j j!`. Composition of a fixed spatial Gevrey-β bump (or any of its finitely many spatial derivatives) with z−c(κ) has κ derivative norm ≤C A_1^j(j!)^β uniformly in z. An explicit proof divides the jth derivative by j!: Taylor chain coefficients with p positive derivative orders summing to j are bounded by A_0^j (C')^p(p!)^{β−1}, with at most binom(j−1,p−1) such terms. Bound p!≤j! and sum the binomial factors. This works for all S in a fixed compact SPD neighborhood, and after one S derivative, which adds only a fixed spatial derivative and a bounded coordinate on the common compact support. Fixed extra derivatives of B up to order two, or of χ up to order three, change constants only. The dilation factor ρ_m^-1 in each low-order derivative then gives the uniform bound

```
||∂_κ^j Ψ_m||∞ ≤ C ρ_m^(−2) (A₂/ρ_m)^j (j!)^β.
```

and the same bound after pulling through S_m. Indeed Leibniz uses binom(j,p)(p!)^β((j−p)!)^β≤(j!)^β, absorbing at most a geometric sum into A_2.

Let d_*=σ−β>0, and fix any geometric envelope scale A_*>0. Put

```
X_m = (A₂/(A_* ρ_m))^(1/d_*),     t_m = ε ρ_m² exp(−d_* X_m).
```

For all j, (X_m^j/j!)^{d_*}≤e^{d_*X_m} by the exponential series, so dividing the derivative estimate for t_m Ψ_m by A_*^j(j!)^σ gives ≤C ε, uniformly in j and m. The baseline and its derivative in S are uniformly bounded in the same order-σ norm because their strictly smaller order β leaves factorial slack against any fixed A_*. Hence when pulling back through S_m the change of baseline is also O(ε) in this norm. Fix ε>0 small once for positivity, support, tensor size, and the desired slack. In particular the genuine gap remains ≥c ε ρ_m³ exp(−d_* X_m)>0 for each m; no uniform positive lower on the gaps is claimed. The envelope M,A_* and the entire countable family of pairs are fixed independently of r and the later tag weights.

## Why the qualitative lower still beats any requested rate

Let γ_m>0 be any certified lower on the physical gap using the amplitude of the chosen class; it may shrink as fast as the Gevrey bound above. The first m dyadic cusp layers are exactly constant on the support of B(u/ρ_m), so they preserve the exact ordinary alias for both hit labels. Choose increasing integers N_m with r(N_m)≤γ_m/(4m), and set all calibrated cusp weights once to ω_k=2^-k/(16√N_k). For each block N_m≤n≤N_{m+1}, the tail of h beyond those constant layers is ≤(16√N_{m+1})^-1. The earlier true incident KL proof gives ≤32n times the squared tail: the common ordinary hit and equal MISS are exact, each actual hit label has probability at least 1/4 of its common hit total, and full adaptive conditioning uses one point/science trial per incidence. Matching point observations add zero KL. Thus TV≤1/4 and minimax shear RMSE≥γ_m/4≥m r(n) throughout the block. All stages use one fixed h and one fixed regular source class. Regularity makes γ_m smaller but does not require a minimum size of the subsequent strictly positive cusp coefficients. The exact non-Lipschitz property of the calibrated tag persists at every dense knot.

## Analytic boundary of this proof

A nonzero κ-localized cutoff bump does not exist in a real-analytic wavelength class. More directly, if both proposed fixed-position conditional densities are real analytic in κ on the connected interval, their pointwise differences are analytic and cannot be supported on a shrinking subinterval: vanishing on a nonempty exterior open interval forces zero everywhere. Constant shear pullback does not evade this identity theorem. Thus the particular exact localized perturbation/remainder proof gives no rate result on a genuinely analytic or other quasianalytic spectral source class. This is **not** a conclusion that analytic classes restore a parametric rate, that all spectra are analytic, or that another nonlocalized analytic construction cannot give a lower. Finite C^k, fixed C∞ bounds and every strictly nonanalytic Gevrey order above remain covered under the named admissions.

### Joint spatial–spectral version of the same Gevrey envelope

The Gevrey argument also gives a fixed joint envelope sup|∂_κ^j ∂_z^α f|≤M A_*^(j+|α|)((j+|α|)!)^σ, if desired, with changed fixed constants. In the Taylor chain estimate after a spatial derivative of order l=|α|, the p-term contains (p+l)!^β/p!, bounded by (j+l)!^β/j! since the ratio is nondecreasing in p for β≥1. Uniform S and a single S derivative only change geometric constants. In Leibniz, binom(j,p)≤binom(j+l,p) gives the same total-order factorial bound; scaling B contributes at most ρ_m^(−j−2), which is no larger than ρ_m^(−j−l−2). Apply the preceding exponential-series absorption with total order j+l instead of j. Thus the same selected amplitude scheme (now using the joint A₂ constant) and the same statistical proof apply to a joint spatial–spectral Gevrey class. An L¹-in-z envelope follows as well from the uniform intrinsic compact support. No such joint envelope is needed for the simpler finite wavelength-derivative statement.
