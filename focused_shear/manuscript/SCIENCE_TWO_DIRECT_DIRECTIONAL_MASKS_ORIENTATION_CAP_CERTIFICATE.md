**New recovery-stage document, independently statically audited; not an original historical byte stream.** Fixed directional target, two actual paid calibrated reference designs, affine row gains and frozen nominal offsets; off-family reference projections must be separately debited as well as science-weighted residual. Exact fixed-mask orientation cap optimization and co-peaking counterexample under same target/reference costs. Positive-real count relaxation then paid rounding, no broad 2D minimal or shot optimum.

# Two direct directional target masks: actual point calibration, exact cap optimization, and orientation effect

Analytic donor, pending independent audit. This is a fixed two-feature family, not arbitrary hardware or a full-axis minimax claim. Fix normalized true incident spectrum \(\nu\), known throughput \(\eta(s)\in[0,1]\), known bounded phase \(d(s)\), registered square and normalized clear Airy band. The selected target has \(\tau\ge0,\int\tau\,d\nu=1\), supported where \(\eta>0\), and \(a=\tau/\eta\). Fix one real unit direction e. Assume \(a\) and \(b=a(e\cdot d)\) bounded on the designed band; they can be arbitrary known functions. When an analytic mask is required these features must themselves be available in an admitted analytic family, or be replaced by fixed calibrated surrogates with the explicit residual below. Pre-phase spatial support radius is R and shifted radius \(R_+\). This is the actual positive optical model, with one exhaustive HIT tag 1, tag 2, residual HIT or true pooled MISS per paid incident.

## 1. Directional code and the fixed direct family

Let \(m_s^+,T_s^+\) be the shifted first and raw second spatial moments in direction e. The target pre-phase moments are
\[
 m_e=\int\eta a m_s^+\,d\nu-\int\tau(e\cdot d)\,d\nu,\qquad
 T_e=\int\eta a T_s^+\,d\nu-2\int\eta b m_s^+\,d\nu+\int\tau(e\cdot d)^2\,d\nu .
\]
For nonconstant weights define \(A_1=\operatorname{osc}a,\ A_2=\operatorname{osc}b\), fixed normalized features \(f_1=(a-\inf a)/A_1,\ f_2=(b-\inf b)/A_2\) into [0,1]. A constant weight needs no label. One allowed orientation choice for each is \(g_i=f_i\) or \(g_i=1-f_i\); each still determines the corresponding target weight affinely with coefficient of magnitude \(A_i\). Nominal masks are \(h_i^0=p_i+\lambda_i g_i\), \(\lambda_i>0\), with residual \(1-h_1^0-h_2^0\). Actual calibration is carried out in the admitted two-parameter **per-mask** family \(h_i=b_i+\ell_i g_i\) with unknown coefficients and actual legal positive probabilities; this restriction is essential for two point row calibrations. Independently certified out-of-family mask deviations can be added in weighted L1 but cannot be presumed absent from finite point count agreements.

Let \(S_i\) denote the de-apertured analytic sum of the two actual signed Airy half-ray germs of tagged label i, and \(S_0\) the ordinary sum of HIT. As in the direct DC formula, \(i[t]S_i=\int\eta h_i m_s^+\,d\nu\) and \(-2[t^2]S_i=\int\eta h_i T_s^+\,d\nu\); the odd optical cusp cancels in this sum. The affine nominal code obtains the target row using \(S_i\) and \(S_0\) with coefficient on \(S_i\) of magnitude \(A_i/\lambda_i\), requiring raw signed jets only through order two. The displacement-only terms above are known. These are identities of the two real half-ray branches of the same actual fields, not new signed-frequency acquisitions or separate photons for ordinary and tagged rows.

