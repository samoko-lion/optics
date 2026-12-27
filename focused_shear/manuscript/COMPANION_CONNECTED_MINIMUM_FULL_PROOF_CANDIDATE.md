**New recovery-stage standalone author proof, corrected and independently statically audited; not an original historical byte stream.** Connected analytic target-specific freely redesigned masks, exact ideal calibrated full-law vs DC minimum, not fixed-chart equality or hardware minimum.

# Connected analytic targets: minimum number of freely redesigned spectral masks

This is a proof companion to the fixed finite analytic mask full-law theorem. It gives the exact target-specific minimum of zero through three for the specified connected-band exact observation model. The minimum is over known analytic ideal probability masks that may be redesigned for the selected target, not over physical detector hardware. No estimation rate or result for separated active bands is asserted here.

## 1. Setting, notation and statement

Use \(s=1/\kappa\) on one connected positive compact interval J, with known positive continuous normalized true incident density q, known positive continuous scalar throughput \(0<\eta\le1\), fixed clear Airy and registered square, and known bounded continuous signed chromatic displacement \(d\). In particular \(w=q\eta\) has a positive minimum on J. The variable unit conditional source profiles are compact and independently variable. For necessity require a strict phase-aligned local baseline reserve: on a nonempty open spectral interval there is a fixed point \(x_0\) and a fixed radius such that the baseline true densities are uniformly bounded below on the disks of that radius centered at \(x_0-d(s)\), strictly within allowed support. Also require the strict target-tensor and intrinsic pullback reserves of the fixed-mask theorem. The known target \(\tau\ge0\) satisfies \(\int_J q\tau=1\); set \(w=q\eta,\ a=\tau/\eta\). The three target weight functions
\[
 T=(a,ad_1,ad_2)
\]
are real analytic on a neighborhood of J. Covariance refers to the true pre-phase selected aggregate, and its otherwise unknown positive intrinsic covariance is required to be isotropic only when interpreting that covariance as physical common shear.

The true category law is one outcome per incident: hits in the specified \(k\) exclusive mask categories, residual HIT, or true pooled MISS. All labels share the calibrated spatial kernel, phase, efficiency and true incidence, and the conditional mark probabilities depend only on color. One may design any bounded analytic probabilities on J with nonnegative sum at most one; no physical realization constraint beyond the stipulated conditional law is imposed. The full experiment gives the exact raw category mean fields on an open patch. Its DC counterpart supplies for each specified added mask only the usual shifted first/second moment rows of weights \(h,sh\), with the same complete untagged field allowed. The ordinary low DC rows suffice in all constructive directions; retaining full ordinary fields does not eliminate the nulls below. These are exact experiments, not finite pose menus.

Set \(E=\Pi_1=\operatorname{span}(1,s)\) and \(r=\dim((E+\operatorname{span}T)/E)\in\{0,1,2,3\}\). Let \(t=(t_1,\ldots,t_r)^\top\) be any representatives of a basis of the target quotient. Two tests use only these known weights:

* **L:** there are independent real vectors \(u,v\in\mathbb R^r\) with \((u+s v)^\top t\in\Pi_2\).
* **Q** (only for \(r=3\)): there are independent \(u,v,z\in\mathbb R^3\) with \((u+s v+s^2 z)^\top t\in\Pi_3\).

Here \(\Pi_j\) is the span of real polynomials of degree at most j on J. Affine changes of the representatives and invertible real changes of the quotient basis do not affect either test.

**Theorem.** For the stipulated broad prior, the minimum number of added HIT probabilities is the same for the complete field experiment and for the usual DC transcript of freely redesigned masks. It is
\[
 \begin{array}{c|c}
 r& k_{\min}\\\hline
 0&0\\
 1&1\\
 2&1\ \text{if L passes; otherwise }2\\
 3&2\ \text{if L or Q passes; otherwise }3 .
 \end{array}
\tag{1}
\]
Equivalently the maximum over selected targets is three. This is equality of **target-specific existential counts**: a particular known mask may have a more informative full law than its own DC summaries, and a two-mask full *leading space* may not be reproducible as a whole by any two DC masks. The narrower shape prior qualification is essential for the necessary statements. The residual HIT output and pooled true MISS are not counted as added calibrated probabilities.

## 2. Physical exact DC criterion and its necessity

