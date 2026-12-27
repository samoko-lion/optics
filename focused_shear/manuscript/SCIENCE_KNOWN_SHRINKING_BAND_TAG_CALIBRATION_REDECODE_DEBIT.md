# Known band-selected label: deterministic spectral calibration debit and exact re-decoding of calibrated constant levels

**Archival status:** independent mathematical and physical-scope PASS. Deterministic calibrated source/label mismatch allowance, separate from actual shot variance and not an irreducible error bound.

**New standalone analytic candidate for independent review.** This is a deterministic calibration/target-mismatch comparison for a fixed known normalized admitted optical experiment and calibrated spectral response. It does not assert that uncertain arbitrary spectral masks identify a target, or that an approximation debit is an unavoidable risk. No new optical model theorem, finite photon threshold, unknown-mask identification, hardware, numerical run or practical calibration claim.

## 1. Fixed source, known true band and actual calibrated label error

Use either of the accepted fixed known normalized centered hard-annular or quadrature-core operators, fixed registered nonempty square, true unit admitted gain, known positive normalized incident photon density \(q(s)\) on a fixed compact positive reciprocal cutoff band \([L,U]\), no chromatic displacement. Every conditional source is a genuine probability \(\mu_s\) supported in the common radius-\(R\) ball, measurable in \(s\). This deterministic upper needs no radiality/tied morphology; selected physical shear, if wanted, additionally uses a stipulated uniform positive selected covariance reserve and intrinsic aggregate isotropy/inverse-pullback support premise.

The true selected measurable band \(B\) is fixed/known for this comparison and has known **prewindow incident mass** \(m=\int_B q\in(0,1)\). Its true normalized spatial target measure and covariance are
\[
 \nu_B=\int q(s)a_B(s)\mu_s\,ds,\qquad
 a_B=1_B/m,\quad
 b_B=\int x\,d\nu_B,\quad Q_B=\int xx^\top\,d\nu_B,\quad
 \Sigma_B=Q_B-b_Bb_B^\top.
\]
They are not defined by the spectrum conditional on an actual native-square HIT.

At each actual incident, given color s and source state, the square capture kernel \(J_s(p)\) is the expectation under \(\mu_s\) of a normalized physical square probability in \([0,1]\). Nominal routing **conditional on a true HIT** is \(h_0(s)=u+d1_B(s)\), \(0\le u<u+d\le1\), \(d>0\) known. Actual legal calibrated probability \(h(s)\in[0,1]\) obeys a supplied deterministic spectral calibration certificate
\[
 \epsilon_h=\int q(s)|h(s)-h_0(s)|\,ds
\]
(or any known upper). True actual exhaustive categorical probabilities at a pose are
\[
 T_h=\int q h J_s,\quad O_h=J-T_h,\quad
 M=1-J,\qquad J=\int q J_s,
\]
with one actual outcome T, O, or M. The same incident labels supply nominal signed score \((1_T-u1_H)/(md)\), \(H=T\cup O\). This is a decoder, not an actual negative routing probability. Put \(e(s)=h(s)-h_0(s)\). Its actual expectation field is
\[
 \widetilde Y(p)=\frac{T_h(p)-uJ(p)}{md}
   =\int q(s)\left(a_B(s)+\frac{e(s)}{md}\right)J_s(p)\,ds .
 \tag{1}
\]
Thus the field corresponds to the genuine finite signed compact spatial measure
\[
 \widetilde\nu=\nu_B+\int q(s)\frac{e(s)}{md}\mu_s\,ds .
\]
Its signed mass may differ from one and its spatial measure is not necessarily positive. Define the calibration amplification reserve
\[
 \mathcal E=\frac{\epsilon_h}{m d}.
 \tag{2}
\]
Using total variation **norm** of signed measures (not half norm), \(\|\widetilde\nu-\nu_B\|_{\rm TVnorm}\le \mathcal E\). Indeed every \(\mu_s\) is a unit positive measure and the scalar coefficient bound is exactly \(\int q|e|/(md)\). Also \(\sup_p|\widetilde Y(p)-Y_B(p)|\le\mathcal E\) for the true normalized band capture field \(Y_B=\int q a_B J_s\) since \(J_s\in[0,1]\). The latter is an actual raw field debit, but a raw field sup error without the given source-side spectral calibration certificate would not imply the moment bound below by itself.

