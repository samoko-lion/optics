<!-- Independent mathematics and physical scope reviews PASS. Corrected obvious nonnegative-measure typo flagged in math review; no proof change. -->

# Exact all-angle circle recovery on finitely many parallel spatial lines, and a single straight-line truth against broad comparator with known slice mass

**New limited deterministic theorem, independent math/physical reviews required.** Generalizes finite point slice circle uniqueness to arbitrary finite signed compact measures on finitely many common parallel affine lines, not sparsity along each line. Gives a stronger one-world straight-line theorem against arbitrary compact positive spatial slice under explicit true incident slice mass normalization (or upper bound). No general singular support theorem or actual counterexample, covariance, counts, optical execution or hardware.

## 1. Exact physical setting and outcomes

Fixed known calibrated normalized hard annulus D_1−D_rho, 0<rho<1, ell=(1−rho)/2,u=(1+rho)/2. Unit true gain, zero displacement, fixed registered native square, positive compact admitted reciprocal-cutoff bracket, common compact spatial support K. Unknown arbitrary positive unit joint incident law P(ds,dx), complete exact actual ordinary HIT field on nonempty open real 2D pose patch; true MISS complement. Actual all-angle equality at known pupil, not a measured Fourier ring independent of optical law.

Compare two equal actual full fields, real finite signed compact joint difference D. At any fixed spectral color s0>0 (isolated or inside continuum), write positive slice measures μ_±(dx)=P_±({s0},dx), signed slice ν=μ_+−μ_−. Previously independently accepted actual leading half-power circle constraint:
    SCIENCE_HARD_ANNULUS_BROAD_LOOP_TWO_FOURIER_CIRCLE_ZEROS_AND_METHOD_LIMIT.md
    same stem _independent_redteam_audit_20261224.md (6040 B)
gives true angular Fourier zeros of ν at |k|=ell/s0 and |k|=u/s0. Only one circle used here. No local continuum density regularity or exposed threshold needed. Elementary finite point analogue SCIENCE_HARD_ANNULUS_FINITE_POINT_SLICE_ALL_ANGLE_CIRCLE_EXACT_RECOVERY.md used complex angular dominant term; line result not a mere application to finite discretizations because arbitrary line measures allowed.

**Theorems:**
1. If signed ν supported on finitely many affine straight lines all PARALLEL to ONE common direction, each line's spatial measure arbitrary finite compact signed, ν=0. For source-class sufficiency, both positive slices supported on finite families of parallel lines with same common direction (heights/counts may differ, shared orientation fixed or true common), then their union finite parallel family. No bound on number of lines or number of points within lines required, no known slice mass needed. If both worlds independently allowed different unknown orientations without common parallel guarantee, theorem not asserted.
2. If one positive true slice μ0 supported on ONE affine line (direction/offset possibly unknown as long as such support), competitor μ1 arbitrary compact positive spatial slice, and competitor's true incident slice mass ≤ true slice mass m0 (in particular both have same independently known prewindow slice mass), actual equality forces μ1=μ0. No pre-assumed line for comparator. Mass is actual joint incident mass at color s0, NOT total broadband unit mass or retained HIT count, and not generally known from circle zeros alone. If m0=0 and upper-bound mass condition trivial, both zero. Unknown marginal without this mass guard not covered.

When all isolated singleton spectral colors in the admitted finite interval + atom model satisfy either of the pertinent two-world prior conditions, their signed slice measures vanish. If remaining continuum C satisfies C∩(C/rho)=empty, known finite interval actual clear shift theorem gives total raw incident cubic equality. No whole continuum morphology inference. Statement 2 is one true line vs broad comparator only with explicit mass bound, not finite arbitrary noncollinear truth vs diffuse or arbitrary singular support.

## 2. Actual circle antecedent applies to ANY spectral slice, including arbitrary line measures

