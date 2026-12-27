# Exceptional contact: finite TV Taylor closure and actual raw-iid confidence fibers with a factorial ambiguity limsup

**Archive v122 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**Author compactness/confidence candidate for independent review.** Extends the audited finite-angular-mode exact-law factorial ambiguity cap to a qualitative approximate-fiber statement on a source class with common finite-order endpoint derivative bounds. A weak limit need NOT remain TV-C^k. Instead its one-sided finite TV Taylor remainder survives, and this suffices for the *same* exact contact multiplicity. Actual iid raw HIT confidence plus compactness gives a uniformly covered outer fiber whose diameter limsup is at most the exact factorial cap. No explicit modulus in raw error, convergence rate to the cap, sharp equality, noisy component continuation, or execution.

## 1. Exact fixed geometry and source prior

Use Lower's fixed exceptional hard-annular model:
    rho=√2−1, c=1/rho, ell=(1−rho)/2, u=(1+rho)/2, u/ell=c,
    B1=[1,c], B2=[c²,c³], a=t_*=ell/c=u/c²>0 .
Known positive continuous normalized q on I=[1,c³], fixed true unit admitted gain, known zero displacement, fixed normalized hard-annular pupil and actual registered square. Actual union HIT T on B1∪B2, complement HIT O, true pooled MISS; one outcome at recorded pose per charged true opportunity. True conditional source probabilities μ_s are independently measurable on the common compact disk K_R={|x|≤R}; true spectrum fixed. Denote an admitted world by its joint probability θ(ds,dx)=q(s)ds μ_s(dx). Group masses m_i=∫_(B_i)q(s)ds>0 are fixed and known.

For a pair write M_i(s)=q(s)(μ_s^+−μ_s^−), Γ_i=∫_(B_i)M_i(s)ds. The accepted exact angular finite-order theorem is
optics_hard_annulus_exceptional_contact_finite_TV_Ck_angular_mode_divisibility_and_compact_source_DC_Hermite_factorial_ambiguity_bound_20261224.md .
It assumes one-sided TV-C^k of a chosen angular projection of the effective difference at either actual contacting endpoint and exact complete union-field equality, then derives signed roots of multiplicity r=k+3 and compact-support Hermite bounds. Parent reports mathematical PASS; this note adds a distinct closure and confidence argument.

Fix a nonempty source class Θ under the model. For each angular mode m of interest (one, or the finite set 0,1,2), fix integer k_m≥0, common inward endpoint interval length h0>0 inside both bands, and finite derivative envelopes B_(m,j) for 0≤j≤k_m. **Uniform pairwise assumption:** for every two worlds in Θ and every chosen mode m, at least one of the two actual contacting spectral endpoints admits a representative
    N_m(x)=P_m M_i(s_i*+σ_i x),  0≤x≤h0,
with one-sided TV-C^(k_m) and derivative TV norms through k_m bounded by B_(m,j). Here (s_1*,σ_1)=(c,−1), (s_2*,σ_2)=(c²,+1). The endpoint may depend on the pair/mode; there are only two possibilities. This assumption follows, for example, from a class with a common endpoint and uniform projected effective derivative envelopes relative to one fixed admitted reference, or uniform individual effective TV bounds where applicable. It is an actual extra uniform condition on the effective differences, not supplied by mere finite C^k without shared radius and derivative bounds. It does not require q itself differentiable. For k_m=0 the bounded TV difference already suffices for the contact order; no uniform continuity condition is necessary in the closure below.

The angular projection is the earlier accepted bounded weak/product-measure integral
    P_m μ=(1/(2π))∫_0^(2π) e^(imθ) (R_θ)_# μ dθ .
It preserves support in K_R and ||P_m μ||_TV≤||μ||_TV for possibly complex measures. It is weak-* continuous on finite measures on K_R: its adjoint sends any continuous test f(x) to the continuous rotation-averaged function (1/(2π))∫e^(imθ)f(R_θ x)dθ. Uniform continuity of f on the compact rotated disk and dominated integration justify this, not an assumption of TV continuity of the rotation curve.

## 2. Compact joint-law closure and the surviving finite TV Taylor property

Let Kbar_Θ be the weak closure of Θ in probabilities on the compact product I×K_R, with fixed first marginal q(s)ds. This is a compact metrizable space: probability measures on compact metric support are weakly relatively compact; the fixed marginal condition is closed. Every limit again is a nonnegative probability with the fixed marginal, so disintegrates into measurable unit conditional probabilities supported on K_R. No spectral TV-C^k closure assertion is made.