For completeness, at fixed pose the actual law compared with nominal routing for the *same* source has differences \((\Delta T,-\Delta T,0)\), \(\Delta T=\int q e J_s\); probability TV \(|\Delta T|\le\epsilon_h\). Do not confuse this unamplified actual mark-probability discrepancy with the amplified selected target debit (2). There is no finite-transcript or count bound in this note.

## 2. Exact signed source moments and conservative covariance debit

For the fixed known optical states here, the previously held ordinary signed-central-germ identity remains valid for every real integrable scalar spectral row multiplying the compact conditional probabilities. In particular it applies to the actual signed decoder (1). To see this without assuming normalization, on a sufficiently small common fixed signed central ray interval, all clear components are active and the hard-annular mixed component saturated, so the normalized optical germ consists of a constant 1 plus odd analytic series in the signed radial coordinate. After aperture division at protected real near-DC frequencies, the two actual signed analytic continuations (derived from the same exact field, not extra observed spectra) have arithmetic average equal to the pure pre-optical characteristic row
\[
 G_0(t)=\int q(s)\widetilde a(s)\widehat\mu_s(tv)\,ds,\quad
 \widetilde a=a_B+e/(md).
\]
This follows from linearity with finite signed weight; uniform compact source and spectral support give the required analytic germs. It does not require \(\widetilde a\) positive or normalized. If exact fields are supplied on the same nonempty open registered 2D pose patch, compact optical bandwidth gives actual field uniqueness before this safeguarded near-DC identity. Exact mass is \(G_0(0)\), first vector and raw second tensor from first/second jets on axes and diagonal (negative Fourier sign: \(i G_0'(0)\), \(-G_0''(0)\), respectively). No higher pure-optical correction is needed for this arithmetic-average **1-row** extraction, in contrast with the separate s-row score. The argument is an exact linear row identity; it does not claim that noisy analytic continuation or arbitrary estimated Fourier derivatives are additional observations.

Write \(\widetilde b=\int x\,d\widetilde\nu,\widetilde Q=\int xx^\top d\widetilde\nu\). Then directly from spectral certificate (2),
\[
 \|\widetilde b-b_B\|\le R\mathcal E,\qquad
 \|\widetilde Q-Q_B\|_F\le R^2\mathcal E.
 \tag{3}
\]
No measurement/source inversion stability claim is being used in this deterministic comparison. For a covariance-like reported decoder, project the raw vector and symmetric raw tensor separately onto the Euclidean/Frobenius balls of radii \(R,R^2\), which contain the *true* selected moments. Call the projected values \(b^\sharp,Q^\sharp\). These convex projections are nonexpansive relative to each contained true moment even when the signed nonmodel row is not itself a physical moment. Center once, \(\Sigma^\sharp=Q^\sharp-b^\sharp(b^\sharp)^\top\). The two means have norm at most R, so
\[
 \boxed{\ \|\Sigma^\sharp-\Sigma_B\|_F\le
 R^2\mathcal E+2R(R\mathcal E)=3R^2\mathcal E.\ }
 \tag{4}
\]
An optional final projection onto a known bounded symmetric PSD/positive-reserve set containing the true covariance preserves (4). On a common strictly positive eigenvalue reserve, normalized tensor shear is Lipschitz in covariance, yielding the corresponding floor-dependent constant times \(\mathcal E\); any physical shear interpretation still requires the separately stated intrinsic aggregate isotropy condition. Without clipping, centering the signed raw values as though they were normalized incurs the weaker elementary bound \(R^2(3\mathcal E+\mathcal E^2)\) since \(\|\widetilde b\|\le R(1+\mathcal E)\); neither signed construction automatically is a physical positive covariance. Equation (4) is the safer target-error decoder.

The bound shows a potentially severe prewindow amplification as true band mass m or actual calibrated contrast d becomes small. For separate known label errors \(e_{\rm in}=\operatorname{ess\,sup}_B|e|\) and \(e_{\rm out}=\operatorname{ess\,sup}_{B^c}|e|\),
\[
 \mathcal E\le \frac{m e_{\rm in}+(1-m)e_{\rm out}}{md}.
\]
This is a sufficient deterministic calibration allowance; in particular \(\epsilon_h=o(md)\) on a shrinking-known-band family suffices to make this debit vanish for this decoder. It is not a necessary tolerance or irreducible lower on all estimators. Calibration error here is the actual spectral response mismatch conditional on HIT under the *same* known source/optical law, not changes of spectrum, phase, gain, pointing or unknown exterior profiles.

## 3. Correctable prewindow mass/gain and noncorrectable-by-mass spectral residual

**True band mass supplied.** If the nominal decoder used a different positive normalizer \(m_0d\) with fixed true \(m,d\) and same nominal offset u, its signed row is \(m\nu_B/m_0+\int q e\mu_s/(m_0d)\). Relative row norm error is at most
\[
 |m/m_0-1|+\epsilon_h/(m_0d).
\]
When the true prewindow mass m becomes known, scaling this decoder by \(m_0/m\) corrects precisely this mass-normalizer error and leaves (2). A selected count fraction after spatial capture is not an exact substitute for m; neither a change in true incident spectrum nor an unknown target band is silently corrected here.

**Known actual decoded signed mass.** With true m and nominal u,d, let \(\bar e=\int q e\). The actual decoder row mass is
\[
 c=1+\bar e/(md)=(A_h-u)/(md),\qquad A_h=\int qh .
\]
A calibrated actual *incident routing mean* \(A_h\), or exact signed row zero Fourier moment, supplies c. If c is nonzero, normalization of the signed row by c is an algebraic correction with bound
\[
 \|\widetilde\nu/c-\nu_B\|_{\rm TVnorm}
 \le\frac{\mathcal E+|c-1|}{|c|}.
 \tag{5}
\]
Indeed numerator is \(\widetilde\nu-\nu_B-(c-1)\nu_B\). If \(\mathcal E<1\), c is positive and at least \(1-\mathcal E\); the upper bound is then \(2\mathcal E/(1-\mathcal E)\). Apply (3)–(4) with this new row-norm bound. The row may still be signed. Division fails closed when c=0 or no certified nonzero denominator; no claim of superior worst-case error versus the unnormalized clip decoder. If the only error is a common nonzero multiplicative row gain \(\widetilde\nu=c\nu_B\), (5) is exactly removable by the true mass correction (not merely bounded).

**Known incident routing mean and fixed supplied contrast.** Alternatively reset the decoder offset to \(u_c=A_h-md=u+\bar e\) while retaining m,d. The effective signed row becomes \(a_B+(e-\bar e)/(md)\) with exact unit mass. This removes constant offset error precisely and the residual row norm bound is
\[
 \mathcal E_c=\frac{\int q|e-\bar e|}{md}\le2\mathcal E .
\]
The corrected offset is a real decoder coefficient; it need not define a new legal physical route. The latter algebra never says merely knowing a tag count/mass calibrates all the spectral shape dependence.

**Known actual two levels or calibrated group means.** Suppose the actual probability really equals \(u_*+d_*1_B\), legal in [0,1], with known true \(u_*,d_*\ne0\). No matter how different from nominal (including contrast reversal), the actual decoder
\[
 (1_T-u_*1_H)/(m d_*)
\]
is exactly normalized for the desired \(a_B\); prior calibration error in nominal class offset/contrast is fully correctable as deterministic known re-decode. If both levels are equal, this decoder is impossible, without making a new optical-alias assertion here. If actual known h is not exactly two-level but calibrated incident group means are provided,
\[
 u_*=\frac{\int_{B^c}q h}{1-m},\qquad
 v_*=\frac{\int_B q h}{m},\qquad d_*=v_*-u_*\ne0 ,
\]
then the same decoder leaves residual \(r(s)=h(s)-u_*-d_*1_B(s)\), with both group integrals \(\int_B q r=\int_{B^c}q r=0\). Thus its row mass is exactly one, and (4) applies with \(\int q|r|/(m|d_*|)\). The within-group calibration/morphology correlation does not generally vanish. If known conditional raw moments really are constant within each group, those zero integrals suffice for exact corresponding target moments; broad independent color profiles instead allow them to differ. The bound involves *actual calibrated contrast* and may be vacuous if contrast is near zero. No inference of actual group means from captured label ratios alone.

A simple check against overclaiming from mass correction: choose known legal strict interior nominal levels \(0<u<u+d<1\) and two positive equal-\(q\)-mass measurable subgroups \(E,F\) (e.g. both in \(B^c\)). Choose small scalar \(\delta>0\) below legal probability slack and actual \(e=\delta(1_E-1_F)\), with \(\bar e=0\), even zero group means. Actual broad sources can have two distinct centered compact probability covariances \(Q_E,Q_F\) respectively on E,F (and any admitted profile elsewhere). Their actual decoder row has correct zero moment/mass but raw second error exactly \(\delta q(E)(Q_E-Q_F)/(md)\ne0\). Constant aggregate source centering makes this a nonzero covariance debit of that decoder. Positive centered compact sources with distinct covariances exist by using smooth radial densities of different scales inside spatial support (or small centered spin perturbations inside a strict baseline reserve). This is **only** failure of a chosen mass/group-level correction to remove spectral variation, not a pair of different worlds with full identical label laws and not an estimator-independent impossibility.

## 4. K exhaustive positive HIT marks: exact fixed group decoder and minimal deterministic range gain

Extension to a fixed finite family of calibrated raw category fields on the same source/operator: let \(r(s),\bar r(s)\in\Delta^{K-1}\) be actual and nominal conditional-on-true-HIT mark probability vectors (all residual HIT included), with one true pooled MISS separate. Sum of actual HIT categories is ordinary field J. Let known real decoder vector \(w\) satisfy
\[
 w^\top\bar r(s)=a_B(s)=1_B(s)/m
\]
almost everywhere in q. A MISS contributes zero. The actual score has signed optical row \(w^\top r(s)\), hence true normalized row error at most
\[
 \mathcal E_w=\int q|w^\top(r-\bar r)|\le
 \operatorname{osc}(w)\int q\,{\rm TV}(r,\bar r),\quad
 \operatorname{osc}(w)=\max_c w_c-\min_c w_c,
 \tag{6}
\]
where probability TV is half the coordinate l1 norm. Conditional probability vectors have equal mass one, so subtract midpoint of maximum/minimum from w and apply coordinate triangle inequality, giving (6). Same signed row extraction and covariance debit \(3R^2\mathcal E_w\) follow. Nominal w coefficients not routing probabilities. For binary T/O, \(w_T=(1-u)/(md)\), \(w_O=-u/(md)\), its oscillation \(1/(md)\), and \({\rm TV}(r,\bar r)=|h-h_0|\), exactly (2).

For two *known fixed* group probability vectors \(r_B,r_C\in\Delta^{K-1}\) with actual within-group routing constant, a group-linearly exact decoder must satisfy \(w^\top r_B=1/m\), \(w^\top r_C=0\). If the vectors coincide it is impossible in this linear-score form. If distinct, \(\gamma={\rm TV}(r_B,r_C)>0\) and the minimum achievable oscillation among such real decoders is exactly
\[
 \inf\operatorname{osc}(w)=\frac{1}{m\gamma}.
 \tag{7}
\]
Necessity from \(1/m=w^\top(r_B-r_C)\le\operatorname{osc}(w)\gamma\). For attainment let \(S=\{c:r_{B,c}>r_{C,c}\}\). Distinct simplex vectors have both positive and negative differences, so S nonempty and proper and \(r_B(S)-r_C(S)=\gamma\). Set \(w_c=[1_S(c)-r_C(S)]/(m\gamma)\). Group expectations then 1/m and 0, its oscillation exactly \(1/(m\gamma)\). This also describes a possible re-decode if actual group-level vectors are independently supplied (or their known conditional group means with nonconstant residual). For certified residual actual routing vectors use (6) with the corrected vectors, not the nominal incorrect ones. If exact actual group vectors coincide, only this decoder impossibility has been proved, not full optical nonidentifiability when routing varies within each group. Equation (7) minimizes a deterministic worst-direction probability-TV gain in a **fixed known group-vector linear decoder family**, not finite-shot variance/minimax, number of physical labels, optical hardware or arbitrary spectral mask redesign.

**Final scope.** The result is a deterministic target calibration debit at known true m, known fixed optical operator and true prewindow incidence, with explicit exact correctable mass/gain and calibrated group-level cases. Any measured/calibrated input error budget is an independent assumption. No generic Lipschitz transfer from arbitrary raw patch errors, no arbitrary uncalibrated mask inversion, no assertion of irreducible bias, practical dose, physical implementation, or actual finite count.
