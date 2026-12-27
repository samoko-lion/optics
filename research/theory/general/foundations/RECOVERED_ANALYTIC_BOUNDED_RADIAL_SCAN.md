# Bounded two-dimensional radial Airy scans: a standalone analytic reconstruction

This note reconstructs the mathematical result and its proof. It is not a copy of an original archive, a recovery of source code, or a new numerical replay.

## Physical and prior assumptions

Use angular spatial frequency and \(\widehat f(k)=\int e^{-ik\cdot x}f(x)\,dx\), with inverse factor \((2\pi)^{-2}\). Fix a known centered, normalized monochromatic clear-Airy intensity \(P\) with cutoff \(\kappa>0\). Its radial optical transfer is
\[
 H(r)=\frac2\pi\left[\arccos(r/\kappa)
       -(r/\kappa)\sqrt{1-(r/\kappa)^2}\right]\quad(0\le r\le\kappa),
 \qquad H(r)=0\quad(r>\kappa).
\]
Fix a single native square \(Q=[-p/2,p/2]^2\) of positive pitch \(p\). Only its registered center \(x\) is translated, on a fixed bounded open **two-dimensional** patch \(U\); the square is never rotated, resampled or recentered on observed data. The unblurred intrinsic profile \(\mu\) is a radial probability measure in the fixed disk \(B_R\) with second radial moment \(M_2=\int |z|^2\,d\mu(z)\ge m_*>0\). The scalar aligned shear uses
\[
 S_a=\operatorname{diag}(a,a^{-1}),\qquad
 a\in[a_-,a_+]\subset(1,\infty),\qquad
 \xi=\log a,\qquad g=\tanh\xi .
\]
Take a nontrivial compact interval. The center, axes, true incident normalization and optical transfer are exact inputs. The raw hit probability is
\[
 Y_{a,\mu}(x)=\int\!\int_{x+Q}P(y-S_a z)\,dy\,d\mu(z).
\]
It is not conditioned on a hit. All conclusions below concern the ideal model, not measured PSF accuracy, detector overhead or population selection.

## First and second moments from the correct Fourier quantity

Because the square is centered, its transform is
\(W(k)=p^2\operatorname{sinc}(pk_1/2)\operatorname{sinc}(pk_2/2)\),
where \(\operatorname{sinc}t=\sin(t)/t\). The normalized source characteristic appears as
\[
 \widehat Y(k)=W(k)H(|k|)\varphi_\mu(S_a^\top k).
\]
Near zero both known transfer factors are nonzero. After dividing them there, the source characteristic has first derivative \(-i\,\mathbb E S_a Z\) and Hessian \(-\mathbb E[(S_a Z)(S_a Z)^\top]\). These differentiations are justified by compact intrinsic support. The central tensor subtracts the first-moment outer product. They are **not** the ordinary spatial moments of the Airy-blurred intensity.

More explicitly, for a unit \(e\) and \(t\downarrow0\) the aperture-divided transform has imaginary first term \(-t\,e^\top\mathbb E S_aZ\) and real part
\[
 \operatorname{Re}\frac{\widehat Y(te)}{W(te)}
  =1-\frac{4t}{\pi\kappa}-\frac{t^2}{2}\mathbb E[(e^\top S_aZ)^2]+O(t^3).
\]
This follows from the one-sided Airy expansion \(H(t)=1-4t/(\pi\kappa)+O(t^3)\), the compact-source sine and cosine expansions, and multiplication. The real difference at \(0,t,2t\) with coefficients \(1,-2,1\) cancels the constant and cusp; its negative divided by t² tends to that directional second moment. It is important not to differentiate the undivided Airy cusp as if it were a twice differentiable image characteristic.

Radiality gives zero intrinsic centroid and \(\mathbb E[ZZ^\top]=(M_2/2)I\). Thus the measured pre-Airy central tensor is \(T=(M_2/2)S_a^2\). Its directional quadratic values on the two axes and their unit diagonal determine \(T\); the scalar size cancels in
\[
 S_a=T^{1/2}/(\det T)^{1/4},\qquad
 \frac{T_{11}-T_{22}}{\operatorname{tr}T}=\frac{2g}{1+g^2}.
\]
The normalization uses positive size and \(\det S_a=1\). The compact Fourier support of \(\widehat Y\) makes \(Y\) real analytic. Thus equality of two exact mean functions on \(U\) gives equality globally and hence the same shear. This step alone is exact identifiability, not stability in finite data.

## A local moment-sensitive witness on the open patch

**Deterministic theorem.** On the stated aligned radial class there is a finite constant \(C\) such that any two admissible states satisfy
\[
 |\log a-\log b|
 \le C\|Y_{a,\mu}-Y_{b,\nu}\|_{\infty,U}.
\]
The constant is existential and is not an instrument tolerance.

