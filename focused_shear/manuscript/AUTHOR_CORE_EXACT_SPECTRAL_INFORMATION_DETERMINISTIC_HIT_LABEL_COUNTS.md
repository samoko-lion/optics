<!-- Revised author draft following independent manuscript mathematical and physical readback. Requested copy edits applied; not a submission-readiness or priority certification. All coefficient dependencies retained with internal archive filenames. -->

# Exact spectral information and sharp finite-step deterministic HIT-label counts in broadband annular imaging

**Revised author manuscript draft — theory, for human proof and literature review.** Independent mathematical and physical draft reviews passed at author-draft level; the specified copy clarifications have been incorporated. This draft assembles the independently math- and physical-scope-reviewed ordinary scalar classifier and v213/v215 finite-step deterministic labeling theorems. The companion manuscript proof supplement, **AUTHOR_MATHEMATICAL_SUPPLEMENT_EXACT_DETERMINISTIC_LABEL_COUNTS.md**, contains the detailed deterministic necessity, actual optical gap lemmas and constructions, and proof dependency ledger. The accepted physical-null coefficient lemmas identified there must accompany the manuscript in a final submission. This is not a claim of human sign-off, publication priority, real instrument calibration, journal acceptance, or publication-ready completeness. No new numerical experiment or optical computation accompanies the draft.

## Abstract

Broadband incoherent imaging records a mixture of spectral and spatial source structure. We consider a fixed normalized hard-annular pupil, a registered native-square capture law, and an unknown positive compactly supported joint spectral–spatial source probability. We give the exact identifiable space of continuous true incident spectral scalars from complete exact ordinary mean fields: besides total mass and the linear reciprocal-cutoff moment, the cubic and logarithmic moments are identifiable independently under two strict support-separation conditions. Actual positive equal-law pairs establish failure at both contacts and exclude every continuous row outside this space. For ideal deterministic finite-step spectral labels conditional on capture, with the same optical kernel in every label, let \(W=\log(S/L)\) be the logarithmic spectral extent, \(d=-\log\rho\) the clear shift, and \(b=\log[(1+\rho)/(1-\rho)]\) the mixed-overlap shift. The minimum number of added labels jointly identifying cubic and log is zero if \(W<\min(d,b)\), one if \(\min(d,b)\le W<d+\min(d,b)\), and two if \(W\ge d+\min(d,b)\). The binary lower uses actual clipped optical nulls localized to one color; its matching construction uses narrow edge and interior stripes, and actual finite-island partial-overlap recovery. Three cyclic colors give a universal finite-band upper bound. Each true incidence gives exactly one exhaustive outcome including pooled noncapture. The result is an exact information minimum in the stated deterministic design class, not a finite-noise estimate or a minimum over arbitrary stochastic encoders.

## 1. Motivation and question

Broadband images are integrals of monochromatic optical responses. If spectral distribution and spatial morphology vary together, a calibrated forward map need not determine a desired incident-source integral. The information question considered here precedes noise analysis: **which true incident spectral functionals are determined by the recorded spatial probability field, and how does the answer change when physically captured events receive a known color mark?**

There is a physical motivation for individual spectral targets rather than complete spectrum reconstruction. Given an independently calibrated wavelength map \(\lambda(s)\), the incident mean photon energy is the integral of \(hc/\lambda(s)\) against the incident photon probability. A known continuous passband response similarly defines a mean weight per true incidence. A corresponding absolute weighted flux would require an independently known total-flux normalization. The arbitrary continuous-weight problem includes such scalar targets when their physical calibration and continuity assumptions are met. The two particular functions studied jointly here, \(s^3\) and \(\log(s/s_{\rm ref})\), emerge from the distinct clear and unequal-disk overlap branches of an annular pupil. They give a pair for which the optical information boundary and a sharp restricted encoding count can both be determined. We do not claim that these are standard passband response curves or that any instrument realizes the ideal routing model.

Two distinctions guide the analysis. First, the ordinary information theorem below concerns an arbitrary unknown joint color–position law, not a fixed-spectrum selected-covariance problem. If the full true marginal spectrum is independently supplied, these pure spectral scalars are themselves supplied. Second, the sharp label count is for finite-step deterministic exclusive color assignment, with an arbitrary finite number of interval pieces permitted. A label is a mark on an actual physically captured event, not an extra exposure, a separately observed spectral variable, or an independent second read of the same photon.

