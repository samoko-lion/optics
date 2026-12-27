**Archive status 2026-12-24: independent mathematics and physical-scope review PASS for this restricted model.** Historical pending wording below retained. No actual device or numerical validation.

Antecedent fixed quasianalytic isolated-endpoint theorem is already math and physical PASS, notwithstanding historical pending wording.

# Exact coincident-endpoint component graph recovery under a fixed quasianalytic spectral prior

**Author candidate; independent math and physical scope review requested.** This is a relaxation of the distinct-clear-endpoint theorem, not a necessary condition for full-field recovery. It admits exact coincident thresholds, extensive overlapping transition intervals, and a joint use of the independently derived clipped clear-sum and cross-only fields. It depends on the fixed local Denjoy–Carleman effective-weight class from the companion donor, not the broad measurable source model. No finite noisy or hardware claim.

## 1. Model and dependencies

Take the known normalized hard-annular pupil with fixed 0<rho<1, Z=1−rho², ell=(1−rho)/2, u=(1+rho)/2. The normalized annular OTF is
    [H_c(ts)+rho² H_c(ts/rho)−2C(ts)]/Z ,
with H_c the true clipped clear-disk OTF and C the cross overlap, normalized C= rho² for argument≤ell, C=0 for argument≥u. Known positive continuous incident photon density q on fixed compact [L,U]⊂(0,∞), normalized admitted incidence, known zero chromatic shift, actual known registered square, common compact spatial support. A single actual union HIT category selects finitely many known disjoint full closed positive-mass intervals B_i=[l_i,u_i] with strict gaps. Complement HIT and true pooled MISS complete that one incident record. Source conditional measures are compact unit probabilities. Equality of actual exact continuous pose laws is compared on a nonempty open two-dimensional patch.

For two compared worlds assume the effective differences M_i(s)=q(s)(mu_s^(1)−mu_s^(2)) on the open band interiors are locally TV-C^infty with the fixed common Denjoy–Carleman derivative bounds as in
SCIENCE_HARD_ANNULUS_QUASIANALYTIC_EFFECTIVE_SOURCE_ISOLATED_ENDPOINTS_EXACT_IDENTIFICATION.md .
Thus W_n=n!m_n, m_0=1 and m_n nondecreasing, W log-convex, Σ W_(n−1)/W_n divergent. The scalar class is quasianalytic, and the donor proves precise closure under known analytic argument changes, multiplication/evaluation by known analytic factors, integration with a fixed integrable weight, and finite sums. The same argument also applies to the analytic class W_n=n!. No all-order uniform constants across the source prior, nor spectral endpoint derivatives, are assumed. The QA donor awaits independent formal review; this corollary inherits its exact assumption and proof, and re-establishes the cross-moving-cutoff extension below.

Fix a real unit frequency direction e and let E_i(s,t)=∫exp(−it e·x)dM_i(s)(x), G_i(t)=∫_{l_i}^{u_i}E_i(s,t)ds. For real t≥0 define physical branch differences
    Y_(i,γ)(t)=∫_{l_i}^{u_i}H_c(ts/γ) E_i(s,t)ds, γ∈{1,rho};
    X_i(t)=∫_{l_i}^{u_i}C(ts) E_i(s,t)ds.
The accepted exact derived clear/cross split from the actual union law gives equality in the two worlds of the actual physically clipped combined clear and cross-only fields, hence
    Σ_i [Y_(i,1)(t)+rho²Y_(i,rho)(t)]=0,    Σ_i X_i(t)=0      (1)
for every real t>0. See
optics_hard_annulus_exact_central_clear_sum_lip_reconstruction_cross_only_gap_rescues_augmented_rank_deficient_three_windows_20261223.md
and accepted prior analytic donor
optics_hard_annulus_disjoint_analytic_effective_spectral_band_profiles_distinct_clear_endpoints_exact_group_law_identification_20261223.md .
This implication uses exact global real-field analyticity/de-aperture, the saturated cross correction at the signed central germs, and the averaged true clipped clear lips. The two fields in (1) are derived exact implications of the union law, NOT two independently observed photon channels. In particular no independent outer/inner field is assumed known.

## 2. Actual cross branch belongs to the same class off its four threshold points

The clear-branch donor already shows that Y_(i,γ) is in the scalar local class on the complement in (0,∞) of its two numerical endpoints γ/u_i, γ/l_i. This holds in its whole partial interval by the explicit 5/2 factor integral, all-active analytic integral and identically-zero extinct interval. For X_i we now prove the analogous statement off the set
    P_i={ell/u_i, ell/l_i, u/u_i, u/l_i}.
The ordering of these four values is unrestricted; they may coincide within a group.

The known actual cross derivative on (ell,u) is
    C'(y) = −4/(π y) sqrt(u²−y²) sqrt(y²−ell²).
At the two cutoffs the anchored primitive has separate active-side expressions
    C(ell+x)=rho²−x^(3/2) A_ell(x),
    C(u−x)=x^(3/2) A_u(x),
