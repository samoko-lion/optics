# Near-span spectral calibration: exact-mean allowance and a local dual same-law lower

**Reviewed scope:** Global covariance ambiguity and estimate allowances linear in weighted L1 span distance; local exact same-law positive alternatives via bounded dual inverse on fixed interior, continuous a for smooth dual correction. Known rephase relabels poses/moment coordinates; covariance clipping can double operator error unless stronger contraction proved. Fixed/unknown centroid constraints separate, not global sharpness.

**Analytic donor, no simulations or calibration measurements.** Keep the known unit-normalized clear-Airy cutoff family, actual fixed square, exact registered open 2D raw pose mean, iid untagged incident spectrum with known positive continuous density q on a connected compact cutoff interval I, and known positive continuous scalar efficiency η≤1 and displacement d. Conditional *pre-optical post-shear* laws are independently variable positive normalized and uniformly compact. Target weighting τ≥0, ∫τ dν=1, defines true pre-optical covariance, with a positive isotropic intrinsic tensor prior when interpreting this as determinant-one SPD shear. Use one fixed angular unit. All comparisons below hold identical known q,η,d and τ across the alternatives. Write dμ=ηq dκ, a=τ/η, V=span{1,κ⁻¹}. A common coordinate rephasing by known x₀ is allowed; put d′=d−x₀, X=Z+d′, B=a d′. It relabels the registered pose coordinates and corresponding moments without changing the underlying physical observation experiment or states; the numerical raw mean at a fixed unrelabeled pose need not stay unchanged. True pre-optical source Z obeys |Z|≤R and |X|≤L over the admitted population.

## A. Uniform deterministic allowance

For a domain E⊆I let d_E(g,V)=inf_{v∈V}∫_E|g−v|dμ. On I define A=d_I(a,V) and C=inf_{w∈V²}∫_I|B−w|dμ, using Euclidean norm for the vector. These are weighted L¹ spectral approximation errors, not norms of a PSF fit and not assumed experimentally certified. The constant-gain scale is retained: μ(I)=∫ην need not be one.

From exact open-square means, the normalized Airy spectral cusp jets determine ⟨v E[X|κ]⟩ and ⟨v E[XXᵀ|κ]⟩ for every v∈V, with ⟨f⟩=∫ f dμ. This uses first imaginary sign, imaginary cusp-quadratic, real quadratic and the real cubic after subtracting the known pure Airy cubic. At coordinate x₀ the true target centroid and raw tensor are
\[
m=\langle a E[X|\kappa]\rangle-\langle a d'\rangle,\qquad
S=\langle a E[XX^\top|\kappa]\rangle-\langle
\operatorname{sym}(E[X|\kappa]B^\top)\rangle+\langle a d'd'^\top\rangle .
\]
For approximants v,w, plug in these observable rows with a→v and B→w only in the unknown parts. The deterministic error bounds are \(L\|a-v\|_1\) for m and \(L²\|a-v\|_1+2L\|B-w\|_1\) for S. Project the estimated centroid to the ball of radius R before subtracting its outer product; projection can't increase distance to true m, so the covariance allowance is
\[
(L^2+2RL)A+2LC.
\]
Alternatively, for *two equal-law worlds*, the conditional difference of the two PSD second tensors has operator norm at most L² (each lies in [0,L²I]); the centroid vector difference is ≤2L. The covariance diameter is bounded by
\[
\|\Sigma_1-\Sigma_2\|_{\rm op}\le (L^2+4RL)A+4LC.
\]
The infima are finite-dimensional L¹ approximation; an approximating sequence suffices. One may choose x₀ to reduce L/C, but changing coordinate origins is not measuring phase. Every admissible covariance is assumed to lie between \(\sigma_-I\) and \(\sigma_+I\) when claiming a uniform shear conversion. For \(\mathcal S(\Sigma)=\Sigma^{1/2}(\det\Sigma)^{-1/4}\), a spectrum-floor Lipschitz constant is \(1/(2\sigma_-)+\sqrt{\sigma_+}/(2\sigma_-^{3/2})\) in operator norm. Indeed the square-root difference solves a Sylvester equation and the exponential integral gives \(1/(2\sqrt{\sigma_-})\); differentiating determinant scale along the segment gives \(|D(\det^{-1/4})[D]|\le \|D\|/(2\sigma_-^{3/2})\). If needed, use a fitted covariance compressed back to the allowed eigenvalue interval, charging up to twice the certified operator-norm covariance error by Weyl and the triangle inequality; or use only the pairwise statement. The allowance requires exact jets; it provides no noisy patch extraction or unavoidable error of that order for each individual source.