The ordinary and mask rows deliver the true shifted first/second moments with respective weights \(1,s,h_i,sh_i\) under integration with w. This follows from the signed Airy germs; for clarity, if \(V_{t^2}(s)=s-\tfrac16 t^2s^3+\cdots\), the observed half-sum and divided half-difference of the signed branches are \(E_g(t)=M_g(t)\) and \(U_g(t)=M_{s g}(t)-\tfrac16 t^2M_{s^3 g}(t)+\cdots\), where \(M_v(t)=\int wv\,\mathbb{E}(e^{-it e^\top (X+d)}\mid s)\). The known unit conditional masses fix the source-independent quadratic correction. Axes and their diagonal recover the tensors. For shifted moments \(\widetilde m,\widetilde N\), the pre-phase target arithmetic is
\[
 m_\tau=\langle a\widetilde m\rangle-\langle ad\rangle,\quad
 S_\tau=\langle a\widetilde N\rangle-
        \langle\widetilde m(ad)^\top+(ad)\widetilde m^\top\rangle+\langle a dd^\top\rangle,
 \quad \Sigma_\tau=S_\tau-m_\tau m_\tau^\top ,
\]
where \(\langle\cdot\rangle=\int w(\cdot)\). Therefore the DC criterion is inclusion of all T rows in
\[
 {\cal V}_h=E+\sum_i\operatorname{span}\{h_i,sh_i\}.
\tag{2}
\]

