# Spatial pose-jet cancellation gives a power lower in the known-phase compact model

Internal analytic research record, independent analytic audit PASS; human verification unrecorded. Same bounded causal raw hit/MISS law, fixed known separated Airy cutoffs, shifts and positive weights, and arbitrary smooth compact conditional morphology as the earlier bounded adaptive science lower in the last verified original snapshot. Perturb one positive band around a strict centered baseline with an interior disk about the registered pre-optical coordinate origin on which the chosen baseline is strictly positive. The construction cancels actual spatial Taylor jets and does not assume a small spectral L¹ norm for the realized perturbation. It works for any fixed square pitch and cutoff in that band, including sinc sign changes. Nothing establishes sharpness or applies to passive full-plane positions.

## 1. Positive frequency weight and a degree-separated spin witness

Fix the active cutoff κ, its admitted weight w_b>0, and its physical phase d_b. Let Q be the centered square of area A and \(B(k)=\widehat{\mathbf1_Q}(k)/A\). Coordinates below align with its axes. Choose a smooth nonnegative unit bump χ invariant under the axial reflections and exchange, supported inside the strictly positive baseline disk, with support radius ρ clipped so that \(\kappa\rho\le\pi/3\). Then \(\widehat\chi\) is real and \(\widehat\chi(k)\ge1/2\) on \(|k|\le\kappa\). Use the nonnegative frequency measure on this disk with density
\[
 W(k)=H_\kappa(k) B(k)^2\widehat\chi(k).
\]
It is at most one and bounded strictly below on a fixed small centered square \([-a,a]^2\). It is invariant under the same reflections and axial exchange, and its polynomial \(L^2(W)\) norm is definite. Write \(\mathcal L(p)=-p_{11}(0)+p_{22}(0)\).

For every real polynomial p of total degree at most d,
\[
 |\mathcal L(p)|\le C_l(d+1)^3\|p\|_{L^2(W)}. \tag{1}
\]
In fact \(v(\theta,\phi)=\sin\theta\sin\phi\,p(a\cos\theta,a\cos\phi)\) has trigonometric degrees at most d+1 in each variable. Its torus \(L^2\) norm is bounded by \(2a^{-1}\|p\|_{L^2([-a,a]^2)}\) in unnormalized Lebesgue norms: pass through the four reflected copies of [0,π]², and \(\sin^2\theta\,d\theta=\sin\theta\,|dx|/a\le |dx|/a\). At the torus midpoint \((\pi/2,\pi/2)\), \(a^2p_{11}=v_{\theta\theta}+v\) and \(a^2p_{22}=v_{\phi\phi}+v\), evaluated at the corresponding centers. Parseval and Cauchy–Schwarz over the two frequency indices bound their difference by \(C(d+1)^3\|v\|_2\): the sum of squared weights \((j^2-l^2)^2\) is \(O((d+1)^6)\). The positive central floor of W gives (1).

There also exists a separately even, swap-antisymmetric real polynomial p_M of degree ≤M and unit \(L^2(W)\) norm with \(\mathcal L(p_M)\ge c_h M^3\) for all large M. One witness before normalization uses odd j=4q+1 and l=2q+1 with \(q=\lfloor M/12\rfloor\), and
\[
 P_j(x)=[T_j(x)/(jx)]^2,\quad P_j(0)=1,\qquad
 P_j(k_1/\kappa)P_l(k_2/\kappa)-P_l(k_1/\kappa)P_j(k_2/\kappa).
\]
The product difference has total degree 12q. The identity \(T_j(\sin\theta)=(-1)^{(j-1)/2}\sin(j\theta)\) and \(|\sin(j\theta)|\le j|\sin\theta|\) give \(0\le P_j(x)\le\min(1,(j|x|)^{-2})\) on [−1,1] and hence \(\int_{-1}^1P_j^2\le4/j\). Also \(P_j''(0)=-2(j^2-1)/3\) from the cubic sine/arc-sine expansion. Thus the product difference has \(\mathcal L=4(j^2-l^2)/(3\kappa^2)\gtrsim M^2\) and \(L^2(W)\) norm ≤\(8\kappa/\sqrt{jl}=O(M^{-1})\), by embedding the disk in its bounding square and using W≤1. The norm is positive because a nonzero polynomial does not vanish throughout the protected square. This localized polynomial is used only to witness a large derivative norm; the measured low-response signal below is a projected polynomial with exact spatial moment cancellation.

