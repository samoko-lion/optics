**New recovery-stage author document, independently static PASS.** Different (potentially extremely large) fixed compact support R, exact touching alias with selected-isotropy dimensionless shear gap >1/15000. R unevaluated; not original small support, actual capture/pose floor or practically discernible contrast. Separate-term factorial cost is not lower bound on coupled cancellations.

# Positivity contrast in the annular touching alias: fixed-support obstruction and a scaled-support alternative

**New analytic candidate for independent review; no run, parameter scan, revision of the one-shot illustration, or practical contrast claim.** The already PASS frozen illustration has its exact same positive pair, two Fourier diagnostics, and very conservative certified amplitude. The construction below is a different physical witness, allowing a different (potentially much larger) known compact source bound. It is intended to separate an overly pessimistic positive-density certificate from an inherent optical ambiguity.

## 1. Why the original separate-derivative positivity debit is expensive at fixed small support

For any smooth compact unit-mass bump \(\chi\) supported in \(|x|\le R_0\), put \(T=\partial_1^2-\partial_2^2\). Integration by parts against \(x_1^{2m+2}\) gives
\[
 \left|\int x_1^{2m+2}(-\Delta_x)^mT\chi\,dx\right|=(2m+2)!.
\]
Indeed only the pure \(\partial_1^{2m+2}\) term survives, with sign \((-1)^m\) and unit absolute coefficient; all terms containing an \(x_2\) derivative kill that monomial. Thus
\[
 \|(-\Delta_x)^mT\chi\|_1\ge(2m+2)!/R_0^{2m+2}.
\tag{1}
\]
A pointwise supremum charge also cannot be smaller than this norm divided by support area. For a fixed small support and a construction involving very high Laplacian powers, a sufficient positivity proof that charges each such derivative term separately therefore pays a factorial scale. Better absolute derivative estimates cannot eliminate it. This is **not** a lower bound on the coupled sum of the different spectral coefficients and spatial derivatives: cancellations, different annihilators, lower-degree source constructions, or adaptive baseline shapes could do better. It does not prove that the original true feasible amplitude is close to its extremely small certificate, nor a universal optical or minimax limitation.

## 2. A simple controlled DC coefficient without changing any optical boundary flux

Use the same fixed known hard annulus \(\rho=1/2\), touching reciprocal-cutoff band \(s\in[1,2]\), uniform \(q=1\), unit efficiency, zero phase and true square HIT/MISS model. The normalized selected target is \(\tau=(4/15)s^3\). Take the accepted *mathematical* contact annihilator and auxiliary \(b_*(s,z)\) of the frozen rational-generator construction (optics_annular_touching_half_1_2_actual_positive_witness_factorized_generator_math_prelock_20261223.md). No actual generated coefficients or numeric diagnostic output are read or needed. Here \(z=|k|^2\); the explicit denominator choice yields \(c_j(s,z)=s^{j-2}P_j(zs^2)\) with nonzero leading DC coefficient. At DC its kernel is \(1,s,s^3,\log s\). Therefore
\[
 \mathcal L_0=C_0(s^2D_s^4+2sD_s^3-2D_s^2),\quad C_0\ne0.
\]
Indeed the homogeneity fixes powers \(s^{j-2}\); annihilation of \(s\) gives the first-derivative coefficient zero, of \(s^3\) gives opposite second/third normalized coefficients, and of \(\log s\) fixes them at \(-2,+2\) times the fourth coefficient.

Put \(B=C_0 b(s,0)\) so the normalized DC Green boundary concomitant has coefficients on \(f''',f'',f',f\)
\[
 s^2B,\quad -s^2B',\quad s^2B''+2sB'-2B,\quad
 -s^2B'''-4sB'' .
\]
The original touching Green prescription at these exact geometry values is \(9 f'''+18 f''\) at \(s=1\), and \(-(9/2)(f'''+f'')\) at \(s=2\). Thus any \(B=h(s)/s^2\) with \(h(1)=9,\ h(2)=-9/2\), and \(h^{(j)}(1)=h^{(j)}(2)=0\) for \(1\le j\le3\), realizes exactly the prescribed first four endpoint jets. This follows by substituting a constant \(h\) into the displayed expressions (endpoint jets suffice). Uniqueness of the triangular Green solve at DC implies these are the same jets as those of \(C_0 b_*(s,0)\).

