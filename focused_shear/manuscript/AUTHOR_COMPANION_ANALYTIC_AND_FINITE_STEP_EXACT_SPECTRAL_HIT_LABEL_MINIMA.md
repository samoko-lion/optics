# Analytic and deterministic spectral tagging have different exact information costs in broadband annular imaging

**Standalone author companion manuscript, revised v235 after independent mathematical-statement and physical editorial PASS.** This text integrates the accepted ordinary scalar phase chart (v178), deterministic finite-step exact label minimum (v215 and its independently reviewed concise v219 proof), connected-interior real-analytic minimum away from the larger contact (v231), and the narrow exact-clear-contact refinement (v233). It is a dependency-aware manuscript, not a replacement of the separate v223 core manuscript or a new optical proof. The detailed algebraic and weak-adjoint constructions remain in the named, independently reviewed proof leaves. No numerical or optical execution, new source construction, empirical calibration, or priority claim is made.

## Abstract

The exact information provided by a broadband optical observation depends on both the optical transfer and the allowed encoding of the spectrum. We consider a fixed known normalized hard-annular pupil, a calibrated positive reciprocal-cutoff band, and an arbitrary unknown positive joint spectral–spatial source law. An ideal spectral mark is assigned exclusively conditional on actual spatial capture, without altering the conditional monochromatic capture kernel. For the two incident spectral moments cubic and logarithmic in reciprocal cutoff, the ordinary mean field has independent strict clear- and mixed-overlap separation thresholds. Let \(W=\log(S/L)\) be the log bandwidth, \(d=-\log\rho\) the clear shift, and \(b=\log[(1+\rho)/(1-\rho)]\) the cross shift. For known masks real analytic on the connected spectral interior, the minimum number of added HIT labels for joint exact identification is zero below \(\min(d,b)\), one when min(d,b)≤W<max(d,b), and two strictly above \(\max(d,b)\). At the larger equality the present results leave the full analytic-class minimum between one and two. For W>max(d,b), the lower is an exhaustive actual equal-category-law result: for every fixed legal single analytic mask there exists a positive pair of indistinguishable source laws differing in at least one target, either through independent analytic multiplier rows or through one of several exceptional ratio identities. In contrast, deterministic finite-step masks have a sharp binary width threshold \(d+\min(d,b)\) and a universal three-color construction, giving an exact zero-, one-, or two-added-label minimum including contact. The two restricted encoding classes can require different label counts in either direction. A separate higher-endpoint-jet theorem removes a consecutive-Wronskian condition at exact clear contact for nonexceptional masks analytic across the closed band; it does not close the general analytic contact. These results distinguish optical information from restrictions on ideal spectral routing, without asserting a minimum for unrestricted measurable masks or a device implementation.

## 1. The information question

A broadband image need not determine the full joint spectral–spatial source probability, even with its optical operator known. This makes it useful to ask which spectral averages are determined by its exact observation law and how many additional *types of record* suffice for a desired group of averages. The present question concerns two pure incident weights that arise in the exact hard-annular transfer: cubic and logarithmic in reciprocal cutoff. They are not presumed equivalent to standard instrumental passbands or absolute radiometric fluxes. Their significance here is that the ordinary optical law has different geometric boundaries for their exact recoverability.

We compare two mathematically precise encoding classes. In the first class a mark probability is real analytic as a function of color on the connected spectral interval. It may route actual captures probabilistically. In the second class a mark is an exclusive deterministic color assignment, constant on finitely many consecutive interval interiors, with an assigned value at each seam. Nonconstant members of the second class are not analytic on the connected interval, whereas graded analytic probabilities are not deterministic selectors. The classes are incomparable. This distinction matters: a lower bound for one class cannot be inherited merely by changing the regularity adjective in the observation model.

The core finite-step result already establishes an exact geometric threshold for two-color recovery. Its analytic counterpart is not another interval-coloring argument. Analyticity forces a dichotomy in a finite family of multiplier functions: either they are linearly independent, or the mask satisfies a specific pointwise relation in the four-dimensional ordinary candidate row space. A full-field lower bound can exploit that dichotomy only if every branch is treated by genuine positive equal-law sources, not merely a finite collection of central Fourier coefficients.

The aim is to compare the exact minima under the same calibrated operator, same admitted source family and same true-category semantics. Added labels count the supplementary named outcomes on a HIT, excluding the residual ordinary HIT and one common MISS. This is an information classification, not a resource accounting for a fabricated filter or a statement about finite recorded precision.

## 2. Common optical and observation model

### 2.1 Fixed known transfer and unknown source

Fix \(0<\rho<1\), and consider the calibrated normalized incoherent hard annulus whose pupil is the difference of concentric unit and radius-\(\rho\) disks. Write

\[
\ell=(1-\rho)/2,\qquad u=(1+\rho)/2 .
\]

Let \(P_{\rm cl}(y)\) be the normalized clipped unit-disk autocorrelation and \(C_\rho(y)\) the normalized mixed overlap. The literal real monochromatic transfer in the adopted reciprocal-cutoff coordinate is

\[
H_\rho(y)=
\frac{P_{\rm cl}(y)+\rho^2 P_{\rm cl}(y/\rho)-2C_\rho(y)}
     {1-\rho^2}.
\tag{2.1}
\]

The clear factors vanish beyond their respective cutoff; \(C_\rho(y)=\rho^2\) for \(0\le y\le\ell\), changes on \((\ell,u)\), and is zero for \(y\ge u\). The normalization is \(H_\rho(0)=1\). At reciprocal cutoff \(s\), the transfer is \(H_\rho(s|k|)\), where \(k\) is the calibrated spatial Fourier argument. This fixes the shape, gain and dilation convention; it does not include a varying or unknown pupil, unknown gain, or a chromatic spatial shift.

