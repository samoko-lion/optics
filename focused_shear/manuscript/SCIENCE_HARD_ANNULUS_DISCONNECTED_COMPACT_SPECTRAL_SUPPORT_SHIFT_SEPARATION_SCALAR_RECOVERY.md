<!-- Independent mathematical and physical scope reviews PASS for the stated sufficient optical mechanism, not unrestricted-mask lower bound. New proof record, not recovered original bytes. -->

# Known disconnected compact spectral support in a hard annulus: actual pure scalar sufficiency by finite threshold-gap clusters, and the limitation of shift-separated two-color closures

**New exact sufficient theorem and separate combinatorial obstruction, requiring independent math/physical review.** Fixed known normalized hard annulus D_1−D_ρ, 0<ρ<1, calibrated positive compact cutoff bracket [L,S], true unit admitted gain/zero chromatic displacement, fixed registered native square, broad positive finite joint submeasure μ with compact spatial support and known possibly disconnected compact spectral support E⊂[L,S]. Actual complete exact ordinary HIT mean field on nonempty open real 2D pose patch. Spectral support information can arise from a known deterministic ideal conditional HIT category (take the closure of its assigned actual spectral set as admitted E), no independently observed pupil components or normalization by retained detections. We prove sufficient separated shifted-support conditions for pure cubic/logarithmic incident scalar recovery even without a single global all-active/partial collar. Then prove that the same **compact closure separation sufficient mechanism** cannot cover the full log-band with two colors beyond the known moderate-width threshold. This is not a complete-field lower for arbitrary noncontiguous masks. A concrete pointwise proper shift-coloring fails actual recovery, illustrating the distinction. No covariance, count, noise, hardware or numerical claim.

Notation l=(1−ρ)/2,u=(1+ρ)/2,Z=1−ρ². Actual physical radial transfer

  H_ρ(y)=[P_clip(y)+ρ²P_clip(y/ρ)−2 C_ρ(y)]/Z.

Clear P_clip has cutoff1, mixed C_ρ contained value ρ² below l, partial on (l,u), zero above u. Known calibrated normalized true pupil. Define two log shifts a=−logρ>0 and b=log(u/l)>0. For E nonempty compact, write E_log=log E.

### Main sufficient statement
 - If E_log ∩ (E_log+a)=∅, pure scalar ∫s³dμ determined by actual full field.
 - If E_log ∩ (E_log+b)=∅, pure scalar ∫log(s/s_ref)dμ determined.
Mass and first moment s always identified. Each condition involves **disjoint compact support sets**, equivalently positive separation between corresponding distinct threshold families in real radius, not simply no pair of assigned interior wavelengths with exact shift.

## 1. Actual full-law identity and inferred clipped clear-sum / cross separation

Compare positive finite μ^+,μ^- of same actual ordinary mean field, supported in E×K, put real signed D=μ^+−μ^-. Full pose mean determines true finite mass: compact pose-bandwidth analyticity extends from open patch, dense nonzero known square multiplier with continuous pre-square Fourier gives its value at zero, where Hρ(0)=1. Thus no normalized μ mass assumed externally, mass difference zero. For every real k actual pre-square difference is zero. Fix real unit e and write
 G(z)=∫ exp(−iz e·x)dD,
 actual signed ray difference F(t)=∫ Hρ(st) exp(−it e·x)dD.

Common small central y below both inner radius and cross saturation has Cρ=ρ²; the same-source ± native germs have even hard-annular optical part1. Half sum gives G=0 near DC and hence entire by compact x. Adding back saturated cross term determines native summed diagonal clear difference S(z)=∫[P(sz)+ρ²P(sz/ρ)]exp(−iz e·x)dD=0, with P genuine native clear analytic germ. Actual upper/lower continuations yield real active P_clip and opposite imaginary lips beyond individual cutoff. Arithmetic averaging the two summed-clear lips with same source factor gives for all positive real t

  S_clip(t)=∫[P_clip(st)+ρ²P_clip(st/ρ)] exp(−it e·x)dD=0.

Subtracting Z F from this sum and dividing 2 gives actual pure physical cross difference

  Y_clip(t)=∫ Cρ(st) exp(−it e·x)dD=0.

