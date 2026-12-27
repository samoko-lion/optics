# Deterministic actual central moment rows for a fixed integer polynomial radial pupil

**Candidate exact moment-row theorem for independent review.** Under fixed known normalized pupil \(A_m(\xi)=(1-|\xi|^2)_+^m\), integer m≥1, fixed known calibrated positive reciprocal-cutoff bracket [L,S], unit admitted gain, zero chromatic displacement, fixed known registered square, let P be an arbitrary true positive unit joint probability on compact spectral/spatial support. Spectral marginal and position–spectrum dependence unknown (arbitrary atoms permitted). Complete actual ordinary HIT/MISS means on a nonempty open real 2D pose patch identify every unweighted *harmonic polynomial raw spatial moment*, including total mass, first raw coordinates and trace-free raw second components. They also identify the \(s^{2m+1}\)-weighted harmonic polynomial moments from the first nonzero odd native term. The even row gives explicit mixed weighted trace moments instead of unweighted nonharmonic raw moments. We show that in a broad prior admitting spatial interior and two distinct spectral coordinates, no nonharmonic unweighted polynomial moment is determined by the entire **even parity row alone**, by strictly positive-reserve physical probability pairs preserving that row exactly. These are NOT full optical equal-law pairs: the odd germ, full actual fields and other necessities need not agree. No centered covariance/shear inference, population statistics, finite noisy/count acquisition, observational conditioning or pupil realization.

## 1. The actual observed law supplies signed central even and odd analytic germs

Use the independently mathematically reviewed actual fixed polynomial forward donor `optics_fixed_compact_radial_polynomial_apodizer_integer_m_native_even_polynomial_exact_beta_coefficients_first_odd_and_outer_edge_physical_forward_theorem_20261224.md` and corresponding Response audit. Its literal normalized clipped physical OTF H_m(y) has positive overlap below y=1, zero at/above 1. At its native center the same analytic branch has exact even part
\[
 Q_m(y)=\sum_{r=0}^{m}q_{m,r}y^{2r},\qquad
 q_{m,r}=(-1)^r
 \frac{(2m+1)4^r(m!)^2(2m-2r)!}
      {r!(m-r)!^2(2m-r+1)!}.
\]
For avoidance of sign ambiguity here q_{m,r} are **signed** coefficients; put \(a_r=(-1)^r q_{m,r}>0\), with a₀=1 and \(a_1=2m(2m+1)/(2m-1)>0\). The genuine odd part \(O_m=(H_m^{nat}(y)-H_m^{nat}(-y))/2\) first starts at degree \(d=2m+1\):
\[
 O_m(y)=c_m y^d+\sum_{k\ge1}c_{m,k}y^{d+2k},\qquad
 c_m=(-1)^{m+1}2^{4m+1} B(m+1,m+1) B(1/2,m+1)/E_m\ne0 .
\]
Converges on the fixed native central analytic neighborhood; this argument needs only leading c_m, not nonvanishing of all later odd terms.

The actual pre-square Fourier mean is \(F_P(k)=\int H_m(s|k|)e^{-ik\cdot x}dP(s,x)\), with unit true source mass and bounded compact bandwidth. The complete actual square mean on an open real patch determines its global mean by real analyticity, then F_P near origin by division by the known square factor nonzero there (or globally by continuity and the dense nonzero set); these operations are exact-law implications, not measured separate Fourier samples. For any real unit direction e, the genuine analytic extension of F_P(te) from small positive t gives \(\int H_m^{nat}(sz)e^{-iz e\cdot x}dP\) near z=0; small negative t gives the corresponding \(\int H_m^{nat}(-sz)e^{-iz e\cdot x}dP\). Compact s and x assure a common native radius and analytic integration. Both have the same source phase factor, not conjugated. Thus their average and half difference determine the analytic germs
\[
 G_e(t)=\int Q_m(st)e^{-it e\cdot x}dP,\qquad
 O_e(t)=\int O_m(st)e^{-it e\cdot x}dP .
\]
The first extends entire by its polynomial factor and compact source. These are derived signed native germs of actual ordinary law, not the physical clipped transfer at exterior frequencies and not independently recorded channels. All raw moments below are per true incident; positive probability normalization is one, not normalization conditional on positive HIT or on some chromatic weighted mass.

## 2. Even germ: harmonic moments by highest angular projection, trace rows by distributional tests

