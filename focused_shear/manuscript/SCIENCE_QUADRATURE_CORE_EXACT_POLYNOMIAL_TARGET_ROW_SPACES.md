> Independent mathematical and physical static PASS: fixed known quadrature-core and polynomial target weights only. Conditional/aggregate center assumptions explicit, no generic nonpolynomial/pupil prior transfer.

# Exact polynomial color-weighted first/second moment row spaces in the known quadrature-core model

**Author-only analytical candidate, independent review required.** This is a direct extension of the audited cubic exact geometric threshold. It classifies polynomial weights in the stated broad source model; it is not an arbitrary radial pupil, arbitrary spectral prior, finite-dose statement, or instrument claim. No new numerical optics, code or parameter run.

## 1. Model and exact statement

Fix known single pupil \(D_1+i\beta D_\rho,\ \beta>0,\ 0<\rho<1\), with known normalized OTF
\[
 H(r,s)=\{H_c(rs)+cH_c(rs/\rho)\}/Z,\quad
 c=\beta^2\rho^2,\quad Z=1+c,
\]
where \(H_c\) is the actual normalized clear-disk OTF with cutoff one and \(s\in[L,U]\), \(0<L<U\), has known normalized positive continuous incident density \(q\) through the closed band. No chromatic shift. The conjugate mixed pupil overlaps cancel exactly in this single calibrated normalized intensity transfer; the two clear terms are not two separately observed channels. Unit incidence is at the declared normalized optical plane; an optional fixed known positive entrance gain merely scales HIT and changes its true complement. The observation is the complete ordinary registered square HIT/MISS law on a nonempty open two-dimensional pose patch.

Conditional sky distributions \(u_s\) are unit nonnegative probabilities, measurable in \(s\), common compact support in spatial coordinates. For the necessity direction require that the admitted source class contains the positive smooth compact radial baseline and small independently color-varying smooth compact spatial perturbations constructed below, with uniform strict density reserve on their signed support and the needed support slack. At touching require the reserve through both spectral endpoints (no endpoint atom). This is the broad conditional source model, not a tied spatial template or a finite spectral polynomial-degree source model. The polynomial here describes the **target weight**, not the conditional morphology.

For a real polynomial \(a(s)\) define its incident-weighted raw moment rows
\[
 M_j(a)=\int_L^U q(s)a(s)\int x^{\otimes j}\, u_s(dx)ds,\qquad j=1,2.
\]
The zeroth moment \(\int q a\) is known for every weight from per-color unit mass. If a target requires normalization use \(M_j(a)/\int q a\) for known nonzero mass; physically nonnegative selected weights with positive mass are the usual covariance targets.

**Claim (raw second tensors).** Exactly the following polynomial weights define identifiable full raw second tensors:
\[
 \begin{cases}
 V_{\rm sep}=\operatorname{span}\{1,s,s^3\},& \rho U<L,\\
 V_{\rm shared}=\operatorname{span}\{1,s\},& \rho U\ge L.
 \end{cases}
\tag{1}
\]
Necessity below uses centered per-color spin pairs, so still holds if every conditional center is fixed zero, as long as independently variable centered nonradial spatial profiles and the stated reserve are admitted.

For raw first vectors, the same row spaces hold if conditional centroids may vary independently subject only to a known zero **unweighted incident aggregate** center (or if no such center constraint is imposed). The counterpairs below preserve this aggregate center. If instead every per-color centroid is declared known, raw first rows at all polynomial weights are trivial known integrals and the necessity claim for first moments does **not** apply. Likewise no necessity for a first vector separately fixed as a target prior constraint. These qualifications distinguish known zero chromatic optical displacement from a stronger per-color source-centering assumption.

For nonnegative normalized selected weights outside the stated spaces, the centered spin counterpair also has distinct true selected **central** covariance, since both true centroids are zero. Where the selected aggregate intrinsic-isotropy condition is separately admitted, the usual determinant-one inverse stretches realize differing physical normalized shears with support slack; no claim for individually radial intrinsic laws.

## 2. Sufficiency: only the actual optical field and known mass corrections

