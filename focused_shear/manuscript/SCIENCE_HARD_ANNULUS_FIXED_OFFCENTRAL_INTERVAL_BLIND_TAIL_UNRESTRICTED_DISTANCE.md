**Stage v136: independent mathematical and physical-scope static reviews PASS. Restricted family or conditional method only; no full target exclusion or source-alias existence.**

# Fixed off-central frequency interval: common first-window blind tail yields a bounded signed separator for arbitrary weights

**Exact unrestricted-weight limitation for the specified real-frequency family; not full V alias.** The selected normalized raw spin indicator of either group is separated by a bounded conditional signed test kernel from the mixed-norm closure of all real full-OTF frequency rows in a fixed compact interval I strictly between rho and u, even after arbitrary independent spatial/color nuisances. The reason is simpler and stronger for these indicators than a bounded-frequency-weight radial Bessel argument: a positive-mass upper tail of the first group, as well as all of the second group, is extinct for every frequency in I. Obtain an explicit positive deterministic distance lower without controlling weights or sequences. No positive source pair with full true law is claimed; in fact the exhibited separator fails an already available central full-law test. No numerical or optical execution.

## 1. Fixed actual model and true common blind colors

Use the same fixed known normalized hard annulus rho=sqrt(2)−1, c=1/rho, u=(1+rho)/2, selected disjoint B1=[1,c], B2=[c²,c³], U union, known positive continuous incident q, masses m_i=∫_{B_i}q>0, fixed registered square, common compact disk K_R of any fixed R>0. Actual full closed span V⊂B=L¹(U,qds;C(K_R)) in the previous exact dual model, with real full pre-square Fourier tests H_rho(st)cos(te·x), H_rho(st)sin(te·x) for each real unit direction e known to belong to V by exact open-patch/Fourier equivalence. No separately measured Fourier channel. Actual H_rho(y) is the physically clipped normalized OTF, including mixed overlap; exactly zero for y≥1 because the outer pupil support is the largest.

Fix I=[t_-,t_+] nonempty compact with rho<t_-≤t_+<u, as in Lower's earlier result `SCIENCE_HARD_ANNULUS_MOVING_CUSP_FIXED_INTERVAL_BOUNDED_TV_OBSTRUCTION.md`. Its actual angular spin tests have form F_t(s,x)=ψ(x)H_rho(st)B_t(v) after scalar normalization, ψ either real quadratic spin coordinate, v=|x|². It has nonempty moving-cross-cusp interior of B1 and entire B2 extinct. Crucially, since rho<t_-<1,
    1<1/t_-<c,     J=(1/t_-,c]⊂B1,     m_J=∫_J q(s)ds>0.
For all s∈J and all t∈I, st>1; for all s∈B2, st≥c² t_->c>1. Thus **all actual Fourier tests in the interval**, not just their angular spin projections, are zero on both J×K_R and B2×K_R. The same common blindness holds for every positive t≥t_-; restricting I avoids other context changes. This uses the true outer support, not extrapolating clipped inactive terms or treating crossover as an independent channel.

## 2. Explicit bounded conditional signed test

First choose ψ(x)=x1²−x2². For the fixed disk R>0 put the finite signed spatial measure
    ν=(δ_{Re1}+δ_{−Re1}−δ_{Re2}−δ_{−Re2})/4 .
It has ||ν||TV(total variation)=1, mass0, mean vector0, trace raw difference ∫|x|²dν=0, and ∫ψ dν=R². Rotation by π/4 yields the corresponding signed measure for ψ=2x1x2. Here this is a dual signed spatial test, not a claim about a smooth positive density prior.

Define conditional signed test kernel
    Δ_s=(1_J(s)/m_J−1_{B2}(s)/m_2)ν .
This is a bounded weakly measurable signed kernel on the original fixed compact disk with zero conditional mass for every s and common weighted spatial aggregate zero:
    ∫_U q(s) Δ_s ds=(1−1)ν=0 .
Its action on any F∈B is the continuous real linear functional
    L(F)=∫_U q(s)∫_{K_R} F(s,x)dΔ_s(x) ds,
    |L(F)|≤max(1/m_J,1/m_2)||F||_B .
