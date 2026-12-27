# Spatial power lower: fixed-degree aperture sign correction and near-order-one Gevrey cost

Internal analytic research record, independently cross-checked; human verification unrecorded. Same known-phase, known-cutoff, positive-weight compact conditional morphology and bounded adaptive hit/MISS class as the [spatial Taylor cancellation construction](SCIENCE_SPATIAL_JET_CANCELLATION_POWER_LOWER.md). The argument is repeated with exact guards below. No rate optimality is claimed.

## Fixed aperture correction costs no cancellation degree

Fix the active Airy cutoff κ, one positive science weight w_b, and the centered square of pitch p and area A. Use square-aligned coordinates. Its normalized real Fourier factor is \(B(k)=\operatorname{sinc}(pk_1/2)\operatorname{sinc}(pk_2/2)\). Let \(z_j=2\pi j/p\), \(J=\lfloor p\kappa/(2\pi)\rfloor\), and
\[
 C(k)=c(k_1)c(k_2),\qquad c(u)=\prod_{j=1}^J[1-(u/z_j)^2],
\]
with empty product one. On |u|≤κ, c and the axis sinc both start positive and have the same real simple sign-changing zeros (a boundary zero is harmless). Thus \(B C\ge0\) on the entire passband, \(C(0)=1\), and C is a fixed polynomial of degree 4J, independently of the projection degree or sample size.

Choose a smooth nonnegative unit bump χ invariant under both axial reflections and exchange. Its support lies within the chosen strict baseline's positive disk about the pre-optical coordinate origin and within radius ρ≤π/(3κ), so \(\widehat\chi\) is real with \(1/2\le\widehat\chi\le1\) on the disk. Use \(W(k)=H_\kappa(k)B(k)C(k)\widehat\chi(k)\) as a nonnegative \(L^2(W)\) weight on the passband. For explicit guards, set
\[
 a=\min\{\kappa/(4\sqrt2),\,z_1/4\},\quad
 b=\tfrac12 H_\kappa(\kappa/4)\operatorname{sinc}(\pi/4)^2 (15/16)^{2J},\quad
 b^+=\prod_{j=1}^J(1+(\kappa/z_j)^2)^2 .
\]
Then \(W\ge b>0\) on [−a,a]² and \(W\le b^+\) on the disk. These constants are uniform over all the small-support unit bumps under consideration. The correction avoids any large-degree Taylor approximation to the aperture and stays within the same spatial support when implemented as derivatives of χ.

## Uniformly guarded projection fraction

For real polynomials write \(\mathcal L(P)=-P_{11}(0)+P_{22}(0)\). If \(\deg P\le d\), use \(v(\theta,\phi)=\sin\theta\sin\phi\,P(a\cos\theta,a\cos\phi)\). Its unnormalized torus L² norm is at most \(2\|P\|_{L^2([-a,a]^2)}/a\) by changing variables in four quadrants. The trigonometric coefficient ℓ² norm is therefore at most \(\|P\|_{L^2(W)}/(\pi a\sqrt b)\). At \((\pi/2,\pi/2)\), \(a^2\mathcal L(P)=v_{\phi\phi}-v_{\theta\theta}\). Each frequency index has magnitude at most d+1. The coefficient weight |j²−l²| is ≤(d+1)²; the square root of their number is ≤3(d+1). Hence
\[
 |\mathcal L(P)|\le C_l(d+1)^3\|P\|_{L^2(W)},\qquad C_l=3/(\pi a^3\sqrt b).
\]

For the high-degree witness use odd \(j=4q_M+1,\ l=2q_M+1,\ q_M=\lfloor M/12\rfloor\), and the even polynomials \(P_j(u)=[T_j(u)/(ju)]^2\), with unit value at the removable origin. The geometric sine identity gives \(0\le P_j(u)\le\min(1,(j|u|)^{-2})\) on [−1,1] and \(\int P_j^2\le4/j\); the expansion at zero gives \(P_j''(0)=-2(j^2-1)/3\). The product difference \(P_j(k_1/\kappa)P_l(k_2/\kappa)-P_l(k_1/\kappa)P_j(k_2/\kappa)\) has degree at most M, is separately even and swap-antisymmetric, and has spin \(4(j^2-l^2)/(3\kappa^2)\). For M≥24, j≥M/6 and l≥M/12, with \(j^2-l^2\ge j^2/2\). The unnormalized spin is ≥\(M^2/(54\kappa^2)\) while its \(L^2(W)\) norm is ≤\(8\kappa\sqrt{b^+}/\sqrt{jl}\le72\kappa\sqrt{b^+}/M\). Thus its unit-norm normalization has spin ≥\(c_h M^3\) with \(c_h=1/(4000\kappa^3\sqrt{b^+})\).

Fix
\[
 \theta=\min\{1/4,\,(c_h/(16C_l))^{1/3}\},\qquad d=\lfloor\theta M\rfloor .
\]
Project that normalization off all polynomials of total degree ≤d in \(L^2(W)\). The residual L_M has norm at most one, inherits evenness and swap antisymmetry, kills all W-weighted moments through degree d, and has spin at least \(c_h M^3/2\) for all large M because d+1≤2θM. These bounds are uniform across χ choices. Its monomial coefficient norm is ≤\(C_1^M\): the same sine-sine representation of v has coefficient bounds from its fixed torus L² norm and at most (M+1)² terms; after dividing by the sines the basis consists of Chebyshev second-kind polynomials \(U_{j-1}(k_i/a)\), whose coefficient norms are bounded by \((1+2/a)^j\) via their recurrence. This coefficient bound needs no frequency grid or computed optimizer.

