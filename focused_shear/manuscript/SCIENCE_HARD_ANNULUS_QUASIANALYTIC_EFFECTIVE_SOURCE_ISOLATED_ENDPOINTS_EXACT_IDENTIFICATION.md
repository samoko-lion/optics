**Archive status 2026-12-24: independent mathematics and physical-scope review PASS for this restricted model.** Historical pending wording below retained. No actual device or numerical validation.

# Quasianalytic spectral effective source dependence suffices for isolated clear endpoints

**Author candidate, exact restricted-prior result only; independent mathematical and physical scope review requested.** A genuine (not necessarily analytic) Denjoy–Carleman spectral class preserves the moving-cutoff identity needed in the accepted disjoint-window/distinct-clear-endpoint theorem. The proof below gives explicit closure under the relevant analytic parameter changes and endpoint integral, rather than assuming an arbitrary quasianalytic class is closed under the required operations. No finite noisy stability, derivative-envelope rate, generic smooth prior, or execution.

## 1. Fixed known optical law and real quasianalytic assumption

Use the known normalized hard-annular pupil, fixed 0<rho<1 and Z=1−rho², known positive continuous normalized incident photon density q on [L,U]⊂(0,∞), unit admitted gain, zero known chromatic displacement, common compact spatial support K, actual fixed registered square and ordinary union HIT category T, complement HIT O, pooled true MISS. A single union mark selects the fixed disjoint closed full intervals B_i=[l_i,u_i] of positive mass and strict gaps. Conditional incident measures mu_s are genuine compact probabilities. The observations are exact continuous registered-pose law on a nonempty open two-dimensional patch. This is not a finite record or independent per-band observation.

The already accepted antecedent is
optics_hard_annulus_disjoint_analytic_effective_spectral_band_profiles_distinct_clear_endpoints_exact_group_law_identification_20261223.md.
It proves exact band-aggregate uniqueness assuming local TV-analytic effective weighted spectral differences and distinct clear endpoints. The equality of derived actual clipped clear sums used there is inherited here without additional data or assumptions on spectral regularity.

For two worlds compared in the admitted model write the effective signed measure difference
M_i(s)=q(s)(mu_s^(1)−mu_s^(2))
as a TV-Banach-space-valued function of s on the interior of B_i; its representative is only needed a.e. Scalar complex Fourier evaluations are interpreted by the usual complexification. Assume on each interior compact interval J⊂(l_i,u_i) the representative is TV-C^infty and has bounds
    sup_{s∈J} ||M_i^(n)(s)||_TV ≤ C_J R_J^n W_n,   n=0,1,…
where W_n=n! m_n, m_0=1, m_n≥1 nondecreasing, and fix ONE weight sequence W for all branches being compared. Assume W is log-convex and
    Σ_{n≥1} W_{n−1}/W_n = ∞.
Constants may depend on the compared pair and J; no uniform quantitative margin, endpoint derivative bounds, or complex extension is assumed. One can instead restrict each effective individual profile q(s)mu_s to this class, which guarantees the condition for differences. Merely assuming the conditional mu_s separately satisfies these bounds and q is continuous does NOT automatically guarantee the effective condition. The usual classic scalar Denjoy–Carleman theorem for log-convex derivative weights states that the local Roumieu class with |f^(n)|≤C R^n W_n is quasianalytic under the displayed divergence condition: vanishing of the entire jet at a point forces vanishing on its connected interval (apply the local identity property and propagate by connectedness). This scalar identity theorem is the only outside class result needed.

A concrete admissible sequence strictly allowing more than real analytic dependence is
    m_n= ∏_{j=1}^n log(j+e),    W_n=n! m_n.
Indeed W_n/W_{n−1}=n log(n+e) increases, and the reciprocal sum diverges. Section 5 verifies a genuine nonanalytic profile in this very class. The class closure needed below is proved explicitly; there is no general nonlinear quasianalytic closure assertion.

Assume the 4K positive clear transition endpoints
    α_(i,γ)=γ/u_i, β_(i,γ)=γ/l_i, γ∈{1,rho}
are pairwise distinct (or each group has a branch with both endpoints isolated from all other endpoints). Interval overlap is otherwise arbitrary. Under these hypotheses the complete actual law identifies each true preoptical group aggregate measure ∫_{B_i}q(s)mu_s ds and hence each normalized group first/second raw moments and covariance. This is the same conclusion as the analytic antecedent, with weaker spectral dependence.

