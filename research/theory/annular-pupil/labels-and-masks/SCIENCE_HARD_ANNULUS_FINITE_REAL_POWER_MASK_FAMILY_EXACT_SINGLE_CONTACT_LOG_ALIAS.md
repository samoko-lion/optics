<!-- Independent mathematical and physical scope reviews PASS for fixed finite real-power family exact single-cross contact. New proof record. -->

# Exact single-cross-contact log alias for a finite family of REAL power same-kernel HIT masks, with negative shifts admitted

**New exact author candidate, independent hostile mathematical/physical review required.** This is a separately derived high-reference version of the finite nonnegative-power endpoint-suppressed stencil, not an inference from strict-width smoothing or an extrapolation of positive-shift regularity. It permits each of finitely many fixed real powers of either sign, including negative integers precisely at potential rational poles. No arbitrary mask, continuum power family, covariance, count, simulation, or hardware.

## 1. Exact model and antecedents

Known calibrated normalized hard annulus D_1−D_rho, fixed 0<rho<1, unit true gain and zero displacement, known registered native square. Positive nondegenerate admitted reciprocal cutoff bracket [L,S], unknown arbitrary unit positive joint incident law on [L,S]×K for fixed compact spatial support K having interior. Fixed finite real exponent set B={0}∪B_* with B_* distinct nonzero REAL powers, r=|B_*|≥1. Every fixed known legal same-kernel conditional HIT mask is a real linear combination of s^b for b in B; several exclusive masks must have nonnegative values and sum≤1, so ordinary residual HIT plus one common true MISS. Negative powers bounded on positive closed bracket. No new incidences or independent observed clipped components. Let ell=(1−rho)/2,u=(1+rho)/2. We construct actual positive unit compact pairs with identical ordinary and all named s^b-weighted physical fields, hence identical complete actual category laws, with different true incident scalar ∫log(s/s_ref)dP, at

    log(S/L)=log(u/ell),                                        (1)

and wider by translation. No endpoint spectral atoms, widening support or smoothing room. Unknown true spectral marginal may change; no known-q restriction.

Two key antecedents:
(1) finite nonnegative powers equality author optics_hard_annulus_finite_nonnegative_real_power_same_kernel_HIT_masks_exact_single_cross_contact_log_scalar_alias_multirow_stencil_endpoint_suppression_half_integer_no_delta_20261224.md (20157 B), with math PASS same stem _independent_redteam_audit_20261224.md. Endpoint proof strategy reproduced below.
(2) all-real strict single hull high-reference author optics_fixed_hard_annulus_finite_real_power_combination_same_kernel_HIT_masks_actual_log_alias_strict_single_cross_hull_high_reference_rational_elimination_negative_shift_20261224.md (15470 B) and independent audit same stem _independent_math_audit_20261224.md (9096 B). High-reference rational pole behavior and rank are adapted here to actual offset stencils. In contrast to that donor, we need exact bounded ordinary inverse transforms without smoothing, and must prove new coefficient-level cancellations under every monomial offset.

## 2. Actual transform identities, high-reference normalization

