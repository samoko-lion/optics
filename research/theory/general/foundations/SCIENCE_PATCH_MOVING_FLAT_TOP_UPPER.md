# A moving flat-top window improves the bounded-patch annular error

*Internal analytic research record, independent audit PASS; human verification unrecorded. Sufficient stability, not sharpness.*

## Fixed registered model

Use the same bounded open two-dimensional pose patch \(U\), fixed centered native square \(Q\), and raw unit-incident capture means as in the known-phase finite-band experiment. The positive distinct radian cutoffs \(\kappa_1<\cdots<\kappa_B\) and signed band shifts are known exactly. Weighted shifted pre-Airy source measures are nonnegative, have total mass one and a common compact absolute support bound. Individual band masses may vanish, and conditional profiles need not be radial. Their intrinsic aggregate central tensor is \(\tau I\), with \(\tau\) bounded away from zero, and the determinant-one SPD shear lies in a fixed compact class.

On the three fixed rays used for the weighted moment jets, retain the guarded closed annular windows between cutoffs. Let \(\mathcal K\) be their union in the spatial-frequency plane. It is compact and at a fixed positive distance from the origin, each cutoff circle, and the chosen square-transform zeros. The exact annular continuation estimate is used only on this prescribed set. In particular there is no claim at a cutoff edge.

## Uniform local analyticity on the windows

For two admitted raw means define \(D=Y_1-Y_2\) and \(F(k)=\widehat D(k)/|Q|\), with Fourier sign \(e^{-ik\cdot x}\). Globally on the real plane, \(|F|\le 2\) since each mean is nonnegative and integrates to \(|Q|\). At any \(k\in\mathcal K\), \(F\) has a holomorphic extension on a fixed complex neighborhood of \(k\), with a uniform bound. To see this, the shifted compact-source transforms and square factor are entire with a uniform bound on bounded complex sets. In a sufficiently small neighborhood of \(k\) use the branch \(\sqrt{z\cdot z}\) positive at the real point. An active clear-Airy OTF continues holomorphically there, away from the origin and cutoff endpoints; an inactive OTF is identically zero on the real neighborhood and uses the zero extension. Compactness of \(\mathcal K\) and fixed positive reserves give one common radius and bound. This is local analyticity of the raw transform, not a complex extension through a cutoff.

Consequently, with some \(\rho>0\) and \(C<\infty\) fixed, the Taylor polynomial \(P_{k,m-1}(q)\) of \(F(k-q)\) at \(q=0\), through total degree \(m-1\), satisfies a useful global remainder bound
\[
 |F(k-q)-P_{k,m-1}(q)|\le C(2|q|/\rho)^m
 \qquad (q\in\mathbb R^2,\ k\in\mathcal K).
\]
For a real unit ray in \(q\), Cauchy's estimate bounds each degree-\(j\) coefficient by \(C_0\rho^{-j}\). If \(|q|\le\rho/2\), its analytic tail gives the inequality. If \(|q|\ge\rho/2\), the real transform is globally bounded, and each polynomial term is bounded by \(C_0 2^{-j}(2|q|/\rho)^m\); summing proves the other case. No smoothness is needed where \(k-q\) reaches a cutoff.

## A flat-top window with order chosen after the error scale

Choose fixed \(0<b<a\) with \(a+b<1/\sqrt2\). In one dimension let \(v_M\) be the convolution of the indicator of \([-a,a]\) with \(M\) uniform probability densities on \([-b/M,b/M]\), and put \(w_M(x)=v_M(x_1)v_M(x_2)\). Then \(0\le w_M\le1\), it equals one on a fixed neighborhood of zero, and its support is inside the unit disk. For \(A_M=M/b\), each one-dimensional Fourier factor satisfies
\[
 |\widehat v_M(p)|\le 2a\,\min\{1,(A_M/|p|)^M\}.
\]
With \(M=m+3\), direct integration over \(|p|\le A_M\) and \(|p|>A_M\) gives
\[
 \int_{\mathbb R^2}|p|^m|\widehat w_M(p)|\,dp
   \le C_1 A_M^2(2A_M)^m .
\]
Indeed the one-dimensional \(m\)-moment of the displayed envelope is bounded by a constant times \(A_M^{m+1}[(m+1)^{-1}+(M-m-1)^{-1}]\), and one uses the product bound and \((|p_1|+|p_2|)^m\le 2^m(|p_1|^m+|p_2|^m)\). These integrable Fourier moments justify inversion and differentiation at zero.

