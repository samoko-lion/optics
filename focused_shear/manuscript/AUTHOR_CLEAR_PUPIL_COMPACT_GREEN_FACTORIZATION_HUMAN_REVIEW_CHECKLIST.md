<!-- Dated review-gate/reference record prepared before independent reviews; the exact declared factorization and neighborhood C² theorem now have independent math and physical PASS; see SCIENCE_CLEAR_PUPIL_ACTUAL_FULL_NULL_COMPACT_L2_GREEN_FACTORIZATION_NEIGHBORHOOD_C2_CLASSIFIER.md. Human sign-off and priority independent. -->

# Pending human-review gates — clear m=0 compact Green adjoint factorization

**Overall candidate pending independent math and physical audit at this writing.** Directly read author donor `SCIENCE_CLEAR_PUPIL_ACTUAL_FULL_NULL_COMPACT_L2_GREEN_FACTORIZATION_NEIGHBORHOOD_C2_CLASSIFIER.md` (18,509 B). This is a static reproduction checklist for the proposed argument, not a new derivation, approval, computation, or human sign-off. Do not infer acceptance from the separate previously reviewed polynomial classifier.

## 1. Actual null, complex quadric, principal-root cut

- [ ] Confirm exact model: known normalized clear disk, positive compact calibrated s∈[L,S], true unit gain/zero shift, registered square, common closed spatial disk (translated to center zero). Equal actual ordinary full-patch mean laws give all-real true pre-square null F(k)=0. Central native signed parity yields zero unweighted integrated spatial marginal. No extra Fourier or complex-coordinate observations.
- [ ] For finite signed joint difference D, define D_k(ds)=∫exp(−ik·x)dD and right-continuous cumulative M(s,k). Verify M vanishes outside band because the spatial marginal is exactly zero, and weak ∂_s M=D_k includes endpoint atoms. Pointwise entire dependence in k and uniform |M|≤||D||TV exp(R|Im k|); measurable in s, BV for fixed k. No Lebesgue-density premise on D.
- [ ] Actual clipped clear h_t(s) is C¹,W^{2,1}, derivative proportional to −t√(1−t²s²) on active s<1/t. Compact cumulative IBP gives the stated zero active integral. For each fixed real t>0, F_t(k)=∫H(st)e^(−ik·x)dD is entire; its composition with (t cos z,t sin z) vanishes for real z and hence for complex z. Check coverage of the full complex quadric q=k₁²+k₂²=t² by the nonzero w, w⁻¹ parameter (no conjugation). Thus active cancellation is valid for **all complex k with positive real q**, not just real ring points.
- [ ] Define principal sqrt(1−qu²) on its q slit. I(S,k)=∫_L^S sqrt(1−qu²) M(u,k)du holomorphic on Ω_S={q∉[1/S²,∞)}, vanishes on actual small real k and hence this connected star-shaped domain. Review real-open uniqueness in C², compact integration domination, and regularity at complex isotropic q=0. This supplies compact spectral endpoint closure.

## 2. Full Green holomorphy — two different seams

Candidate formula for fixed s:
  Bhat(s,k)=[∫_L^s sqrt(1−qu²)M(u,k)du]/(1−qs²)^(3/2),
on Ω_s, zero outside admitted band, endpoint values at L,S zero.

- [ ] Interior q-cut (q>1/s²): split at c=1/√q. If L<c<s use complex-quadric cancellation for the active numerator; if c≤L active part empty. Inactive numerator has opposite branch signs on upper/lower lips, and denominator has the same sign flip. M can be complex; no conjugation of M. Continuous matching quotient lips must hold for varying complex k, not just along a single real ray.
- [ ] Local joint extension at cut: q is a holomorphic submersion near q>0, since ∇q=2k≠0. In local (q,ζ) coordinates check boundary convergence locally uniform in transverse variable, canceled contour integrals (Morera), separate holomorphy and joint extension. All transverse ζ values on real-positive q are covered by the quadric argument.
- [ ] Cut endpoint q₀=1/s²: for s>L, gluing leaves a puncture. Uniform local growth O(|q−q₀|^(-3/2)) permits at most a simple Laurent pole, with transverse ζ on compact smaller neighborhoods. Approach real q↓q₀ from above on each complex quadric; c→s and active part cancels. Check remaining numerator bound ∫_c^s √(q(u−c)(u+c))du ≤(2/3)√(q(s+c))(s−c)^(3/2); denominator magnitude [q(s−c)(s+c)]^(3/2). Bounded quotient on that approach excludes simple-pole residue. Verify common q-circle removable extension holomorphic jointly in ζ. s=L identically zero and s=S zero from I(S,k); q=0 regular. No unreviewed assumption that endpoint regularity follows from lip equality alone.

