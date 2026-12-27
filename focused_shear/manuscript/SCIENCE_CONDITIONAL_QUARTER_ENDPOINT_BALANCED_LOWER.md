# Balanced constants at the quarter-rate lower: an explicit conditional endpoint

Internal analytic research record, independently cross-checked; human verification unrecorded. Keep the actual bounded adaptive hit/MISS law, fixed known separated Airy cutoffs, exact known phases and positive prewindow weights, strict centered smooth compact baseline, and aggregate-tensor lower scope of the [near-quarter bound](SCIENCE_TOP_TWO_DEGREE_NEAR_QUARTER_LOWER.md). The earlier near-quarter lower has been independently audited. Below are the precise additional inequalities and the resulting conditional endpoint; this does not assert optimality or a general endpoint for all bounded pose sets.

## Uniform weight and top-shell spin strengthened to order M²

Use the same aperture sign polynomial \(C(k)=\prod_{i=1}^2\prod_{j\le\lfloor p\kappa/(2\pi)\rfloor}(1-(k_i/(2\pi j/p))^2)\) in one active band of cutoff κ. The normalized square transform B makes BC≥0 on the passband. For a smooth even and swap-invariant probability χ_M supported in radius ρ, where κρ≤π/3 and the radius-ρ disk about the registered pre-optical origin is strictly inside a positive baseline region, \(\widehat\chi_M\) is real and in [1/2,1] on the disk. Accordingly \(W_M=H_\kappa BC\widehat\chi_M\) has a uniform upper bound b⁺ and a strictly positive uniform floor b on a chosen central square [−a,a]² within the disk, independently of M. All norm constants below are uniform in this class of χ_M.

Let \(d=M-2\ge2\), and \(R_d\) be the \(L^2(W_M)\) Riesz representative of \(\ell(P)=-P_{11}(0)+P_{22}(0)\) on degree ≤d. It has separate evenness and swap antisymmetry by uniqueness. There is a uniform lower \(\|R_d\|_{W_M}\ge c d^3\): take the localized polynomial product difference
\[
 P_j(k_1/\kappa)P_l(k_2/\kappa)-P_l(k_1/\kappa)P_j(k_2/\kappa),\quad P_j(u)=[T_j(u)/(ju)]^2,
\]
where j=4q+1, l=2q+1, \(q=\lfloor d/12\rfloor\). Its degree ≤d, spin \(4(j^2-l^2)/(3\kappa^2)\gtrsim d^2\), and norm \(O(d^{-1})\) follow from the odd-j sine formula, \(\int_{-1}^1P_j^2\le4/j\), and \(W_M\le b^+\). This gives the stated Riesz-norm lower by duality.

There is also a bulk polynomial sup bound \(\sup_{|k_i|\le a/2}|P(k)|\le C(d+1)\|P\|_{W_M}\) for all polynomials of degree ≤d. Form \(\sin\theta\sin\phi\,P(a\cos\theta,a\cos\phi)\); its normalized Fourier coefficient ℓ² norm is bounded by a fixed multiple of the central-square \(L^2\) norm by the sine Jacobians. Its frequency rectangle has at most (2d+3)² entries. Cauchy–Schwarz bounds its real sup by \(C(d+1)\|P\|_{W_M}\). Divide by the sine factors only on the central half-square, where their product is at least 3/4. Hence a disk of radius \(c_1/(d+1)\) about zero contains at most half the \(W_M\) norm-squared mass of \(R_d\) when the fixed \(c_1\) is sufficiently small: square the bulk bound, multiply by b⁺ and the disk area. Consequently
\[
 I_d=\int |k|^2 R_d(k)^2 W_M(k)\,dk
 \ \ge\ c_2(d+1)^{-2}\|R_d\|_{W_M}^2
 \ \gtrsim d^4.
\]

Let \(Z=(I-\Pi_d)(|k|^2 R_d)\), with \(\Pi_d\) the degree-≤d weighted projection. Because \(\ell(|k|^2P)=0\) for any polynomial and the projected term pairs with \(R_d\), \(\ell(Z)=-I_d\) and \(\|Z\|_{W_M}\le\kappa\sqrt{I_d}\). Thus \(L_M=-Z/\|Z\|_{W_M}\) has unit norm, degree at most M, orthogonal moments through M−2 and spin \(\ell(L_M)\ge c_3M^2\), with both optical symmetries. This strengthens the constant spin lower; it does not require an orthogonal-polynomial asymptotic.

## Explicit realization constant and physical remainder

Choose χ₀ a fixed smooth unit probability bump of radius at most ρ/2 with the same symmetries. Let \(h=\rho/(2\sqrt2 M)\), and \(\chi_M=\chi_0*\nu_h^{*M}\) for \(\nu_h\) uniform on [−h,h]². The added displacement radius is at most \(\sqrt2 Mh=\rho/2\), and the Fourier positivity assumed above is uniform by the support bound. A derivative of ν_h in either coordinate is the difference of two normalized edge measures divided by 2h, with total variation norm 1/h. Move the **fixed** aperture polynomial C's derivatives onto the fixed bump, \(\xi=C(D/i)\chi_0\). Realize \(\widehat f_M=L_M C\widehat\chi_M\) as \(f_M=L_M(D/i)(\xi*\nu_h^{*M})\). For a monomial \(\partial^\alpha\) of the degree-M polynomial L_M assign its |α|≤M derivatives to distinct small-square factors; any additional fixed derivatives are taken on ξ. Thus its \(C^s\) cost is bounded by \(\|\xi\|_{C^s} h^{-|\alpha|}\). The fixed aperture degree does not appear in the growing cost.