Known pupil autocorrelation, spectral coding, and mathematical interval coloring have extensive antecedents. The question here is narrower: exact pure incident spectral information of one calibrated broadband annular mean law, and the minimum added deterministic finite-step color labels for two particular scalar rows. The lower bounds use positive source pairs with identical complete actual probability fields. The sufficient constructions use those same fields, not separate measured clear and cross pupil signals or observed complex Fourier values.

## 2. Fixed calibrated model and theorem statements

### 2.1 Optical transfer, source, and ordinary law

Fix a stationary hard-annular amplitude pupil \(1_{D_1}-1_{D_\rho}\), \(0<\rho<1\), normalized so that the admitted incoherent spatial intensity kernel has unit integral. Let \(s\in[L,S]\), \(0<L<S<\infty\), be the known calibrated reciprocal-cutoff coordinate, with dimensionless optical frequency \(y=s|\mathbf k|\) in the angular-frequency convention. The true admitted gain is one, chromatic displacement is zero, and the translated native square is registered in one common fixed coordinate system.

Put
\[
\ell=(1-\rho)/2,\quad u=(1+\rho)/2,\quad Z=1-\rho^2.
\]
Let \(P_{\rm clip}\) denote the literal normalized clear-disk overlap and \(C_\rho\) the literal mixed disk overlap, normalized by outer unit disk area. The known radial optical transfer is
\[
H_\rho(y)=Z^{-1}[P_{\rm clip}(y)+\rho^2P_{\rm clip}(y/\rho)-2C_\rho(y)].
\tag{1}
\]
Here \(P_{\rm clip}(v)=1-(4/\pi)\int_0^v\sqrt{1-r^2}\,dr\) on \(0\le v\le1\), zero beyond; \(C_\rho\) is constant \(\rho^2\) below \(\ell\), the genuine partial lens on \((\ell,u)\), and zero above \(u\). Thus \(H_\rho\) is continuous, compact-frequency-supported and \(H_\rho(0)=1\). The optical normalization fixes the spatial integral of the admitted PSF, not a measured entrance throughput.

The unknown source is an arbitrary nonnegative unit joint probability measure
\[
\mu(ds,d\mathbf x)\quad\hbox{on }[L,S]\times K ,
\tag{2}
\]
where \(K\subset\mathbb R^2\) is fixed compact with nonempty interior. Neither the monochromatic spectral marginal nor the conditional morphology is prescribed; no spectral-density assumption is imposed, and atoms are allowed. The spatial interior permits the compact positive-density counterpairs used in the lower bounds.

For known monochromatic point-to-square capture probability \(Q(s,\mathbf x;\mathbf p)\in[0,1]\) at pose \(\mathbf p\), the true ordinary HIT mean is
\[
J_\mu(\mathbf p)=\int Q(s,\mathbf x;\mathbf p)d\mu,
\tag{3}
\]
with pooled true MISS \(1-J_\mu\). The data are complete **exact** mean functions at every pose of a nonempty open real two-dimensional patch. Compact optical frequency support makes the actual square mean real analytic. Equality on the patch therefore gives equality everywhere; the dense nonzero set of the known square Fourier multiplier and continuity give equality of the actual pre-square real Fourier fields. No Fourier data, complex pose, or additional optical component observation is assumed. We use \(\widehat f(\mathbf k)=\int e^{-i\mathbf k\cdot\mathbf x} f(\mathbf x)\,d\mathbf x\).

For real continuous \(f:[L,S]\to\mathbb R\), the target is the true incident scalar \(T_f(\mu)=\int f(s)d\mu(s,\mathbf x)\). Identifiable means that every two sources in (2) giving the same recorded complete fields have the same scalar. Write
\[
W=\log(S/L),\quad d=-\log\rho,\quad
b=\log(u/\ell)=\log\frac{1+\rho}{1-\rho}.
\tag{4}
\]
The logarithm reference \(s_{\rm ref}>0\) is fixed; changes to it add a known constant row.

### 2.2 Ordinary scalar theorem