## 3. Exact compact support requires uniform Paley–Wiener control

- [ ] Check the proposed uniform bound |Bhat(s,k)|≤C(1+|k|)^3 exp(R|Im k|), all s and complex k. Away from |q−q₀|<δ(k)/2, δ(k)=c₁/(1+|k|), direct numerator uses ||D||TV, compact s and ≤C(1+|k|) growth; denominator magnitude s³|q−q₀|^(3/2). On glued boundary same bound by continuity. Uniform constants must use 0<L<S.
- [ ] Near the threshold, test the scalar q-disk trick rather than naively enlarge support: on |w−q₀|≤δ(k), k(w)=k sqrt(w/q) with branch 1 at w=q, q nonzero bounded from zero. Choose fixed c₁ sufficiently small, analytic branch valid. Verify |k(w)−k|≤C|k|δ(k)≤C even when complex bilinear q is small from cancellation; boundary estimate and maximum modulus for entire Bhat(s,k(w)) then preserve exponential type **exactly R**. A bound with enlarged type would not prove support in the admitted disk.
- [ ] On real k, t≥2/L, all u inactive and glued formula gives numerator O(t), denominator Ω(t³), uniform O(t^-2). Bounded real k uniform by previous estimate, hence planar L² integrability. Review measurable extension in (s,k), including cutoff values obtained by limits from nonslit k(1+iε) and k=0 directly.
- [ ] Apply Paley–Wiener–Schwartz with exact support function R|Im k| for fixed s; Plancherel identifies inverse distribution with L² density on K_R. Partial Fourier inversion and Fubini make joint B supported in [L,S]×K_R, a.e., L² and therefore compact-product L¹. Do not treat pointwise entire extension alone as compact support or assume all null measures are densities.

## 4. Exact adjoint factorization, spectral endpoints

- [ ] On Ω_S let G=1−qs² and N(s,k) be the numerator, with N(L)=N(S)=0. Both extended by zero in spectral variable where appropriate; locally quotient smooth nonzero denominator. N' = sqrt(G)M distributionally, including exact endpoint conventions. Check candidate first-order equation G∂_s Bhat−3qs Bhat=M and differentiated identity
  D_k = Bhat″−q[(s²Bhat)″+(s Bhat)′].
  The latter is transpose of L₀−qC in s, C=s²∂_s²−s∂_s. No conjugation in distribution pairing. M' includes both possible spectral endpoint atoms; zero boundary numerator is not an instruction to discard them.
- [ ] For compact smooth spectral test ψ, pair the adjoint equality and continue the entire k functions from Ω_S, using uniform local bounds and compact s integration. Thus it holds at every real k, including formerly slit frequencies. Confirm spatial Fourier multiplier −|k|² and transpose give the **joint** identity D=A*B, A=∂_s²+(s²∂_s²−s∂_s)Δ_x, by product tests / partial distribution transform uniqueness. This is actual full-null factorization, not a claim that every arbitrary distributional solution is an original physical source.

## 5. Test regularity and exact neighborhood PDE sufficiency

- [ ] p is real C² on an **open neighborhood of the whole closed admitted product**, satisfying weak A p=0 on a neighborhood. The mixed s²x² operator has terms of total derivative order four; C² alone is not a pointwise fourth-derivative hypothesis.
- [ ] Spatial-only mollification on strict neighborhood margin commutes A (coefficients depend only on s); the resulting p_ε is C² in s, smooth in x, with the required continuous mixed derivatives. Weak PDE becomes continuous zero. For fixed ε, spectral mollification p_{ε,δ} makes fully smooth function on a neighborhood J; do not assume it commutes s-dependent coefficients. Instead verify uniform convergence of all required derivatives on J as δ↓0, hence sup_J|A p_{ε,δ}|→0.
- [ ] Smooth compact cutoff equal one on neighborhood J. Since D and B are supported in J, exact ∫p_{ε,δ}dD=∫_J B A p_{ε,δ}; RHS bounded by L¹ norm of B times vanishing uniform PDE residual. First δ↓0 for fixed ε, then ε↓0, using finite D and uniform approximation. Review boundary atoms and actual neighborhood requirement, not an interior-only PDE test. If valid, result establishes uniform closure of actual optical row span for these tests, not specifically polynomial-kernel density.

## Final reviewer decision boundary

These gates concern a **candidate** compact full-null adjoint factorization and sufficiency of C² neighborhood weak PDE tests for the clear disk only. Do not infer arbitrary one-sided interior solution sufficiency, arbitrary nonpolynomial closure, known-q extensions without checking, higher integer-pupil factorization, unknown calibration, nonlinear centered covariance or physical shear. No finite pose/noisy continuation, finite-photon, numerical computation or experimental evidence. Independent mathematical and physical audits still required before promotion.