After a common coordinate translation, take the center of a fixed closed ball inside \(U\) to be zero; this changes \(F\) only by a common phase and leaves all tensor targets and local analyticity bounds intact. For \(w_{M,L}(x)=w_M(x/L)\), the integral of \((2\pi)^{-2}\widehat w_{M,L}\) is one and all its polynomial moments of degrees \(1,\ldots,m-1\) vanish, since \(w_{M,L}\) is constant near zero. Fourier multiplication, the exact polynomial cancellation, and the remainder bound therefore give
\[
 \sup_{k\in\mathcal K}
 \left|\widehat{D w_{M,L}}(k)/|Q|-F(k)\right|
 \le C_2 M^2(C_3 M/L)^m .
\]
Choose \(m=\lfloor c_0 L\rfloor\) with a sufficiently small fixed \(c_0>0\). For all sufficiently large \(L\), \(M=m+3\) satisfies \(C_3 M/L\le 1/2\), so the right side is \(O(e^{-c_1 L})\) after absorbing its polynomial prefactor. The order depends only on the chosen accuracy scale and fixed constants, not on the unknown field. This moving window is the step that avoids truncating an oscillatory Fourier integral by its absolute Airy mass tail.

## Patch comparison and aggregate tensor

Let \(\delta=\|D\|_{\infty,U}\), \(B_\delta=\log(1/\delta)\). The independently checked real-ray continuation step for compact Fourier support, before its absolute-tail step, gives a uniform bound on the ball of radius \(L\) with \(L\asymp B_\delta/\log B_\delta\). Explicitly, for a fixed inscribed radius \(r_0\), take \(n_{\rm line}=\lfloor B_\delta/(4\log B_\delta)\rfloor\) and \(L=n_{\rm line}/(4e\kappa_B)\). The real interpolation bound is
\[
 \delta[e(L+r_0)/r_0]^{n_{\rm line}-1}
 +C_4[e\kappa_B(L+r_0)/n_{\rm line}]^{n_{\rm line}}
 \le e^{-B_\delta/2}+C_4\,2^{-n_{\rm line}}
\]
for small enough \(\delta>0\). Bounded shifts do not affect the compact Fourier-support or uniform derivative bound used here. Because \(w_{M,L}\) is supported in that ball, the localized transform \(\widehat{D w_{M,L}}/|Q|\) is uniformly \(O(L^2 e^{-c_2 L})\). Combining the two steps yields the normalized annular error
\[
 \sup_{k\in\mathcal K}|F(k)|
 \le C_5\exp[-c_3 B_\delta/\log B_\delta].
\]

Feed this error into the fixed separated-band complex-disc jet theorem, for instance using its sufficient Hölder exponent \(1/2\). Apply the same exact inverse phases and sum the weighted transforms before taking first and second jets. The resulting aggregate central tensor and, with the fixed positive tensor reserve, reduced shear have an error bound of the same exponential-in-\(B_\delta/\log B_\delta\) form with a possibly smaller constant in the exponent. The proof uses no division by a small band mass, no radial-profile restriction, and no noisy per-band image reconstruction.

In the same iid bounded-pose experiment use the actual predeclared histogram fitting square, and its inscribed ball, not any larger unseen patch. A qualified uniform raw patch histogram radius of order \((\log n/n)^{1/4}\) with polynomial failure gives the admissible-field comparison at that scale. Substituting it above and using bounded shear output on the exceptional event gives a sufficient worst-case RMSE of order
\[
 C\exp[-c\,\log n/\log\log n].
\]
This is faster than any fixed inverse power of \(\log n\), but is not a fixed algebraic rate in \(n\). The independently verified quantitative lower in SCIENCE_LOCALIZED_SPECTRAL_L1_LOWER.md is c n^(-1/2)(log n/loglog n)^4; it does not match this upper or establish optimality. Unknown gaps or phases, arbitrary unqualified windows, finite point calibration and real detector dose are not covered.