**Theorem 1.** In the calibrated model (1)–(3), the exact identifiable space of continuous pure incident spectral weights is
\[
\mathcal W_{\rho,L,S}
=\operatorname{span}_{\mathbb R}\left(
 \{1,s\}\cup
 \{s^3:W<d\}\cup
 \{\log(s/s_{\rm ref}):W<b\}
\right).
\tag{5}
\]
Both guard failures include equality. In particular \(1,s,s^3,\log(s/s_{\rm ref})\) are independent candidate rows, with actual positive equal-law aliases excluding each missing direction separately.

This is an exact row classification for continuous functions of \(s\) alone in the broad unknown-spectrum model, not for arbitrary discontinuous weights, general joint test functions, or nonlinear central spatial moments.

### 2.3 Deterministic finite-step category law

An ideal deterministic finite-step assignment has a known finite partition of \(\tau=\log(s/L)\in[0,W]\) into nondegenerate intervals whose open interiors receive fixed labels. The number of pieces is unrestricted but finite. Every endpoint, including any spectral atom there, is assigned exactly once. With \(m\) added labels, there are \(m+1\) possible HIT colors \(h_i(s)\in\{0,1\}\), sum one pointwise; color zero is ordinary residual. These marks are routed only conditional on actual spatial HIT, all with the same capture kernel \(Q\). One true incidence gives exactly one outcome with probabilities
\[
J_{\mu,i}(\mathbf p)=\int h_i(s)Q(s,\mathbf x;\mathbf p)d\mu,\qquad
M_\mu(\mathbf p)=1-\int Qd\mu .
\tag{6}
\]
No color of a missed photon is recorded. There are no extra incidents, parallel exposures, or changed kernels.

The observed mean field of color \(i\) is the ordinary field of its actual unnormalized finite positive submeasure \(\mu_i=h_i\mu\). Its true incident mass is identifiable by global exact field inference and pre-square DC normalization \(H_\rho(0)=1\); equivalently the full pose integral of the square mean equals known square area times this mass. It is not the fraction among detected photons. A zero-mass positive submeasure is zero; a positive one can be divided by its now-known incident mass to invoke any unit-law sufficiency on a known containing support, then multiplied back. The scalar target is the sum of the unnormalized group integrals. No known group proportions are assumed.

Define \(m_{\rm step}\) to be the minimum number of extra labels among known deterministic finite-step assignments that jointly identify the two named pure incident scalars \(T_{s^3},T_{\log(s/s_{\rm ref})}\) on **all** sources in (2). The design is chosen from the calibrated known geometry and band, before comparison of unknown source worlds.

**Theorem 2.** A deterministic finite-step binary selector recovering both scalars exists if and only if
\[
W<d+\min(d,b).
\tag{7}
\]
Three deterministic finite-step HIT colors suffice for every finite \(W\). Consequently,
\[
\boxed{m_{\rm step}=
\begin{cases}
0,&W<\min(d,b),\\
1,&\min(d,b)\le W<d+\min(d,b),\\
2,&W\ge d+\min(d,b).
\end{cases}}
\tag{8}
\]
Both equality boundaries move to the higher count. The necessity is that **for each fixed** selector in a failing regime there exist two admitted positive worlds with equal actual complete categories and unequal at least one target. A single pair valid against all selectors or a uniform contrast is not asserted. The count is restricted to deterministic finite-step exclusive routing, not arbitrary measurable binary selectors, arbitrary graded tag probabilities, adaptive optical experiments, or hardware channels.

## 3. Exact ordinary scalar information: proof of Theorem 1

We present the actual optical extraction and the structure of the necessity proof. The full accepted coefficient constructions are precisely identified in the supplementary proof ledger; they are mathematical dependencies, not numerical existence checks.

### 3.1 Actual signed native germs and component splitting

