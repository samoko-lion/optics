# Hard-annular clear touching: analytic actual color profiles, cubic ambiguity and preserved log moment

**Archival status:** independent mathematical and physical-scope PASS for this stated model and restricted claim. No numerical execution, hardware inference, or unreviewed extension.

**Author analytic scope corollary, independent review required.** Directly checks the accepted hard-annular mixed-branch Green cubic construction, for every fixed clear-touching geometry, not just simultaneous clear/cross contact. The cross square-root derivative is eliminated in the differential operator; it does not force the constructed cubic source coefficients to have fractional endpoint regularity. No numerical work, practical contrast, or finite-dose claim.

## 1. Model and claim

Fix known normalized real concentric hard annulus \(D_1-D_\rho\), \(0<\rho<1\), reciprocal outer cutoff \(s\in[L,U]\subset(0,\infty)\), known normalized positive incident \(q\) continuous through the closed band, unit efficiency and zero chromatic displacement, and clear touching \(\rho U=L\). The known single-pupil physical OTF is
\[
 H_\rho(rs)=[H_c(rs)+\rho^2 H_c(rs/\rho)-2C(rs)]/(1-\rho^2)
\]
with actual clipped clear transfer \(H_c\) and true cross overlap \(C\), not separately observed components. Use the same broad conditional unit compact sky source class admitting a common centered positive baseline reserve through the closed band and necessary support/tensor slack; observe true ordinary registered square HIT and true complement MISS field on open 2D pose patch.

The accepted cubic contact alias remains admissible even under real-analytic **TV-valued** color conditional profiles on the entire closed positive band (when \(q\) itself is positive analytic). Its weighted pair difference \(q(s)(u_s^+-u_s^-)\) is analytic on a neighborhood of the closed band even for merely positive continuous q. It preserves every \(1,s,\log(s/s_{\rm ref})\) raw moment row while changing the cubic row. Thus analytical regularity alone is no basis for recovering cubic at a hard-annular clear contact, regardless of whether the logarithmic row is identified or not for that spectrum. This is not an analytic-source log alias and does not change the separately proved log threshold.

## 2. The actual mixed-branch annihilator has an analytic spectral coefficient choice

Use the accepted mixed scalar operator from optics_annular_pupil_continuum_DC_rows_and_polynomial_annihilator_exact_alias_20261223.md and the separately accepted touching endpoint Green proof optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md. We verify that the operator coefficients and subsequent selected auxiliary can be chosen real analytic throughout the closed band, rather than assuming this from spatial smoothness or from the much simpler phase-core argument.

Let \(z=r^2,\ l=(1-\rho)/2,\ u=(1+\rho)/2\). The derivative branch columns in the accepted construction are
\[
 g_o=(1-zs^2)^{1/2},\quad
 g_i=(1-zs^2/\rho^2)^{1/2},\quad
 g_c=s^{-1}[(1-zs^2/l^2)(1-zs^2/u^2)]^{1/2}.
\]
In the physical cross partial interval the derivative is a constant in \(s\) times that last root (with possible fixed continuation phase); only normalized derivative recursions are used. If \(E(s,z)=s\prod_{e\in\{1,\rho,l,u\}}(1-zs^2/e^2)\), retain every factor even at coincident roots. Each branch logarithmic derivative \(g'/g\) is a rational function with denominators dividing \(E\): the extra \(s^{-1}\) of the cross gives \(-1/s\), the square roots yield denominators of their respective edge factors. The ratios \(g^{(j)}/g\) are obtained recursively from differentiation plus multiplication by \(g'/g\); by induction their denominators can be cleared by \(E^j\) for \(j\le3\). Thus after dividing the first three Wronskian columns by their respective branches, the coefficients in the order-0-through-3 Wronskian acting on a derivative test are rational with a **polynomial** common denominator in \((s,z)\), for example multiplying by a sufficiently large fixed power of \(E\) (power twelve exceeds the row-wise order sum). At \(z=0\) the first two normalized clear columns coincide \((1,0,0,0)^\top\). Every denominator-cleared minor therefore has the polynomial factor \(z\), for all positive \(s\), which is removable by exact division in the polynomial ring. In particular no physical inverse root or dividing by a positive-frequency Wronskian is needed. The resulting normalized operator acting on \(D_s f\), times the accepted edge multiplier \(\prod_e(zs^2-e^2)^5\), has real **polynomial** coefficients in \(s,z\). At DC the denominator/edge factors are nonzero for \(s>0\); the clear-column difference limit and mixed branch yield the derivative basis \(1,s^2,s^{-1}\) with nonzero Wronskian. Consequently its leading coefficient \(c_4(s,0)\ne0\) for all positive \(s\), and \(L_0\) has kernel \(\operatorname{span}\{1,s,s^3,\log(s/s_{\rm ref})\}\). These are exactly the properties required by the accepted Green construction. Multiplication by the retained fifth-order edge factors kills the finite-order distributions at the physical edges, including coincidences, as in the held proof. Such a polynomial clearing is an admissible choice within that proof, not a claimed recovery of a particular historical byte sequence.