Exact equality on the open physical square pose patch implies everywhere equality of its square-integrated optical intensity, by compact OTF bandwidth and real analyticity. The bounded spatial Fourier transform has the known square multiplier, nonzero on a dense open set (zeros on discrete families of lines); division there and continuity yield equality of the full optical intensity Fourier transforms. No frequency observations or virtual complex poses are added.

For a real unit direction \(v\), consider the signed variable \(t\in\mathbb R\) and \(\Phi_s(t)=\int e^{-itv\cdot x}u_s(dx)\). It is entire, locally uniformly bounded by the common compact spatial support. Write \(G_j(t)=\int q(s)s^j\Phi_s(t)ds\). In the central complex disk, use the analytic clear germ
\[
 h(z)=1+c_1 z+c_3z^3+c_5 z^5+O(z^7),\quad
 c_1=-4/\pi,\ c_3=2/(3\pi),\ c_5=1/(10\pi),
 \quad h(-z)=2-h(z).
\]
The two holomorphic signed extensions of the actual real positive/negative frequency rays are, before division by \(Z\),
\[
 A_\pm(t)=\int q(s)[h(\pm ts)+c h(\pm ts/\rho)]\Phi_s(t)ds .
\]
They are separate signed branches in the same variable \(t\), not complex conjugation assumptions on nonradial sources. Uniform compact support and bounded spectral interval justify differentiation/analytically convergent expansions on a common small disk. Exact actual law determines both germs by real identity uniqueness on their respective positive and negative ray intervals.

Their average is \(Z G_0\). Their half difference \(J=(A_+-A_-)/2\) satisfies
\[
 J/t=c_1(1+c/\rho)\,G_1
     +c_3(1+c/\rho^3)t^2G_3+O(t^4).
\tag{2}
\]
The \(t^2\) coefficient from the second term is known because \(G_3(0)=\int q s^3\) for every admitted conditional unit law. Thus the first two derivatives of \(G_1\) at zero are exactly identified, including the raw second derivative after subtracting this known pure-optical correction. The coefficient of \(G_1\) is nonzero for every fixed \(\beta>0\). \(G_0\) is identified entire. This argument requires no separation, so the row space \(\{1,s\}\) is always sufficient.