For any two limit worlds in Kbar_Θ we now show, for each designated mode m, the following *weaker closed-limit property* at one contacting endpoint:
    N_m(x)= Σ_{j=0}^{k−1} x^j A_j + E_m(x) a.e. 0<x<h0,
    ||E_m(x)||_TV ≤ B_k x^k/k!,                             (1)
where k=k_m≥1, the A_j are fixed finite complex measures on K_R with norms ≤B_j/j!, and the usual mode indices on B are suppressed. There need not be an actual kth derivative, or even strong TV C^k regularity, of this limit representative. For k=0 the property is simply ||N_m(x)||_TV≤B_0 a.e. (or the automatic fixed q bound).

Proof: approximate the pair of limit worlds by sequences in Θ. For the chosen m select a subsequence on which their admissible endpoint i is constant (two choices; finite-mode simultaneous subsequence if needed). Each pair's effective projected TV-C^k difference has Banach-valued Taylor expansion to order k−1 at inward x=0 with integral remainder:
    N_(m,n)(x)=Σ_{j=0}^{k−1}x^j A_(j,n)+E_(m,n)(x),
    A_(j,n)=N_(m,n)^(j)(0)/j!,
    ||E_(m,n)(x)||_TV≤B_k x^k/k! .
All bounded endpoint coefficient measures have weak-* converging subsequences because C(K_R) is separable and compact support/TV bounds give weak-* sequential compactness. Denote the finitely many limits by A_j; their TV norms inherit the bounds. This avoids any Banach-TV compactness assumption on full spatial densities.

The corresponding projected joint signed effective difference measures in x and X converge against products of continuous spectral tests φ(x) and continuous spatial tests f(X): restriction to the fixed inward endpoint interval is weakly continuous along the original joint sources since the fixed spectral marginal has no boundary atoms; the angular spatial projection is weak-* continuous as shown above. More explicitly any boundary restriction can be approximated by a continuous spectral cutoff differing only on arbitrarily small fixed-marginal boundary neighborhoods, uniformly across all worlds. The same reasoning includes the affine reflection x↔s_i*+σ_i x. The limit threshold-weighted conditional effective signed difference disintegration is defined a.e. in x, as before.

For any such continuous tests,
    |∫_0^h0 φ(x) <E_(m,n)(x),f> dx|
       ≤ (B_k/k!) ||f||_∞ ∫_0^h0 |φ(x)| x^k dx .
Pass to the weak limits of the joint measures and of A_(j,n). The identical inequality holds with E_m(x)=N_m(x)−Σ x^j A_j. For each fixed f, by density of continuous scalar tests in L¹ on this finite interval the inequality implies the a.e. scalar bound |<E_m(x),f>|≤(B_k/k!)||f||∞ x^k (use complex phase tests if needed). Intersect the full-measure sets for a countable dense set of continuous complex f; TV norm is its usual dual sup on the compact support. This proves (1) for a.e. x. Exactly the same argument without the Taylor bank handles k=0 if needed. For every pair in Kbar_Θ this property is inherited, since their approximating sequences in Θ were arbitrary and the subsequence endpoint choices may be made separately for each fixed mode.

Thus the closed source class has uniform finite Taylor remainder, but may lose the exact C^k endpoint smoothness. No strong convergence of source curves, derivative values, or unobserved optical components has been presumed.

## 3. The weaker TV Taylor remainder suffices for the SAME signed root orders and factorial exact cap

Now restrict to two worlds in Kbar_Θ whose actual union T mean fields agree on the real nonempty open fitting square patch. For these LIMIT worlds the established calibrated full-law analytic separation applies exactly (broad measurable compact conditional profiles allowed), so the physical cross-only difference is zero. We do NOT invoke any inverse continuity of this hidden component for approaching finite-noisy data.

At the actual cross contact the projected physical cap identity of Lower's donor (Eq.1) holds for mode m at its chosen endpoint:
    ∫_0^h (h−x)^(3/2) A_i(t_i(h)(h−x)) N_m(x)_hat(t_i(h)e) dx
        = ε_i rho² t_i(h)^(−3/2) (P_m Γ_1)_hat(t_i(h)e).
Here t_1(h)=ell/(c−h), t_2(h)=u/(c²+h), ε_1=+1,ε_2=−1, and A_i are the known analytic edge factors positive at0. These are exact physical loss/surviving-cap identities at a common fixed contact t_*=a, with a nonzero analytic scalar prefactor and t_i′(0)≠0. No separate observed cross record.

