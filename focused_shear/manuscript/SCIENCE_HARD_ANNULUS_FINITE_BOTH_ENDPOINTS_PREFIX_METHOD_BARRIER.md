# Finite spin regularity at both exceptional endpoints: what the clear-prefix constraints do and do not force

**Archive v122 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**Bounded proof-method audit and deterministic consequence, not a new full-law alias or a theorem excluding all stronger estimates.** Under the fixed exceptional hard-annular equal-law model, if the spin-2 effective difference is one-sided TV-\(C^{k_1}\) at B1's upper contact and TV-\(C^{k_2}\) at B2's lower contact, the direct mixed-cross argument certifies common signed contact multiplicity at least \(\max(k_1,k_2)+3\). The three audited clear-prefix fractional factors, their positive-slit gluing, negative signed parity, and their local reduced cap analyticity do not by themselves force additional group-characteristic zeros at the clear contact radii. We show this precise implication failure at the level of the published analytic constraints, not physical source realizability. Actual per-band integral compatibility, including same-source clear scale linkage, is not discarded from the underlying problem. Finite-order exact DC moment equations remain separate. No tests, fake full-null pair, or noisy dose.

## 1. Same actual model and the existing compact-source DC bound

Fix the known normalized hard annulus \(\rho=\sqrt2-1,\ c=1/\rho,\ \ell=(1-\rho)/2,\ u=(1+\rho)/2,\ u/\ell=c\). Known positive continuous true incident density q, unit admitted gain, zero calibrated phase, actual registered square and nonempty open 2D pose patch, compact common spatial support in disk \(K_R\). Disjoint full windows \(B_1=[1,c], B_2=[c^2,c^3]\). Compare actual conditional nonnegative normalized sources with equal complete union law on the pose patch. Known exact clipped clear-sum/cross split makes both mathematical differences zero. These are not separately observed extra fields.

Let \(M_i(s)=q(s)(\mu_s^{(1)}-\mu_s^{(2)})\); \(\Gamma_i=\int_{B_i}M_i(s)ds\), normalized group mass \(m_i=\int_{B_i}q>0\); actual per-color signed difference mass zero. Let \(\mathcal P_2\) be the accepted bounded rotation-harmonic projection, and \(E_i(s,z)=\widehat{\mathcal P_2M_i(s)}(z e)\) on a fixed real unit ray (compact, entire even z; possibly complex). \(G_i(z)=\int_{B_i}E_i(s,z)ds\) is the actual projected group aggregate characteristic, entire even in z, \(G_i(0)=0\), and \(G_1+G_2=0\). Write \(G=G_1\). Absolute Fourier derivative bounds come from the compact real-space projected measure. Set mixed contact \(a=t_*=\ell/c=u/c^2=u\rho^2\).

Assume the effective spin-projected difference has a one-sided TV-\(C^{k_i}\) representative at its respective inward contacting endpoint, for integer \(k_i\ge0\). The accepted finite-mode theorem from
\(\texttt{optics\_hard\_annulus\_exceptional\_contact\_finite\_TV\_Ck\_angular\_mode\_divisibility\_and\_compact\_source\_DC\_Hermite\_factorial\_ambiguity\_bound\_20261224.md}\)
applied twice imposes a root multiplicity at least \(k_i+3\) at **the same scalar mixed contact** a. Thus
\[
r=\max(k_1,k_2)+3,\qquad
G(z)=z^2(z^2-a^2)^r H(z^2)
\tag{1}
\]
for some entire H. Both endpoint conditions provide order requirements on the same analytic germ, so they take the maximum, not a sum of orders. (If G identically zero the statements are immediate.) The previous Hermite/Rolle argument, using zeros at ±a and angular order at the origin, therefore gives the certified ambiguity cap at selected group mass normalization
\[
|\Delta(\mathrm{raw\ spin})|
\le\frac{16R^2(aR)^{2r}}{(2r+2)!}.
\tag{2}
\]
Common true centroid converts it to central spin; common genuine trace or a separate actual trace discrepancy bound is needed to turn it into normalized ellipticity. This uses no finite-order derivative norm bound, only exact source regularity plus exact full equality. No sharper exponent is asserted here.

## 2. Exact prefix identities and correct signed rays

