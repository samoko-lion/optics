**Copy guard:** the constructed sequence converges weakly, but not in joint total variation; no assertion about all other topologies.

**Stage v139: independent mathematical and physical-scope static reviews PASS. Exact deterministic scope only; no execution, dose, or real instrument validation.**

# Two known fixed spatial atoms already preclude a joint-TV inverse from field convergence without spectral regularity

**Exact deterministic stability boundary, not a physical alias or finite-count result.** In the true calibrated fixed-q complete union category observation model, exact identification holds even against broad competitors for every singular integrated positive source. Yet even within the class supported on two fixed *known* distinct spatial point locations, with uniformly positive conditional mixture weights, actual raw category mean fields of distinct source families can converge uniformly on any fixed bounded native pose region while the conditional-joint total variation distance stays strictly positive. Both families converge only weakly to the same fixed positive atomic baseline. This demonstrates pointwise failure of a TV-strength inverse at that baseline, not failure of exact identification or the accepted weak-topology modulus. No rate/estimator/dose or optics computation.

## 1. Positive sources with fixed known locations, fixed incident color law

Hold the same known exceptional hard-annular operator, true selected U=B1∪B2, B1=[1,c], B2=[c²,c³], known positive continuous q on band, ν(ds)=q(s)ds, true fixed unit conditional mass, zero shift and fixed registered square. Common compact disk K_R with R>0; choose two distinct fixed known points x_A,x_B in its interior. Set m_1=ν(B1)>0, m=ν(U)>0. Outside U or on the other selected band the profiles used below are fixed equal. A conditional joint measure on U×K_R has mass m; if probability normalization desired divide by m, while the true incident optical probabilities always use q, not this re-normalized comparison convention.

Let Φ(s)=ν([1,s])/m_1, s∈B1, the normalized cumulative distribution. It is a continuous strictly increasing bijection B1→[0,1] with continuous inverse, and pushes ν|B1 to m_1 dy. For integers n≥1 put
    g_n(s)=cos(2π n Φ(s)) on B1, and 0 on B2 (and zero modulations on outside-U colors).
Take fixed 0<ε≤1/4, and define positive conditional measures
    μ_{n,s}^+=(1/2+εg_n(s))δ_{x_A}+(1/2−εg_n(s))δ_{x_B},
    μ_{n,s}^-=(1/2−εg_n(s))δ_{x_A}+(1/2+εg_n(s))δ_{x_B},
    μ_s^0=(δ_{x_A}+δ_{x_B})/2 .
These are actual probability conditionals, all atom weights ∈[1/4,3/4] (strict common reserve), measurable s and no moving atom positions. No changes to incident q/throughput/labels, point positions or geometry. The oscillating signed modulation is actual within a band, not a replacement of the known incident spectrum.

The elementary integrals
    ∫_{B1}g_n qds=0,   ∫_{B1}|g_n|qds=2m_1/π                   (1)
hold exactly by Φ change of measure and integer number of cosine periods. The two actual conditional joint measures M_n^±=ν(ds) μ_{n,s}^±(dx) have signed difference
    Δ_n=2ε g_n(s)ν(ds)(δ_{x_A}−δ_{x_B}).
Since the two locations distinct, their signed atom contributions are mutually singular at each color; the total variation norm (total mass of |Δ_n|, not half-TV convention) is exactly
    ||Δ_n||_var=4ε ∫|g_n|dν=8ε m_1/π>0,                      (2)
independent of n, and ||M_n^±−M^0||_var=4εm_1/π. For normalized joint probabilities on U use sup-event TV, half this variation divided by m: TV(M_n^+/m,M_n^-/m)=4εm_1/(πm), and TV(M_n^±/m,M^0/m)=2εm_1/(πm). If viewing all incident colors as one already unit-mass joint law, unchanged outside-U mass yields the same unnormalized variation contribution (2), with its usual half-TV conversion. Thus each family stays a positive distance from fixed baseline in joint-TV, not just pairwise distance.

## 2. Actual complete raw mean differences vanish uniformly on bounded poses

