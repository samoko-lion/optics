> Independent static PASS, specified model/method only. No experiment or device claim.

> Required audit guard: unique threshold-pole Wronskian numerator noncancellation verified in paired independent audit; common scaled Green prescription only, no degree bound for all aliases.

# Touching endpoint Green method: branch-moment degree obstruction even for smooth nonpolynomial spectral auxiliaries

**Exact analytic candidate for independent audit.** This is a scoped assessment of the low-order auxiliary route, not a new optical run or a lower bound for arbitrary touching ambiguities. The previously executed illustration is untouched. The result concerns only the specific scalar endpoint Green-moment prescription, with a common polynomial clearing and a polynomial-in-\(z\) physical spin multiplier.

Fix known hard annulus \(\rho=1/2\), \([L,U]=[1,2]\), touching \(U=L/\rho\), true uniform incident spectrum, unit efficiency and zero phase. Use the audited reduced-edge scalar annihilator \(\mathcal L_z\) (first literal extra edge powers); the same argument applies to the earlier scalar operator when it annihilates the three active analytic derivatives and realizes these same endpoint rows. The actual target is \(\tau=4s^3/15\). The chosen Green prescription uses
\[
 {\mathsf B}_U(f)=B_{\rm e}(z) (M_{i,x}D_sf)|_U,\qquad
 {\mathsf B}_L(f)=(A_{\rm e}(z)/\rho)(M_{o,x}D_sf)|_L,
\]
where
\(zA_{\rm e}=(M_{i,x}g_o/g_o)|_U\),
\(zB_{\rm e}=(M_{o,x}g_i/g_i)|_L\),
and \(M_{a,x}\) are the held normalized three-column Wronskians.
The true physical roots and activity flags coincide at touch. In this note allow the spectral auxiliary to be nonpolynomial smooth in \(s\), with any compatible dependence on \(z\), provided it realizes these same two Green rows multiplied by **one common scalar polynomial \(D(z)\)** with \(D(0)=1\), and its actual adjoint output is a polynomial in \(z\),
\[
 F(s,z)=\sum_{m=0}^J f_m(s)z^m
\]
with bounded smooth spectral coefficients. The ordinary analytic Green test identity is assumed on the complex \(z\) side where the branch tests are smooth on the closed spectral interval. This is automatic for the rationally-cleared polynomial auxiliary recipes; more generally it suffices that the branch-moment identity below is retained. This is not an assertion that every possible raw-field null has this Green representation.

## 1. One exact auxiliary-independent branch moment

For complex \(z\) off the physical positive branch-threshold interval choose the coherent analytically continued outer derivative \(g_o(s,z)=\sqrt{1-zs^2}\), and test with its smooth primitive
\[
 f_o(s,z)=\int_L^s g_o(v,z)\,dv.
\]
This is an analytic test on the actual closed spectral interval (not a claimed physical observation at complex frequency). By the scalar Wronskian, \(\mathcal L_z f_o=0\). The lower endpoint row kills this primitive because \(M_{o,x}\) kills \(g_o\); the upper row evaluates to \(B_{\rm e} z A_{\rm e} g_o(U,z)\). Thus the Green prescription forces the exact branch-moment identity
\[
 \int_L^U f_o(s,z)F(s,z)\,ds
       =-D(z)\, z A_{\rm e}(z) B_{\rm e}(z) g_o(U,z).
\tag{1}
\]
A choice of homogeneous interior auxiliary freedom cannot change this identity, independently of how much its highest polynomial coefficient in \(z\) is canceled. Smooth nonpolynomial-in-\(s\) auxiliaries are included. The physical optical null at real radii uses the separate actual clipped Green equality as usual; (1) is a valid *test* of the same boundary conditions, not an observation of a continued transfer at a nonphysical cutoff.

## 2. Growth obstruction at infinity for the literal normalized clearing

The exact asymptotics of the normalized branch Wronskians, as calculated in optics_annular_reduced_touching_literal_Hermite_highest_coefficient_ratio_and_one_smooth_cancellation_candidate_20261223.md, give
\[
 A_{\rm e}(z)\sim-\frac{27}{2^{16}}z^{-4},\qquad
 B_{\rm e}(z)\sim\frac{27}{2^7}z^{-4}.
\]
These are properties of the fixed optical endpoint row functions, not of the Hermite interpolant. Along a ray tending to complex infinity, for example the positive imaginary \(z\)-ray, avoid all exceptional real thresholds and choose a consistent \(\sqrt{-z}\) branch. Then
\[
 \frac{g_o(U,z)}{\sqrt{-z}}\longrightarrow U,\qquad
 \frac{f_o(s,z)}{\sqrt{-z}}\longrightarrow(s^2-L^2)/2
\]
uniformly on \(s\in[L,U]\). In particular the second factor is uniformly bounded there. Divide (1) by \(\sqrt{-z}\). Its right side grows as a nonzero constant times \(z^{d-7}\), where \(d=\deg D\). Its left side is \(O(|z|^J)\) since the output is a polynomial \(F\) of degree \(J\) with bounded spectral coefficient functions. Consequently the exact necessary degree condition is
\[
 J\ \ge\ d-7
\tag{2}
\]
whenever the right side has positive order. This does not use a polynomial-in-\(s\) assumption or any bound for actual generated high coefficients.

For the reduced-edge **literal common product** denominator previously considered, the exact degree \(d=124\) was derived from degree-14 endpoint row products and the two exact degree-12 leading coefficients of \(\mathcal L_z\), each raised to the fourth power. Thus **no compatible smooth spectral auxiliary with that same literal clearing can make the adjoint degree less than \(117\)**. The old polynomial Hermite output has actual top degree 119; the explicit nonpolynomial leading-coefficient replacement by a homogeneous adjoint mode reduces degree at least one, but (2) shows that merely changing its interior smooth spectral interpolation under the same literal clearing cannot remove more than two orders from the top. It cannot turn that construction into a low-spatial-derivative witness. This is a Green branch-moment obstruction, not a separately charged derivative norm estimate.