The known spectral bracket is \([L,S]\) with \(0<L<S<\infty\). The common allowed spatial support \(K\subset\mathbb R^2\) is compact with nonempty interior. A state is an arbitrary positive unit probability \(P(ds,dx)\) on \([L,S]\times K\). Both the incident spectral marginal and its dependence with spatial position \(x\) are unknown. In particular this is not a known-spectrum conditional-source model. Atoms are admitted. The lower constructions are allowed to use ordinary bounded signed spectral densities in differences of genuine positive source probabilities.

Use a known registered stationary nondegenerate native square \(A\), zero chromatic displacement, and unit true admitted gain. This normalized admitted-gain convention is not a measurement of upstream entrance throughput. Let \(Q(s,x;p)\) be the calibrated probability of capture in the square translated to pose \(p\), conditional on the incident color and source position. It lies in \([0,1]\) and is obtained from the normalized monochromatic spatial PSF and the square. The same \(Q(s,x;p)\) is used for every mark outcome **at that same color**; it generally varies with \(s\).

The ordinary HIT mean is \(J(p)=\int Q(s,x;p)\,dP\). The complete actual ordinary record is specified by that mean and its complement MISS on a nonempty open real two-dimensional pose patch. Identification means that any two admitted states with equal complete mean functions on this patch have equal target values.

### 2.2 Actual marked record

Choose \(m\) fixed known Borel masks \(h_j:[L,S]\to[0,1]\) with \(\sum_{j=1}^m h_j(s)\le1\) pointwise. The masks are designed for the known geometry and band, not for the unknown true joint state. At each pose the exhaustive outcome probabilities are

\[
\begin{aligned}
T_j(p)&=\int h_j(s)Q(s,x;p)\,dP(s,x),\quad 1\le j\le m,\\
O(p)&=\int\Big(1-\sum_{j=1}^m h_j(s)\Big)Q(s,x;p)\,dP(s,x),\\
M(p)&=1-\int Q(s,x;p)\,dP(s,x).
\end{aligned}
\tag{2.2}
\]

Every true incident opportunity has precisely one outcome. The marks occur only on actual HIT; no wavelength label is assigned by this model to a MISS. There is no separate measured clear or cross pupil arm, nor an extra incident-flux channel. Sum the HIT categories to recover \(J\). Equality of \(J\) and all \(T_j\) implies equality of \(O,M\).

For the deterministic finite-step class, the masks in (2.2) are the indicators of finitely many assigned colors, one color being the residual. The assignment is constant on each of finitely many nondegenerate consecutive spectral-log interval interiors, with a specified single assignment at every seam. For the analytic class, every mask is real analytic on the connected interior \((L,S)\) and has specified legal Borel values at the two endpoints. The latter convention includes real-analytic masks on a neighborhood of the closed bracket, but allows legal endpoint values not forced by an analytic continuation.

### 2.3 Targets and inferred incident masses

The joint target is the ordered pair of pure incident scalars

\[
\mathcal T(P)=
\left(T_C(P),T_X(P)\right)
=\left(\int s^3\,dP,\quad\int\log(s/s_{\rm ref})\,dP\right),
\quad s_{\rm ref}>0\ \text{fixed}.
\tag{2.3}
\]

The reference change in the logarithm adds a known constant because \(P\) has true mass one. These are normalized incident averages, not absolute fluxes and not averages conditional on a HIT.

A useful basic fact is that the exact category field identifies the true incident mass assigned to that category. In the fixed compact band the normalized PSFs have uniformly compact spatial Fourier support. Square convolution and integration against the finite compact source therefore give actual real-analytic mean functions in the pose coordinates. Equality on the nonempty open real patch implies equality everywhere. For a nonnegative category submeasure \(\mu_h=hP\), Tonelli and PSF normalization yield

\[
\int_{\mathbb R^2}T_h(p)\,dp=|A|\int h(s)\,dP(s,x).
\tag{2.4}
\]

The area is known and nonzero. This identity is used as an exact-law implication from the observation field, *not* as an extra physical measurement outside the pose patch. It holds with true spectral atoms, including when a category receives zero mass. The same argument applies to each color's finite submeasure. When a raw target integral has been identified for each category submeasure, sum those raw integrals across categories, with no normalization by captured mass; a zero-mass category contributes zero. The category mass identity alone does not identify an arbitrary target integral. This elementary exact incident-mass principle underlies all matching-tag upper bounds below.

## 3. Exact restricted minima

Introduce logarithmic spectral coordinate \(v=\log(s/L)\) and widths

\[
W=\log(S/L),\qquad d=-\log\rho,\qquad
b=\log(u/\ell),\qquad
w_0=\min(d,b),\quad w_1=\max(d,b),\quad D=d+w_0 .
\tag{3.1}
\]

The quantities \(d,b\) correspond to the clear and cross cutoff shifts, not to detector dimensions or exposure lengths.

**Theorem 1 (ordinary continuous pure spectral row space, v178).** In the common model without added marks, a real continuous weight \(f:[L,S]\to\mathbb R\) has \(\int f\,dP\) identified from the actual complete ordinary law if and only if

\[
 f\in \operatorname{span}\{1,s\}
 +\mathbf1_{W<d}\operatorname{span}\{s^3\}
 +\mathbf1_{W<b}\operatorname{span}\{\log(s/s_{\rm ref})\}.
\tag{3.2}
\]

Both inequalities are strict. In particular exact clear contact \(W=d\) excludes the cubic row, and exact cross contact \(W=b\) excludes the logarithmic row. These exclusions are witnessed by actual positive unit equal-law source pairs with the other special row preserved. In the broader continuous weight classification, all weights outside the displayed space admit actual equal-law contrasts. This is the earlier accepted optical theorem, not a new derivation here.

Let \(m_{\rm an}(W)\) and \(m_{\rm step}(W)\) be the least numbers of added named HIT labels needed for uniform identification of (2.3) in their respective classes, for this fixed known \(\rho,L,S,K,A\). A count zero is allowed. Uniform means identification for *all* admitted source laws, not merely those satisfying a favorable spectral prior.