Write \(u=k_1^2+k_2^2\), \(h(u)=H(\sqrt u)\), and \(\Phi_\mu(t)=\varphi_\mu(te_1)\). Multiplying the Fourier field by \(k_1 k_2\) changes its square factor to
\[
 C_p(k)=4\sin(pk_1/2)\sin(pk_2/2)
        =\sum_{\sigma\in\{\pm1\}^2} c_\sigma
          e_\sigma(k),\qquad e_\sigma=e^{i(p/2)(\sigma_1 k_1+\sigma_2 k_2)},
\]
where every \(c_\sigma\ne0\). Let \(J\) be rotation by \(90^\circ\) and \(D_a=(S_a^{-1}JS_a k)\cdot\nabla_k\). It differentiates in the angular coordinate on \(k=S_a^{-1}t(\cos\theta,\sin\theta)\), and kills \(\Phi_\mu(|S_a k|)\). Direct differentiation of the transfer gives
\[
 h'(u)=-\frac{2}{\pi\kappa^2}\frac{\sqrt{\kappa^2-u}}{\sqrt u},
 \qquad
 \frac{h''(u)}{h'(u)}=-\frac{\kappa^2}{2u(\kappa^2-u)}.
\]
On ordinary interior arcs with \(D_a u\ne0\), \(D_a^2h=cD_a h\) for the rational coefficient
\(c=(D_a^2u)/(D_au)-\kappa^2D_au/[2u(\kappa^2-u)]\).
With \(\lambda_\sigma=D_a e_\sigma/e_\sigma\), the coefficients in
\[
 D_a^j e_\sigma=\alpha_{\sigma j}e_\sigma,\qquad
 D_a^j(he_\sigma)=(\alpha_{\sigma j}h+\beta_{\sigma j}D_ah)e_\sigma
\]
start at \((1,0)\) and obey
\[
 \alpha_{\sigma,j+1}=D_a\alpha_{\sigma j}+\lambda_\sigma\alpha_{\sigma j},
 \quad
 \beta_{\sigma,j+1}=\alpha_{\sigma j}+D_a\beta_{\sigma j}
                        +(c+\lambda_\sigma)\beta_{\sigma j}.
\]
Signed maximal minors of the eight coefficient rows in columns \(j=0,\ldots,8\) produce an operator \(L_a=\sum_{j=0}^8 q_j D_a^j\) annihilating the eight functions \(e_\sigma,he_\sigma\). Clear the common rational denominators to obtain polynomial coefficients in \(k\), smoothly depending on \(a\) on the admitted interval. The final observable divides by no vanishing angular factor.

Here is the nondegeneracy step. On a small candidate ellipse put \(z=e^{i\theta}\) so \(k_1=t(z+z^{-1})/(2a)\), \(k_2=ta(z-z^{-1})/(2i)\). Since \(a\ne1\), \(u(z)\) has a nonzero \(z^2\) coefficient. At large \(u\), a continued branch satisfies \(h'(u)=K[1-\kappa^2/(2u)+O(u^{-2})]\), \(K\ne0\). The residue of \(h'(u(z))u'(z)\) at infinity is nonzero because \(u'(z)/u(z)=2/z+O(z^{-3})\). Thus after a large loop the derivative branch returns, but \(h\) gains a nonzero additive period. Paths can avoid the finitely many preimages of \(0,\kappa^2\) and the origin. Each \(e_\sigma\) becomes \(\exp(A_\sigma z+B_\sigma/z)\), with the \(A_\sigma\) the four distinct exposed corners of a rectangle. Along a ray strictly dominated by one corner, a nonzero Laurent-polynomial coefficient of its exponential could not decay exponentially. Thus the four exponentials are independent over Laurent polynomials. Applying the loop to any relation \(h\sum p_\sigma e_\sigma+\sum q_\sigma e_\sigma=0\) with Laurent-polynomial coefficients and subtracting first forces the \(h\)-sum to vanish, and then the plain sum. In particular, the eight analytic functions are independent.

Their Wronskian is therefore nonzero on some ordinary arc; there the rational coefficient rows are related to the Wronskian rows by invertible blocks with factor \(D_a h\), so the order-eight leading coefficient does not vanish identically. Its local solution space is spanned by the eight functions. The spin function \(h C_p\cos(2\theta)\) does not belong to this space, since \(\cos(2\theta)=(z^2+z^{-2})/2\) would introduce nonconstant Laurent coefficients with nonzero \(c_\sigma\) into the \(h\)-sum. Hence \(L_a(hC_p\cos(2\theta))\) is nonzero at interior frequencies.

The possible Fourier distributional boundary terms of \(L_a(k_1k_2\widehat Y)\) are supported at the origin and the cutoff circle, with order at most eight. Multiplication by \(\chi=[u(u-\kappa^2)]^9\) annihilates them: its jets through order eight vanish on both supporting sets (locally these distributions involve derivatives normal to the circle, or derivatives of a delta at the origin). It is nonzero in the ordinary interior. Let \(O_a\) be the physical-space differential operator with Fourier action \(\chi L_a(k_1k_2\,\cdot)\). Fourier differentiation and multiplication by polynomials become local physical multiplication and differentiation. Hence \(O_aY_{a,\mu}=0\) for every admitted radial \(\mu\), and its adjoint applied to a smooth test supported in \(U\) still has support in \(U\).

At fixed candidate \(a\), differentiating the model with respect to \(\log b\) at \(b=a\), holding its source fixed, gives the Fourier radial derivative factor \(t\Phi_\mu'(t)\cos(2\theta)\). For small \(t\), \(-\Phi_\mu'(t)=\mathbb E[Z_1\sin(tZ_1)]\ge tM_2/4\), since \(|tZ_1|\le1\) and \(\sin z/z\ge1/2\). The nonzero spin witness therefore detects a genuine first shear derivative. Its analytic spatial transform cannot vanish on the open patch, so some compactly supported spatial test detects it. Compactness of the radial probability-measure prior and stretch interval, continuity, and uniform bounds on the first two parameter derivatives yield finitely many fixed test functions and a uniform positive first-order margin. The radial profile can differ between worlds: both profiles at the same candidate stretch are annihilated, and Taylor's theorem for one fixed profile across the stretch change gives the nearby separation. For separated stretches compactness and exact identifiability give a positive minimum patch discrepancy. These two arguments prove the deterministic theorem.

## Finite-dose theorem in the same specified experiment

For \(n\) independent uniform commanded poses on \(U\), record each pose \(X\) and one true Bernoulli hit or MISS \(H\) with \(\mathbb E[H\mid X]=Y_{a,\mu}(X)\). The bounded score \(|U|H\phi(X)\) estimates any fixed compactly supported feature integral \(\int_U\phi Y\) without bias. If cofactor coefficients or adjoint scores are complex, split into real and imaginary components. All features can use the same marks, with no independence across features assumed. The polynomial differential adjoints above are finite linear combinations of a fixed finite dictionary of such features, with bounded candidate-dependent coefficients. Consequently the unknown local witness rows have uniform sampling error \(O(n^{-1/2})\) in RMS.

The local witness is insufficient to rule out remote roots by itself. A finite additional set of supported bump integrals separates every pair with stretch gap at least a fixed local radius: each pair is separated by some bump by analyticity and exact identification, and the far-pair set is compact. Evaluate those features on the same trials and measure their discrepancy to the full feasible feature image at each candidate stretch. The maximum of this feasible-set distance and the local witness norm vanishes at truth and is bounded below by a positive constant times the stretch gap. The stable empirical objective, evaluated on a deterministic \(O(n^{-1/2})\)-mesh, gives uniform \(O(n^{-1/2})\) shear RMSE by the minimum-residual triangle. At the nearest mesh point the ideal objective is \(O(n^{-1/2})\) by evaluating the true profile at that point, not by assuming the fitted profile is known. On a prior already within the qualified local radius the far dictionary may be omitted. This is an existence proof using exact model distances or certified objective approximations, not a numerical implementation.

A matching lower order holds even if one allowed radial profile is known and poses are adaptively chosen in the same bounded closure. The normalized Airy density is positive almost everywhere; the finite aperture and its complement both have positive mass. Compactness supplies a positive uniform hit/MISS floor on the pose and stretch sets. The known bandlimit and compact source support bound the derivative of the hit probability with respect to \(\xi\), giving per-trial Bernoulli KL \(O(|\xi-\xi'|^2)\). Conditional on a common past, the adaptive pose kernel is common and contributes zero KL. Compare two interior log stretches separated by a sufficiently small fixed multiple of \(n^{-1/2}\); the transcript KL is bounded and Pinsker leaves nontrivial testing error. The squared-loss reduction gives worst-case RMSE \(\Omega(n^{-1/2})\), with compact equivalence of \(g\) and \(\xi\). If the rule stops early, pad with parameter-free outputs. No trial, whether hit or miss, is a free resource.

These are separate statements about exact bounded-open mean fields and a specific, finite, ideal registered incident law. They do not justify treating a finite raster as an open analytic set; moving to line scans, unknown orientation, roundness, tensor-isotropic but nonradial sources, chromatic unknowns, a selected population, or real read noise requires a different proof and resource ledger. No original software or execution evidence is implied by this reconstruction.

Recovery status: this newly written analytic account is based on earlier checked mathematical results; the exact reconstructed text has received independent mathematical review with the stated copy and scope repairs (see RECOVERED_ANALYTIC_THREE_DOCUMENT_REVIEW.md). This review is not human sign-off. It is not an original historical file nor a fresh numerical replay. Separate hash-identical nominal 9/225 source recovery is recorded elsewhere.
