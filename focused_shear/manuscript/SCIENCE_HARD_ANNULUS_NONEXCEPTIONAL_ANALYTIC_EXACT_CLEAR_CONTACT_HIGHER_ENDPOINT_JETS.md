# Exact clear contact, nonexceptional analytic mask: higher selected endpoint jets remove endpoint Wronskian guard

**Archive status v233: independent mathematical and physical scope PASS.** Original review-request language retained as provenance.

**New narrowly scoped proof candidate; independent hostile math/physical review required.** Fixed known normalized hard annulus 0<ρ<1, actual positive reciprocal bracket [L,S] with ρS=L, true unit admitted gain, zero displacement, known registered square, broad arbitrary nonnegative unit joint incident P(ds,dx), compact spatial K with interior, unknown spectrum. One fixed real-valued analytic h on a connected real neighborhood of the **closed bracket** [L,S], pointwise 0≤h≤1 there, conditional same-kernel routing of actual HIT. Complete exact T/O/M fields on open real 2D pose patch. Assume the eight functions
\[
 {cal F}=(1,h,s,sh,s³,s³h,\log s,h\log s)
\]
linearly independent on (L,S), i.e. nonexceptional h not a ratio of V₄ members. We prove actual positive equal-category-law pair with different pure incident cubic at exact clear contact, **regardless whether the consecutive rows 0,…,7 Euler Wronskian vanishes at either actual endpoint**. This handles one subcase of the open larger analytic contact W=max(d,b) when d≥b, d=−logρ,b=log((1+ρ)/(1−ρ)). Does not cover h only analytic in open interval with singular or discontinuous endpoint traces, exceptional ratio masks, or cross contact larger than clear. No arbitrary analytic minimum/contact claim, covariance, statistics, hardware or execution.

Dependency: v217 independently dual-reviewed generic analytic strict overlap and guarded contact author SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS.md. Its actual normalized rational derivative matrix and Green flux proof use consecutive jets through order8. New observation: finite analytic jet injectivity at each endpoint gives potentially nonconsecutive high-order rows; use separate selected determinants with a common additional highest row N and combine them smoothly to achieve nonvanishing highest coefficient at BOTH endpoints, despite different selected rows. Then same weak clipping annihilation and exact endpoint Green argument at finite order N. No perturbing actual band or moving endpoint.

## 1. Finite endpoint Euler-rank lemma

Let E=s∂_s. At each e=L,S, the family of row vectors (E^n f_i(e))_{i=1}^8 over n≥0 spans R⁸. Otherwise some nonzero real linear combination has all E-jets zero at e. Since e>0, Euler and ordinary jets are related by triangular matrices with nonzero diagonal e^n for any finite order; all ordinary derivatives zero. The combination analytic on neighborhood of e hence locally identically zero and by analytic continuation along connected positive band zero on interior, contradict independence. Therefore choose eight distinct finite derivative orders I_e with nonzero jet minor at e. Choose integer N>max(I_L∪I_S), thus N≥8; each I_e⊂{0,…,N−1}. Order N finite but no uniform bound or minimized N. I_L and I_S may differ. This lemma needs genuine analytic extension across endpoints, not merely bounded h with interior analyticity.

## 2. Literal active branches and normalized derivative rows through N

Use l=(1−ρ)/2,u=(1+ρ)/2, r=|k|, z=r², q=zs², y=rs. Actual Hρ=[P_clip(y)+ρ²P_clip(y/ρ)−2C(y)]/(1−ρ²), clear clipped native functions, true cross C constant ρ² below l, partial (l,u), zero above u. Active primitives f_o=P(y), f_i=P(y/ρ), f_c=C(y); E f_j=g_j with
\[
 g_o=c_1rs\sqrt{1-q},\quad
 g_i=c_1(rs/\rho)\sqrt{1-q/\rho²},\quad c_1=-4/\pi,
 \qquad g_c=-(4/\pi)\sqrt{(u²-q)(q-l²)}.
\]
Ratio R_{j,t}=E^t g_j/g_j rational q for every finite t by log derivative recurrence, analytic at q=0 in definite local continuation: R_{o,t}(0)=R_{i,t}(0)=1, R_{c,0}=1,R_{c,t}(0)=0 for t≥1; cross continuation for derivative normalizations only, never substitute it for actual saturated physical cross.

