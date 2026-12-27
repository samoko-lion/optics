<!-- Independent mathematical and physical scope reviews PASS. New proof record, not recovered original bytes. -->

# Clear m=0 beyond polynomials: controlled analytic branches, all-frequency separated PDE solution tests, and exact closure boundary

**Author theorem with qualified sufficient classes.** Fixed known normalized clear disk/Airy pupil under calibrated reciprocal-cutoff s∈[L,S] subset (0,infinity), true unit gain, zero shift, common compact spatial disk K_R, same registered finite square, arbitrary unknown positive unit joint incident probability P. Actual ordinary complete exact HIT/MISS means on a real open 2D pose patch. Use direct actual clipped W^(2,1) identity and polynomial kernel theorem from SCIENCE_CLEAR_PUPIL_FULL_LAW_RAW_JOINT_POLYNOMIAL_CLASSIFIER_UNKNOWN_AND_KNOWN_Q.md. We establish: (i) a controlled s=0 analytic branch class by uniform polynomial-kernel approximation; (ii) a useful separate sufficient class of integrable spatial plane-wave superpositions of C²-in-s PDE solutions at any frequency, including frequencies exterior for the entire admitted band; (iii) exact abstract uniform closure characterization for arbitrary continuous tests and weak PDE necessity. The missing implication for arbitrary local C²/distributional PDE solutions is explicitly unresolved, not asserted from a formal series. Raw functionals only, no covariance, statistical or numerical claims.

## 1. Analytic indicial solution and controlled approximation

Define A=L0+CΔ_x with L0=∂_s², C=s²∂_s²−s∂_s. Direct known clear physical H(y) clipped at1 is C¹ and W^(2,1) across actual moving edge; exact (L0−t²C)H(st)=0 a.e. in s. Previous theorem: real polynomial kernel exactly p=f(x)+Σ b_r s^(1+2r) Δ_x^r g(x), f,g ordinary real plane polynomials (odd sum finite), b_r=binom(1/2,r)/(2r+1), from actual native odd normalized coefficients. In particular clear even signed germ recovers the **entire unweighted integrated spatial measure**, not just pure spatial polynomials.

For a real analytic p on a connected product neighborhood I×U of [0,S]×K_R, suppose Ap=0 on admitted interior. Real-analytic identity extends PDE to I×U (no s^-1 singularity in m=0). Compare its s=0 Taylor coefficients p_beta(x):

  (beta+2)(beta+1) p_(beta+2)+beta(beta-2) Δ_x p_beta=0.

Even branch immediately p2=0 (all higher even zero); free f=p0 and g=p1. Odd recurrence reproduces b_r as above, each nonzero. Thus locally in s at0,

  p(s,x)=f(x)+Σ_(r>=0)b_r s^(1+2r) Δ_x^r g(x).                     (1)

Do not assert this series converges across [L,S] for arbitrary analytic g. For an explicit sufficient class assume g is entire with real Taylor coefficients t_alpha satisfying |t_alpha|<=C T_1^(alpha1)T_2^(alpha2)/(alpha1!alpha2!), with Λ²=T_1²+T_2² and SΛ<1. Let g_N total-degree Taylor truncations. Absolute termwise differentiation on enclosing real box |x_i|<=R yields derivative envelope for every multiindex β and all N,

  ||∂^β g_N||, ||∂^β g|| <= C T_1^β1 T_2^β2 exp(R(T_1+T_2)),

so ||Δ^r g_N||, ||Δ^r g|| <= C exp(R(T_1+T_2)) Λ^(2r), on K_R. Fixed-r derivatives converge uniformly. Alternatively let g be real spatial Fourier integral of a finite complex measure supported |κ|<=Λ, SΛ<1; truncating each exp(iκ·x) total-degree N and integrating gives real polynomial g_N, and Δ^r truncated exponential=(-|κ|²)^r times truncated degree N−2r (zero if N<2r), hence uniform bound ||ν||TV exp(ΛR)Λ^(2r), same for g, and fixed-r convergence.

