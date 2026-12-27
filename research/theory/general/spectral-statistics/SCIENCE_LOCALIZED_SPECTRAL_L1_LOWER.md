# Localized spectral L¹ perturbations: log⁴ adaptive tensor lower and a method limit

Internal analytic research record, independent audit PASS; human verification unrecorded. Same one-active-band submodel of the known separated Airy cutoff, fixed known phase and prewindow weights, arbitrary compact smooth conditional morphology, and bounded adaptive raw hit/MISS class as the original `SCIENCE_CHEBYSHEV_QUANTITATIVE_LOWER.md` at the last verified project snapshot. The earlier uniform-passband construction is not required for this derivation. This argument improves its square-log scale by concentrating the signed Fourier perturbation inside the passband, without changing the pose or morphology contract. A separate final section bounds the **spectral** method; it is not a matching inverse bound for actual bounded spatial poses.

## Localized polynomial and positive-source realization

In the band to be perturbed let κ be its fixed angular cutoff, w>0 its fixed weight, and r>0 such that the closed disk of radius 2r lies inside a region of strictly positive baseline post-shear density. Choose a smooth nonnegative radial unit bump χ supported within radius r. For odd j let
\[
 P_j(x)=\left[\frac{T_j(x)}{jx}\right]^2,\qquad P_j(0)=1 .
\]
It is an even nonnegative polynomial of degree 2(j−1). For |x|≤1, write x=sin θ; \(T_j(x)=(-1)^{(j-1)/2}\sin(j\theta)\). The identity for a finite geometric series gives \(|\sin(j\theta)|\le j|\sin\theta|\). Thus
\[
 0\le P_j(x)\le\min\{1,(j|x|)^{-2}\},\qquad
 \int_{-1}^1 P_j(x)\,dx\le4/j,\qquad P_j''(0)=-2(j^2-1)/3 .
\]
The last formula follows from \(\sin(j\arcsin x)/(jx)=1-(j^2-1)x^2/6+O_j(x^4)\). The monomial coefficient ℓ¹ norm of T_j is at most 3^j by its recurrence, so that of P_j is at most 9^j (division by x just shifts the powers).

Choose m=4q+1, l=2q+1 with q≥1 so m/2≤l≤3m/5. Set h=r/(4m) and \(U_j(u)=P_j(\sin(hu)/(h\kappa))\) for j=m,l. For |u|≤κ, the inner argument lies in [−1,1]; when \(h\kappa\le\pi/3\) its derivative is ≥1/(2κ). Hence \(\|U_j\|_{L^1([-\kappa,\kappa])}\le8\kappa/j\). Real evenness and finite Laurent form follow by composing an even real polynomial with \(\sin(hu)=(z^{-1}-z)/(2i)\), \(z=e^{-ihu}\).

Let f_m be the real smooth signed sum of translates of χ whose transform is
\[
 \widehat f_m(k)=\widehat\chi(k)
 [U_m(k_1)U_l(k_2)-U_l(k_1)U_m(k_2)] .
\]
This uses a signed Laurent polynomial in the two frequency coordinates: the degree in each after composition is 2(j−1), and the sum of absolute translation indices in either product is ≤4m. Thus the actual translates have displacement ≤4mh=r, and f_m is supported within radius 2r. The Laurent norm of U_j is at most \(9^j\max(1,(h\kappa)^{-1})^{2(j-1)}\) by submultiplicativity. The two products give for each fixed nonnegative integer s
\[
 \|f_m\|_{C^s}\le 2\|\chi\|_{C^s}(C_*m)^{4m}
\]
for a fixed \(C_*=3\max(1,4/(r\kappa))\). The evenness and swap antisymmetry give zero mass, first moments, trace and off-diagonal moment. At the origin the bracket and its first derivatives vanish while \(U_j''(0)=-2(j^2-1)/(3\kappa^2)\), so the exact spin is \(4(m^2-l^2)/(3\kappa^2)\ge 2m^2/(3\kappa^2)\). Since |\(\widehat\chi\)|≤1, the bound on the active passband is instead
\[
 \int_{|k|\le\kappa}|\widehat f_m(k)|\,dk
 \le 2\|U_m\|_{L^1([-\kappa,\kappa])}\|U_l\|_{L^1([-\kappa,\kappa])}
 \le 256\kappa^2/m^2 .
\]
No prior signed density is introduced: perturb one conditional band by \(t f_m/w\) on the strictly positive baseline region, preserving the exact probability mass and centroid and leaving all other post-shear conditional densities unchanged.

## Causal pose lower and indicated deterministic modulus

For square area A, compact Fourier inversion with OTF ≤1 bounds the mean difference for any pose by \(C_{\rm obs} t/m^2\), where \(C_{\rm obs}=64A\kappa^2/\pi^2\); the known shift only gives a unit-modulus factor. This is a uniform bound on the raw **hit** mean and hence on true MISS differences. On the fixed compact pose set the baseline has a positive uniform hit and MISS floor η, and a sufficiently small perturbed mean has both floors at least η/2. Under any common causal randomized pose policy with n incident science photons the Bernoulli KL bound and conditional chain rule give
\[
 {\rm KL}(P_0,P_t)\le 4n(C_{\rm obs}t/m^2)^2/\eta^2.
\]
The action-selection kernels are common conditional on each same history; independent identical reference or identical conditional reference kernels contribute no divergence. No use is made of a measured image, passive photon positions, unbounded pose regions, or any free wavelength labels.

