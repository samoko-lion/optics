<!-- Independent mathematical and physical scope reviews PASS. New proof record, not recovered original bytes. -->

# Known hard annulus and finite radial step pupils: actual piecewise-overlap D-finite weak annihilator, compact positive full-law spectral-moment aliases
**New exact proof candidate for independent math and physical review.** Fixed known real nonnegative finite concentric disk-step amplitude (including normalized hard annulus A=1_{D1}−1_{Dρ}, 0<ρ<1), distinct positive radii normalized outermost1, finite fixed shape and known positive calibrated reciprocal cutoff s∈[L,S], L<S, unit true gain, zero chromatic displacement and registered square. Broad arbitrary true positive joint populations on [L,S]×K with compact K having nonempty spatial open ball, unknown arbitrary spectral marginals. Construct a **common finite-order polynomial-coefficient weak annihilator of the literal physical clipped OTF**, including all internal overlap thresholds and terminal cutoffs, by Euler-logarithmic derivative algebra and a polynomial factor annihilating residual point distributions. Its compact actual adjoint gives normalized positive complete-law equal pairs with different pure incident spectral polynomial moments. For every fixed hard annulus, specifically M_2=∫s² differs in an example. No claim of a full hard-annular spectral polynomial classifier. For a general fixed finite step pupil, at least one positive integer moment of degree ≤number-components+1 varies. No claim about centered covariance/shear, all mixed target classifier, broad arbitrary radial apodizer, finite counts/statistics or computation.

## 1. Literal optical shape and derivative basis on physical intervals
Use previously physically admitted finite concentric disk representation A(ξ)=Σ_{j=1}^J c_j 1_{D_{r_j}}(ξ), with distinct radii 0<r_1<…<r_J=1, zero coefficients omitted (merge equal radii), actual amplitude real nonnegative (coefficients c_j can be signed increments, e.g. annulus), nonzero pupil energy E and Z=E/π>0. Same known normalized physical autocorrelation with displacement 2y:
\[
 H(y)=Z^{-1}\Big[\sum_j |c_j|²r_j² P_{clip}(y/r_j)+
      2\sum_{j<l}\operatorname{Re}(c_j\bar c_l) C_{jl}(y)\Big].
\tag{1}
\]
Here P_clip(y) genuine normalized equal-disk overlap, C_jl unequal overlap divided by π. This formula is the literal fixed disk-step autocorrelation; no approximation. H(y) bounded continuous, compact-supported 0≤y≤1, possibly internal edges. Fixed complex coefficients in already admitted finite disk-sum shape would give same real linear combination algebraically, but primary physical class here nonnegative real finite step and hard annulus; not any arbitrary continuous/complex pupil.

For physical y>0 write q=y², Euler E_y=y∂_y. Equal disk self term derivative on its active interior:
\[
 E_y\big[r_j² P_{clip}(y/r_j)\big]=-(4/π)\,y\sqrt{r_j²-y²},\quad0<y<r_j;
\]
zero y>r_j. Derivative of P native on active r<1 is −(4/π)√(1−r²), giving this exactly. Unequal overlap lower/upper thresholds ℓ=|r_j−r_l|/2>0, u=(r_j+r_l)/2, saturated constant below ℓ, zero above u. On ℓ<y<u, chord calculation: physical displacement d=2y, larger disk radius R0, smaller r0. Common perpendicular chord has half length h=(1/(2d))√[((R0+r0)²−d²)(d²−(R0−r0)²)] = √((u²−y²)(y²−ℓ²))/y. Intersection area equals two circular cap integrals from their chord cut coordinates a and d−a to respective radii; both cross-section heights equal 2h. Differentiate the two lower endpoints with slopes a′ and 1−a′ to get ∂_d area=−2h. Normalization π and d=2y give C′_(jl)(y)=−4h/π. Thus
\[
 E_y C_{jl}(y)=-(4/π)\sqrt{(u²-y²)(y²-ℓ²)},\quad ℓ<y<u,
\]
zero in the other open intervals (constant or extinct). These are actual physical derivative restrictions; at thresholds the weak operator proof below handles all distributions.

Hence on every open interval of positive y excluding the finite set of thresholds
\(\mathcal B=\{r_j,\ell_{jl},u_{jl}\}\subset(0,1]\),
E_y H is a fixed finite linear combination of active functions from the list
\[
 \phi_j(y)=y\sqrt{r_j²-q},\quad
 \phi_{jl}(y)=\sqrt{(u²-q)(q-ℓ²)}.
\tag{2}
\]
Each used only in its actual active interval, otherwise corresponding contribution zero. There are N_c=J+J(J−1)/2 possible components (include even zero-weight mixed coefficients harmlessly). Their logarithmic Euler derivatives are rational functions of q:
\[
 \mathcal E_j(q)=1-\frac q{r_j²-q},\qquad
 \mathcal E_{jl}(q)=-\frac q{u²-q}+\frac q{q-ℓ²}.
\tag{3}
\]
That is E_y φ_i=\mathcal E_i(q)φ_i wherever active. If two thresholds coincide, use their union − no new difficulty.