These are inferred component fields from a known single pupil's actual full law, not independent optical channels. The derivation, branches and finite compact dominated boundary limits were independently qualified in full ordinary scalar phase-chart; see optics_fixed_hard_annulus_unknown_joint_spectrum_pure_log_scalar_strict_cross_collar_recovery_and_touching_cubic_alias_log_orthogonality_20261224.md and integrated optics_fixed_hard_annulus_unknown_joint_spectrum_actual_full_law_complete_continuous_pure_spectral_row_classifier_independent_clear_and_cross_thresholds_candidate_20261224.md . We use only those true exact sum/cross splitting identities here, no whole-bracket guard presumed.

## 2. Finite pure-type threshold cluster lemma

Let T1,T2 be nonempty disjoint compact subsets of positive real radius. Positive distance d0=dist(T1,T2)>0. There exists a finite increasing sequence of positive real gap points g0,...,gN, no point in T1∪T2, with g0 below all thresholds, gN above all thresholds, each successive open interval (g_(j-1),g_j) containing a nonempty cluster of thresholds entirely of one type (T1 or T2). Proof: start at min remaining union, its type. If an opposite-type threshold occurs to its right, take the least such threshold, and the largest threshold before it (all same type in current cluster), which exists by positive distance and compactness. Choose gap point strictly between. Advance to opposite least threshold, repeat. Each type change advances at least d0 in the bounded total range, so finitely many. If no opposite threshold remains, use final gap beyond maximum. This remains valid when either set has infinitely many components or nowhere dense parts; not enumerating individual points or assuming spectral density.

Every gap point is a strictly positive distance from all thresholds. Active/saturated/partial membership of s∈E defined by g is then a **compact clopen subset of E**, so analytic germ at g has a uniform optical threshold margin and fixed active sets; no mass sits exactly at a transition there.

## 3. Cubic recovery by pure-type gap differences of actual clipped clear sum

Outer threshold set T_o={1/s:s∈E}; inner T_i={ρ/s:s∈E}. E positive compact, both compact. T_o∩T_i=∅ iff no s2=s1/ρ occurs in E, equivalently E_log∩(E_log+a)=∅. Assume this strict set separation.

At any gap point g of threshold union define outer active E_o(g)={s∈E:g<1/s}, inner active E_i(g)={s∈E:g<ρ/s}. Near g on real axis the actual clipped clear sum zero identity equals the analytic expression

  S_g(z)=∫_(E_o(g)×K) P(sz)e^(−iz e·x)dD
      +ρ²∫_(E_i(g)×K)P(sz/ρ)e^(−iz e·x)dD .

Each active restricted integral analytic on centered disk radius strictly greater than g, since minimum of its relevant thresholds >g by compact gap margin (empty set contributes zero). Inactive terms absent, not continued as if physical nonzero. Thus S_g analytic zero germ at real g, identically zero on a disk containing origin.

Use gap sequence of section 2. For consecutive gaps surrounding a pure outer cluster, inner active set unchanged; subtract the two exact zero native expressions near common origin. Result is literal outer native integral over colors whose outer threshold lies in that cluster, zero:
  ∫_(s:1/s in (g_(j−1),g_j)) P(sz)e^(−iz e·x)dD =0 near0.
Every outer threshold belongs to exactly one such cluster, finitely many. Add to obtain total outer native A(z)=∫P(sz)e^(−iz e·x)dD=0 near0. Similarly both inner clusters separately recover their native contributions, or subtract A from known S=A+ρ²B to get B(z)=∫P(sz/ρ)e^(−iz e·x)dD=0. This is a new exact decomposition for shift-separated disconnected compact support, based on real physical gap restrictions and protected analytic continuation, not loop separation of arbitrary branch assignments.

With G=0, use same-source native combination ρB−A−(ρ−1)G=0. Clear P(y)=1−4y/π+2y³/(3π)+O(y⁵); constant and linear cancel, leading difference c3(ρ^-2−1)s³ z³ with c3=2/(3π) nonzero. Divide by z³ and let z→0 (same spatial phase tends1, compact s,x) to obtain ∫s³ dD=0. Hence pure cubic identified. No need all colors simultaneously outer active / inner extinct or a single global clear collar.

## 4. Log recovery by actual cross partial-set identities and pure lower-threshold cluster differences