Let \(D=\log n,\ q=\lfloor D/(256\log D)\rfloor,\ m=4q+1,\ t=\eta m^2/[8(1+C_{\rm obs})\sqrt n]\). Eventually \(q\ge1,\ h\kappa\le\pi/3,\ m\le D/(32\log D)\) and \(\log(C_*m)\le2\log D\); thus \((C_*m)^{4m}\le n^{1/4}\). In particular the perturbation tends to zero in every fixed smooth norm, so positivity, the prescribed support, normalization and strict source reserves hold for all sufficiently large n. KL≤1/16 and TV<1/4. The equal-prior two-point squared Bayes risk is the squared target half-gap times harmonic overlap ≥1−TV. The weighted spin gap is \(4t(m^2-l^2)/(3\kappa^2)\), so this proves
\[
 {\rm RMSE}_{\rm minimax}(\text{aggregate spin})
 \ \ge\ c\,n^{-1/2}\left[\frac{\log n}{\log\log n}\right]^4 .
\]
It also bounds any tensor loss controlling spin up to a fixed factor. As before actual aligned shear follows for the admitted aggregate-tensor-isotropic class with strict baseline margins: the weighted tensor adds a traceless diagonal matrix tending to zero, set \(S_t=T_t^{1/2}/(\det T_t)^{1/4}\) and pull back all bands. The strict intrinsic positivity of the scalar covariance factor and strict support persist. With \(T_t\) and \(T_0\) at fixed trace, the aligned g gap is at least the spin gap divided by \(2\operatorname{tr}T_0\). The transfer is not to a fully radial prior or an exact fixed intrinsic size row.

At deterministic tolerance δ this same construction takes m of order \(\log(1/\delta)/\log\log(1/\delta)\) with the same small proportionality constant, and \(t\asymp\delta m^2\). Choosing the proportionality to meet the stated Fourier L¹ ceiling (or optical mean ceiling) ensures spectral L¹ difference ≤δ (respectively patch sup ≤δ), and spin gap of order \(\delta[\log(1/\delta)/\log\log(1/\delta)]^4\).

## Matching ceiling only for the single-band spectral L¹ method

Suppose f is instead any signed difference of compact normalized densities with total variation norm ≤2 and support bounded by R. Let \(\delta=\|\widehat f\|_{L^1(|k|\le\kappa)}\) in fixed units, and choose \(a>0\) with the centered square [−a,a]² inside that disk. The same proof works if δ directly controls L¹ on this one square. For the known single-band optical product one may choose a smaller protected square where both square and OTF factors have a positive floor and divide there. Truncate the Fourier transform’s Taylor series, using \(p(k)=\int\sum_{j=0}^M(-ik\cdot u)^j/j!\,df(u)\), not a Fourier-series frequency truncation. On this real square the Taylor error is ≤\(2(R\sqrt2 a)^{M+1}/(M+1)!\), by the real integral remainder for the exponential. Take \(M=\lceil2\log(1/\delta)/\log\log(1/\delta)\rceil\) for sufficiently small δ. The remainder is ≤δ, so \(\|p\|_{L^1([-a,a]^2)}\le(1+4a^2)\delta\). All second derivatives at zero are unchanged.

For this polynomial put \(v(\theta,\phi)=\sin\theta\sin\phi\,p(a\cos\theta,a\cos\phi)\), a trigonometric polynomial with each frequency index at most M+1 in magnitude. Each complex Fourier coefficient of v is bounded by \(\|p\|_{L^1([-a,a]^2)}/(\pi^2 a^2)\), by mapping the four reflected copies of [0,π]² and using the two sine Jacobians. At \(\theta=\phi=\pi/2\), \(a^2p_{11}(0)=v_{\theta\theta}+v\), with the symmetric equation for p_{22}. Sum the coefficient weights \(1+j^2\) over the two frequency indices to get \(|p_{11}(0)|+|p_{22}(0)|\le C_a(M+1)^4\|p\|_{L^1([-a,a]^2)}\). The spin is therefore at most \(C\delta[\log(1/\delta)/\log\log(1/\delta)]^4\) in this spectral L¹ metric, matching the construction's power for a single perturbed compact band. This ceiling does not infer spectral L¹ error from bounded spatial patch sup, nor separate arbitrary overlapping bands without another argument.

Likewise, for a spectral **sup** ceiling of δ around zero, the method's power is at most two. Apply the same Taylor step on a real axial interval [−a,a] and let \(v(\theta)=p(a\cos\theta)\) of trigonometric degree M. If \(P(z)=z^M v(\theta)\) with \(z=e^{i\theta}\), P is a polynomial of degree ≤2M. Its bound on |z|=1 controls the inside by maximum modulus and the exterior by applying it to \(z^{2M}P(1/z)\), giving \(|v(\theta+i y)|\le e^{M|y|}\|v\|_\infty\) for real θ,y. Cauchy radius 1/M gives \(|v''(\pi/2)|\le 2eM^2\|v\|_\infty\); this derivative equals \(a^2 p''(0)\). The two axes give a spectral-sup spin ceiling \(C\delta[\log(1/\delta)/\log\log(1/\delta)]^2\), consistent with the earlier uniform-passband construction. Neither spectral ceiling is an optimality claim for the inverse based on bounded poses.

Static analytic proof; no new optical numerical calculation.
