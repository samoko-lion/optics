> Distinct known quadrature-core amplitude-and-phase pupil and explicit R40 positive pair: independent mathematical and physical PASS. Not hard annulus, no measured performance, no new optical run or actual tagged square response.

> Copy clarification: zero chromatic displacement, not zero internal pupil phase. Fixed R40 scale has actual support radius45 in optical/pitch units, broad resolved source. Earlier hard-annulus fixed-grid simulation remains HOLD.

# A normalized quadrature-core pupil: explicit low-order touching alias and finite positive relative covariance contrast

**New distinct mathematical candidate, for independent math and physical-scope review.** This is not the hard annulus or a retuned hard-annulus test. All coefficients, single source scale and amplitude below are analytically specified, with hand inequalities only. No simulation, optical run, parameter sweep, actual fabrication, or practical detectability claim.

## 1. A single coherent two-zone amplitude/phase pupil and declared normalization

Take the known circular pupil amplitude \(A=D_1+iD_{1/2}\), a unit outer disk and a concentric inner radius ratio \(\rho=1/2\) with complex addition in the core. In the outer zone the amplitude is 1, in the inner zone \(1+i\). Physically passive scalar normalization may multiply the whole pupil by \(1/\sqrt2\), so every amplitude modulus is at most one. This does not change the normalized incoherent PSF (single amplitude field squared), and the admitted optical-plane throughput convention is explicitly unit here. At the maximum passive scaling the entrance-plane integrated intensity relative to the clear-unit-disk incident power would be \((1+\rho^2)/2=5/8\), a constant scalar; treating it as true upstream incident efficiency would multiply the common HIT by \(5/8\) and include rejected trials in MISS, preserving equality of the two constructed worlds. No equal entrance-photon cost across pupils or claimed physical device.

By concentric disk autocorrelation the two equal mixed overlaps have coefficients \(\pm i\), so cancel exactly. The normalized actual OTF is
\[
 H_{\rm q}(y)=\{H_c(y)+c H_c(y/\rho)\}/Z,\qquad
 c=\rho^2=1/4,\quad Z=1+\rho^2=5/4 .
\]
Here \(H_c(y)\) is the physical clear disk overlap, zero beyond one. Both terms are true parts of the autocorrelation of a **single** known pupil; neither is separately measured. This is a two-zone amplitude/phase pupil (not an equal-modulus phase-only mask or an opaque annulus). It is a legitimate normalized incoherent nonnegative intensity because it is formed from the Fourier amplitude square. Its actual observed law is the one registered square HIT and true MISS.

Fix reciprocal outer cutoff \(s\in[L,U]=[1,2]\), uniform known \(q=1\), zero chromatic phase, known common pupil and selected true target \(\tau(s)=4s^3/15\). Then \(L=\rho U\), so the two clear threshold supports touch. Conditional sky profiles may vary independently and compactly with known support bound (explicit below), with the usual selected intrinsic aggregate isotropy condition for reading a physical shear. We construct a genuine pair of different positive actual compact sources with exactly equal full optical and raw square laws at this touching model.

## 2. A degree-two weak spectral operator for the two-component true transfer

