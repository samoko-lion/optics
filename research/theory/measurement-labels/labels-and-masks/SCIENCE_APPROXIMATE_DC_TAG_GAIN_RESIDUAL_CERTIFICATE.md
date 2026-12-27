**New recovery-stage document, independently statically audited; not an original historical byte stream.** Explicit physical calibrated two-tag family, bounded probability masks and normalized approximate relation coefficients: sharp stated deterministic residual-plus-gain certificate order min(ξ/ρ,√ξ), small real phase perturbation exact DC min2→3 and frozen code width Θ(|λ|). Certificate only, not optimal physical/minimax or unknown state mismatch.

# Approximate target-specific DC tag design: residual width, coefficient gain, and an exact tradeoff example

**Analytic result, pending independent audit.** Exact minimal tag count is unstable under perturbations of a selected physical target. A frozen smaller code can still give a small deterministic ambiguity, but near a low-rank polynomial relation the gain needed to use only two tags can diverge. We prove a matching order tradeoff **for a specified linear residual-and-coefficient certificate**, not a lower bound on the best physical estimator or a hardware claim.

## 1. Design ledger and approximate pencil sufficiency

Use the exact target-specific DC model: known normalized clear Airy, cutoff \(\kappa\), reciprocal \(s=\kappa^{-1}\), true incident weighting, \(\eta>0\) and \(w=q\eta\), known phase shift \(d\), broad compact independently shaped conditional sources, and known finite exterior per-color moment table. The actual one-incidence HIT categories have known color-only exclusive probabilities \(h_i\), \(0\le h_i\), \(\sum_i h_i\le1\), residual \(h_0\), and one pooled true MISS. The same stated spatial kernel, phase and throughput apply to all labels. The information at issue is the exact extrinsic DC transcript, or calibrated simultaneous deterministic error bands on its shifted-moment rows; a finite list of ordinary fixed spatial poses does not supply the transcript. No Airy spatial second moments are used.

For fixed masks \({\cal V}_h=\operatorname{span}(1,s,h_i,sh_i)|_U\), the exact same-law covariance (or admitted true shear) width is of order
\[
 D_h=\operatorname{dist}_{L^1(w,U)}(a,{\cal V}_h)
     +\operatorname{dist}_{L^1(w,U)}(ad,{\cal V}_h^2).
\]
The upper is unconditional within its given positive compact support/tensor bounds; the lower uses the preceding common-bridge reserve and fixed exterior moments. This statement is for only the exact auxiliary DC rows, not complete category fields. Given a specific reconstruction for row vector \(t\) with
\[
 t(s)=b(s)+[A_0+sA_1]h(s)+e(s),\qquad
 \Delta=\|e\|_{L^1(w,U)},\qquad
 B=1+\|b\|_{\rm coef}+\|A_0\|_{\rm coef}+\|A_1\|_{\rm coef},
\tag{1}
\]
take absolute coefficient sums in the fixed coordinate basis, including both vectors of affine coefficients of b. Here t contains the required independent target rows or fixed rescalings thereof, and the norm of the vector residual can be the sum of component \(L^1\) norms. Extension to redundant required rows uses their fixed affine relations. Let \(\xi\) be an independently justified common simultaneous deterministic error on each scalar, vector or matrix query for 1, s, \(h_i,s h_i\), after subtracting correctly known exterior contributions; a pairwise comparison between two compatible models may use twice a per-model band. The true target moment identities then give a covariance error allowance at most \(C(\Delta+\xi B)\), including centering once globally and a fixed factor for shear inside a positive bracket. The error of evaluating a residual row against actual source moments is bounded by its \(L^1\) norm times the compact support moment bounds. The \(B\) term is the triangle bound on the known physical mean row errors, not an assumption of independent label data or a necessary error for correlated jets. Known nuisance corrections need their own error terms if not exact.

A convenient construction starts with a normalized approximate high-rank relation
\[
 \ell(s)^\top t(s)=p(s)+r(s),\quad
 \ell(s)=u_0+su_1+\cdots+s^du_d,\quad p\in\Pi_{d+1},\quad d=1\text{ or }2.
\]
Assume the coefficient rows \(u_j^\top\) are independent. Complete them to an invertible real matrix \(M\) by orthonormal rows in their orthogonal complement. Then \(\|M^{-1}\|_{\rm op}\le\max(1,\sigma_{\min}^{-1})\), where \(\sigma_{\min}\) is their nonzero smallest singular value. In these coordinates subtract the fixed affine representation of p from the exact count proof. For the remaining vector, use its coordinates two through \(d+1\) to define the canonical adjacent-column representation, and preserve the unconstrained coordinates. The first coordinate alone has residual r. In original coordinates the residual is \(M^{-1}e_1 r\). The bounded canonical functions \(g\) have sup norm bounded by a fixed multiple of \(\|M\|\,\|t\|_\infty+\|p\|_{\rm coef}\); affine offset and small known scaling put them into strictly positive exclusive masks with residual probability bounded below. Consequently
\[
 \Delta\le C\|M^{-1}e_1\|\,\|r\|_{L^1(w,U)},\qquad
 B\le C\|M^{-1}\|\,[1+\|M\|\,\|t\|_\infty+\|p\|_{\rm coef}].
\tag{2}
\]
Constants use the fixed compact s region and chart dimension. Thus closeness to a polynomial relation is useful only jointly with its coefficient geometry and actual calibrated row errors. If the masks themselves change but remain within known sup error \(\zeta_h\), fixed decoder rows incur an additional deterministic residual at most \(C B\zeta_h\), since \(h_i\) enters both \(h_i\) and \(s h_i\). This assumes same transfer/gain/normalization, not unknown multiplicative state change. It is a bound for known ideal decoder rows used under bounded calibration discrepancy, not exact identification with uncertain masks.

