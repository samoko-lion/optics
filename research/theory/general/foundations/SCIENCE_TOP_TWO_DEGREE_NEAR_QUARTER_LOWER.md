# Top-two-degree spatial cancellation and a near-quarter adaptive RMSE lower

Internal analytic research record, independently cross-checked; human verification unrecorded. Same known separated clear-Airy bands, fixed exact phase/incident weights, arbitrary smooth compact conditional morphologies, and bounded adaptive native hit/MISS experiment as the earlier bounded adaptive obstruction in the last verified original history. It independently replaces the fractional-degree projection and fixed-Gevrey construction in [spatial power exponent refinement](SCIENCE_SPATIAL_POWER_EXPONENT_REFINEMENT.md). The result is a lower, not rate sharpness.

## Uniform aperture correction and compact bumps with controlled finite-order derivatives

Fix one active cutoff κ with positive fixed science weight w_b, its known physical phase d_b, and the centered square of pitch p and area A, in square-aligned coordinates. Its normalized transform is \(B(k)=\operatorname{sinc}(pk_1/2)\operatorname{sinc}(pk_2/2)\). As in the exponent-refinement idea, define the fixed polynomial
\[
 C(k)=\prod_{i=1}^2\prod_{1\le j\le J}\big[1-(k_i/z_j)^2\big],
 \quad z_j=2\pi j/p,\quad J=\lfloor p\kappa/(2\pi)\rfloor .
\]
The axis factors and sinc have the same sign changes up to |k_i|≤κ, so BC≥0 on the disk, even across aperture zeros. Put K₀=deg C=4J. This is a mathematical source-filter polynomial, not a change in physical optics.

Choose ρ>0 with closed radius-ρ disk about the pre-optical coordinate origin inside a region where the strict baseline post-shear conditional density is bounded strictly below, and κρ≤π/3. Choose a fixed smooth nonnegative unit bump χ₀ supported within radius ρ/2 and invariant under axial reflections and coordinate exchange. For each M≥4 let \(N=M+K_0\), \(h=\rho/(4N)\), and \(\chi_M=\chi_0*\nu_h^{*N}\) where \(\nu_h\) is uniform probability on [−h,h]². The cumulative displacement radius of the N small squares is ≤\(N\sqrt{2}h<\rho/2\). Thus χ_M is a smooth nonnegative probability with the same symmetries and support within radius ρ, and \(\widehat\chi_M\) is real with \(1/2\le\widehat\chi_M(k)\le1\) throughout |k|≤κ.

For either coordinate a first distributional derivative of ν_h is a signed boundary-face measure of total variation norm 1/h: it is the difference of the two translated uniform-edge laws divided by 2h. For a multi-index α with |α|≤N, assign each derivative in \(\partial^\alpha\) to a different convolution factor, using \(\partial(f*g)=(\partial f)*g=f*(\partial g)\). For any further fixed derivative β, take it on χ₀. This gives the exact guard
\[
 \|\partial^{\alpha+\beta}\chi_M\|_\infty
 \le \|\partial^\beta\chi_0\|_\infty h^{-|\alpha|}.
\]
There are no Leibniz multiplicities. This is a sequence of compact smooth bumps with finite-order derivative control, not a single nonzero compact analytic bump.

## Riesz multiplication cancels all degrees through M−2

Use \(W_M=H_\kappa B C\widehat\chi_M\) as weight on the passband disk. It is nonnegative, reflection/exchange invariant, uniformly bounded above by a fixed b⁺, and uniformly positive on a fixed central square [−a,a]² by the positivity of all factors there. For instance the b,b⁺ guards from [spatial power exponent refinement](SCIENCE_SPATIAL_POWER_EXPONENT_REFINEMENT.md) depend only on p,κ and \(\widehat\chi_M\in[1/2,1]\). Thus \(L^2(W_M)\) is definite on polynomials. Let \(\ell(P)=-P_{11}(0)+P_{22}(0)\). Put d=M−2 and let \(R_d\) be its real Riesz representative on total-degree-≤d polynomials, with projection onto that polynomial space denoted \(\Pi_d\). Symmetry and uniqueness give that \(R_d\) is separately even and swaps sign on coordinate exchange, and \(\Pi_d\) commutes with those symmetries.

The exact identity
\[
 Z=(I-\Pi_d)(|k|^2R_d)
 \quad\Longrightarrow\quad
 \ell(Z)=-I,\qquad I=\int |k|^2 R_d(k)^2 W_M(k)\,dk
\]
holds because \(\ell(|k|^2P)=0\) for every polynomial P (the two quadratic derivatives coincide) and \(\ell(\Pi_d(|k|^2R_d))=\langle |k|^2R_d,R_d\rangle_{W_M}\). In addition \(4=\ell(k_2^2-k_1^2)=\langle k_2^2-k_1^2,R_d\rangle_{W_M}\). By Cauchy–Schwarz and \(|k_2^2-k_1^2|\le |k|^2\), \(\sqrt I\ge4/\sqrt{\int |k|^2W_M}\). Since \(\|Z\|_{W_M}\le\||k|^2R_d\|_{W_M}\le\kappa\sqrt I\), the polynomial \(L_M=-Z/\|Z\|_{W_M}\) has unit norm, degree ≤M, is orthogonal to **every** degree ≤M−2, and
\[
 \ell(L_M)\ge\frac{4}{\kappa\sqrt{\int |k|^2W_M}}\ge c_0>0 .
\]
The denominator has a uniform upper bound by \(b^+\pi\kappa^4/2\) inside the square root. All required symmetries persist. This proves the high-degree complement lower without an asymptotic theorem for orthogonal polynomials.