The native odd coefficients b_r form absolutely convergent power series in w for |w|<1 (clear native optical analytic |y|<1). Thus ∑|b_r| (SΛ)^(2r)<∞. The odd series in (1) for g and every g_N uniformly dominated on [0,S]×K_R by a fixed summable bound const·S|b_r|(SΛ)^(2r); dominated head/tail argument gives uniform convergence of finite odd polynomial kernel tests with g_N to odd expression for g. For each x, generated odd series analytic s on |s|<1/Λ>S (Λ=0 trivial), matches actual p's coefficients near0, hence equals actual p−f on [0,S] by analytic identity. Even f alone identifiable because entire unweighted spatial measure known; if one insists on polynomial approximation, ordinary Stone–Weierstrass approximates any continuous f uniformly on K_R by real spatial polynomials, no derivative guard on f needed (clear even branch just f). Therefore p in this controlled analytic PDE class exactly identified as uniform limit of polynomial kernel tests. One may define tests directly by (1) with any continuous f and controlled g, without assuming an analytic p in advance. Arbitrary local analytic PDE solutions not established.

## 2. General separated spatial plane-wave PDE solutions at any frequency

This is a distinct sufficient class beyond small-bandwidth analytic seeds. Let real spatial frequency κ with t=|κ|. Consider complex separated test

  p(s,x)=a(s) exp(i κ dot x),

with a complex-valued C² function on [L,S] (C² in interior, continuous endpoints suffices for the following cases; at interior shift singularity require C²). Its PDE condition is the scalar ODE

  (1-s²t²) a″(s) + s t² a′(s)=0 .                                  (2)

At t=0, a affine in s, identified from true total mass and first odd actual scalar E[s], the latter from native R(y)=-4y/pi+O(y³) and common-phase true signed central germs.

For t>0 on each connected interval excluding the possible singular point s_c=1/t, (2) is a first-order linear ODE in a′. Its general solution has

  a′(s)=B sqrt(|1-s²t²|)

with complex constant B (including zero); integrating gives one arbitrary constant a plus a multiple of the associated primitive. Direct sign follows derivative of log sqrt|1-s²t²| = -s t²/(1-s²t²). Three cases:

**(A) Entire admitted interval active, s_c>=S.** For interior s<s_c, actual H(st)=1-(4/pi)∫_0^(st)sqrt(1-u²)du has derivative -4t/pi sqrt(1-s²t²). Thus a(s)=A+B_1 H(st) on interior and closed interval by continuity, for new constants. Exact same-law worlds share total pure spatial Fourier coefficient ∫exp(iκ dot x)dP (known unweighted spatial law) and physical actual pre-square F(-κ)=∫H(st)exp(iκ dot x)dP. Hence this separated test identified. If endpoint exactly s_c=S and C² through endpoint demanded, it may force B_1=0; above representation remains valid for every allowed solution.

**(B) Entire admitted interval inactive, s_c<=L.** Here the actual optical multiplier is zero, but the actual *native signed germ* determines a specific continued integral sufficient for the exterior primitive. For every real unit e, actual small positive-ray equality gives zero germ of ∫H^nat(s z)exp(-i z e dot x)dD for D=P^+−P^-; H^nat primitive derivative -4/pi sqrt(1-y²) with root positive at0. It has genuine common upper-half-plane branch H_+(y), analytic there. For z upper, s>0 stays upper; compact s,x and finite D justify locally holomorphic integration. Identity theorem from protected central germ implies this integrated upper expression zero throughout upper half-plane. For real y>1 its upper boundary root is -i sqrt(y²-1); derivative +4i/pi sqrt(y²-1), and H_+(1)=0 at active endpoint. Thus exactly

  H_+(y)=(4i/pi)∫_1^y sqrt(v²-1)dv       (y>=1).

This is continuous at edge, finite on fixed compact y bounds; upper boundary limit of integrated identity justified by continuity on compact s interval and dominated bound. At z=t>0 and e=-κ/t it gives ∫H_+(st) exp(iκ dot x)dD=0. This is exact analytic inference from actual germ, **not** the physical extinct H being nonzero or measured independently. Since H_+(st)/i is real exterior primitive with derivative 4t/pi sqrt(s²t²−1), solution of (2) equals A+B_2 H_+(st)/i throughout admitted inactive interval, including endpoints by continuity. Constant term again identified by total spatial law, primitive term by just-derived exact identity. Hence all such separated tests identified even at frequencies wholly outside physical transfer cutoff. No stable continuation claim.

