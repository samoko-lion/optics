# Where the candidate d²J upper loses its powers: two rigorous proof-template limitations

**Archival status:** independent math/physical scope PASS as a proof-template limitation only; NOT an optical source lower or minimax impossibility.

**Method assessment only, no new upper or statistical lower claim.** The compact frequency-test/clear-lip contour proof of the candidate actual log near-contact upper, SCIENCE_HARD_ANNULUS_LOG_NEAR_CONTACT_FREQUENCY_TEST_CONTOUR_UPPER.md, remains under its independent mathematical/physical review. This note identifies limitations of two reductions in that template. The examples below are analytic test functions/weights, not necessarily realizable optical source differences, and prove no minimax impossibility or matched rate. No computation.

## 1. Two distinct factors in the improvement candidate

In the fixed-band known hard-annulus model, the real spatial raw-pair extrapolation has radius R_sp proportional to J≈log(1/δ_raw)/loglog(1/δ_raw), with error exp(−cJ) there. Physical cross collar width d>0, and moving clear edges may fill it. The new candidate acts in two stages:

* Local cross reconstruction: compact frequency test half-width h=γ d, signed reproduction order M proportional to hJ, separately shifted clear analytic lip contours of height κ h, and tensor inverse Fourier test tails outside the real extrapolated ball. This gives isolated true cross point error exp(−c dJ). It bypasses the older pointwise clear-lip descent error O(log J/J), without a spectral regularity prior.
* Shrinking collar to fixed interior: real-segment interpolation in a local disk of size d (fixed scale-free power), then normalized tangent disk automorphism with center distance proportional to d from boundary, three-circle power proportional to d, then fixed complex path and known log removal to fixed DC. Thus exp(−c dJ) becomes exp(−c d²J).

The post-log removal Cauchy derivatives on fixed DC radius and fixed conditioning of the selected nondegenerate tensor do not create another gap exponent. The question is whether the two above d factors are merely loose constants or method-limited scales.

## 2. Frequency localization/test norm: true analytic obstruction to an absolute-tail bound

Consider any real/complex integrable signed compact frequency test k_h on a longitudinal interval [−h,h] with ∫k_h=1 and total variation norm A=∫|k_h|≥1. Its real spatial Fourier weight w(p)=∫k_h(ξ)e^{−ipξ}dξ has w(0)=1 and
\[
 |w^{(j)}(p)|≤A h^j\quad(j≥0)
\]
for every real p. For a 2D compact frequency box and normalized signed test, restrict its inverse Fourier integral to the longitudinal spatial line: the transverse integral gives a signed marginal supported in [−h,h], with total norm at most the full test norm, and the same normalization. Thus the following elementary bound also applies to that line of the 2D inverse test. A shift of the frequency center only multiplies a known unit phase on real p, so can be removed for this absolute bound.

**Lemma.** There is a universal C>0 such that for all h,R>0
\[
 \sup_{R≤p≤2R}|w(p)|≥c\exp[-C(hR+\log A+1)] .
 \tag{1}
\]
Proof: apply real Lagrange interpolation to Re w at J+1 equally spaced nodes R+jR/J, j=0,…,J, evaluating at 0. It is legitimate to use the real part since Re w(0)=1. Denominators have magnitude (R/J)^J j!(J−j)!, numerators at most (2R)^J; the sum of absolute basis values at zero is at most (4J)^J/J!≤(4e)^J. The real interpolation remainder evaluated outside the nodal interval is bounded by A (2hR)^(J+1)/(J+1)!≤A[2e hR/(J+1)]^(J+1) by the derivative bound on [0,2R]. Choose integer J≥4e hR+2 log_2(2A), taking the least larger integer; then remainder≤1/2, away from the initial integer edge case by one harmless increase. Thus 1/2≤(4e)^J sup_{[R,2R]}|w|. As J≤C'(hR+log A+1), this proves (1). No smoothness, positivity or prescribed polynomial degree of k_h beyond the stated integrability and normalization was required.

In the proposed raw-field test proof the outside-ball contribution is bounded by **absolute sup test tail** times the known ||ΔY||_1≤2. The compact frequency test support has half-width h∼d; R=R_sp∼J. The chosen polynomial reproduction and contour proof uses a test norm budget A≤exp(CM) with M∼hJ; thus log A=O(hJ), and (1) says that in this bounded-norm test class the sup tail cannot be smaller than exp[−C'(hJ+1)] in the worst longitudinal spatial direction. Translating the real integration ball by fixed p_0 changes the chosen exterior longitudinal interval only by bounded constants once R_sp is large (one may use [2R_sp,4R_sp] instead of [R_sp,2R_sp]). Consequently the **absolute tail estimate itself** cannot be made superexponentially small in hJ at this norm scale merely by picking a smoother normalized compact test. The existing derivative-tail certificate exp(CM)(CM/(hR))^M has the same scale even as a plain optimization: continuous minimization of M log(C' M/(hR)) yields M=hR/(eC') and best exponent −hR/(eC').

This does not prove an actual-field lower. The worst-tail point need not contain a favorable optical signed raw mean difference; exploiting its Airy/source structure might give better cancellations than the absolute ||ΔY||_1 times sup tail. It also does not exclude tests with exponentially larger A: (1) explicitly contains log A. In the current clear-contour argument, however, only the absolute uniform top-lip bound exp(−c hJ) is available at chosen height κh, and the integral is estimated by that sup bound times the absolute contour test norm, plus the vertical-side absolute errors. The particular weighted test estimates choose the order/contour norms exp(O(hJ)) so this top factor is still exponentially small, and larger uncontrolled norms would exhaust that evidence. One cannot infer that every possible larger-real-norm test has correspondingly large top-lip norm; a different cancellation/analytic dual argument could avoid the absolute-product bound.