Consider equal-law signed difference \(D=\mu-\nu\). Its actual pre-square Fourier difference is
\[
F_D(\mathbf k)=\int H_\rho(s|\mathbf k|)e^{-i\mathbf k\cdot\mathbf x}dD=0
\tag{9}
\]
for all real \(\mathbf k\). Fix a real unit direction \(\mathbf e\), and let \(G(z)=\int e^{-iz\mathbf e\cdot\mathbf x}dD\). Compact spatial support makes \(G\) entire. On a strict common centered signed interval all clear branches are active, and the cross overlap is actually saturated. The native clear primitive \(P(z)=1-(4/\pi)\int_0^z\sqrt{1-v^2}\,dv\) is analytic near zero and \(P(z)+P(-z)=2\). Let \(H_{\rho,\mathrm{nat}}\) be the normalized central native annular function with the saturated cross term. The holomorphic germs \(F_\pm(z)=\int H_{\rho,\mathrm{nat}}(\pm sz)e^{-iz\mathbf e\cdot\mathbf x}dD\) vanish separately by (9) on the positive and negative one-sided real central intervals, respectively, and hence by the analytic identity theorem. Both use the same source phase. Their half sum gives \(G=0\); their leading odd difference gives
\[
-\frac4{\pi(1-\rho)}\int s\,dD=0 .
\tag{10}
\]
The spatial marginal and first incident spectral moment are exactly determined, independently of any known \(q\).

Adding back the saturated cross term to the normalized center germ gives native summed clear
\[
A(z)=\int[P(sz)+\rho^2P(sz/\rho)]e^{-iz\mathbf e\cdot\mathbf x}dD=0.
\tag{11}
\]
The upper/lower primitive continuations anchored at the active real center are integrated on the corresponding half-planes, justified by compact positive spectrum and compact spatial support. Their real lips are identical on the active branch and opposite imaginary beyond a cutoff, anchored at zero at contact. The arithmetic average of the two lips of (11), with the same source phase in both, yields the **physically clipped summed-clear** field
\[
\widetilde A(t)=
 \int[P_{\rm clip}(st)+\rho^2P_{\rm clip}(st/\rho)]
 e^{-it\mathbf e\cdot\mathbf x}dD=0\quad(t>0).
\tag{12}
\]
Subtract \(ZF_D(t\mathbf e)\) from (12) and divide by two to get actual cross field \(Y(t)=\int C_\rho(st)e^{-it\mathbf e\cdot\mathbf x}dD=0\). Both are inferred from the single actual optical law, not additional measured component arms.

### 3.2 Strict clear and cross sufficiency independently

If \(\rho S<L\), the real interval \((\rho/L,1/S)\) is nonempty; every inner clear is physically extinct and every outer clear active. An outer integrated native germ \(A_o(z)=\int P(sz)e^{-iz\mathbf e\cdot\mathbf x}dD\) is determined there by (12) and zero at the center by identity on its all-active domain. Subtraction from (11) gives the unweighted inner germ \(A_i(z)\) zero. Because \(P(z)=1-4z/\pi+2z^3/(3\pi)+O(z^5)\), the combination
\[
\rho A_i(z)-A_o(z)-(\rho-1)G(z)
\]
cancels constant and linear optical terms before multiplication by the common spatial factor. Its cubic coefficient is \((2/(3\pi))(\rho^{-2}-1)\int s^3dD\). This proves the cubic row without any known weighted source tensor or known spectrum.

If \(\ell S<uL\), a real interval \((\ell/L,u/S)\) places every color strictly within the physical partial cross branch. Its genuine derivative is
\[
C_\rho'(y)=-\frac4{\pi y}\sqrt{(u^2-y^2)(y^2-\ell^2)}.
\tag{13}
\]
Continue the common partial primitive from this interval through an upper-right path avoiding the compact lower-edge interval and staying below upper thresholds, to small positive \(z\). The actual common branch, uniformly for compact \(s\), has expansion
\(C_{\rm cont}(sz)=c\log(sz)+c_0+O(z^2)\),
with nonzero purely imaginary \(c=-(4/\pi)(\pm i\ell u)\). All color-scaled paths use the same anchored branch; compact bounds justify integrated holomorphy. Subtracting \((c\log z+c_0)G(z)\) from the continued cross integral and dividing by \(c\) gives limit \(\int\log s\,dD=0\). This is continuation of the partial branch only, not treating it as the physical saturated cross below its activation. The strict cross condition needs no clear separation, and the strict clear condition needs no cross separation.

### 3.3 Weak clipped indicial necessity outside four rows

