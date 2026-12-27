<!-- Independent mathematical and physical scope reviews PASS for restricted METHOD limitation and necessary effective equations only; no actual contact alias/recovery. -->

# Contact-only clear threshold bridges: actual effective endpoint distribution equations and precise ordinary-density construction limitation

**Narrow mathematical reduction/obstruction, NOT an alias or recovery theorem for broad contact-only spectra.** Previous strictly positive-overlap signed flow actual linear alias proved and reviewed. A direct point-supported extension of its flow cannot work for ordinary finite radial-polynomial spectral density inputs; denominator-cleared effective contact distributions nevertheless can arise from ordinary coefficients, so this is not an impossibility of all actual contact aliases. Derive precise boundary equations for the restricted finite-polynomial lift and leave contact linear coefficient frontier open. No covariance, counts, hardware or optical execution.

## 1. Fixed model and unresolved scope

Same calibrated known hard annulus D_1−D_rho, 0<rho<1, positive compact reciprocal cutoff, unit true gain/zero displacement, registered native square, compact spatial reserve, unknown arbitrary positive unit joint incident spectrum/morphology. Finite actual nondegenerate ordered spectral intervals I_i individually strict cross narrow (with any singleton colors already truly removable by prior narrow cross peel). Raw scalar f on intervals. Earlier exact complete two-island chart, general cubic coefficient guard, and linear row sufficient matrix M_closed:
    SCIENCE_HARD_ANNULUS_CROSS_NARROW_ISLANDS_TWO_INTERVAL_FULL_ROW_AND_CUBIC_SPACE.md
    with _independent_redteam_audit_20261224.md (10495 B).
Actual first-moment alias construction for positive-length shifted overlaps:
    SCIENCE_HARD_ANNULUS_CROSS_NARROW_ISLANDS_LINEAR_MOMENT_POSITIVE_OVERLAP_ALIAS.md
    with _independent_redteam_audit_20261224.md (9672 B).
These establish true β-identifiability if β∈row M_closed, true alias if β outside row M_pos, where M_closed based on closed shift-overlap components and M_pos on graph using positive-length overlaps only. Cubic coefficient condition separately exact including point contacts. If point contacts join otherwise distinct positive-overlap components, intermediate β frontier remains. This note neither fills nor changes that general frontier. It exacts the boundary equations that a contact-extension of the reviewed Mellin finite-polynomial source construction would have to realize, with no derivative atoms allowed as actual source.

Restrict here ONLY for analytic investigation to finite radial-polynomial unspun lift
    v(s,x)=Σ_(i,j) f_(ij)(s)(−Delta_x)^j χ(x),
finite j, ordinary real integrable spectral coefficients f_(ij) supported on closed I_i (bounded suffices), no spectral δ or derivatives as inputs, compact smooth spatial bump χ with nonzero Fourier near0. Suppose actual radial annular difference zero (or actual full-law zero of this lift, which implies radial equality by continuity and nonvanishing χ over a dense set of directions/radii; we may assume radial identity directly). Physical same-source clear split gives actual clipped summed-clear zero: since source lift radial coefficients multiply common χhat, it yields zero radial clear sum. We derive necessary effective Mellin identities for such candidate; do not assume all broad sources representable this way. Cross-only null and positive reserve further required for an actual alias; these clear equations alone not a construction.

## 2. Actual clear Mellin rows, spectral logarithmic inverse distributions

Let x=log s, d=−log rho, J_i=log I_i; actual spectral log coefficients g_(ij)(x)=exp((1−2j)x) f_(ij)(exp x), ordinary L1 compact in J_i. Their bilateral Laplace transforms
    F_(ij)(p)=∫ exp(−p x) g_(ij)(x)dx
             =∫_(I_i) s^(−p−2j) f_(ij)(s)ds
entire. Along ANY fixed real Re p=c, Riemann–Lebesgue gives F_(ij)(c+iτ)→0 as |τ|→∞ (log support compact, exp(−cx)g L1).

Actual physically clipped clear Mellin H*(p) on Re p>0, recurrence
    H*(p+2j)=R_j(p)H*(p),
    R_0=1,
    R_j(p)=[p/(p+2j)] prod_(h=0)^(j−1)(p+2h+1)/(p+2h+4).
Finite j ratios rational, numerator/denominator same degree, poles only negative even p (after cancellation, possible repeated factors). In particular R_j=O(1) as |Im p|→∞ on any fixed regular vertical line; R_j(-1)=0 for j≥1, R_0(-1)=1, all regular there. True outer and inner response multiplier transforms for interval i
    U_i(p)=Σ_j R_j(p) F_(ij)(p),
    V_i(p)=Σ_j rho^(2j+2) R_j(p) F_(ij)(p).
