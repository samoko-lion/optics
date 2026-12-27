**New recovery-stage document, independently statically audited; not an original historical byte stream.** Two fixed independent known analytic masks and analytic target rows, finite determinant-order descent gives six-dimensional unique confluent leading weights, exact iff under physical reserve; generic independent DC span, dependent fixed polynomial 1,s,s² grows to Π5 from Π3; all-law compact positive aliases outside. No freely redesigned mask minimum, arbitrary nonanalytic, hardware or noise.

# Two known analytic spectral masks: exact full-law criterion by confluent leading weights

**Analytic theorem candidate, pending independent audit.** On one connected fully variable Airy band, two fixed independent analytic spectral masks admit an exact target-specific full-law criterion. In the ordinary nondegenerate case it is just the six familiar low-DC weights. When those weights are dependent, a finite confluent elimination gives the replacement space. The replacement is necessary as well as sufficient for the broad analytic-target class, via an exact common optical null. The theorem is for known efficiency and masks, not a claim about physically realizing an arbitrary chart, an arbitrary rough spectrum, or finite-dose conditioning.

## 1. Observation model and the criterion

Use reciprocal cutoff \(s\in J=[\ell,u]\subset(0,\infty)\) of positive length, actual known normalized clear Airy and a registered translated square. The known true incident density \(q_s>0\) and scalar \(0<\eta\le1\) are continuous with positive floors, \(w=q_s\eta\). The known signed shift \(d(s)\) is bounded continuous, and \(Y=X+d(s)\) is the spatial position before Airy blur. The true post-shear/pre-phase conditionals X have unit mass per color, are independently variable in a broad compact class, and admit the same strict local positive shape/target/pullback reserves as in the one-mask theorem. For a normalized target weight \(\tau\), write \(a=\tau/\eta\), and assume \(a,ad_1,ad_2\) real analytic on a neighborhood of J. No spectral analyticity is required of the conditional spatial densities or of \(q_s,\eta\) separately. Shear uses strictly positive intrinsic isotropy for this selected weighting only.

Let \(h_1,h_2\) be known real analytic masks on a neighborhood of J, with \(h_i\ge0,\ h_1+h_2\le1\). Assume \(1,h_1,h_2\) linearly independent as functions on J; if dependent the exact categorical means reduce to the ordinary or known-one-mask case (an affine recentering and positive rescaling may define that remaining mask). At each true incident there is one category: hit with label 1 or 2, residual hit, or true pooled MISS. A color-only label does not alter the spatial transfer, phase, or efficiency at fixed s. The pooled total and label fields give real weights \(1,h_1,h_2\) under the same true-incidence normalization. A detector or private setting that changes the law is not this receiver. Exact mean fields of the actual categories are given on a nonempty real open 2D registered patch.

Near \(z=0\) define
\[
 V_z(s)=\int_0^s\sqrt{1-zv^2}\,dv
       =s-\tfrac16zs^3-\tfrac1{40}z^2s^5-\cdots .
\]
Use the six analytic functions of s,z
\[
 {\cal B}_z=(1,V_z,h_1,h_1V_z,h_2,h_2V_z).
\tag{1}
\]
Apply the following exact operation until their leading values at \(z=0\) are independent: choose a real constant linear dependency of the leading functions, use an invertible constant row replacement to put that relation into one of the nonconstant slots, then divide that slot by z. The first row 1 can always be kept. The result \({\cal G}_z=(1,G_1(s,z),\ldots,G_5(s,z))\) is analytic near \(z=0\) on the compact spectral band. Set
\[
 {\cal W}_h=\operatorname{span}_{\mathbb R}\{G_j(s,0):j=0,\ldots,5,\ G_0=1\}.
\tag{2}
\]

**Theorem.** Elimination terminates in finitely many steps and \({\cal W}_h\) is independent of the choices. The selected true central covariance (and physical shear under the above isotropy model) is exactly identified iff \(a,ad_1,ad_2\in{\cal W}_h\). When the ordinary Wronskian of \(1,s,h_1,sh_1,h_2,sh_2\) is not identically zero, no elimination is required and \({\cal W}_h\) is exactly their ordinary low-DC span. The procedure defines a fixed-mask spectral span, not the minimum over arbitrary redesigned masks. No upper on the number of elimination steps, robustness to mask error or sample rate is claimed.