Thus it annihilates arbitrary color-only rows f(s) and independent spatial-only rows P(x). It annihilates every actual I-frequency test (either real/imaginary part, every direction, hence any spin projection) pointwise by the true common blindness on its support. All finite linear combinations of those rows with arbitrary signed weights, and their B closure including the nuisances, are annihilated by continuity. This is not reliant on compactness of frequency weights or any ensemble of separately observed Fourier values.

For desired true normalized selected raw spin test T_i=1_{B_i}(s)ψ(x)/m_i, one obtains
    L(T_1)=R²/m_1,    L(T_2)=−R²/m_2 .
Consequently for either i, with W_I the linear span of actual real I-frequency tests (or just the normalized spin rows) plus arbitrary independent spatial and color rows,
    dist_B(T_i, closure_B W_I) ≥ R² min(m_J,m_2)/m_i >0.       (1)
No limit M→∞ of a frequency TV budget required. The inequality follows directly by applying L to target minus arbitrary approximant and the norm bound; no claim of exact distance. It even excludes arbitrarily unbounded signed-weight sequences converging in the actual mixed norm. Finite signed-measure superpositions on I, when used, are annihilated by the same continuity/integral argument. The bound is a deterministic approximation-space statement, not a photon-count, SNR, practical pose or stability result.

## 3. Smooth compact interior version and guard against full-V inference

If smooth compact support is desired for the **effective** signed test, choose nonnegative smooth compactly supported scalar bumps β_1 in strict J interior and β_2 in strict B2 interior with each ordinary ds integral1. Choose a positive radius a<R and nonnegative smooth radial spatial unit density χ compactly supported in disk radius <R−a. Replace ν by signed smooth density
    ν_χ(x)=[χ(x−ae1)+χ(x+ae1)−χ(x−ae2)−χ(x+ae2)]/4 .
Center and equal variance of the radial χ ensure by translating quadratic moments that total signed mass0, mean0, trace0 and ∫ψ ν_χ=a²>0, with TV≤1. Define Δ_s^χ=(β_1(s)−β_2(s))ν_χ/q(s). The effective signed joint density q(s)Δ_s^χ=(β_1−β_2)ν_χ is genuinely smooth and compact within the two spectral interiors and common spatial disk. The conditional signed kernel is bounded under known q floor (it need not be smooth as an unweighted s profile if q merely continuous). Exactly the same annihilation of I-frequency tests, color and spatial nuisances holds; L(T_1)=a²/m_1, L(T_2)=−a²/m_2, finite norm ≤||(β_1−β_2)/q||∞. Thus a bounded smooth-effective signed separator exists for this particular restricted family even without atomic support. Again no claim of equal actual full law.

Indeed both exhibited tests fail the actual central raw spin row sψ(x), which belongs to V by the previously audited central odd first coefficient. For the atom version
    L(sψ)=R²[(∫_J s q(s)ds)/m_J−(∫_{B2} s q(s)ds)/m_2] <0,
because every first-group color ≤c<c²≤every second-group color. The smooth version analog replaces R² by a² and the averages by ∫sβ_i ds, with same strict sign. Therefore neither L is an annihilator of V: adding even this genuine lower-frequency test defeats this separator. This is consistent with the prior actual contact endpoint support/regularity obstruction for a full-null separator (our interior variant cannot be one). No physical normalized covariance/shear or positive conditional-source alias follows.

**Scope.** For the fixed interval I, the earlier bounded-TV obstruction can be strengthened to a uniform positive target distance from the **whole unrestricted-weight closure of that interval family plus independent nuisance rows**, by actual common blind tails for the group indicator tests. Unlike the earlier finite-measure argument via entireness of Bessel factor, the present explicit separator applies only when the requested spectral weighting has nonzero pairing with some signed test on these common blind regions; it says nothing automatic for a target weighting supported entirely on the illuminated first-group portion. It also gives no exclusion after bringing in additional genuine frequencies/central rows or the full actual V. No arbitrary coefficient-growth conclusion, no source alias, no noisy inference and no execution. Independent mathematical and physical-scope review requested.
