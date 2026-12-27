<!-- Independent mathematics and physical scope reviews PASS. Directional finite-jet result; the later all-angle theorem removes this regularity requirement for finite point slices. -->

# Finite spatial atom count plus local finite TV differentiability: exact isolated spectral-slice recovery via two weak derivative gain

**New limited deterministic sufficient theorem, independent mathematical/physical reviews requested.** The actual cross kernel supplies two ordinary weak derivative orders of local smoothing when integrated against a TV-C^k spectral-spatial density. A finite exponential sum at the isolated spectral color cannot vanish to the resulting jet order unless zero. Explicit count/differentiability bound is SUFFICIENT, not optimal or universal for arbitrary spatial laws. No alias, covariance, finite counts, hardware or optical execution.

## 1. Exact model and priors

Known calibrated normalized hard annulus D_1−D_rho, fixed 0<rho<1, ell=(1−rho)/2,u=(1+rho)/2,R_X=u/ell. Unit true gain, zero displacement, fixed registered native square; positive compact cutoff bracket, common compact spatial support K. Unknown positive unit joint law on admitted E=C∪A where C finite union actual separated nondegenerate closed intervals and A finite isolated singleton colors disjoint C (arbitrary measures allowed elsewhere). Complete actual ordinary HIT mean on nonempty open 2D pose patch, true MISS complement. Consider real signed compact joint difference D of two equal-field worlds. Each tested isolated color s_* has optional atom slice D_* supported on at most N distinct SPATIAL points (signed finite measure count, N fixed finite positive integer, allowing collisions/cancellations reduce number). For class-wide sufficient condition, each candidate world at that color has ≤M spatial atoms, so D_* has at most 2M, regardless unknown positions/weights and coincidences. Color probability mass may differ; no known q. The matching companion spectral slice need not obey a spatial atom bound.

Choose at least ONE cross companion of each isolated color:
    c=R_X s_* (matching UPPER edge at own lower edge), or
    c=s_*/R_X (matching LOWER at own upper).
Assume actual effective signed spectral density in some open positive neighborhood U_c has form
    D|_(U_c×K) = δ_c(ds) D_c(dx) + M(s)(dx) ds,                 (1)
where D_c arbitrary finite signed spatial measure (possibly zero) and M:U_c→M(K) TV-C^k, k a nonnegative INTEGER, ordinary Banach norm differentiability/continuity through order k. No other singular spectral component within this neighborhood. For c at actual continuum endpoint, actual local ZERO-EXTENDED difference density must satisfy TV-C^k on both sides (matching jets through order k when appropriate); merely smooth up to boundary on one side not enough. If companion absent from C or matching isolated atom, M can be identically zero locally. Away from tested local neighborhoods no spectral smoothness needed. Pairwise condition on effective signed difference sufficient; both positive worlds each having the corresponding local density regularity (possibly separate exact companion atom) ensures it. Scalar smooth known q(s) alone, arbitrary conditional morphology, is not this condition.

**Claim:** If k≥N−1, signed spatial measure at tested isolated s_* vanishes for equal exact actual fields. In particular per-world at most M distinct spatial point components at s_* and k≥2M−1 suffice. For every isolated color satisfying this (possibly its own count/regularity order and one designated companion), its whole signed atom slice identified. Then with clear continuum separation C∩(C/rho)=empty total raw cubic ∫s³dP identified. No claim minimal k, universal finite differentiability for general compact spatial profiles, or refusal of aliases for lesser k. For a generic finite signed point slice, multiplicity bound may be smaller in particular cases; sufficient criterion only.

Antecedent TV-C∞ exact companion theorem
    SCIENCE_HARD_ANNULUS_ATOM_RECOVERY_ONE_TV_CINFTY_CROSS_COMPANION.md
    with _independent_redteam_audit_20261224.md (6250 B).
That proof used smooth background against arbitrary finite Taylor zero order of an entire G. Present adds rigorous exact k+2 differentiability gain from literal physical kernel and finite exponential sum root multiplicity. Prior broad finite-measure leading circle result still valid absent all smoothness, but not enough for arbitrary entire G.

## 2. True actual physical cross equality and localization

Same known normalized pupil and complete actual equality imply true all-angle pre-square equality through compact pose-bandwidth analytic extension and dense nonzero known square multiplier. Genuine central parity gives G_total=0, arithmetic true clear native lips infer actual summed-clear field zero; subtract normalized full annulus gives literal mixed cross field
    Y(t;e)=∫ C_mix(st) exp(−it e·x)dD=0    for all t≥0,e unit.  (2)
No independently observed cross component. Actual C_mix saturated rho² below ell, partial ell<y<u, extinct y≥u. Its derivative
    C_mix'(y)=−4/(pi y) sqrt((u²−y²)_+) sqrt((y²−ell²)_+)
for positive y, continuous incl both endpoints (zero outside partial branch). All geometry known.

