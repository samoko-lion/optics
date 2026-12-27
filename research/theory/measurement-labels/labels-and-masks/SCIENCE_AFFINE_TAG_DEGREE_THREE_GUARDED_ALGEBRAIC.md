**New analytic recovery-stage document; not an original historical byte stream.** One actual affine tag, D≤3 fixed polynomial conditional source, sufficient algebraic iid upper on stated guards. No leading quarter match.

# One affine tag still gives an algebraic upper through spectral degree three

Analytic donor pending independent audit. This fills a label-efficiency gap: it uses only the two actual HIT rows, not the square \(D+1\)-row raw Galerkin Gram. The exponent is sufficient, not optimized, and generally does not match the quarter-rate lower. No runs or physical implementation.

## 1. Model and conclusion

Use a fixed known positive reciprocal band \(s\in[l,u]\), the known clear Airy cutoff \(1/s\), fixed known bounded phase \(d(s)=(s^2,s^4)\), spectral measure \(\mu=\eta\nu\) with at least \(D+1\) support points, and one calibrated nonconstant affine Bernoulli tag \(h(s)=a+bs\in[0,1]\), \(b\ne0\). Each true incident gives one tagged HIT, complementary HIT, or true MISS on the actual registered square. The ordinary and s-weighted raw HIT rows are fixed linear combinations of these two actual HIT categories. Use the same fixed open 2D pose patch, true positive intrinsic aggregate isotropic tensor, and uniformly compact spatial sources polynomial in s of fixed degree \(D\le3\). Constant physical shear preserves that degree. Coefficients are finite signed measures with uniform variation/support, by integrating the conditional probability family against the fixed polynomial Gram and inverting it. No per-band radial profile or band-source centering is required.