The optical branch derivatives can contain fractional endpoint behavior in the *physical extinction variable*, but this has now been removed from the **actual constructed spectral coefficient operator** by rational logarithmic derivatives, common clearing and exact polynomial removable factor. This matters for color analyticity: no square-root branch remains in its source coefficient functions.

## 3. Endpoint Green auxiliary and log preservation

The accepted hard-annular touching Green construction fixes two endpoint functionals: at \(U\), \(B(z)M_{i,c}D_s\); and at \(L\), \(A(z)M_{o,c}D_s/\rho\), with rational \(A,B,M\) regular at \(z=0\) as given in that proof. Their application to the actual optical transfer agrees at every physical radius away from its finite exceptional set because the surviving outer-at-\(U\) and inner-at-\(L\) clear roots and activity flags match exactly when \(U=L/\rho\). The mixed branch derivative is killed locally in each endpoint row. No assumption about the cross **support** overlap/collar is needed.

Triangular inversion of the endpoint Green concomitant for \(L_z\) prescribes the auxiliary \(b_{\rm aux}(s,z)\) endpoint jets through order three at both \(L,U\) as rational functions of \(z\), regular at zero (nonzero DC leading coefficient). Choose the common real polynomial denominator clearing \(D(z)\) normalized at zero \(D(0)=1\). Hermite interpolation of these cleared endpoint values/derivatives, with fixed real \(L,U\), is a polynomial of degree at most seven in \(s\), coefficient-polynomial in \(z\). Thus with the polynomial \(L_z\) choice above,
\[
 F(s,z)=L_z^*b_{\rm aux}(s,z)=\sum_{m=0}^M f_m(s)z^m
\]
has real polynomial coefficients in \(s\) (real analytic on the entire closed band even if one uses a simpler rational analytic coefficient choice). Green cancellation and continuity at the finite exceptional radii give the already accepted actual null \(\int_L^U H_\rho(rs)F(s,r^2)ds=0\) for every \(r\). No spectral atoms appear. The accepted DC cubic contrast is
\[
 \int s^3 f_0(s)ds=54(\rho^{-2}-1)(1+\rho^{-1})/(UL)>0,\qquad
 \int f_0=\int s f_0=0.
\]
It is important that the actual log moment also vanishes. The mixed DC operator kills \(\log(s/s_{\rm ref})\). In the two prescribed boundary rows the DC operator \(M_{i,c}=M_{o,c}=M_0=-s^{-1}D_s^2-2s^{-2}D_s\) acts on the first derivative of the test. Since \(D_s\log(s/s_{\rm ref})=1/s\), one has \(M_0(1/s)=-2/s^4+2/s^4=0\) at both endpoints. Hence their individual log Green values are zero and, by the exact DC Green identity,
\[
 \int_L^U \log(s/s_{\rm ref}) f_0(s)\,ds=0 .
\]
This argument is the literal mixed-branch endpoint prescription, and works for every fixed \(0<\rho<1\), including distinct clear touching and simultaneous clear/cross contact. It does not assert that an arbitrary equal-law pair preserves log when the log row is unavailable.