Let \(z_x=x_1+i x_2\), and \(e_\theta=(\cos\theta,\sin\theta)\). For n≥0 differentiating the known even germ gives exactly
\[
 i^nG_{e_\theta}^{(n)}(0)
 =\sum_{r=0}^{\min(m,\lfloor n/2\rfloor)}
 a_r\frac{n!}{(n-2r)!}
   \int s^{2r}(e_\theta\cdot x)^{n-2r}dP. \tag{1}
\]
This follows by multiplying the Taylor coefficient of t^{2r} with the source exponential's Taylor coefficient and \(i^n(-i)^{n-2r}=(-1)^r\). The r=0 term has angular harmonics only of degrees n,n−2,...,−n because
\[
 e_\theta\cdot x=\tfrac12(z_x e^{-i\theta}+\overline z_x e^{i\theta}).
\]
Each r≥1 term has angular order at most n−2r<n. Consequently for n≥1,
\[
 \boxed{\ \int z_x^n dP
     =2^n(2\pi)^{-1}\int_0^{2\pi}
        e^{in\theta}\,i^n G_{e_\theta}^{(n)}(0)\,d\theta .\ } \tag{2}
\]
The conjugate angular mode yields the conjugate moment. n=0 is true total mass =1. Real and imaginary parts give all real homogeneous harmonic polynomial raw moments of degree n in two dimensions; the span across n, including constants, gives every harmonic polynomial. No s knowledge, marginal factorization or color condition used. In particular n=1 gives both raw first coordinates; n=2 gives \(\int(x_1^2-x_2^2)dP\) and \(2\int x_1x_2 dP\), exactly the trace-free raw second tensor, not its trace.

Equivalently write \(T_{2r}(B)=\int_{[L,S]\times B}s^{2r}dP(s,x)\) as positive finite spatial measures. The even polynomial's Fourier transform uniquely identifies the compact spatial distribution \(\mathcal A(P)=\sum_{r=0}^m a_r\Delta_x^r T_{2r}\), where \(\Delta_x\) is the spatial Laplacian: Fourier multiplier of \(\Delta_x^r\) is \((-|k|^2)^r\) for convention e^{-ik·x}. Indeed along every real ray the entire G determines its Fourier transform. In comparing two same-law worlds, \(\mathcal A(P^+)-\mathcal A(P^-)=0\) is the already established differential even row. Test \(\mathcal A(P)\) against a compact smooth cutoff times any polynomial p, cutoff equal1 on a neighborhood of the actual compact spatial support. The resulting identifiable mixed raw row is
\[
 \int \left[\sum_{r=0}^{m}a_r s^{2r}\Delta_x^r p(x)\right]dP.\tag{3}
\]
All Laplacians of the product on actual source support equal those of p by cutoff choice. For harmonic p all higher terms vanish, consistent with (2). For second coordinate products x_i x_j, \(\Delta_x p=2\delta_{ij}\) and higher zero: (3) gives
\[
  M_{ij}+2a_1\delta_{ij}S_2,\quad M_{ij}=\int x_ix_j dP,\quad S_2=\int s^2dP .
\]
Trace is therefore \(\int|x|^2 dP+4a_1 S_2\) as a mixed identifiable row, not separate unweighted trace from this even row. This holds even though true total mass fixed. If an additional true S₂ were supplied, trace could be separated from this particular row, but is not assumed here.

For explicit higher trace sectors, let \(h_\ell(x)\) be real homogeneous harmonic degree ℓ≥0 (constant if ℓ=0) and j≥0. Direct polar/Laplacian radial product rule using homogeneity gives \(\Delta_x(|x|^{2j}h_\ell)=4j(j+\ell)|x|^{2(j-1)}h_\ell\). Iteration yields
\[
 \int \sum_{r=0}^{\min(m,j)} a_r\,4^r(j)_{\underline r}(j+\ell)_{\underline r}
       s^{2r}|x|^{2(j-r)}h_\ell(x)\,dP \tag{4}
\]
as the exact mixed identifiable row for polynomial p=|x|^{2j}h_\ell. Here \((b)_{\underline r}=b(b-1)\cdots(b-r+1)\), empty product1. The j=0 sector is unweighted harmonic. For j>0, lower spatial orders of the same angular harmonic type appear with spectral weights. This is the trace-sector counterpart of the lower angular orders in (1). There is no uniform numeric/conditioning bound for performing Taylor/angle extraction with imperfect field values.

## 3. First native odd order supplies a separate positive spectral-weighted harmonic family

From the actual signed odd germ divide by \(t^d\), d=2m+1, at nonzero t near zero and analytically fill the removable zero. This is a deterministic analytic identity, not a t=0 division of noisy record. Denote \(U_e(t)=O_e(t)/t^d\) with analytic value at0. The leading term is \(c_m\int s^d e^{-it e\cdot x}dP\). Every later term has a factor \(t^{2k}\), k≥1, times the entire corresponding higher spectral-weighted source factor. Consequently at derivative order n of U (i.e. original odd Taylor degree n+d), later terms have angular order ≤n−2k<n. Applying the same angular projection gives, for n≥0,
\[
 \boxed{\ \int s^d z_x^n dP=
       \frac{2^n}{c_m}(2\pi)^{-1}\int_0^{2\pi}
           e^{in\theta} i^n U_{e_\theta}^{(n)}(0)\,d\theta .\ } \tag{5}
\]
For n=0 this gives directly the true incident scalar \(\int s^d dP=U_e(0)/c_m\), independent of direction. In raw-degree language the Fourier mode −n of the coefficient of \(t^{n+2m+1}\) in the actual odd germ equals \(2^{-n}c_m(-i)^n/n!\) times the displayed weighted harmonic moment. Angular degree is n, not n+d, because the initial scalar t^d factor creates no angular dependence. No claim of all later c_{m,k} nonzero required. No normalization by the weighted mass, no centered moment/actual shear inference. These additional **weighted** unweighted-in-x harmonic tests are separate from (2); they do not justify ignoring the spectral mixtures in (4), or automatically supply an arbitrary s² moment. We make no claim of a complete characterization using *both* even and odd germs together.