The accepted D-finite weak-annihilator lemma (Appendix A in the proof supplement) constructs a finite-order polynomial left-coefficient operator annihilating **literal** clipped \(H_\rho(st)\), in spectral distributions for every \(t\ge0\). Put \(E=s\partial_s,q=s^2t^2\). The operator has form
\[
\mathcal L(q,E)=W_0(q)M(q,E)E,\qquad
P_0(E)=\mathcal L(0,E)=c_*E^2(E-1)(E-3),\quad c_*\ne0.
\tag{14}
\]
To explain the lemma: the Euler derivatives of active clear components are proportional to \(y\sqrt{r^2-y^2}\), and the partial cross derivative root to \(\sqrt{(u^2-y^2)(y^2-\ell^2)}\). Repeated Euler derivatives divided by their root have rational recurrences in \(y^2\); finite rational linear dependence gives \(M\), with coefficients on the left. Clearing denominators and common powers of \(q\) preserves a nonzero indicial polynomial. The weak residual is supported only at finitely many actual positive moving thresholds with bounded distribution order. The left factor \(W_0\) vanishes to sufficient order at each such threshold, killing all residual point derivatives. Thus no unsupported high classical edge regularity is assumed. The roots \(0,1,3\) of \(M(0,E)\) come from the lowest powers of auxiliary native component germs, used solely for indicial algebra; no such germ is substituted for a physically inactive optical signal. The rightmost Euler factor adds the repeated zero in (14).

Expand \(\mathcal L(t^2s^2,E)=\sum_jt^{2j}L_j\), with \(L_0=P_0(E)\), \(L_j1=0\). For real smooth compact spectral test \(\beta\) strictly inside \((L,S)\) and unit smooth spatial bump \(\chi\) compactly supported in \({\rm int}\,K\), the genuine bounded signed density
\[
v(s,\mathbf x)=\sum_j(L_j^*\beta)(s)(-\Delta_{\mathbf x})^j\chi(\mathbf x)
\tag{15}
\]
has actual Fourier null \(\widehat\chi(\mathbf k)\langle\mathcal L(|\mathbf k|^2s^2,E)H_\rho(s|\mathbf k|),\beta\rangle=0\), zero true total mass, and spectral marginal \(L_0^*\beta\,ds\). Weak adjoints pair against the actual clipped optical function. If continuous \(f\) gave zero on every such null, its distribution equation on \((L,S)\) would be \(P_0(E)f=0\). Conjugating by the smooth logarithmic spectral coordinate (with the Jacobian in the dual test) yields the constant coefficient equation with characteristic roots \(0,0,1,3\). Its distributional solution space is the exponential-polynomial span; continuity extends to closed endpoints. Thus necessarily
\[
f\in V_4=\operatorname{span}\{1,s,s^3,\log(s/s_{\rm ref})\}.
\tag{16}
\]
For \(f\notin V_4\), choose real \(\beta\) with nonzero pairing. A normalized positive spectral/spatial baseline with strict floor on the compact perturbation support admits sufficiently small opposite multiples of \(v\). They are actual positive unit joint worlds differing in the named scalar, with equal full ordinary law including true MISS. This is not merely failure of a finite polynomial row description.

### 3.4 Independent positive scalar witnesses at the two contacts