## 2. Why regularization terminates: separated artificial branch points

Choose six distinct evaluation nodes \(s_i\) in the interior of J so that the \(3\times3\) matrix of \(1,h_1,h_2\) is nonsingular on each of two disjoint triples. This is possible because three independent analytic functions stay independent when restricted to any real open subinterval; if three-point evaluations never spanned, a constant linear combination would vanish there. These nodes are only proof devices, not spatial/spectral observations or a proposed optical experiment.

The determinant of the six columns from (1) evaluated at these nodes expands as a real linear combination of the products \(\prod_{i\in S}V_z(s_i)\), \(|S|=3\). The coefficient for one of the two triples is, up to sign, the product of the two nonsingular mask determinants, so is nonzero. Products of distinct subsets of these V functions are linearly independent as germs in z. To check this, order the distinct branch points \(z_i=s_i^{-2}\). At the first branch, write any proposed zero relation as \(A(z)+V_z(s_i)B(z)=0\), with A and B analytic across that location because they use only the later-branch factors. On the real approach from below,
\[
 V_z(s_i)=\frac{\pi}{4\sqrt z}-(1-z/z_i)^{3/2}C_i(z),
\]
where \(C_i\) is real analytic near \(z_i\) and \(C_i(z_i)>0\). This follows by substituting \(v\sqrt z\) in the integral and taking the last short segment of \(\int_0^1\sqrt{1-v^2}\,dv\); the first term is analytic locally since \(z_i>0\). If B is not identically zero near \(z_i\), its finite integer vanishing order cannot remove this half-integer branch. Thus B and then A vanish as germs. Repeat separately on those two identities at the earliest remaining branch in each. This leaves all scalar subset coefficients zero. The induction uses only real analytic continuation up to the first branch of the *remaining* subset, never the unknown science field through an Airy cutoff.

Consequently the six-node determinant is a nonzero analytic function near zero, of finite vanishing order. Each elimination step keeps every function analytic, since the selected constant term vanishes identically for all s, and lowers this determinant order by exactly one. The process must stop with independent leading functions (a zero-order nonzero evaluation determinant guarantees this, though one can stop earlier when different evaluations certify independence). For uniqueness of the resulting subspace, two such terminal lists are related by an invertible meromorphic-in-z transformation (both obtained from the same list). Evaluate at six nodes where one terminal list is independent at z=0: the transformation expressing the other through that list is analytic there by matrix inversion. Reversing the argument shows its inverse analytic as well. Therefore their leading spans agree. The claim about the ordinary Wronskian uses the analytic Wronskian criterion: functions are independent iff their Wronskian is not identically zero. One proof is triangularize their Taylor series at a fixed interior point into distinct leading powers, then the leading derivative determinant is a nonzero Vandermonde in the orders. This criterion allows isolated Wronskian zeros.

## 3. Sufficiency: these are actual reachable first and second source moments

For a fixed spatial unit direction e and signed radial frequency t, set \(z=t^2\) and \(\Phi(t,s)=\mathbb E(e^{-it e^\top Y}\mid s)\). Exact patch equality determines global means by common optical bandlimitedness, followed by division of the square transfer only near DC where nonzero. The positive and negative real rays determine the two analytic germs with factors \(1\mp Ct V_z(s)\), \(C=4/\pi\), for each \(g=1,h_1,h_2\). Their half-sum and appropriately divided signed difference yield exactly
\[
 E_g(t)=\int_J wg\Phi(t,s)\,ds,\qquad
 U_g(t)=\int_J wgV_z(s)\Phi(t,s)\,ds .
\]
Thus the six observed germs correspond to the list (1). Perform the constant row replacement and removable divisions by \(z=t^2\) on the **germs**, which are exact; the resulting germ for every j is \(\int_J wG_j(s,t^2)\Phi(t,s)\,ds\). If \(G_j(s,z)=b_j(s)+zc_j(s)+O(z^2)\), its first derivative is the source centroid moment with weight \(b_j\); its second derivative is the negative directional shifted second moment with that same weight plus \(2\int_J wc_j\). The latter is known source-independently because each conditional mass is one and \(\eta,q_s\) are known. No Airy spatial second moment, unknown-efficiency correction, or noisy analytic extrapolation is used. Axes and a diagonal give the tensor.