At tested atom threshold t_*=ell/s_* or t_*=u/s_* by companion choice, possible concurrent matching colors exactly s_L=ell/t_* and s_U=u/t_* (one s_*, other c). Isolated s_* separated spectrally from all other admitted colors. At c use (1), choose smooth real spectral cutoff chi with compact support in U_c, equal1 near c (and avoiding s_*). Split D into two exact matching slices, regular local density N_reg(s)=chi(s)M(s) extended zero outside U_c, and D_away. Function N_reg TV-C^k with compact positive support globally, all derivatives through k continuous and bounded by compact support. D_away supported on s positive compact subset separated from BOTH s_L,s_U since cut off neighborhood and remove matching slices; its actual kernel stays active partial, saturated or extinct on a common real interval around t_* with positive margin. Partial branch extends holomorphically there, constant/zero others, compact x and finite D justify uniform integration. Thus Y_away analytic near t_*. No continuum density assumptions elsewhere, no differentiation at a moving unisolated edge in D_away.

Need prove local regular density contribution actual real function C^(k+2) across t_*; merely substituting y=st in earlier C∞ proof immediately gave C^k, but extra two derivatives now important.

## 3. Exact weak two-derivative gain in log variables, with Banach-valued density

The physical scalar kernel C_mix(y) is C¹ on y>0. Its second derivative inside partial segment has terms O(distance^(-1/2)) near ell,u (differentiate sqrt factors; ell>0, u>ell finite), and zero outside. These are locally integrable; because actual first derivative continuous across both endpoints, its weak derivative contributes no endpoint delta. Thus C_mix locally W^(2,1) on positive real y. After y=e^v log change, K_phys(v)=C_mix(e^v) locally W^(2,1) on R: derivative includes e^v C'_mix and second derivative e^(2v) C''_mix+e^v C'_mix, integrable on compact v (or same piecewise C¹ and edge bounds in v). Saturated constant tail and extinct support cause no local issue.

Set tau=log t, sigma=log s (positive t near t_*); B(sigma)=exp(sigma) N_reg(exp(sigma)), TV-C_c^k on real log line. Literal density integral is
    F(tau)=Y_reg(exp(tau))
          =∫ K_phys(tau+sigma) ⟨Φ(tau), B(sigma)⟩ d sigma,
    Φ(tau,x)=exp(−i exp(tau) e·x).
The test source phase has derivatives of every finite order continuous/bounded in sup norm C(K) on compact tau; dependence only on tau,x, NOT sigma. Fix compact tau-neighborhood of log t_* in positive t, sigma support compact. Insert smooth scalar compact cutoff in v=tau+sigma equal1 on this entire compact range and open margin. Let K(v) resulting compact W^(2,1) kernel, equal actual K_phys exactly wherever above integrals evaluate in that tau-neighborhood. This cutoff auxiliary only, no physical field modification. Then F uses K.

Take smooth compact mollifications K_epsilon of K, converging in W^(2,1)(R). Define corresponding F_epsilon. For derivative order m≤k+2, ordinary smooth kernel differentiation in tau gives
    F_epsilon^(m)(tau)=Σ_(r=0)^m binom(m,r)
       ∫ K_epsilon^(r)(tau+sigma)
                      ⟨Φ^(m−r)(tau), B(sigma)⟩ d sigma.
In each term take l=max(0,r−2), so 0≤l≤k and r−l≤2. Because ∂tau K(tau+sigma)=∂sigma K(tau+sigma), integrate by parts l times in real sigma, with no boundary terms as B compact C^k. Crucially Φ^(m−r) independent of sigma, so derivatives fall ONLY on genuinely existing TV derivatives B^(l). Banach pairing justified by continuous linear evaluation against C(K); standard scalar IBP then yields

    (−1)^l ∫ K_epsilon^(r−l)(tau+sigma)
                   ⟨Φ^(m−r)(tau), B^(l)(sigma)⟩ d sigma.      (3)

This formula for m=0 and all higher m≤k+2 uses at most two weak kernel derivatives. On compact tau-neighborhood, supremum error of (3) when replacing K_epsilon^(r−l) by weak K^(r−l) is bounded by
    ||K_epsilon−K||_(W^(2,1)) · sup_tau ||Φ^(m−r)(tau)||∞
                                · sup_sigma ||B^(l)(sigma)||TV,
using shift-invariance of Lebesgue L1 norm; finite uniform bound. Hence F_epsilon→F uniformly and its classical derivatives of orders1,...,k+2 converge uniformly to continuous functions (each prior derivative continuous, uniform limits continuous). Standard fundamental theorem of calculus successive derivative limit on closed subintervals implies F is C^(k+2) in interior, with derivatives equal these limits. This proof does not assert differentiability of actual clipped kernel to order>2; integration shifts only legitimate derivatives to density. All finite-order local estimates valid for each fixed source pair and direction, not common modulus/minimax.

Smooth positive diffeomorphism t↦log t yields actual Y_reg(t) C^(k+2) across t_*. Combined with analytic Y_away, all nonmatching-colors contribution genuinely C^(k+2) there. Add analytic lower atom saturation constant to background as needed. This rigorous gain uses compact log density after cutoff, not merely a weak spectral marginal or smooth total masses.

## 4. Actual cusp order bounds at matching slices, no finite-k conclusion without sparsity