They are meromorphic rational-coefficient combinations of entire F. Actual global clipped summed-clear null, taking ordinary Mellin of real bounded-near-zero compact-upper-supported response, gives on sufficiently right argument and then as meromorphic identity

    Σ_i [ U_i(p) + exp(−d p) V_i(p) ] =0.                      (1)

Actual physical Mellin factor H*(p) removed on an open regular domain (positive real nonzero), identity theorem, no nonpositive original kernel integration. At p=−1, define actual interval first moments m_i=∫s f_(i0) ds; then
    U_i(−1)=m_i, V_i(−1)=rho² m_i.                             (2)

Choose common real polynomial Q(p) clearing finite R_j denominators, normalize Q(−1)=1 possible by regularity. Let P_j(p)=Q(p)R_j(p) polynomial. Define compact EFFECTIVE distributions on log interval J_i,

    A_i = Σ_j P_j(∂_x)g_(ij),
    B_i = Σ_j rho^(2j+2) P_j(∂_x)g_(ij),

ordinary derivatives in distribution sense. Their Laplace transforms are Q U_i,Q V_i. Sign of derivative multiplication p positive for Laplace kernel exp(−p x). Source f_(ij) still ordinary density; A_i,B_i auxiliary derived distributions, not physical spectral source or separately observed field. Let τ_d denote translation right by d, so exp(−d p) multiplier. Multiply (1) by Q and use Fourier/Laplace uniqueness of compact distributions to obtain exact restricted-source identity

    Σ_i ( A_i + τ_d B_i ) = 0                                  (3)

as distributions in real log-color coordinate. Their supports contained in unshifted J_i and shifted J_i+d closed. No assumption of smoothness of effective distributions at endpoints when underlying ordinary densities have jumps.

## 3. Effective contact endpoint equations for positive-overlap components

For continuum threshold intervals in log coordinate, take bipartite vertices O_i=J_i (outer), Jcopy_i=J_i+d (inner). Graph G_pos edges for positive-length intersection of interval interiors only; components q correspond to compact connected interval unions of their copy intervals (isolated vertex allowed). Two distinct such positive-overlap components have disjoint interiors as subsets of log coordinate, but may share an endpoint if closed threshold graph G_closed merges them by point contact. Same-family intervals disjoint with positive gaps. There can only be finitely many shared contact points; at any one, at most two distinct component unions meet, because each is a nondegenerate interval with disjoint interior.

For each positive component q define derived compact group distribution
    T_q = Σ_(O_i in q) A_i + Σ_(Jcopy_i in q) τ_d B_i.
By (3) total Σ_q T_q=0. On open interior of its union interval q, other component distributions absent, so T_q=0 there. Outside itself no support. Any endpoint of q not shared with another has a small neighborhood where no other component contributes, hence zero there too. Thus

    supp T_q ⊂ finite set of ENDPOINT CONTACTS shared with other positive components.  (4)

Every distribution supported on finite points is finite sum of their δ derivatives, so
    T_q=Σ_(contact ξ of q) Σ_(h=0)^(H_qξ) c_(q,ξ,h) δ_ξ^{(h)}.
At each shared endpoint ξ, adjacent two components q,q' have opposite matching coefficients in total ΣT=0 (or equivalently distributions there sum zero). This is exact auxiliary boundary equation, not actual source atom/singularity. If no contact endpoints for q then T_q=0.

Evaluate its bilateral Laplace transform at p*=−1 using (2) and Q(−1)=1:
    \hat T_q^Lap(−1)=
      Σ_(O_i in q)m_i +rho Σ_(Jcopy_i in q)m_i
      =Σ_(ξ,h) c_(q,ξ,h) (−1)^h exp(ξ).                       (5)
Indeed Laplace of τ_d B_i multiplies exp(−d p), value exp(d)=rho^-1 at−1, times Q(−1)rho² m_i. Laplace of δ_ξ^(h) is p^h exp(−p ξ). Thus exact moment demand of a positive-overlap component may be balanced by its effective boundary distributions at contact. Summing (5) over closed component of G_closed cancels all shared endpoint terms, giving known necessary M_closed m=0. If T_q individually zero (no effective boundary flow), (5) would force M_pos m=0. But (4) DOES NOT force these coefficients zero in general, because effective distributions not measured or required ordinary as source densities.

For purely contact edges graph (no positive intersections at all), each copy interval its own vertex prior to closed merges; (4) says every qU_i and shifted qV_i inverse individually confined to its contact endpoints if actual global clear-null finite radial-polynomial lift exists. This precise auxiliary statement still does not tell whether their nonzero endpoint coefficients can be realized by ordinary source F_(ij) satisfying same physical cross kernels.

## 4. Why direct delta replacement of positive-overlap flow cannot serve as ordinary-density proof