For a passing target recover the true selected moments with
\[
 m_\tau=\langle a\widetilde m\rangle-\langle ad\rangle,\quad
 S_\tau=\langle a\widetilde N\rangle
       -\langle\widetilde m(ad)^\top+(ad)\widetilde m^\top\rangle
       +\langle a dd^\top\rangle,\quad
 \Sigma_\tau=S_\tau-m_\tau m_\tau^\top,
\]
where the tildes are conditional preblur Y moments and \(\langle v\rangle=\int_J wv\). There is one final global centering using the specified target normalization. This explains why ai-dependent known phase cross weights, not phase alone, enter the criterion.

## 4. Necessity: a polynomial-in-spatial-frequency common null with exactly this DC space

Put \(z=|k|^2\), \(G=1-zs^2\). On the transmitting side \(V_z'=\sqrt G\); for \(j\ge1\) the rational \(R_j=V_z^{(j)}/V_z'\) has denominator dividing \(G^{j-1}\), since \(R_1=1\) and \(R_{j+1}=R_j'-(zs/G)R_j\). For \(i=1,2\) put \(T_{i,j}=\sum_{\ell=1}^j {j\choose \ell} h_i^{(j-\ell)}R_\ell\). Form the five-row cofactor operator with derivative columns \(j=1,\ldots,6\), using rows
\[
 (R_j),\quad (h_1^{(j)}),\quad (T_{1,j}),\quad (h_2^{(j)}),\quad (T_{2,j}).
\]
Use signed column cofactors for coefficients of \(\partial_s^j\) and multiply all by \(G^{21}\). This specifies a real polynomial in z with analytic-in-s coefficients: three rows have denominators each dividing \(G^5\), so every term retains at least \(G^6\). This cofactor annihilates each of the original functions in (1) on \(G>0\), because their derivative rows are obtained from the rational rows by multiplying the three V-type rows by \(V_z'\) and, for \(h_iV_z\), adding \(V_z\) times the corresponding \(h_i\) derivative row. It also kills 1 (no zeroth derivative term). Consequently it kills the actual transmitting \(H_s=1-C\sqrt z\,V_z(s)\), \(h_1H_s,h_2H_s\) for each fixed physically positive z.

Let \(p\) be the number of elimination steps in Section 2. The cofactor of the actual five derivative rows of (1) is a nonzero constant times \(z^p\) times the cofactor of the terminal derivative rows: quotienting the full row operation by the unchanged constant row has determinant equal to a nonzero constant times \(z^{-p}\). The cleared rational-row cofactor is the actual-row cofactor times \(G^{21}(V_z')^{-3}\), a factor analytic and nonzero at \(z=0\) with value one. Thus each cleared coefficient vanishes to order at least p in z **identically in s** and, being a polynomial in z, divides exactly by \(z^p\) as a polynomial. Denote the divided order-at-most-six operator by \(M_z\). At zero it is the terminal derivative cofactor up to a nonzero constant. The terminal leading functions are independent and include 1, so their Wronskian, which is the order-six leading coefficient up to sign, is not identically zero. Where it is nonzero, ordinary regular ODE uniqueness gives \(\ker M_0\) exactly their six-dimensional span. There was no division by the leading coefficient in the globally defined optical annihilator.

At each \(z>0\) the division by \(z^p\) leaves at least \(G^6\) at any moving transmitting edge. The physical Airy function and its mask product are an inner distance to the \(3/2\) power times a smooth factor, extended by zero outside. Integrating against the transposed test, threshold boundary products for \(j\le6\) vanish with order at least \(6+5/2-j>0\); the interior terms containing derivatives of the truncated Airy function are integrable after the clearing. Thus \(M_z(gH_s)=0\) distributionally for \(g=1,h_1,h_2\) on the spectral band, including if a threshold lies within it. At \(z=0\) this follows directly from the polynomial coefficient limit. No known-source continuation is used to construct a null across the edge.

Suppose an analytic required row u is outside \({\cal W}_h\). Then \(M_0u\not\equiv0\): otherwise, on a regular interval u is a fixed combination of the leading analytic kernel functions, and analytic identity continues that same combination across any isolated Wronskian zeros to J. Pick a real smooth spectral test b supported in a small regular interval where \(\int b M_0u\ne0\). Write \(M_z^{\mathrm t}b=\sum_j c_j(s)z^j\) and use the held true density perturbation
\[
 \psi_s(x)=\frac1{w(s)}\sum_j c_j(s)(-\Delta_x)^j P\chi\big(x-(x_0-d(s))\big).
\]
As before, P is a real spatial dipole or trace-free quadrupole, \(\chi\) is centered even compact smooth of mass one, and the local positive reserve admits the common phase-realigned center. The actual full law increment for weight g at frequency k is proportional to
\(\int_J gH_s M_z^{\mathrm t}b=\int_J M_z(gH_s)b=0\), and each conditional mass is unchanged. This holds for every pose and all exclusive HIT probabilities plus true MISS. The coefficient \(c_0=M_0^{\mathrm t}b\) is the only term that changes moments through order two.

If a fails, the trace-free quadrupole gives a true nonzero covariance gap proportional to \(\int a c_0\) at unchanged centroid. If a passes but ad fails, choose b so \(v=\int ad\,c_0\ne0\); \(\int a c_0=0\). Use the dipole perpendicular to v, giving unchanged true aggregate centroid and a nonzero trace-free symmetric covariance update proportional to \(ev^\top+ve^\top\). Bounded perturbations on the strict baseline give normalized nonnegative compact sources; equal traces and distinct positive tensors produce different actual determinant-normalized SPD shears by the admitted isotropic-target pullback. The same independently matched point law can be held fixed. This consequence depends on the stated broad variable-profile prior and analytic target rows, not just a failed fit of weights at isolated points.

## 5. Minimal polynomial menu and count boundaries

The linearly independent polynomial menu of minimal maximal degree with two additional masks spans \(1,s,s^2\). It is legal to take \(h_1=\epsilon s,\ h_2=\epsilon s^2\) on \([1/2,1]\) with \(0<\epsilon<1/3\) and a positive residual. Its low-DC span is \(\Pi_3\). For the leading space, the held signed-germ reductions give new weights \(s^3,s^4,s^5\) in addition to \(1,s,s^2\). Specifically, using \(\alpha_1=-1/6,\alpha_2=-1/40\), \(R_3=(U_1-E_s)/(\alpha_1 z)\) and \(R_4=(U_s-E_{s^2})/(\alpha_1 z)\) have leading weights \(s^3,s^4\). The leading weight of \((U_{s^2}-R_3)/[(\alpha_1-\alpha_2/\alpha_1)z]\) is \(s^5\); \(\alpha_1-\alpha_2/\alpha_1=-19/60\ne0\). These are six independent weights, so the exact full-law space is \(\Pi_5\). Their second derivatives must use the mass correction of Section 3. The known three-tag prefix \(1,s,s^2,s^3\) reaching \(\Pi_7\) is a separate independently checked result; this proof does not claim its generalization to arbitrary higher menus.

For instance fix the incident target \(\tau=1\), \(\eta=(1+\gamma s^5)^{-1}\) with \(\gamma>0\), and known \(d=(\beta s^2/a,\beta s^3/a)\) with fixed small \(\beta>0\). The three target residuals are independent modulo \(1,s\). No single admissible **analytic** known mask can handle these under the broad prior: the audited/constrained one-mask full-law spaces have dimension at most four including \(1,s\), so can add at most two quotient directions. This fixed two-power menu is sufficient in full law but its own low-DC transcript fails. Replacing \(s^5\) by \(s^6\) gives an actual full-law failure still for the fixed two-mask prefix, while the separately checked three-mask prefix passes. These examples are for known efficiency, with physical nonnegative throughput and the same fixed target definition; they are not the held unknown-efficiency calibration lower. There is **no** claimed gap between optimal two-mask full-law design and optimal two-mask low-DC design among all legal analytic masks: e.g. redesign \(1,s^2,s^4\) already spans \(\Pi_5\) at ordinary DC. Any interpretation of a minimum must specify fixed prefix versus free redesign, and whether only DC summaries or whole category fields are observed.

Dependencies: optics_airy_one_known_analytic_mask_full_law_weighted_classifier_20261223.md (same physical class, target moments and threshold construction); optics_airy_one_analytic_tag_joint_alias_analytic_spectral_sources_20261223.md (cofactor method); optics_airy_nested_power_tag_full_law_degree5_6_reciprocal_minima_20261223.md and its independent Instrument audit (nested power check; its unknown-efficiency calibration is not substituted). No optical or numerical run, external instrument evidence, or finite-dose inference.