For same-source comparison with actual and nominal masks let \(E_i=\int\eta|h_i-h_i^0|\,d\nu\) or a certified upper bound. Applying the nominal coefficient code to the actual science jets changes the directional mean by at most \(A_1R_+E_1/\lambda_1\), and the pre-phase raw second moment by at most
\[
 \mathcal C_{\rm raw}(\lambda_1,\lambda_2)=K_1/\lambda_1+K_2/\lambda_2,\qquad
 K_1=A_1R_+^2E_1,\quad K_2=2A_2R_+E_2 .
\]
For the directional central variance, project the recovered mean to \([-R,R]\), which cannot enlarge its error, and add \(2R\) times mean debit; equivalently replace \(K_1\) by \(A_1(R_+^2+2RR_+)E_1\). Any actual incomplete science-jet estimate needs its own propagated error; no count histograms are assumed to report jets. If using approximants \(v_1,v_2\) rather than exact \(a,b\), use the same construction for these rows and add \(R_+^2\int\eta|a-v_1|+2R_+\int\eta|b-v_2|\) for raw second and \(R_+\int\eta|a-v_1|\) for mean. Thus unbounded ratios may be clipped/approximated with explicit residual if \(\eta\,|a|\) and \(\eta\,|b|\) are integrable; truly invisible selected mass at \(\eta=0\) is outside this claim. No exact direct mask is claimed for nonanalytic target functions if the admissible family is restricted to analytic ones.

## 2. True paid reference confidence and frozen nominal offsets

Use two separately paid registered point reference designs j=0,1 with known true incident spectra \(\nu_j\), absolute effective captures \(c_j=\int \eta K_j\,d\nu_j>0\), and
\[
 m_{ji}=\frac{\int \eta K_j(s)g_i(s)\,d\nu_j(s)}{c_j},\qquad m_{0i}\ne m_{1i}\quad(i=1,2).
\]
These are known rank/contrast assumptions for the actual point rows, not tag capture normalized by a realized number of hits. The same two design exposures can calibrate both mask rows from their actual categorical counts. In design j the raw tag probability is \(B_{ji}=c_j(b_i+\ell_i m_{ji})\). For \(\{j,k\}=\{0,1\}\) put \(L_{ij}(s)=(g_i(s)-m_{ki})/(m_{ji}-m_{ki})\). The actual affine family obeys
\[
 h_i(s)-h_i^0(s)=\sum_{j=0}^1 L_{ij}(s)\,[B_{ji}-B^0_{ji}]/c_j
\]
exactly, \(B^0\) being the calibrated prediction of the **specified frozen** nominal mask. This remains true for an inverted feature; a very small point spectral contrast can make the barycentric weights large. The two finite references cannot certify arbitrary analytic off-family components even if their law matches exactly; for example a small \(x(1-x)\) perturbation vanishes at both pure endpoint colors.

Pay \(N_j\) fixed true independent point incidences, one exhaustive multinomial per design, and report raw proportions \(\widehat B_{ji}\) including all true MISS in the denominators. Scalar Hoeffding and the union over four estimates give, simultaneously with probability ≥\(1-\omega\), \(|B_{ji}-\widehat B_{ji}|\le r_j=\sqrt{\log(8/\omega)/(2N_j)}\), without independence among labels on one photon. Accordingly
\[
 E_i\le \sum_{j=0}^1 W_{ij}\,[r_j+\rho_{ji}],
 \qquad
 W_{ij}=c_j^{-1}\int\eta\,|L_{ij}(s)|\,d\nu,\qquad
 \rho_{ji}=|\widehat B_{ji}-B^0_{ji}|.
\]
The frozen nominal is not automatically centered in the point confidence set. Before seeing outcomes, optimize against declared same-menu limits on \(\rho_{ji}\) and verify those limits afterwards; if a frozen residual fails its limit, use the actual larger bound or hold. The design optimization below therefore treats the predeclared \(E_i\) bound as fixed, rather than asserting residuals are independent of changing optics. All point counts and any extra calibration needed to qualify \(K_j,\nu_j,\eta,d\) are separate from science. If paid point exposure costs are \(C=\sum_j c^{\rm cost}_jN_j\), for fixed \(\lambda\) the statistical part of the bound is \(\sqrt{\log(8/\omega)/2}\sum_j D_j/\sqrt{N_j}\) with \(D_j=\sum_i (K_i/E_i)\,W_{ij}/\lambda_i\) (use the known factors \(K_i/E_i\) directly even if \(E_i=0\)). Its continuous conservative cost optimum is
\[
 \sqrt{\log(8/\omega)/2}\,
 \frac{\big(\sum_j(c_j^{\rm cost})^{1/3}D_j^{2/3}\big)^{3/2}}{\sqrt C},
 \qquad N_j\ \propto\ (D_j/c_j^{\rm cost})^{2/3},
\]
by Hölder; feasible positive integer counts can be rounded up with their actual cost. This optional step optimizes only the stated scalar **calibration** certificate at fixed design, not a full inferential or photon-risk criterion.