Consider raw matrix from eight columns (1,h,f_o,h f_o,f_i,h f_i,f_c,h f_c), Euler rows n=0,…,N. At any fixed s, subtract primitive value times base1 from primitive column; subtract h(s) times raw primitive, f_j(s) times h column, add h(s)f_j(s) times base1 to product column. Divide each pair by g_j. Result primitive entries zero n=0, R_{j,n−1} for n≥1; product zero n=0,1 and ∑_(k=1)^(n−1) binom(n,k) (E^k h)(s) R_{j,n−k−1} for n≥2 (Leibniz). Replace inner normalized columns by (inner−outer)/q, both primitive and product. These differences divisible/removable at q=0 from above ratios. Result rational-q matrix \({\cal R}(s,q)\) with smooth-in-s coefficients and no h divisions; any eight-row minor equals raw minor divided by q²g_o²g_i²g_c², using fixed column order, generic arguments and exact continuation. All finite rows share same column transformations, so previous consecutive-row proof does not depend on row indices.

For **any selected row set I of eight indices** the confluence minor identity is
\[
 \det {\cal R}_I(s,0)
   =\frac{c_3²(\rho^{-2}-1)^2}{c_1²s^8}\;
       \det[(E^n f_i^0)(s)]_{n\in I,,f_i^0\in{\cal F}},\quad
 c_3=2/(3\pi).\tag{1}
\]
Proof: exactly as v217 but retaining arbitrary finite jets. On fixed closed positive bracket, native small-r clear series f_o=1+c₁rs+c₃r³s³+…, f_i=1+c₁rs/ρ+c₃r³s³/ρ³+…, and definite analytic continuation of partial cross f_c=c_log log r+c_log log s+b₀+O(r²s²), c_log=±4ilu/π≠0, even analytic remainder (integrate its derivative). Replace outer by (f_o−1)/r, inner by [ρ(f_i−1)−(f_o−1)]/r³, and cross subtract c_log log r+b₀; same h-product combinations. Constant-in-s column transformation determinant ρ²r^(−8), so raw minor asymptotic r⁸ρ^(−2)c₁² c₃²(ρ^(−2)−1)² c_log² times indicated F minor (limit valid for any finite selected jets). Normalization divisor asymptotic r⁸ c₁⁴ c_log²ρ^(−2)s⁸, gives (1), no need either minor nonzero away endpoints. Cross branch sign cancels. Thus each chosen I_e has selected normalized square matrix invertible at (e,0).

## 3. Common order-N weak annihilator with nonzero highest coefficient at BOTH endpoints

For e=L,S define determinant operator \({\cal M}^e(s,q,E)\) by retaining the eight normalized rows I_e and appending row N; append test column E^n f on these nine rows, take determinant. Order≤N, no division by a variable-in-s determinant; coefficient of E^N is ±det normalized selected minor, with row N placed last sign consistent. Generic column relations ensure it annihilates all raw eight primitive/h-product functions where active, and constants/h multiples from base columns. Coefficients rational q regular0, smooth s, common denominator polynomial d₀(q) with d₀(0)=1 can clear both determinants simultaneously (all q denominators depend only fixed finite derivative rational ratios, h jets smooth multipliers). Distinct thresholds γ∈{1,ρ,l,u} define
\[
 W_e(q)=\prod_{\gamma\,\mathrm{distinct}}(q-\gamma²)^{N+1}.
\]
Here W_e is edge polynomial, not endpoint Wronskian. For fixed r>0, after denominator clearing, each operator annihilates each physically clipped Hρ(rs) and hHρ(rs) on each open status interval. Residual distribution supported on finite physical thresholds in s, order≤N (bounded input, smooth coefficients, finite differential order). Each edge factor simple root in s at positive r,s, multiplicity N+1 kills every point distribution order≤N there. This yields actual weak annihilation on interior of admitted closed bracket; at r=0 original H=1, hH=h killed from base. No inference about analytically continued actual cross beyond literal active use.