Let \(P(y)\) be the active analytic clear primitive,
\(P(0)=1,\ P'(y)=-(4/\pi)\sqrt{1-y^2},\ P(1)=0\) on the central branch. It is holomorphic on the two-ray slit domain, \(P(y)+P(-y)=2\); for positive y>1 its two lip values are pure opposite imaginary, their arithmetic average the true extinct clear transfer. The actual weighted clear germs are
\[
\begin{array}{ll}
C_1(z)=\int_{B_1}P(zs)E_1(s,z)ds,&
C_2(z)=\rho^2\int_{B_1}P(zs/\rho)E_1(s,z)ds,\\
C_3(z)=\int_{B_2}P(zs)E_2(s,z)ds,&
C_4(z)=\rho^2\int_{B_2}P(zs/\rho)E_2(s,z)ds.
\end{array}
\tag{3}
\]
Put \(r_j=\rho^j\), j=0..4. Physical clear transition interval j is \([r_j,r_{j-1}]\). The active analytic total \(C_1+C_2+C_3+C_4=0\) follows by equality of the actual fully active clear sum near the real origin and holomorphic uniqueness on its slit plane.

Define \(F_j=C_1+\cdots+C_j\), j=1,2,3. The previously accepted three-prefix proof gives
\[
F_j(z)=(r_j-z)^{5/2}B_j(z)
\tag{4}
\]
on its slit plane, with \(B_j\) holomorphic across the positive slit, leaving only the negative slit \((-\infty,-r_j]\). For positive real \(t>r_j\), the prefix's two lip values are opposite because later branches are physically extinct and the total physical field zero. Formula (4) uses division by sqrt, matching continuous lips and removable endpoint, then actual next-branch short cap order \(5/2\). These are **prefix** zeros, not group characteristic zeros.

For the even spin mode \(E_i(s,-z)=E_i(s,z)\), the clear primitive parity gives on the common two-cut domain
\[
F_j(z)+F_j(-z)=2A_jG(z),\qquad
(A_1,A_2,A_3)=(1,1+\rho^2,\rho^2).
\tag{5}
\]
The last coefficient is \(1+\rho^2-1=\rho^2\) using \(G_2=-G\). Taking the physical real limit \(z\uparrow r_j\), (4) gives \(F_j(r_j)=0\), and (5) gives precisely
\[
F_j(-r_j)=2A_jG(r_j).
\tag{6}
\]
These values exist as limiting central branches. There is no second premise \(F_j(-r_j)=0\): the actual negative signed active branch at frequency z is the one with \(P(-zs/\gamma)\) and identical **even** source Fourier factor. Its prefix is \(F_j(-z)\), so *its* vanished contact is at z=\(-r_j\), where it equals \(F_j(r_j)=0\), not \(F_j(-r_j)\). Confusing these negative signed active and positive analytic continuations incorrectly forces G(r_j)=0. Similarly for t>r_j, the negative-cut lip averages of \(F_j\) can contain \(2A_jG(t)\) by (5); they need not be antiperiodic across the negative cut. This distinction is already present in the clear optical primitive itself, with \(P(1)=0\), \(P(-1)=2\).

The two actual local clear-cap equations at each contacting endpoint have analytic **reduced** outputs, not zero outputs. In particular for \(s_*=c\) or \(c^2\), inward sign \(\sigma=\mp1\) respectively, common width h, scale \(\gamma=1,\rho\), actual ray \(t_\gamma(h)=\gamma/(s_*+\sigma h)\), the accepted prefix theorem yields
\[
J_\gamma(h)=h^{-5/2}\int_0^h(h-x)^{3/2}
A_{\rm clr}\big((h-x)/(s_*+\sigma h)\big)
E_i(s_*+\sigma x,t_\gamma(h))dx
\tag{7}
\]
analytic through h=0. The known \(A_{\rm clr}(0)>0\) is the common edge factor (active or lip-extinction depending on the endpoint). Under present finite TV regularity the projected difference is continuous in TV at the endpoint. Substitution x=hv gives
\[
J_\gamma(0)=\frac25 A_{\rm clr}(0)\,
\widehat{\mathcal P_2M_i(s_*^{\rm in})}(\gamma e/s_*).
\tag{8}
\]
This is an evaluated **local endpoint measure**, not the group integrated measure, and need not vanish. Higher derivatives similarly involve local spectral/spatial mixed jets; none is independently a new zero of G at a clear radius. Even when all J analytic, recovering the full measure curve from its two different ray-evaluation families requires extra finite morphology/evaluation rank or other actual shared-source structure. Finite one-sided TV-\(C^k\) alone does not supply that inversion. In contrast the actual mixed cross cap has its unscaled output analytic and proportional to G; this integer vs half-integer mismatch is the source of (1).

## 3. Exact simultaneous compatibility of the abstract prefix, parity and lip constraints

To make the limitation rigorous, isolate the following **necessary analytic summaries** of (3): each prefix holomorphic on the two-ray slit from ±r_j, has (4), matching opposite positive lips beyond r_j, parity (5), central boundedness and total zero between four successive differences. These summaries alone cannot imply further G zeros at r_j, as shown by an explicit simultaneous solution of these analytic summaries for an arbitrary even entire G satisfying (1). This is not claimed a physical solution of (3).

Define on the central slit branch
\[
Q(y)=K\int_y^1(1-v^2)^{3/2}dv,\qquad
K^{-1}=\int_0^1(1-v^2)^{3/2}dv>0.
\tag{9}
\]
Equivalently \(Q(y)=1-K\int_0^y(1-v^2)^{3/2}dv\), using the holomorphic branch positive for \(-1<v<1\). The plane cut on the two exterior real rays is star-shaped about0; this primitive is well-defined there. Its derivative is even, so \(Q(y)+Q(-y)=2\), \(Q(0)=1,Q(1)=0\). Near1 it is \((1-y)^{5/2}\) times an analytic nonzero factor by substitution \(v=1-(1-y)b\): the derivative integrand contains \(b^{3/2}(2-(1-y)b)^{3/2}\). On the positive lip y>1, the two derivative values are opposite purely imaginary (branch factors of \((1-y^2)^{3/2}\)); starting from Q(1)=0, the corresponding primitive lips opposite. They are continuous on finite pieces. Dividing by \((1-y)^{5/2}\) makes these lips match, and analytic near1 already; Morera gluing across the positive ray gives exactly the one-negative-slit continuation of the quotient. This checks every asserted branch factor and sign without invoking a new optical primitive.

Let
\[
\widetilde F_j(z)=A_jG(z)Q(z/r_j),\quad j=1,2,3,\qquad
\widetilde F_0=\widetilde F_4=0 .
\tag{10}
\]
Define \(\widetilde C_j=\widetilde F_j-\widetilde F_{j-1}\) (j=1..4). The three \(\widetilde F_j\) satisfy (4),(5) and all the positive-cut lip algebra just stated, by (9), with \(\widetilde F_j/(r_j-z)^{5/2}\) holomorphic away from the one negative slit. \(\widetilde C_j\) is holomorphic at least on the actual corresponding two-ray slit for branch j because \(r_{j-1}>r_j\). Their total is zero by telescoping. Their parity sums are \(2G,2\rho^2G,-2G,-2\rho^2G\), respectively, exactly the individual clear branch weights; and for \(t>r_{j-1}\) the positive lip averages of \(\widetilde C_j\) are zero since both prefixes there have opposite lips (with the trivial first/fourth edge cases). This matches the branch-specific extinction **algebra**. The arbitrary G need not vanish at any clear contact. In fact \(\widetilde F_j(-r_j)=2A_jG(r_j)\) exactly, verifying why both signed contact radii are not added as roots of G by the prefix identity.

This example can use an entire G that itself has the correct compact signed spin characteristic form and nonzero DC spin, rather than an arbitrary nonphysical growth class. Pick a real nonnegative smooth radial compact unit bump \(\chi\) with support in a sufficiently small subdisk of \(K_R\) so \(\widehat\chi(te_1)>0\) for \(|t|\le r_0=1\) (e.g. cosine positive throughout that compact support). Let
\[
G(z)=z^2(z^2-a^2)^r\widehat\chi(ze_1).
\tag{11}
\]
It is the first-ray evaluation of a pure m=2 compact complex signed spatial differential measure (take \((\partial_1+i\partial_2)^2(-\Delta-a^2)^r\chi\) and adjust its overall minus sign). Equivalently its real spin part comes from the corresponding trace-free real derivative; projection and a fixed scalar recover (11). It is even entire, zero flux, has exactly r-fold roots at ±a and nonzero spin coefficient at origin. Since \(a=u\rho^2\) and \(\rho<u<1\), \(r_3<a<r_2<r_1\), so it is nonzero at every \(r_1,r_2,r_3\). The factor (11) thus meets all the compact angular *aggregate* and finite mixed-zero conditions relevant to the prior factorial bound. It can be chosen supported arbitrarily strictly inside the R disk, retaining the stated entire Fourier type. Equations (9)–(11) are only an abstract analytic compatibility test. **They do not realize the four physical branch integrals (3) with one pair of actual conditional source differences.**

In particular the physical branch integrals contain same-source scale coupling beyond the analytic summaries. For example \(C_1(z)-G\) and \(C_2(z)-\rho^2G\) have first odd correction from the identical weighted first s-moment row \(\int_{B_1}sE_1(s,z)ds\), with known ratio \(\rho\) in their lowest possible \(z^3\) coefficient for m=2. The illustrative choice (10) need not satisfy even that jet relation. This is why the example is not a full-operator counterexample, and why it is not a proof that no stronger bound exists using the full joint spectral integral equations. It proves only that the exact prefix factors/lips/parity/extinction summaries, together with the mixed roots and compact aggregate form, do not entail more contact roots. The actual local equations (7),(8) expose which source information the summaries omit. One may make Q start arbitrarily high in its odd Taylor series by using primitive derivative \(-K_L y^{2L}(1-y^2)^{3/2}\) normalized at1; that preserves all (9) branch/parity checks, but still does not assert full same-source scale linkage.

## 4. A separate actual low-order color moment implication, not another Fourier-circle zero

The physical fully active total clear identity includes a genuine mixed color moment constraint. In mode 2 \(E_i(s,z)=z^2 e_{i,0}(s)+O(z^4)\) uniformly on the compact real support and s-band, where \(e_{i,0}(s)\) is \(-1/8\) times the effective complex spin spatial moment. The uniform expansion follows by compact Taylor and angular projection. Since \(P(y)=1-(4/\pi)y+O(y^3)\), the \(z^2\) coefficient of the clear-sum total is proportional to \(\int_{B_1\cup B_2}e_{i,0}(s)ds\), already zero, and the \(z^3\) coefficient is
\[
-\frac4\pi(1+\rho)\int_{B_1\cup B_2}s\,e_{i,0}(s)ds=0.
\tag{12}
\]
Thus both mass-weighted and s-weighted aggregate spin raw differences over the union vanish. Let \(d(s)=\int(X_1-iX_2)^2\,dM(s)\) over B1∪B2. Then \(\int d=\int s d=0\), and \(|d(s)|\le2R^2 q(s)\) by actual nonnegative conditional unit probabilities. This yields, for either group's indicator \(1_{B_i}\), the additional genuine deterministic upper bound
\[
|\Delta(\mathrm{raw\ normalized\ spin}_i)|
\le \frac{2R^2}{m_i}\inf_{\alpha,\beta\in\mathbb R}
 \int_{B_1\cup B_2} q(s)|1_{B_i}(s)-\alpha-\beta s|\,ds .
\tag{13}
\]
Subtract the two exact zero rows and apply absolute value. It may be intersected with (2) and the elementary \(2R^2\) bound. This is an actual same-color moment restriction independent of endpoint k, not an additive contact-root count or a sharper factorial order. The target's Helmert/Hermite bound derives from the compact aggregate entire function; (13) exploits global color integrals and gives no standalone zero of G at any nonzero frequency. Higher clear expansion terms couple more unknown spatial/color moment rows, rather than independently certify a group characteristic value at a clear contact.

**Conclusion.** The proven mixed-cap finite regularity conditions at both endpoints provide the maximum order in (1), hence (2) without a new factorial exponent. The earlier clear-prefix identities and reduced local cap analyticity do not themselves force additional zeros of G, as the exact summary-compatible functions (9)–(11) demonstrate. The actual separate color row (12) gives the optional finite deterministic bound (13). Whether full physical same-source clear/cross spectral linkage yields a strictly stronger contact order or other sharp covariance ambiguity bound for arbitrary finite-regularity profiles remains open here. No assertion that the abstract prefix examples are realized by actual normalized sources, no physical alias/lower bound, and no simulation or numerical/noisy continuation. Independent review requested for signed-ray orientation, analytic construction scope, local endpoint constant \(2/5\), and normalized actual spin color row.
