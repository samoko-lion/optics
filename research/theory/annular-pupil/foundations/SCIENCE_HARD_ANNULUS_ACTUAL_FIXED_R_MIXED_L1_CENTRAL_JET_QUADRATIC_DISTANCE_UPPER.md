# Constructive fixed-radius actual mixed-norm raw quadratic distance upper from coupled central Taylor rows

**Archive v130 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**New exact dual approximation bounds for any fixed compact spatial radius, not a proof of target membership.** The actual real annular central Fourier kernels generate explicit joint spectral/spatial polynomial rows in the true mixed-\(L^1\) observation span. For any chosen finite odd spectral polynomial (including the exact cubic raw-spin/trace correction), plus arbitrary color-independent radial polynomials from the same span, their residual against a true selected raw quadratic target gives a constructive upper bound on the exact mixed-norm distance. Optimal color-only centering converts this to an integrated spatial oscillation bound. It applies at any fixed known R without assuming a small source, while retaining all higher spatial leakage. The accepted small-R triangle bound is one consequence, not a closure-to-zero argument at fixed R. No numerical optimization, full-law alias, noisy confidence, computation or hardware.

## 1. Actual span and non-virtual Fourier rows

Use exactly the fixed known exceptional geometry \(\rho=\sqrt2-1,\ c=1/\rho,\ \ell=(1-\rho)/2,\ u=(1+\rho)/2\); selected windows \(B_1=[1,c],B_2=[c^2,c^3]\), \(U=B_1\cup B_2,\ S=c^3\). Known positive continuous incident q on the fixed bracket \([1,S]\), \(\nu=q(s)ds\) on U, \(Q_U=\nu(U)>0\) and actual true prewindow masses \(m_i=\nu(B_i)>0\). Fixed calibrated unit gain, zero chromatic phase, actual registered centered square, nonempty open real 2D pose patch D. Common compact spatial disk \(K_R\) of any fixed \(R>0\) in the normalized spatial unit; arbitrary measurable conditional unit probabilities. No centroid, finite endpoint derivatives, or spectral morphology prior. The actual full recording has T union HIT, complement O, true MISS.

Use the independently math-reviewed mixed-target dual construction:
\[
\mathcal B=L^1(U,\nu;C(K_R;\mathbb R)),\quad
\|F\|_{\mathcal B}=\int_U\sup_{x\in K_R}|F(s,x)|\,d\nu(s),\quad
\mathcal V=\overline{\mathcal C+\mathrm{span}_{\mathbb R}\{\mathcal K_p:p\in D\}}^{\mathcal B},
\]
where \(\mathcal C=\{\alpha(s)1(x):\alpha\in L^1(\nu)\}\) and \(\mathcal K_p\) is the one actual monochromatic square capture probability. Its prior exact dual theorem proves raw scalar target contrast sup over actual equal-law broad unit probability pairs equals \(2\operatorname{dist}_{\mathcal B}(F,\mathcal V)\). This note constructs actual elements of \(\mathcal V\) and norm bounds independent of any numerical distance solution.

By that same actual exact patch/Fourier equivalence, the real and imaginary parts of the **full physical pre-square Fourier test**
\[
\mathcal T_t(s,x;\phi)=H_\rho(st)e^{-it e_\phi\cdot x},\qquad t\ge0,\ e_\phi=(\cos\phi,\sin\phi)
\tag{1}
\]
belong to \(\mathcal V\). Indeed every mixed-norm annihilator is a bounded signed spatial conditional kernel annihilating color mass and the actual raw square field on the open patch; by compact optical bandwidth it annihilates the raw square field globally, and then (1) by dividing the known square factor at nonzero ordinates and continuity across its zeros. Hahn–Banach separation yields membership in the closed actual span. Conversely (1) nonzero frequencies determine the actual raw mean after the fixed square. Equivalently use the previous verified actual Fourier-span equality. This is exact dual row membership, not a claim one can estimate a virtual Fourier ordinate from finitely many raw counts with no noise cost.

