# Affine versus quadratic one-tag designs: actual positive-pair KL ordering reverses

**Archive v119 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author candidate, 2026-12-24. Static proof only. The scope is two fixed calibrated conditional HIT masks in the known clear-Airy two-target fixture, at the same actual pose law and true incidence. The result is a pairwise statistical observation, not a minimax comparison, hardware claim, or run. Independent mathematical and physical audits requested.

## 1. Shared model and exact counts

Take the exact prior in optics_clear_Airy_known_eta_two_target_covariances_one_full_field_tag_vs_three_direct_HIT_scores_exact_contrast_20261224.md: true cutoff \(\kappa\) uniform [1,2], reciprocal \(s=1/\kappa\in[1/2,1]\), \(q(s)=s^{-2},\eta(s)=s,w=q\eta=s^{-1}\), zero displacement and known normalized clear-disk PSF and centered native positive square. Both target densities relative to q, \(\tau_1=(8/3)s^3\) and \(\tau_2=(24/7)s^4\), have unit mass. Their throughput ratios are \(a_1=(8/3)s^2,a_2=(24/7)s^3\). The unknown source is a unit nonnegative compact spatial probability law at every color, with common fixed disk support K containing a strict interior reserve for a smooth radial positive baseline. The actual design is the same fixed iid pose probability \(\lambda\) on a compact square D with positive density on its nonempty interior.

Compare \(h_A=s/2\) and \(h_B=s^2/2\), with true output T (tagged HIT), O (remaining HIT), and pooled MISS (including efficiency rejection). The masks and their residuals are positive conditional probabilities throughout the fixed band. Every output is a single categorical observation per true incidence, with identical spatial PSF and aperture for both HIT labels. There is no extra color record or measurement.

Both one-tag designs identify both exact target covariances in the broad prior. For A the audited affine-mask leading space uses the removable signed Airy combination for \(s^3\). For B the ordinary signed average and spectral odd branch already provide rows \(s^2,s^3\) from the tagged field alone, with the usual known conditional unit-mass correction for its raw second moment. The ordinary untagged positive-pair alias in the preceding exact proof changes both covariances, so zero tags fail in this prior. Consequently the exact added-label count is one for each. This does not compare statistical conditioning of their two coefficient-extraction procedures.