## 4. Exact even-row-only nonharmonic obstruction in the broad compact prior

To distinguish a mixed formula from mere lack of an extraction technique, there is a genuine parity-only null direction for every nonharmonic polynomial p. Assume the admitted spatial compact allows an open ball, and the positive spectral bracket nondegenerate L<S. This is the broad independently varying probability prior, not a fixed known spectrum or an arbitrary thin spatial support restriction. Fix two distinct s_1,s_2 in bracket interior. For a smooth scalar compact spatial function χ supported within this open admitted region define the constant-coefficient differential operator
\[
     L_s=\sum_{r=0}^m a_r s^{2r}\Delta_x^r .
\]
Consider the finite real signed joint measure
\[
 \Sigma(ds,dx)=
  \delta_{s_1}(ds)(L_{s_2}\chi)(x)\,dx
 -\delta_{s_2}(ds)(L_{s_1}\chi)(x)\,dx. \tag{6}
\]
All differential densities are bounded smooth compactly supported within original χ support. Because a₀=1 and the integral of every compact Laplacian derivative vanishes, each spatial integral \(\int L_s\chi dx=\int\chi dx\); hence total signed mass Σ=0. Its parity distribution is identically zero:
\(\mathcal A(\Sigma)=L_{s_1}L_{s_2}\chi-L_{s_2}L_{s_1}\chi=0\), since constant-coefficient polynomials in the same Laplacian commute. Thus it preserves the **entire complex even germ in every direction**, not just finitely many coefficients. Its unweighted marginal density is (L_{s_2}−L_{s_1})χ. By integration by parts on compact support,
\[
 \int p(x)d\Sigma(s,x)=\int \chi(x)[(L_{s_2}-L_{s_1})p](x)\,dx .
\]
If \(p\) is not harmonic, \(\Delta_xp\) is a nonzero polynomial. The r=1 term \(a_1(s_2^2-s_1^2)\Delta_x p\) contributes its nonzero highest spatial degree; each r≥2 term \(\Delta_x^r p\), if not zero, has degree at least two lower than highest degree of \(\Delta_x p\), and so cannot cancel it. Thus \((L_{s_2}-L_{s_1})p\) is a nonzero real polynomial. Any nonempty open spatial admission contains a ball on which this polynomial has strict fixed sign (nonzero polynomial cannot vanish on an open set); choose nonnegative nonzero smooth χ supported compactly there, so the displayed moment is nonzero. This includes raw trace p=|x|², for which the polynomial difference is exactly \(4a_1(s_2^2-s_1^2)\). Orthogonal raw second trace-free difference remains zero as it must by harmonicity.

Lift this signed construction into actual true normalized positive compact joint source probabilities: take a smooth nonnegative compact normalized spatial density p₀ whose value has a fixed strictly positive lower bound on supp χ (choose a slightly larger open ball in original admitted region with bump plateau on that compact support). Put \(P_0=(\delta_{s_1}+\delta_{s_2})/2\otimes p_0(x)dx\). Because differential densities in (6) are bounded and supported in the region of positive reserve at both colors, \(P^\pm=P_0\pm\epsilon\Sigma\) are nonnegative compact probability measures for all sufficiently small positive ε; their total masses remain exactly one. Each spectral band retains positive spatial reserve on that support. Thus both positive worlds are admitted physical incident laws within the same fixed known pupil/source chart; they give identical entire even parity rows but the indicated unweighted nonharmonic raw polynomial moment differs by 2ε times the preceding nonzero integral. This proves that, within such a broad compact prior, the linear unweighted polynomial moments determined by **even parity data alone** are exactly the harmonic-polynomial ones. It is not proof that their actual complete optical means coincide, since odd/native exterior information and additional actual-law constraints have not been matched. In particular (5) does not automatically hold equally for these two worlds, so do not use them as a counterexample to recovery from both signed germs or to the full actual law. For priors with no spatial interior or fixed known spectral marginals this necessity construction need not be admitted. When m=0 (unobscured clear disk), Q₀=1 and the even row directly identifies the unweighted spatial marginal and every raw moment; the obstruction here relies on m≥1 and a₁≠0.

Scope: exact deterministic moment identities implied by actual known fixed normalized integer polynomial pupil ordinary full real open 2D square pose law, arbitrary compact positive unknown joint spectral/spatial probabilities. “Identified” means equality under equal actual law or recoverability from the indicated exact analytic row, not reconstructible stably from noisy Taylor values. Unweighted trace harmonic restrictions and parity-only counterpairs are not centered covariance, shape/shear, finite photon, population/statistical, hardware, or full-law nonidentification statements. No optical execution.