The accepted **unspun** contact coefficient lemmas (Appendix A) supply finite bounded ordinary real spectral coefficients \(f_j\) satisfying
\[
\int H_\rho(st)\sum_jt^{2j}f_j(s)\,ds=0\quad(t\ge0)
\tag{17}
\]
on an admitted contact subband. At clear contact \(a=\rho b'\) the actual endpoint Green-flux construction gives \(\int s^3 f_0\,ds\ne0\) and \(\int f_0=\int sf_0=\int\log(s/s_{\rm ref})f_0=0\). The logarithm neutrality follows from the held zero-frequency Green endpoint functional involving \(M_0D_s\), \(M_0=-s^{-1}D_s^2-2s^{-2}D_s\), with \(M_0D_s\log s=0\); it is not assumed from a cubic contrast alone. At cross contact \(\ell S=uL\) the separate actual closed-hull polynomial-Mellin syzygy yields \(\int\log(s/s_{\rm ref})f_0\ne0\) and vanishing mass, linear and cubic rows. Its equality case uses genuine bounded spectral coefficients without endpoint atoms or exterior support padding. The strict-overlap variants follow by admitted contact subband embedding or the reviewed interior construction; no spectral differentiation is applied after density zero extension.

For both cases lift (17) by the **unspun** signed joint density \(\sum_j f_j(s)(-\Delta_{\mathbf x})^j\chi(\mathbf x)\) with unit smooth compact \(\chi\). The true spectral marginal is exactly \(f_0\,ds\) (higher spatial Laplacians integrate to zero), and the literal normalized optical Fourier difference factors as \(\widehat\chi\) times (17). A positive normalized whole-band baseline and sufficiently small amplitude yield actual positive unit same-law worlds. A fixed-q conditional spatial-spin perturbation would instead have zero signed spatial integral at each monochromatic \(s\), and is not the source of these witnesses. The unspun witness may have nonzero signed spectral marginal \(f_0(s)\,ds\), while the total signed incident mass is exactly zero. When localized a.e. to a single routed HIT category as below, that category's total signed incident mass is consequently zero.

Thus failed clear guard excludes any nonzero cubic coefficient in (16) independently of log; failed cross guard excludes the log coefficient independently of cubic. These separate actual aliases at equality, together with (10), strict sufficiencies and (16), prove (5). With \(B=S/L\), the ordinary dimension is four below both \(1/\rho\) and \(u/\ell\), three below only one, and two below neither. The two thresholds cross at \(\rho=\sqrt2-1\) and \(B=1+\sqrt2\). This is a dimension phase chart across fixed calibrated operators; it is not an optical design optimum.

## 4. Sharp deterministic labeling: proof ingredients

We use the independently reviewed concise replacement of the accepted v213/v215 proofs. Detailed arguments are given in Sections S1–S4 of the mathematical supplement. The original unequal-edge branching and cyclic matching-graph proofs remain accepted alternatives (Appendix A7); the simpler proof below uses the subsequently dual-reviewed finite-island log lemma and does not alter the theorem or design class.

**Two actual disconnected-support optical lemmas.** First, for a known finite compact interval union \(E\) with \(\log E\cap(\log E+d)=\varnothing\), the outer and inner threshold sets are disjoint, with pure-type finite clusters and strict gaps. At each protected gap the inferred literal clipped summed-clear null consists of the fixed active outer and inner native integrals. Compare adjacent gap expressions across each pure cluster and recover its native group integral as zero; summing gives the full outer and inner germs separately, hence cubic via Section 3.2's leading coefficient. This is sufficiency for the known containing support, independent of a global outer-only collar.

Second, if \(E\) is a finite union of separated known compact island hulls \([a_j,b_j]\) with every ratio \(b_j/a_j<u/\ell\), its complete actual field identifies each island's incident log scalar. In the working physical cross null of (12)–(13), process the lowest remaining hull \([a,b']\). If the next hull starts at \(c>b'\), the interval \((\max(\ell/a,u/c),u/b')\) is strictly nonempty; omit \(u/c\) if there is no next hull. Every current color is actually partial and every later color extinct there. Continue this isolated zero partial sum into its two anchored analytic branches, then average the lips to obtain the **entire true clipped cross field of this island zero**. Its genuine small-radius saturated response gives its entire unweighted spatial characteristic zero, and the difference of the two native lips at small radius yields its true log integral zero through the nonzero common log coefficient. Remove precisely the verified entire cross field and aggregate from the working cross equation and repeat. Subtracting merely a recovered scalar, or deleting a continuum group's original full-annular field, would not justify this induction. The all-island sufficiency does not require global disjoint lower/upper cross-threshold sets. Necessity from wide *actual* interval islands is a separate local log alias, not a converse for merely containing hulls. See supplement S1.2.