for real x≥0 sufficiently small. Both A_ell,A_u are analytic on some complex disk about 0. For example, at the lower cutoff C'(ell+x)=−x^(1/2) K_ell(x), with
    K_ell(x) = 4/[π(ell+x)] sqrt(u²−(ell+x)²) sqrt(2ell+x)
analytic on a sufficiently small protected disk, taking the positive real central branches; integrate from 0 to x to obtain A_ell(x)=∫_0^1 v^(1/2)K_ell(xv)dv. At the upper cutoff C'(u−x)=−x^(1/2) K_u(x), K_u(x)=4/[π(u−x)] sqrt(2u−x) sqrt((u−x)²−ell²); integrate to the zero anchor at u to obtain A_u. Both disks may depend on fixed rho, and ell>0 is essential for this derivative expression and protection.

Fix real t0>0 not in P_i. If either moving spectral threshold c_a(t)=a/t, a∈{ell,u}, lies inside (l_i,u_i) at t0, take a small fixed local spectral subinterval [b_−,b_+] strictly within that interior containing c_a(t0), with the two threshold neighborhoods disjoint if both are needed. Choose it sufficiently small and t near t0 so the same threshold remains strictly inside that subinterval, all relevant small argument x stays in the protected A disk, and the opposite threshold remains outside the neighborhood. Any threshold not in the band interior at t0 stays outside it locally by t0∉P_i. The remaining fixed spectral pieces are uniformly away from both thresholds and thus have analytic dependence on t: their optical factor has a protected local holomorphic chart (or is a constant physical branch), and the bounded measurable source Fourier factor is entire in t uniformly on compact spatial support. No spectral regularity at either endpoint l_i,u_i is used.

At a lower cutoff inside [b_−,b_+] the exact contribution is the sum of
    rho² ∫_[b_−,b_+] E_i(s,t)ds
and the negative term
    − ∫_{ell/t}^{b_+}(ts−ell)^(3/2) A_ell(ts−ell) E_i(s,t)ds
      = − δ^(5/2)/t ∫_0^1 v^(3/2) A_ell(δv) E_i((ell+δv)/t,t)dv ,
where δ=tb_+−ell>0 locally. This formula uses the true physical constant saturated branch below ell. At an upper cutoff the exact contribution is
    ∫_{b_−}^{u/t}(u−ts)^(3/2) A_u(u−ts) E_i(s,t)ds
      = δ^(5/2)/t ∫_0^1 v^(3/2) A_u(δv) E_i((u−δv)/t,t)dv ,
where now δ=u−tb_−>0 locally and the branch above u is physical zero.

Both are precisely the closure structure of the clear-branch donor. For t near t0 the real spectral argument is in a fixed compact interior spectral subinterval, analytic as a function of t with uniform derivative bounds in v because t is bounded away from zero. The known prefactor and analytic A(δv) have uniform local analytic derivative bounds, since δ is positively protected and the small A argument stays away from its complex singularities. The normalized finite Faà di Bruno coefficient estimates for M_i composed with this analytic argument give uniform local W_n derivative bounds; evaluation by the analytic compact-space Fourier functional and multiplication by the analytic factors preserves them. Integrate against v^(3/2) by dominated finite-order differentiation. Thus both contributions lie in the same local scalar class. This proves X_i belongs to that class in a neighborhood of every t0 outside P_i, regardless of the order or possible coincidence of its own four thresholds. There is no assertion of its individual continuation through a threshold.

## 3. Endpoint-component lemma and actual group row classifier sufficient condition

Use this elementary consequence of the scalar quasianalytic identity property. Suppose finitely many scalar complex functions F_j on (0,∞) each belong locally to one common scalar quasianalytic derivative class off a finite threshold set P_j, each is zero for all sufficiently large t, and Σ_j F_j=0 on (0,∞). Join two function indices in a graph whenever their threshold sets intersect. For any connected component A form F_A=Σ_{j∈A}F_j. At t not in ∪_{j∈A}P_j, F_A is already locally in the class. At every t0 in that union, no threshold from any complementary component coincides with t0; hence the exact equality F_A=−Σ_{j∉A}F_j on a whole small real neighborhood supplies a local member of the same class agreeing with the original F_A there. This replaces the whole summed expression, not a merely one-sided derivative or asymptotic coefficient. The same argument applies to complex real/imaginary parts. Thus F_A belongs locally to the scalar class throughout the connected interval (0,∞). It is zero on a nonempty final open interval and therefore identically zero by quasianalyticity. This proof avoids any reliance on graph leaf stripping or propagation of an unknown individual branch from one endpoint to another.

Apply the lemma to the two separate exact sum equalities in (1):

**Clear graph.** Vertices are branch labels (i,γ), γ∈{1,rho}, with threshold set {γ/u_i,γ/l_i}. Join vertices whenever ANY of their numerical endpoints coincide; actual transition intervals can overlap without an edge if the endpoints differ. Include the known positive weights a_1=1 and a_rho=rho² in F_(i,γ)=a_γ Y_(i,γ). Every connected component C of this graph has zero physical weighted clear field difference on all t>0 by the lemma. Hermitian symmetry for real source differences gives zero along the reflected real ray too. Its two signed central active analytic germs therefore vanish separately; both have the same E_i(s,t) source factor. Using P(y)+P(−y)=2 for the analytic clear primitive, their arithmetic signed average yields
    Σ_i L^clear_(C,i) G_i(t)=0,
    L^clear_(C,i)=1_{(i,1)∈C} + rho² 1_{(i,rho)∈C}.             (2)