Cross lower threshold family T_l={l/s:s∈E}, upper T_u={u/s:s∈E}; compact disjoint iff E_log∩(E_log+b)=∅. Assume this separation. For any real gap g of combined family, partition E into saturated S_g={gs<l}, partial P_g={l<gs<u}, extinct X_g={gs>u}; all three compact clopen relative subsets (threshold equality absent by margin). The inferred physical cross zero field at real g is analytic germ

  Y_g(z)=ρ²∫_(S_g×K)e^(−iz e·x)dD
             +∫_(P_g×K) C_part(sz)e^(−iz e·x)dD =0 near g.

C_part is the analytic partial-overlap germ from actual value on (l,u). Extinct part absent; saturated term is literal constant coefficient times entire source transform. If P_g empty, its log integral is already zero. Otherwise all partial colors simultaneously strictly partial at g, with uniform margin. Continue this exact zero germ to small positive z through a common upper-right path around the lower thresholds for those partial colors only. Such path exists: compact P_g has min upper threshold >g and max lower threshold <g. Choose path starting at g and ending strictly below min lower, with positive Im at crossings and |z| below min upper threshold, strictly away from all partial-color branchpoints; endpoints themselves away. Saturated term entire independent of path; extinct remains absent. Finite chain of disks along compact path supplies coherent common branch for all s∈P_g and permits dominated continuation under finite compact source integrals. This is not claiming continued saturated physical value of a partial germ.

On this common small-positive native branch, actual partial derivative C′(y)=−(4/(π y))sqrt(u²−y²)sqrt(y²−l²) has continued expansion c_log/y plus analytic odd powers, with c_log=−4i lu/π (or opposite sign on lower path), purely imaginary nonzero. Upper path continues second root to +i sqrt(l²−y²) below l, first root positive at0. Integrating gives

 C_cont(s z)=c_log log z+c_log log s+b0+E0(s²z²),

where b0 complex constant independent of s, E0 analytic with E0(0)=0, and branch log z real on final small positive endpoint. Common partial-germ continuation constants independent of s because all positive scaled paths homotopic in same upper sector avoiding both roots and origin. Equivalent to accepted strict cross collar log continuation but only partial-color subset needs guard.

Define entire spatial G_S(z),G_P(z) integrating exp(−iz e·x) over respective sets and L_P(z)=∫_(P_g×K) log s exp(−iz e·x)dD. Continued germ equals zero; thus as small positive z↓0,

  0=ρ² G_S(z)+(c_log log z+b0) G_P(z)+c_log L_P(z)+O(z²).

Remainder uniform by compact s,x. Divide by log z, use bounded analytic factors to get c_log G_P(0)=0, hence signed mass of partial subset zero. Then G_P(z)=O(z) (compact spatial first moment), so log z G_P(z)→0. Taking constant limit yields

  0=ρ² G_S(0)+c_log L_P(0).

Both G_S(0) and L_P(0) real because D is a real signed source difference and log s real; c_log purely imaginary nonzero. Thus each is zero separately. In particular ∫_(P_g×K) log(s/s_ref)dD=0 (reference term also zero by partial mass). This extraction neither assumes known saturated-subset mass nor requires subgroup spatial recovery; real/imag cancellation gives the pure scalar directly.

Apply finite pure-type cluster lemma to T_l,T_u. As g advances each lower-threshold cluster inserts exactly its colors into partial set (all lower passed, none corresponding upper exits during that interval). Compare two neighboring protected gaps before/after a cluster containing only lower thresholds. Their exact partial log totals both zero, difference equals pure log integral over precisely those entering colors. Every s∈E enters once at its lower threshold, which belongs to exactly one of finitely many lower clusters. Summing those differences yields global ∫log(s/s_ref)dD=0. Hence the pure log scalar identified. No single common all-partial collar for E, no requirement threshold clusters finite-color atoms; exact compact separated families suffice.

## 5. Strictly wider disconnected known-support example

Choose ε>0 smaller than d=min(a,b), and D0>max(a,b)+ε. Take known E_log=[0,ε]∪[D0,D0+ε] translated by any constant to fit positive s bracket. Differences within either component have magnitude <=ε<d, and positive difference between components >=D0−ε>max(a,b). Thus E_log disjoint from each of its shifts by a,b. Compact strict separation holds for both, so sections 3–4 recover both raw scalars from that known disconnected support even though total hull log width D0+ε exceeds both global strict collar guards (may be arbitrarily larger). Genuine full-field analytic result, not merely coloring graph intuition. This example pertains to one submeasure with that known support, not a proposed two-bin partition covering the entire connecting spectrum.