Thus the rigorous conclusion is limited: **compact normalized tests with log norm O(hJ), plus a proof using only the absolute raw L¹ tail and uniform absolute top-lip bound at height O(h), naturally stop at exp(−C hJ)**. Formula (1) is a theorem about that class of Fourier test weights. It is not a lower bound on the actual inverse operator or on estimators using a different proof/contrast. A substantial improvement of the first d factor would need a new controlled way of using signed optical tails, a higher usable contour with endpoints/complex norm controlled, or a different target-weighted comparison. The present evidence supplies none of these.

## 3. Tangent continuation: linear gap is sharp even with the local disk, in this holomorphic comparison class

There is a direct obstruction to improving the second d factor using only the previously certified bounded upper tangent disk and small local collar disk. Normalize and rotate the tangent disk to |ξ|<1, whose tangent real collar point is sent to ξ=1. Let r>0 denote the normalized local collar-disk radius, proportional to d with fixed positive factor. The local analytic region includes |ξ−1|<r (small r≤r_0, say r_0<1/8). Consider
\[
 F_m(\xi)=\left(\frac{1-\xi}{1-\xi+4r}\right)^m,
 \qquad m\ge1.
\tag{2}
\]
Its only pole is at ξ=1+4r, outside the union of the unit disk and the local disk. On the unit disk Re(1−ξ)>0 so |1−ξ+4r|≥|1−ξ|; hence |F_m|≤1 there. For |ξ−1|≤r, the numerator is at most r and denominator at least 3r; thus |F_m|≤3^(−m) throughout the *entire local disk* (not just an interior seed disk). On the fixed tangent interior point ξ=0 however
\[
 |F_m(0)|=(1+4r)^{-m}≥\exp(-4rm).
\]
If an upper bound of the form |F(0)|≤C(r) ε^β(r) were valid for this class using only the holomorphic unit bound on these two disks and local sup error ε, (2) with ε=3^(−m) and m→∞ forces
\[
 \beta(r)\le 4r/\log 3.
 \tag{3}
\]
In particular no exponent asymptotically larger than linear in r (hence d) follows just from these two disk boundedness and local smallness premises. Even allowing prefactor depending on r but independent of ε does not avoid the obstruction. This example accounts for the additional branchpoint-free local neighborhood already used before tangent descent; it is stronger than a Blaschke disk example with only an interior seed ball.

The actual partial cross continuation may obey further structure not captured by this example. Specifically the rational function (2) in the normalized tangent coordinate need not admit the actual bounded *other*-half-plane continuation with matching common physical partial branch, known spectral kernel and compact-source representation. It is not presented as an optical mean difference. Equation (3) limits exactly the one-upper-tangent-disk + local-collar-disk propagation template used in the candidate upper. Improving the d power would require an analytic estimate using more of the global two-lip/spectral-source structure or direct target functional, rather than appealing once more to bounded holomorphy/three-circle with unchanged information. This example proves no general impossibility for that different structure.

## 4. Assessment of proposed alternatives and current scope

The two losses are multiplicative: the candidate local cross comparison has log(1/ε) of order dJ using compact integral tests, and tangent propagation retains order d times this precision, giving d²J. Real pointwise loss before the frequency-test candidate (O(log J/J)) would be worse; that earlier loss was a specific method bottleneck, not a lower. The new test construction may clear it if independently reviewed. Within its present absolute-control template, merely changing polynomial degree or smoothing contour test edges cannot justify exp(−cJ) uniformly through contact. Within its subsequent bounded analytic tangent-disk template, merely changing disk coordinates cannot justify a power asymptotically larger than d, by (2)–(3).

The broad admissible q-weighted conditional source signed difference already has bounded total variation on the real color bracket from its normalized conditional probabilities (≤2 when integrated with q). Compact spatial support also gives entire source Fourier transforms with bounds uniform over complex spatial coordinate sets. These are the exact analyticity inputs already used. They do **not** imply source conditional holomorphy as a function of complex color, a uniform complex spectral-TV radius, flatness in color at a moving clear edge, or quantitative cancellations along two independent optical component contours. Uncharged extra spectral regularization cannot be assumed. A genuinely stronger admitted complex-color regularity envelope could support different estimates, but requires a new class and cannot be silently used here.

Exact target-moment subtraction after reaching the fixed DC disk removes the known logarithmic singularity and uses only fixed derivatives. It already avoids divergent optical second moments and does not spend any further shrinking-gap exponent. Doing the same subtraction more carefully therefore cannot remove either earlier factor. A direct target-specific adjoint integral with bounded norm might bypass the later analytic continuation altogether; nothing in the present comparison proves existence at a better order or physical infeasibility. It would require a separate constructive dual estimate on the actual bounded-pose law, not just exact target identifiability.

Accordingly there is no further proven improved upper in this note and no minimax matching implication. The independently pending frequency-test d²J upper, older accepted d loglog n sufficient upper, fixed-order lower, uniform-order and scalar candidate lower reviews remain separate. The two rigorous limitations identify precise next-proof information that would need to change; they do not create new source priors, devices, optical data, numerical runs or practical count claims.