Set \(\lambda=\rho^{-2}=4\), \(\Delta=\lambda-1=3\), \(z=r^2\), \(x=zs^2\), \(B_o=1-x,\ B_i=1-\lambda x\). The active scalar derivative branches are \(g_o=\sqrt{B_o}\), \(g_i=\sqrt{B_i}\). Their logarithmic first and normalized second derivative ratios are
\[
 R_o=-zs/B_o,\quad R_i=-\lambda zs/B_i,\qquad
 Q_o=-z/B_o^2,\quad Q_i=-\lambda z/B_i^2.
\]
The normalized order-two Wronskian with columns \(g_o,g_i,\psi\), after multiplying by \(B_o^2 B_i^2/(\Delta z)\), gives the polynomial operator
\[
 M_z\psi=-s B_oB_i\,\psi''+(1-\lambda x^2)\psi'
                       +\lambda z^2s^3\psi .
\]
Indeed its raw normalized coefficients before multiplication are \(R_i-R_o,\ Q_o-Q_i,\ R_oQ_i-R_iQ_o\), respectively, sharing the displayed \(\Delta z\) denominator-cleared factor algebraically. The actual composite annihilator is
\[
 L_z=M_z D_s=-s B_oB_i D_s^3+(1-4z^2s^4)D_s^2+4z^2s^3D_s .
\tag{1}
\]
Off the true clipped edges its action on \(H_{\rm q}(rs)\) is zero: the derivative is a fixed linear combination of the two active \(g\)'s, or inactive constants differentiate to zero. At each true clear cutoff, \(H_{\rm q}\) and its first derivative are continuous, \(v=H_{\rm q}''\) is locally integrable of order \(O(\delta^{-1/2})\), and off-edge \(v'=O(\delta^{-3/2})\). The leading \(c_3=-s B_o B_i\) has a simple zero there. Thus \(c_3 Dv=D(c_3 v)-c'_3v\) is the integrable off-edge product: \(c_3v\) has continuous zero limit and its piecewise derivative is integrable. No endpoint distributions appear. The lower orders multiply already locally integrable derivatives. Hence (1) annihilates the actual true clipped transfer as a distribution, not its unphysical continuation. At DC the actual transfer is constant and \(L_0=-sD_s^3+D_s^2\) kills it; the DC kernel is \(\operatorname{span}(1,s,s^3)\).

## 3. Exact touching boundary rows and an explicit low-degree auxiliary

Let \(M_i=D_s-R_i,\ M_o=D_s-R_o\). Define rational endpoint functions
\[
 z A_{\rm e}=(M_i g_o/g_o)|_{U}=\frac{\Delta z U}{B_o(U)B_i(U)},\quad
 z B_{\rm e}=(M_o g_i/g_i)|_{L}=-\frac{\Delta z L}{B_o(L)B_i(L)}.
\]
Use Green boundary rows \(\mathsf B_U(f)=B_{\rm e} M_iD_s f|_U\), \(\mathsf B_L(f)=(A_{\rm e}/\rho)M_oD_s f|_L\). The weighted inner actual derivative coefficient is \(-4r\rho/(\pi Z)\) and the outer coefficient is \(-4r/(\pi Z)\). The first row therefore kills the inner derivative, the second kills the outer, and away from the finitely many physical transition/pole frequencies they give respectively
\[
 -4rz A_{\rm e}B_{\rm e}\sqrt{[1-U^2z]_+}/(\pi Z),
 \qquad
 -4rz A_{\rm e}B_{\rm e}\sqrt{[1-(L/\rho)^2z]_+}/(\pi Z).
\]
These coincide **on the actual clipped transfer**, since \(U=L/\rho\). At DC, \(A_{\rm e}(0)=\Delta U,\ B_{\rm e}(0)=-\Delta L\), \(M_i=M_o=D_s\). On the smooth target \(f=s^3\) their values are \(-6\Delta LU=-36\) and \(6\Delta LU/\rho=72\).

To realize these rows with a low-degree auxiliary, use the bilinear concomitant of the second-order operator \(M_z=pD_s^2+qD_s+r_0\):
\[
 C_M(h,b)=p b h'+(q b-(p b)')h .
\]
With \(W=g_o g_i'-g_o'g_i\) and the two known solutions of \(M_z g=0\), the duals \(b_o=-g_i/(pW)=-1/(\Delta z s^2g_o)\), \(b_i=g_o/(pW)=1/(\Delta z s^2g_i)\) have constant concomitant values one on their indicated branch and zero on the other. This follows from \(W'=-(q/p)W\), or direct substitution. They satisfy \(M_z^*b_{o,i}=0\) on smooth neighborhoods, by differentiating their constant concomitants; at least one nonzero branch there suffices. Since \(L_z=M_zD_s\), its Green concomitant is \(C_M(f',b)+f M_z^*b\), so the local duals realize endpoint functionals on all smooth \(f\).