## 6. Two-bin closed-support separation obstruction and pointwise coloring distinction

For full admitted log interval [0,W], W=log(S/L), any measurable deterministic two-bin assignment E0,E1 in log coordinates covering interval exactly (with shared endpoints assigned to only one actual bin). For broad arbitrary source with each category support thus known contained in compact closure K_i=closure(E_i) relative to [0,W], sufficient proof above applies to each if

  K_i ∩ (K_i+a)=∅ and K_i ∩ (K_i+b)=∅,   i=0,1.

Then both known subbrackets (possibly disconnected) could identify both scalars and add their unnormalized integrals. But this **compact separated-closure mechanism cannot yield a two-bin design for W>=2d**, d=min(a,b). Indeed if one closure empty, other whole interval contains two points distance d, violating. If both nonempty and union [0,W], connectedness implies shared point x∈K0∩K1 (otherwise a disconnection into two disjoint nonempty closed subsets). When W>=2d, for every x∈[0,W] at least one of x+d,x−d lies in interval (since x<=W−d or x>=d). Let y such neighbor; y belongs to some K_i, and x belongs to that same K_i, violating its disjointness from shift d. Thus no such separated closures. At W<2d, contiguous midpoint split closures both width W/2<d supplies both; this is precisely known moderate-width construction where needed. We have not proved separated closures *necessary for actual recovery*: this obstruction only limits the above sufficient mechanism, not arbitrary two-bin designs.

**Pointwise shift coloring is weaker and insufficient by itself.** At coincident shifts a=b (ρ=√2−1), choose wide W>=2a and deterministic color h(x)=floor(x/a) modulo 2 on closed interval, half-open stripes with endpoint assignment by floor. For every x,x+a∈interval colors flip exactly, so actual assigned sets disjoint from their pointwise shifts by both a,b. But first bin contains the full interval [0,a) (guard width exact a) up to endpoint. Its actual physical contact unspun cubic and log scalar aliases are bounded Lebesgue spectral densities on closed [L,L e^a]; endpoint assignment affects none of their integrals. Extend such signed perturbation zero outside that subband and lift to positive unit broad joint pair as accepted contiguous-bin necessity. Both category fields match and respective scalar changes. Thus this pointwise proper coloring fails full actual recovery, illustrating why pointwise graph property alone cannot replace compact gap margin. Narrower alternating stripes may avoid individual contact-width components but still have touching shifted closures; no recovery or ambiguity assertion for such patterns from present proof.

For completeness a separate purely combinatorial observation about pointwise measurable colorability: if W>=a+b, restrict to half-open [0,a+b). Moving x→x+a if x<b and x→x−b if x>=b is rotation by a on the circle of length a+b. A measurable sign function g(x)=(-1)^{color(x)} flipping both shifts must satisfy g(Tx)=−g(x). Fourier coefficients on that circle give (exp(2π i n a/(a+b))+1) ghat_n=0; since |g|=1 nonzero L², some n has phase −1. If a/b irrational this impossible; if a=pδ,b=qδ with coprime positive integers p,q, it requires p+q even, equivalently both odd. Conversely for both odd, global floor(x/δ) modulo2 flips both shifts exactly, for any W. This is a graph/measurability result for the wide interval only, not an optical sufficiency or necessity criterion for arbitrary masks. No assumption that optical recovery requires pointwise shift coloring.

## Scope

Fixed known calibrated normalized hard annulus, broad unknown positive finite joint sources (or submeasures of deterministic HIT categories), known compact containing spectral support for each suff proof, compact spatial support, same registered square/actual complete exact means, unit gain/no displacement. Pure unnormalized incident cubic/log scalar integrals, exact analytic inference of physical clear-sum/cross means, not measured auxiliary components. Strict shifted-support separation sufficient; no converse for compact sets, arbitrary noncontiguous measurable two-bin design, touching shifted sets or smoothness-dependent contact recovery. No covariance, statistics/finite counts, practical hardware or optical execution. Independent review requested.