**Theorem 2 (real-analytic class, v231).** For legal masks real analytic on the connected spectral interior,

\[
\boxed{
 m_{\rm an}(W)=
 \begin{cases}
 0,&W<w_0,\\
 1,&w_0\le W<w_1,\\
 2,&W>w_1.
 \end{cases}}
\tag{3.3}
\]

At \(W=w_1\) the accepted class-wide statement is only \(1\le m_{\rm an}(w_1)\le2\). If \(d=b\), the middle interval is empty, and the common contact belongs to this unresolved boundary. The lower for \(W>w_1\) states: for **every fixed legal single analytic mask**, there is an admitted pair of actual positive unit joint probabilities with identical \(T,O,M\) fields and a nonzero difference in at least one entry of (2.3). The pair may depend on the mask; no uniform gap in target value is asserted.

**Theorem 3 (deterministic finite-step class, v215, concise v219 proof).** For legal mutually exclusive finite-step deterministic color assignment,

\[
\boxed{
 m_{\rm step}(W)=
 \begin{cases}
 0,&W<w_0,\\
 1,&w_0\le W<D,\\
 2,&W\ge D .
 \end{cases}}
\tag{3.4}
\]

In particular a binary finite-step assignment can be designed to jointly identify (2.3) exactly if and only if \(W<D=d+\min(d,b)\). Two added labels, i.e. three color outcomes on HIT, suffice throughout every finite band. At the two displayed class boundaries equality is assigned to the larger label count.

**Proposition 4 (a contact refinement, v233).** Fix \(W=d\). Suppose one legal fixed single mask \(h\) extends real analytically across a connected neighborhood of the closed band and the eight functions

\[
1,\ h,\ s,\ sh,\ s^3,\ s^3h,\ \log s,\ h\log s
\tag{3.5}
\]

are real-linearly independent there (equivalently on the interior). Then that mask has an actual positive full-category equal-law pair with different cubic scalar \(T_C\). No nonzero consecutive order-\(0,\ldots,7\) endpoint Wronskian is required. This covers one subclass at the larger analytic contact when \(d\ge b\); it is not a class-wide solution at \(W=w_1\). In particular it does not cover exceptional ratio masks or genuinely nonextendible interior-analytic masks at clear equality, and says nothing about the larger cross contact when \(b>d\).

## 4. Analytic class: proof by reduction to actual optical aliases

This section gives the upper constructions and the exhaustive reduction in the accepted v231 argument. The extensive analytic multiplier, confluent determinant and Mellin/cofactor proofs are named as precise optical lemmas, with the independently reviewed reader leaves identified in Appendix A. They cannot be replaced by a calculation of finitely many observed jets.

### 4.1 Upper bounds, including the smaller contact

Theorem 1 identifies both targets without labels for \(W<w_0\). When \(w_0\le W<w_1\), exactly one ordinary target is missing. Choose the appropriate direct matching mask from

\[
g_C(s)=\frac{s^3-L^3}{S^3-L^3},\qquad
g_X(s)=\frac{\log(s/L)}{W}.
\tag{4.1}
\]

Both are legal probabilities with real-analytic extension across the positive closed band. The known true incident mass of the tagged submeasure, determined by (2.4), identifies its affine target:

\[
T_C=L^3+(S^3-L^3)\int g_C\,dP,\qquad
T_X=\log(L/s_{\rm ref})+W\int g_X\,dP .
\tag{4.2}
\]

Summing the actual HIT fields recovers the ordinary other scalar. The actual ordinary contact alias excludes zero labels at the smaller boundary; hence one is minimum in the stated intermediate regime. When both ordinary rows are missing, the two legal analytic masks \(h_1=g_C/2,h_2=g_X/2\) have nonnegative sum at most one. Substitute ∫g_C dP=2∫h_1 dP and ∫g_X dP=2∫h_2 dP into (4.2). This proves an upper of two at all widths, including the larger contact. The residual probability may vanish at the top endpoint, which is legal for the exact observation model.

The question is thus whether one analytic mask can recover both when both strict separation guards fail. The lower requires the genuine full-image response of the same fixed mask, not an isolated spectral normalization identity.

### 4.2 Strict both-overlap reduction

Assume \(W>w_1\). There exists a smaller closed interior band \([L',S']\subset(L,S)\) still satisfying \(\log(S'/L')>w_1\). This follows from strict slack and is important: every given interior-analytic mask is analytic across this smaller closed band, irrespective of its actual endpoint values on the original bracket. All optical aliases used below can be taken within the admitted interior range. Extending a bounded signed spectral density by zero introduces no derivative of that extension in the physical observation formula. The resulting laws are admitted on the original band; if desired, mixing in the same positive full-band reserve leaves the equal-law property and a nonzero scalar difference intact. No mask or operator changes in the reduction.

Put

\[
V_4=\operatorname{span}\{1,s,s^3,\log s\}.
\tag{4.3}
\]

Using \(\log(s/s_{\rm ref})\) would give the same space. The eight-function span \(V_4+hV_4\) has dimension at most eight. Analytic relations are preserved on every nonempty open interior subinterval by the identity theorem.

If the eight functions in (3.5) are independent, the accepted nonexceptional analytic alias lemma (A2) applies. It constructs actual positive equal-full-law sources for the ordinary and tagged fields with nonzero cubic difference under strict clear overlap. The central basis is the confluent limit of known active optical derivative rows; it is not the list of all observed data. The weak-edge annihilation and matched endpoint Green flux in the lemma give equality for the **literal clipped transfer at every real frequency**, not merely its central expansion. Since \(W>d\), a suitable interior contacting subband is available. This rules out joint identification in this branch.

Otherwise, nontrivial real coefficients give

\[
Bh=A,\qquad
\begin{aligned}
A&=a_0+a_1s+a_3s^3+a_L\log s,\\
B&=b_0+b_1s+b_3s^3+b_L\log s,
\end{aligned}
\quad A,B\in V_4,\quad B\not\equiv0 .
\tag{4.4}
\]