Substitute x=hv and divide the left by h^(5/2). Insert finite TV Taylor expansion (1). Every polynomial coefficient term h^j v^j A_j, evaluated by the compact measure Fourier functional at analytic t_i(h)e and multiplied by the known analytic A_i(t_i(h)h(1−v)), then integrated with (1−v)^(3/2), gives a scalar analytic function of h near0 with uniform local holomorphic bounds. Each A_j is a fixed finite measure; this uses only compact support, not analytic continuation of a spectral profile. The remainder term is O(h^k) in the scalar integral by its TV bound (hv)^k and bounded real Fourier/edge factors. Hence the reduced cap has an integer-power polynomial Taylor expansion through degree k−1, with O(h^k) one-sided remainder. For k=0 it is bounded.

The right side of the undivided identity is an ordinary analytic germ T(h) because the aggregate compact Fourier characteristic is entire and the known prefactor/local time map are analytic. If not identically zero let n be its first nonzero integer Taylor order. Boundedness first gives n≥3 because T(h)=h^(5/2)D(h). If 3≤n≤k+2, then the reduced cap D(h)=h^(n−5/2)d(h), d ordinary analytic with d(0)≠0, has first order a positive noninteger half-integer strictly below k. This cannot equal an integer-power polynomial through degree k−1 plus O(h^k): if polynomial has any nonzero term, compare its least integer power to the half-integer exponent; if all terms vanish D would be O(h^k), also impossible. Thus n≥k+3. For k=0 boundedness already gave n≥3. This proves EXACTLY the same contact zero multiplicity r_m=k_m+3 as the original C^k theorem without assuming those kth derivatives survive.

Now the rest of Lower's audited exact proof applies without change: the single angular-mode entire Fourier has form t^|m| F_m(t²), signed parity supplies zeros of multiplicity r_m at both ±a, and compact-source real derivative bounds plus Hermite/Rolle yield the factorial DC coefficient constraints. Each actual normalized selected group's mass m_i is fixed; Γ_1+Γ_2=0 by the exact central cross equality, and projected TV≤2m_i. In particular under the chosen uniform mode assumptions the two limit worlds have true normalized raw moment differences bounded by
    δ_2=16 R²(aR)^(2r_2)/(2r_2+2)!    (raw spin, mode2),
    δ_1=4 R(aR)^(2r_1)/(2r_1+1)!     (mean, mode1),
    δ_0=8 R²(aR)^(2r_0)/(2r_0+2)!    (raw trace, mode0).
Use only the relevant bounds for the actually assumed modes. Raw spin alone is NOT central covariance unless equal true means or a mean bound is separately present. If all three conditions apply, an exact central covariance Frobenius diameter bound is
    D_Σ = sqrt{[(δ_2+2R δ_1)^2+(δ_0+2R δ_1)^2]/2}
by Lower's centering bounds and the two-dimensional trace/spin norm relation. Independently fixed identical means or trace constraints may substitute their own zero-debit bounds if those constraints are imposed and closed. A positive tensor floor alone does not equate means or traces. None of the factorial constants claims a saturating alias or sharp ambiguity.

## 4. Actual raw approximate fiber compactness, with no hidden-component stability premise

For a world θ∈Kbar_Θ let F(θ) be its actual raw union HIT mean field on the closed bounded real fitting square D (with nonempty interior). It is computed by integrating the true known point-source square capture kernel over θ restricted to B1∪B2. The point kernel is jointly continuous in s, spatial point and registered pose, uniformly Lipschitz in pose over the compact geometry. One direct justification is the fixed compact-bandwidth physical OTF H_rho(s|k|) times the known square W(k) and translation phase: H_rho is continuous through its physical thresholds, uniformly bounded on a common fixed real compact bandwidth (s≥1). Fourier inversion of this integrable bounded multiplier gives continuity by dominated integration and a common pose Lipschitz constant from one |k| factor. This is a claim about the actual raw kernel, not analytic inverse continuity. Consequently θ↦F(θ) is continuous for weak θ with the fixed spectral marginal, into real C(D) with sup norm: for fixed p use kernel continuity and continuous approximation to the known band indicator (boundary ν-null); uniformity in p follows by a finite Lipschitz net on D. Likewise true normalized selected raw spin, mean, raw trace and central covariance are continuous finite-dimensional functionals of θ, by the bounded continuous spatial moment tests and the same band-boundary argument.

Let G(θ) be any one of the qualified raw moment vectors, or the central covariance with all required mode/mean/trace assumptions. Write d_* for its corresponding exact factorial diameter bound from Section 3 (or the stated covariance combination). Define the deterministic compact-class approximate-fiber modulus
    ω(δ)=sup{ ||G(θ)−G(θ′)|| :
                  θ,θ′∈Kbar_Θ,
                  ||F(θ)−F(θ′)||_(∞,D)≤δ } .