## Nearly order-one derivatives with one fixed bump

For any fixed positive integer q let \(b_q(t)=e^{-t^{-q}}\) for t>0, and zero otherwise; make χ from a scaled, normalized two-dimensional product of \(b_q(1+u_i)b_q(1-u_i)\), supported within the same predetermined ρ. To verify bounds, on the complex circle \(|z-t|=t/(4q)\) one has \(|\arg z|\le1/(3q)\) and \(|z|\le t(1+1/(4q))\), so \(\Re(z^{-q})\ge c_0t^{-q}\), \(c_0=e^{-1/4}/2\). Cauchy gives \(|b_q^{(k)}(t)|\le k!(4q/t)^k e^{-c_0 t^{-q}}\). The maximum of \(t^{-k} e^{-c_0t^{-q}}\) equals \((k/(qec_0))^{k/q}\) for k>0; with \(k!\ge(k/e)^k\) this yields \(C_q^{k+1}(k!)^{s}\), \(s=1+1/q\). The pointwise bound tends to zero at t=0 for each derivative, giving smooth compact flat extension. Products, rescaling and normalization preserve this Gevrey-order bound, with fixed constants depending on q. q will be selected once for a desired exponent, never increased with n.

The signed perturbation with \(\widehat f_M=L_M C\widehat\chi\) is a real constant-coefficient differential polynomial of χ, using \(i^{-|\alpha|}\partial^\alpha\) for monomial \(k^\alpha\). Its order is at most M+4J. It is supported within the unchanged bump, has zero mass, centroid, off-diagonal and trace moments, and its spin equals \(\mathcal L(L_M)\), since \(C(0)\widehat\chi(0)=1\) and the residual's value and first derivatives vanish at zero. For any fixed integer r≥0 its \(C^r\) norm has log upper bound \(s M\log M+O_{q,r}(M)\), from the coefficient norm and the fixed extra degree. With any fixed ε>0 choose \(t_M=\exp[-(s+\varepsilon)M\log M]\). Adding \(t_M f_M/w_b\) to the one baseline density tends to zero in every fixed smooth norm and thus preserves positivity, support, exact moment guards, and other strict baseline margins.

## Full leading spatial cancellation and lower exponent

The actual aperture response now has Fourier transform exactly \(A W L_M\). After the fixed known phase shift, subtract the order-d spatial exponential polynomial inside the inverse Fourier integral; every term is zero by projection. Uniformly on fixed bounded X the resulting mean difference is at most
\[
 C t_M K^{d+1}/(d+1)! = \exp[-(s+\varepsilon+\theta)M\log M+O(M)]
\]
for a fixed K≥1 bounding \(\kappa|x-d_b|\); use \(\int W|L_M|\le(\int W)^{1/2}\), and \(d=\lfloor\theta M\rfloor\). No aperture residual term or arbitrary constant-factor loss in the leading cancellation exponent is needed.

The baseline hit and MISS have a positive uniform floor on X, inherited by sufficiently small perturbations. Under any common randomized causal pose policy with n paid science incidents, the conditional Bernoulli KL bound gives a fixed multiple of n times the squared displayed mean bound; an independent identical point/reference factor or identical conditional reference kernels add no KL. Put \(M=\lceil c\log n/\log\log n\rceil\). For fixed \(c>1/[2(s+\varepsilon+\theta)]\) joint KL tends to zero, while the spin gap is at least \((c_h/2) M^3 t_M\). The equal-prior harmonic-overlap risk argument thus gives minimax RMSE ≥\(c_\gamma n^{-\gamma}\) for each \(\gamma>(s+\varepsilon)/[2(s+\varepsilon+\theta)]\), choosing c strictly below \(\gamma/(s+\varepsilon)\). Since θ is uniform over q, for each fixed
\[
 \frac1{2(1+\theta)}<\gamma<\frac12
\]
choose a finite q sufficiently large and ε>0 sufficiently small to obtain that bound in the same morphology class. This does not claim the equality exponent, the limit q→∞ within one bump, or any exponent optimality. By the same construction with \(\log(1/\delta)\) in place of \(\log n\) and the mean tolerance δ, the spatial deterministic modulus is bounded below by a constant times \(\delta^\zeta\) for every fixed \(1/(1+\theta)<\zeta<1\). The optional transfer to actual aligned g under the strict interior aggregate-isotropic prior, fixed centroid/trace, support slack and positive tensor reserve follows by determinant normalization and pullback of all bands, as in the earlier spatial construction; not the individually radial prior.

There is a simple limit of this particular degree-cancellation device: if d≥M then a degree-M polynomial orthogonal to all degrees ≤d under the positive W must be zero. Also a nonzero real-analytic compact bump is unavailable, so q→∞ here is only a family of fixed q bounds, not a Gevrey-1 construction. Neither restriction proves a minimax barrier for the spatial experiment. Analytic proof only, no numerical optical calculation or instrument evidence.