There is a fixed finite \(\gamma>1\) defined by the guard choices below, such that raw patch discrepancy \(\delta\) between two admitted models implies
\[
\|g-g'\|\le C\delta^{1/(\gamma+1)}
    \exp\!\left[C'\log(1/\delta)/\log\log(1/\delta)\right]
\]
for all sufficiently small δ. With the same iid fixed-n true incident experiment, the worst-case RMSE upper is \(n^{-1/[2(\gamma+1)]+o(1)}\). Neither result assumes virtual complex data or extra labels. The constants are fixed for the specified spectrum, tag, square, phase and supports; no uniform coalescing-band or shrinking-patch claim is made.

Write \(K(k)\) for the actual **rectangular** 2×(D+1) matrix
\[
K_{aj}(k)=\int s^{a+j} H_s(|k|)e^{-ik\cdot d(s)}d\mu(s),
\quad a=0,1,\quad j=0,\ldots,D.
\]
Let \(G(k)\) be the vector of coefficient Fourier contrasts. For the actual centered square multiplier \(B_Q(k)=\widehat{\mathbf1_Q}(k)/|Q|\), the area-normalized raw Fourier difference is \(F(k)=K(k)W(k)\) with \(W=B_Q G\). The aperture is absorbed into the compact coefficient measures (convolution with a uniform square). The quotient by \(B_Q\) is needed **only at DC** for low moment jets, where \(B_Q(0)=1\) and its derivatives are known. No nonzero-frequency aperture zero is divided through. This is the true shifted phase and square transfer. All fields have common real Fourier support in \(\mathcal K=\{|k|\le1/l\}\).

## 2. A quantitative two-guard frame on frequency polynomials

Fix \(k_*=t_*e_1\) with \(t_*>0\) sufficiently small, and real guard balls \(\Omega_\pm\) centered at ±k_* of an arbitrarily small but fixed common radius \(r_i>0\). They will later be contained in fixed larger Taylor guard balls. The following holds for all \((D+1)\)-component k-polynomials P of degree ≤m:
\[
\|K P\|_{L^2(\Omega_+\cup\Omega_-)}\ge c e^{-C_f m}\|P\|_{L^2(\mathcal K)}. \tag{F}
\]
No polynomial coefficient condition from spatial input is needed for (F).

Here is a proof with the analytic-continuation costs explicit. Normalize \(\|P\|_{\mathcal K}=1\). Polynomial coefficient/norm comparison on a fixed rectangle inside \(\mathcal K\) (e.g. tensor Legendre expansion and its geometric recurrence) bounds P and its first derivatives by \(e^{Cm}\) on any fixed complex bounded target set. On the two real guard balls K has a bounded analytic neighborhood, since \(\sqrt{k_1^2+k_2^2}\) has a holomorphic branch positive at either real nonzero center and \(|s\sqrt{k_1^2+k_2^2}|<1\) uniformly over a sufficiently small neighborhood. The actual known phase \(e^{-ik\cdot d(s)}\) is bounded holomorphic there and dominated integration preserves that property. Thus \(\nabla(KP)\) on the guard balls is bounded by \(e^{Cm}\). If \(E=\|KP\|_{\Omega_+\cup\Omega_-}\le1\), then \(\sup|K P|\le C e^{Cm}E^{1/2}\) on their concentric smaller balls: any peak of size a has size at least a/2 in a contained disk of radius \(\min(r_i/4,a/(2e^{Cm}))\), and integrating its square proves the inequality. If E>1 the target frame bound is immediate.

For a fixed open angular cone about \(e_1\), choose a common real interval \(I\) of positive width around \(t_*\) whose frequencies \(te\) and \(-te\) lie inside those smaller balls. Treat \(s^jP_j(te)\) as the coefficient source polynomial on each directional line. The physical \(K(te)P(te)\) has, on \(I\) and \(-I\) respectively, the two known holomorphic first-neighborhood branches
\[
A_a^\pm(t)=X_a(t)\mp(4/\pi)tY_a(t),\qquad a=0,1,
\]
where \(X_a\) uses weight \(s^a e^{-it e\cdot d(s)}\) and \(Y_a\) adds \(U(s,t)=s-t^2s^3/6+O(t^4)\). Each branch is bounded by \(e^{Cm}\) on a fixed complex t disc because the compact frequency radius and spectral band are fixed. Continue the positive germ from its own positive interval and the negative germ from its own negative interval. Equispaced real-node polynomial interpolation into a sufficiently small central disc uses a geometric Lebesgue amplification \(A_0^N\), with a Cauchy contour remainder \(C e^{Cm}\lambda_0^N\), \(\lambda_0<1\). For example take \(t_*\) below one eighth of the contour radius, make I small, and keep the target radius below \(t_*/4\); the product distance ratio is then strictly below one. Balancing these two terms using the previous real sup bound yields a disc bound \(C e^{Cm}E^\theta\) for each branch with one fixed \(\theta>0\). This continuation is purely a comparison estimate; the virtual values on the opposite real side or complex t have not been observed.

At real \(t\) in a fixed closed subinterval of the central disc with 0<t bounded away from 0, take the four exact combinations \(X_0,X_1,Y_1,-6(Y_0-X_1)/t^2\). Their weights tend to \(1,s,s^2,s^3\) at zero. The first D+1 against the coefficient powers \(s^j\) form a full-rank moment Gram at DC because \(\mu\) has at least \(D+1\) support points. By continuity, choose the subinterval sufficiently close to zero so the inverse is bounded uniformly in the angular cone. The signed input branch bounds then give \(\|P(te)\|\le C e^{Cm}E^\theta\) on this open real polar sector. It contains a fixed nonempty rectangle. A second polynomial norm comparison from that rectangle to \(\mathcal K\) yields \(1\le C e^{Cm}E^\theta\), proving (F), with constants allowed to worsen when the chosen inner balls shrink. This frame is on finite spatial-polynomial tests, not pointwise invertibility of the rectangular optical matrix.

## 3. Physical-data polynomial energy tests

The remaining issue is to turn (F) into moment tests without observing K P. Fix larger guard radii \(r_g>r_i\) centered at the same ±k_* within fixed compact neighborhoods of holomorphy of K. Let \(K_{\sigma,N}\) denote the total-degree N Taylor polynomial of K about the corresponding real center. By Cauchy on a fixed larger complex neighborhood, the approximation error on radius \(r_g\) is bounded by \(C e^{-a_T N}\) for an \(a_T>0\), while its sup and monomial coefficient growth on the whole containing disk are at most \(C e^{b_T N}\) for a fixed \(b_T>0\). This follows as usual from fixed-radius coefficient bounds; both phase and Airy analytic radius refer only to these off-cusp centers.

Choose \(R>\sup_{k\in\mathcal K,\sigma}|k-\sigma k_*|\), and the nonnegative polynomial windows
\[
L_{\sigma,J}(k)=(1-|k-\sigma k_*|^2/R^2)^J .
\]
On the inner guards, \(L_{\sigma,J}\ge\alpha^J\), \(\alpha=1-r_i^2/R^2\), while outside the larger corresponding Taylor guard it is at most \(\beta^J\), \(\beta=1-r_g^2/R^2<\alpha\). Put \(a_*=-\log\alpha\), \(b_*=-\log\beta\). Shrink \(r_i\) if necessary until we can fix a ratio \(\tau>0\) with
\[
b_T/(b_*-a_*)<\tau<a_T/a_* .
\]
This is always possible with \(r_g\) fixed, since \(a_*\to0\) as \(r_i\to0\). The frame (F) remains valid with a fixed new constant. Choose \(N=\lceil \lambda m\rceil\), \(J=\lceil\tau N\rceil\) for a large enough fixed \(\lambda\) depending on the frame exponent. The result is
\[
C(e^{-a_T N}+\beta^J e^{b_TN})\le \tfrac12 c^2\alpha^J e^{-2C_fm} \tag{A}
\]
for all large m, since both exponent margins \(a_T-a_*\tau\) and \((b_*-a_*)\tau-b_T\) are strictly positive. The Taylor approximation did not need uniform accuracy across any Airy cutoff or at DC; the polynomial window suppresses only the error outside its known analytic neighborhood. Also \(\|L_{\sigma,J}K_{\sigma,N}\|_{\infty,\mathcal K}\le C\) uniformly, by the same interior and exterior bounds and \(L\le1\).

Now \(P_m\) is the degree-m Taylor polynomial of the true compact-source-with-square Fourier vector W. Its residual has uniform L² bound \(C^{m+1}/(m+1)!\), by expanding the compact exponential inside the integral. Define the exact, unobserved energy of this comparison polynomial,
\[
\mathcal E(P_m)=\sum_{\sigma=\pm}\int_{\mathcal K}L_{\sigma,J}|K P_m|^2\,dk
\ \ge c^2\alpha^J e^{-2C_f m}\|P_m\|^2 .
\]
Use instead the polynomial test against the **actual** two row difference F:
\[
Q_{\sigma,m}(k)=L_{\sigma,J}(k)K_{\sigma,N}(k)P_m(k),\qquad
\sum_\sigma\int_{\mathcal K}\overline{Q_{\sigma,m}}^\top F\,dk .
\]
The tests depend on the comparison polynomial in the proof but are analyzed by simultaneous bounds on all raw moments; no knowledge of \(P_m\) by an estimator is needed. First replacing K by \(K_{\sigma,N}\) in the first factor of the energy makes error at most \(C(e^{-a_T N}+\beta^J e^{b_T N})\|P_m\|^2\), bounded by half the energy lower via (A). Replacing the second factor \(KP_m\) with \(F=KW\) then costs at most \(C\|P_m\|\,C^{m+1}/(m+1)!\), since the weighted Taylor test factor and K have fixed uniform bounds. **Neither** replacement has incurred an extra raw derivative factorial on the compact-source residual. All polynomials used are sample-independent comparisons except for the unknown coefficients of \(P_m\), which are controlled by its norm and finite-dimensional coefficient comparison.

## 4. One raw factorial, true shear, and true incidence

The total polynomial test order is \(r_m=m+N+2J=\gamma m+O(1)\), \(\gamma=1+\lambda(1+2\tau)>1\), and the coefficient norm of each test is ≤\(e^{Cm}\|P_m\|\). For two models within δ on the actual raw pose patch, the already audited fixed-complex-polydisc interpolation of entire bandlimited raw mean fields bounds their real-to-complex comparison by \(\epsilon=C\delta e^{C b_\delta/\log b_\delta}\), \(b_\delta=\log(1/\delta)\). This compares admitted fields using real patch sup; no complex detector locations are recorded. Cauchy then bounds each ordinary raw moment of total order ≤r_m by \(\epsilon\, C^{r_m} r_m!\). Since \(r_m!=e^{O(m)}(m!)^\gamma\), combining energy, moment test and residual estimates, then dividing by \(\|P_m\|\) when nonzero, yields
\[
\|P_m\|\le e^{Cm}[\epsilon(m!)^\gamma+(m!)^{-1}].
\]
The low jets of \(P_m\) equal those of W, extracted with cost \(e^{Cm}\) by polynomial coefficient comparison. Correct the known square at DC and take the fixed known-weight aggregate moments. Compact support controls centroid subtraction and positive aggregate intrinsic isotropic tensor makes actual shear extraction Lipschitz. The deterministic modulus follows by taking the largest m with \((\gamma+1)\log(m!)\le b_\delta\).

For the actual n paid iid true incidences at known uniform poses on the same fixed fitting square, the earlier real Legendre sup fit gives \(n^{-1/2}\operatorname{polylog}(n)\) raw mean discrepancy at a polynomially small failure probability, using the ordinary and tagged HIT indicators of the same exclusive marks with all true MISS retained. Equivalently estimate both actual HIT means, then do the fixed affine row conversion. A measurable admitted near-fit and a bounded failure loss give the stated statistical upper. No new frequency samples, extra tagged streams, physical complex poses, or photon allocations have been introduced.

**Limits.** This supplies an algebraic upper for one tag and \(D=2,3\), not a leading-exponent match. The known affine-source near-quarter lower when the global phase margin holds embeds into these larger classes, but the new \(\gamma\) need not be close to one. The \(D+1\) exclusive HIT-row protocol achieves a leading-quarter guarantee under the same global margin via its full Gram, while whether the extra labels improve the *optimal* one-tag noisy rate remains open. No quantitative consequence for the separate degree-four/five exact annular rank is asserted. No data, code or optical runs.