## B. A quantitative adjoint that realizes the local L¹ dual

Fix J=(ℓ,u) with closure strictly interior of I and \(0<w_-\le q\eta\le w_+\) on J. Choose x₀ and a common baseline with a strict positive disk large enough to contain all the translated spatial bumps about \(x_0-d(\kappa)\) for \(\kappa\in J\), with strict support, tensor and shear slack. This is possible on a sufficiently small fixed J when such strict priors admit a compact baseline. It need not hold over the whole spectral interval.

The exact Airy cutoff ODE yields, for a spectral test γ compact in J, the optical null coefficient \(A_0\gamma+r^2B_0\gamma\) where
\[
 A_0\gamma=(\kappa^2(\kappa\gamma)')',\qquad
 B_0\gamma=-(\kappa\gamma)''+3\gamma' .
\]
The **whole** smooth local annihilator of V is available, with bounded amplitude, not just an unspecified subset. Let \(h\in C_c^\infty(J)\), \(\int h=\int h/\kappa=0\), and define
\[
 H(t)=\int_\ell^t h(s)\,ds,\qquad F(t)=\int_\ell^t H(s)s^{-2}\,ds,\qquad \gamma(t)=F(t)/t .
\]
Then H vanishes near both endpoints and F does too since \(F(u)=\int_\ell^u h(s)(s^{-1}-u^{-1})ds=0\). Extend γ by zero; \(A_0\gamma=h\) exactly. Direct differentiation gives
\[
 B_0\gamma=-h/\kappa^2+5H/\kappa^3-3F/\kappa^2,\qquad
 \|B_0\gamma\|_\infty\le
 [\ell^{-2}+5|J|\ell^{-3}+3|J|^2\ell^{-4}]\|h\|_\infty.
\]
Thus no bound on derivatives or numerical discretization of the dual weight is needed. For any continuous g and continuous a when the added a-row annihilator is imposed, Hahn–Banach L¹ duality gives
\[
 d_J(g,V)=\sup\big\{|\int_J gh\,d\kappa|:\ |h|\le q\eta,\
                   \int_J vh\,d\kappa=0\ \forall v\in V\big\}.
\]
The supremum is equally approached by smooth compact h on J. For clarity, cut off a bounded optimal/near-optimal test near the endpoints and mollify with nonnegative unit mass. The continuous positive weight permits \(|h_{\rm smooth}|\le q\eta+o(1)\); smooth approximants converge in L¹, so their moment defects vanish. Correct those defects by two fixed smooth bumps with invertible moment matrix (disjoint ordered support gives distinct averages of κ⁻¹), and rescale by \(1+o(1)\) using \(w_->0\). For an added annihilator a, use the same argument in the span \(V+\mathrm{span}\{a|_J\}\), choosing finitely many small test bumps with independent rows of an independent basis. Such bumps exist by continuity and point evaluation separation. No uniform mesh, test derivative or optimization rate is asserted.

Use once any smooth even unit-mass spatial χ supported in the stated disk reserve. For either derivative T below the signed physical conditional perturbation is
\[
\Delta f_\kappa(z)
=\frac{(A_0\gamma)T\chi(z-s_\kappa)+(B_0\gamma)(-\Delta)T\chi(z-s_\kappa)}{q\eta},\qquad
s_\kappa=x_0-d(\kappa).
\]
Its Fourier optical phase is common across κ; integrating \(H_\kappa(r)L_r^*\gamma\) gives zero at every k by the already-audited distributional identity, including κ=r. Conditional mass is unchanged. The \(h,B_0\gamma\) bounds together with \(w_->0\) give uniform \(\|\Delta f\|_\infty\) over all admissible dual tests and the unit directional derivative; there is a fixed \(\epsilon_*>0\) for which both \(f^0\pm\epsilon_*\Delta f\) are nonnegative and within the declared strict support/tensor/shear slack. Choose \(\epsilon_*\) separately for the two derivative orders if needed. One concrete bound for positivity is half the common baseline density floor divided by the displayed uniform perturbation bound; choose the smaller prior-interior bound as well. This is an analytic choice, not a calibrated perturbation. True iid untagged HIT/MISS laws are identical for all poses at all doses, and a separately paid independent point with the fixed same state has identical law.

## C. Three scopes for the exact-law lower

**Efficiency-weight guard, with exact fixed true centroid permitted.** Take \(T=\partial_E^2-\partial_N^2\). Every conditional centroid is unchanged. The two worlds have covariance difference \(4\epsilon_2\,\operatorname{diag}(1,-1)\int_J a h\) with unchanged trace. Taking a smooth satisfying \(|\int_J ah|\ge d_J(a,V)/2\) yields diameter at least \(2\epsilon_2 d_J(a,V)\) in operator norm. This holds for arbitrary admitted d.

**Displacement guard, exact fixed true centroid.** Take \(T=\partial_v\), |v|=1, and impose the extra moment \(\int ah=0\) if not automatic. Then both target centroids are unchanged and covariance difference is \(2\epsilon_1(vt^\top+tv^\top)\), where \(t=\int_J h B\). The right spectral distances are \(\max_j d_J(B_j,V+\mathrm{span}\{a|_J\})\). Taking h within half the largest coordinate dual and \(v\perp t\) gives a trace-free difference of operator norm ≥ \(\epsilon_1\max_j d_J(B_j,V+\mathrm{span}\{a|_J\})\). In particular, if the efficiency guard is exact, this is exactly a coordinatewise dual distance to V; the actual origin x₀ then does not affect it. For a strictly aligned model choose \(v=(t_E,-t_N)/|t|\), giving diagonal changes of opposite weak signs; using eigenvalues at most \(\sigma_+\), the resulting \(\log\) stretch gap is at least \(\epsilon_1|t|/\sigma_+\) by integrating the two log-coordinate slopes. This aligned alternative need not keep trace fixed.

**Displacement guard with unknown true center in the admitted SPD class.** A centered common baseline and symmetric ± perturbations permit use of the full V-dual without the extra constraint. The target centroids may change with opposite signs, but their squared outer-product terms **cancel between the two worlds**. The same formula and lower then hold using \(\max_j d_J(B_j,V)\). Choose \(v\perp t\) for equal traces, without asserting exact fixed or per-color centering. The two local guards \(d_J(a,V)\) and \(\max_j d_J(B_j,V)\) control the guard in any fixed origin up to fixed coordinate factors, since \(d_J((ad)_j,V)\le d_J(B_j,V)+|x_{0,j}|d_J(a,V)\). Neither local diameter statement requires unknown optical phase or different allowed cutoffs in the two worlds.

In the equal-trace constructions a lower for actual shear matrices follows directly. With common trace T₀ and admissible shear-matrix norm at most K, \(\Sigma=T_0 \mathcal S^2/\operatorname{tr}(\mathcal S^2)\) and \(\operatorname{tr}(\mathcal S^2)\ge2\). The triangle inequality and \(|\operatorname{tr}D|\le2\|D\|_{\rm op}\) give \(\|\Sigma_1-\Sigma_2\|\le3T_0K\|\mathcal S_1-\mathcal S_2\|\). Intrinsic profiles are each world's full determinant-one pullback, preserving all conditional positivity and the target-specific isotropic tensor after selecting the draw inside the strict prior. An exact law pair gives at least half its parameter gap in worst-case expected norm or RMSE, regardless of repeat dose; the pair-dependent bound is not a calibrated loss for an individual source.

**Limits.** The global L¹ allowance and local exact pairs have different domains. No equality of these constants, global sharpness, or uniform performance when reserves, positivity or cutoff bounds shrink is claimed. The exact-center displacement lower can lose the modes in the additional span of a when the efficiency guard is not exact; no stronger fixed-center local statement is asserted by this construction. These are fixed unit-incident untagged optical laws, not a statement about retained color or loss labels, finite-noise analytic continuation, unknown true phase/efficiency, per-color centered priors in the displacement branch, actual pupil transfer, or instrument calibration.