For equal actual ordinary fields known square multiplier + compact pose-bandwidth analyticity give true all-angle pre-square equality. Known calibrated annular decomposition and genuine signed native clear lip averaging infer true clipped cross field zero Y(t)=∫C_mix(st)exp(−it e·x)dD=0 for every direction e and real t≥0. C_mix saturated rho² below ell, partial ell<y<u, extinct above u. Prior circle theorem works by taking one-sided first-order Taylor remainder at t_*=ell/s0 or u/s0 divided by |h|^(3/2), physical derivative uniformly C^{0,1/2} on compact positive range. All nonmatching spectral colors pointwise O(h²) with uniform O(|h|^(3/2)) dominator, hence remove by finite signed measure DCT; exact two matching colors' lower and upper cap leading terms occur opposite sides and separately force their angular Fourier values zero. No assumption on spatial shape of matching slice, since compact spatial factor bounded/analytic in t. Therefore explicitly

    F_ν(k)=∫ e^(−ik·x)dν(x)=0 for all real |k|=r,               (1)

with r=ell/s0>0 (or u/s0). This circle is consequence of actual true field equality, not separate branch measurement. Any continuum companion may be singular, diffuse, atomic, or both; prior proof removed all nonmatching spectral contributions without smooth density requirement. Now use (1) only.

## 3. Finite parallel-line restriction lemma for arbitrary compact signed measures

**Lemma.** Let ν finite real (or complex) signed compact spatial measure on R² supported on union of finitely many parallel affine lines L_j. If F_ν zero on whole real Fourier circle of a fixed radius r>0, then ν=0.

Choose real orthonormal coordinates (x,y) with x parallel to common lines and y normal. Write distinct line heights h_1<...<h_m, merging coincident lines. Each signed compact measure ν_j on real x-coordinate is pushforward of ν restricted to L_j. Then entire in complex variables k_x,k_y,

    F(k_x,k_y)=Σ_(j=1)^m exp(−i h_j k_y) f_j(k_x),
    f_j(w)=∫_R exp(−i w x)dν_j(x).

Every f_j entire by compact support, bounded on real w by ||ν_j||TV. On real circle F(r cos θ,r sin θ)=0 all real θ. One-variable function
    z ↦ F(r cos z,r sin z)
is entire (compact support gives Fourier transform entire, composition with entire sin/cos), hence identically zero by identity theorem. This is mathematical use of complete real angular circle zeros, no complex-angle data.

For any real |w|>r put lambda=√(w²−r²)>0. The complex wavevector (w,i lambda) is reached in this angular parameterization:
- w>r: z=i T, cosh T=w/r, sin z=i sinh T.
- w<−r: z=pi−i T, cos z=−cosh T=w/r, sin z=i sinh T.
Therefore exact
    Σ_j exp(h_j lambda) f_j(w)=0    for every real |w|>r.       (2)

If m=1, this directly forces f1(w)=0 for all real |w|>r, entire identity ⇒ ν1=0. If m≥2 divide by exp(h_m lambda). Using real frequency bounds,
    |f_m(w)| ≤ Σ_(j<m) ||ν_j||TV exp(−(h_m−h_j)lambda)
             ≤ B exp(−δ lambda),
where δ=min_(j<m)(h_m−h_j)>0 fixed. For |w|≥2r, lambda≥|w|/2, so |f_m(w)|≤B exp(−(δ/2)|w|) on BOTH signs. Remaining compact real w also bounded. Note crucial difference from finite point dominant argument: f_m(w) may itself tend to zero, so cannot simply infer mass by limit. Instead exponential decay of Fourier transform of compact measure forces that line measure zero, as follows.

**Strip lemma.** If finite compact signed real-line measure ν_j has Fourier transform decaying exponentially on both real tails, it is zero. Choose a>0 smaller than decay exponent, so ∫ |f_j(w)|e^(a|w|)dw<∞. Define
    g(z)=(1/(2pi))∫_R exp(iw z) f_j(w) dw,   |Im z|<a.
Absolutely convergent, holomorphic on strip via uniform compact-substrip bounds (also all derivative factors |w|^k absorb exponential margin). On real x continuous. For each compact smooth test φ, Fourier inversion of φ and Fubini with finite ν_j and integrable f_j give ∫φ dν_j=∫φ(x)g(x)dx. Thus ν_j has this real-analytic density on real line. Compact support forces g=0 a.e. on nonempty open tail, continuity gives identically zero there, holomorphic identity theorem yields g=0 on whole strip. So ν_j=0. Exact analytical argument; no quantitative stability claim or assumption that every compact measure has smooth density.

