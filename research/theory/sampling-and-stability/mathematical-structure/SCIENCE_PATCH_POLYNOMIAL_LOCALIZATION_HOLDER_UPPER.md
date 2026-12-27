# A polynomial spectral localization route to a Hölder patch bound

*Internal analytic research record, independent analytic/statistical audit PASS; human verification unrecorded. Sufficient bound, with no optimality, gap-uniformity or detector claim.*

## Fixed registered problem and proposed result

Use the same registered centered square \(Q\), bounded nonempty open two-dimensional pose patch \(U\), known finite distinct positive circular clear-Airy cutoffs \(\kappa_1<\cdots<\kappa_B\), and exact signed band shifts as in the fixed known-phase aggregate-tensor experiment. The weighted shifted pre-Airy measures have total mass one and a fixed absolute compact support. No band-mass floor or per-band radiality is assumed. The intrinsic aggregate central tensor is \(\tau I\) with a fixed positive floor, and the determinant-one SPD shear class is compact. Data are raw per-incident capture probabilities.

For two admitted fields let \(\delta=\|Y_1-Y_2\|_{\infty,U}\). The conclusion is a deterministic Hölder comparison
\[
 \|g_1-g_2\|_2\le C\delta^\beta
\]
for some fixed \(\beta>0\) throughout this class and sufficiently small \(\delta\). Constants and \(\beta\) may deteriorate with spectral gaps, band count, compact support or the patch geometry. The proof uses neither extrapolation to a growing spatial field nor finite-difference estimates of second jets.

## 1. Ordinary spectral polynomial moments from a fixed spatial neighborhood

Choose a fixed square in \(U\) and translate its center to zero; this adds only a common translation to the source coordinates. Use Fourier sign \(e^{-ik\cdot x}\), radian frequency, and put \(K=\kappa_B\), \(\mathcal D=\{k:|k|\le K\}\), and
\[
 F(k)=\frac{\widehat{Y_1-Y_2}(k)}{|Q|}
     =\sum_{j=1}^B H_j(|k|) A_j(k).
\]
Here \(A_j(k)\) is the weighted shifted band characteristic difference times the known normalized square transform \(W(k)=\widehat{\mathbf1_Q}(k)/|Q|\). Thus each \(A_j\) is the transform of a signed compact measure of total variation at most two, after convolution with a uniform probability on the square. Its support has a fixed radius bound including the recentering translation. In contrast \(F\) is only piecewise analytic in frequency and is zero outside \(\mathcal D\). Each \(H_j\) is nonnegative, bounded by one, positive inside radius \(\kappa_j\), and zero outside that radius.