Choose one explicit smoothstep, independently of every generated coefficient or diagnostic:
\[
 P(t)=35t^4-84t^5+70t^6-20t^7,\quad t=s-1,\qquad
 h(s)=9-\tfrac{27}{2}P(s-1).
\]
It has the required endpoint values and derivative zeros. Define the new auxiliary
\[
 \widetilde b(s,z)=b_*(s,z)+h(s)/(C_0s^2)-b_*(s,0).
\tag{2}
\]
The added function is independent of \(z\), smooth on the positive closed band, and has zero endpoint derivatives through order 3. Hence it changes **none** of the actual \(z\)-dependent Green functionals whose equality proves the physical optical null. The old weak edge annihilation applies to this smooth test just as to the original polynomial in \(s\). The new adjoint output \(\widetilde F(s,z)=\mathcal L_z^*\widetilde b=\sum_{m=0}^{J}z^m \widetilde f_m(s)\) is still polynomial in \(z\) with \(J\le276\), bounded smooth real on the closed spectral band; its \(s\) coefficient functions may now be Laurent polynomials, harmless since \(1\le s\le2\). It has exactly the same full true optical null:
\[
 \int_1^2 H_\rho(rs)\widetilde F(s,r^2)\,ds=0\quad(r\ge0),
 \qquad \int_1^2 s^3\widetilde f_0(s)\,ds=243 .
\tag{3}
\]
This is a new analytic witness with the same operator and contact geometry, not a modification or re-run of the frozen illustration.