In prior reviewed positive-overlap alias construction one prescribes ACTUAL effective un-cleared transforms U_i,V_i as sums of smooth compact log overlap edge bumps, with matching rho^p translation and compatibility V_i(−1)=rho² U_i(−1). Then solve rational true cross basis rows + clear rows at p*=−1, clear rational denominators, inverse densities smooth compact. At contact-only edge no nonzero ordinary smooth bump inside point intersection; tempting replace edge P_ij(p) by exp(−p ξ) times polynomial (δ or derivatives in true contact log coord) while preserving weighted first-moment demand.

This DIRECT substitution into un-cleared U,V is provably incompatible with ordinary finite radial-polynomial inputs if an indicated multiplier is a nonzero finite point-supported transform. By Riemann–Lebesgue above and bounded R_j along vertical lines, actual U_i(c+iτ),V_i(c+iτ)→0 at infinity on any regular vertical line. A nonzero finite point-supported distribution has Laplace transform Σξ polynomial(p) exp(−p ξ), which cannot tend zero there: divide by highest polynomial degree power (if degree>0), lower degree terms vanish and leaves finite exponential sum with nonzero leading coefficients; nonzero finite exponential sum cannot tend zero since its long Cesàro mean squared tends sum of squared coefficients (distinct frequencies, cross oscillatory mean→0). Thus direct nonzero δ-edge flows as actual un-cleared U,V, or polynomial multiples thereof, cannot arise from those ordinary F_(ij). Simple replacing common smooth unit bump by δ in reviewed strict inverse and multiplying q therefore fails ordinary-density property; no endpoint derivatives authorized. This is a restricted construction obstruction, NOT a proof that true contact linear alias impossible.

Why (4) leaves remaining genuine issue: Q times actual U can be a point distribution even when U itself decays and source densities ordinary (differentiating an interval indicator yields endpoint δ in effective row; no physical source δ implied). More explicitly the rational R_j (proper, poles only negative -λ with λ>0) has inverse Laplace on right equal δ_0 plus finite sum of ordinary causal exponential-polynomial tails
    x^(h−1) exp(−λ x) 1_(x≥0)/(h−1)!,
from partial fractions. Convolving these with compact L1 g_(ij) yields ordinary effective un-cleared densities on one-sided semi-infinite log support, generally analytic tails beyond each interval's right endpoint (constant term delta gives g itself). Thus un-cleared U_i,V_i not necessarily compact to their own actual interval; clearing Q differentiates these tails into compact effective distributions. Such tails could balance through actual contacts even when direct point-bump U,V impossible. A nonzero Q-cleared endpoint distribution in (4) is not ruled out by Riemann-Lebesgue because Q polynomial grows.

A valid ordinary contact-flow alias would have to prescribe these Q-cleared endpoint flux distributions compatible across contacts, select rational cross/clear solve with meromorphic U_i,V_i and enforce that resulting source F_(ij) are ENTIRE compact-log transforms of ordinary densities: all rational poles cancel, no endpoint derivative δ appears in source inverse, and exact cross-only physical null on each intended interval restored. The earlier positive-overlap primitive solution did this for compact smooth U_i,V_i inputs, not for arbitrary point contacts with rational tails. This author did not obtain simultaneous pole cancellation, high-frequency properness and support at contact; no new alias. We leave (4),(5) as exact candidate boundary equations for future genuine construction/extra recovery.

## 5. Restricted smooth-flat finite-polynomial observation, not broad optical recovery

If within this finite radial-polynomial ansatz each g_(ij) is already zero-extended C_c^k with k≥max_j deg P_j, then every A_i,B_i ordinary continuous compact function (weak derivatives coincide classical through k), so each T_q continuous and cannot be supported at finite contacts unless zero. In this RESTRICTED ansatz, (5) implies M_pos m=0. This explains why merely attempting smoother versions of the previous interior bump construction cannot create contact-only first moment flows. It does not establish identification in the stated broad source model, where arbitrary conditional spatial laws and ordinary spectral densities with jumps (or measures) allowed and no fixed finite polynomial representation. Do not assume source endpoints flat or impose this method-specific prior on actual arbitrary joint source. No claim finite k uniform beyond fixed polynomial family.

## 6. Current exact frontier

Previous broad model results unchanged: β∈row M_closed sufficient, β∉row M_pos genuine actual alias from positive interior overlaps, full classifier when row spaces equal. At contact-only merging with different row spaces, precise effective contact boundary equations (4),(5) and direct point-bump obstruction above. Neither establishes actual unidentifiability nor actual extra recovery for intermediate β. Cubic exact shifted-contact coefficient guard independent, not transferred to linear. Any future contact resolution must construct genuine ordinary source or analyze full actual laws beyond this finite Mellin ansatz. No fake derivative atoms, arbitrary rank source assignments, covariance, hardware, counts or numerical execution. Independent mathematical/physical scope review requested.
