# Fixed affine color morphology: matrix-Galerkin algebraic shear upper

**Reviewed scope:** Same fixed affine source/actual two calibrated rows and shared admitted fixed X containing iid fitting square. γ=1 global Hermitian nonnegative phase yields matching leading quarter exponent; general γ>1 lower/upper exponent bracket, no matching or arbitrary degree. Test factorial and source Taylor tail separate, no virtual observations.

Analytic donor subsequently independently reviewed. Companion to the fixed degree-one coercive-phase adaptive lower. This is a sufficient upper for the actual iid fixed-incidence experiment, and an adaptive minimax upper by inclusion of that design. No optical or numerical runs.

## Scope and result

The input law is the same known fixed calibrated square and clear Airy continuum as in the degree-one lower. Use reciprocal cutoff s in a positive compact band [l,u], known positive spectrum \(\nu\) (or known fixed effective throughput weights \(\mu=\eta\nu\) with at least two distinct support points), known fixed phase displacement \(d(s)=(s^2,s^4)\), and one nonconstant affine tag \(h(s)=a+b s\) with true categorical probabilities in [0,1]. Tagged HIT, complementary HIT, and true pooled MISS are the actual outcomes of each paid incident. The two raw HIT means give ordinary and s-weighted rows by a fixed exactly calibrated linear combination. Conditional source profiles are affine or constant in s, supported in a single fixed spatial compact region, with a uniformly positive aggregate intrinsic isotropic tensor size floor and fixed common true shear. No per-band radial shape, absolute preoptical source trace measurement, or noise-free virtual measurement is assumed.