For sufficiently small **positive real t** (e.g. \(t<\min(\rho,\ell)/S\)), both clear-circle branches active and cross exactly saturated at all admitted colors. Thus the true full OTF itself is
\[
H_\rho(st)=1+\sum_{N\ge0}\widetilde b_N (st)^{2N+1},
\quad \widetilde b_N=b_N/Z,\quad Z=1-\rho^2,
\quad b_N=p_N(1+\rho^{1-2N}),
\]
\[
p_N=-\frac4\pi\frac{(-1)^N\binom{1/2}{N}}{2N+1}\ne0 .
\tag{2}
\]
This uses only real physically active central frequencies. Its one-sided analytic expansion extends on a common small complex disk in t for compact U. The coefficients are uniformly convergent in s there. The constant term is exactly one because cross saturation \(-2\rho^2\) adjusts the two clear constants. No extrapolation of an inactive physical branch is used to create the row family. Ratios \(\widetilde b_{N-j}/\widetilde b_N=b_{N-j}/b_N\) are the previously verified same-source coefficients.

## 2. Actual angular quadratic jet rows inside the closed span

Use the complexification of the real \(\mathcal V\) only for the following algebraic angular integrals; take real and imaginary parts at the end. For fixed t the angular integral \((2\pi)^{-1}\int_0^{2\pi} e^{-im\phi}\mathcal T_t(s,x;\phi)\,d\phi\) belongs to that complexified span: uniformly continuous bounded functions of \(\phi,s,x\) on the compact product allow convergence of angular Riemann sums in the mixed norm. In particular no extra measured angular channels assumed.

Let \(v=|x|^2,\ Z_-=x_1-i x_2\). The m=2 angular Fourier factor and m=0 radial factor minus constant have exact Taylor forms
\[
B_2(t,x)=Z_-^2\sum_{j\ge0}a_{2,j} t^{2+2j}v^j,\qquad
B_0(t,x)-1=v\sum_{j\ge0}a_{0,j}t^{2+2j}v^j,
\]
\[
a_{2,j}=\frac{(-1)^{j+1}}{2^{2j+2}j!(j+2)!},\qquad
a_{0,j}=\frac{(-1)^{j+1}}{2^{2j+2}((j+1)!)^2}.
\tag{3}
\]
These follow by expanding \(\exp[-it(e^{i\phi}Z_-+e^{-i\phi}Z_+)/2]\) and selecting rotation weights2 and0. For m=2, degree \(2+2j\) term has binomial \(\binom{2+2j}{j}\) and \(Z_-^{j+2}Z_+^j=Z_-^2 v^j\); for m=0 the degree \(2+2j\) term has \(\binom{2+2j}{j+1}\) and \(v^{j+1}\). Thus \(a_{2,0}=-1/8,\ a_{0,0}=-1/4\). The product \(H_\rho(st)(B_0-1)\) belongs to the span because its subtracted term \(H_\rho(st)1(x)\) is a color-only row, not an extra optical measurement. For m=2 no subtraction needed. Define real quadratic modes
\[
\psi_0=v,\qquad\psi_c=x_1^2-x_2^2,\qquad\psi_s=2x_1x_2 .
\]
Use coefficients \(a_{0,j}\) for mode \(\psi_0\) and \(a_{2,j}\) for either spin mode \(\psi_c,\psi_s\) (real/negative imaginary components of \(Z_-^2\)).

For each real mode the one-sided actual t>0 product in (1)–(3) is the uniformly convergent Taylor series of its analytic central extension. **Every coefficient is in \(\mathcal V\)**: obtain each inductively as uniform limit on U×K_R of \(t^{-n}\) times row minus its preceding finite coefficient terms as \(t\downarrow0\), using closure and already obtained coefficients. One-sided t is sufficient; no measured negative analytic branch, and the limit is exact norm closure, not a stable finite-difference estimate.