Physical true partial overlap derivative near ell or u gives literal one-sided cap forms by integrating sqrt-distance times analytic nonzero factor:
    C_mix(ell+tau)=rho²−tau_+^(3/2)L(tau),
    C_mix(u−tau)=tau_+^(3/2)U(tau),
L,U real analytic near0 with strictly positive values at0, actual saturation/extinction on inactive side. Let G_L(t),G_U(t) entire directional spatial Fourier characteristics of D({s_L},dx),D({s_U},dx) matching slices (possibly zero, companion arbitrary compact spatial measure). Set h=t−t_*. From (2) local exact
    0=Bkg(t) − h_+^(3/2) l(h) G_L(t)
             +(−h)_+^(3/2) u0(−h) G_U(t),                     (4)
where Bkg C^(k+2), includes lower saturation rho² G_L and all nonmatching regular/away responses. l(h)=s_L^(3/2)L(s_L h), u0(−h)=s_U^(3/2)U(s_U(−h)) analytic nonzero at0. Both signs from actual active sides. For tested lower atom restrict h>0, opposite upper cap exactly absent; for tested upper atom restrict h<0, opposite lower cap absent. Thus arbitrary matching companion spatial law poses no extra differentiability requirement, and caps cannot cancel one another on the tested side.

If tested entire G_s not identically zero, it has integer finite zero order n at t_* (n=0 possible without constraints). Multiplying analytic nonzero cap factor gives leading nonzero h^(n+3/2) (or inward −h). Derivative of inward order n+2 on active side has nonzero h^(-1/2) leading term, remainder less singular by analytic expansion. It contradicts Bkg having bounded continuous derivative of that order whenever n+2≤k+2, i.e. n≤k. Therefore actual equality and finite density regularity force
    G_s identically zero OR ord_(t_*) G_s ≥ k+1
in every direction. This is purely a necessary finite vanishing jet constraint under (1). Without a priori spatial count bound, cannot infer entire G zero from finite k: arbitrary compact spatial signed transform can vanish to high finite order. Earlier TV-C∞ theorem handles unbounded finite n, but here limited claim only.

## 5. Finite distinct spatial atoms and Vandermonde root order

Suppose tested signed slice D_* supported on at most N distinct spatial points. If D_*≠0, write
    D_* = Σ_(j=1)^n c_j δ_(x_j),    1≤n≤N,
with distinct x_j and nonzero real c_j (zero/collided components already combined). Choose a REAL unit direction e such that all projections ξ_j=e·x_j pairwise distinct. Existence: each nonzero difference x_i−x_j excludes only two perpendicular unit directions; finite union cannot cover unit circle. No observer assigned known positions, existence argument for uniqueness upon comparing worlds. On that direction
    G_s(z)=Σ_j c_j exp(−i ξ_j z).
If its derivatives through n−1 vanish at real t_*, the linear equations
    Σ_j (−i ξ_j)^m [c_j exp(−i ξ_j t_*)]=0,   m=0,...,n−1
have nonsingular Vandermonde coefficient matrix (distinct ξ_j). Hence all c_j exp factors zero, contradiction. Thus nonzero G on this direction has some nonzero derivative order ≤n−1≤N−1 (in particular not identically zero; no additional sign constraint). If k≥N−1, §4 forces zero order ≥k+1≥N, impossible. Therefore D_* zero. At every tested singleton satisfying this bound, full signed spatial measure removed exactly; no need jointly infer positions, only equality. If each candidate world carries ≤M spatial points at s_*, their signed difference has ≤2M after combining coincident positions, so effective k≥2M−1 suffices. No sharpness: e.g. sign or extra angular constraints might yield better specific small counts, not claimed. No uniform proof when count unbounded or continuum spatial law.

Applying to every isolated s_* with its own fixed count/one-companion differentiability guard yields no signed singleton contributions. Return to original equal full ordinary fields (no continuum change), D supported on C. Under known clear continuum shift separation C∩(C/rho)=empty, prior finite pure-type actual clear cluster theorem SCIENCE_HARD_ANNULUS_FINITE_INTERVALS_EXACT_CUBIC_AND_EXPOSED_SINGLETON_CHAINS.md (math PASS) gives raw incident cubic equality. No interval alias necessity under added finite differentiability/sparsity; they may exclude previous unconstrained counterpairs.

## 6. Copy guards

This is an explicit limited SUFFICIENT theorem: actual local TV-C^k effective signed continuum density (or both source priors ensuring it), correct local zero-extension across endpoint, at least one cross companion, finite tested isolated spectral slice spatial atom count bound N and k≥N−1; no finite-k universality for arbitrary spatial morphology or fixed scalar q alone. Count refers to spatial atoms of ONE isolated spectral color's joint slice under both worlds and not total number of spectral colors or all source support. Companion opposite atom arbitrary compact spatial law allowed. No optimal differentiability or spatial sparsity tradeoff, no alias for violating guard, no numerical magnitudes or finite count. All exact optical cross rows are inferred from one actual pupil, no new branch measurement. Independent math/physical reviews required, especially W²,1 weak derivative legitimacy and uniform mollification/IBP, generic-direction Vandermonde and guard distinction.