Thus the required endpoint jets through order two of an auxiliary \(b\) are those of
\[
 b_{U}(s,z)=-\frac{A_{\rm e}B_{\rm e}}{\Delta}
                 \frac{g_o(U,z)}{s^2g_o(s,z)},\qquad
 b_{L}(s,z)=\frac{A_{\rm e}B_{\rm e}}{\Delta\rho}
                 \frac{g_i(L,z)}{s^2g_i(s,z)} .
\]
At the touching root \(T_z=1-U^2z=1-4z\), choose the normalized common polynomial clearing
\[
 D(z)=(1-L^2z)(1-U^2z/\rho^2)\,T_z^4
      =(1-z)(1-16z)(1-4z)^4 .
\]
Indeed \(D A_{\rm e}B_{\rm e}=-\Delta^2 LU T_z^2=-18 T_z^2\), so the cleared endpoint jets are those of \(+6T_z^2g_o(U)/(s^2g_o(s))\) and \(-12T_z^2g_i(L)/(s^2g_i(s))\). To match these through order two requires only the second-order binomial Taylor polynomials of the branch ratios about their own endpoints:
\[
 V_o=T_z^2+\tfrac12 T_z z(s^2-4)+\tfrac38 z^2(s^2-4)^2,\quad
 V_i=T_z^2+\tfrac12 T_z z(4s^2-4)+\tfrac38 z^2(4s^2-4)^2 .
\]
These are ordinary polynomials; at \(U\) the former has the same value/first/second \(s\) jets as \(T_z^2g_o(U)/g_o(s)\), and at \(L\) the analogous statement holds for the latter. This follows from the Taylor expansion of \((1-u)^{-1/2}\) at \(u=0\) with the endpoint displacement as \(u\); derivatives through order two of the omitted remainder vanish at that endpoint. The rational expressions are used only away from their finite exceptional \(z\); the polynomial jets extend through the exceptions.

Let \(t=s-1\), and choose once the quintic smoothstep \(\theta=10t^3-15t^4+6t^5\), with the required values \(0,1\) and first/second derivative zeros at \(L,U\). Define the single explicit auxiliary
\[
 b_{\rm aux}(s,z)=6s^{-2}[\theta V_o-2(1-\theta)V_i].
\tag{2}
\]
It matches the prescribed cleared jets at both closed endpoints, independent of \(z\). It is smooth and bounded on \([1,2]\), polynomial of \(z\)-degree two with no spatial-frequency poles. For actual transfer away from the finite exceptions, weak interior annihilation from §2 and the matched cleared boundary Green rows give
\[
 F(s,z)=L_z^*b_{\rm aux}=\sum_{m=0}^4 z^m f_m(s),\qquad
 \int_1^2 H_{\rm q}(rs)F(s,r^2)ds=0 .
\tag{3}
\]
The actual optical integral extends continuously to every exceptional real \(r\) because its multiplier is ordinary smooth bounded in \(s\) and polynomial in \(z\). At \(z=0\), \(L_0s^3=0,\ D(0)=1\); the ordinary Green identity \(\int b L f-\int f L^* b=[C_L(f,b)]_L^U\) gives \(\int_1^2 s^3 f_0(s)ds=-(-36-72)=108\). The source construction below therefore needs spatial derivatives only through **order ten** (highest \(z\)-power four), with exact true contact null and nonzero target. No numerical solve or physical edge value inversion.

## 4. Concrete analytic coefficient bounds for this one auxiliary

Put \(w=3\theta-2,\ a=(3/2)w-1,\ d=(33/8)w-15/4\) (these are scalar functions of \(s\)). Expanding (2) gives
\[
 b_{\rm aux}/6=w/s^2+z(a-10w/s^2)+z^2(d s^2-10a+30w/s^2).
\]
On \(1\le s\le2\), \(|w|\le2,\ |a|\le4,\ |d|\le12\), \(|w'|\le45/8,\ |w''|\le18,\ |w'''|\le180\). Indeed for \(u=t(1-t)\in[0,1/4]\), \(\theta'=30u^2,\ \theta''=60u(1-2t)\) (max \(10/\sqrt3<6\)), \(\theta'''=60(1-6u)\) (abs at most 60).