Even coefficients give each unweighted row \(\psi_a(x)v^j\in\mathcal V\) (a=0,c,s; j≥0) because the odd OTF terms cannot contribute to even t degree and each \(a_{a,j}\) nonzero. Odd coefficient of \(t^{2N+3}\), divided by its nonzero \(\widetilde b_N a_{a,0}\), gives the explicit coupled row
\[
W_{a,N}(s,x)=\psi_a(x)\left[
s^{2N+1}+\sum_{j=1}^N
  c_{a,N,j}s^{2(N-j)+1}v^j
\right]\in\mathcal V,\qquad
c_{a,N,j}=\frac{b_{N-j}}{b_N}\frac{a_{a,j}}{a_{a,0}} .
\tag{4}
\]
N=0 is \(s\psi_a\). For either spin mode \(a_{2,j}/a_{2,0}=(-1)^j2^{1-2j}/[j!(j+2)!]\), for trace \(a_{0,j}/a_{0,0}=(-1)^j/[4^j((j+1)!)^2]\). All signs and known coefficients retained.

For instance \(b_0/b_1=-6\rho\), giving the following actual cubic color **coupled** quadratic rows (not \(s^3\psi_a\) alone):
\[
W_{c,1}=\psi_c(s^3+\tfrac{\rho}{2}s v),\quad
W_{s,1}=\psi_s(s^3+\tfrac{\rho}{2}s v),\quad
W_{0,1}=\psi_0(s^3+\tfrac{3\rho}{8}s v).
\tag{5}
\]
They encode exactly the same raw spin and trace mixed moments as the accepted actual same-source hierarchy, now as explicit closed-span test functions. These finite rows are all true jointly s,x polynomials derived from the physical OTF, not independently specified prefix functions.

## 3. Constructive fixed-R bounds by finite polynomials and optimal color residual centering

For any mode \(a\in\{0,c,s\}\) and any finite real odd-through-constant spectral polynomial \(L_a(s)=\alpha_a+\sum_{N=0}^{J_a}\beta_{a,N}s^{2N+1}\), define its actual coupled spectral/radial polynomial
\[
\mathcal L_a(s,v)=L_a(s)+
\sum_{N=1}^{J_a}\beta_{a,N}\sum_{j=1}^N c_{a,N,j}s^{2(N-j)+1}v^j .
\tag{6}
\]
Let \(P_a(v)\) be any finite real polynomial independent of color; adding this is allowed by the unweighted even rows. Then \(\psi_a(x)[\mathcal L_a(s,v)+P_a(v)]\) belongs to \(\mathcal V\) by finite combinations of (4) and the even unweighted rows. Define \(D_a(s,v)=1_{B_i}(s)-\mathcal L_a(s,v)-P_a(v)\). The target true normalized raw single-mode row is \(F_{i,a}(s,x)=1_{B_i}(s)\psi_a(x)/m_i\). Subtracting the above approximant scaled by \(m_i^{-1}\) leaves actual residual \(\psi_a D_a/m_i\).

We can additionally subtract a color-only function, chosen to center the spatial residual at each s. For any real residual polynomial \(r(s,x)\) continuous in x and measurable in s with compact supports and integrable sup, define
\(\alpha_*(s)=(\max_{x\in K_R}r(s,x)+\min_{x\in K_R}r(s,x))/2\).
The extrema are measurable by evaluation at a countable dense subset; \(\alpha_*\in L^1(\nu)\) since residual bounded here. For that residual its infimum over color-only subtraction of the mixed norm is exactly \(\frac12\int_U \operatorname{osc}_{x\in K_R} r(s,x)d\nu(s)\), attained by \(\alpha_*\), from ordinary minimax constant approximation on each compact spatial fiber. This does not change optical observations or conditional masses; it is legitimate because \(\mathcal C\subset\mathcal V\). Thus for the trace mode,
\[
\boxed{
\operatorname{dist}_{\mathcal B}(F_{i,0},\mathcal V)
\le \frac1{2m_i}\int_U
\left[\max_{0\le v\le R^2}vD_0(s,v)-\min_{0\le v\le R^2}vD_0(s,v)\right]d\nu(s).
}
\tag{7}
\]
For each real spin coordinate the spatial angle can realize either sign at every radius, so midpoint zero and
\[
\boxed{
\operatorname{dist}_{\mathcal B}(F_{i,a},\mathcal V)
\le \frac1{m_i}\int_U\max_{0\le v\le R^2} v|D_a(s,v)|\,d\nu(s),
\quad a=c,s .
}
\tag{8}
\]
These are valid for **any fixed positive R**, with arbitrary finite real coefficient choices. They preserve cancellations in s,v in the actual residual, unlike a termwise triangle bound. They can be intersected with the elementary color-midpoint bound \(R^2/2\) for the selected raw trace distance and \(R^2\) for a selected spin-coordinate distance. Scalar true raw ambiguous contrast is at most twice the displayed distances' upper bounds by the prior identity. No norm optimization computed.

