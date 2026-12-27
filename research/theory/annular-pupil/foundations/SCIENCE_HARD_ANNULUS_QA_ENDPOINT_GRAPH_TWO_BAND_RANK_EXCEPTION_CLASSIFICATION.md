**Archive status 2026-12-24: independent mathematics and physical scope PASS within the stated restricted/method model.** Historical candidate wording retained. No empirical calibration, sharp rate or broad full-law converse.

# Exact endpoint-component matrix rank: generic fixed geometry and the two-band exceptional case

**Author rank-algebra candidate, not an optical full-law converse.** These are precise consequences of the fixed quasianalytic effective-source endpoint-component matrix from
optics_hard_annulus_quasianalytic_spectral_profiles_coincident_clear_cross_endpoint_component_graph_exact_stacked_row_rank_sufficiency_20261223.md .
The latter rescues some broad transition-cluster rank-deficient cases by exact endpoint-component separation of the already derived physical clipped summed-clear and cross-only fields. Its rank condition is sufficient only. Here we characterize failure of that matrix for two disjoint bands, and exhibit a genuine rank-deficient fixed geometry. No actual equal-law alias is established. No finite-noise/near-degeneracy inference or execution.

## 1. Notation and generic fixed geometry theorem

Fixed known hard-annular normalized pupil 0<rho<1, c=1/rho>1, ell=(1−rho)/2, u=(1+rho)/2, k=u/ell=(1+rho)/(1−rho)>1, z=rho². All source and observation assumptions of the endpoint-component donor remain in force: true union HIT/complement HIT/MISS, fixed disjoint full positive-length selected intervals B_i=[l_i,u_i] with u_i<l_(i+1), same known q>0, actual exact continuous pose law under fixed registered square, compact source support and the specified local TV quasianalytic effective spectral differences.

Use reciprocal coordinate x=1/t. For each group i its two clear vertices O_i and I_i have endpoint sets E_i={l_i,u_i} and c E_i, respectively. The clear graph joins branch vertices whenever any of these scaled endpoint values coincide. A connected component C supplies row
    L^clear_(C,i)=1_{O_i∈C}+z 1_{I_i∈C}.
The cross graph has group vertices i with endpoint sets E_i/u ∪ E_i/ell. Join groups whenever an endpoint from the first group's set equals one from the second; a component A supplies row
    L^cross_(A,i)=1_{i∈A}.
These definitions are unchanged by the reciprocal coordinate. Sum of all clear rows is (1+z) times the all-ones row. Sum of all cross rows is the all-ones row.

For any finite fixed literal disjoint band geometry, cross equality between different groups i<j requires
    b/a = k
for some a∈E_i, b∈E_j. Indeed same-scale endpoints cannot coincide across strict disjoint groups; equality a/ell=b/u gives this ratio, and the opposite orientation a/u=b/ell is impossible because a<b and ell<u. Thus there are at most 4 binom(K,2) possible ratios r=b/a>1. For fixed intervals the cross graph has only singleton components for every known rho outside the finite exceptional set
    { (r−1)/(r+1) : r=b/a, i<j, a∈E_i, b∈E_j }.
It follows that the endpoint-component stack is full rank for all but finitely many known hard-annular obstruction ratios at any fixed finite literal disjoint geometry. Even if there is a within-group coincidence of cross thresholds, it does not connect two vertices and is harmless. At an exceptional rho the clear graph can also supply missing rows; the exception list is merely sufficient to guarantee the cross graph alone is full rank. By the antecedent and ONLY given its stated prior, this is an exact group-recovery statement at each such fixed parameter, not statistical uniformity in rho.

A geometrically structured version: if all literal band endpoints lie on one multiplicative lattice {a c^j:j integer}, then no cross graph connections between groups are possible whenever k is not an integer power of c, since every ratio of lattice endpoints is one. This allows arbitrarily many exact clear endpoint coincidences while guaranteeing full cross-component rank, for fixed finite bands. No assumption of uniform separation of actual transition intervals is needed.

## 2. Complete rank characterization for TWO disjoint bands

The regime here is exactly two groups B1=[l1,u1], B2=[l2,u2], l1<u1<l2<u2. We claim that the stacked endpoint-component matrix has rank less than two if and only if BOTH of the following exact requirements hold:

(i) the band geometry, for some a>0, is
    B1=[a,ca],     B2=[c²a,c³a];
(ii) k belongs to {c,c²,c³}, equivalently
    (1+rho)/(1−rho)=rho^(−j) for some j∈{1,2,3}.

At these geometries the stacked matrix has rank one. At all other two-band geometries the stacked rank is two. This classifies only this proof matrix, NOT the exact observation-law fiber.

### Clear graph

Endpoints of O1 and O2 are disjoint, and endpoints of I1 and I2 are disjoint, because the original intervals have positive strict gap and common scaling. O1 and I2 cannot meet: all endpoints of I2 exceed all endpoints of O1 since c l2>l2>u1. Hence the only possible adjacencies among the four distinct branch vertices are those of the undirected path
    O1 — I1 — O2 — I2 .
A pair may share two endpoints without changing its single graph adjacency. If the first edge is absent, O1 is a singleton component giving row (1,0); together with the all-groups row from summing clear components this forces rank two. If the last edge is absent, I2 is singleton giving row (0,z), with z>0, likewise. If the middle edge is absent, each component is contained within one literal group, giving rows on each separate group and again rank two. Thus the clear matrix is rank deficient exactly when all three path adjacencies exist, in which case there is one component row (1+z,1+z).

For internal same-group adjacency O_i—I_i, equality of one of l_i,u_i with one of c l_i,c u_i can only be
    u_i=c l_i,
because c>1 and l_i<u_i. If both internal edges occur, write a=l1, then B1=[a,ca] and B2=[b,cb] with b>ca. The endpoint set of I1 is {ca,c²a}, while O2 has {b,cb}. Neither equals ca as b>ca. For a coincidence with c²a, equality cb=c²a would give b=ca, forbidden; the only possible equality is b=c²a. Conversely b=c²a does give that middle adjacency. This proves the exact clear rank-one geometry in (i).

### Cross graph on the clear rank-one geometry

If the clear graph already has rank two, the stack obviously has rank two. Otherwise (i) holds. The cross graph has only two vertices, joined iff some cross endpoint of the high band coincides with some cross endpoint of the low band. By Section 1 this is equivalent to k equal to a ratio between a higher and lower band endpoint. The four such ratios are
    c²a/a=c²,   c³a/a=c³,   c²a/(ca)=c,   c³a/(ca)=c².
Consequently the cross matrix is rank one precisely for k∈{c,c²,c³}; then it has row (1,1), proportional to the single clear row. Else the cross graph consists of singleton groups and the stack has rank two. This proves the assertion.

For each j=1,2,3 the equation in (ii) has exactly one solution rho∈(0,1): its left side increases continuously from 1 to +∞ and its right side decreases continuously from +∞ to 1. The three solutions are distinct because for c>1 its first three positive powers are distinct. An explicit rank-deficient physical geometry is
    rho=√2−1,   c=1+√2,   k=c,
    B1=[1,c],   B2=[c²,c³].
These are strictly disjoint full positive-width bands with positive gaps, common admitted [1,c³] and ordinary known positive q (uniform q admissible). The clear graph is the entire path with exact coincidences at reciprocal endpoints c,c²,c³. The cross graph is connected since, for instance, the high group's lower endpoint c² equals k times the low group's upper endpoint c. The stack therefore has rank one. This is a genuine algebraic failure of the exact endpoint-component method even under the quasianalytic source assumption. It is NOT a constructive optical alias or proof of non-identifiability; the full optical fields may contain further within-component information.

## 3. Boundaries

The result relies only on the explicit rank rows and literal endpoint coincidences, not on unspecified source morphology or nonphysical observations. For arbitrary fixed finite bands, generic obstruction ratio guarantees full cross-component rank as above; no necessity of the finite exception set for full stack or full optical recovery is claimed. The two-band iff is strictly about the stacked component matrix rank. Exact coincident endpoints are not a quantitative near-coincidence stability theorem: the analytic/quasianalytic proof does not supply uniform conditioning or finite-count rates under changing rho, and no unknown calibration conclusion follows.

Independent review requested: graph adjacency/path restrictions, exact internal/middle contact geometry, cross endpoint ratio, generic finite exception set, explicit algebraic obstruction-ratio example. No run.