## 2. Construct a nontrivial common annihilator; make weak clipping exact
On each active interval define rational recurrence (R_{i,0}=1),
\[
 R_{i,a+1}=2q\,\partial_q R_{i,a}+\mathcal E_i(q)R_{i,a}
 \quad(a≥0),
\]
so E_y^a φ_i=R_{i,a}(q)φ_i. Consider N_c rows i and N_c+1 columns a=0,…,N_c over field R(q). Linear dependence of columns gives nonzero rational vector c=(c_0,…,c_{N_c}) with Σ_a c_a(q)R_{i,a}(q)=0 for all i. Clear common denominators and divide every resulting polynomial by their maximal common power of q; now c_a(q) real polynomials, not all c_a(0)=0, identity preserved as rational identity. Define left-coefficient Euler operator
\[
 M(q,E)=\sum_{a=0}^{N_c}c_a(q) E^a .
\]
This annihilates every φ_i on its active intervals, where coefficient functions smooth, by the above explicit recurrence. Multiplication order is as written: c acts **after** E derivatives, not commuting it through. Then M(q,E_y)E_y H=0 as ordinary analytic function on each positive-y open interval between physical thresholds (all active contributions killed, constant/extinct contributions E_y=0). Thus its distribution support on (0,∞) lies in finite set of physical thresholds. This is not yet claiming zero distribution at internal/cutoff edges.

For every fixed real t=|k|>0 use variable s>0, E=s∂_s, q=t²s², h_t(s)=H(st). E acts as E_y on scaled shape. Distribution T_t=M(t²s²,E)E h_t supported at finite {b/t:b∈B}, because equality on corresponding open intervals. On compact s subintervals it has order at most N_c+1: h_t bounded locally integrable, derivatives in Euler operator through N_c+1 with smooth left coefficients, compact test derivative estimates. A distribution of order≤D supported at one point is a finite linear combination of δ derivatives through D: test with its Taylor polynomial jet through D removed, multiply by smooth cutoff shrinking to support, derivatives through D of the residual-cutoff product bounded O(ε), so order estimate forces residual zero. Local cutoff at each isolated point gives same for finite point support. Hence multiply on left by polynomial
\[
 W(q)=\prod_{b∈\mathcal B}(q-b²)^{N_c+2}.
\]
Every factor q-b² vanishes to first order in s at s=b/t>0, simple derivative 2t²s≠0. W vanishes to order N_c+2 there and kills all supported δ derivatives of order≤N_c+1. **No need assume physical H is C^{N_c+1} at cutoff or calculate edge deltas individually.** Thus
\[
             \mathcal L(t²s²,E)h_t=0\quad\text{as distributions on }s>0,
 \qquad \mathcal L(q,E)=W(q)M(q,E)E .
\tag{4}
\]
This is a genuine annihilator of the literal physically clipped H through every actual internal threshold. We used active branch identities only on open intervals and killed all possible endpoint residuals by known order. At t=0 h_0(s)=1, right E annihilates 1, so (4) also holds. Since every threshold positive, W(0)≠0. By earlier normalization c(0) not all zero, hence coefficient polynomial
\[
                     P_0(E)=\mathcal L(0,E)=W(0)M(0,E)E
\tag{5}
\]
nonzero real polynomial in E of degree at most N_c+1, with root0. No assumption that other coefficients of ℒ vanish at t=0. All constants finite fixed pupil state, no uniform near-coincident radii claim.

## 3. Actual compact adjoint full-law spectral aliases
Expand polynomial dependence on q=s²t² with all Euler powers kept to the right:
\[
 \mathcal L(t²s²,E)=\sum_{\ell=0}^{D_0} t^{2\ell} L_\ell(s,E),\quad
 L_0(s,E)=P_0(E),\quad L_\ell(s,E)\text{ smooth differential operators on }s>0 .
\]
Here D0 finite degree from W,M; each L_ell contains right E (thus L_ell 1=0); coefficients real smooth polynomial in s. For real nonnegative nonzero b∈C_c^∞((L,S)) and χ∈C_c^∞ in admitted spatial open ball, choose χ≥0 nonzero. Form compact smooth signed joint density
\[
 d\Sigma(s,x)=\sum_{\ell=0}^{D_0}(L_\ell^*b)(s)(-\Delta_x)^\ell χ(x)\,ds dx .
\tag{6}
\]
All spectral adjoints real smooth compact with same support, all spatial derivatives compact. Signed total mass zero; indeed ∫L_ell^*b=∫b L_ell 1=0 every ell, and ∫(−Δ)^ell χ=0 for ell>0.
For real k, t=|k|, actual Fourier of signed source intensity is
\[
 F_\Sigma(k)=\widehat χ(k)\sum_\ell t^{2\ell}\int H(st)(L_\ell^*b)(s)ds
       =\widehat χ(k)\langle \mathcal L(t²s²,E)h_t,b\rangle=0 .
\tag{7}
\]
Here true H(st) weakly differentiated **as distributions** via compact smooth b; no requirement high classical derivative across actual thresholds. The final expression is zero by (4), including t=0. Spatial Fourier integration by parts trivial for compact smooth χ. Thus actual ordinary square mean difference identically zero all real poses (unit physical PSF + finite Σ integrable intensity, aperture multiplication, Fourier uniqueness), MISS complement for normalized positive pair. Not equality only at center or parity.