Choose a fixed \(0<\vartheta\le1/4\) such that \(C_l(2\vartheta)^3\le c_h/2\), and let \(d=\lfloor\vartheta M\rfloor\). Project p_M off all total-degree-≤d polynomials in \(L^2(W)\), giving
\[
 L_M=p_M-\Pi_{\le d}p_M,\qquad
 \|L_M\|_{L^2(W)}\le1,\qquad \mathcal L(L_M)\ge(c_h/2)M^3 .
\]
The derivative estimate follows by (1) and \(d+1\le2\vartheta M\) for large M. Projection commutes with the reflections and exchange because W and the degree subspace are invariant; therefore L_M is separately even and swap-antisymmetric. In particular its constant and first derivatives vanish. All its W-weighted moments of degree ≤d are now exactly zero.

## 2. Compact realization of the projected witness

Choose χ above to be Gevrey-2 with compact support: for \(b(s)=e^{-1/s}\) on s>0 and 0 otherwise, take a scaled, normalized product of \(b(1+u_i)b(1-u_i)\) over the two coordinates. At s>0 Cauchy on radius s/2 gives \(|b^{(k)}(s)|\le k!(2/s)^k e^{-2/(9s)}\). Maximizing \(s^{-k}e^{-2/(9s)}\) and using \(k!\ge(k/e)^k\) gives a uniform \(C^k(k!)^2\) bound. The same pointwise estimate tends to zero as s tends to zero for each fixed k, giving the smooth flat extension; Leibniz and rescaling then yield \(\|\partial^\alpha\chi\|_\infty\le C^{|\alpha|+1}(|\alpha|!)^2\). This χ has exactly the required symmetries; small support makes its Fourier transform positive on the needed disk.

We also have a monomial coefficient ℓ¹ bound \(\|L_M\|_{\mathrm{coef}}\le C_1^M\) for M large. To see it, form the same v from L_M. Its torus \(L^2\) bound is fixed since \(\|L_M\|_{L^2(W)}\le1\). It is odd in each angle separately, so is a sine-sine series with at most (M+1)² terms and individual coefficients bounded by a fixed constant. After division by \(\sin\theta\sin\phi\), each factor is a Chebyshev polynomial of the second kind, \(U_{j-1}(k_i/a)\). Its monomial norm is at most \((1+2/a)^j\) by the recurrence. The resulting exponential bound absorbs the polynomial number of terms.

Let \(B_d(k)=A^{-1}\int_Q\sum_{j=0}^{d}(-ik\cdot y)^j/j!\,dy\), the degree-d Taylor polynomial of the normalized square factor. It is separately even and exchange-invariant, \(B_d(0)=1\), and its monomial coefficient norm is uniformly bounded by \(\exp(\sup_{y\in Q}(|y_1|+|y_2|))\), by the series of absolute coefficients. If \(R_Q=\sup_{y\in Q}|y|\), real exponential Taylor remainder gives
\[
 \sup_{|k|\le\kappa}|B_d(k)-B(k)|\le (\kappa R_Q)^{d+1}/(d+1)! .
\]
Define the signed compact perturbation \(f_M\) by
\[
 \widehat f_M(k)=L_M(k)B_d(k)\widehat\chi(k).
\]
Explicitly, if \(L_MB_d=\sum_\alpha c_\alpha k^\alpha\), set \(f_M=\sum_\alpha c_\alpha i^{-|\alpha|}\partial^\alpha\chi\). Even exponents make it real; it has the same separate evenness and swap antisymmetry as L_M, hence zero mass, centroid, off-diagonal and trace moments. It stays supported on the fixed bump support. Its spin is exactly \(\mathcal L(L_M)\), since \(B_d(0)\widehat\chi(0)=1\) and L_M vanishes to second order in the sense of zero constant and first derivatives. The derivative and coefficient bounds imply for every fixed s, for sufficiently large M,
\[
 \|f_M\|_{C^s}\le e^{4 M\log M}.
\]
Indeed the differential order is at most \(M+d+s\) and the factorial-squared term has leading log cost at most \(2(1+\vartheta)M\log M<4M\log M\).