Indeed a relation among the eight functions can be grouped as an element of \(V_4\) plus \(h\) times an element of \(V_4\). Independence of the four functions in (4.3) implies the latter element cannot be zero in a nontrivial relation. We use (4.4) pointwise, not a division by \(B(s)\) at zeros. No unique or reduced representation is needed: choose one nontrivial relation and use its coefficients for the branch classification.

### 4.3 Exhausting the ratio cases

The following table states the exact accepted branch lemmas used in the lower. The pairs are signed perturbations of positive normalized compact sources, converted into genuine positive unit pairs by the constructions in the cited leaves. The \(\Delta\) notation describes differences of true incident scalars. A nonzero gap in either coordinate suffices.

| Condition in (4.4) | Required width | Guaranteed contrast | Accepted lemma |
|---|---|---|---|
| \(b_L\ne0\) | \(W>b\) | \(\Delta T_X\ne0\) | A3, log-denominator |
| \(b_L=a_L=0\) | \(W\ge b\) | \(\Delta T_X\ne0\) | A4, common finite-power multiplier |
| \(b_L=0,\ a_L\ne0\), and (\(b_3\ne0\) or \(a_3=b_3=0\)) | \(W>d\) | \(\Delta T_C\ne0\) | A5, second-confluence |
| \(b_L=0,\ a_L\ne0,\ b_3=0,\ a_3\ne0,\ b_1\ne0\) | \(W>\max(d,b)\) | \(\Delta T_C\ne0,\ \Delta T_X\ne0\) | A6, affine nonconstant denominator |
| \(b_L=0,\ a_L\ne0,\ b_3=0,\ a_3\ne0,\ b_1=0\) | \(W>\max(d,b)\) | \(\Delta T_C\ne0,\ \Delta T_X\ne0\) | A7, constant denominator |

All five coefficient branches are covered, in addition to the independent case of §4.2. For clarity, the logic and physical role of each branch are as follows.

* A nonzero log denominator is handled by an auxiliary actual weighted-field null, retaining the appropriate log-squared contrast, followed by multiplication by \(B\). The pointwise equality \(hB=A\) transports the actual null to the tagged field. This is the A3 construction for strict cross overlap. A separately accepted exact-cross-contact result for this particular family is discussed in §6.
* If neither numerator nor denominator has a logarithm, both belong to a finite real-power span. The common-multiplier theorem (A4) is applicable to one legal mask with exactly the identity (4.4); even a zero of \(B\) is allowed. It gives a genuine log alias at and above the cross contact.
* If only the numerator has a logarithm, but the denominator has cubic term or there is no cubic term in either polynomial part, the A5 second-confluence proof supplies the necessary endpoint flux with a nonzero cubic marginal, under strict clear overlap. It does not assume a nonvanishing denominator or treat a masked field as a known scalar row.
* The remaining case has \(a_3a_L\ne0\) and a denominator affine in \(s\). When its linear coefficient is nonzero, the A6 auxiliary Mellin and localized moment construction gives the actual both-target alias after multiplication by this affine denominator.
* Finally \(B=b_0\ne0\) is constant. The numerator may contain a genuine \(a_1s\) term alongside its cubic and log terms. The accepted A7 construction cancels the full actual three-term weighted optical field, not merely the scalar \(\int s\,dP\). The earlier fixed affine cubic–log result is the special case \(a_1=0\); it alone would not justify the general final branch.

This list is exhaustive by the coefficient tests: first the denominator log coefficient, then the numerator log coefficient, then the cubic coefficients, and finally the denominator linear coefficient when those earlier branches fail. The last denominator is nonzero constant. Every required strict width follows from \(W>\max(d,b)\). The branch proofs keep the same fixed legal \(h\); their positive source pair may vary with \(h\). The cited lemmas provide equality of the complete literal ordinary and tagged fields. Equation (2.2) then gives equality of residual HIT and pooled true MISS. Together with §4.2, this excludes every one-label analytic design in the strict both-overlap regime. The two matching analytic tags in §4.1 finish Theorem 2.

Nothing in this argument uses a finite central-jet obstruction as though it were a full-field null. The existence of a finite-dimensional multiplier dichotomy is not itself an optical lower bound: every row of the table requires its separate genuine actual optical witness.

## 5. Deterministic finite-step class: proof reduction and contrasting geometry

The proof uses two accepted ingredients about known disconnected spectral supports, each on the same actual calibrated ordinary optical law applied to a color's finite positive submeasure.

1. **Clear-shift ingredient.** Strict separation between a compact spectral support and its shift by \(d\) on the log axis suffices for cubic recovery. For finite actual nondegenerate same-color intervals, a scaled overlap or exact shifted contact gives an actual local positive cubic ambiguity, supported in the implicated intervals and with no spectral endpoint atoms.
2. **Finite-island log ingredient.** A known finite ordered list of disjoint narrow closed interval hulls (and allowed isolated singletons) admits log recovery if each individual interval has log width strictly below \(b\). The accepted proof uses an actual cross-only lowest-group partial gap to recover the clipped group cross field, then removes that group and repeats. It does not demand a globally cross-separated hull. A genuinely present full interval of width at least \(b\) admits the ordinary actual log alias, including equality.

These are the precise dependency forms used in the reviewed concise v219 proof (Appendix A, B1–B3). For any fixed color, use its known containing closed support. Seam assignments of the real mark are specified once; containing closures may include the seam on both sides, but recoverability on the enlarged supports handles every permitted true atom. For lower witnesses, ordinary density differences make the finitely many seam values irrelevant.

### 5.1 Binary lower

Write \(K_0,K_1\subset[0,W]\) for the unions of the closed nondegenerate interval cells belonging to the two colors. If a color has consecutive same-color cells, merge their interiors and ignore isolated seam choices for this lower. The two unions cover \([0,W]\). A necessary condition for joint recovery is