If \(\rho U<L\), there is the physical clear collar \(\rho/L<|t|<1/U\) where the inner clear term is entirely extinct and the outer term wholly active. Equality on this collar gives the outer signed germs separately by analytic uniqueness. Subtraction from \(A_\pm\) and division by known \(c>0\) gives the inner signed germs separately. For the outer/inner clear half differences \(J_o,J_i\),
\[
 (J_i-\rho^{-1}J_o)/t^3
 =c_3(\rho^{-3}-\rho^{-1})G_3
  +c_5(\rho^{-5}-\rho^{-1})t^2 G_5+O(t^4).
\tag{3}
\]
The first coefficient is nonzero; \(G_5(0)=\int q s^5\) is known. Therefore both first and second derivatives of \(G_3\) are recovered after the known quadratic correction. In all these formulas \(\Phi_s'(0)=-i\,v\cdot\int x u_s(dx)\), \(\Phi_s''(0)=-\int(v\cdot x)^2u_s(dx)\). Two coordinate rays and the diagonal suffice for the vector and tensor. This proves the asserted sufficient row spaces, including no division into two optical channels without the actual collar.

## 3. Local compact physical counterpairs for every polynomial outside the separated space

This step holds for every geometry, even strict separation. It is different from the paired interval and endpoint cubic aliases. Let \(z=r^2,\ \lambda=\rho^{-2}>1,\ B_o=1-zs^2,\ B_i=1-\lambda z s^2\). The established scalar quadrature-core annihilator is
\[
 L_z=-s B_oB_i D_s^3+(1-\lambda z^2s^4)D_s^2+\lambda z^2s^3D_s .
\tag{4}
\]
For self-contained verification it kills the actual two clear branches individually. On an active branch with argument \(rs\sqrt{\gamma}\), \(\gamma=1\) or \(\lambda\), put \(B_\gamma=1-\gamma z s^2\). For \(r>0\), its differentiation ratios are \(H''/H'=-\gamma z s/B_\gamma\), \(H'''/H'=-\gamma z/B_\gamma^2\). Substitute these in (4) and use \(B_o=1-zs^2,\ B_i=1-\lambda z s^2\) to get zero. On inactive pieces the actual clear branch is constant zero, hence derivatives vanish. Its actual \(H,H'\) are continuous at extinction and \(H''\) locally integrable with a square-root inverse singularity. The leading coefficient \(p=-s B_oB_i\) vanishes at each real extinction edge. The distribution product \(pD_sH''=D_s(pH'')-p'H''\) therefore equals its locally integrable off-edge product, with no boundary delta, since \(pH''\) vanishes continuously at the edge and its off-edge first derivative is integrable. Lower orders already have their ordinary weak derivatives. At \(r=0\) the branch is constant. Thus (4) is a genuinely global weak annihilation of each actual branch, not a continuation beyond its optical support.

At DC,
\[
 L_0=-sD_s^3+D_s^2,\quad
 L_0 s^j=j(j-1)(3-j)s^{j-2}
\tag{5}
\]
with the usual zero forms for \(j=0,1,3\). A polynomial lies in \(\ker L_0\) iff it is in \(\operatorname{span}\{1,s,s^3\}\); distinct remaining monomials in (5) have distinct degrees and nonzero coefficients. If \(a\) is outside this span choose a nonzero real \(b\in C_c^\infty((L,U))\) supported in a small interval where \(L_0a\) has strictly one sign, within the positive baseline reserve, with \(b\ge0\). Such an interval exists for a polynomial on any nonempty open reserve interval. Set \(F(s,z)=L_z^*b(s)\) where the star denotes the real formal Lebesgue transpose. It is a real smooth compactly supported polynomial in \(z\) of degree at most two. Compact integration by parts in the weak relation gives
\[
 \int_L^U H(r,s)F(s,r^2)ds=0\quad(r\ge0),\qquad
 \int_L^U a(s)F(s,0)ds=\int b\,L_0a\ne0 .
\tag{6}
\]
Also \(\int F(s,0)ds=0\), since \(L_0 1=0\).

We give the actual physical lift precisely. Write \(F(s,z)=\sum_{m=0}^2 f_m(s)z^m\), allowing zero coefficients. Choose a smooth radial nonnegative unit bump \(\chi\) in the positive spatial reserve of a centered radial unit baseline \(p\) of fixed compact support. For raw second tensor ambiguity take \(T=\partial_1^2-\partial_2^2\) and the two conditional densities
\[
 u_\pm(s,x)=p(x)\pm
 \varepsilon q(s)^{-1}\sum_{m=0}^2 f_m(s)(-\Delta_x)^m T\chi(x).
\tag{7}
\]
The known positive \(q\) floor on the actual compact support, bounded coefficients and bounded smooth spatial derivatives permit a fixed sufficiently small \(\varepsilon>0\) with strict nonnegativity reserve on the whole signed support. They are unit and centered at each color; compact integration by parts gives zero mass, zero dipole and the degree-two tensor \(2\operatorname{diag}(1,-1)\) from \(T\chi\); all higher spatial derivative terms have zero second moments. The signed optical Fourier contrast is the common \(\widehat{T\chi}(k)\) times the first integral of (6), hence exactly zero. The weighted raw second tensor difference is \(4\varepsilon(\int a f_0)\operatorname{diag}(1,-1)\ne0\). All observed actual square HIT and true complement MISS probabilities coincide at every pose, not just near DC.

For raw first-vector ambiguity instead take \(T=\partial_1\) in (7). Each conditional still has unit mass, true positive density and compact support, but its centroid can move. The first-vector difference is \(-2\varepsilon e_1\int a f_0\ne0\), since \(\int x\partial_1\chi=-e_1\), and higher spatial derivatives integrate to zero against a linear test. The unweighted incident aggregate center is unchanged by \(\int f_0=0\); both worlds have that center equal zero. All actual optical fields again match exactly. This proves necessity for every polynomial outside \(V_{\rm sep}\), and the stated admissibility qualification explains why the first-vector argument is not a per-color-centered lower.

## 4. The missing cubic in the shared-support geometries

It remains to remove polynomials \(a=a_0+a_1s+a_3s^3\) with \(a_3\ne0\) when \(\rho U\ge L\). The following two independently audited scalar-in-frequency source differences supply the needed exact admissible witness.

**Strict overlap \(\rho U>L\).** Choose a narrow compactly interior \(I\Subset(L,\rho U)\) with disjoint \(I/\rho\Subset(L,U)\), and nonnegative nonzero \(b\in C_c^\infty(I)\). The order-two paired-interior vector construction in optics_fixed_quadrature_core_exact_cubic_support_threshold_simple_vector_and_touching_alias_20261223.md uses \(w=r^2\), \(E_b=s^2b''+5sb'+3b\), \(f=\lambda(b''-w E_b)\), \(g=c(b''-\lambda^2 w E_b)\). Its Lebesgue spectral amplitude \(F\) is \(f(s,w)\) on the low interval and \(\rho g(\rho s,w)\) on the high interval, with zero elsewhere. The physical high-coordinate Jacobian is exactly \(\rho^{-1}\). The three rows of actual branches are annihilated by the polynomial vector operator \(\lambda[wsD+(1-ws^2)D^2]\) and \(c[\lambda^2wsD+(1-\lambda^2ws^2)D^2]\), transposed to \(b\), as above. In particular \(\int H F=0\) at every frequency. Its cubic DC row is
\[
 \int s^3F(s,0)ds=6(\lambda+c\rho^{-3})\int_I s b(s)ds>0 .
\]
The \(1,s\) DC pairings vanish directly by compact second derivative integration. Thus all such \(a\) have nonzero pairing. Apply (7) with this degree-at-most-one \(F\), or its dipole version, obtaining positive actual equal-law pairs.

**Touching \(\rho U=L\).** The independently audited separate endpoint Green construction in the same fixed-pupil theorem, §4, gives a smooth ordinary amplitude \(F(s,z)\), polynomial in \(z\) of degree at most four, through the closed interval with no spectral atoms. Explicitly it is \(L_z^*b_{\rm aux}\) with the cleared positive/negative endpoint Green flux in the contact formula there (known \(T_z=1-U^2z\), quadratic binomial jets and the fixed ramp). Its full actual identity and DC cubic value are
\[
 \int_L^U H(r,s)F(s,r^2)ds=0\quad(r\ge0),\qquad
 \int_L^U s^3F(s,0)ds=6(\lambda-1)LU(1+1/(\beta^2\rho))>0 .
\]
The two lower DC pairings also vanish. At \(r=0\), normalized \(H(0,s)=1\) gives \(\int F(s,0)=0\). Differentiating in the actual nonnegative radius at zero (uniform finite interval and bounded polynomial coefficients suffice), \(F\) has only even powers of \(r\), while the clear sum has nonzero linear cusp coefficient \(-4(1+c/\rho)s/(\pi Z)\); hence \(\int sF(s,0)=0\). This last argument avoids inferring two hidden endpoint laws. With the stipulated closed-band positive \(q\) and baseline spatial reserve, (7) extends with \(m\le4\), and gives both the centered spin and, in the variable-centroid model, dipole counterpairs. The two worlds share the full actual untagged law but differ at every selected weight \(a\) under consideration. No assertion is made that the positive gap remains uniform as parameters approach contact.

Together §§2–4 prove (1) and the qualified first-vector statement. In particular \(s^2\) is never an identifiable raw second weight in this broad model; \(s^3\) is exactly identified in strict separation and genuinely nonidentified at or above contact; \(s^4\) (and every monomial of degree at least four) is never identified. The result concerns each raw moment row over compact profiles; positive true covariance weights outside the spans have genuine centered aliases, not just a failure of a chosen formal DC inversion. A nominal affine weight can have arbitrary polynomial coefficients, but no additional independently weighted rows follow from the two-clear physical pupil without extra information. Any stronger source spectral law, actual extra labels, unknown pupil parameter, noisy continuation, or array/instrument implementation is outside the assertion.