Let D be any fixed bounded region of true registered native square poses with an open 2D subpatch. Its closure is compact. For the actual known normalized monochromatic aperture probability K_p(s,x), continuity in s,x,p on the compact domain of fixed q band, compact spatial support and pose closure follows by the actual compact OTF/square-factor representation (common bounded optical frequency support and dominated continuous phases), or the previously accepted actual forward continuity. There is no spectral sampling assumption about unknown sources. In the actual exhaustive one-incidence alphabet, selected T is union HIT, O is complement HIT and M is true MISS. Only first-band source changes; means of O unchanged for these families, and M=1−T−O, so its difference is minus the T difference. All are real pose means, not separately measured Fourier samples.

The actual T mean difference is, exactly by positive linear source propagation,
    T_n^+(p)−T_n^-(p)=2ε∫_{B1}g_n(s) [K_p(s,x_A)−K_p(s,x_B)] q(s)ds
                      =2εm_1∫_0^1 cos(2πny) f_p(y)dy ,
    f_p(y)=K_p(Φ^{-1}(y),x_A)−K_p(Φ^{-1}(y),x_B).
Joint continuity of f(p,y) on the compact pose closure×[0,1] gives a common modulus of continuity in y:
    ω_f(h)=sup{|f_p(y)−f_p(y')|:p in closure D, |y−y'|≤h}→0 as h↓0.
For each cell [j/n,(j+1)/n], j=0,…,n−1, cosine has integral zero. Subtract the constant f_p(j/n) within its cell, giving directly
    sup_{p∈D}|∫_0^1 cos(2πny) f_p(y)dy|≤ω_f(1/n)→0.           (3)
This elementary uniform Riemann–Lebesgue argument avoids any derivatives of q, spectral observations or fixed pose discretization. Hence the complete three category field differences tend uniformly to zero on D. Difference of either family's T field from fixed baseline is half as large by linearity of the actual source probability, with O unchanged and M opposite; thus each actual field converges uniformly to the fixed baseline's field. No numerical convergence rate or finite-photon comparison inferred; ω_f merely the compact continuity modulus.

Each source world here has positive two-point integrated spatial marginal, hence satisfies the independently accepted actual singular-world uniqueness theorem `SCIENCE_HARD_ANNULUS_ONE_SINGULAR_WORLD_AGAINST_BROAD_POSITIVE_COMPETITOR.md` conditional on the same known operator and true q. Since the joint laws are distinct as verified by (2), their complete actual means cannot be exactly equal on any nonempty open native pose patch. Therefore (3) is arbitrarily close *distinct* exact observation fields, not an actual equal-law source pair. The baseline comparisons similarly distinct. No move to differently calibrated pupil, unknown q, changed support or action domain.

## 3. Weak joint convergence and exact group-aggregate distinction

For any continuous joint test h on compact U×K_R,
    ∫ h d(M_n^±−M^0)=±ε∫_{B1}g_n(s)[h(s,x_A)−h(s,x_B)]q(s)ds→0
by the same change and period-cell argument (continuous single f). Thus M_n^±→M^0 in weak joint law. This is consistent with the deterministic pointwise and bounded-common-atom uniform **weak** inverse continuity already derived from compact singleton fibers. Neither contradicts the strict nonvanishing joint-TV distances. In fact (1) gives each first-band integrated spatial aggregate exactly m_1(δ_{x_A}+δ_{x_B})/2 in both worlds and baseline, and second-band aggregates identical too. This example therefore separates full spectral conditional TV from aggregate moments; it does not even change the selected raw/centered covariance targets of these pairs. No covariance-risk statement follows from this example.

**Conclusion:** without a common spectral regularity premise, field convergence in the actual bounded native region does not imply joint-TV convergence, even pointwise toward a fixed exactly identifiable true source on two fixed known spatial atoms, and even with a common strict positive weight reserve. Uniformity of weak joint convergence for bounded unknown atom support remains valid and is not joint-TV convergence. No actual full-law alias, no unknown location ambiguity, no unmeasured extra channel, no finite-count lower threshold, quantitative rate, noisy estimator, or hardware. Independent math/physical-scope review requested. No execution.