## 3. Exact probability-cap optimization inside this direct family

Let true tag margins obey \(h_i\ge p_->0\), \(h_1+h_2\le p_+<1\). For nominal choose the minimal intercepts \(p_i=p_-\): larger intercepts spend cap but do not improve the above nominal target coefficients or predeclared Hoeffding envelopes. The exact pointwise nominal feasible amplitudes are
\[
 \lambda_1g_1(s)+\lambda_2g_2(s)\le B:=p_+-2p_-\quad\forall s.
\]
If a known deterministic physical sup-error envelope \(\|\Delta h_i\|_\infty\le\epsilon_i\) must protect **every** actual perturbation, choose \(p_i=p_-+\epsilon_i\) and replace \(B\) by \(p_+-2p_--2(\epsilon_1+\epsilon_2)>0\). This is exact for independent pointwise-box deviations (or conservative if they are more structured); the weighted count-confidence L1 bound alone is not the sup protection. No negative or hidden fourth tag is used: residual and true MISS stay actual physical categories.

For fixed certified positive \(K_1,K_2\), set \(q=\lambda_2/\lambda_1>0\) and \(F(q)=\sup_{s\in J}\{g_1(s)+qg_2(s)\}\). The gain×residual objective for a prescribed orientation is minimized by
\[
 \min_{q>0}\frac{F(q)}B(K_1+K_2/q),
 \qquad \lambda_1=B/F(q),\quad \lambda_2=qB/F(q).
\]
This is exact since the objective decreases along each feasible radial scaling. \(F\) is continuous (indeed Lipschitz) and \(F\ge\max(1,q)\), so the minimum exists away from 0 and infinity. The positive feasible set is convex and the original objective strictly convex, yielding a unique optimal amplitude vector for the chosen orientation. One may enumerate the four fixed orientation choices. This is not an optimization over other feature bases, spectra, shot protocols, nuisances or arbitrary optical masks.

**Fixed-physics orientation counterexample to a slope-only rule.** Let \(x=(s-l)/(u-l)\), \(a=a_0+A_1 x\) with \(a_0\ge1\), choose \(\tau=1,\eta=1/a\), and set the same calibrated directional phase \(e\cdot d=(b_0+A_2(1-x)^2)/a\), \(A_1,A_2>0\). The independent nonconstant target features are \(f_1=x,\ f_2=(1-x)^2\). Use the same two actual pure endpoint point reference groups at calibrated poses and the same true counts in both designs. For either orientation the group feature means are 0 and 1 for each tag (possibly reversed); the interpolation weights \(L_{ij}\) and certified calibration factors for the same frozen raw-residual limits do not change under complementing the feature. Thus K may be held fixed while comparing legal allocations using the same physical target and known point state.

Taking \(g_1=x,g_2=(1-x)^2\), the convex-in-x function \(x+q(1-x)^2\) peaks at an endpoint, so \(F(q)=\max(1,q)\). Both amplitudes can take B and the optimum is \((K_1+K_2)/B\). Taking instead \(g_2=1-(1-x)^2\) preserves the target span, individual feature ranges, and calibration row gains, but both masks now peak at the same endpoint, so \(F(q)=1+q\); the optimum becomes \((\sqrt{K_1}+\sqrt{K_2})^2/B\) by the usual square-root allocation. The gap \(2\sqrt{K_1K_2}/B>0\) is from pointwise positive allocation geometry, not inferred shot noise or a change of target. Optimizing maximum individual slope or using a sum-of-amplitudes cap without checking actual feature co-peaking can thus give the wrong deterministic choice.

## 4. Exact scope

For arbitrary 2D phase, reconstructing a full true target tensor by **only direct rows** generally needs \(a,ad_1,ad_2\), potentially three independent weights modulo the ordinary constant. Two tags can span at most two such nonconstant directions. For example \(a\propto s,\ d=(s,s^2)\) gives independent s,s²,s³ modulo constants. This does not obstruct full-law confluence/cross-jet or other calibrated measurement designs; it only limits this direct construction. If the three rows already lie in the same two-feature span, apply the known coefficients separately to axes/diagonal and propagate their gains. No practical dose, full-source minimax result, instrument feasibility, external data, search, run, or repository edit.
