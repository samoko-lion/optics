> Independent mathematical and physical PASS. Distinct fixed known strict-overlap quadrature pupil, compact positive unit pair. No numerical tuning, actual tagged-contrast claim, or hardware validation.

# Explicit small-support positive cubic alias in a fixed quadrature-core strict overlap

**New author candidate, independent review required.** This is a predeclared analytical comparison in the known quadrature-core model, not a modification of the previously executed hard-annulus witness, not the touching phase-core example, not a parameter sweep and not a realistic instrument simulation. It uses the explicit order-two strict-overlap operator already audited in optics_fixed_quadrature_core_exact_cubic_support_threshold_simple_vector_and_touching_alias_20261223.md. All inequalities below are symbolic rational bounds; no numerical optics or code was run.

## 1. Fixed physical bench and target

Fix reciprocal outer cutoff \(s\in[1,3]\), uniform incident density \(q=1/2\), zero chromatic displacement, fixed known \(\rho=1/2\), \(\beta=\sqrt{2}\), with single complex circular pupil \(A=D_1+i\beta D_\rho\). Let \(H_c\) denote the actual normalized clear-disk OTF of cutoff one, zero above cutoff. The normalized intensity transfer at spatial frequency \(k\), \(r=|k|\), is
\[
 H(r,s)=\frac{H_c(rs)+cH_c(rs/\rho)}{Z},\qquad
 c=\beta^2\rho^2=1/2,\quad Z=1+c=3/2 .
\]
This follows from exact cancellation of the two conjugate mixed disk overlaps. It does not posit two independently observed clear channels. Passive scaling by \(1/\sqrt{3}\) leaves the normalized PSF unchanged and gives known entrance throughput \(Z/3=1/2\). We use unit true incidence at the normalized admitted plane. If the upstream constant efficiency is charged instead, it multiplies both raw HIT fields by \(1/2\); the true MISS includes that rejection and remains identical.

The selected target is the normalized true cubic weight \(\tau(s)=s^3/10\), since \(\int_1^3 qs^3 ds=10\). This is a normalized target weight, not an added observed label or acceptance probability. The optical geometry is strict overlap: \(\rho U=3/2>L=1\). Spatial variables here have the units conjugate to the declared cutoff scale under \(\widehat f(k)=\int e^{-ik\cdot x}f(x)dx\). The compact support radii below are in those units, not an automatic conversion to the pitch units of a different benchmark.

## 2. Explicit paired compact spectral multiplier

Before constructing the density, choose the low paired interval \([17/16,23/16]\) of length \(\ell=3/8\), center \(s_0=5/4\). Set
\[
 b_*(s)=
 \begin{cases}t^2(1-t)^2,&t=(s-17/16)/\ell\in[0,1],\\0,&\text{otherwise}.\end{cases}
\]
Convolve it with a nonnegative even \(C^\infty\) unit mollifier supported on \([-1/32,1/32]\), e.g. the normalized usual \(\exp[-1/(1-(32s)^2)]\) inside that interval and zero outside. Call the result \(b\). It is smooth, nonnegative, supported on \([33/32,47/32]\Subset(1,3/2)\). Its paired high support under \(s\mapsto s/\rho=2s\) is \([33/16,47/16]\Subset(1,3)\), disjoint from the low support. Since \(b_*\) and its first derivative vanish at both endpoints, the weak second derivative of the extension has no boundary delta. Convolution gives the following exact bounds using ordinary weak derivatives:
\[
 \|b\|_\infty\le 1/16,\quad
 \|b'\|_\infty\le 4/3,\quad
 \|b''\|_\infty\le128/9.
\]
Indeed \(t(1-t)\le1/4\), \(|2t(1-t)(1-2t)|\le1/2\), and \(|2-12t+12t^2|\le2\), with the required powers of \(\ell^{-1}\). Even unit mollification preserves both zeroth and first moments; hence \(\int b=\ell/30=1/80\) and \(\int s b(s)ds=(5/4)/80=1/64\). Define
\[
 E(s)=s^2b''(s)+5sb'(s)+3b(s),\qquad
 \|E\|_\infty\le (47/32)^2(128/9)+5(47/32)(4/3)+3/16<41 .
\tag{1}
\]