By the independent common-pose garbling lemma in optics_clear_Airy_known_eta_two_target_one_affine_tag_vs_three_direct_scores_no_common_pose_state_independent_record_garbling_20261224.md, any source-state-independent category channel at the same pose must preserve true HIT/MISS and act by a stochastic matrix on the conditional HIT probabilities. A binary stochastic relabel therefore has \(h'=u+(v-u)h\) with constants \(u,v\in[0,1]\) (these may be chosen at each given pose). Neither \(s^2/2\) is affine in \(s/2\), nor vice versa, on a genuine interval. Hence no such channel in either direction. Simply introducing coordinate \(\widetilde s=s^2\) does not make the optical experiments affine-equivalent as the fixed transfer is then \(H(|k|\sqrt{\widetilde s})\), and the calibrated density and efficiency transform too. The experiment and true physical color relation have not changed.

The stronger assertion below is that **on this same fixed common prior and pose square there exist two pairs of actual positive sources, each pair differing in both target covariances, for which the one-incidence KL ordering strictly reverses**. In fact, the ratio of the larger to the smaller KL can exceed an arbitrary fixed finite number by making the added target contrast small. Each resulting pair is fixed, independent of the sample size.

## 2. Polynomial spectral nulls which distinguish the marked fields

Use \(D_s=\partial_s\), real \(r=|k|>0,z=r^2,Q=1-zs^2\) and the actual clipped transfer \(H(sr)\), where
\[
 H(y)=\frac2\pi(\arccos y-y\sqrt{1-y^2})\quad (0\le y\le1),\qquad H(y)=0\quad(y>1).
\]
On the transmitting side \(Q>0\),
\[
 H_s'=-\frac{4r}{\pi}Q^{1/2},\quad
 H_s''=\frac{4r}{\pi}zsQ^{-1/2},\quad
 H_s'''=\frac{4r}{\pi}zQ^{-3/2}.
\]
Define \(c_r=4r/\pi\) and the two polynomials
\[
 A(s,z)=zs(4-3zs^2),\qquad B(s,z)=-6+19zs^2-12z^2s^4.
\]
By the product rule,
\[
 (Q^{3/2}/c_r)D_s^3 H_s=z,\quad
 (Q^{3/2}/c_r)D_s^3(sH_s)=A,\quad
 (Q^{3/2}/c_r)D_s^3(s^2H_s)=B.
\]
In the last row the numerator is \(zs^2+6zs^2 Q-6Q^2\). Primes on A,B,Q below mean s derivatives.

For \(J=A\) or B, define the order-five polynomial differential operator by its expanded expression
\[
 \mathcal P_{J,z}
 =Q^5\left[
 Q^2J'D_s^5
 +(3QQ'J'-Q^2J'')D_s^4
 +\left((\tfrac32 QQ''+\tfrac34(Q')^2)J'
                 -\tfrac32 QQ'J''\right)D_s^3
 \right].
\]
On \(Q>0\), this equals \(Q^7 Q^{-3/2}(J'D_s^2-J''D_s)(Q^{3/2}D_s^3)\) by differentiating \(Q^{3/2}\). The expanded expression, with polynomial coefficients in s,z, is the definition on all physical s. Then
\[
 \mathcal P_{A,z}H_s=\mathcal P_{A,z}(sH_s)=0,\qquad
 \mathcal P_{B,z}H_s=\mathcal P_{B,z}(s^2H_s)=0
\]
on the transmitting side, since the inner transformed functions are constants in s or the designated J. On that side the off-mask responses are
\[
 \mathcal P_{A,z}(s^2H_s)=c_r Q^{11/2}(A'B''-A''B'),\quad
 \mathcal P_{B,z}(sH_s)=-c_r Q^{11/2}(A'B''-A''B').
\]
These are not identically zero: \(A'B''-A''B'=152z^2+O(z^3)\) uniformly on the compact s interval (use \(A'=4z-9z^2s^2,A''=-18z^2s,B'=38zs-48z^2s^3,B''=38z-144z^2s^2\)). Therefore for one fixed sufficiently small r>0, all colors are active and the displayed cross responses have strict opposite signs.

The polynomial identities annihilating the two designated rows extend to the **actual clipped** transfer on the whole positive real s interval in the distributional sense. There is nothing on the extinct side. At the outgoing edge \(s_*=1/r\), each \(s^jH_s,\ j=0,1,2\), has a positive-side \(3/2\)-power expansion in \(s_*-s\) times a smooth analytic factor; its m-th ordinary derivative on the active side is \(O((s_*-s)^{3/2-m})\). All coefficient terms of the expanded operator have at least the common factor \(Q^5\). To test any kth derivative term, \(k\le5\), against a smooth compact test, integrate by parts on the active interval ending at \(s_*-\delta\) and let \(\delta\downarrow0\). The kth-derivative integrand after multiplication by its coefficient is locally integrable, with exponent at least \(5+3/2-k\ge3/2\). Every outgoing boundary term involving the mth ordinary derivative and \(k-1-m\) derivatives of the coefficient times test is \(O(\delta^{3/2-m+5-(k-1-m)})=O(\delta^{15/2-k})\), which vanishes. Thus the distributional result is exactly the classical active expression extended by zero, and no spurious boundary term occurs. At r=0 the expanded operator is identically zero, since \(A',A'',B',B''\) all have a factor z. The same factor also ensures the expanded operator is zero at z=0 algebraically. These are physical clipped identities, not just a formally continued central branch.

## 3. Compact positive source lifts: exact hidden contrast in one design, visible in the other

Choose a fixed smooth nonnegative nonzero spectral bump \(b\) compactly supported in the interior of [1/2,1]. For \(J=A,B\) write the formal transpose (w.r.t. \(ds\))
\[
 \mathcal P_{J,z}^{\rm t} b=\sum_{\ell=1}^{L_J} z^\ell f_{J,\ell}(s),
\]
where the finite coefficients are smooth compactly supported on the same strict interior, since the operator is polynomial in z and has no z^0 term. Repeated integration by parts is justified by the edge discussion and the compact test. Choose a smooth even compact spatial unit bump \(\chi\) well inside the common disk reserve and \(P_x=\partial_{x_1}^2-\partial_{x_2}^2\). Form the signed conditional perturbations
\[
 F_{J,s}(y)=w(s)^{-1}\sum_{\ell=1}^{L_J}
       f_{J,\ell}(s)(-\Delta_y)^\ell P_x\chi(y).
\]
They are bounded on the compact source region (fixed finite spatial derivatives, positive w and compact spectral coefficients). Each has zero conditional mass, first moment and second tensor, since all terms have spatial derivative order at least four. Fix a common smooth radial normalized baseline density \(\mu_0\) with a positive floor on the support of all these perturbations, strictly inside K. For sufficiently small fixed \(\epsilon>0\), the two densities \(\mu_0\pm\epsilon F_{J,s}\) are nonnegative, normalized and supported in K uniformly in s. They share centroids and target covariances, as is also required by the full-law recovery in each design.

In the physical Fourier convention \(e^{-ik^\top y}\), write \(g(s)\) for an optical spectral row, including 1 for ordinary HIT, s or s² for twice tagged HIT. The signed source difference before multiplying by the square transfer has spectrum
\[
 2\epsilon\,\widehat{P_x\chi}(k)
        \int b(s)\mathcal P_{J,z}(g(s)H_s)\,ds,\qquad z=|k|^2 .
\]
Thus the ordinary fields agree for both J; the T fields also agree exactly for the matching design J (g=s if A, g=s² if B), as do residual O and pooled MISS. The other design has nonzero Fourier contrast by the strict-sign cross response above: choose sufficiently small positive r along the first coordinate axis so \(\widehat{P_x\chi}(r,0)=-r^2\widehat\chi(r,0)\ne0\) and the known square transfer is nonzero (continuous and positive at k=0). The fixed nonnegative b yields a nonzero integral. In either other design the tagged row has a harmless factor 1/2. The actual spatial tagged-HIT contrast is consequently a nonzero real analytic square-mean field, and cannot vanish on any open two-dimensional fitting patch. In particular its squared L²(\(\lambda\)) integral on the fixed D is strictly positive. This does not use a direct observed Fourier sample.

## 4. Add a true joint target change and compare actual one-record KL

For \(J=A\) or B, replace the above pair by
\[
       \mu_{J,s}^{\pm}=\mu_0\pm(\epsilon F_{J,s}+\delta P_x\chi),\qquad \delta>0 .
\]
The new common spin term is independent of s. Choose \(\epsilon\) fixed with strict positivity reserve and then \(\delta\) sufficiently small to preserve the same reserve. Conditional masses and means remain unchanged. For both targets the raw and central covariance shifts in the two worlds are respectively \(\pm2\delta\,\operatorname{diag}(1,-1)\), since each \(\tau_i\) has normalized incident mass and the null part has zero second moments. Thus both target covariances differ by \(4\delta\,\operatorname{diag}(1,-1)\), nonzero for every fixed positive \(\delta\). They remain positive for small \(\delta\); if desired the two selected covariances in each world even agree and have a common determinant-one SPD intrinsic-isotropic pullback as in the preceding ordinary-alias proof. No radial per-color assumption is needed. This is a fixed positive pair after the amplitude choice, not a sequence of shrinking target gaps with n.

For each calibrated design \(R=A,B\) let \(\mathsf P_R^{\pm}\) be the actual law of one logged pose and T/O/MISS mark for the corresponding pair, and let \(\mathcal K_R=D_{\rm KL}(\mathsf P_R^+\|\mathsf P_R^-)\). The KL uses natural logarithm and is the integral of conditional three-category KL against the common true design \(\lambda\). Uniform positive floors for these categories hold for every admitted source on the compact fixture: the fixed positive-area square integral of the normalized nonzero real analytic PSF is strictly positive at every color and allowed position/pose, even though the intensity may have Airy ring zeros. Continuity and compactness give a positive minimum. Both conditional tag and residual probabilities, and \(\eta\), have positive minima. Pooled true MISS is bounded below by \(\int q(1-\eta)>0\) (known here), independently of pose. Thus there is a constant \(p_*>0\) valid for all actual categories of both designs.

For the matching J design that hides \(F_{J,s}\), the actual full categorical probability contrast comes only from the common \(\delta\)-term. Its absolute value in each coordinate is at most \(2\delta\|P_x\chi\|_1\): HIT weights \(\eta h,\eta(1-h)\) and square probability are at most one and \(\int q=1\); MISS is minus the total-HIT contrast, so the same bound applies directly to the total-weight row. The elementary categorical inequality \(D_{\rm KL}(p\|q)\le\sum_i(p_i-q_i)^2/q_i\) then gives
\[
          \mathcal K_J\le C_{\chi,p_*}\delta^2 ,
          \qquad C_{\chi,p_*}=12\|P_x\chi\|_1^2/p_*.
\]
For the other design write the actual tagged-row contrast at \(\delta=0\) as \(f_{J,\mathrm{vis}}(x)\), and \(d_J=\|f_{J,\mathrm{vis}}\|_{L^2(\lambda)}>0\), already fixed by \(\epsilon,b,\chi\), the optics and pose law. The added spin term changes its L² norm by at most \(2\delta\|P_x\chi\|_1\). Choose \(\delta\) small enough that this is at most \(d_J/2\). By the categorical entropy Bregman identity (Hessian of \(\sum p_i\log p_i\) is \(\operatorname{diag}(1/p_i)\succeq I\) along the strictly positive segment), the conditional KL is at least \((1/2)\sum_i(p_i-q_i)^2\). Therefore
\[
                 \mathcal K_{R\ne J}\ \ge\ d_J^2/8 .
\]
For any fixed \(M>1\), choose one strictly positive \(\delta\), within the common positivity reserves and satisfying \(2\delta\|P_x\chi\|_1\le\min(d_A,d_B)/2\) and \(C_{\chi,p_*}\delta^2<\min(d_A^2,d_B^2)/(8M)\). Possible since both d_J are positive. The A-hidden pair then has \(\mathcal K_B>M\mathcal K_A\); the B-hidden pair has \(\mathcal K_A>M\mathcal K_B\). In both examples the smaller KL is strictly positive as well, since equal actual marked laws would contradict exact identification of the distinct target covariances. The same \(\delta\) gives the same covariance contrast in both pairs and both target rows. Product iid n-record KL simply multiplies each one-record KL by n; no extra true incident opportunities are charged. This is a symbolic pair-dependent divergence comparison, not an evaluated numerical KL or a uniform fixed nonzero target gap as M increases.

These reverse inequalities for **different admitted pairs**, together with the common-pose relabel obstruction, distinguish equal exact target recoverability from comparative statistical information. They do not bound or order broad minimax RMSE, declare one design optimal, settle all possible decision equivalences or arbitrary joint transformations, or compare physical hardware. They also do not contradict the separate sharper finite-jet extraction for the quadratic tag. No execution.