## 3. Actual bounded spatial discrepancy

The Fourier transform of the aperture response \(K_\kappa*f_M\) is
\[
 A W(k)L_M(k)+A H_\kappa(k) B(k)\widehat\chi(k)L_M(k)[B_d(k)-B(k)] .
\]
This identity is why the squared square factor in W does not require a wider source bump or a positivity constraint on the unsquared sinc. The error term's Fourier L¹ norm is at most
\(A\sup|B_d-B|(\int_{|k|\le\kappa} H_\kappa\widehat\chi)^{1/2}\)
by Cauchy–Schwarz against W and \(\|L_M\|_{L^2(W)}\le1\). The first term vanishes against all polynomial factors of degree ≤d. On the bounded pose set \(X\), application at x−d_b permits replacing \(e^{ik\cdot(x-d_b)}\) by its degree-d Taylor remainder; its magnitude is at most \((\kappa\sup_{x\in X}|x-d_b|)^{d+1}/(d+1)!\). Also \(\int W|L_M|\le(\int W)^{1/2}\). Including the inverse Fourier normalization, these two bounds yield, for fixed optics and pose region and all large M,
\[
 \|(K_\kappa*f_M)(\cdot-d_b)\|_{\infty,X}\le
 C C_2^{d+1}/(d+1)!\le e^{-\beta M\log M},\qquad \beta=\vartheta/2>0.
\]
This is spatial-pose cancellation: it does not assume a small full-passband spectral discrepancy.

## 4. Positive alternatives and a non-sharp statistical consequence

Set \(t_M=\exp(-5M\log M)\), add \(t_M f_M/w_b\) to the one conditional post-shear density and keep the other conditional post-shear densities fixed. The perturbation converges to zero in every fixed smooth norm by §2, so preserves nonnegativity, the compact supports, mass, each centroid, and exact weighted trace and all strict baseline margins. Weighted spin changes by at least \((c_h/2)M^3t_M\). A reference is an independent identical factor or has an explicitly identical conditional kernel at common histories, not merely equal marginals.

The baseline hit/MISS floors on fixed X are at least η>0; perturbed floors are ≥η/2 for large M. Since the mean difference is ≤\(e^{-(5+\beta)M\log M}\), the common conditional pose kernel and Bernoulli KL estimate under any n-incident bounded adaptive policy give joint \({\rm KL}\le 4n e^{-2(5+\beta)M\log M}/\eta^2\). Choose M minimal above the fixed validity threshold so that \(2(5+\beta)M\log M\ge\log(64 n/\eta^2)\); then KL≤1/16 and TV<1/4. Equal-prior two-point harmonic overlap bounds the worst-case spin RMSE below by one fourth its gap. Since the adjacent M log M increment is O(log M),
\[
 M\log M=\frac{\log n}{2(5+\beta)}+O(\log\log n).
\]
For any fixed \(\gamma\) with \(5/[2(5+\beta)]<\gamma<1/2\), this gives \(\mathrm{RMSE}_{\rm minimax}\ge c_\gamma n^{-\gamma}\) for all sufficiently large n, below the root-n exponent by a model-dependent positive amount. Equivalently the deterministic spatial-patch modulus cannot be bounded by \(O(\delta^\gamma)\) for any \(\gamma>5/(5+\beta)\): choose M minimal with \((5+\beta)M\log M\ge\log(1/\delta)\), yielding admissible mean discrepancy ≤δ and spin separation \(\delta^{5/(5+\beta)+o(1)}\) or larger.

The optional true aligned shear transfer is the same aggregate-tensor reparametrization as in the earlier lower: \(T_t=T_0+(\text{spin gap}/2)\operatorname{diag}(1,-1)\), \(S_t=T_t^{1/2}/(\det T_t)^{1/4}\). Strict covariance and support floors persist and actual reduced-shear gap is at least spin gap divided by \(2\operatorname{tr} T_0\). This requires the admitted aggregate-isotropic class, not individual radial profiles or fixed intrinsic size. The power lower is a conservative consequence of one choice of projection degree and smoothing cost, not sharpness. It does not conflict with log-type spatial upper or near-linear *spectral-input* upper; a near-linear upper directly for this spatial law would need to be compared afresh. Static analytic proof; no numerical optical computation or actual instrument results.