## 2. Explicit closure for the analytic argument substitution

We give the local derivative estimate that will be used, without invoking any general composition theorem for quasianalytic classes.

Let M(s) be a TV-C^infty effective measure function satisfying the Section 1 bound on a fixed compact interval J of its interior spectral domain. Let g_v(t), v∈[0,1], be real analytic scalar maps on some compact t-neighborhood I. Suppose g_v(I)⊂J uniformly and the analytic increments have uniformly bounded Taylor coefficients:
    |g_v^(ell)(t)/ell!| ≤ C_g R_g^ell,  ell≥1, t∈I, v∈[0,1].
These bounds follow from a common fixed complex disk and uniform holomorphic bounds for the analytic maps, and hold for the explicit rational maps used below.

By the finite Faà di Bruno jet formula (Taylor polynomials through n, not a convergent Taylor expansion of M), the coefficient (d/dt)^n M(g_v(t))/n! for n≥1 is the coefficient of h^n in the finite formal expression
    Σ_{k=1}^n [M^(k)(g_v(t))/k!] (Σ_{ell=1}^n g_v^(ell)(t)h^ell/ell!)^k .
The coefficient of h^n in the k-th power has absolute bound
    C_g^k R_g^n binom(n−1,k−1),
by counting compositions of n into k positive integers. Therefore monotonicity m_k≤m_n gives
    || (d/dt)^n M(g_v(t))/n! ||_TV
    ≤ C_J m_n R_g^n (R_J C_g) (1+R_J C_g)^(n−1).
The n=0 bound follows directly. Thus there are constants C', R' independent of v and t∈I such that the composition satisfies C' (R')^n W_n in TV norm. No complex evaluation of M or a spectral Taylor-series convergence assumption occurs.

Multiplying by any scalar analytic prefactor with uniform normalized coefficient bound A S^n preserves these bounds: the normalized derivative product sum is bounded by C'A m_n Σ_{j=0}^n (R')^j S^(n−j), which is absorbed into one exponential factor, e.g. (n+1)≤2^n for n≥1. Exactly the same conclusion holds for evaluation by an analytic bounded linear functional ℓ_t on the TV-measure space with uniform normalized derivative bounds, by the bilinear Leibniz formula. In particular ℓ_t(ν)=∫_K exp(−it e·x)dν(x) is such an analytic family for any real unit spatial direction e, by the compact spatial support. The C^infty path is understood on the real t-neighborhood, and t-derivative bounds are uniform in v.

Finally integration of these scalar functions against a fixed integrable weight in v preserves the same derivative estimate, by dominated differentiation of each finite derivative order on a smaller t-neighborhood. Finite sums and constant multiples also preserve the local class. These explicit estimates prove all needed closure, even if one has made no assumption of general closure under arbitrary nonanalytic composition, differentiation, or inversion.

## 3. The actual physical moving cutoff has this quasianalytic dependence on each open status region

For a fixed real frequency direction e, set
    E_i(s,t)=∫_K exp(−it e·x)dM_i(s)(x).
The actual unweighted clear contribution is
    Y_(i,γ)(t)=∫_{l_i}^{u_i} H_c(ts/γ) E_i(s,t) ds  (real t>0),
where H_c is the normalized clear-disk OTF, zero above argument 1, and active derivative H_c'(y)=−4 sqrt(1−y²)/π. If two actual laws agree then exact clear/cross separation from the antecedent yields the following equality of the **physically clipped summed clear** difference (not individually observed components):
    Σ_i [Y_(i,1)(t)+rho² Y_(i,rho)(t)] = 0,  t>0.                 (1)
This identity follows from true square-field analyticity/de-aperture and the signed clear-germ lip average. It was proved for broader compact measurable conditional source laws, so no added spectral regularity is needed for the implication (1).

For t<α_(i,γ), all arguments are strictly active locally and Y is real analytic, by compact s bounds and uniform holomorphic integration in t. This uses only bounded measurable M_i, not any endpoint regularity. For t>β_(i,γ), it is zero. It remains to prove local quasianalyticity inside the open partial-activity interval.

Suppress i,γ indices as appropriate, fix t_0 in (γ/u,γ/l) and c(t)=γ/t. Choose fixed s_* strictly between l and c(t_0), close enough to c(t_0) to select one compact interior interval J containing a neighborhood of [s_*,c(t_0)]. By choosing t near t_0, the fixed lower portion [l,s_*] is uniformly strictly active, and its integral is analytic as above. The remaining actual clipped integral is, exactly for real t near t_0,
    ∫_{s_*}^{γ/t} H_c(ts/γ) E(s,t) ds
      = (γ/t) δ(t)^(5/2) ∫_0^1 v^(3/2) A(δ(t)v) E(g_v(t),t) dv,   (2)
