# Two contacting rank-three endpoints: exact leading coefficient relation, radial aggregate restriction and physical zero-flux rank guard

**Archive v120 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**New bounded necessary-structure refinement, not a full-law alias or general nonsmooth-contact identification theorem.** In the fixed exceptional hard-annular two-band geometry, assume actual full equal law and a nonsingular three-radius local radial morphology basis at each touching endpoint. The previous Abel–Volterra donor gives the endpoint half-power. Its exact coefficient vectors satisfy a common signed ratio at the actual cross contact; independently, even one endpoint with radial nonsmooth directions modulo a TV-smooth remainder forces the entire group aggregate difference to be radial. The latter rules out group centroid and spin-2 raw/central second-moment differences, but not arbitrary trace differences. Actual per-color unit flux reduces rank-three decompositions containing a nonzero-mass direction to rank at most two modulo the smooth remainder. With all directions flux-free and independent endpoint spectral coefficients, the leading constraints do not impose another common scalar sign or Taylor order. We do not prove a global same-law pair or full identification without this extra structure. Text only; no tests.

## 1. Exact model and dependencies

Same fixed normalized hard annulus \(\rho=\sqrt2-1,\ c=1/\rho,\ \ell=(1-\rho)/2,\ u=(1+\rho)/2\), so \(u/\ell=c\). Known positive continuous incident density \(q\), unit gain, known zero shift, actual registered square; compact spatial support, independently measurable nonnegative unit conditional laws. Groups \(B_1=[1,c]\), \(B_2=[c^2,c^3]\). Compare two actual worlds with equal complete union field on a nonempty open 2D pose patch (hence both mathematically separated physically clipped clear-sum and mixed-cross differences zero by the earlier exact decomposition). They are derived fields of the same physical law, not extra measured outputs.

Write signed effective measure \(M_i(s)=q(s)(\mu_s^{(1)}-\mu_s^{(2)})\) on the corresponding group and \(G_i(k)=\int_{B_i}\widehat M_i(s)(k)ds\). These are Fourier transforms of compact signed finite spatial measures, entire on \(\mathbb C^2\). On any unit real direction \(e\), write \(G_{i,e}(t)=G_i(te)\). All conditional differences have mass zero; central both-saturated cross identity gives \(G_1+G_2=0\) entire. Their cross contact is \(t_*=\ell/c=u/c^2\). Earlier direct half-power theorem gives \(G_{1,e}^{(j)}(t_*)=0\) for \(j=0,1,2\), and group equality if one local contacting endpoint effective difference is one-sided TV-\(C^\infty\).

Use preceding exact local rank-three candidate
\[
\texttt{optics\_hard\_annulus\_exceptional\_contact\_rank3\_three\_radius\_cross\_cap\_vector\_Abel\_Volterra\_Puiseux\_necessary\_structure\_and\_obstruction\_20261224.md}
\]
for the vector Puiseux decomposition, pending its independent mathematical review at original seal. Use earlier automatic rank-at-most-two theorem for the optional normalization implication in §4, conditional on its independent PASS:
\[
\texttt{optics\_hard\_annulus\_exceptional\_contact\_two\_scale\_automatic\_rank\_at\_most\_two\_nonsmooth\_endpoint\_rank\_necessary\_obstruction\_and\_spatial\_analytic\_scope\_20261224.md}.
\]
The independent angular comparison in §2 uses only the already accepted direct cross-cap equation and not the newer rank-three result.