The spatial field \(D=(Y_1-Y_2)/|Q|\) is entire in two complex spatial coordinates, with bound \(C\exp(K(|\operatorname{Im}z_1|+|\operatorname{Im}z_2|))\) by compact Fourier support and its uniform Fourier \(L^1\) bound. Choose a Euclidean-coordinate subsquare \([-r,r]^2\subset U\) after recentering. Use \(q\) equally spaced real interpolation nodes in each coordinate. On \(|z|\le r\), the sum of the univariate absolute Lagrange weights is at most \(A^{q-1}\), \(A=2e\), by the equispaced factorial denominators and numerator bounds \(2r\). On the interpolation contour of radius \(r+q/K\), the clearance from the nodes and evaluation disc is at least \(q/K\); the ratio of contour radius to clearance is at most two when \(q\ge Kr\). The usual Cauchy interpolation remainder then gives \(R_q\le 2C e^{2Kr}(2eKr/q)^q\), uniformly when the other coordinate lies in its fixed disc. Interpolating the two coordinates successively bounds \(|D|\) on the resulting fixed complex polydisc by \(C\delta A^{2q}+(1+A^q)R_q\). With \(q=\lceil 2\log(1/\delta)/\log\log(1/\delta)\rceil\), the latter is at most \(C'\delta^{1/2}\) for small \(\delta\). This step compares genuine compact-bandwidth fields.

Cauchy's estimate on that spatial polydisc gives for all multi-indices \(\alpha\)
\[
 \left|\int_{\mathcal D} k^\alpha F(k)\,dk\right|
   =(2\pi)^2|\partial^\alpha D(0)|
   \le C\delta^{1/2}\alpha!\,r^{-|\alpha|}
\]
for a fixed \(r>0\). In particular, for all complex polynomials \(Q_0\) of total degree at most \(N\),
\[
 \left|\int_{\mathcal D} F(k)Q_0(k)\,dk\right|
 \le C\delta^{1/2}\exp(C_P N\log(N+2))\,\|Q_0\|_{\infty,\mathcal D}.
 \tag{1}
\]
For the polynomial norm used here and below, take an arbitrary fixed closed square \(V'\) of positive area inside the relevant frequency region. In its affine coordinates \(t_i=(k_i-c_i)/h_i\), expand a degree-\(N\) polynomial in tensor orthonormal Legendre polynomials. The Euclidean basis coefficient norm is exactly its \(L^2(V')\) norm. For a one-dimensional Legendre polynomial the identity \(L_j(t)=2^{-j}\sum_{u=0}^j\binom{j}{u}^2(t-1)^{j-u}(t+1)^u\) gives ordinary monomial coefficient sum at most \((2M')^j\) after affine scaling, where \(M'=\max_{i,\pm}\|t_i\pm1\|_{\mathrm{coef},1}\) and \(\sum_u\binom{j}{u}^2\le4^j\). Here \(\|\cdot\|_{\mathrm{coef},1}\) is the sum of absolute monomial coefficients and is submultiplicative. The tensor normalization is bounded by \(C(N+1)\) and the sum over the \((N+1)^2\) terms costs a factor at most \(N+1\) by Cauchy–Schwarz. Thus the coefficient sum, and the sup on \(\mathcal D\) after multiplying by \(\max(1,K)^{2N}\), are each at most \(e^{C_{V'}(N+1)}\|Q_0\|_{L^2(V')}\). In (1) use a fixed interior square of \(\mathcal D\) and bound the latter by a constant times \(\|Q_0\|_{\infty,\mathcal D}\); for the later local lower estimate use the square inscribed in \(V_j\).

## 2. Spectral polynomial model and observable tests

Let \(P_j\) be the Taylor polynomial of \(A_j\) at zero of total degree \(m\ge2\). Taylor's inequality for the real-frequency exponential and the compact signed-measure support give
\[
 \|A_j-P_j\|_{\infty,\mathcal D}\le E_m,\qquad
 E_m\le \exp[-m\log m+C_R(m+1)] .
\]
In detail, truncate \(e^{-ik\cdot u}\) at degree \(m\) inside the signed integral; its real-line remainder is bounded by \((KR)^{m+1}/(m+1)!\) for the fixed support radius \(R\). Put \(F_m=\sum_j H_j P_j\), so \(\|F-F_m\|_\infty\le B E_m\) on \(\mathcal D\). A key distinction is that (1) bounds moments of **the actual \(F\)**; the Taylor approximation error is charged by the ordinary sup of a polynomial test, not by the derivative amplification in (1).

Choose centers \(z_j\) strictly inside the real annuli \(\kappa_{j-1}<|z_j|<\kappa_j\), with \(\kappa_0=0\). Fix \(\Delta>0\) smaller than every distance \(|z_j|-\kappa_{j-1}\). Fix \(R_D>2K\) and set
\[
 d_*=-\log(1-\Delta^2/R_D^2)>0 .
\]
Take inner disks \(V_j\) of a common sufficiently small radius \(\rho\) about \(z_j\), entirely inside their open annuli. On \(V_j\), \(H_j\) has a fixed positive floor. Define \(a_*=-\log(1-\rho^2/R_D^2)\); choose \(\rho\) so that \(Ba_*<d_*/2\). For an integer \(\ell\) to be specified, the real polynomial
\[
 L_j(k)=(1-|k-z_j|^2/R_D^2)^\ell
\]
satisfies \(0\le L_j\le1\) throughout \(\mathcal D\), \(L_j\ge e^{-a_*\ell}\) on \(V_j\), and \(L_j\le e^{-d_*\ell}\) on the support of any lower mode \(i<j\).

Write \(x_j=\|P_j\|_{\infty,\mathcal D}\). Test \(F_m\) against the polynomial \(Q_j=L_j\overline{P_j}\), of degree at most \(N=m+2\ell\) (the conjugate here conjugates polynomial coefficients on the real plane). The \(j\)-th diagonal term satisfies
\[
 \int_{\mathcal D} H_j L_j |P_j|^2
 \ge e^{-C_0(m+1)-a_*\ell}x_j^2
\]
by the positive floor and the fixed-inner-square polynomial estimate proved above. The measured-moment term is bounded via (1) and \(\|Q_j\|_\infty\le x_j\). Replacing \(F_m\) by \(F\) in this term adds at most \(C E_m x_j\). Higher modes cost at most \(C x_j\sum_{i>j}x_i\), and lower modes cost at most \(C e^{-d_*\ell}x_j\sum_{i<j}x_i\). Dividing by \(x_j\) when it is nonzero (otherwise the row is automatic) gives
\[
 x_j\le A_m\left[b_m+\sum_{i>j}x_i
                         +e^{-d_*\ell}\sum_{i<j}x_i\right],
 \quad
 A_m=C e^{C_0(m+1)+a_*\ell},\quad
 b_m=C\bigl[\delta^{1/2}e^{C_P N\log(N+2)}+E_m\bigr].
 \tag{2}
\]
These are comparison tests in the proof, not source-dependent experimental poses.

## 3. Absorb all lower-band leakage instead of declaring an error floor

Let \(X=\sum_j x_j\). In (2) bound each lower-mode sum by \(X\), and sum the descending recursion, obtaining
\[
 X\le(1+A_m)^B\,[b_m+e^{-d_*\ell}X].
\]
Choose \(\ell=\lceil K_0m\rceil\) with fixed \(K_0\) sufficiently large that \((d_*-Ba_*)K_0>BC_0+1\). Then \(e^{-d_*\ell}(1+A_m)^B\le1/2\) for all sufficiently large \(m\). The lower contamination is therefore absorbed, rather than paid as an exponential approximation floor:
\[
 X\le C e^{C_2m}
   \bigl[\delta^{1/2}e^{C_3m\log(m+2)}
             +e^{-m\log m+C_R(m+1)}\bigr].
 \tag{3}
\]
This is why the passage from finite ordinary spectral moments to the multi-band polynomial model can retain a power of the patch discrepancy. Lower bands are absent on the chosen inner ball but may be nonzero wherever the polynomial multiplier leaks.

## 4. Aggregate tensor and iid consequence

The mass, first, and second jets of \(A_j\) are exactly those of its Taylor polynomial \(P_j\). The coefficient estimate bounds their differences by \(C e^{C_4m}x_j\). Choose \(m=\lfloor c\,\log(1/\delta)/\log\log(1/\delta)\rfloor\) with fixed sufficiently small \(c>0\). In (3), including this last coefficient factor, the data term is then at most \(C\delta^{1/4}\) and the Taylor term at most \(C\delta^{c/2}\) for sufficiently small \(\delta\). Since \(W(0)=1\), recovering the first two weighted source jets from those of \(A_j\) uses only fixed square jets and does not divide by a band weight. Correct by the same known signed phases, sum the weighted raw moments and centralize. Compact support controls the products of centroids. The aggregate covariance \(T=\tau S^2\) has a uniformly positive spectral bracket, so its positive square root and trace-normalized spin preserve this comparison order. This proves the Hölder bound, with, for instance, a positive \(\beta\) no larger than \(\min\{1/4,c/2\}\).

Use the actual predeclared fixed histogram fitting square and its interior square for the real-to-complex interpolation; no data from a larger unseen patch. Combining a uniform iid raw patch histogram radius of order \((\log n/n)^{1/4}\), a measurable admitted fit and failure probability \(n^{-2}\) gives a sufficient worst-case shear RMSE \(O((\log n/n)^{\beta/4})\) with bounded output. Specifically, if the true and fitted admitted fields differ by at most three times the histogram radius on the event, bounded shear diameter gives worst MSE at most the squared good-event bound plus \(D_g^2n^{-2}\). This uses exactly the same fixed posed hit/MISS experiment and incident trial count as the earlier upper. The estimated field is not analytically continued as arbitrary noisy data: the estimates only bound the difference of two permitted mean fields. The [refined spatial adaptive lower](../../general/foundations/SCIENCE_SPATIAL_POWER_EXPONENT_REFINEMENT.md) excludes uniform root-\(n\); it and this sufficient upper do not determine a sharp algebraic exponent. The argument is analytic only; no new optical calculation or instrument evidence.