\[
 K_i\cap(K_i+d)=\varnothing,\quad i=0,1,
\tag{5.1}
\]

because otherwise the accepted same-interval or two-interval clear contact/overlap witness stays in one color up to spectral null sets. Its actual cubic ambiguity persists in every category.

At every genuine interior seam \(v\) between different-color interval interiors, \(v\) belongs to both closed unions. Such a seam must lie strictly in \((W-d,d)\): if \(v+d\le W\) or \(v-d\ge0\), the point at distance \(d\) belongs to some color whose closure also contains \(v\), contradicting (5.1). When \(W\ge2d\) there is consequently no permissible genuine seam; a single color covering the band interior then already has an actual cubic alias. If \(W<2d\) but \(W\ge d+b\), the first wing of length \(W-d\ge b\) has no genuine color switch. The actual log contact/overlap witness can be supported there, with ordinary spectral density. This gives the strict binary necessary width

\[
W<\min(2d,d+b)=d+\min(d,b)=D,
\tag{5.2}
\]

including failure exactly at equality. It is not a claim that a sufficient geometric closure criterion must be necessary for an arbitrary measurable mask; here (5.1) follows from actual positive aliases of finite interval cells.

### 5.2 Binary upper

For \(W<D\), choose equal first and last stripe widths \(c\) with

\[
\max(0,W-d)<c<\min(b,W/2).
\tag{5.3}
\]

The interval is nonempty by (5.2). Choose an even number \(N\ge4\) of stripes, making the \(N-2\) interior stripes equal length \(y=(W-2c)/(N-2)\), with \(0<y<b\). Assign alternating colors; take the cells half-open at their right endpoints except the last, which includes the final endpoint. The first and last colors differ. Thus each color's whole containing hull has width \(W-c<d\), so its raw cubic row is identified. Every same-color stripe has width less than \(b\); individual stripes of that color are separated by positive gaps. The finite-island log ingredient identifies that color's raw log integral even when the global cross-shift sets overlap. Sum both raw integrals across the two actual colors to recover (2.3).

This is the already reviewed concise construction; the original branching-gap-graph proof remains an independent historical route to the same deterministic statement.

### 5.3 Three colors at arbitrary finite width

For any finite \(W\), choose a nonnegative integer \(n\) such that \(y=d/(3n+3/2)<b\). Form stripes of width \(y\), truncating the last positive stripe to the band endpoint, and assign color \(j\bmod3\). All stripe widths are at most \(y<b\). For any two points in the same-color closed containing stripes, their difference has the form \(3ky+\delta\), \(k\in\mathbb Z,\ |\delta|\le y\). The distance from \(d\) to \(3y\mathbb Z\) is \(3y/2\), hence the difference remains at least \(y/2\) away from \(d\). Cubic support separation is strict for each color. The finite-island log ingredient applies because each stripe is narrow. This gives both raw targets through three exclusive actual HIT colors with two added labels. There is no new incidence or separate observation of a pupil component.

The ordinary theorem, binary exact threshold and universal three-color upper yield Theorem 3. The minimum counts reflect the deterministic interval-step constraint; the number or physical size of transitions of a fabricated filter is not a cost variable in the theorem.

## 6. The larger analytic contact: partial results only

The argument of §4.2 uses strict slack to enter an analytically regular closed interior subband with both strict overlaps. That step cannot be applied at \(W=w_1\). Several constituent lemmas do hold at certain equalities, but the following explicit qualification is necessary to avoid an unsupported exhaustive assertion.

The finite-real-power common-multiplier family (A4) retains its log nonidentification at exact cross contact. The log-denominator exceptional ratio family has a separate accepted exact-cross-contact extension (A8). The original nonexceptional clear-contact proof (A2) required nonzero consecutive Euler-jet Wronskians at both actual endpoints. Proposition 4, the accepted higher-selected-jet theorem (A9), removes that specific Wronskian guard for a mask analytic across the **closed** band. The original hypotheses for exceptional ratio families and their own contact guards remain distinct.

For the reader, the key improvement of A9 is finite analytic jet injectivity at each endpoint, not a new observed derivative. With \(E=s\,\partial_s\), independence of the analytic family (3.5) gives a finite spanning set of endpoint row vectors \((E^n f_i(e))_{i=1}^8\) at each \(e=L,S\). Otherwise a nonzero combination is flat there, contradicting analytic extension and independence. The selected eight orders may differ between endpoints. The reviewed proof takes a common finite derivative order higher than both selected lists, applies the known normalized active-branch confluence to those lists, and combines two annihilators with left endpoint weights to match the actual leading-coefficient and Green flux guards at both endpoints. The selected-jet confluence is the same four spectral primitives and their \(h\)-products; it does not assume a lower bound on a consecutive Wronskian in the interior.

A9 verifies literal weak clipping at every physical threshold, with polynomial edge factors killing point-distribution residuals; it enforces the matched clear cutoff \(L=\rho S\) with the correct inner factor \(\rho^2\), and zero tag flux. The common denominator-cleared Hermite potential is constructed on the true closed band. The resulting finite adjoint density has zero total signed incident mass, a nonzero cubic marginal, and zero ordinary and tagged transfer for every real frequency. The proof uses a positive baseline reserve in the same admitted spatial support to obtain the actual normalized positive pair. No extension of a nonflat source potential by zero is differentiated into fictitious endpoint atoms.

This independent contact lemma is valuable precisely for its limited scope. It does not provide finite endpoint jets for a genuinely nonextendible interior-analytic \(h\). The exceptional ratio branches are not made nonexceptional by choosing more derivatives. When the larger contact is the cross threshold, the clear-contact theorem does not automatically apply. Even for \(W=d\ge b\) and analytic masks extending across the closed band, class-wide contact requires the remaining exceptional cases. Thus the exact minimum at \(W=\max(d,b)\) remains open between one and two in the analytic class, and the comparison below must respect that boundary.

## 7. Exact comparisons and interpretation