For a general real symmetric two-dimensional quadratic test \(x^\top A x\), write \(h_0=\tfrac12(A_{11}+A_{22}), h_c=\tfrac12(A_{11}-A_{22}), h_s=A_{12}\), so \(x^\top Ax=h_0\psi_0+h_c\psi_c+h_s\psi_s\). Construct the three mode approximants with any independent allowed \(L_a,P_a\), and combine them with these real coefficients. At radius v the residual is
\(v[h_0D_0+h_cD_c\cos2\phi+h_sD_s\sin2\phi]\).
Define
\[
M_A(s)=\max_{v\in[0,R^2]}
v\left(h_0D_0(s,v)+\sqrt{(h_cD_c(s,v))^2+(h_sD_s(s,v))^2}\right),
\]
\[
m_A(s)=\min_{v\in[0,R^2]}
v\left(h_0D_0(s,v)-\sqrt{(h_cD_c(s,v))^2+(h_sD_s(s,v))^2}\right).
\]
This maximizes/minimizes the angle exactly at each radius (v=0 gives zero). The full raw quadratic group test \(F_{i,A}=1_{B_i}x^\top Ax/m_i\) therefore obeys
\[
\boxed{
\operatorname{dist}_{\mathcal B}(F_{i,A},\mathcal V)\le
  \frac1{2m_i}\int_U[M_A(s)-m_A(s)]\,d\nu(s).
}
\tag{9}
\]
This includes any real linear combination of trace and the two raw spin coordinates, not just one angular component. All choices are physical closed-span rows and color-only normalization test. A feasible polynomial bank gives an exact deterministic upper on the dual distance, not exact distance unless separately proved. In particular taking finite coefficient infima on RHS is allowed, but no optimizer or equality with full \(\operatorname{dist}\) asserted.

## 4. Explicit fixed-radius affine choice and cubic improvement opportunity

For a nontrivial simple fixed-R choice with no higher-spatial leakage, one may use an affine \(L(s)\) in the previous formulas. Let second band's width \(w=c^3-c^2=c^2(c-1)\) and intervening spectral gap \(\Delta=c^2-c=c(c-1)\). Put
\[
B=(w+\Delta)^{-1},\qquad
E=\frac{w}{2(w+\Delta)}=\frac{c}{2(c+1)}<\frac12,\qquad
L_1(s)=1-E-B(s-c),\quad L_2(s)=1-L_1(s).
\tag{10}
\]
Check \(L_1(c)=1-E,\ L_1(c^2)=E,\ L_1(c^3)=-E\). At s=1, it is \(1-E+B(c-1)\le1+E\) because \(B(c-1)=1/[c(c+1)]\le c/(c+1)=2E\). Between endpoints linearity gives \(\sup_U|1_{B_i}-L_i|\le E\). With only \(N=0\) plus constant, (6) has zero leakage. Set \(P=0\) in (7),(8):
\[
\operatorname{dist}(F_{i,c},\mathcal V),\operatorname{dist}(F_{i,s},\mathcal V)
\le \frac{R^2}{m_i}\int_Uq|1_{B_i}-L_i|\,ds
\le \frac{Q_UER^2}{m_i},
\]
\[
\operatorname{dist}(F_{i,0},\mathcal V)
\le \frac{R^2}{2m_i}\int_Uq|1_{B_i}-L_i|\,ds
\le\frac{Q_UER^2}{2m_i}.
\tag{11}
\]
These are constructive actual fixed-R bounds, useful to compare to elementary \(R^2\) spin and \(R^2/2\) trace distance caps depending on known group mass. Taking the q-weighted best affine residual could improve the crude uniform E estimate; no universal strict improvement claimed for very small m_i.