The domain is compact for each δ≥0 by continuity; maxima exist if desired and target diameter is finite. The δ=0 fiber pairs in Kbar_Θ have exact complete union-field equality on a nonempty open patch, so Section 3 gives ω(0)≤d_*. Now take any δ_n↓0 and maximizing/near-maximizing pairs. Their compact weak subsequence limit obeys equal F by actual forward continuity, and continuous targets pass the limiting gap. This proves
    lim_(δ↓0) ω(δ)=ω(0)≤d_* .                             (2)
Equality with the factorial upper d_* is NOT asserted, since that upper may be loose. This also bounds approximate pairs from the original Θ. No explicit positive-δ modulus, effective threshold, or quantitative convergence speed in (2) follows just from compactness. Importantly the cross field need not vary continuously with observed raw data for this argument: it is invoked only at the exact limiting equality under the known operator.

## 5. Actual true-n outer confidence fiber from real raw records

Take n independent true incident opportunities with recorded iid uniform registered poses on the same fitting square D. Observe one actual T/O/M record, Z_r=1_T and zero on O/M. Then E[Z|p]=F(θ)(p). Use the following elementary raw-field confidence estimator to avoid any assumed noisy inverse. (One could instead use the already audited real-pose Legendre estimator's raw-fitting-square uniform confidence, but it is not necessary here.)

Partition the fixed square into K_n by K_n congruent cells with known pose probability K_n^−2, e.g. K_n=max(1,floor(n^(1/8))). On each cell C_j estimate its actual conditional pose-average raw T probability by
    fhat_n(C_j)=(K_n²/n) Σ_(r=1)^n 1_{p_r∈C_j} Z_r .
This uses the known pose mass; no random count denominator or conditional tagged sample. Take fhat_n as the piecewise constant field with a fixed boundary convention. For each cell the unscaled empirical average is from iid variables in [0,1], with expectation cell probability times the cell raw mean. Hence Hoeffding followed by a union bound gives
    P(max_j |fhat_n(C_j)−F_avg(C_j)|>t_n)
        ≤ ε_n:=2K_n² exp(−2 n t_n²/K_n⁴) ,
for t_n=n^(−1/8). The uniform actual kernel pose Lipschitz constant and fixed cell diameters imply
    ||fhat_n−F(θ)||_(∞,D) ≤ δ_n:=t_n+C_pose/K_n
with probability ≥1−ε_n, uniformly over Kbar_Θ. Here ε_n→0 and δ_n→0 (small n bound may be vacuous), no hidden frequency measurements. These weak rates are merely a convenient actual confidence precursor.

Define an outer confidence fiber using the closed true source class
    A_n={ θ′∈Kbar_Θ : ||F(θ′)−fhat_n||_(∞,D)≤δ_n } .
It is closed compact when nonempty (norm against the piecewise constant center is Lipschitz in F). The estimate depends only on finitely many integer cell counts for fixed n, so measurability of the set and any predetermined measurable selection/diameter is unproblematic (finite possible fhat_n values). The true θ belongs with probability≥1−ε_n. Every two members have forward distance≤2δ_n, hence the target confidence image G(A_n), when nonempty, has diameter≤ω(2δ_n). By (2),
    limsup_(n→∞) sup_(nonempty reported confidence fibers)
                           diam G(A_n) ≤ d_* .
This is uniform confidence coverage with a qualitative factorial ambiguity cap on the limiting outer fiber diameter. If a point estimate is desired choose any predetermined feasible world when nonempty and a fixed bounded output otherwise; on coverage its distance to the true target is at most the diameter, and on failure the bounded target range controls loss. This yields a qualitative limsup worst RMSE≤d_* (not necessarily half the diameter for vector outputs). No finite-n computable value of ω(2δ_n) or convergence rate is claimed. When the exact cap is tiny for a large FIXED k, this result does not certify how many photons are needed to approach it. Nor imply consistency to zero at fixed finite k.

## Scope and review request

Common fixed finite mode-regularity derivative envelope (or directly its uniform Taylor-remainder form), common inward radius, compact spatial support and fixed true marginal are essential to this closure argument. Local finite C^k with unbounded norms or neighborhoods narrowing across pairs is not enough; weak limits can lose even finite Taylor control. We did not assume weak limits remain C^k: the proven weaker endpoint Taylor remainder suffices for the exact contact arithmetic. No assumption that close raw laws give close separately derived cross/clear fields, no physical component observations, actual statistical rate to the factorial cap, sharp ambiguity or finite-k recovery. This is a qualitative compactness actual raw-field confidence construction, not a stronger noisy analytic continuation claim.

Independent review requested: finite complex-measure weak-Taylor closure (fixed marginal boundary and countable tests), exact cap exponent with integer polynomial plus O(h^k), unchanged factorial normalization, uniform raw forward continuity and measurable actual iid confidence fiber, limsup ≤ (not necessarily equals) factorial cap. No execution.