## 4. Actual analytic conditional densities and finite-jet refinement

Choose a fixed spatial smooth centered radial unit bump \(\chi\) strictly within a centered radial unit baseline \(p_*\)'s positive compact reserve. With \(T=\partial_1^2-\partial_2^2\), the actual positive pair is
\[
 u_\pm(s,x)=p_*(x)\pm\epsilon\,q(s)^{-1}
                      \sum_{m=0}^M f_m(s)(-\Delta_x)^mT\chi(x).
\]
All finitely many coefficients and spatial derivatives are bounded on compact supports and \(q\) has positive floor on the actual closed band. Small fixed \(\epsilon>0\) gives real nonnegative unit conditional densities with known fixed center at every color and the same compact support. Their complete actual optical fields, true HIT and true MISS coincide by the Fourier null. Only \(f_0\) contributes to their second tensors, so cubic raw covariance differs, while log, constant and linear raw moment tensors are equal for this pair. Normalized positive cubic target has different true central covariance. Physical shear interpretation uses the separately admitted selected aggregate intrinsic isotropy and strict support/tensor reserve.

The weighted actual conditional difference \(q(s)(u_+-u_-)(s,\cdot)\) is a finite sum of fixed finite signed spatial measures with real-analytic scalar coefficients. It is an analytic map into the complexified TV Banach space on a neighborhood of the compact closed spectral interval; finite-sum holomorphicity gives this directly, and uniform local analytic bounds follow on smaller compact neighborhoods. If \(q\) itself is analytic and strictly positive there (uniform q is already included), shrink the analytic complex neighborhood to keep \(q\) nonzero. Multiplication by its analytic inverse shows **each actual conditional** \(u_\pm\) is TV-analytic through both admitted endpoints. Each weighted individual law \(q u_\pm\) is then analytic as well. For merely continuous q, only the pairwise weighted difference analyticity is ensured by the construction. Analytic weighted individual unit families would themselves imply q analytic, by their total mass.

The accepted finite endpoint matching refinement optics_annular_touching_any_fixed_finite_actual_endpoint_profile_jets_exact_cubic_alias_20261223.md adds a finite triangular recursion for higher auxiliary jets, rational in \(z\) and regular at DC, clears a common denominator with value one at DC, then uses higher-degree polynomial Hermite interpolation in \(s\). With the analytic polynomial operator above this again yields polynomial-in-\(s,z\) adjoint coefficients, retaining the same actual cubic/log DC pairings. Thus for every fixed finite order \(M\), even analytic q and individually analytic actual conditional source profiles can be compatible with exact common baseline endpoint jets through M in this broad positive-reserve setting. This is the accepted finite-jet argument with its previously implicit analytic coefficient property made explicit; no new infinite-jet prescription or arbitrary fixed endpoint table is inferred. Each pair's amplitude may depend on \(M\).

Analytic one-endpoint regularity alone therefore does not imply equality of actual endpoint jets to all orders, and is not the one-sided pairwise TV-flat condition of the separately reviewed clear-touching recovery proof. In fact for an analytic actual weighted difference, all its derivatives matching through **every** order at one endpoint would imply equality of the conditional laws on a nonempty neighboring interval. That would give a genuine separation collar for the **effective clear difference supports** after the actual hard-annular hidden summed-clear recovery (outer support terminates below U or inner difference starts above \(L/\rho\)), separate signed clear central germs and recover cubic. The present positive pairing precludes this stronger constraint. No inference about cross-contact logarithmic analytic recovery, finite-count stability, physical realization, or arbitrary nonuniform calibration follows.