Here \(\lambda=\rho^{-2}=4\), \(w=r^2\), \(B_j=1-\lambda^jws^2,\ H_j=H_c(rs/\rho^j)\). The physical order-two vector annihilator for the low/high pair is
\[
 \mathcal P_w(h_1,h_2)
  =\lambda(ws h_1'+B_0h_1'')+c(\lambda^2ws h_2'+B_2h_2'').
\tag{2}
\]
For clarity, it kills each actual row \((H_0,0),(0,H_2),(cH_1,H_1)\). On an active clear branch \(H_j''/H_j'=-\lambda^jws/B_j\), and both derivatives vanish on inactive pieces. In the shared row the identity \(\lambda B_0+B_2=(1+\lambda)B_1\) gives the cancellation, with no division required in (2). The actual clear OTF is \(C^1\) at its extinction, with locally integrable weak second derivative, so this is also a global weak identity across every real edge. At \(r=0\) the rows are constant. The compact smooth \(b\) ensures no spectral endpoint terms.

The two formal adjoints applied to \(b\) produce
\[
 f(s,w)=4[b''(s)-wE(s)],\qquad
 g(s,w)=\tfrac12[b''(s)-16w E(s)] .
\]
Thus \(\int f H_0=0,\ \int g H_2=0,\ \int(c f+g)H_1=0\) exactly for all real frequencies. Define \(F(s,w)=F_0(s)+w F_1(s)\) at the actual spectral coordinate by
\[
 F(s,w)=
 \begin{cases}
 f(s,w)/q=8[b''(s)-wE(s)],&s\in[33/32,47/32],\\
 \rho g(\rho s,w)/q=\tfrac12 b''(s/2)-8w E(s/2),&s\in[33/16,47/16],\\
 0,&\text{otherwise}.
 \end{cases}
\tag{3}
\]
The factor \(\rho\) is indispensable: it cancels the high-coordinate Jacobian \(ds_{\rm high}=ds_{\rm low}/\rho\). Since the three rows in (2) combine to the actual two-component OTF, (3) satisfies
\[
 \int_1^3 q H(r,s) F(s,r^2)ds=0 \quad\text{for every }r\ge0 .
\tag{4}
\]
Both \(F_0,F_1\) are real smooth and compactly supported in the two declared spectral intervals. Their uniform bounds from (1) are
\[
 |F_0|\le(8)(128/9)<114,\qquad |F_1|\le 8\cdot 41=328 .
\tag{5}
\]
The target DC spin weight is not zero. Two integrations by parts (or the DC adjoint identity) give
\[
 J:=\int_1^3 q\tau(s)F_0(s)ds
 =6(1/10)(4+c\rho^{-3})\int s b(s)ds
 =6(1/10)(4+4)/64=3/40.
\tag{6}
\]
In particular, this result uses the actual uniform incident measure and selected target normalization, not an unweighted integral of the conditional perturbation.

## 3. Compact positive source with explicit unit and center bounds

In spatial coordinates \(x\in\mathbb R^2\), choose a radial nonnegative \(C^\infty\) unit mollifier \(m\) supported on the radius-\(1/32\) disk (the normalized radial exponential bump as above). Choose
\[
 \chi_*(x)=\tfrac5\pi(1-|x|^2)_+^4,\qquad \chi=\chi_* *m .
\]
The normalization \(\int\chi_*=\pi(5/\pi)\int_0^1(1-t)^4dt=1\) is exact. It is \(C^3\) across its edge with bounded weak fourth derivatives (no fourth-order boundary delta). The mollified \(\chi\) is smooth radial unit, support radius at most \(33/32\). Put \(T=\partial_1^2-\partial_2^2\), and \(\Delta_x=\partial_1^2+\partial_2^2\). For \(t=|x|^2<1\), direct differentiation gives
\[
 T\chi_*=\tfrac{240}{\pi}(x_1^2-x_2^2)(1-t)^2,
\quad
 \Delta_x T\chi_*=\tfrac{960}{\pi}(x_1^2-x_2^2)(8t-6).
\]
To check the second formula, \(\Delta[(x_1^2-x_2^2)p(t)]=4(x_1^2-x_2^2)(tp''+3p')\). Outside the disk the weak derivatives above are zero almost everywhere. Using \(t(1-t)^2\le4/27\), \(t|8t-6|\le2\) for \(0\le t\le1\), and \(\pi>3\), the smoothing preserves the strict bounds
\[
 \|T\chi\|_\infty<12,\qquad
 \|\Delta_xT\chi\|_\infty<640 .
\tag{7}
\]

Let \(p_*\) be the normalized uniform disk of radius \(17/16\), and \(p=p_* *m\), another smooth radial nonnegative unit density. It has radius at most \(35/32\) and equals \(1/[\pi(17/16)^2]>1/4\) on the closed radius-\(33/32\) disk, containing all signed spatial derivative supports. This strict reserve uses \(\pi<22/7\). Its per-axis second moment \(\mu\) is bounded by addition of centered convolution covariances:
\[
 289/1024=(17/16)^2/4 \ \le\ \mu\
 \le (17/16)^2/4+(1/32)^2/2
 =579/2048<3/10 .
\tag{8}
\]
The mollifier's per-axis moment is at most half its squared support radius by radiality. No numerical shape integral is used.

Predeclare physical scale \(R=3\), density scaling \(p_R(x)=R^{-2}p(x/R)\), \(\chi_R(x)=R^{-2}\chi(x/R)\), and fixed amplitude \(\alpha=1/125000\). The actual two entire conditional post-shear sky laws are the densities
\[
 u_\pm(s,x)=p_R(x)\ \pm\
  \alpha R^2\left[F_0(s)T\chi_R(x)+F_1(s)(-\Delta_x)T\chi_R(x)\right].
\tag{9}
\]
By scale and (5), (7), the magnitude of the signed part is bounded on its support by
\[
 R^{-2}\alpha(114\cdot12+328\cdot640/R^2)
 <R^{-2}\alpha\cdot25000=R^{-2}/5 .
\]
Here \(114\cdot12+328\cdot640/9<25000\) follows directly by integer multiplication. The baseline on that support is greater than \(R^{-2}/4\), so both \(u_\pm\) are nonnegative with a strict positive reserve there; elsewhere they are \(p_R\). Unit conditional mass follows from compact integration by parts of \(T\chi_R\) and \((-\Delta_x)T\chi_R\). They are centered and separately even in the two coordinates (also true of the signed derivatives), real and smooth in both variables. Their common spatial support is radius at most \(R(35/32)=105/32\).

## 4. Exact full law and quantitative true relative target gap

The actual conditional signed Fourier difference from the baseline is \(\pm \alpha R^2\widehat{T\chi_R}(k)F(s,|k|^2)\), by the stated Fourier convention and derivative transformation. Its integrated post-OTF difference is identically zero by (4). Thus the positive optical image densities agree everywhere (equivalently as probability measures by Fourier uniqueness). In particular the true registered unit-square HIT law agrees at **every** pose and the true complement MISS agrees. This is an exact probability-law alias, not merely a low-jet match or a small signed Fourier diagnostic. Any identical conditional adaptive policy using these ordinary incident opportunities and the same genuinely source-independent point/reference channel has the same complete record law. Additional source-dependent spectral observations are not covered.

Only the degree-zero part of \(F\) contributes to the second tensor, since the four spatial derivatives annihilate quadratic moment tests. Compact integration by parts and \(\int\chi_R=1\) yield
\(\int xx^\top T\chi_R=2\operatorname{diag}(1,-1)\).
Both true selected centers are zero. Equations (6) and (8) therefore give the actual normalized selected covariances
\[
 \Sigma_\pm=R^2[\mu I\pm d\operatorname{diag}(1,-1)],
 \qquad d=2\alpha J=3\alpha/20 .
\]
They have the same trace and different axis variance, with exact relative contrast
\[
 \frac{(\Sigma_+)_{11}-(\Sigma_-)_{11}}{\operatorname{tr}\Sigma_+}
  =d/\mu>(3\alpha/20)/(3/10)=\alpha/2=1/250000 .
\tag{10}
\]
This is greater than four parts per million in a relative covariance ratio despite the equal full optical law.

If the separately stipulated physical target model is a common determinant-one stretch of a source whose selected aggregate covariance is isotropic, define for the two worlds their true stretches
\[
 S_\pm=\operatorname{diag}\left[
  \left(\frac{\mu\pm d}{\mu\mp d}\right)^{1/4},
  \left(\frac{\mu\mp d}{\mu\pm d}\right)^{1/4}\right].
\]
Pull back each full conditional sky law (9) by its own \(S_\pm^{-1}\), identically across colors within its world. Both resulting intrinsic families are positive, unit and centered, with the same selected weighted aggregate covariance \(R^2\sqrt{\mu^2-d^2}I\). This imposes selected tensor isotropy, not per-wavelength radiality. For an optional signed axial reduced-shear convention \(g=(S_{11}-S_{22})/(S_{11}+S_{22})\), put \(\delta=d/\mu>0\). The separation is
\[
 g_+-g_-=\frac{2\delta}{1+\sqrt{1-\delta^2}}\ge\delta>1/250000.
\]
The worlds are near round with opposite signed axial shear, not a preexisting nonround scalar prior. From \(\mu>1/4\) and the explicit small \(d\) we have \(0<\delta<1/100\). Consequently the operator norm of either inverse stretch is \(\big[(1+\delta)/(1-\delta)\big]^{1/4}<16/15\), since \(101/99<(16/15)^4\). The intrinsic support radius is strictly less than \((105/32)(16/15)=7/2\) in this bench's declared units.

## 5. Interpretation and boundaries

This is a genuinely positive compact unit-density alias in the simple strict-overlap phase-core model. Its analytic derivative burden is low (spatial order four instead of the touching phase-core order ten or much higher hard-annulus recipe), so an explicit nontrivial relative target gap follows within radius \(7/2\) after the optional physical isotropic pullback. The proof is independent of the old one-shot illustration. It changes neither fixed hard-annulus results nor any frozen numerical witness. The known pupil has a real passive constant throughput if charged upstream but no observed auxiliary clear channels. No claim is made that these units are a realized pixel pitch, that a detector realizes the named pupil, that the separation is practical to estimate, that an added label has a particular finite-dose improvement, or that this amplitude is optimized. In fact ordinary true-law discrimination remains impossible in the model for these two sources regardless of count. The construction is not a strict-touching lower nor a universal fixed-radius/modulus theorem. It is one explicit predeclared overlap pair under the broad compact, independently color-variable, selected aggregate-tensor model.