The contrast between (3.3) and (3.4) is not monotone with smoothness. Put \(w_1=\max(d,b)\) and \(D=d+\min(d,b)\). Where \(w_1<D\), the open interval \(w_1<W<D\) has \(m_{\rm an}=2\) but \(m_{\rm step}=1\). Where \(D<w_1\), the interval \(D\le W<w_1\) has \(m_{\rm an}=1\) but \(m_{\rm step}=2\). If the thresholds coincide, the two formulas agree away from that boundary, but analytic equality is still not settled. The classes themselves are not nested, so these opposite inequalities are consistent.

**Example 1: a deterministic advantage.** Take \(\rho=1/2\) and \(S/L=7/2\). Then \(d=\log2,\ b=\log3,\ w_1=\log3,\ D=\log4\). Both ordinary separation guards fail strictly and \(w_1<W<D\). Dividing the band geometrically into two intervals at \(s=\sqrt{LS}\) gives two narrow subbrackets of ratio \(\sqrt{7/2}<2<3\): one deterministic tag suffices by Theorem 3 (indeed this split already has both strict local guards). Every fixed connected-interior analytic single mark fails by Theorem 2, and two analytic matching marks suffice. Hence exactly one versus two added labels.

**Example 2: an analytic advantage.** Take \(\rho=3/4\), \(S/L=2\). Here \(d=\log(4/3),\ b=\log7,\ D=\log(16/9)\) and \(D<W<b=w_1\). The log row remains ordinary-identified, the cubic row does not, and the single matching analytic cubic mark \(g_C\) gives joint identification. The deterministic necessary width (5.2) excludes every finite-step binary assignment, and the cyclic three-color construction succeeds. Hence exactly one analytic versus two deterministic added labels. These examples are exact symbolic comparisons of the reviewed optical theorems, not simulations or newly computed performance estimates.

The comparison also identifies a meaningful limit of direct spectral encoding. A fixed finite family of legal common-real-power multiplier masks fails to restore the log row at or beyond actual cross contact W≥b despite any fixed finite number of such marks in that family, while the matching log mask in (4.1) directly restores it. A separate finite log-polynomial common-multiplier family fails to restore the cubic row at and beyond clear contact. These reviewed family-specific failures (A4 and Appendix A, C1) illustrate why an allowed mask family matters. They are not blanket lower bounds against every legal mask: the analytic matching upper and the finite-step construction are explicit counterexamples to such blanket reasoning. The present analytic one-mask exhaustive result is a different and sharper statement than failure of one chosen polynomial or rational family.

For the larger unrestricted class of all known Borel legal masks, existence of a successful design in either subclass remains a valid upper bound. Where the ordinary chart already identifies both targets, the unrestricted minimum is zero. Where the ordinary chart fails and either accepted class proves a one-label construction, it is one. Elsewhere the present results only bound the unrestricted minimum between one and two via the universal two-label matching upper and ordinary lower. In particular the present proof leaves the wide freely graded/measurable one-label question unresolved in regimes without an accepted one-label construction. Neither subsection's restricted two-label lower settles it, and the analytic larger equality must not be filled by extrapolation.

## 8. Scientific scope and conclusions

The model is a calibrated idealization of a broadband normalized optical capture law. Such a model makes precise how pure incident spectral weights can be recovered or lost under a fixed pupil and under restrictions on spectral marking. A true weighted spectral mean can be scientifically meaningful without observing a wavelength for every incidence. Nevertheless the special cubic/log pair here is an optical-information theorem, not a universal prescription for physical energy weighting, a standard passband, or an absolute flux. The symbol \(s\) has a fixed calibrated reciprocal-cutoff interpretation; replacing it by an uncalibrated spectral coordinate changes the question.

The mathematical distinction rests on exact means and genuine positive indistinguishable sources. The accepted results do not supply an achievable small-error measurement budget, a statistical precision guarantee, a construction of a physical optical filter that realizes arbitrary same-kernel routing, or robustness to an unknown pupil, gain, phase or chromatic registration. In particular no raw incident spectral scalar is being identified with a centered spatial covariance or a physical shear. The labels are ideal legal category functions; practical constraints could invalidate that ideal design class and require a different problem.

Established forward annular-aperture transfer and its conjugate-aperture autocorrelation interpretation are contextualized by O’Neill [1] and the linked erratum [2]; the normalized expression (2.1) is independently fixed in A1, not attributed to an uninspected equation. Direct-channel target-response span criteria and graded prefiltering are established in Finlayson–Zhu [3, §II.D Eqs. 7–8 and §III.A Eq. 10]. Torrado et al. [4, §§4.2–4.4 Eqs. 3–8] address weighted normalized measured emission spectra; Wang et al. [5, Fig. 1 and STAR Methods Eqs. 3–7] complementary spectral paths. Neither establishes identical calibrated monochromatic capture between paths or this true-incidence category law. Analytic Wronskian independence is classical [6, Theorem 1], and forbidden-distance coloring is classical [7]. Frieden [8] is a relevant prior inverse-imaging topic; the accessible abstract and Table 1 are insufficient for a complete comparison. These precedents support background tools, not the present full-field classifier or label minima. The existing primary-comparison record distinguishes these accepted actual-field inverse theorems from ordinary graph coloring and direct spectral coding; it is not an exhaustive priority determination. Failure to locate a directly equivalent primary theorem in a bounded search does not establish novelty. The exact optical alias coefficient proofs, their independent reviews, and human reproduction remain central to a submission-level assessment. No empirical validation or venue acceptance is claimed.

We have therefore identified two distinct exact information-count charts under the same calibrated source and observation model: the strict analytic chart with one unresolved class-wide equality, and the complete deterministic finite-step chart including equality. Their disagreement in either direction is a mathematical effect of the mask-class restriction. The remaining unrestricted single-label and larger analytic-contact problems are natural boundaries of the current proof, not failures to be silently filled by a continuity claim.

## References