**Necessary binary width (actual aliases).** Let compact \(K_T,K_O\) be the closures of the nondegenerate log intervals of each color; they cover \([0,W]\). The separately proved actual finite-continuum-interval cubic aliases at shifted contact and overlap, including self-contact and both endpoint orientations, imply that cubic recovery requires neither same-color closure contain a pair separated by \(d\). The bounded-density witnesses lie a.e. in the one actual color, so isolated mask-boundary point choices do not remove them. For \(W\ge2d\), connectedness gives a shared closure point with a \(d\)-shift neighbor in the band belonging to a color containing that same point (the one-color case immediate). If \(W<2d\) but \(W\ge d+b\), every genuine interior color switch must lie strictly in \((W-d,d)\); the initial edge wing of width \(W-d\ge b\) is one color a.e. and supports an actual cross-contact log-changing ordinary density null. These category-local actual positive aliases prove necessity \(W<d+\min(d,b)\), including equality (supplement S2), not a lower bound inferred from geometric method failure.

**Sufficient binary construction.** For all \(W<d+\min(d,b)\), choose fixed \(c\) with \(\max(0,W-d)<c<\min(b,W/2)\) (nonempty strict interval), choose even \(N\ge4\) with \(0<y=(W-2c)/(N-2)<b\), set the first and last stripe widths equal to \(c\), all interior stripe widths equal to \(y\), and alternate two colors. Assign endpoints once. Both color containing hulls have width \(W-c<d\), so the ordinary strict clear collar gives cubic. Every same-color island is individually narrow \(<b\); the accepted finite-island log peeling above gives log, despite possible global shifted cross overlap. No generic endpoint noncollision restriction is needed in this new proof; the historical unequal-edge proof had an explicit one-branching cluster argument and remains independently accepted. Add the two unnormalized category rows (supplement S3).

**Universal three-color construction.** Choose a sufficiently large integer \(n\) and stripe width \(y=d/(3n+3/2)<b\). Color successive stripes cyclically \(0,1,2\), last stripe possibly shorter, shared endpoints assigned once. Any same-color closure difference is \(3ky+\delta\), \(|\delta|\le y\); its distance from \(d\) is at least \(y/2>0\), so known containing supports satisfy strict clear-shift separation and the cubic lemma applies. Every same-color island is narrow \(<b\), and the finite-island log lemma supplies log. This yields two additional labels for every finite \(W\). The earlier accepted matching-cluster path proof likewise gives log for these stripes, but is not needed here (supplement S4).

Ordinary simultaneous exact success is \(W<\min(d,b)\) by Theorem 1. The binary iff and universal three-color upper establish (8), with both equality cases assigned to the larger restricted count.
## 5. Examples, design-family distinctions, and limits

For \(\rho=1/2\), \(d=\log2\), \(b=\log3\). For \(B=S/L\), (8) gives zero labels at \(B<2\), one at \(2\le B<4\), and two at \(B\ge4\). For \(B=8\) or \(16\), the cyclic construction with \(n=1\) and \(y=2d/9\) has respectively 13 full stripes plus one half, and 18 full stripes. These are symbolic examples of the label-count theorem, not simulated image or photon-noise results. The theorem counts labels, not a uniform number of spectral transitions.

For any single continuous target \(f\notin\mathcal W\), a legal matching ideal probability tag \(h=(f-\min f)/(\max f-\min f)\) gives \(T_f\) from its true incident tagged mass; the actual baseline alias rules out zero labels. Thus the freely designed single-scalar minimum is one outside \(\mathcal W\) and zero inside, including sign-changing \(f\) by affine rescaling. This is not a finite-sample score-optimality result. A direct log tag alone can identify log, and a suitable cubic power tag alone can identify cubic.

Separate accepted mask-family results motivate the distinction between kind and number of labels. For any fixed finite collection of legal exclusive masks with a common non-identically-zero finite real-power multiplier \(q(s)\) such that each product \(q(s)h_i(s)\) is a finite real-power sum **pointwise**, there is an actual log-changing complete-category alias whenever \(W\ge b\). The multiplier may vanish; the statement uses products and no unsafe division. A distinct accepted family with \(q\) and each \(qh_i\) finite ordinary polynomials in \(\log(s/s_{\rm ref})\) has actual cubic ambiguity at \(W\ge d\). These are different family restrictions, not a joint impossibility for arbitrary power/log mixtures. For one fixed legal affine mixed tag matching \(A s^3+B_0\log s\) with both coefficients nonzero, joint recovery follows for \(W<\max(d,b)\) because one baseline row is known, while for \(W>\max(d,b)\) an accepted actual equal-category-law alias changes both scalars in the null of their matched combination. Exact larger contact remains open for that fixed family. Precise proof citations for these optional results are in the supplement. These do not prove a universal lower over arbitrary labels.