where
    δ(t)=1−ts_*/γ >0,
    g_v(t)=γ(1−δ(t)v)/t=(1−v)γ/t+v s_*,
    A(x)=(4/π)∫_0^1 z^(1/2) sqrt(2−xz) dz.
Indeed H_c(1−x)=x^(3/2)A(x), from integration of the known derivative starting at y=1, and the change y=1−δv gives the extra δ Jacobian. The profile at the moving endpoint is inside the open spectral interval; the split avoids requiring spectral derivatives near l or u.

On a smaller closed t-neighborhood I of t_0, all real g_v(I) lie in J uniformly. The analytic map g_v has uniform normalized derivative bounds because it is a convex combination of γ/t and s_* with t bounded away from zero. The remaining factors (γ/t)δ(t)^(5/2) and A(δv) have uniform analytic coefficient bounds in a fixed sufficiently small complex t-disc about every point of I: δ is positively bounded away from zero there, choose the matching local power branch, and A is holomorphic on |x|<2 with the positive central square-root branch. All δv lie in a protected subdisk of that domain. This uses analyticity ONLY of the known optical factor and analytic argument map, not the effective source.

By Section 2 the real composition E(g_v(t),t) belongs to the same local scalar derivative class uniformly in v, multiplication by these analytic factors preserves it, and integration against v^(3/2) preserves it. Therefore (2) is quasianalytic in the specified Denjoy–Carleman class locally at every interior partial t. The fixed lower part is analytic and hence in that class since W_n≥n!. Consequently the actual physically clipped branch Y is in the local scalar class across its entire connected open partial interval. We have neither asserted its analyticity nor continued the actual clipped branch through its own endpoints.

## 4. Isolated endpoints and exact identification

Fix branch (i,γ). At β_(i,γ), all other branch contributions are locally in the same scalar quasianalytic class on a real neighborhood across this endpoint, because β is distinct from their transition endpoints. By equation (1) the negative sum of the other contributions divided by this branch's positive coefficient agrees with Y on both sides. It is a function in the local class and is zero on the adjacent extinct side. Quasianalytic identity on the full small connected neighborhood therefore forces it to be zero just below β too. Apply the same identity on the connected open partial interval (α,β), using Section 3, to infer Y=0 throughout that interval.

At α_(i,γ), again all other branches lie in the same local class in a neighborhood across α. Their negative weighted sum vanishes on the partial side above α, so by the same identity it vanishes just below α. The all-active branch expression is analytic on the connected interval (0,α), hence is zero throughout that interval. Therefore the full physical positive-ray Y vanishes. Repeat for each group's branch with both endpoints isolated. Complex-valued functions present no difficulty: apply the scalar real class identity separately to the real and imaginary parts.

Apply Hermitian symmetry of real signed measures for the corresponding negative ray (or repeat via the reflected direction). Near t=0 the active analytic signed germs
    Y_(i,γ)^±(t)=∫_{B_i} P(±ts/γ) E_i(s,t) ds
with P the active clear primitive both vanish by their ordinary analytic identity from the respective real rays. They have the SAME source factor E_i(s,t); no replacement by a conjugated or reflected morphology after germ transport. The elementary signed identity P(y)+P(−y)=2 gives
    (Y^+ + Y^-)/2 = ∫_{B_i} E_i(s,t) ds = 0.
The right side is an entire characteristic of a compact signed measure along the ray. Thus it is zero on the whole ray and along each direction e. Fourier uniqueness identifies the actual compact group aggregate measure. Divide by the known true prewindow mass m_i=∫_{B_i}q(s)ds>0, then form its mean and covariance, with one centering. No individual conditional-profile recovery follows. No claim about general shear apart from the same separate target-specific isotropy interpretation as the ancestor.

The prior rank-deficient fixture rho=.5, B1=[1,4], B2=[5,20], with all-clear endpoints {1/40,1/20,1/10,1/8,1/5,1/4,1/2,1} distinct, is therefore exactly group-identifiable under this weaker quasianalytic spectral condition too. The separated gap-row stack remains rank one for that fixture. Rank deficiency alone is still not a full-law alias. No general arbitrary overlapping endpoint case is solved.