Let \(\kappa_*=1/l\), let \(v_s=(1,s)^\top\), and let
\[
K(k)=\int v_s v_s^{\top}H_s(|k|)e^{-ik\cdot d(s)}\,d\mu(s),\qquad |k|\le\kappa_* .
\]
If the Hermitian part of K is nonnegative on the whole containing disk and positive on a fixed central neighborhood, the deterministic raw patch discrepancy \(\delta\) implies
\[
\|g-g'\|\le C\delta^{1/2}\exp[C'\log(1/\delta)/\log\log(1/\delta)] .
\]
The known-incident iid actual finite count experiment has RMSE at most \(C n^{-1/4}\exp[C'\log n/\log\log n]\), by one feasible estimator. This matches the leading \(-1/4\) exponent of the separate adaptive lower **over the same joint degree ≤1 class and positivity conditions**, not a sharp endpoint or minimax constant; the degree-zero subclass inherits this upper but not that subclass-specific lower. A simple sufficient global condition after a known common translation is \(\cos[k\cdot d(s)]\ge0\) for every admitted (s,k) on the contributing Airy support. For the stated shifts this includes \(u\le1\) in the stated dimensionless units, since \(|k\cdot d(s)|\le\sqrt{s^2+s^6}\le\sqrt2<\pi/2\) whenever \(H_s(|k|)>0\). Only the Hermitian matrix condition is actually needed.

For arbitrary fixed phase in the stated model, let A be any fixed localization constant satisfying the same central/off-core gate as in the lower and let \(\gamma=1+2A\). The deterministic exponent \(1/2\) becomes \(1/(\gamma+1)\); statistical RMSE is bounded above by \(n^{-1/[2(\gamma+1)]}\exp[O(\log n/\log\log n)]\). The separate lower has leading exponent \(\gamma/[2(\gamma+1)]\), leaving a genuine gap when \(\gamma>1\). Neither exponent is claimed optimal for arbitrary phase.

## 1. Actual two mean fields and polynomial coercivity

For the difference of two admitted source models write \(G(k)=(\widehat f_0(k),\widehat f_1(k))^\top\), where \(f_s=f_0+s f_1\) is the signed conditional contrast prior to optics and after actual shear in each world. The signed coefficient measures are uniformly compact with uniformly bounded total variation: integrate the affine relation against \(v_s\,d\nu(s)\) and invert the known fixed positive \(2\times2\) matrix \(\int v_s v_s^\top d\nu\); conditional contrasts have variation at most two. No coefficient densities need exist. Compact intrinsic support and fixed bounded shear give the requisite post-shear compact bound. Let \(B(k)=\operatorname{sinc}(pk_1/2)\operatorname{sinc}(pk_2/2)\). The **actual** difference Fourier field divided by square area, in these two calibrated row coordinates, is
\[
F(k)=B(k)K(k)G(k).
\]
It is uniformly bounded with compact support. An optional known common phase-factor removal \(e^{ik\cdot d_0}\) just translates the spatial comparison point by \(d_0\), still in a fixed complex target polydisc, and leaves \(G\) unchanged. We write K in that chosen fixed gauge.

Write \(C_Q(k)\) for the earlier fixed square sign polynomial in the zero locations \(2\pi j/p\), of degree \(c_Q\), so \(B C_Q\ge0\) on the containing disk and is strictly positive on a neighborhood of zero. Multiplication by this polynomial only specifies a combination of forward moments; it is **not** an optical action or new marks. For polynomial depth m put
\[
J_m=\lceil A m\rceil,\quad L_m=(1-|k|^2/\kappa_*^2)^{J_m},\quad
\mathcal B_m(Q,P)=\int_{|k|\le\kappa_*}\overline{Q}^{\top}\, L_m B C_Q K\,P\,dk.
\]
The real polynomial space is two-component Hermitian-symmetric polynomials of total degree ≤m (real coefficients in the \(ik\) variables). The form is real on this space by central conjugacy, not necessarily symmetric. It has uniformly bounded norm in unweighted \(L^2\) on the containing disk.

Here are the coercivity details reused from the lower. Choose a fixed disk of radius \(r_0<\kappa_*\) where the Hermitian part of K has a strict positive floor, possible by the bounded phase and the positive spectral Gram at DC. A fixed rectangle S inside it has nonzero aperture reserve, with \(r_1=\sup_S |k|<r_0\). Let \(a_*=1-r_1^2/\kappa_*^2>b_*=1-r_0^2/\kappa_*^2>0\). Polynomial norm comparison gives \(\|P\|_{\rm disk}\le E^{m+1}\|P\|_S\); for example expand in the tensor Legendre basis on S, bound monomial coefficient norms geometrically from its recurrence, and evaluate on the fixed disk. Coercivity is bounded below by \(c a_*^{J_m}E^{-2(m+1)}-C b_*^{J_m}\) in squared disk norm: only outside the positive radius needs the negative term. Taking \(A>2\log E/\log(a_*/b_*)\) gives a lower of \(e^{-Cm}\) for sufficiently large m. Under the global Hermitian condition the negative term is absent and take A=0. In both cases coercivity implies an invertible real Galerkin system, and for any pair \(V\in L^2\) with central conjugacy, its projection determined by
\[
\mathcal B_m(Q,\Pi_m V)=\mathcal B_m(Q,V)\quad\text{for every polynomial }Q
\]
satisfies \(\|\Pi_m V\|\le e^{Cm}\|V\|\). Fixed polynomial coefficient and low-jet extraction bounds are also at most \(e^{Cm}\). No division through a square or optical cutoff zero occurs.

## 2. Raw bounded pose patch controls finite-order spectral moments

Let \(D=\log(1/\delta)\) for small \(\delta>0\). Each raw mean difference is an entire spatial function since its Fourier transform has compact support within \(\kappa_*\) and uniform Fourier \(L^1\) envelope; its complex growth is bounded by \(C e^{\kappa_*(|\Im z_1|+|\Im z_2|)}\). For the fixed observed patch choose a fixed inner real rectangle. On any prescribed fixed complex polydisc (large enough to contain the moment origin or known translated origin and a fixed Cauchy neighborhood), equispaced real tensor interpolation of order N per coordinate gives a bound
\[
C\delta A_0^{2N}+C(C_0/N)^N .
\]
Indeed the one-coordinate Lebesgue amplification to a fixed complex target radius is at most \(A_0^N\) by equispaced factorial denominators. On a contour centered in the fitted interval with radius proportional to N, the compact-bandwidth growth is at most geometric in N, while the node-product ratio gives \((C/N)^N\). The tensor identity \(I-I_1I_2=(I-I_1)+I_1(I-I_2)\) charges at most one further geometric amplification to the remainder. Choosing \(N=\lceil2D/\log D\rceil\) yields a uniform target-disc discrepancy \(\epsilon=C\delta\exp(CD/\log D)\). This is a deterministic comparison of two admitted mean fields known close on a real patch, not acquisition of the real nodes as noiseless values, complex values, derivatives, or moments.

Cauchy at the fixed target moment origin now bounds all spectral moments of the actual F through total degree r by \(\epsilon C^{r+1}r!\): they are derivatives of the raw row difference in the fixed normalization (with signs determined by the Fourier convention), and \(\alpha_1!\alpha_2!\le r!\) for \(|\alpha|\le r\). Since the optical phase, square and origin are known and fixed, neither a separate point sample nor an uncertain phase divisor is invoked. The calibrated affine-row conversion only changes a fixed bound.

## 3. Energy estimate separates the two factorial costs

The Galerkin data functional is exactly
\[
\mathcal B_m(Q,G)=\int\overline{Q(k)}^\top L_m(k) C_Q(k)\,F(k)\,dk .
\]
For \(\|Q\|_{L^2(\rm disk)}=1\), its coefficient sum costs at most \(e^{Cm}\), including \(L_m\) (whose coefficient sum is geometric in \(J_m\)) and the fixed \(C_Q\). The **one** raw derivative order is
\[
r_m=m+2J_m+c_Q=\gamma m+O(1).
\]
Thus the functional norm is at most \(\epsilon e^{Cm}(m!)^\gamma\), using \(r_m!=e^{O(m)}(m!)^\gamma\) for this fixed γ. Coercivity gives the same bound with another exponential factor for \(\|\Pi_m G\|\).

On the other hand the total-degree-m Taylor polynomial \(P_m\) of the compact-source transform \(G\) has global-on-disk residual at most \(C^{m+1}/(m+1)!\), by integrating the fixed compact signed measures against the exponential Taylor remainder. Galerkin projection leaves \(P_m\) exactly unchanged. Hence
\[
\|P_m\|\le\|\Pi_m G\|+\|\Pi_m(G-P_m)\|
\le e^{Cm}\big[\epsilon(m!)^\gamma+(m!)^{-1}\big].
\]
The **source** factorial appears only after bounded-function projection and is not multiplied by a data differentiation factorial. Extract the first/second coefficient jets of \(P_m\) at zero by the exponential polynomial norm control; they equal those of G. With any prescribed known target spectral weights, including the incident \(\nu\) if a known efficiency was absorbed into the comparison, the aggregate raw moments are their fixed affine combinations. The centroid correction is Lipschitz on the fixed support bound. The aggregate preoptical central tensor has positive determinant from the intrinsic isotropic floor and bounded trace from compactness, so its condition number is uniformly bounded; the usual spin/trace reduced-shear map is Lipschitz there. This is about actual preoptical moments and true shear, not moments of the Airy image.

Choose m the largest integer with \((\gamma+1)\log(m!)\le D\). Then \(m=O(D/\log D)\) and the overshoot of one step is \(O(\log D)\), so the bound is \(C\delta^{1/(\gamma+1)}\exp(C'D/\log D)\). For \(\delta=0\), use positive envelopes tending to zero. The localization penalty affects only the data order \(\gamma m+O(1)\), not the degree-m compact-source Taylor tail.

## 4. Actual known-n iid estimator and matching scope

Take n paid true incident trials at independent observed uniform poses on the same fixed inner square. Use event indicators for ordinary HIT and tagged HIT, both computed from the actual categorical outcomes with true MISS kept; their correlation is harmless. On the uniform reference square use tensor Legendre modes of coordinate degrees ≤\(\ell\). The empirical coefficient is the average of the mode times the corresponding indicator, and thus unbiased for the forward mean's raw projection coefficient, without conditioning on the number of hits. Normalized modes have sup O(\(\ell+1\)); Hoeffding and a union bound over both rows and O(\(\ell^2\)) coefficients at failure probability ≤n⁻² give raw sup projection fluctuation \(O(n^{-1/2}\operatorname{polylog}n)\) for \(\ell\asymp\log n/\log\log n\). The deterministic projection bias is smaller: the raw forward mean has a total-degree-\(\ell\) compact-bandwidth exponential Taylor remainder \(C^{\ell+1}/(\ell+1)!\) on the fixed square, lying in the tensor polynomial space, and the \(L^\infty\) norm of Legendre projection grows only polynomially in \(\ell\). Take the fixed proportionality constant in \(\ell\) large enough. This is only a construction using real poses and bounded actual marks.

Select an admitted model within a fixed confidence radius of the best joint sup fit to these two continuous estimated means. For rigorous measurability one can restrict to a countable sup-dense family of admitted forward fields on the fixed closed square (the continuous function space is separable), keeping one admissible parameter witness per field, and choose the first within the tolerance of the countable infimum. The true field is approximable in that fit, yielding paired discrepancy at most three confidence radii on the good event. The preceding deterministic bound with \(D\asymp\log n\), and bounded prior shear loss at failure, gives the claimed statistical rate. The lower allowed all causal policies, whereas this upper uses one fixed iid policy; hence the leading match when \(\gamma=1\) is for the actual ideal minimax experiment under the same admitted affine source/phase law. No general D≥2, finite frozen pose menu, noisy calibration, or hardware transfer is claimed.