For the cost bound, every degree-M polynomial of unit weighted norm has monomial coefficient ℓ¹ norm ≤C₁^M, uniformly in M. Indeed its central-square L² is bounded by the uniform floor; the trigonometric polynomial \(\sin\theta\sin\phi L_M(a\cos\theta,a\cos\phi)\) has torus L² bounded by 2/a times that norm, by substitution on the four reflected copies of [0,π]². Its sine-sine coefficients are uniformly bounded, with at most (M+1)² terms. Divide out the sines to express \(L_M\) in products of \(U_{j-1}(k_i/a)\), Chebyshev polynomials of the second kind. Their monomial norm is ≤\((1+2/a)^j\) by the recurrence. The resulting exponential bound absorbs the polynomial number of terms.

## Positive sources and raw pose cancellation

Define the real compact smooth perturbation \(f_M\) by \(\widehat f_M=L_M C\widehat\chi_M\), applying \(i^{-|\alpha|}\partial^\alpha\) to χ_M for each monomial of the real even polynomial \(L_M C\). Its order is ≤N; the coefficient bound and the derivative guard give
\[
 \|f_M\|_{C^s}\le D_s (C_2 M)^M
\]
for each fixed s and all large M, with one C₂ independent of s. Indeed the fixed aperture polynomial changes the coefficient bound by only a fixed factor; the derivative cost is at most \((4N/\rho)^N\), bounded by \((C M)^M\) since N=M+K₀ with K₀ fixed. The remaining fixed-derivative dependence is taken by χ₀ into D_s. Separate evenness and swap antisymmetry give zero mass, centroid, second trace and off-diagonal moments. As \(C(0)\widehat\chi_M(0)=1\) and both value and first derivatives of L_M vanish at zero, the spin of f_M is \(\ell(L_M)\ge c_0\).

The optical aperture response has transform exactly \(A W_M L_M\). On a fixed bounded pose set X at physical phase d_b, subtract the spatial exponential Taylor polynomial of degree M−2; all those integrals are exactly zero. The usual real exponential remainder and \(\int W_M|L_M|\le(\int W_M)^{1/2}\) give
\[
 \|(K_\kappa*f_M)(\cdot-d_b)\|_{\infty,X}
 \le C_3 K^{M-1}/(M-1)!\le \exp[-M\log M+C_4 M]
\]
with fixed K≥\(\max(1,\kappa\sup_{x\in X}|x-d_b|)\). This is a spatial-pose estimate, not a small full-passband Fourier discrepancy.

Choose one fixed \(C_5>\max\{\log C_2,C_4,0\}+1\) and set \(t_M=\exp[-M\log M-C_5 M]\). Add \(t_M f_M/w_b\) to the one baseline conditional density and hold all other post-shear conditional densities fixed. The perturbation tends to zero in every fixed smooth norm, so strict support, positivity and moment reserves are respected. Exact flux/centroid/trace are unchanged, and weighted aggregate spin changes by at least \(c_0t_M\). The raw hit mean differs at most \(e^{-2M\log M}\) everywhere in X, so MISS has the same bound. Reference laws are identical independent factors or identical conditional kernels at common histories, not just equal marginals.

## Consequence and exact scope

The baseline Airy hit/MISS probabilities have a common positive floor η on X, and perturbed ones at least η/2 for all large M. The adaptive likelihood chain rule and Bernoulli KL inequality then bound joint KL by \(4n e^{-4M\log M}/\eta^2\) for every common causal policy with n paid incidents, and independent same-law point references contribute none. Choose M minimal above the fixed validity threshold with \(4M\log M\ge\log(64n/\eta^2)\). Then KL≤1/16, TV<1/4 and equal-prior harmonic-overlap risk gives worst-case RMSE at least one fourth the target spin gap. Adjacent M log M increments are O(log M), hence \(M\log M=\frac14\log n+O(\log\log n)\) and \(M=O(\log n/\log\log n)\). Therefore on this admitted fixed class
\[
 {\rm RMSE}_{\rm minimax}(\text{weighted spin})\ge
 c\,n^{-1/4}\exp[-C\,\log n/\log\log n]
\]
for all sufficiently large n. In particular it gives \(\Omega(n^{-\gamma})\) for every fixed \(\gamma>1/4\). Choosing M instead by \(2M\log M\ge\log(1/\delta)\) gives a deterministic pose-modulus lower of order at least \(\delta^{1/2}\exp[-C\log(1/\delta)/\log\log(1/\delta)]\). No strict endpoint \(n^{-1/4}\) or \(\delta^{1/2}\) constant follows from these guards.

For the previously admitted actual aligned-shear submodel with a strict aggregate isotropic intrinsic covariance floor, the same exact trace and positive covariance reparametrization converts spin to a shear gap up to a fixed factor: positive \(T_t\), \(S_t=T_t^{1/2}/(\det T_t)^{1/4}\), and \(|g_t-g_0|\ge\text{spin gap}/(2\operatorname{tr}T_0)\). This is not a full-radial or exact-fixed-intrinsic-size claim. A nonzero degree-M polynomial cannot be orthogonal through degree M under a positive weight; in this reflection-even sector the top-two-degree construction already leaves at most a single nontrivial even-degree layer above d, but this is an algebraic property, not a minimax barrier for general perturbations. No passive full-plane, empirical, or optimality assertion. Static analytic proof; no new optical calculation or instrument evidence.
