**Archive status 2026-12-24: independent mathematics and physical-scope review PASS within the stated model.** Historical candidate wording retained. No real-instrument validation or evaluated practical exposure.

# A prescribed positive amplitude and symbolic normalized covariance gap for ordinary clear Airy

**Analytic certificate candidate, independent mathematical/physical scope review requested.** This is one explicit positivity-envelope choice within the already accepted known-efficiency compact Airy adjoint construction, not a new optical experiment, simulated observation or tuned historical witness. It replaces “sufficiently small ε” by a concrete symbolic dose-independent amplitude for one fixed smooth compact benchmark, and yields a strictly positive lower bound on a dimensionless selected covariance contrast. No numerical value is evaluated and no practical instrument tolerance is asserted.

## 1. Exact known model and selected target

Use the accepted clear-Airy efficiency classifier and positive spin counterpair \`optics_airy_continuum_efficiency_incident_detected_exact_classification_20261223.md\` (dual math and physical PASS). Known cutoff \(\kappa\in[1,2]\), uniform true incident q=1 on this interval, known \(\eta(\kappa)=1/\kappa\in[1/2,1]\), known displacement d=0. Fixed normalized clear circular Airy pupil at each color and registered square. One actual ordinary HIT or true pooled MISS per admitted incident, no spectral labels. Desired true incident weight τ=1. Broad independently varying compact positive conditional spatial densities, known common compact spatial support radius R>0 in chosen optical spatial units. The proven effective a=τ/η=κ is outside \(\operatorname{span}(1,\kappa^{-1})\). Exact counterpair uses the following real spectral adjoint coefficients for a compact interior b:
\[
A_0=(\kappa^3b)''-(2\kappa^2b)'=2\kappa b+4\kappa^2b'+\kappa^3b'',\qquad
B_0=-(\kappa b)''+(3b)'=b'-\kappa b'' .
\tag{1}
\]
The already established actual clear OTF weak null is \(\int H_\kappa(r)[A_0(\kappa)+r^2B_0(\kappa)]d\kappa=0\) for every actual real Fourier radius r≥0. Multiplying by a common compact spatial spin derivative factor, and dividing conditional perturbation by known qη=1/κ, yields exact equality of full optical fields and actual HIT/MISS laws for any amplitude making actual source probabilities positive. This antecedent is not reproved numerically.

## 2. Prescribed compact baseline, spectral bump and known positivity amplitude

Choose one smooth radial flat-top function \(\phi_*\) on \(\mathbb R^2\), 0≤φ_*≤1, supported in the unit disk and identically one on radius1/2. Set
\[
p_R(x)=\frac{\phi_*(x/R)}{R^2\int\phi_*}.
\]
This is a unit nonnegative even radial smooth compact density, centered, with covariance \(\Sigma_0=\sigma_R^2 I\), trace \(T_R=\operatorname{tr}\Sigma_0>0\) and \(T_R\le R^2\). It has reserve \(p_R(x)\ge1/(\pi R^2)\) on \(|x|\le R/2\) because denominator ≤πR². Smooth cutoff existence standard, no derivative of p_R enters construction. Use smooth nonnegative unit radial bump \(\chi_0\) supported in unit disk, set \(r_s=R/4,\ \chi(x)=r_s^{-2}\chi_0(x/r_s)\), so all needed derivatives supported inside positivity reserve. Nonnegative b is smooth compact inside [1,2] and normalized \(\int b=1\). Define fixed spatial spin \(T=\partial_1^2-\partial_2^2\).

Let \(d_j\) be known upper bounds for \(\|b^{(j)}\|_\infty\), j=0,1,2, and C2,C4 known upper bounds for \(\|T\chi_0\|_\infty,\|(-\Delta_x)T\chi_0\|_\infty\) respectively. Below §4 supplies entirely symbolic finite values for explicit smooth bumps; using actual certified bounds of any fixed allowed bumps would also work. Set
\[
A_* =4d_0+16d_1+8d_2,\qquad B_*=d_1+2d_2 ,
\]
\[
J_R=2\big[A_* C_2 r_s^{-4}+B_* C_4 r_s^{-6}\big],\qquad
\epsilon_R=\frac{1}{2\pi R^2 J_R}.
\tag{2}
\]
All positive finite, no unspecified small-ε choice. Indeed κ≤2 in (1) gives ||A0||∞≤A_*, ||B0||∞≤B_*, and conditional reciprocal qη=κ≤2. Spatial derivatives scale from χ0 by r_s^-4 for order2 and r_s^-6 for order4; hence actual signed conditional perturbation
\[
\psi_\kappa(x)=\kappa\big[A_0(\kappa)T\chi(x)+B_0(\kappa)(-\Delta_x)T\chi(x)\big]
\]
has absolute value ≤J_R uniformly κ,x. With actual pair
\[
\mu_\kappa^\pm(x)=p_R(x)\pm\epsilon_R\psi_\kappa(x)
\tag{3}
\]
the positivity reserve disk has density ≥1/(2πR²) in both worlds: on perturbation support use p_R floor minus εJ, elsewhere in disk unchanged, and outside disk baseline unchanged (nonnegative). All conditional masses exactly unit, all centers unchanged at 0 by compact derivative integration by parts. Supports fixed within radius R. Genuine smooth conditional probability density pair, known identical q, η,d and exact full ordinary raw law equality by antecedent. No claim about a narrower intrinsic-size prior that would exclude such post-shear source pair. Optional true shear interpretation requires target-specific aggregate intrinsic isotropy and separate allowed pullback support/tensor reserve; here prove covariance directly.

## 3. One explicit trace-normalized covariance contrast lower bound

Real incident target τ=1 is normalized q=1. Let \(I_b=\int_1^2\kappa^2 b(\kappa)d\kappa\ge1\). By compact spectral integration by parts against a=κ, \(\int \kappa A_0(\kappa)d\kappa=\int b L_0\kappa=2I_b\), with \(L_0=\kappa^3 D_\kappa^2+2\kappa^2D_\kappa\) as in accepted proof. Spatial Tχ raw second tensor is \(2\operatorname{diag}(1,-1)\), order-four term has zero moments through degree2. Therefore the genuine true incident central covariance tensors (centers 0) are exactly
\[
\Sigma_\pm=\Sigma_0\pm 4\epsilon_R I_b\,\operatorname{diag}(1,-1).
\]
Trace unchanged equal T_R. Both positive definite since conditional actual positive reserve on fixed disk yields positive variance in every direction for aggregate (e.g. integrate disk with uniform positive floor); normalization T_R>0. Define dimensionless spin-2 covariance contrast \(e_1(\Sigma)=(\Sigma_{11}-\Sigma_{22})/\operatorname{tr}\Sigma\). The positive same-law pair therefore has
\[
|e_1(\Sigma_+)-e_1(\Sigma_-)|=\frac{16\epsilon_R I_b}{T_R}
\ \ge\ \frac{16\epsilon_R}{R^2}
=\boxed{\frac{8}{\pi R^4 J_R}}
=\boxed{\frac{4}{\pi[\,4^4 A_* C_2+4^6 B_* C_4/R^2\,]}}>0 .
\tag{4}
\]
This is one transparent symbolic **lower bound on the actually constructed pair's normalized covariance difference**: not merely a coefficient per unknown ε. Positivity amplitude in (2) prescribed by fixed reserve. Units/geometry fixed as above; dimensionless trace ratio. No finite-photon distinguisher can separate the exact same-law worlds; this deterministic bound is not a claim of practical physical gap or shear risk in narrower source priors. It is deliberately conservative; do not attach a numerical size unless all constants and R are fixed/evaluated and independently certified. This construction works within any selected R>0 broad compact support model admitting baseline above; additional strict derivative bounds or fixed intrinsic radius below this class need separate check.

## 4. Fully symbolic derivative bounds for one concrete choice of smooth bumps

To avoid any hidden derivative search, specify positive analytic-envelope constants with elementary bounds. Let
\[
\varphi(u)=\begin{cases}e^{-1/u},&u>0\\0,&u\le0.\end{cases}
\]
This is C∞ across 0 (all finite derivatives polynomial in u^-1 times e^-1/u flat at 0). On 0<u≤1 define \(M_k=(k/e)^k\) for integer k≥1, since sup u^-k e^-1/u over this range equals M_k by y=1/u≥1 maximizing y^k e^-y. Use the following upper constants for derivatives:
\[
H_0=1,\quad H_1=M_2,\quad H_2=M_4+2M_3,\quad
H_3=M_6+6M_5+6M_4,\quad H_4=M_8+12M_7+36M_6+24M_5 .
\]
Indeed \(\varphi'=\varphi u^{-2}\), \(\varphi''=\varphi(u^{-4}-2u^{-3})\), \(\varphi'''=\varphi(u^{-6}-6u^{-5}+6u^{-4})\), \(\varphi''''=\varphi(u^{-8}-12u^{-7}+36u^{-6}-24u^{-5})\). Triangle gives \(|\varphi^{(j)}|\le H_j\) for j≤4 on [0,1] (flat at zero).

Let \(b_{\rm base}(t)=\varphi(1-t^2)/Z_b\) on all real t (zero outside [-1,1]), \(Z_b=\int\varphi(1-t^2)dt\ge e^{-4/3}\) by central interval[-1/2,1/2] of length1. Define \(b(\kappa)=4b_{\rm base}(4(\kappa-3/2))\), unit smooth bump strictly supported [5/4,7/4]⊂(1,2). Chain u=1−t² gives
\[
d_0=4 e^{4/3}H_0,\quad
d_1=4^2 e^{4/3} (2H_1),\quad
d_2=4^3 e^{4/3}(4H_2+2H_1)
\tag{5}
\]
as valid explicit upper bounds for ||b^(j)||∞. Spectral normalization means I_b≥1 (even ≥25/16, unused).

For unit radial bump choose \(\chi_0(x)=\varphi(1-|x|^2)/Z_\chi\), \(Z_\chi\ge(\pi/4)e^{-4/3}\) by disk radius1/2. With \(\mathcal P(x)=x_1^2-x_2^2\), u=1−|x|², direct differentiation gives \(T\varphi(u)=4\mathcal P(x)\varphi''(u)\) because the −2φ' terms cancel. Since Δ𝒫=0, ∇𝒫·∇u=−4𝒫, Δu=−4, |∇u|²=4|x|², product rule yields
\[
\Delta_x T\varphi(u)
=16\mathcal P(x)|x|^2\varphi''''(u)-48\mathcal P(x)\varphi'''(u).
\]
On unit disk |𝒫|,|x|≤1; outside derivatives zero smoothly. Therefore valid explicit upper bounds are
\[
C_2=\frac{16 e^{4/3}}{\pi}H_2,\qquad
C_4=\frac{4e^{4/3}}{\pi}(16H_4+48H_3).
\tag{6}
\]
Equations (5),(6),(2),(4) give completely symbolic finite positive normalized-gap certificate in terms of prescribed support R and universal constants, without derivative norm estimation or numerical optical calculation. The flat-top baseline exact normalization not needed beyond reserve floor and trace bound already proved. This intentionally does not optimize derivative costs or attempt a practical target.

**Scope.** New symbolic positivity-amplitude certificate only within exact accepted known chromatic efficiency clear-Airy incident counterpair. Known real operator and broad positive compact source priors fixed; true full law equality using exact spectral adjoint, all source units/centers and full true incidence. No new data, finite-noisy score, hardware/real observation conclusion, practical tolerance or numerical run. Independent review requested for derivative constants, positivity margin, covariance normalization and whether wording appropriately separates symbolically certified positive contrast from uncomputed numerical magnitude.