It has a simple bounded DC amplitude. From \(\mathcal L_0^*(B/C_0)=s^2B''''+6sB'''+4B''\) and \(B=h/s^2\),
\[
 \widetilde f_0=h''''-2h'''/s+4h''/s^2-4h'/s^3.
\]
For \(u=t(1-t)\in[0,1/4]\), \(P'=140u^3\), \(P''=420u^2(1-2t)\), \(P'''=840u(1-5u)\), \(P''''=840(1-10u)(1-2t)\). The bounds on \([0,1]\) are respectively
\[
 |P'|\le35/16,\qquad |P''|<8,\qquad |P'''|\le105/2,\qquad |P''''|\le840.
\]
For the second bound maximize \(u^4(1-4u)\) at \(u=1/5\); \(420/(25\sqrt5)<8\). For the fourth, \(|1-10u|\sqrt{1-4u}\le1\) on \(u\le1/10\); on \(u\ge1/10\) its squared interior maximum \(1/5\) occurs at \(u=1/5\), with zero endpoints. The other two bounds follow directly from the displayed polynomials. Therefore
\[
 \|\widetilde f_0\|_\infty\le
 11340+1417.5+432+118.125
 =106461/8<13308.
\tag{4}
\]
No large high-order coefficient bank enters this bound.

## 3. Controlled first spatial spin and a deterministic suppression of the higher derivative costs

Use normalized coordinates \(u\in\mathbb R^2\). Take the fixed radial unit bump
\[
 \chi_0(u)=\tfrac4\pi(1-|u|^2)_+^3.
\]
It is compact \(C^2\), with
\(
 T\chi_0=(96/\pi)(u_1^2-u_2^2)(1-|u|^2)
\)
inside the unit disk, zero outside, and hence \(\|T\chi_0\|_\infty\le24/\pi<8\). No derivative distribution occurs at order two because the cutoff is \(C^2\). Convolve with one fixed even nonnegative normalized smooth mollifier supported in radius \(1/8\) to obtain \(\chi\), preserving unit mass, center and the bound \(\|T\chi\|_\infty<8\). To make high-order derivative bounds completely specified without estimating any generated function, one may take this mollifier to be the product of the two unit polynomial bumps
\[
 p_N(v)=(16/I_N)(1-1024v^2)^N {\bf1}_{|v|\le1/32},
 \quad N=556,\quad I_N=\prod_{j=1}^N2j/(2j+1),
\]
convolved with the fixed unit radial smooth exponential bump on radius \(1/32\). This product-and-mollifier probability density has support radius \(\sqrt2/32+1/32<1/8\) and is smooth; use this exact choice here. Through total derivative order \(554\) its derivatives are bounded by those of the polynomial product, namely \((16/I_N)^2 2^{2N}(64N)^k\) for order \(k\), by coefficient expansion and normalized convolution. The support of \(\chi\) is within radius \(9/8\).

Fix a smooth radial normalized baseline \(f_*(u)\) with unnormalized plateau value one through radius \(5/4\), smooth exponential taper between radii \(5/4\) and \(3/2\), and zero thereafter (take the same explicit \(\theta(t)=e^{-1/t}\) transition ratio as the frozen illustration but with these radii). Then its actual density on the support of \(\chi\) is \(\ge4/(9\pi)>1/8\). Its covariance is \(\mu I\), with
\[
 625/2304\le\mu\le9/8.
\]
The lower uses only the radius-\(5/4\) uniform plateau and upper bound \(\pi(3/2)^2\) on its normalizer; the upper is half the squared maximum radius by radiality.

For \(m\ge1\) let \(A_m=\sum_a |\widetilde f_{m,a}|\,2^{\max(a,0)}\) for the finite Laurent expansion \(\widetilde f_m(s)=\sum_a \widetilde f_{m,a}s^a\); this exact coefficient norm bounds its sup on \([1,2]\). It is a case-defined finite expression in the symbolic generator and (2), not an observed optical value or post-hoc fitted quantity. Using the just-fixed polynomial mollifier, a bound for the high term is
\[
 B_m=A_m(16/I_N)^2\,2^{2N+m+1}(64N)^{2m+2}
   \ \ge\ \|\widetilde f_m\|_\infty
       \|(-\Delta_u)^mT\chi\|_\infty .
\]
All constants are finite; \(2m+2\le554\). Choose a single analytic spatial scale by the deterministic expression
\[
 R=1+\max\left(1,\max_{1\le m\le J}(2^mB_m)^{1/(2m)}\right)
\tag{5}
\]
(with the inner maximum zero if empty). There is no parameter search, numerical evaluation or prior claim that this is a modest size. This ensures \(\sum_{m=1}^J R^{-2m}B_m\le\sum_{m\ge1}2^{-m}=1\).

Let \(\chi_R(x)=R^{-2}\chi(x/R)\), \(f_{*,R}(x)=R^{-2}f_*(x/R)\), and
\[
 \beta=\frac1{16(8\cdot13308+1)},\qquad \epsilon_R=\beta R^2,
 \quad
 f_{s,R}^{\pm}(x)=f_{*,R}(x)
       \ \pm\epsilon_R\sum_{m=0}^{J}
              \widetilde f_m(s)(-\Delta_x)^m T\chi_R(x).
\tag{6}
\]
These are **actual** smooth compact conditional profiles on the newly specified known radius bound \((3/2)R\); each has true per-color unit mass and zero centroid. In coordinates \(u=x/R\), the signed term is \(R^{-2}\beta\sum_m R^{-2m}\widetilde f_m(s)(-\Delta_u)^mT\chi(u)\). By (4), \(\|T\chi\|_\infty<8\), and (5), its absolute value is at most \(R^{-2}/16\). The baseline on its support is \(>R^{-2}/8\). Thus nonnegativity is certified for both worlds, independently of the possibly huge coefficients of all terms \(m\ge1\).

Their actual optical Fourier difference is \(2\epsilon_R\widehat{T\chi_R}(k)\int_1^2H_\rho(s|k|)\widetilde F(s,|k|^2)\,ds=0\) by (3). No optical scaling is assumed: only the common bump factor and spatial source size change; the known pupil, pitch, spectrum and physical cutoff coordinates stay fixed. Hence their complete actual raw square HIT and pooled MISS probabilities are exactly equal at all poses.

## 4. Explicit size-normalized shear contrast, and its strict limitation

Only the \(m=0\) spatial term affects the true selected second moment, and \(\int xx^\top T\chi_R dx=2\operatorname{diag}(1,-1)\) independently of \(R\). Thus with the selected normalization \(\tau=4s^3/15\) and (3),
\[
 \Sigma_\pm=R^2\left[\mu I\ \pm d\,\operatorname{diag}(1,-1)\right],
 \qquad d=2\beta(4/15)243=(648/5)\beta .
\]
Both are positive definite (in particular \(d<1/8<\mu\)). Their normalized determinant-one stretches admit the same-world intrinsic-isotropic interpretation, with compact intrinsic radius bound \(2R\), since the anisotropy is small and \(\mu\) has the positive fixed floor above. For the aligned signed reduced-shear component \(g_1=(\Sigma_{11}-\Sigma_{22})/(\operatorname{tr}\Sigma+2\sqrt{\det\Sigma})\),
\[
 |g_1^+-g_1^-|
   =\frac{2d}{\mu+\sqrt{\mu^2-d^2}}
   \ge d/\mu\ge (576/5)\beta
   =\frac{576}{80(8\cdot13308+1)}>1/15000.
\]
The contrast bound is on the dimensionless physical selected shear parameter, not an arbitrarily large raw second moment obtained by scaling. It is independent of the high-order spatial derivative costs when the new support size (5) is permitted.

This proves one principled alternative in a broadened **known compact support** prior: a non-tiny explicit relative contrast can be achieved by paying source size to suppress high derivative terms, while the exact same known optical observation law remains aliased. \(R\) in (5) might be extremely large and is not evaluated. This does **not** improve the already frozen positive pair, does not give the displayed contrast within its original small disk or a fixed astronomical small-size interval, and is not a real observation or instrument advantage. In particular the fixed-support obstruction (1) still leaves open the substantive question of whether a low-degree physical annihilator or genuinely coupled positive-envelope argument can retain useful contrast at the original fixed support and pitch. No numerical work, rate, photon budget or optimization is asserted.