## 2. An explicit physical family: every small residual two-mask solution pays a large gain

Fix \(\kappa\in[1,2]\), known \(q=1\) per cutoff unit, hence \(s\in[1/2,1]\), throughput \(\eta=(2s)^{-4}\in[1/16,1]\), and the incident target \(\tau=1\). Use, e.g., \(U=[1,5/4]\cup[7/4,2]\) in cutoff units with exterior moments from a common strict baseline; the following polynomial argument works on any fixed such active union with positive interval mass and the same throughput/density floor. The full bridge weight is \(w=q\eta\), independent of the deformation parameter. Set the real known shift
\[
 d_\rho=\zeta(s^2+\rho s^7,\ s^6),
\]
with \(\zeta>0\) fixed small and \(0\le\rho\le\rho_0\le1\). Strict positive spatial/target reserves can be common across this compact family when \(\zeta\) is small. Fixed known rescalings convert the true required rows to
\[
 t_\rho=(s^4,\ s^6+\rho s^{11},\ s^{10})^\top .
\]
Their quotient dimension is three. For \(\rho>0\) the quadratic relation normal is \(n_\rho=(s^2,-1,\rho s)^\top\), with full coefficient rank; at \(\rho=0\), its coefficient rank drops to two and it is the only degree-at-most-two relation modulo \(\Pi_3\), so the exact minimum jumps from two to three. One need not assume that a noise calculation at a full-field estimator has this singular structure: it is about a DC reconstruction certificate.

**Claim.** With any two physical masks in (1), for sufficiently small \(\Delta\) and \(0\le\rho\le\rho_0\),
\[
 B\ \ge\ c/(\rho+\Delta)
\tag{3}
\]
if \(\rho+\Delta>0\). At \(\rho=\Delta=0\) no such pencil exists. This remains valid even if the affine costs are excluded from B and B is just a bound on the absolute tag pencil coefficients. Constants are fixed by the cutoff/weight and coordinate norms, and do not depend on masks, pointwise mask derivatives, \(\rho\), or \(\Delta\). Indeed each actual h lies in \([0,1]\).

**Proof.** Write \(P=A_0+sA_1\). If its two columns have rank two over \(\mathbb R(s)\), take their cross product and normalize its real polynomial coefficient vector to Euclidean norm one. Write it \(\ell=\big(\sum \alpha_i s^i,\sum\beta_i s^i,\sum\gamma_i s^i\big)\) for \(i=0,1,2\). Then \(\ell^\top(t_\rho-b)=\ell^\top e\) and its weighted \(L^1\) norm is at most \(C\Delta\) because the fixed s region bounds the normalized normal uniformly. It is a polynomial of degree at most 13. The fixed weighted \(L^1(w,U)\) norm controls each coefficient on this finite polynomial space: on a positive-width subinterval w has a strict lower bound, hence this norm is nondegenerate and norm equivalence holds. The known affine \(b\) can affect only degrees \(\le3\), so the following high coefficients are all \(O(\Delta)\):
\[
 \begin{array}{c|rrrrrrrrr}
 \deg&4&5&6&7&8&10&11&12&13\\
 \hline
 &\alpha_0&\alpha_1&\alpha_2+\beta_0&\beta_1&\beta_2&
 \gamma_0&\gamma_1+\rho\beta_0&\gamma_2+\rho\beta_1&\rho\beta_2 .
 \end{array}
\]
Thus \(\ell=(-\beta_0)n_\rho+O_{\rm coef}(\Delta)\) uniformly for \(\rho\le1\), and normalization ensures \(|\beta_0|\) bounded below at small fixed \(\Delta\). This argument also rules out rank below two: a nonzero selected linear column and its direction at each s imply that all polynomial columns lie in the fixed span of its two real coefficient vectors. A nonzero constant left normal is then available (also if the whole pencil is zero); normalized, it cannot be \(O(\Delta)\)-close to the line of \(n_\rho\), whose unit-normalized \(s^2\) coefficient is uniformly bounded below.