For easy symbolic checking, the three adjoint parts of (1) are \(L_0^*b=s b'''+4b''\), \(L_1^*b=-5 D_s^3(s^3b)\), \(L_2^*b=4[D_s^3(s^5b)-D_s^2(s^4b)-D_s(s^3b)]\), in powers \(z^0,z^1,z^2\). Applying them to the three coefficient functions in (2) gives the exact table below (each expression is \(f_m/6\)):
\[
\begin{array}{ll}
m=0:& s^{-1}w'''-2s^{-2}w''+2s^{-3}w',\\
m=1:& (-7s/2-10/s)w'''+(-9+20/s^2)w''-20s^{-3}w',\\
m=2:& (5s^3/8+35s+30/s)w'''+(23s^2/4+90-60/s^2)w''
          +(31s/4+60/s^3)w',\\
m=3:& (-117s^5/8+35s^3-150s)w'''
          +(-1803s^4/8+355s^2-450)w''
          +(-1863s^3/2+830s)w'\\
    &\qquad+(-1935s^2/2+330)w+(945s^2-300),\\
m=4:& (33s^7/2-60s^5+120s^3)w'''
          +(330s^6-840s^4+960s^2)w''
          +(3729s^5/2-3060s^3+1560s)w'\\
    &\qquad+700s^4d-1800s^2a+360w .
\end{array}
\]
The coefficient absolute bounds on \([1,2]\) for \((w''',w'',w')\) are respectively \((1,2,2),(27/2,11,20),(105,98,76),(1048,5476,9112),(4992,38400,87264)\), by elementary interval estimates (for \(m=1\) the convex \(7s/2+10/s\) has maximum \(27/2\)). The remaining absolute contributions to \(f_m/6\) in the last two rows are bounded by \(12480,163920\) using the displayed bounds for \(w,a,d\). Hence a conservative exact tuple of rational sup bounds for \(f_0,\ldots,f_4\) is
\[
 (1364,\ 16500,\ 127000,\ 2110000,\ 13500000).
\tag{4}
\]
These are symbolic bounds, not sampled values or optimized coefficients.

## 5. One predeclared finite compact support scale and actual positive target contrast

Use the fixed radial normalized polynomial bump \(\chi_0(u)=(12/\pi)(1-|u|^2)_+^{11}\) on the unit disk in normalized source coordinates (integral one). It is \(C^{10}\) across the boundary. To ensure arbitrary smoothness, convolve it with the fixed nonnegative smooth unit radial exponential bump on radius \(1/32\), zero outside. The resulting \(\chi\) is a real centered even smooth compact unit bump, support radius \(33/32\). Convolution preserves the following finite-order derivative sup bounds. Let \(T=\partial_1^2-\partial_2^2,\ t=|u|^2\). Inside the disk,
\[
 T\chi_0=4(12/\pi)11\cdot10\,(u_1^2-u_2^2)(1-t)^9.
\]
For a spin-2 harmonic factor \(u_1^2-u_2^2\), Laplacian acts radially as \(4(tD_t^2+3D_t)\). Its \(m\)-th power without the \(4^m\) factor is the operator \(t^{-2}D_t^m[t^{m+2}D_t^m]\); verify on monomials, which suffices for the polynomial in \(t\). Expanding and using \(|u_1^2-u_2^2|\le t\), each term has factor \(t^{j+1}(1-t)^{9-m-j}\) whose maximum is at most \(1/\binom{10-m}{j+1}\) by the binomial theorem. The falling-factorial coefficient cancels to give
\[
 \|(-\Delta_u)^mT\chi_0\|_\infty
 \le1760\cdot4^m\frac{(m+2)!\,9!}{(10-m)!}
                           \sum_{j=0}^m\frac{\binom mj}{j+2}
 \le1760\cdot4^m\frac{(m+2)!\,9!}{(10-m)!}2^{m-1}.
\]
Here \(\pi>3\), the expression applies for \(0\le m\le4\), and derivatives through order ten of the truncated polynomial are ordinary continuous functions (no boundary delta). Accordingly the following explicit ceilings hold also after the unit smooth convolution:
\[
 D_m=(176,\ 42300,\ 12200000,\ 3900000000,\ 1310000000000).
\tag{5}
\]

Fix a smooth radial baseline \(f_*(u)\) with unnormalized value one through support radius \(17/16\), smoothly decreasing to zero at radius \(9/8\), normalized to unit mass (use the ordinary smooth exponential taper ratio at these radii). It has a strict density floor \(>1/4\) throughout the support of \(\chi\), since its normalizer is at most \(\pi(9/8)^2<4\). Its covariance is \(\mu I\) with \(83521/331776\le\mu\le81/128\), using the radius-\(17/16\) plateau for the lower and radiality with outer radius \(9/8\) for the upper.

Choose a single fixed source scaling \(R=40\) in the optical/pitch coordinate units of this model, not a sequence or a scale optimized using observed results. Then \(\chi_R(x)=R^{-2}\chi(x/R)\) and \(f_{*,R}=R^{-2} f_*(x/R)\), so the actual common source support radius is \(45\) in these units. This is a **broad resolved finite-size example**, deliberately not the original tight radius-one hard-annulus illustration or a small-source astronomy prior. It is many reciprocal cutoff length units across; no real small-source observational utility is asserted.

Using the analytic tuples (4),(5), the normalized-coordinate sum of derivative costs is bounded by
\[
 \sup_{s,u}\left|\sum_{m=0}^4 R^{-2m} f_m(s)(-\Delta_u)^mT\chi(u)\right|
 <250000+450000+635000+2110000+2700000
 <6500000 .
\]
For the last two terms use \(D_3/40^6<1\) and \(D_4/40^8<1/5\); the other divisions are immediate rational inequalities. Thus the one fixed rational amplitude \(\alpha=1/(5\cdot6500000)\), physical amplitude \(\epsilon_R=\alpha R^2\), yields
\[
 f_{s,R}^{\pm}(x)= f_{*,R}(x)
       \ \pm\epsilon_R\sum_{m=0}^4
                            f_m(s)(-\Delta_x)^mT\chi_R(x).
\tag{6}
\]
Indeed the signed normalized-coordinate density increment is strictly less than \(1/5\), and the baseline there is \(>1/4\). Each actual \(f_{s,R}^\pm\) is positive on that reserve, nonnegative everywhere, compact smooth and unit normalized, with unchanged zero centroid (finite spatial derivatives of the compact bump integrate to zero against mass/linear tests). Both use the same known source spectral density and pupil. Equation (3) multiplied by \(\widehat{T\chi_R}\) proves identical complete actual optical fields and hence equal true square HIT/MISS at every registered pose; no separate virtual branch data are required for the alias.

Only the \(m=0\) term contributes true second spatial moments, and \(\int xx^\top T\chi_R dx=2\,\mathrm{diag}(1,-1)\) for this unit bump. Therefore the actual selected covariances are
\[
 \Sigma_\pm=R^2[\mu I\pm d_*\operatorname{diag}(1,-1)],\qquad
 d_*=2\alpha(4/15)108=288\alpha/5 .
\]
They are positive definite and distinct, with the same center and trace. The relative covariance contrast in the first axis at common trace \(2\mu R^2\) is exactly \(d_*/\mu\), and its certified lower is
\[
 \frac{d_*}{\mu}\ge (4096/45)\alpha
       =\frac{4096}{45\cdot32500000}
       >\frac1{400000}=2.5\times10^{-6}.
\tag{7}
\]
This is a dimensionless contrast, not a large raw second moment due to scale. Under the selected aggregate intrinsic-isotropy condition, the signed aligned reduced-shear gap is \(2d_*/(\mu+\sqrt{\mu^2-d_*^2})\ge d_*/\mu\), so the same lower (7) applies. Each own determinant-one inverse isotropic pullback preserves a compatible compact intrinsic support reserve (radius \(2R\) suffices with the tiny spin and positive baseline tensor floor). The large-source bound from the hard-annulus high-degree witness and the preceding frozen hard-annulus numerical example are not used.

## 6. Boundary of this contribution

For the specified known normalized quadrature-core amplitude/phase family, this is an exact low-order positive **touching** ambiguity construction, with explicit physical source normalization and a predeclared finite broad source/optical scale giving non-tiny certified relative covariance/selected shear contrast. The normalized single pupil is physically admissible as a passive mathematical complex amplitude, not proof of any real filter, pupil or detector realization. The exact hard-annulus result, its tiny frozen positive amplitude, and the compact-support gate at that different pupil are unchanged. No claim that any source support of small radius could attain this contrast, that a finite noisy measurement sees the contrast, or that this pupil is optimal. No computations, actual calibration, public claim, or generic phase/apodization theorem.