**(C) Interior cutoff crossing L<s_c<S.** On either side, a′=B_± sqrt(|1-s²t²|). If B_± !=0 on a side, derivative a″ has inverse square-root blowup as s tends to s_c on that side (s_c>0, nonzero t). C² of a at s_c rules this out, so B_+=B_-=0. a constant on each side and continuity gives same constant. Such solution identified directly by total unweighted spatial law.

Thus any such C²-in-s separated solution of clear PDE at any real spatial frequency is exactly identifiable (its real/imag components). This does not require the test to analytically extend to s=0: case B uses actual native exterior inference with common calibrated known transfer and compact source only.

As a useful sufficient function-space variant, let

  p(s,x)=∫ a(s,κ) exp(i κ dot x) dν(κ),

ν a finite complex spatial-frequency measure, a jointly measurable with each fixed-κ continuous in s on bracket and C² as required in (2), satisfying (2) with t=|κ| for ν-a.e. κ. Suppose ∫ sup_(s∈[L,S]) |a(s,κ)| d|ν|(κ)<∞ and final p real. Then p continuous on compact product by dominated convergence, and identified by Fubini from the preceding separated-mode result: each κ integrates to the same value in equal-law worlds, bounds guarantee exchange. Frequencies need not all lie below 1/S. For example with tL>1, the real raw joint test cos(t x_1) ∫_1^(ts) sqrt(v²-1)dv is exactly identifiable from exterior primitive and total spatial Fourier; physical multiplier is zero in that frequency regime, so this is inference from exact native continuation only. No numerical/finite-data extrapolation.

## 3. Exact arbitrary-continuous closure criterion; precise missing PDE approximation issue

Let compact admitted product D_0=[L,S]×K_R. In real C(D_0) with sup norm, define V the uniform closed real linear span of Re K_k, Im K_k for all real k, K_k(s,x)=H(s|k|)exp(-ik dot x), including K_0=1. For broad arbitrary unknown positive unit joint measures, a real continuous test p is identifiable iff p∈V. Sufficiency because actual exact means identify ∫K_k for all real k by global Fourier equality, and uniform limits pass integrals. Necessity: if p outside this closed subspace, Hahn–Banach supplies a bounded real linear functional annihilating V but not p; Riesz representation by finite signed real measure D. D total mass zero because 1∈V, hence nonzero D has positive/negative Jordan parts of equal positive mass. Normalize those to two admissible positive unit joint laws. They have equal integrals K_k for every real k, therefore equal actual square means, but distinct p. Exact general closure criterion without constructive characterization of V.

Every element of V solves A p=0 on admitted interior in distribution sense. Indeed actual clipped K_k annihilated weakly by A (W^(2,1) s), and ∫K_k A*φ=0 for every compact smooth test φ in interior; uniform limits preserve these integrals. Conversely if any continuous p fails this weak PDE, some real compact smooth φ has ∫p A*φ≠0; actual smooth compact v=A*φ is full null, zero mass, so gives positive-law counterpair even with a positive density baseline as in prior proof. This necessity does not require classical mixed derivatives. In particular for a merely C² joint test, A contains mixed derivatives of total order four through CΔ_x, so distribution formulation is the safe general meaning; C² alone does not automatically define pointwise A.

What is proved above is precisely that (i) controlled local indicial analytic class and (ii) integrable global separated spatial Fourier solution class lie in V, and they satisfy necessary PDE (the latter also distributionally by Fubini against compact tests). **We do not have a proof that every continuous or C² local solution of this mixed-variable differential operator on admitted product belongs to V.** Such an implication would require a genuine uniform approximation/Runge-type result for local PDE solutions with the degenerate surface s|κ|=1 in spatial Fourier representation, or an equivalent closure/range theorem for actual null measures; no such result follows from finite polynomial recursion or separate analytic continuation per fixed Fourier mode. In particular a local compact-domain spatial function need not be the restriction of a global separated-mode solution representation satisfying (2) at all frequencies and integrable amplitudes. One cannot silently take spatial Fourier transform after extension outside K_R: extension may introduce boundary-source PDE terms. Thus arbitrary weak-PDE sufficiency, uniform density of solution polynomials, and full characterization of V beyond these guarded classes remain open in this proof. The abstract iff via V is an exact statement but not a claim we have computed that closure.

All results deterministic exact fixed known clear pupil, calibrated positive band, unit true gain/no shift, compact actual source, ordinary registered square. No extra categories, unknown pupil, loss, finite-count or statistical covariance/shear inference. No execution. Independent math/physical review requested.