Let P(y) be true clear disk clipped OTF, positive on [0,1), P(0)=1, zero above1; true mixed C(y) constant rho² on y≤ell, positive to u, zero beyond u. Actual normalized annular H_rho=[P+rho²P(·/rho)−2C]/(1−rho²). For Re p>0 denote literal Mellin H*(p)=∫y^(p−1)P(y)dy and C*(p)=∫y^(p−1)C(y)dy. Define a=ell²,c=u²,Q(v)=(v−a)(c−v),theta=rho². Actual identities by clear derivative beta recurrence and physical cross derivative IBP:

    H*(p+2j)/H*(p) = [p/(p+2j)] r_j(p),
    r_j(p)=prod_(h=0)^(j−1)(p+2h+1)/(p+2h+4),  r_0=1,            (2)
    D(p)=∫_ell^u y^p(−C'(y))dy=(2/pi)∫_a^c v^(p/2−1)sqrt(Q(v))dv,
    D(p)=p C*(p) for Re p>0,
    (p+6)D(p+4)=(p+3)(a+c)D(p+2)−p a c D(p).                     (3)

True derivative −C'=4 sqrt((u²−y²)(y²−ell²))/(pi y) on (ell,u), zero elsewhere; D entire compact-log transform. (3) follows by integrating derivative of v^(p/2)Q^(3/2) (a>0, endpoints zero), hence entire identity. (2) actual multiplied analytic identity on right domain only, no physical negative Mellin moment needed. In particular pH*(p)→1 near p=0 positive.

For all nonzero b in B_* choose a common fixed integer J≥1 with q_b=2J+b>0 (also q_0=2J>0). Only OFFSET columns k=0 or k≥J will be used. For each b in B_* define rational R_k^[b](w) (k≥J forward, k=0 backward) satisfying, on genuine right domain,

    H*(w+b+2k)=R_k^[b](w) H*(w+b+2J).                           (4)

For k≥J forward factor product from J onward using (2), regular at w=0 and R_k^[b](0)=H*(b+2k)/H*(q_b). At k=0 inverse product
    R_0^[b](w)=prod_(h=0)^(J−1)
       [(w+b+2h+2)(w+b+2h+4)]/[(w+b+2h)(w+b+2h+1)].
Denominators have distinct linear factors w+b+n for n=0,..,2J−1, so at most simple pole w=0 even for negative integers. No H*(b) evaluation.

Similarly rational A_k^[b](w),B_k^[b](w) represent actual entire D:

    D(w+b+2k)=A_k^[b](w)D(w+b+2J)+B_k^[b](w)D(w+b+2J+2).        (5)

Initial pairs at J,J+1 are (1,0),(0,1); k≥J forward recurrence (3) has denominators w+b+2h+6 nonzero at0. For k=0 use backwards expression for h<J:
    D(w+b+2h)=[(w+b+2h+3)(a+c)D(w+b+2h+2)
                     −(w+b+2h+6)D(w+b+2h+4)]/[(w+b+2h) a c].
Induction from J downwards shows both coefficients at step h have a common denominator dividing nonzero constant times prod_(l=h)^(J−1)(w+b+2l). Indeed previous next-two denominators already both divide product over l=h+1 onward, so summation does not duplicate factors. Each factor distinct, hence at most simple pole at0 for k=0 even when b is a negative even integer. This is rational identity for actual D, not backward definition/integration of low physical moments.

For rank only define low auxiliary gtilde(y)=4 sqrt((u²−y²)(ell²−y²))/(pi y) on 0<y<ell, primitive Ctilde(y)=∫_y^ell gtilde there, zero above. It is positive with asymptotic (4u ell/pi)log(1/y) at0. At positive arguments Dtilde(q)=∫y^q gtilde =q Ctilde*(q). The derivative of v^(q/2)(−Q)^(3/2) integrates to zero for Re q>0 and gives same recurrence (3). For each b in B_* actual/low reference pairs at q_b,q_b+2 positive and independent since their y² means respectively strictly above and below a. Thus on k≥J only, the coefficient pairs A_k^[b](0),B_k^[b](0) expand both actual and low derivative transforms at b+2k>0 via high-reference FORWARD recurrence. No auxiliary low moment is evaluated at b≤0 or other nonpositive argument. No low auxiliary in physical source.

## 3. Modified regular rational stencil, exact common physical offset identities

Let
    W_k(w)=prod_(b in B)(w+b+2k),
    L_b(w,k)=prod_(b0 in B with b0!=b)(w+b0+2k),
so W_k=(w+b+2k)L_b literal polynomial, degree r+1 versus r. On any d+1 distinct offsets k from {0}∪{J,J+1,...}, with d=4r+2, define these d rational rows:
- two UNshifted clear rows L_0(w,k) r_k(w), theta^k L_0(w,k) r_k(w);
- for EACH b in B_* two shifted clear rows W_k(w) R_k^[b](w), theta^k W_k(w) R_k^[b](w);
- for EACH b in B_* two shifted cross coefficient rows L_b(w,k) A_k^[b](w), L_b(w,k) B_k^[b](w).

All regular at w=0. For unshifted r_k forward denominators w+2h+4≠0 there. For high offsets k≥J, all references forward positive. At offset0, W_0 contains w factor, and L_b(w,0) for b!=0 also contains w factor; thus BOTH kinds of possibly simple backwards-reference poles in (4),(5) canceled. Distinct nonzero shifts ensure other W_0 factors nonzero at0; no missed p+b divisor because L_b is literal product. This modification is why one cannot substitute negative shifts directly into old low-reference positive stencil.

Clear rational denominators by common polynomial normalized1 at0, take usual signed maximal cofactors A_k^K(w), real polynomials. They null all d listed rows identically. For polynomial input B_*(v) define Euler E_v=v∂v stencil

    T_p^K B_* = sum_(k in K) v^k A_k^K(p+2 E_v) B_*(v)
              = sum_j a^K_(B_*,j)(p) v^j.                       (6)

(Here K denotes chosen finite offsets, not spatial support.) We verify exact underlying shifted RESPONSE equations for the vector F_j=W_j(p)a_j, not just a formal recurrence in the shifted coefficient p.

For single input monomial v^n, entries at j=n+k with w=p+2n. Thus W_j(p)=W_k(w), L_b(p,j)=L_b(w,k). On sufficiently right p:
* Unshifted outer clear contribution is H*(p+2j)W_j = w H*(w) L_0(w,k) r_k(w), by (2), including k=0 cancellation. Common factor w H*(w) independent of k. Inner contribution also common rho^(w+2) times theta^k. The first two stencil rows annihilate them.
* For b!=0 actual weighted clear H*(p+b+2j)W_j = H*(w+b+2J) W_k(w) R_k^[b](w). Inner adds common rho^(w+b+2) times theta^k. These are exactly the high-reference stencil rows, cited at w=p+2n, not p alone.
* For b!=0 cross actual C*(p+b+2j)W_j = L_b(w,k)D(w+b+2k), and expand by (5) into high-reference pair D(w+b+2J),D(w+b+2J+2) independent of k. Both coefficient rows annihilate it. We require no independent measured reference or linear independence of those entire functions across b.
* Only b=0 cross remains, untagged contraction sum_j L_0(p,j) a_j(p) D(p+2j).

Linearity in monomial inputs proves all listed physical clear and nonzero-shift cross equations identically on true right domain for arbitrary B_*, and hence when multiplying the ENTIRE VECTOR by one common scalar function in p. We will cancel remaining unshifted actual cross through one single-transform syzygy. In particular no negative-shift native optical substitution or derivative of spectral source employed.

## 4. Rank high offsets and choice of two stencils

At w=0 divide columns k≥J by W_k(0)>0 (all b+2k>0). Unshifted rows become H*(2k) and theta^k H*(2k), since r_k(0)/(2k)=H*(2k). Each other clear row becomes its literal high moment H*(b+2k)/H*(q_b) up to factor theta^k. Each nonzero-shift cross basis pair becomes A_k^[b](0)/(b+2k), B_k^[b](0)/(b+2k); invertible actual/low reference pair matrix converts them to C*(b+2k),Ctilde*(b+2k). Add a single extra row

    R_extra(w,k)= L_0(w,k) D(w+2k),                             (7)

value at0 after same division C*(2k). Thus d+1 sequences on all integers k≥J reduce to:

    H*(2k+b), theta^k H*(2k+b), C*(2k+b) for b in B;
    Ctilde*(2k+b) for b in B_*.                                 (8)

Count 3(r+1)+r=4r+3. Independent by exact support peeling even with negative real shifts. A relation gives zero all polynomial-in-y² moments of finite signed measure y^(2J−1)K(y)dy on [0,1], where
    K(y)= A(y)P(y)+I(y)P(y/rho)+X(y)C(y)+U(y)Ctilde(y).
A,I,X combinations of real powers in B and U in B_* (rho^b factors absorbed by change variable for inner). Finite since 2J+b>0 for all and auxiliary low primitive has only log growth. Polynomial density implies measure zero, hence continuity on open cutoff intervals gives K=0 there. Outer-only (u,1) removes A by distinct real powers independence, true cross-only (max(rho,ell),u) removes X. Distinct inner/low cutoffs peel one then other. At coincident rho=ell the ratio of any two nonzero finite real-power sums I/U has asymptotic c0 y^delta with real delta and c0!=0 (smallest exponent with nonzero coefficient), incompatible with −Ctilde/P ~−(4u ell/pi)log(1/y); zero sum separately forces other zero. Thus no remaining relation. This uses strictly positive arguments for moment rank, even though exponents themselves can be negative. No assumptions about rational bases independence between b.

Choose K0 consisting of offset0 plus d high offsets k≥J with nonsingular d-row minor at0, so A_0^(K0)(0)!=0 (deleting offset0). Choose K1 consisting of d+1 high offsets with nonsingular full (d+1)-row matrix at0; its d-cofactor contraction with extra row (7) is nonzero. These choices follow from finite-dimensional span of independent sequences; no numeric degree tuning. All K1 offsets positive, so constant coefficient of (6) always zero. Let D_max be maximum polynomial degree of all these cofactor polynomials, M=D_max+r. Constants and degrees finite for fixed B,rho; no uniform estimate.

## 5. Preserve actual nonzero log residue while suppressing endpoints

For any stencil input B_* set actual unshifted contraction
    S_B(p)=sum_j L_0(p,j) a_(B_*,j)(p) D(p+2j).                 (9)
At p=0 and omega=(2/pi)sqrt(Q(v))/v on [a,c], zero outside,
    S_B(0)=∫_a^c omega(v) [prod_(b in B_*)(b+2 E_v)] T^K_0 B_*(v)dv.
Negative b are only real constant coefficients in this polynomial differential operator; no sign restriction needed. For K1 let E_op be composed operator inside integral, order≤M with polynomial coefficients. Distribution V=E_op^tr omega_ext supported [a,c] nonzero since pairing with B_*=1 is the nonzero extra row contraction. Need its interior restriction nonzero, not merely derivatives of endpoint deltas.

At either endpoint inward t, omega_ext=t_+^(1/2) h(t) analytic factor (simple zeros, a>0). Formal transpose expresses V locally as Z=sum_(j=0)^M ∂_t^j[t_+^(1/2)h_j(t)] analytic h_j, orientation signs included. If Z zero on small positive interval, take M+1 causal primitives termwise, each I^(M+1−j) defined zero for t<0 and repeated integral from0 for t>0. Integrating analytic series against ξ^(1/2)(1−ξ)^(n−1)/(n−1)! for n≥1 gives I^n=t_+^(n+1/2) times analytic factor. Thus combined W=t_+^(3/2)A(t) analytic factor and W^(M+1)=Z in distributions. If Z=0 interior, W polynomial degree≤M there. A nonzero analytic factor produces noninteger leading power, impossible for nonzero polynomial, so W=0 near0 and no endpoint distribution remains. Applying both endpoints, V zero on entire interior would imply V=0 globally, contrary to rank. Hence ordinary analytic interior V nonzero.

Choose endpoint power N=3M+2. For B1=Q^N P1 polynomial in K1, ordinary IBP transfers all operator derivatives to omega: derivative order l of coefficient times omega O(t^(1/2−l)), multiplied by boundary B1 derivative order j−1−l O(t^(N−j+1+l)), so boundary terms vanish with net exponent N−j+3/2>0, and integral B1 V finite even at endpoints. Thus S_B1(0)=∫ Q^N P1 V. Signed integrable density Q^N V nonzero, so polynomial density supplies some fixed real polynomial P1 with nonzero pairing. Let B0=Q^N in K0; write a_(i,j),S_i. Then a_(0,0)(0)=A_0^(K0)(0)Q(0)^N!=0, Q(0)=−ac!=0 as polynomial coefficient, a_(1,0)(p)=0 identically, and S1(0)!=0. All suppression estimates use fixed endpoint roots a,c>0, not v=0.

Now define finite
    F_j(p)= W_j(p)[a_(0,j)(p)S_1(p) − a_(1,j)(p) S_0(p)].       (10)
All physical clear and nonzero-shift cross rows null by §3 for both stencils. Remaining unshifted cross row S0 S1−S1 S0=0. Each summand contains just one unshifted actual D contraction, no other physical or auxiliary D basis in constructed support. At log DC,
    F0(0)=0,
    F0'(0)= (prod_(b in B_*) b) A_0^(K0)(0) Q(0)^N S1(0)!=0.    (11)
Every b nonzero, negative signs irrelevant to nonvanishing. This is where offset0 rank matters, even if backward-reference poles were present; W_0's factor p appears exactly once and paired a_(0,0) nonzero at0 as proved, not canceled by rational singularity. No primitive division.

## 6. Exact closed support and true shifted Mellin recovery

Cofactor degree≤D_max means (6) coefficient-wise p-degree≤D_max, differential order≤D_max and loss of at most D_max endpoint zero orders of Q^N. Applying product r factors (p+b+2E_v) for L_0 additional order/degree≤r. Consequently S_i finite linear combination of p^h, h≤M, times transforms of physical ordinary densities on J_log=[−log u,−log ell], with v=e^(−2z):
    eta(z) Q(v)^(N−M) P(v), eta=(4/pi)sqrt(Q(v)),
extended zero outside, P real polynomial. Correct derivative pushforward in (3): dv=−2v dz, yielding eta; simple endpoint roots in z because v>0. Their inward exponent N−M+1/2=2M+5/2, hence globally C^(2M+2) vanishing all endpoint jets through that order. p^h corresponds to ordinary compact derivative for Laplace kernel exp(−pz), at most M derivatives yields C^(M+2) compact inverse S_i densities. Exterior multiplier W_j a_(i,j) in (10) degree≤r+1+D_max=M+1, another ≤M+1 ordinary derivatives leaves C¹ compact inverse density in same CLOSED hull. No endpoint distributions, support widening or convolution. This degree budget independent of degree of chosen input P1, depending only on stencil cofactor degree/order and # shifts.

Translate by delta=log L+log u to map J_log exactly onto [log L,log S] at (1); on wider bracket place at left. Common transforms P_j(p)=exp(−p delta)F_j(p) preserve all row zeros, F0=0 and derivative (11). Real inverse densities g_j continuous bounded compact. Set f_j(s)=s^(2j−1)g_j(log s), bounded ordinary coefficients on admitted bracket, true Jacobian P_j(p)=∫s^(−p−2j)f_j ds. Mass ∫f0=0, log moment −P0'(0)!=0.

For each literal actual physical clipped component K_comp in {P(y),rho²P(y/rho),C(y)} and EACH b∈B (negative, positive or zero), the actual real response at radial r0 is
    ∫_L^S s^b K_comp(r0 s) sum_j r0^(2j)f_j(s) ds .
Its actual Mellin integral at zeta is sum_j K_comp*(zeta+2j)P_j(zeta−b), with p=zeta−b. Choose Re zeta sufficiently right for all finite b, p and all w=p+2n in the finitely many monomial stencil terms, to ensure positive arguments of the actual integrals and away from all rational denominator roots. True identities of §3 and (10) apply exactly, giving zero. s^b bounded on [L,S]; radial response bounded continuous near0, compact upper support; Fubini and weighted Fourier uniqueness along log-radius vertical line imply actual real response zero everywhere incl zero by continuity. Thus complete actual same-kernel annular weighted fields all vanish for this signed difference. No assumption that negative powers extend physical kernel beyond cutoff, no actual nonpositive Mellin evaluation.

Define signed joint density V_source(s,x)=sum_j f_j(s)(−Delta_x)^j chi(x) where chi smooth real nonnegative compact unit bump in int K. In angular Fourier convention each multiplier |k|^(2j), so actual every b-weighted pre-square Fourier difference zero. Marginal f0 ds, total mass zero, true log moment nonzero. Fixed positive continuous whole-bracket spectral unit baseline q0 and smooth compact spatial p0 positive on supp chi admit genuine positive normalized compact q0 p0 ±epsilon V_source for small fixed epsilon>0, distinct incident log scalar −2epsilon P0'(0). Square integration preserves all zeros, actual tag fields each known finite real-power linear combination therefore match. Residual HIT total minus all tagged marks matches; one pooled true MISS matches by unit incidence. No additional opportunities or components measured. Unknown true incident spectral law may differ, exactly intended.

**Scope**: finite fixed REAL power family at exact single-cross contact or wider, arbitrary legal finite masks within that span. One fixed known calibrated hard annulus, gain1/registration fixed. Nothing about arbitrary analytic/measurable/rational mask, negative shifted low-branch optical measurements, other pupil, equality for clear geometry, fixed q, covariance/statistics, hardware or numerical execution. Requires independent acceptance of both negative-pole/high-reference stencil and preserved endpoint support. Strict negative-power predecessor used smoothing; current equality proof above independently handles its lack of slack.