## 5. The condition really permits nonanalytic source dependence

For the concrete sequence m_n=∏_{k=1}^n log(k+e) exhibited above, consider on the real line
    f(x)=Σ_{j≥1} exp(−exp(j))/(1+j²x²).
For each n≥0 the partial fraction identity
    (1+j²x²)^−1 = [(1−ijx)^−1+(1+ijx)^−1]/2
gives the uniform real-axis derivative bound n! j^n for the summand without its weight. Hence all finite derivative series converge uniformly, yielding f∈C^infty. For n≥1,
    Σ_j exp(−exp(j)) j^n
    ≤ [Σ_j exp(−exp(j)/2)] sup_{y≥1} y^n exp(−exp(y)/2)
    ≤ C [max(1,log(2n))]^n
    ≤ C [2 log(n+e)]^n .
For the middle inequality maximize n log y−exp(y)/2: the only possible interior maximum satisfies y exp(y)=2n, with y≤log(2n) since y≥1; an endpoint maximum at 1 also satisfies the bound. By concavity of log, log(k+e)≥(k/n)log(n+e), so
    m_n ≥ (n!/n^n) [log(n+e)]^n ≥ e^−n [log(n+e)]^n.
Consequently |f^(n)|≤C (2e)^n n! m_n for n≥1 and an appropriate C also bounds n=0. This is precisely the stated derivative class.

Yet the normalized even derivatives at 0 are
    f^(2k)(0)/(2k)! = (−1)^k Σ_j exp(−exp(j)) j^(2k).
Taking absolute (2k)-th roots, for each fixed j their liminf is at least j. Thus the Taylor radius is zero and f is not real analytic at 0. This does not contradict quasianalyticity: its infinite jet is not zero, and quasianalyticity asserts uniqueness, not convergence of the Taylor series.

For a literal compact nonnegative conditional-source example with uniform q, choose two distinct smooth normalized densities supported in the common spatial compact, both with a positive common reserve if desired, and an interior s0 in a selected band. Set mu_s^−=(mu^A+mu^B)/2 and
    mu_s^+=(1/2+ε f(s−s0))mu^A+(1/2−ε f(s−s0))mu^B
for sufficiently small fixed ε>0, using identical arbitrary admitted profiles in other bands. These are true unit probabilities. The effective difference on that band is a constant multiple of f(s−s0)(mu^A−mu^B), in the stated TV class but not analytic at s0 because a nonzero continuous linear functional of its signed direction recovers a nonzero scalar multiple of f. This example establishes strict enlargement of the allowed spectral dependence; it is NOT an equal-law pair or new alias. The proof neither requires such explicit nonanalytic examples nor a uniform derivative envelope over the whole source prior.

## Scope and review request

The analytic effective spectral theorem thus extends to explicit real quasianalytic derivative classes with the stated log-convex divergent weight condition and nondecreasing normalized weights. The moving cutoff closure is proved via analytic parameter jets and fixed weighted integration; no claim for arbitrary quasianalytic function notions, generic C^infty, fixed C^k, discontinuous selected subbands, touching/coincident clear endpoints, unknown pupil/shift/spectrum, or finite noisy stability. Constants are purely local and not used to promise statistical or numerical reconstruction.

Please independently check: the classic derivative-weight Denjoy–Carleman convention and divergence; the normalized finite composition coefficient estimate; uniform local integration of the exact 5/2 cutoff substitution; propagation at distinct actual clear endpoints using only the derived sum; and the genuine nonanalytic example and source positivity. No run or physical realization claim.

### Classical theorem convention verified (bibliographic credit)
The derivative-weight form of the scalar identity theorem above was checked against Armin Rainer and Gerhard Schindl, *Composition in ultradifferentiable classes*, Studia Mathematica 224(2) (2014), DOI [10.4064/sm224-2-1](https://doi.org/10.4064/sm224-2-1), introductory derivative convention and §2.7 (Quasianalyticity). Their symbol M_n corresponds to our normalized m_n, so their weak log-convexity condition is precisely log-convexity of W_n=n!m_n, and their divergent sum m_n/[(n+1)m_(n+1)] equals Σ W_n/W_(n+1). The log-convex minorant is unchanged under our assumption. This is a standard Denjoy–Carleman theorem, not a novelty claim. Our restricted analytic-argument substitution proof is given directly despite the broader composition literature. Primary research paper PDF: https://www.impan.pl/shop/en/publication/transaction/download/product/89496 . No optical computation or simulation.