Define combined single operator
\[
 {\cal L}_z =
 W_e(q)d_0(q)\left[
 \frac{S-s}{S-L}{\cal M}^L(s,q,E)
 +\frac{s-L}{S-L}{\cal M}^S(s,q,E)\right],\qquad q=zs² .
\]
Weights multiply on the **left** (no derivative of partition in defining action), so both actual weak nulls persist even if interior leading coefficient vanishes. In ordinary derivative normal form L_z=∑_(n=0)^N c_n(s,z)D_s^n with smooth s and polynomial z coefficients. Highest c_N(L,0),c_N(S,0) nonzero: at each endpoint the corresponding one determinant remains, (1) selected full rank, times s^N, nonzero W_e(0),d₀(0). No global ellipticity or inverse operator invoked. For small r physical outer,inner active, both source determinants annihilate native f_o,f_i and constant individually. Apply L_z to [ρ(f_i−1)−(f_o−1)]/r³, pass to z=0 through finite s-jets, get \({\cal L}_0 s³=0\) everywhere. Also L_z kills constants,h at all z.

## 4. Endpoint rational flux prescriptions using selected rows

At endpoint e choose row functional \({\mathsf B}_e(f;z)=\sum_{n\in I_e}b_{e,n}(z) E^n f(e)\), extend with zero other coefficients through N−1. Prescribe for both endpoints B_e(1)=B_e(h)=0 and all B_e(h f_j)=0. At upper S prescribe B_S(f_o)=z g_o(S), B_S(f_i)=B_S(f_c)=0; at lower L prescribe B_L(f_i)=z g_i(L)/ρ², B_L(f_o)=B_L(f_c)=0. These prescriptions refer to active analytic primitive arguments algebraically; the selected row solve in normalized matrix is rational without square root ambiguity: primitive targets β_j=B_e(f_j)/g_j (selected z or z/ρ², others zero), product targets −h(e)β_j (base targets zero), all O(z); inner difference divided by q=zs_e² regular at0. Cross rows target zero. Selected normalized matrix invertible at z0 by (1), so coefficients b_e,n rational z regular at0. At generic physical active arguments original raw prescription holds by exact pointwise column transformations, inactive constants/h products killed by bases. No need first eight jet rows independent, h(L)=h(S), or actual component at both endpoints simultaneously active except matched pair.

Since L=ρS, selected physical outer at S and inner at L same argument rS=rL/ρ and same Euler derivative when active. Thus actual physical flux B_S(Hρ(rs))=B_L(Hρ(rs)), equals zg_o(S)/(1−ρ²) when active, zero when extinct. Actual hHρ fluxes both zero by prescriptions. Generic frequencies excluding finite endpoint thresholds/poles only, final integrated identity continuity restores them.

Crucial DC cubic mismatch unchanged despite selected higher jets. Expand same finite clear native series, apply regular functionals (finite selected E-orders, convergence all needed s-jets). Divide respective outer/inner by c₁r and c₁r/ρ, using B_e(1)=0. At S, equalities B_S(s)−(z/6)B_S(s³)+O(z²)=zS+O(z²) and B_S(s)−(z/(6ρ²))B_S(s³)+O(z²)=0. Subtract divide z gives B_S(s³;0)=6S/(ρ^(−2)−1)>0. At L, outer RHS0, inner divided RHS=zL/ρ²+O(z²), gives B_L(s³;0)=−6L/[ρ²(ρ^(−2)−1)]<0. These are exact finite DC limits, nonzero mismatch; no derivative at singular actual frequency required.

## 5. Order-N Green realization and actual positive pair on true band