These are entire compact-source characteristics by identity on each ray. Terms with both branches in one component have coefficient 1+rho², not 1.

**Cross graph.** Vertices are groups i, with threshold sets P_i={ell/u_i,ell/l_i,u/u_i,u/l_i}. Join vertices iff ANY numerical endpoints coincide, even if a lower threshold meets an upper one. Apply the same lemma using Section 2 and the second equality of (1). Every connected component A has physical summed X_i difference zero. At small real positive t<ell/U the true cross branch is the known constant rho² for all s. Hence
    rho² Σ_{i∈A} G_i(t)=0.
Since rho²>0, cancel it and obtain another entire compact-source row with
    L^cross_(A,i)=1_{i∈A}.                                    (3)

Stack the rows (2) and (3) into a fixed finite real matrix L_ec. If L_ec has full column rank, then G_i(t)=0 for each i on each ray. Entire Fourier uniqueness identifies the true compact group aggregate measures; their true normalized mean and covariance follow by division by known incident group masses and centering after raw moments. Signed component weights here are nonnegative because the two physically derived fields have been separated exactly; no interpretation as additional physical observations. If the stack is rank deficient the proof gives only those weighted aggregate rows and does not imply a full-field alias.

The prior isolated-both-endpoints sufficient condition is a special case where every group has a singleton clear vertex. The new graph can combine branches within a component, including coincident endpoint transitions between them, and can use cross component rows to complete rank. An exactly identified aggregate G_i alone does not allow deleting that group's unknown clipped clear or cross field. This point is important: one cannot justify a naïve graph peel by subtracting already recovered moments, and the component proof does not do so.

## 4. Genuine extension example and cross-only supplement example

It is convenient to list threshold coordinates x=1/t; equality of positive endpoints is unchanged. The two clear threshold intervals for band [l_i,u_i] in x are [l_i,u_i], [l_i/rho,u_i/rho]; the two cross threshold intervals are [l_i/u,u_i/u], [l_i/ell,u_i/ell].

**Example A (new geometry beyond the isolated endpoint theorem and broad gap rows).** Fix rho=1/4, B1=[1,4], B2=[5,20], full admitted band [1,20] and known positive q. The four clear transition intervals are [1,4], [4,16], [5,20], [20,80]. Their union is connected [1,80]. Within each group the two clear branches meet at one true endpoint, x=4 or x=20, so neither group has a clear branch with both endpoints isolated. However the clear endpoint graph has exactly two components: the two branches of B1 (endpoints {1,4,16}) and the two branches of B2 (endpoints {5,20,80}). There are no shared endpoints between the groups. Their rows (1+rho²,0),(0,1+rho²) give full rank.

The separate cross threshold intervals, using u=5/8 and ell=3/8, are
    [8/5,32/5], [8/3,32/3], [8,32], [40/3,160/3].
Their union is connected too: the first two overlap, the second intersects the third, and the third intersects the fourth. Therefore the earlier broad separate clear/cross gap-row stack only sees the total/all-group row in its nonempty gaps; cross partial rows add none when all cross threshold intervals occupy one connected cluster. Its rank is one. The present QA result resolves both group aggregate laws exactly in this actual fixed geometry even though all broad edge clusters fail to split the groups and every clear branch participates in an endpoint collision. No broader measurable-prior conclusion follows.

**Example B (actual cross graph can supplement clear rank deficiency).** Fix rho=1/2, B1=[1,2], B2=[4,8]. The clear threshold intervals [1,2], [2,4], [4,8], [8,16] form one chain of exact endpoint collisions. The clear endpoint graph has one component, row (1+rho²,1+rho²), rank one. Cross endpoints in x are {4/3,8/3,4,8} for B1 and {16/3,32/3,16,32} for B2, disjoint sets. Cross graph has two singleton components, hence rows (1,0),(0,1). Exact full recovery follows from the stacked condition (indeed the cross graph alone suffices here). This example illustrates the use of the second derived field; no claim that it is beyond all earlier broad gap certificates is needed.

## Scope

The result is exact, conditional on the specified fixed quasianalytic effective TV source class, known same physical hard-annular pupil, disjoint full known intervals and a full-rank finite endpoint-component matrix. No use of separate measured clear/cross channels, no noisy continuation or rate, no graph-rank necessity, no generic arbitrary smooth prior, no arbitrary measurable support within a band, no execution. The mathematical identity across a component's endpoints is justified only because all complementary contributions already belong locally to the same scalar quasianalytic class through those endpoints.

Independent review requested: cross-cutoff expansions and local integration/analytic factors; threshold-set graph component identity at every threshold; actual two-field source-factor and DC normalization; exact reciprocal-coordinate examples and broad cluster distinction.