Now \(\ell^\top P=0\) identically, so \(n_\rho^\top P\) has coefficient vector \(O(\Delta B)\). For a column \(p=(x,y,z)^\top\) with each coordinate affine, the degree-three coefficient of \(n_\rho^\top p\) is \(x_1\); the degree-two coefficient is \(x_0+\rho z_1\). Hence \(\|x\|_\infty\le C(\rho+\Delta)B\) for each column. The first target row \(s^4\) is at a fixed positive \(L^1(w,U)\) distance \(d_0\) from the affine rows. By its first equation in (1) and \(0\le h_i\le1\),
\[
 d_0\le \Delta+C(\rho+\Delta)B .
\]
Restrict \(\Delta<d_0/2\) and the preceding fixed thresholds to get (3). No absolute determinant size of the original pencil was assumed; normalization is legitimate only after excluding the rank-degenerate branch. This prevents hiding arbitrarily poor conditioning in very small cofactors.

**Attainment and bounded probability calibration.** For \(u>0\), exact algebraic generator functions are \(g_1=-s^4,\ g_2=s^5+u s^{10}\), with pencil columns \((-1,0,s/u)^\top\) and \((0,s,1/u)^\top\). They sum to \(t_u\) after multiplication by \(g_1,g_2\). These g are uniformly bounded on the full compact interval for \(u\le1\); use the fixed positive transforms \(h_i=1/6+g_i/24,\ h_0=1-h_1-h_2\). Indeed \(g_1\in[-1,0]\), \(g_2\in[0,2]\), so \(h_1\ge1/8,h_2\ge1/6\), and \(h_0\ge7/12\). Rescaling the coefficient columns by 24 and including the affine correction leaves \(B=O(1/u)\). Thus \(\Delta=0\) at \(u=\rho>0\), and using this deliberate code at a different \(\rho\) gives \(\Delta\le C|u-\rho|\). It does not decode an uncalibrated copy of a guessed mask: these are the actual designed/calibrated h at the chosen u.

For the **residual-plus-coefficient** objective in (1), and sufficiently small \(\xi>0\), the infimum over all legal two-mask designs and representations obeys
\[
 \inf(\Delta+\xi B)\ \asymp\ \min\{\xi/\rho,\sqrt{\xi}\},
\tag{4}
\]
where \(\xi/0=+\infty\) and the constants are uniform on the fixed \(0\le\rho\le\rho_0\). Upper: choose \(u=\max(\rho,\sqrt{\xi})\) in the explicit code. Lower: let \(y=\min\{\xi/\rho,\sqrt{\xi}\}\); if \(\Delta\ge y\) there is nothing to prove, and otherwise (3) implies \(\xi B\ge c\xi/(\rho+y)\ge(c/2)y\). For small \(\xi\), \(\Delta<y\) lies inside the proof's fixed residual thresholds. At \(\rho=0\) and zero error, two-mask approximate residuals can tend to zero but no two-mask exact code attains zero; at any nonzero noise band, (4) quantifies a useful reserve. This is not a minimax impossibility: actual jet errors may have dependencies or smaller directional uncertainty than the triangle objective, an arbitrary nonlinear decoder may exploit more information, and full category fields are another experiment. No stochastic conversion of \(\xi\) to shots or detector budget is asserted.

## 3. Strict count increase under an arbitrarily small known perturbation

At a fixed \(\rho_*>0\), change the second target representative to \(s^6+\rho_*s^{11}+\lambda s^{15}\) with \(\lambda\ne0\) arbitrarily small, by replacing \(d_{\rho_*,1}\) with \(d_{\rho_*,1}+\zeta\lambda s^{11}\). Efficiency, true incident target, actual support reserve, total incidence, and known exterior baseline moment table are unchanged. Any degree-at-most-two relation modulo \(\Pi_3\) would have to have zero **second** polynomial coefficient, since degrees 15–17 occur only from the \(\lambda s^{15}\) summand. The remaining degree ranges \([4,6]\) and \([10,12]\) are disjoint and force all other coefficients to vanish. The exact DC minimum therefore jumps from two to three for every \(\lambda\ne0\).

Keeping the two positive masks at \(u=\rho_*\) gives residual \(O(|\lambda|)\) and an \(O(\xi/\rho_*)\) signed measurement allowance. For that specific frozen code the actual exact DC same-law width is also \(\Theta(|\lambda|)\) under the shared bridge: the first, old second, and third rows are in its span, but \(s^{15}\) is not, since all mask-span polynomials have degree at most 11. Its quotient distance is fixed strictly positive at the chosen \(\rho_*\). Other codes may give a different constant; this is not a universal lower for arbitrary distorted calibrated masks, full optical fields, or finite poses. Small independent errors in the code probabilities are charged through the \(B\zeta_h\) bound above and are not assumed secretly known as actual h.

Dependencies: optics_airy_target_specific_minimum_exclusive_DC_tags_polynomial_pencil_20261223.md (exact rank normal forms); optics_airy_target_specific_mixed_spectral_label_DC_quotient_and_fixed_pose_boundary_20261223.md (paired DC transcript, exact width and prior). No run or external evidence.