For ordinary derivative form L_z, concomitant
\[
 {\cal C}_z(f,B)=\sum_{n=1}^N\sum_{t=0}^{n-1}(-1)^t
 D_s^t(c_n B) D_s^{n-1-t} f
\]
satisfies ∫B L_z f−∫f L_z^*B=[C]_L^S. At each endpoint, coefficients of f derivatives N−1,…,0 triangular in B jets0,…,N−1 with diagonal ±c_N(e,z), nonzero at z0. Rewrite selected Euler endpoint rows B_e in ordinary derivatives (s>0 finite triangular conversion), solve for ordinary B jets rational z regular0. Multiply all these prescribed jets at both endpoints by common real polynomial D_z(z), regular clearing all denominators and normalized D_z(0)=1 (possible no pole at0). Hermite interpolation with these jets coefficientwise in z gives polynomial test potential B(s,z) in s,z on closed band (ordinary degree in s≤2N−1 enough). Then
\[
 F(s,z)={\cal L}_z^* B(s,z)=\sum_{j=0}^{J} z^j f_j(s)
\]
finite real smooth bounded on **actual closed** [L,S], h analytic extension ensures coefficient derivatives bounded. Here J polynomial degree, distinct from differential order N. No approximation, endpoint sources or smoothing slack, no derivative of extended zero-density outside band. For generic physical r where endpoints smooth and rational flux rows finite, apply Green with literal Hρ(rs),h(s)Hρ(rs). Interior weak annihilation includes all clipped edges; identity justified by cutoff equal B in interior and ordinary endpoint neighborhoods (or distribution Green with subtract smooth endpoint portions). Matched fluxes multiplied by common D_z yield
\[
 \int_L^S Hρ(rs)F(s,r²)ds=0,\qquad
 \int_L^S h(s)Hρ(rs)F(s,r²)ds=0.
\]
All exceptional finite frequencies and r0 restored by continuity of literal clipped kernels, bounded h and finite coefficients on fixed compact. Thus ∫f₀=0. Since L₀s³=0, exact DC Green formula with D_z(0)=1 gives
\[
 \int_L^S s³ f_0(s)ds=-6\frac{S+L/\rho²}{\rho^{-2}-1}\ne0.
\]
This is actual cubic ambiguity not mere finite jet obstruction.

Choose real smooth nonnegative unit bump χ compact inside int K. Actual signed joint density v(s,x)=∑f_j(s)(−Δ_x)^jχ(x), bounded on true compact spectral/spatial support, spectral marginal f₀ds, masszero, nonzero true cubic. Actual normalized pre-square Fourier total and h-weighted fields vanish by above radial responses times common χhat, hence native-square actual T/ordinary residual/one pooled MISS fields equal for every pose. One exhaustive actual mark per true incidence. Positive normalized baseline q₀(s)p₀(x) with q₀ continuous strict positive on actual whole closed band and p₀ smooth compact unit strict positive reserve on suppχ gives genuine nonnegative unit P±=P₀±εv for sufficiently small fixed ε>0. No fixed q, separate observed component, new incidence or arbitrary signed probability. If endpoint h values assigned differently from analytic extension, bounded ordinary spectral difference gives no endpoint atom so same physical zero; primary proof assumes legal closed-neighborhood h.

## Scope and review status

Removes consecutive eight-row endpoint Wronskian guard for *nonexceptional, closed-neighborhood real analytic* single h at exact clear contact W=d. When d≥b this supplies an additional rigorous candidate at open larger contact for that subclass. It is not an umbrella contact theorem: exceptional ratios, merely interior analytic h without finite endpoint jets, cross larger than clear, mixed-mask equality, and unrestricted one-tag design all unproved here. No finite-jet lower substitution, no statistics or covariance, hardware or optical execution. Independent hostile math/physical review requested: arbitrary selected-minor confluence, both endpoint leading coefficients after left combination, actual clipped-edge factor order N+1, rational flux compatibility and Green Hermite jets.