1. E. L. O’Neill, “Transfer Function for an Annular Aperture,” *J. Opt. Soc. Am.* 46(4), 285–288 (1956). [DOI](https://doi.org/10.1364/JOSA.46.000285).
2. E. L. O’Neill, “Errata: Transfer function for an annular aperture,” *J. Opt. Soc. Am.* 46(12), 1096_1–1096 (1956). [DOI](https://doi.org/10.1364/JOSA.46.1096_1).
3. G. D. Finlayson and Y. Zhu, “Designing Color Filters That Make Cameras More Colorimetric,” *IEEE Trans. Image Process.* 30, 853–867 (2021). [DOI](https://doi.org/10.1109/TIP.2020.3038523).
4. B. Torrado, A. Dvornikov, and E. Gratton, “Method of transmission filters to measure emission spectra in strongly scattering media,” *Biomed. Opt. Express* 12(7), 3760–3774 (2021). [DOI](https://doi.org/10.1364/BOE.422236).
5. P. Wang et al., “A single-shot hyperspectral phasor camera for fast, multi-color fluorescence microscopy,” *Cell Rep. Methods* 3(4), 100441 (2023). [DOI](https://doi.org/10.1016/j.crmeth.2023.100441).
6. A. Bostan and P. Dumas, “Wronskians and Linear Independence,” *Amer. Math. Monthly* 117(8), 722–727 (2010). [DOI](https://doi.org/10.4169/000298910X515785).
7. R. B. Eggleton, P. Erdős, and D. K. Skilton, “Colouring the real line,” *J. Combin. Theory Ser. B* 39(1), 86–100 (1985). [DOI](https://doi.org/10.1016/0095-8956(85)90039-5).
8. B. R. Frieden, “Band-Unlimited Reconstruction of Optical Objects and Spectra,” *J. Opt. Soc. Am.* 57(8), 1013–1019 (1967). [DOI](https://doi.org/10.1364/JOSA.57.001013).

Access qualifications, exact primary passage pins, and background-scope limits: AUTHOR_COMPANION_PRIMARY_CITATION_REFERENCE_TABLE.md. O’Neill's erratum contents and Frieden full text remain restricted; no uninspected equations are attributed.

## Appendix A. Human proof-reproduction route and dependency ledger

The following names are exact reader leaves under focused_shear/manuscript for accepted theorem material. Each main mathematical theorem leaf has its corresponding reviewed mathematical and physical-scope record in the archive; for v231 and v233 the paired suffixes are explicitly _MATH_REVIEW.md and _PHYSICAL_REVIEW.md. The titles below are proof dependencies rather than external scientific citations or a claim that a new computation was performed for this draft. The integrated analytic-class reader leaf is SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER.md, with its reviewed companions. The present manuscript is a standalone author synthesis with paired math-statement and physical editorial PASS readbacks.

### Analytic proof dependencies

- **A1, ordinary baseline:** SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md. Verify actual ordinary normalized transfer, signed native analytic germs with the same source phase, separation of inferred clipped clear/cross fields, strict cubic/log recovery, and positive pure scalar overlap/contact aliases with the independent other-row orthogonality. The full continuous necessity uses the accepted indicial distributional equation, not a fixed-q spin perturbation. For lower witnesses, the total signed incident mass is zero; the spectral marginal of the unspun difference can be nonzero.
- **A2, nonexceptional analytic:** SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS.md. Check independence on the connected analytic interior, active derivative normalization/confluence, selection of the actual interior contacting subband for strict overlap, clipped-edge weak annihilation, actual endpoint Green prescription and unspun positive lift. The old exact-clear-contact statement has the separate consecutive-endpoint-Wronskian guard.
- **A3, log denominator:** SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS.md. Check \(b_L\ne0\), strict cross overlap, the actual auxiliary weighted-field null, isolation of the needed log-squared contrast and pointwise multiplication by \(B\).
- **A4, common real-power multiplier:** SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS.md. Check ordinary finite real-power products, a common non-identically-zero multiplier, the pointwise product relation \(p_i=qh_i\) even at zeros of \(q\), true legal masks and contact as well as strict overlap. No denominator division, fixed known source spectrum or multiple independent reads is assumed.
- **A5, second confluence:** SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS.md. Check the exact coefficient disjunction in §4.3, genuine strict clear overlap, restored rank and matched Green flux. Do not extrapolate its strict statement to unguarded equality.
- **A6, nonconstant affine denominator:** SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS.md. Check the nonzero linear denominator coefficient and nonzero cubic/log numerator coefficients; exact strict both-overlap supported localization, auxiliary weighted nulls, and nonzero two-target contrast after multiplier transport.
- **A7, constant denominator with possible linear term:** SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS.md. Verify the cancellation of the actual full linear/cubic/log mixture; equality of the ordinary scalar \(\int s\,dP\) is insufficient. SCIENCE_HARD_ANNULUS_FIXED_AFFINE_CUBIC_LOG_MASK_STRICT_BOTH_OVERLAP_ALIAS.md is the earlier \(a_1=0\) special case, not a substitute for the general last branch.
- **A8, limited cross contact:** SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_EXACT_CROSS_CONTACT_LOG_ALIAS.md. Contact only for the reviewed family with nonzero log denominator.
- **A9, limited clear contact:** SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_EXACT_CLEAR_CONTACT_HIGHER_ENDPOINT_JETS.md and its paired reviews. Check closed-neighborhood analyticity, independence, finite selected Euler rank at each endpoint, selected-minor confluence, common finite leading order, genuine weak edge cancellation, matched endpoint flux and bounded source coefficients on the true closed band. Do not substitute unbounded endpoint jets or extend to exceptional masks. This lemma has no lower-bound role for the strict theorem beyond what A2 already established.
- **A10, analytic integration:** SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER.md and both paired reviews. Reproduce the exhaustive coefficient partition and the strict interior subband step separately from the constituent proofs. Check all genuine pair equalities for total and tag fields, then residual/MISS via (2.2), and one nonzero target scalar gap. Compare the matching upper scope in AUTHOR_ANALYTIC_MATCHING_HIT_LABEL_EXACT_UPPER_PHYSICAL_SCOPE.md.

The exact v231 integrated author donor is the reviewed real-analytic complete case-cover author note (13,947 bytes). Its mathematical integration review and separate physical-scope case-cover review both passed. The exact v233 author donor is the reviewed higher-selected-Euler-endpoint-jet annihilator proof (14,658 bytes); both independent reviews passed. Original frozen notes sometimes carry a candidate header, recording their seal-time status; use the paired later reviews for the accepted scope.

### Deterministic proof dependencies

- **B1, disconnected clear support:** SCIENCE_HARD_ANNULUS_TWO_NARROW_CLOSED_ISLANDS_EXACT_CUBIC_AND_SINGLETON.md; SCIENCE_HARD_ANNULUS_FINITE_INTERVALS_EXACT_CUBIC_AND_EXPOSED_SINGLETON_CHAINS.md. Read the actual finite-interval local overlap/contact obstruction and strict clear-shift sufficient recovery used in the finite-step proof. Endpoint-only assignments are not a counterpair repair because lower spectral differences are ordinary densities. Other isolated-atom conclusions are not needed here.
- **B2, finite-island log and concise proof:** SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT.md (v218) and SCIENCE_HARD_ANNULUS_DETERMINISTIC_STEP_LABEL_MINIMUM_CONCISE_FINITE_ISLAND_PROOF.md (v219), each with paired _MATH_REVIEW.md and _PHYSICAL_REVIEW.md leaves. Verify that an ordered lowest narrow island [a,b'] and next minimum c>b' admit the actual protected gap \(\max(\ell/a,u/c)<t<u/b'\); this recovers the group's literal clipped cross contribution by native analytic continuation in the auxiliary proof, not by a second measured field. The group raw log row and iterative removal permit every finite collection of narrow islands. The exact finite-island theorem and concise proof are maintained as reviewed proof notes; the longer historical leaf route B3 remains available.
- **B3, threshold and original fallback:** SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_JOINT_SHARP_NECESSARY_WIDTH.md; SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_SHARP_JOINT_CUBIC_LOG_WIDTH_THRESHOLD.md; SCIENCE_HARD_ANNULUS_THREE_CYCLIC_COLORS_EXACT_DETERMINISTIC_STEP_0_1_2_MIN.md. Reproduce (5.1) using actual local aliases including true shifted contact, derive the seam restriction, and check (5.3) and the cyclic margin directly. The accepted unequal-edge branching-gap-graph and cyclic proof routes are historical alternatives, with optional examples in SCIENCE_HARD_ANNULUS_UNEQUAL_FOUR_STRIPE_ONE_TAG_WIDE_JOINT_RECOVERY.md and SCIENCE_HARD_ANNULUS_ONE_ALTERNATING_LOG_STRIPE_TAG_JOINT_RECOVERY_BEYOND_MIDPOINT.md. The concise proof does not upgrade the finite-step class or require any new optical result.

### Optional scope and publication reading

- **C1:** SCIENCE_HARD_ANNULUS_FINITE_LOG_POLYNOMIAL_RATIO_MASK_FAMILY_CUBIC_CLEAR_CONTACT_ALIAS.md, paired with A4 for the complementary fixed family restrictions. These are actual field-lower theorems for their stated legal common-multiplier families, not general graded-mask conclusions.
- **C2:** SCIENCE_PRIMARY_GRADED_VS_DETERMINISTIC_SPECTRAL_TAGS_EXACT_LABEL_SCOPE.md and AUTHOR_BINARY_STEP_THRESHOLD_PRIMARY_CREDIT_AND_PRIORITY_SCOPE.md provide the bounded primary-comparison and scope reading. They should not be described as a completed priority determination.

### Reproduction checklist

1. Fix the exact calibrated operator, positive closed band and compact spatial admission with interior. Verify the normalized literal clipped transfer and the true categorical probabilities (2.2). In particular distinguish the same conditional kernel across mark outcomes at fixed color from an achromatic kernel.
2. Verify A1's independent strict guards and positive contact aliases; mass inferred from a full exact category law is a true incident mass. Do not use data on hypothetical independently observed optical components.
3. Reproduce the matching upper simply by (2.4), (4.1), (4.2); check every endpoint and residual legality. No approximation of the spectral mean is involved in this ideal equality reasoning.
4. Read A2–A7 and A10 in branch order, verifying actual optical weak null, endpoint conditions or compact supported localization, total signed mass zero and nonzero pure scalar marginal. Then check the strict interior-subband reduction and the exhaustive coefficient partition. At ratio zeros verify the multiplier identity instead of dividing.
5. For the finite-step comparison, check B1–B3, the exact seam/contact alias lower, the narrow-stripe support hypotheses, the shift margin and true atom endpoint assignments for sufficiency. Reproduce the two example widths symbolically. Distinguish added labels from the total number of categories.
6. Inspect A8–A9 only with their exact contact guards; retain the larger analytic equality and unrestricted wide-mask problem as open. The older arithmetic fixtures and normalized Fourier-transfer illustration are separate evidence, not verification of the exhaustive optical aliases or real device performance. No re-execution is required by this static proof route.

**Editorial status.** This standalone draft is an author synthesis based on already accepted optical theorems and reviewed proof reductions through v233. The core v223 manuscript and its supplement remain unchanged. Independent editorial reviews passed on the original 47,546-byte donor; the requested copy, citation and navigation clarifications are incorporated here. Human proof reproduction and full priority review remain open. See AUTHOR_COMPANION_FULL_INDEPENDENT_MATH_EDITORIAL_READBACK.md and AUTHOR_COMPANION_FULL_INDEPENDENT_PHYSICAL_EDITORIAL_READBACK.md. No new proof, numerical run, experimental claim, finite-noisy or covariance result, or submission-ready/priority claim.