## 3. A minimal physical pole cost for any common polynomial-scaled endpoint prescription

One might change the very pessimistic literal clearing rather than auxiliary interpolation. Even here the same Green boundary prescription imposes a smaller necessary degree floor, which can be checked without computing an annihilator coefficient bank.

Put \(x=zs^2,\ b_e=1-x/e^2,\ e=(1,1/2,1/4,3/4)\), with all these ratios distinct. Let
\[
 P_e=-x/(e^2-x),\quad P_x=P_\ell+P_u-1,\quad
 Q_x-P_x(1-P_x)=4(1-P_\ell)(1-P_u).
\]
These are the dimensionless first normalized derivative ratios \(P=s g'/g\), and the mixed dimensionless normalized second derivative \(Q_x=s^2g_x''/g_x\) as in the fixed witness denominator proof. For either clear branch \(Q_e=P_e(1-P_e)\). Thus the normalized dimensionless three-column Wronskian determinant on derivative rows \(0,1,2\) is exactly
\[
 W(x)=(P_i-P_o)
  [4(1-P_\ell)(1-P_u)-(P_x-P_o)(P_x-P_i)]
 = \frac{-3x\,S(x)}{b_o^2b_i^2b_\ell^2b_u^2},
\]
where \(b_o=b_1,\ b_i=b_{1/2}\), \(P_i-P_o=-3x/(b_o b_i)\), and, writing \(p=b_\ell b_u,\ t=b_\ell+b_u\),
\[
 S(x)=4b_ob_i p-(p-b_o t)(p-b_i t).
\]
For completeness the cross-root nonzero values are immediate: at \(x=\ell^2\) or \(u^2\), \(p=0,\ t\ne0\), so \(S=-b_ob_i t^2\ne0\). At \(x=1\), \(b_o=0\) and \(p-b_i t=-107/3\ne0\), \(p\ne0\); at \(x=1/4,\ b_i=0\), \(p-b_o t=1/6\ne0\), \(p\ne0\). The latter evaluations follow from \(p-b_it=-1+8x-(128/3)x^2,\ p-b_ot=-1+2x+(32/3)x^2\). Hence this normalized Wronskian has an actual double pole at each of the four literal edge roots and no cancellation there.

The endpoint functions are \(A_{\rm e}(z)=U^{-3}W(U^2z)/z\) and \(B_{\rm e}(z)=-L^{-3}W(L^2z)/z\) with the checked cofactor order. Their removable \(z=0\) factors do not affect the positive edge poles. Consequently:
- \(A_{\rm e}\) has exact double poles at \(r=e/U=1/2,1/4,1/8,3/8\) (here \(z=r^2\));
- \(B_{\rm e}\) has exact double poles at \(r=e/L=1,1/2,1/4,3/4\).
Their product has double poles at four unique thresholds \(r=1,3/4,1/8,3/8\), and quadruple poles at the two shared thresholds \(r=1/2,1/4\).

Approach the corresponding positive \(z\)-thresholds from the upper complex side in (1). The primitive \(f_o(s,z)\) is uniformly bounded there: the square-root integrand is bounded on the compact spectral interval even when its radicand reaches zero, and the imaginary-side branch has a bounded limit. The polynomial \(F(s,z)\) with bounded coefficients is also bounded, so the left side has no divergent pole. The right side must be bounded. Its factor \(g_o(U,z)\) is nonzero at each listed threshold except \(r=1/2\) where it has a square-root zero. Thus the common polynomial \(D\) must at a minimum have:
- zeros of order at least two at the four unique thresholds;
- zeros of order at least four at both shared thresholds (at \(r=1/2\) the residual half-order square-root zero cannot cancel a full integer deficit of one polynomial factor).
All roots are six distinct positive \(z\)-values; multiplication by \(z\) introduces no cancellation there. Hence necessarily
\[
 \deg D\ge4\cdot2+2\cdot4=16 .
\]
Combining with (2), any such polynomial-output endpoint Green witness has
\[
 J\ge9 .
\tag{3}
\]
This is a **necessary degree floor for this specific common polynomial-scaled boundary mechanism**, even if using smooth nonpolynomial spectral auxiliaries and much more efficient pole cancellation than the literal product. It would require at least order \(2J+2\ge20\) in its spatial polynomial-spin differential lift if its leading coefficient is nonzero. It does not show that degree nine is attainable, that the six physical pole zeros are the only required clearing, or that all optical aliases must respect this rank-one branch-test boundary prescription.

## 4. Assessment of the low-order route

The literal denominator degree 124 incurs an unavoidable high degree *within that recipe*, independently of interior Hermite choice. To obtain a genuinely low-order spatial lift with this known boundary mechanism, one would need a radically smaller common clearing near the true physical pole cost, or a construction not using this common polynomial-scaled row. It is not enough to repeatedly cancel top asymptotic coefficients of the old literal auxiliary. The present argument does not construct such an improved clearing: apparent Wronskian roots and real smooth spatially compact lift/positive source admission would still need exact handling. A different scalar/vector annihilator or non-polynomial-in-\(z\) physical construction can evade (3); an arbitrary compact smooth Fourier multiplier is not covered by this degree argument. Therefore no actual \(10^{-6}\) dimensionless contrast at a reasonable fixed source radius is established here. This is a precise barrier and a well-defined remaining low-order existence question, not a claim that the desired positive witness cannot exist.

No coefficient fitting, rerun, parameter sweep, measured output or change to the frozen illustration.