At endpoint \(i=1\) let \(s_1^*=c,\sigma_1=-1,a_1=\ell,\epsilon_1=+1\), inward coordinate \(s=s_1^*+\sigma_1 x=c-x\). At endpoint \(i=2\) let \(s_2^*=c^2,\sigma_2=+1,a_2=u,\epsilon_2=-1\), \(s=c^2+x\). The shared cross contact radius as a function of cap width is \(t_i(h)=a_i/(s_i^*+\sigma_i h)\), with \(t_i(0)=t_*>0,\ t_i'(0)=-\sigma_i t_*/s_i^*\). The exact physical mixed-cross cap, after subtracting saturation contribution on B1 or the extinct contribution on B2, is
\[
Y_{i,e}(h)=\int_0^h(h-x)^{3/2}A_i(t_i(h)(h-x))
 \widehat M_i(s_i^*+\sigma_i x)(t_i(h)e)\,dx
=\epsilon_i\rho^2 t_i(h)^{-3/2}G_{1,e}(t_i(h)).
\tag{1}
\]
The factors are defined by actual clipped mixed overlap \(C\):
\(\rho^2-C(\ell+y)=y^{3/2}A_1(y)\) and \(C(u-y)=y^{3/2}A_2(y)\) on \(y\ge0\) small. They are real analytic near zero, positive at zero. The signs follow on B1 from loss \(=\rho^2G_1\) when B2 extinct and on B2 from active cap \(=-\rho^2G_1\) when B1 saturated. These are exact actual field differences, not virtual observed cap means.

## 2. Radial nonsmooth endpoint already forces the entire group difference radial

Suppose at **one** of the two actual inner contacting endpoints
\[
 M_i(s_i^*+\sigma_i x)=M_{i,\mathrm{reg}}(x)+M_{i,\mathrm{rad}}(x)
\tag{2}
\]
a.e. near \(x=0+\), where \(M_{i,\mathrm{reg}}\) is a one-sided TV-\(C^\infty\) compact signed measure curve and \(M_{i,\mathrm{rad}}\) is any bounded measurable family of rotation-invariant signed spatial measures on a common compact support ball. In particular, the radial part may be \(\sum_j b_{ij}(x)\nu_{ij}\) for bounded arbitrary spectral coefficients and fixed radial signed directions; this lemma needs no bound on that rank, independence, or Fourier evaluation determinant. The support ball can be the common enclosing ball of the actual source support. The decomposition is local to one endpoint only.

Fix arbitrary real unit vectors \(e,e'\), subtract (1) at these directions. The entire local radial term disappears because its Fourier values agree at equal radii. For the regular remainder set \(x=hv\) in the cap; all known optical factors are analytic in \(h\) near zero, the Fourier test \(e^{-it_i(h)e\cdot X}\) and its real derivatives are uniformly bounded on the compact support, and \(M_{i,\mathrm{reg}}(hv)\) has continuous bounded one-sided TV derivatives of every fixed order on a short closed interval. Differentiation under the fixed \(v\in[0,1]\) integral, dominated by \((1-v)^{3/2}\) times per-order finite constants, therefore gives
\[
Y_{i,e}(h)-Y_{i,e'}(h)=h^{5/2}D_{e,e'}(h),\qquad D_{e,e'}\in C^\infty([0,h_0]).
\tag{3}
\]
The right side of (1) for that difference is analytic in \(h\) at zero. If such an analytic germ \(T(h)=h^{5/2}D(h)\) is nonzero, it has a first nonzero integer Taylor order \(j\) (boundedness of D requires \(j\ge3\)). Then \(D(h)=h^{j-5/2}d(h)\) with analytic \(d(0)\ne0\) for \(h>0\), which is not one-sided \(C^\infty\) because the first derivative past that finite half-integer order cannot extend continuously. Thus \(T\equiv0\) near zero. The prefactor \(\epsilon_i\rho^2t_i(h)^{-3/2}\) is nonzero analytic, and \(t_i'(0)\ne0\), so \(G_{1,e}(t)=G_{1,e'}(t)\) on a real interval next to \(t_*\), hence identically as entire functions of \(t\). This holds for all directions. Characteristic-transform injectivity for finite compact signed measures implies the complete group effective spatial difference is rotation-invariant. This conclusion is independent of the other endpoint morphology.

More explicitly there is a one-variable entire \(F\) with real Taylor coefficients such that
\[
G_1(k)=F(k_1^2+k_2^2).
\tag{4}
\]
Indeed \(G_{1,e_1}(t)\) is even entire and real on the real line, so its even powers define an entire F of the squared variable. Identity on all real k extends to the entire two-variable functions by one-variable uniqueness successively. Since each original conditional has unit mass, \(F(0)=0\). If \(G_1\not\equiv0\), its finite zero order \(n\) at the positive cross contact \(t_*\) is the same for every ray, with \(n\ge3\). Because \(t\mapsto t^2\) has nonzero derivative there, \(F\) has the same zero order at \(t_*^2\), so
\[
F(z)=z(z-t_*^2)^n E(z)
\tag{5}
\]
with entire real-coefficient E (possibly further zeros at 0, and \(E(t_*^2)\ne0\)). This is a **radial form of the prior contact divisibility**, with the additional mass factor.

Let \(m_1=\int_{B_1}q(s)ds>0\), and consider the actual selected true group spatial law \(m_1^{-1}\int_{B_1}q(s)\mu_s ds\) in each world. The group aggregate difference's mean row is exactly zero since the gradient of (4) at k=0 is zero. Its raw second tensor difference, with Fourier convention \(\hat\mu(k)=\int e^{-ik\cdot X}d\mu(X)\), is \(-2F'(0)I/m_1\). Because the actual group means coincide between worlds, its **central covariance difference is the same scalar multiple of I**. Thus both trace-free spin-2 components and centroid differences are identified under the local radial modulo smooth premise, although the trace may differ. If both candidate covariances have the same true selected trace, they then agree completely; if both are round they have the same zero reduced spin. Without such trace/shape guards a nonround baseline can have altered normalized ellipticity through its changed trace, so no unconditional shear-identification statement follows. This is the ordinary group target with q weighting, not an arbitrary further varying in-group color target.

## 3. Exact two-endpoint leading Puiseux coefficients

At both endpoints now impose the actual local rank-three premise
\[
M_i(s_i^*+\sigma_i x)=M_{i,\mathrm{reg}}(x)+\sum_{j=1}^3 b_{ij}(x)\nu_{ij},
\tag{6}
\]
with all directions real radial fixed compact signed measures, bounded b, optional one-sided TV-\(C^\infty\) remainder. They may be different bases at the two endpoints. Assume for each i the \(3\times3\) matrix \(F_i^0\) whose jth column consists of \(\widehat\nu_{ij}\) at the three radii \(1/s_i^*,\rho/s_i^*,t_*\) is invertible; all angular directions give those same radial values. The previous vector Abel–Volterra result supplies analytic fractional coefficients plus a smooth regular measure part. Under nonzero global \(G_1\), by §2 set the common actual ray expansion
\[
G_{1,e}(t)=g_n(t-t_*)^n+O((t-t_*)^{n+1}),\quad g_n\in\mathbb R\setminus\{0\},\quad n\ge3 .
\]
Its previous half-integration/third-derivative argument gives
\[
M_i(s_i^*+\sigma_i x)=\widetilde M_{i,\mathrm{reg}}(x)+x^{n-5/2}(V_i+x\,W_i(x)),
\tag{7}
\]
where \(V_i\ne0\) is a real radial fixed signed spatial measure in the span of the three directions, \(W_i\) is a real analytic measure curve in that same finite span, and \(\widetilde M_{i,\mathrm{reg}}\) one-sided TV-\(C^\infty\). The leading exponent \(p=n-5/2\) is positive. Write \(V_i=\sum_j v_{ij}\nu_{ij}\).

To identify the leading coefficient directly, substitute the singular term of (7) into any unscaled cap with analytic edge factor \(A\), scale \(t(h)\) analytic and \(t(0)>0\). The change \(x=hv\) yields
\[
h^n\left[A(0)\widehat V_i(t(0)e)\mathcal B_n+O(h)\right],
\qquad
\mathcal B_n=\int_0^1 (1-v)^{3/2}v^{n-5/2}\,dv
=\operatorname{Beta}(n-\tfrac32,\tfrac52)>0.
\tag{8}
\]
The bracket is analytic through zero, because all fractional powers have been absorbed into h and fixed integrable v weights. The regular part contributes \(h^{5/2}\) times a smooth function (as §2). For the two clear scales the complete unscaled cap equals \(h^{5/2}\) times an analytic function by the accepted prefix theorem; therefore its singular contribution is an analytic function that also lies in \(h^{5/2}C^\infty\). Exactly the integer vs half-integer argument in §2 shows this contribution is identically zero on the cap interval. In particular, with positive clear edge factors,
\[
\widehat V_i(e/s_i^*)=\widehat V_i(\rho e/s_i^*)=0.
\tag{9}
\]
For the mixed-cross cap, the right side of (1) is analytic. Subtract its singular contribution, which is also analytic by (8); the remaining regular \(h^{5/2}C^\infty\) term must likewise be identically zero. Unlike the clear rows, its singular contribution must equal the generally nonzero analytic forcing of (1). The coefficient of its first nonzero integer power \(h^n\) is consequently
\[
\mathcal B_n A_i(0)\widehat V_i(t_*e)
=\epsilon_i\rho^2 t_*^{-3/2}\,g_n
       \left(-\sigma_i\,t_*/s_i^*\right)^n.
\tag{10}
\]
This also independently confirms the nonzero leading V_i from the invertible Fourier matrix and nonzero g_n. In vector notation the unique leading coefficient vector is the inverse of \(F_i^0\) applied to the column whose first two entries are zero and whose third entry is (10)'s right side divided by \(\mathcal B_n A_i(0)\).

The actual chord derivative on the partial region is
\[
-C'(y)=\frac4{\pi y}\sqrt{u^2-y^2}\sqrt{y^2-\ell^2}.
\]
At \(y=\ell+\delta\) (respectively \(u-\delta\)), its leading \(\sqrt\delta\) coefficient is \(4\sqrt{2(u^2-\ell^2)/\ell}/\pi\) (respectively with u in the denominator). Integration inward gives
\[
A_1(0)=\frac8{3\pi}\sqrt{\frac{2(u^2-\ell^2)}{\ell}},\qquad
A_2(0)=\frac8{3\pi}\sqrt{\frac{2(u^2-\ell^2)}u}.
\]
Their ratio is \(\sqrt{u/\ell}=\sqrt c\). Thus the explicit common-endpoint Fourier contrast relation is
\[
\boxed{\frac{\widehat V_2(t_*e)}{\widehat V_1(t_*e)}
=(-1)^{n+1}c^{1/2-n}}.
\tag{11}
\]
In particular the two nonzero effective endpoint half-power amplitudes have equal sign for odd n and opposite sign for even n at the actual cross contact frequency. This is a necessary signed relation of two different signed spatial Fourier values, not of physical conditional probabilities. It is invariant under changing the local basis or separately absorbing smooth terms. If expressing unweighted conditional differences instead of effective q-weighted ones (and if q has sufficient endpoint smoothness for the same expansion), their leading amplitudes additionally divide by the respective \(q(s_i^*)\); (11) itself uses exactly the effective difference.

No sign of \(g_n\), parity restriction on n, or bound on \(F'(0)\) follows from (11) alone. Both V_i are signed measure differences. Even if local bases happen to be shared, the allowed spectral coefficients on independent disjoint windows are unrelated.

## 4. Physical unit flux rules out rank three with a nonzero-mass nonsmooth direction

This is a separate normalization restriction and does not need the Puiseux analysis. At any endpoint satisfying (6), let \(m_j=\nu_{ij}(\mathbb R^2)\). Actual unit conditional normalization in each world gives
\(\sum_j m_j b_{ij}(x)=-M_{i,\mathrm{reg}}(x)(\mathbb R^2)\) a.e. If some \(m_{j_0}\ne0\), solve for that coefficient. The equivalent decomposition is
\[
M_i=\left(M_{i,\mathrm{reg}}-\frac{M_{i,\mathrm{reg}}(\mathbb R^2)}{m_{j_0}}\nu_{ij_0}\right)
+\sum_{j\ne j_0} b_{ij}\left(\nu_{ij}-\frac{m_j}{m_{j_0}}\nu_{ij_0}\right).
\tag{12}
\]
The modified regular part remains one-sided TV-\(C^\infty\), the two remaining fixed signed directions are compact and now individually zero mass. Bounded coefficient functions remain bounded. Thus the physical nonsmooth rank is at most two modulo smooth directions. The prior automatic-rank≤2 two-clear-scale theorem implies group aggregate identification (conditional on that theorem's independent acceptance). In particular a genuine rank-three covariance-changing alias in this scoped finite morphology setting must have all three independent nonsmooth directions in the zero-flux subspace at each endpoint; otherwise a lower rank representation exists. This is not an assumption that all original arbitrary directions have zero mass, but a consequence from normalization when insisting rank three be necessary. It also follows directly from (7) that the singular analytic part has zero mass, because the entire actual mass zero and its smooth portion cannot cancel any first nonzero half-integer term. No extra same-color centroid or shape row is assumed.

## 5. Exact local limitation: independent caps do not create an additional scalar order/sign equation

After the radial restriction and flux reduction, suppose both local rank-three direction sets are zero mass and have the nonsingular contact matrices. The local cap theorem's inverse is independent at each endpoint. For any common **formal** entire real radial scalar group characteristic germ with any prescribed integer zero order \(n\ge3\) at t*, form the two analytic cross forcing germs from the literal (1) signs/scales. Prescribe both clear unscaled cap outputs zero at each endpoint. The previous vector Abel–Volterra existence theorem realizes these local cap equations with bounded radical-analytic finite coefficient curves on sufficiently short inside neighborhoods: their cross forces start at order n, inverse gives square-root times analytic vectors, repeated integration of differentiated system and injectivity of the scalar half-integral recover all three unscaled output equations. Both endpoints can be treated on disjoint inward intervals, and radiality makes their angular cap equations automatically identical. The per-color zero-mass constraint of these local differences is automatic from the zero-mass directions. This is only a consistency check for the **local equation systems**, leaving the realization of the common global aggregate entirely unproved.

For clarity even compact support and mass zero of a *formal aggregate characteristic* by themselves do not force its trace contrast to vanish with the required contact zeros. Take any smooth real radial compact unit bump \(\chi\) supported sufficiently small for \(\widehat\chi(t_*e)>0\). The compact real signed spatial differential density
\[
(-\Delta)(-\Delta-t_*^2)^n\chi
\]
has Fourier transform \(|k|^2(|k|^2-t_*^2)^n\widehat\chi(k)\) on real k. Its flux vanishes, it has exactly order n at t*, and its isotropic raw second contrast is nonzero because \(F'(0)=(-t_*^2)^n\). An arbitrary common real scalar reverses sign of both endpoint forcings (and the formal trace). This compact signed *aggregate test* plus separately solvable local cap systems is not an actual field-null construction: no proof that the prescribed formal aggregate equals the integrals of the endpoint and interior differences, or of complete optical equality away from the cap intervals. It identifies precisely why the local leading constraints alone cannot supply a stronger scalar Taylor or sign obstruction. Common global spectral coefficient linkage, full actual field constraints away from contacts, or extra physical source restrictions remain necessary.

**Conclusion.** Equations (9)–(11) are the exact two-endpoint leading coefficients under the preceding nonsingular-radial-rank3 Puiseux premise. Equation (4) and the centroid/spin conclusion already hold for one arbitrary bounded radial endpoint part modulo a one-sided TV-smooth compact signed remainder, independently of rank. Formula (12) is a true physical normalization restriction reducing rank under a nonzero-mass direction. None proves a general rank3 aggregate or trace-identifiability theorem when both nonsmooth bases are flux-free. No nonsmooth full-law pair, higher-rank escalation, finite-dose inference, arbitrary weighted in-group target, or optical/numerical execution. Independent review requested for exact edge Beta constants and signs, smooth/half-integer separation, radiality and covariance centering, normalization reduction, and explicitly local compatibility scope.