For a general A with the same affine L_i chosen for each component and P=0, residual \((1_{B_i}-L_i)x^\top A x\) yields by color midpoint the analogous upper
\[
\operatorname{dist}(F_{i,A},\mathcal V)\le
\frac{R^2}{2m_i}\big[\max\{0,\lambda_{\max}(A)\}
-\min\{0,\lambda_{\min}(A)\}\big]\int_Uq|1_{B_i}-L_i|\,ds .
\tag{12}
\]
This exactly uses the compact disk extrema of a real symmetric quadratic form. If adding a cubic term \(\gamma s^3\) to L, the exact leakage in (6) is \(\gamma(\rho/2)s v\) for spin or \(\gamma(3\rho/8)s v\) for trace, by (5). Formula (7)/(8)/(9) evaluates it with its true sign across both bands and the compact spatial radius, and arbitrary global radial polynomial P can be chosen to reduce color-common higher terms. This is a rigorous finite-row search space at any R, not a claim that cubic is always better than affine or that an optimal bank reaches zero.

## 5. Why neither finite jets nor the previous polynomial approximation establishes membership at fixed positive R

If one crudely triangle-bounds (6) and uses the previously verified coefficient bank \(L_J=(s/S)T_JH_J\), residual sup spectral error decays exponentially in J but the bounded leakage contribution involves \((R/S)^2\sum_N|\beta_N|S^{2N+1}\), with coefficient norm upper \(2\,6^J\). Balancing terms yields the accepted small-R power and is meaningful while the radius shrinks. At **fixed positive R**, that upper bound is not a vanishing sequence as J→∞. Even a spectral polynomial sequence converging to \(1_{B_i}\) uniformly on U (hence leading residual at v=0 tending zero) does not certify vanishing of the jointly constrained spatial radial residual on all \(v\in[0,R^2]\). Only the true coupled functions \(\mathcal L_a(s,v)\) in (6) lie in the span when multiplied by their quadratic angle; the uncoupled test \(L_a(s)\psi_a(x)\) with arbitrary higher-degree L does not follow. Formula (9) permits cancellations, so we do **not** prove all such polynomial sequences fail or any positive distance lower from coefficient growth estimates. Nor impose imaginary Fourier observations or guess independent branch values.

There is a separate simple exact finite-jet limitation: any finite linear combination of these central Taylor rows is polynomial in s for each fixed x, up to arbitrary color-only term independent of x. If that finite expression exactly equaled \(1_{B_i}(s)\psi(x)/m_i\) for a nonzero homogeneous quadratic ψ in the mixed norm, subtracting its value at x=0 from its value at a fixed x with ψ(x)≠0 removes the color-only term. This would make a single real polynomial in s equal a nonzero constant on one positive-length band and zero on the other, ν-a.e.; since q positive continuous both intervals have positive interior and polynomial identity makes this impossible. This proves no **finite exact central polynomial-row expression** of the indicator quadratic test, not exclusion from the full optical kernel span or its mixed-norm closure. Indeed infinite polynomial limits can approximate disconnected-set indicators; the unresolved condition is simultaneous radial leakage control in this actual coupled span (or a different true-kernel sequence), not just approximation on s alone.

**Conclusion and scope.** Equations (7)–(12) are constructive fixed-radius upper bounds on the true mixed-norm raw quadratic distance, based on actual central OTF coefficient limits and color normalization tests. They are valid for the broad compact unit conditional probability class, not a statement of covariance equality without the requisite additional mean/trace bounds. No nontrivial exact closure membership or strict positive distance proved. The finite-row formulas preserve all same-source color/spatial coupling and can be used in genuine future analytic approximations; no finite noisy observations of these coefficient rows promised. Independent audit requested for closed-span one-sided Taylor limits, angular coefficient signs/ratios, normalized oscillation and general quadratic extrema, affine fixed-gap constants and the precise finite-versus-closed-span barrier. No numerical or optical execution.