For the weighted monomial norm \(\|L_M\|_h=\sum_\alpha|c_\alpha|h^{-|\alpha|}\), the same angle substitution gives the second-kind Chebyshev expansion
\[
 L_M(k)=\sum_{i+j\le M}b_{ij} U_i(k_1/a)U_j(k_2/a),\qquad \sum|b_{ij}|^2\le C .
\]
Total degree i+j≤M follows from the triangular polynomial basis, and the coefficient bound from the sine-sine torus L² identity and the uniform central floor. Put \(D_h=1+2/(ah)\). The recurrence bounds the weighted monomial norm of \(U_i(k_1/a)\) by \(D_h^i\), and similarly in the other variable. Then
\[
 \|L_M\|_h
 \le C\left[\sum_{r=0}^M(r+1) D_h^{2r}\right]^{1/2}
 \le C'\sqrt M\, (b_s M)^M,\qquad b_s=\frac{4\sqrt2}{a\rho}.
\]
For the last step, eventually \(D_h\ge2\), so the geometric sum costs \(O(\sqrt M D_h^M)\), and \(D_h=1+b_s M\) gives \(D_h^M\le e^{1/b_s}(b_s M)^M\). Consequently \(\|f_M\|_{C^s}\le D_s\sqrt M(b_s M)^M\) with fixed D_s. Its mass, center, trace and mixed moment vanish by symmetry, and its spin is \(\ell(L_M)\) because \(C(0)\widehat\chi_M(0)=1\) and the residual's value and first derivatives vanish at zero.

On X set \(K=\kappa\sup_{x\in X}|x-d_b|\). If K=0 all the pose values of this perturbation vanish and the exact finite-menu argument already applies. For K>0, the exact expression for the response transform is \(A W_M L_M\). All spatial jets through M−2 vanish, and Cauchy–Schwarz with W_M and the real exponential Taylor remainder prove
\[
 \|(K_\kappa*f_M)(\cdot-d_b)\|_{\infty,X}
 \le C_0 K^{M-1}/(M-1)!\le V_M:=C_o M(b_o/M)^M,\quad b_o=e K .
\]
The last step uses \((M/(M-1))^{M-1}\le e\), so \(C_o=C_0/K\) is sufficient. All constants may depend on the fixed geometry but not M or policy.

## Balanced incidence and rounding; conditional endpoint

Use the enlarged source guard \(U_M=C_s M^{3/2}(b_s M)^M\) with any fixed C_s>0 large enough for the displayed fixed model; its additional M factor ensures that \(t f_M/w_b\) tends to zero in every fixed \(C^s\) whenever \(t\le a_0/U_M\), for fixed a₀>0. Choose a₀ no greater than half the active band weight times its positive perturbation-disk baseline floor. Let η>0 bound the baseline hit and MISS probabilities uniformly on X and choose \(b_0=\eta/8\). Set
\[
 t=\min\{a_0/U_M,\ b_0/(\sqrt n\,V_M)\}.
\]
For all large n at the degrees chosen below this produces an admitted nonnegative source with all required exact and strict guards, mean difference ≤\(b_0/\sqrt n\), and spin gap ≥\(c_3M^2 t\). Conditional Bernoulli KL under every common bounded causal policy is ≤1/16 for n paid incidents, since the perturbed raw hit and MISS have floors ≥η/2; an independent identical reference factor or identical conditional reference kernel at common histories contributes no divergence. Hence worst-case RMSE is at least a fixed fraction of this spin gap. Optional actual aligned shear under strict aggregate isotropy follows from the same positive tensor determinant normalization; no full-radial or exact fixed intrinsic size asserted.

To pick the integer degree, let \(R_M=U_M/V_M\) and \(T=(a_0/b_0)\sqrt n\). The ratio \(R_M=(C_s/C_o) M^{1/2}(b_s/b_o)^M M^{2M}\) increases eventually and \(R_{M+1}/R_M\le C(M+1)^2\). Choose whichever of the eventually consecutive degrees bracketing T has smaller \(|\log(R_M/T)|\). At that M the exact balance formula is
\[
 t=\frac{\sqrt{a_0b_0}\,n^{-1/4}}{\sqrt{U_MV_M}}\,
       \exp[-|\log(R_M/T)|/2].
\]
The bracketing choice loses at most a factor \( (R_{M_-+1}/R_{M_-})^{1/4}\le C\sqrt M\), where M₋ is the lower degree. Also \(M\sim \log n/(4\log\log n)\) since \(\log R_M=2M\log M+O(M)\), and \(U_M V_M=C_s C_o M^{5/2}(b_s b_o)^M\). Consequently
\[
 {\rm RMSE}_{\rm minimax}
 \ \ge\ c\, n^{-1/4} M^{1/4}(b_s b_o)^{-M/2}.
\]
With the **explicit extra geometry condition**
\[
 b_s b_o=\frac{4\sqrt2\,e\,\kappa\,\sup_X|x-d_b|}{a\rho}\le1
\]
this is a pure quarter-power lower, with at least the shown \(M^{1/4}\) factor. This condition is nonempty for a sufficiently small fixed open patch around the active phase d_b within the declared source-size baseline, not a property assumed of an arbitrary bounded patch or a claim about practical field size. If the product exceeds one, the same result gives the previous power with an explicit subexponential deficit; it is not an impossibility result for the pure endpoint on that patch. One cannot transfer a lower from a small allowed-pose subset to a larger adaptive experiment. This upper bounds the cost of a specific family and neither identifies the optimal constants nor establishes statistical optimality.

Static analytic proof only; no numerical optical calculation or practical instrument result.