Apply strip lemma to ν_m from (2): top line vanishes. Remove it, same complex angular equality remains for finite lower family, peel until all ν_j=0. This proves finite-parallel-line lemma. It includes a single actual straight line with arbitrary continuum along it (simpler one line argument also follows by restricting real projection w∈[−r,r], entire f1). It is not a finite-point approximation, and no need observer know h_j or decomposition: equality proof uses their true common parallel support.

Apply to (1) at any tested spectral slice under two-world common direction prior. ν=0, true entire signed spatial slice vanishes. This uses only one forced angular circle.

## 4. One line truth vs arbitrary positive diffuse comparator, explicit incident mass guard

Let μ0 be a nonnegative measure denoting a spectral slice supported on one physical straight line {x:n·x=h}, n unit normal, m0=μ0(K)>0. Equal complete actual fields imply equality of slice Fourier transforms on |k|=r, hence particular normal vector
    F_μ1(r n)=F_μ0(r n)=m0 exp(−i r h).
If comparator positive mass m1≤m0 independently, triangle inequality |F_μ1(r n)|≤m1 gives m1≥m0; therefore m1=m0. This is where actual equal incident slice mass (or upper bound) matters. It is not automatically supplied by broadband unit incidence (which fixes total across colors). Now multiply observed normal phase by exp(i r h) and integrate real part:
    ∫ [1−cos(r(n·x−h))] dμ1(x)
       =m1−Re(exp(i r h)F_μ1(r n))=0.
Nonnegative integrand and positive μ1 force r(n·x−h)∈2pi Z μ1-a.e. Thus comparator lives on parallel lattice family
    n·x = h+2pi j/r,    j∈Z.
Common compact spatial K permits only finitely many such heights. μ0 included in j=0. The signed difference ν=μ0−μ1 therefore supported on finite parallel lines, with arbitrary compact measures along them. Its actual full angular circle zero (1) and lemma §3 yield ν=0, hence equality of entire spectral slice. No need comparator itself have finite point count or known line geometry. The line orientation and offset of true source need not known numerically; uniqueness proof uses their existence and all directions of actual circle. The theorem also applies if positive μ0 support on a finite line lattice whose projection phases exp(−i r h_j) all identical, same mass condition, because it saturates same normal phase; not claiming general arbitrary finite parallel-line truth against broad comparator without phase alignment.

This is an actual one-world spatial support strengthening with explicit normalization. If mass of truth and comparator not constrained equally or upper-bounded, merely F_μ1(r n)=m0 exp(−i r h) does not give saturation of comparator's mass, so lattice conclusion not justified. No claim that absent mass guard full optical law has an alias; this step alone cannot remove it. Finite noncollinear true point union need not have any common saturated normal phase, so this one-world result is specifically straight/phase-aligned parallel supports, not arbitrary finite-vs-diffuse.

## 5. Raw cubic consequence and exact boundaries

For admitted E=C∪A finite actual closed continuum intervals plus isolated singleton colors, impose at each isolated color either two-world arbitrary compact common parallel-line support or one-world straight-line support with explicit incident slice mass guard. Actual full law then forces the corresponding signed spectral slice entirely zero. If all such atoms removed and C∩(C/rho)=empty, original true signed D now supported C and still zero actual ordinary field; prior finite pure-type clear shift cluster theorem (SCIENCE_HARD_ANNULUS_FINITE_INTERVALS_EXACT_CUBIC_AND_EXPOSED_SINGLETON_CHAINS.md, math PASS) identifies raw ∫s³dP. No continuum measure equality claimed. No new continuum local alias necessity under these source priors.
The finite parallel family proof is specialized: arbitrary countably dense line heights may lack positive top gap, nonparallel line families not covered, arbitrary curved or area-null support need not have one-circle uniqueness. A general compact signed spatial density can have one or more Fourier-circle zeros with nonzero mass; that algebraic observation is NOT an actual full optical same-law counterpair. No actual global alias inferred from lack of support/mass guard.

Complete exact all-angle actual field essential, not finite directions, estimated Fourier magnitudes, arbitrary unknown pupil/calibration, practical hardware, covariance or finite-noise stability. Independent mathematical and physical reviews requested: complex circle continuation reachable ±w, exponential strip compactness, common direction/support and one-world mass normalization. No claim of priority for elementary analytic restriction facts; literature comparison separate.