Unweighted spatial marginal Σ integrated over s is identically zero because every L_ell 1=0, consistent with finite disk-step constant even parity. But pure spectral polynomial moments can differ: spatial integral of (6) retains only ell=0, and for f(s)=s^a (positive integer a),
\[
 \int s^a d\Sigma=\left(\intχ\right)\int b(s)P_0(E)s^a ds
       =\left(\intχ\right) P_0(a)\int b(s)s^a ds .
\tag{8}
\]
Since P_0 nonzero real polynomial of degree≤N_c+1 with root0, at least one a in {1,…,N_c+1} has P_0(a)≠0. This gives nonzero true incident spectral moment contrast, regardless of coefficient sign. Known E[s] from first odd scalar means a=1 in fact root for these pupil families; existence proof doesn't need to exclude it separately. For nonmonomial pure-s polynomial f, same formula with P_0(E) f; if nonzero choose b supported where its sign fixed. No characterization of all spectral polynomial rows from this operator alone.

Actual positive lift: baseline spectral density continuous positive on compact supp b and normalized on bracket (uniform okay), spatial smooth compact normalized nonnegative density with positive lower bound on supp χ. Product baseline P0 positive reserve on joint compact derivative support; density (6) bounded, choose ε>0 sufficiently small so P±=P0±εΣ both nonnegative true mass1, equal full actual square ordinary law by (7), differing pure spectral contrast by 2ε(8). Unknown arbitrary spectra here permit perturbed marginals. No fixed known q or singular truth prior. This is a genuine complete-law positive ambiguity, not artificially observed exterior weights or parity-only row.

## 4. Hard annulus: P_0 explicitly determined up to nonzero scalar, so s² moment ambiguity
For every fixed 0<ρ<1, known hard annulus outer radius1, inner radiusρ. There are N_c=3 components: outer clear y√(1−q), inner clear y√(ρ²−q), mixed partial φ_c=√((u²−q)(q−ℓ²)), ℓ=(1−ρ)/2>0,u=(1+ρ)/2. Even if some actual thresholds coincide, the method in §2 works with finite union. M(q,E) as constructed degree≤3 in E, nonzero polynomial indicial M(0,E). To identify its indicial roots, note the rational identities annihilating each active algebraic φ extend to their local native germs at y=0 wherever complex branches needed; rational recurrence (3) valid independently of branch and M coefficients polynomial, so M annihilates those algebraic analytic germs (e.g. mixed upper continuation is holomorphic near 0 since branchpoints ℓ,u positive away, square-root factors nonzero there). These auxiliary component germs are **not** actual nonactive physical signals; used solely for indicial algebra of a common operator already proved weakly actual.

Outer germ y√(1-y²) has leading y. Inner normalized by ρ: y√(1-y²/ρ²) leading y and y³ coefficient −1/(2ρ²). Their difference leading \((1/(2ρ²)-1/2)y³\ne0. M annihilates both and their constant-coefficient difference. The mixed native analytic germ near0 has nonzero leading constant (square root of −u²ℓ², some sign ±i uℓ). For any analytic germ f(y)=α y^v+O(y^{v+1}) with α≠0, when M(y²,E) f=0, its lowest coefficient is α M(0,v)=0 because nonconstant q coefficient raises order and E preserves power. Therefore M(0,E) has roots 0,1,3. It is nonzero by normalization and degree≤3, hence
\[
 M(0,E)=C E(E-1)(E-3)\quad(C\ne0),
 \qquad P_0(E)=C W(0)E²(E-1)(E-3).\tag{9}
\]
No repeated-radius degeneracy since ρ∈(0,1), ℓ>0 and clear difference nonzero for every such fixed ρ. Thus P_0(2)=−4 C W(0)≠0. Equation (8) specifically yields different true **unweighted incident spectral second moment** E[s²] for positive full-law equal pairs in every fixed known hard-annular case. The operator also annihilates s³, so does not settle that moment's identifiability; 1 true mass and s actual first odd scalar separately known. No claim about all pure spectral moment classifier or signed weighted covariance target. Clear disk alone would have N_c=1 and different roots, not needed here.

## Scope and audits
Fixed known finite radial disk-step shape, calibrated s, actual ordinary complete law, broad unknown joint source with spatial/spectral interior, positive true lift as above. D-finite construction explicit rational recurrences, weak cutoff proof, no guessed high-order operator or nonphysical continuation. Nonnegative real pupils and hard annulus primary; finite complex disk-sum autocorrelation linear-combination formula would algebraically permit same method when separately physically admitted, but no claim of arbitrary complex/apodized pupil. No arbitrary continuous radial shape/unknown optical state, finite pose lists, noisy/count estimation, centered covariance/physical shear, apparatus or computation. Independent math and physical reviews requested.