Whenever both baseline rows fail, arbitrary freely designed ideal masks require at least one extra label and two direct mutually exclusive matching tags suffice: choose suitably scaled affine normalizations whose routing probabilities sum to at most one. The deterministic constructions prove exact one-label success on their indicated region. Beyond the deterministic binary boundary, arbitrary measurable binary, graded or stochastic designs may behave differently: the exact wider unrestricted minimum remains between one and two. The finite-step binary lower uses genuine nondegenerate interval interiors and actual same-color density witnesses, and does not extend to an arbitrary measurable color set merely by taking closure.

## 6. Scientific interpretation and literature boundaries

Required calibration includes ideal normalized pupil shape and scale, known actual incident spectral bracket, unit admitted gain, common registered square and zero chromatic displacement, and known identical spatial kernels for each legal routed category. The theorem assumes these; it does not establish their measurements for a real instrument. Known nonconstant color-dependent survival is a separate effective joint-law problem, and normalizing a pupil does not measure entrance throughput. Exact category mass inference is not a fraction among physically captured events. A spatial support bound is a prior, not inferred from a finite calibration record.

The complete-field analytic identities and noncentral gaps here are mathematical properties of exact observations. They neither supply finite-noise stability nor make analytic extrapolation a proposed finite-count reconstruction rule. Same-kernel abstract marks are not verified realizable color filters, independent photons, detector reads, channels or exposure time. Equations (5) and (8) do not imply practical spectral resolution, minimum photon budget, centered covariance, reduced shear, or an instrumental performance gain.

Forward annular overlap is classical (O'Neill, JOSA 46, 285–288, 1956, DOI 10.1364/JOSA.46.000285, and its erratum). Existing spectral coding and optical response matching include Wells et al. (MIRI, DOI 10.1086/682281), Zhu and Finlayson (DOI 10.3390/s20236882), Sahoo, Tang and Dang (DOI 10.1364/OPTICA.4.001209), and Huang, Ma and Liu (DOI 10.1038/srep40693). These are primary precedents for spectral instrumentation or direct weighted response; the authors' bounded comparison does not establish that their inverse problems are equivalent to the arbitrary unknown joint-source complete-field law here. Classical interval and distance coloring offers the construction vocabulary: Eggleton, Erdős and Skilton, JCTA B39 (1985), DOI 10.1016/0095-8956(85)90039-5, §§5–6, Theorems 8 and 10; and Conley, Marks and Tucker-Drob, Forum Math. Sigma 4 (2016), DOI 10.1017/fms.2016.14 (measurable rotation obstruction). The optical result is not just a two-distance coloring problem, since cross log information is recovered through actual partial-overlap gap identities even with certain shifted-support contacts. Failure to locate a directly equivalent primary theorem in a bounded search does not establish novelty. The classical Frieden (1967) full-text comparison remains an explicit priority obligation before any submission claim. See the accepted bounded primary-credit note cited in the proof supplement.

## 7. Conclusion

The exact ordinary broadband annular information on continuous pure spectral tests has two independent strict threshold directions and actual positive witnesses at their contacts. A sharp deterministic finite-step joint color-count law follows from true category submeasure inference, pure scalar aliases localized to continuum intervals, and sufficient optical gap recovery for two or three deterministic colors. This identifies exactly what the specified ideal observation law can reveal and separates it from both arbitrary encoder optimization and noisy acquisition. The original broad selected-covariance program, singular-world full-source identification, and statistical stability investigations remain complementary distinct problems.

**Supplement and author status.** The companion proof supplement, **AUTHOR_MATHEMATICAL_SUPPLEMENT_EXACT_DETERMINISTIC_LABEL_COUNTS.md**, contains the detailed necessity and sufficiency arguments, all class/quantifier and boundary guards, and exact accepted source-leaf dependency pins; human proof reproduction requires it together with those exact dependency leaves and paired review receipts. The two drafts constitute one proposed author paper with mathematical supplement. The current independently reviewed proof records must accompany them for human checking; no source run, simulation, empirical data, or primary-priority certification was produced here.