To see necessity even if the **entire ordinary optical field** is retained, localize to an open spectral subinterval with the strict physical reserve. An analytic failed row cannot join the finite analytic span on this interval without doing so on J. On a smaller compact subinterval take a bounded \(f/w\) orthogonal to the row span in \(L^2(w)\) with nonzero failed-row pairing \(\int f u\); e.g. take the projection residual of u there and multiply by w. In particular \(\int f=\int sf=0\). Solve \(b''=f\) with \(b,b'\) zero at both endpoints by double integration, then extend by zero. The ordinary clear Airy has distributional cutoff annihilator
\[
 L_z=(1-zs^2)\partial_s^2+zs\partial_s,\qquad z=|k|^2,\qquad L_z H_s=0
\]
including the outgoing edge: the intensity transfer is a \(3/2\)-power cutoff and the leading coefficient vanishes linearly there. Its transpose is \(L_z^{\mathrm t}b=f+zc\), where \(c=-(s^2 b)''-(s b)'\) is bounded since \(f=b''\) is bounded and b is the two-fold primitive on a compact interval. Both \(f/w\) and \(c/w\) are uniformly bounded on the reserve because w has a positive lower bound. The two zero endpoint jets prevent a spurious boundary distribution. Take a smooth even compact unit bump \(\chi\) supported sufficiently far inside the common phase-aligned disk, a spatial dipole or trace-free quadrupole \(P_x\), and perturb each conditional density by
\[
  w^{-1}\{f\,P_x\chi+c(-\Delta_x)P_x\chi\}\big(x-(x_0-d(s))\big).
\tag{4}
\]
It has zero conditional mass. The actual chromatic displacement yields one common phase in the ordinary optical integral, which vanishes at every k by the transpose identity. The adjoint transfer is valid also for bounded f: b belongs to the corresponding compactly supported second weak-derivative class, and integration by parts against the truncated Airy (continuous first derivative, integrable second derivative) is justified by mollifying b or by integration on the transmitting side. For the additional mask **DC** rows, only f contributes: the c part has spatial derivative order at least three. In the shifted frame the bump center is fixed \(x_0\), so all observed weight-pair moment differences vanish exactly by orthogonality to \(1,s,h_i,sh_i\).

Choose the quadrupole for an a failure; its true covariance contrast is trace-free and nonzero with unchanged centroid. If a passes but ad fails, the dipole has zero true aggregate centroid change since \(\int af=0\), and select its direction perpendicular to \(\int ad f\ne0\) for a nonzero trace-free true covariance contrast. Small fixed opposite amplitudes on the baseline give actual nonnegative compact conditional profiles and distinct positive tensors. Their equal trace rules out proportionality, so the intrinsic-isotropic shear pullback yields distinct true shears within reserve. This matches the stipulated exact compressed transcript, not the full additional tag fields. This proves the physical DC iff assertion.

## 3. Exact DC mask count from polynomial pencils

An arbitrary designed span of k bounded analytic scalar weights \(g_i\) can be made into true probability masks. For \(k\ge1\) choose \(G=\max(1,\max_i\|g_i\|_\infty)\) on J and
\[
 h_i=\frac{1}{2(k+1)}+\frac{g_i}{4(k+1)G}.
\tag{5}
\]
These are strictly positive, their sum is less than \(3/4\), and the residual is positive. The added paired span modulo E is unchanged. Thus for counting masks it suffices to use unrestricted bounded analytic generators and then use (5).

Inclusion in (2) is equivalent to the existence of an affine vector \(\beta(s)\), constant real \(r\times k\) matrices \(A_0,A_1\), and such generators g satisfying
\[
 t(s)=\beta(s)+(A_0+sA_1)g(s).
\tag{6}
\]
At most r generators suffice by taking t itself, and each generator contributes at most two quotient directions. The only nontrivial decisions are one versus two at \(r=2\), and two versus three at \(r=3\).

For \(r=2,k=1\), the pencil's constant and linear column vectors must be independent; otherwise a nonzero constant left row makes a nontrivial combination of t affine. Rotating the pencil column by \(90^\circ\) therefore yields an independent-coefficient linear left normal. Its dot product with t equals its dot product with \(\beta\), in \(\Pi_2\), exactly L.

For \(r=3,k=2\), the columns must be independent over \(\mathbb R(s)\). Otherwise both columns are everywhere in the fixed at-most-two-dimensional span of the constant and linear coefficients of a nonzero column: for generic real s the columns are parallel, and polynomial identity extends that containment. A constant left normal would again contradict quotient independence. Thus their cross product is a nonzero normal of degree at most two. Divide by the polynomial gcd of its components to get a primitive normal \(\ell(s)\), still killing the pencil, with \(\ell^\top t=\ell^\top\beta\in\Pi_{\deg\ell+1}\). A constant normal is impossible. For degree one its coefficient rank must be two, otherwise primitiveness fails. For degree two, rank one fails similarly. Rank two would put the normal, after an invertible constant coordinate change, in the form \((p,q,0)\) with coprime p,q and one of degree two. Every linear polynomial column (x,y,z) in its kernel would have \(x=q f,\ y=-p f\) for a polynomial f; linearity then forces \(f=0\). Both original columns would be in the same constant third direction, contradiction. Thus the degree-two normal has coefficient rank three. Necessity is exactly L or Q.

Conversely, for either passing test, extend the independent coefficient rows of the polynomial normal to a real coordinate isomorphism on t. The relation becomes \((1,s)\) or \((1,s,s^2)\) on the first coordinates, with polynomial right-hand side of degree at most two or three respectively. Subtract an affine vector producing this RHS: its constant coordinates give the main polynomial coefficients and its last linear coordinate gives the highest one. For the linear relation the residual first two coordinates have form \((-s g_1,g_1)\), with one further generator \(g_2\) if \(r=3\). For the quadratic relation the residual equals \((-s,1,0)^\top g_1+(0,-s,1)^\top g_2\) (take \(g_2\) as the third coordinate and \(g_1\) as the second plus s times the third). The functions are bounded analytic because they are explicit polynomial combinations of known analytic target rows. Undo the constant change of coordinates and apply (5). This proves all entries of (1) for the DC experiment.

## 4. Fixed complete fields with one mask and analytic redesign

Use the companion complete-field theorem: for a fixed analytic weight span A containing 1 of dimension n, the complete observation identifies exactly the targets with all three rows in its leading space W of dimension \(2n\). The leading kernels are generated by \(\{g,gV_z:g\in A\}\) using constant relations and removable z divisions, where \(V_z=s+\alpha_1zs^3+\alpha_2z^2s^5+\cdots\), \(\alpha_1=-1/6,\alpha_2=-1/40\). Any analytic germ combination of the given kernels has leading weight in W: its coefficients in a terminal basis are analytic by evaluating at finitely many points at which the terminal leading matrix is invertible. This observation justifies identifying W by exhibiting \(2n\) independent reachable leading weights.

With no mask W=E. For one nonconstant analytic mask h, if \(1,s,h,sh\) are independent, W is already the ordinary DC span. If dependent, a nonzero affine denominator \(\alpha\) and affine numerator \(N\) give \(\alpha h=N\), with \(\alpha,N\) independent and \(\alpha\) zero-free on J. Indeed one cannot have an affine dependence of \(1,s\) alone, and a root of \(\alpha\) on J would force the same root of N by analyticity, making them proportional. Thus \(A=\Pi_1/\alpha\). The usual DC span is \(\Pi_2/\alpha\), but the removable difference \((U_{1/\alpha}-E_{s/\alpha})/(\alpha_1 t^2)\) supplies the independent leading weight \(s^3/\alpha\). Therefore W is \(\Pi_3/\alpha\). A fixed fractional-linear mask can have strictly more information in its full fields.

Nevertheless **one redesigned DC mask** covers this full W: use \(g=s^2/\alpha\) if the constant coefficient of \(\alpha\) is nonzero (then the numerators \(\alpha,s\alpha,s^2,s^3\) span \(\Pi_3\)); if \(\alpha\) is proportional to s use \(g=s+s^{-1}\), whose pair with E spans \(\Pi_3/s\). Apply (5) afterwards. This shows one-vs-zero existential equality, not fixed-mask equivalence.

## 5. The two-mask full spaces and their target-specific DC redesign

For two independent masks set \(A=\operatorname{span}(1,h_1,h_2)\), and \(K=\{p\in A:sp\in A\}\). Its dimension is 0, 1 or 2. It cannot be three, since that would put every power of s in A by repeatedly applying s to 1. The usual DC space is \(A+sA\).

If \(\dim K=0\), the six usual weights are independent and give the complete W without a redesign. If \(\dim K=2\), the planes K and sK intersect in A; some nonzero p has \(p,sp,s^2p\in A\). They are independent, so \(A=p\Pi_2=\Pi_2/P\), where \(pP=1\) for a real zero-free polynomial \(\deg P\le2\). The nested confluence supplies \(\Pi_5/P\) as W: with \(z=t^2,\ b_1=\alpha_2/\alpha_1=3/20\), use
\[
 R_3=(U_p-E_{sp})/(\alpha_1z),\quad
 R_4=(U_{sp}-E_{s^2p})/(\alpha_1z),\quad
 (U_{s^2p}-R_3)/[(\alpha_1-b_1)z].
\]
Their leading weights are \(s^3p,s^4p,s^5p\) and \(\alpha_1-b_1=-19/60\ne0\).

Now let \(\dim K=1\), choose a nonzero p in K, and note \(A+sA\) has dimension five. The row
\[
 R=(U_p-E_{sp})/(\alpha_1z)
   =M_{s^3p}+b_1 z M_{s^5p}+O(z^2)
\tag{7}
\]
proposes the sixth weight. If \(s^3p\notin A+sA\), two DC masks cover the whole W: when \(1,p,sp\) are independent take p and \(s^2p\). Otherwise \(p=1/\alpha\) with affine zero-free \(\alpha\), and \(A=\operatorname{span}(p,sp,h)\) for an analytic h. W is then \(\Pi_3/\alpha+\operatorname{span}(h,sh)\), covered by the above single fractional-linear redesign plus h.

It remains that \(s^3p\in A+sA\). There are two ways this occurs.

* If \(1,p,sp\) are independent, write \(s^3p=c_0+c_1s+(b_0+b_1's+b_2s^2)p\). Set \(L=c_0+c_1s,\ P=s^3-b_2s^2-b_1's-b_0\), so \(p=L/P\). L is nonzero. A common factor of L,P would reduce p to a nonzero constant numerator over a quadratic and make \(A=p\Pi_2\), contradicting \(\dim K=1\); hence P is zero-free on J. The ordinary space is \(\Pi_4/P\), by its dimension five and five numerator degrees through four. Subtract \(c_0E_1+c_1U_1+b_0E_p+b_1'E_{sp}+b_2U_{sp}\) from (7) and divide by z; the new leading numerator over P is
\[
 b_1 s^5 L-\alpha_1(c_1s^3P+b_2s^4L).
\]
It has degree six if \(c_1\ne0\) (leading \(19c_1/60\)) and degree five otherwise (leading \(b_1c_0\)).
* Otherwise \(p=1/\alpha,\ A=\operatorname{span}(p,sp,h)\). Write \(s^3p=(b_0+b_1's+b_2s^2)p+(c_0+c_1s)h\). Set \(L=c_0+c_1s,\ P_3=s^3-b_2s^2-b_1's-b_0\), so \(h=pP_3/L\). L is nonzero and cancellation of a common factor with \(P_3\) would give \(A=p\Pi_2\), again a contradiction. Thus \(P=\alpha L\) is zero-free. The ordinary space is \(\Pi_4/P\) by dimension. Subtract \(b_0E_p+b_1'E_{sp}+b_2U_{sp}+c_0E_h+c_1U_h\) from (7) and divide by z; the new leading numerator is
\[
 b_1 s^5 L-\alpha_1(b_2s^4L+c_1s^3P_3),
\]
with the same degree and leading coefficients.

In either case the sixth direction is independent. Thus the remaining full spaces are \(\Pi_5/P\) with \(\deg P\le3\), or
\[
 {\cal W}=(\Pi_4+\mathbb R Q_6)/P,\qquad \deg Q_6=6,\quad 1\le\deg P\le3 .
\tag{8}
\]
The space \(\Pi_5/P\) has a two-mask whole-space cover. As **numerators** of two new weights over P, choose \(s^2,s^4\) if \(\deg P=0\); for degree one set \(x=s-\lambda\) so the free pair spans \(x,x^2\), and choose \(1+x^2,x^4\) (multiplying by x or s gives the same paired span); for degree two choose \(1,s^4\) because \(1,s,P,sP\) span \(\Pi_3\); for degree three choose \(1,s^2+\delta s^4\) with small nonzero real \(\delta\). The first five polynomials in the last construction \(1,s,P,sP,s^2+\delta s^4\) are independent by continuity at \(\delta=0\), and the shifted last row has degree five.

**Target-specific cover inside (8).** If \(r\le2\), assign each independent target residual its own mask. If \(r=3\) but all weights lie in \(\Pi_4/P\), use the preceding whole-space cover of \(\Pi_5/P\). Otherwise choose quotient representatives
\[
 t=(r_1/P,r_2/P,R/P)^\top,\qquad r_1,r_2\in\Pi_4,\quad
 R=Q_6+r_3,\quad r_3\in\Pi_4 .
\]
The first two are independent modulo E. We prove L or Q by multiplying the required degree bounds by P. In the following coefficient tests use scalar polynomials A and B on the two low rows. For L the high coefficient is zero; for Q it is the constant one, so rank three follows from \(A_1B_2-A_2B_1\ne0\).

1. **\(\deg P=1\).** Modulo \(P\Pi_1\) choose low numerators in \(\operatorname{span}(1,s^3,s^4)\), with \(r_1\) at most degree three. If both have degree at most three, choose \(1,s^3\) as their basis. For L let B be 1 and choose A affine with nonzero slope so \(A+s^3\) vanishes at the real root \(\lambda\) of P. The quotient has degree at most two and the coefficient rank is two. If \(r_2\) has degree four, fix \(B_2\ne0\) to cancel degree six in \(Ar_1+Br_2+R\) and fix \(B_1\) to cancel degree five after choosing \(A_2\). If at least one \(r_i(\lambda)\) is nonzero, adjust \(A_0\) or \(B_0\) for divisibility and vary \(A_1\) to make the quadratic determinant nonzero. The numerator now has degree at most four, so Q passes. If both \(r_i(\lambda)\) vanish, the low true rows are polynomials with independent residues spanning \(s^2,s^3\); these give L directly.
2. **\(\deg P=2\).** Modulo \(P\Pi_1\) choose low numerators in \(\operatorname{span}(1,s,s^4)\). If both can be taken in \(\Pi_1\), the pair \(1,s\) gives L. Otherwise \(r_1\ne0\) has degree at most one and \(r_2\) has degree four. Set \(B_2\ne0\) to cancel degree six. If \(r_1\) is a unit modulo P, for any B one can solve for A. Otherwise their gcd is affine with real root \(\lambda\); if \(r_2(\lambda)\ne0\), adjust \(B_0\) for any chosen \(B_1\) to solve the congruence at the common factor, then solve for A modulo \(P/\gcd(P,r_1)\). In both solvable cases one may add any constant multiple of P to A. Choose \(B_1\) so \((B_1,B_2)\) is not parallel to \((P_1,P_2)\); adding the multiple makes the rank determinant nonzero. The quotient has degree at most three. If instead \(r_2(\lambda)=0\), solve \(Ar_1+r_2\equiv0\bmod P\) with A affine and B=1. A solution exists after division by the gcd, and adding a multiple of \(P/\gcd(P,r_1)\) lets its slope be nonzero. The quotient degree is at most two, so L passes, including repeated-root cases.
3. **\(\deg P=3\).** Reduce \(r_1,r_2\) modulo P to \(\Pi_2\) and let U be their plane in \(\mathbb R[s]/P\), with S multiplication by s. The intersection \(U\cap S^{-1}U\) is nonzero. If it contains a vector whose image under S is not proportional to it, these two vectors give L (numerator degree at most three). Otherwise it is a real eigenline, since every geometric eigenspace is one-dimensional: \((s-\lambda)r\equiv0\bmod P\) forces \(r\) to be a multiple of \(P/(s-\lambda)\). If the low plane had a common factor with P, it would be exactly the invariant plane of multiples of one affine factor, and S could not be scalar there; that would give L. Thus in the remaining case choose \(r_1=Q_2=P/(s-\lambda)\) up to constant rescaling and \(r_2\) coprime to \(Q_2\). Solve \(Br_2+R=0\bmod Q_2\) with \(B\in\Pi_2\) and choose its free \(Q_2\)-multiple so \((B_1,B_2)\ne0\). Choose \(A(\lambda)\) to make \(A r_1+Br_2+R\) divisible by P. This works with repeated roots since the division is first by the polynomial \(Q_2\) and then by \(s-\lambda\). The other two coefficients of A are free at fixed \(A(\lambda)\), so choose nonzero quadratic rank determinant. The numerator degree is at most six, hence Q passes.

This exhausts the fixed two-mask complete spaces and shows that every selected three-row target in any such space has a two-mask DC redesign. The proof crucially uses **at most three required target weights** in one connected band.

## 6. Conclude the existential comparison and distinguish the stronger claims

Let \(k_{\rm full}\) and \(k_{\rm DC}\) be the exact target minima. Full fields provide their own DC summaries, so \(k_{\rm full}\le k_{\rm DC}\); at most three direct analytic masks (scaled target rows) give \(k_{\rm DC}\le3\). Zero is the ordinary guard, the fixed one-mask analysis gives a one-mask DC redesign whenever \(k_{\rm full}=1\), and the fixed two-mask analysis gives a two-mask redesign whenever \(k_{\rm full}=2\). If \(k_{\rm full}=3\), the two inequalities force equality. Thus (1) governs both minima.

The limits of this reasoning are concrete. On \(s\in[1/2,1]\), the known legal masks \(1/(6s),s^2/[6(1+s)]\) have ordinary DC span \(\Pi_4/P\) for \(P=s(1+s)\), and complete span \((\Pi_4+\mathbb R Q)/P\) for \(Q=s^6+(9/19)s^5\). Indeed in (7) use \(p=1/s,\ h=s^2/(1+s)\): \(s^3p=h+sh\), and the added confluent numerator is \((19/60)Q\). No two DC masks can span that entire six-dimensional space, even if chosen nonrationally: if both a generator and its s multiple belong to it, their numerators over P force the generator's degree at most three (degree six would produce seven, and degree four would produce degree five without degree six). Thus the high row is missed. Yet the physical incident target \(a=1+\epsilon Q/P,\ ad=(\delta/P,\delta s^2)\), \(\eta=1/a,\ d=(ad)/a\), is recovered by two redesigned DC masks. For representatives \((1/P,s^2,Q/P)\) the exact quadratic normal \(((1-9/19)s,-s^2,1)\) gives \((9/19-1)(s^5-s)/P\in\Pi_3\) and has coefficient rank three. There is a real distinction between the usual DC transcript of that fixed chart, reproducing its entire complete space, and redesigning to recover one covariance.

All counts can occur. Constant a and zero shift give zero. A nonaffine single required weight, e.g. \(a=1+\epsilon s^3, d=0\) with known \(\eta=1/a\), gives one. The preceding rank-three example gives two. For three take \(a=16s^4,\ \eta=(2s)^{-4},\ d=\epsilon(s^2,s^6)\) on the same interval and \(\tau=1\); the quotient representatives can be rescaled to \(t=(s^4,s^6,s^{10})\). For degree at most two, any polynomial normal with dot product in \(\Pi_3\) is proportional to \((s^2,-1,0)\), since the degree ranges \([4,6],[6,8],[10,12]\) overlap only in degree six. This has rank two, not the required quadratic rank three, and there is no passing linear relation. Hence the minimum is three. Small fixed shifts preserve the local positive-support reserves, and the legal positive mask choices are given by (5).

**Boundary.** The equality is for a connected analytic target and freely redesigned ideal analytic masks, not a general minimum with fixed masks, nonanalytic spectral weights, blockwise-only analytic targets on separated bands, geometry-changing ports, or finite photon or pose counts. No runs.
