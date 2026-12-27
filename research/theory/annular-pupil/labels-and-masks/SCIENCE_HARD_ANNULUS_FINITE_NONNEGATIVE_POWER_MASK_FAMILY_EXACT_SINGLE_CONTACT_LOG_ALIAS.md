<!-- Independent mathematical and physical scope reviews PASS. Exact stated model only; no finite-count statistical claim. New proof record. -->

# Exact single-cross-contact log alias for a finite family of nonnegative real-power same-kernel HIT masks

**New mathematical author candidate: independent hostile math and physical scope review required.** This extends the fixed positive-power endpoint-suppressed stencil to any FIXED finite set of distinct strictly positive shifts plus zero. It does not extend to negative shifts, arbitrary masks, infinitely many powers, a changing pupil, covariance or statistics. No execution.

## 1. Exact model/result and dependencies

Fix the known normalized hard-annulus pupil D_1−D_rho, 0<rho<1, unit true gain and zero displacement, calibrated nondegenerate positive reciprocal-cutoff bracket [L,S], fixed registered native square, broad arbitrary unknown unit positive joint probability on [L,S]×K with fixed compact spatial support K having interior. Let the finitely many shifts be B={0, beta_1,...,beta_r}, r≥1, all beta_i distinct and strictly positive. Each fixed known legal color-only conditional HIT mask is a real linear combination of s^b for b in B; if several exclusive masks used simultaneously their respective probabilities are nonnegative with sum≤1, remaining HIT residual and one true pooled MISS. Neither new incidence nor separate clipped component measured. Put ell=(1−rho)/2, u=(1+rho)/2. We will construct genuine distinct positive unit normalized compact pairs with exactly the same complete actual ordinary and ALL named b-weighted HIT fields, hence the same actual exclusive-category fields for any such masks, and nonzero difference in true incident scalar ∫log(s/s_ref)dP, at

    log(S/L)=log(u/ell),                                        (1)

and on wider bands by translation. B is finite and fixed; all constants depend on it. The broad unknown true spectral marginal may differ, as required for a pure spectral scalar counterexample. No atom at endpoints, spectral support enlargement or smoothing slack used.

Dependencies reviewed independently:
- Exact fixed positive-power single contact author optics_hard_annulus_fixed_positive_power_same_kernel_HIT_mask_exact_single_cross_contact_log_scalar_alias_tagged_cross_basis_clear_stencil_endpoint_half_integer_no_delta_20261224.md, with independent Response mathematical PASS (same stem _independent_response_math_audit_20261224.md); its half-integer endpoint distribution argument generalized below.
- Finite nonnegative real powers, strict one hull optics_fixed_hard_annulus_finite_nonnegative_real_power_combination_same_kernel_HIT_masks_actual_log_alias_strict_single_cross_hull_rational_basis_moment_rank_20261224.md and independent math PASS same stem _independent_math_audit_20261224.md. That donor used rational elimination and smoothing of compact distributions in STRICT slack; cannot infer endpoint equality. Its exact support-peeling moment rank rederived below in the new stencil normalization.

## 2. Actual transform equations and external prefactors

Use actual physical clipped clear P, true mixed C: normalized annular OTF H_rho(y)=[P(y)+rho² P(y/rho)−2C(y)]/(1−rho²). Clear P supported up to1, positive on [0,1), P(0)=1. True C constant rho² for y≤ell, positive to u, zero above u. For Re p>0 put H*(p)=∫y^(p−1)P(y)dy and C*(p)=∫y^(p−1)C(y)dy. Let a=ell², c=u², Q(v)=(v−a)(c−v), theta=rho². Literal actual recurrences are

    H*(p+2j)/H*(p)=[p/(p+2j)] r_j(p),
    r_j(p)=prod_(h=0)^(j−1)(p+2h+1)/(p+2h+4),   r_0=1,           (2)
    D(p)=∫_ell^u y^p(−C'(y))dy=(2/pi)∫_a^c v^(p/2−1)sqrt(Q(v))dv,
    D(p)=p C*(p) for Re p>0,
    (p+6)D(p+4)=(p+3)(a+c)D(p+2)−pacD(p).                        (3)

Indeed −C'(y)=4 sqrt((u²−y²)(y²−ell²))/(pi y) on (ell,u) and zero elsewhere, so D entire compact-log transform; (3) follows from derivative of v^(p/2)Q^(3/2), endpoint vanishing. (2) is literal actual clear derivative beta recursion, j=0 canceled. All actual Mellin identities below restored only for sufficiently right p. Define rational U_k,V_k by forward (3), initial pairs (1,0),(0,1), giving

    D(w+2k)=U_k(w)D(w)+V_k(w)D(w+2).

Their denominators have only shifted factors w+2h+6. Use low auxiliary gtilde(y)=4 sqrt((u²−y²)(ell²−y²))/(pi y) for 0<y<ell and primitive Ctilde(y)=∫_y^ell gtilde on that interval, zero above. It is strictly positive below ell and ~ (4u ell/pi)log(1/y) at zero. For Re p>0, Dtilde(p)=∫_0^ell y^p gtilde(y)dy=p Ctilde*(p) by IBP, and derivative of v^(p/2)(−Q)^(3/2) yields same recurrence with simultaneous Q-sign cancellation; lower boundary vanishes by Re p>0. For each beta>0 its Dtilde pair at beta has smaller mean y² than a, physical D pair larger. They form an invertible 2×2 pair matrix. Low branch solely rank device, never a physical source transform or observed field.

Seek finite functions F_j(p) which will become ∫s^(−p−2j) f_j(s)ds. To null actual fields for every b in B and three literal physical components, the rows are H*(p+b+2j), rho^(p+b+2j+2)H*(p+b+2j), C*(p+b+2j). Set

    W_j(p)=prod_(b in B)(p+b+2j),
    L_b(p,j)=prod_(c0 in B with c0 != b)(p+c0+2j) = W_j/(p+b+2j),

as polynomial identities, so no pole at cancellation. Use F_j=W_j A_j for a vector A_j to be formed. The two clear rows per b reduce, after factoring common (p+b)H*(p+b) and appropriate common rho^(p+b+2), to

    sum_j L_b(p,j) r_j(p+b) A_j=0,
    sum_j theta^j L_b(p,j) r_j(p+b) A_j=0.                        (4)

The corresponding cross row is sum_j L_b(p,j)D(p+b+2j) A_j=0. Enforce each positive b=beta through the two rational recurrence basis coefficient constraints, leaving a single untagged cross contraction b=0. This is a stronger algebraic construction, not additional physical observations.

## 3. Multirow Euler stencils and rank dimension

There are

    d = 2(r+1)+2r = 4r+2

rational stencil rows. For any set K_* of d+1 distinct nonnegative integer offsets k, at parameter w use:
- for every b in B, rows L_b(w,k) r_k(w+b) and theta^k L_b(w,k) r_k(w+b);
- for every beta in B\{0}, rows L_beta(w,k) U_k(w+beta) and L_beta(w,k) V_k(w+beta).

Every entry regular at w=0: all forward recurrence factors nonzero there and there are only nonnegative shifts, L factors polynomial. Clear their denominators by one real polynomial q_*(w) with q_*(0)=1, then take signed maximal d-row cofactors A_k^*(w), ordinary real polynomials, with the usual common cofactor sign. They annihilate every listed rational row identically (multiply through q_* where needed). Define for any real polynomial B_*(v), with Euler E_v=v d/dv,

    T^*_{p} B_* (v) = sum_(k in K_*) v^k A_k^*(p+2E_v) B_*(v)
                    = sum_j a^*_(B_*,j)(p) v^j.                (5)

Here star labels the chosen stencil, NOT an adjoint; formal transpose will be marked superscript tr below. For a monomial B_*=v^n, output j=n+k with w=p+2n. Then L_b(p,n+k)=L_b(w,k), r_(n+k)(p+b)=r_n(p+b)r_k(w+b), theta^(n+k)=theta^n theta^k. Each two clear constraint (4) holds by stencil rows. Each positive shift cross contraction is zero since D(w+beta+2k) expands in its two bases at w+beta, w+beta+2, and both relevant coefficient rows vanish; L factor has the exact same shift to w. Linearity in monomials proves all these identities for arbitrary polynomial input. There is no need for a coefficientwise constraint on the untagged cross row.

At w=0 for positive offsets k≥1 divide columns by W_k(0)>0. The clear row for b=0 gives r_k(0)/(2k)=H*(2k), since pH*(p)→1; for b=beta>0 it gives r_k(beta)/(beta+2k)=H*(2k+beta)/[beta H*(beta)]. Inner multiples theta^k. For each positive beta the two cross rows are U_k(beta)/(beta+2k), V_k(beta)/(beta+2k). Invertibly combine with actual D(beta),D(beta+2) and low Dtilde(beta),Dtilde(beta+2), to obtain C*(2k+beta),Ctilde*(2k+beta). These moment arguments and rank-only low arguments are strictly positive. Add ONE extra evaluation row

    R_extra(w,k)=L_0(w,k) D(w+2k).                               (6)

At zero after same division it is C*(2k). Thus the d+1 rows reduce to the following lists, up to nonzero row scalings / invertible pair combinations:

    H*(2k+b), theta^k H*(2k+b), C*(2k+b) for b in B,
    Ctilde*(2k+beta) for beta in B\{0}.                            (7)

Count 3(r+1)+r=4r+3=d+1. These sequences over positive integers k are independent. For completeness a relation says a finite signed measure y K(y)dy on [0,1] annihilates every polynomial in y², where

    K(y)=A(y)P(y)+I(y)P(y/rho)+X(y)C(y)+U(y)Ctilde(y).

A,I,X real combinations of powers in B and U real combinations of positive powers only; nonzero rho^b factors absorb by coefficients when converting inner Mellin integrals. The measure is finite by bounded nonnegative powers and auxiliary logarithmic growth. Polynomial density on [0,1] after y↦y² makes measure zero, so K=0 on open continuity intervals. On (u,1) outer clear alone positive, A=0 by distinct real-power independence on open interval (log coordinate exponentials). On (max(rho,ell),u) true C alone positive, X=0. If rho differs from ell, the gap between the remaining cutoffs isolates larger-support inner or auxiliary low, then the smaller. If rho=ell, remaining I(y)P(y/ell)+U(y)Ctilde(y)=0. If either sum zero, other forced zero. Otherwise as y→0 their finite-power ratio has asymptotic c0 y^delta, c0 !=0 for real delta (both unique lowest nonzero powers). It cannot equal −Ctilde/P ~−(4u ell/pi)log(1/y), since a power divided by log tends zero for delta≥0 and unbounded magnitude for delta<0. Therefore all coefficients vanish. Rank proof depends neither on distinct shifted bases as functions of p nor on extra observations.

Select two stencils:
- K0 consisting of offset0 plus d distinct POSITIVE offsets whose d-row evaluation matrix at0 full rank d. Existence because (7) independent implies its first d rows independent. Therefore A_0^(K0)(0) !=0 after fixed denominator normalization.
- K1 consisting of d+1 distinct POSITIVE offsets with full d+1 row rank (including extra row). Consequence: cofactor-vector contraction with (6) at zero nonzero. Existence by finite-dimensional column span of independent sequences. Since every offset positive, constant coefficient of (5) identically zero for K1 for every polynomial input.

Let D_max be max finite degree of all cofactor polynomials in these two stencils, and M=D_max+r. No explicit optimal degree/rank conditioning claimed.

## 4. Nonzero actual untagged cross pairing after endpoint suppression

For any stencil input B_*, define actual single untagged cross contraction

    S_B(p)=sum_j L_0(p,j) a^*_(B_*,j)(p) D(p+2j).               (8)

Set omega(v)=(2/pi)sqrt(Q(v))/v on [a,c] and zero outside. Via moments,

    S_B(0)=∫_a^c omega(v) (prod_(beta>0 in B)(beta+2E_v)) T^*_{0} B_*(v) dv.

This is an ordinary integral of a bounded polynomial against integrable weight. For K1 let E_op=(prod_(beta>0)(beta+2E_v)) T^(K1)_0, differential operator with real polynomial coefficients and order ≤M. Distributionally set V=E_op^tr omega_ext, supported [a,c]. Pairing V against polynomials means use a smooth cutoff equal1 on neighborhood of hull; by definition this pairing equals S_B(0). V nonzero because B_*=1 gives nonzero extra-row cofactor pairing from K1.

We must establish V is not a pure endpoint distribution before imposing large zeros on B_*. Locally at either endpoint take inward coordinate t. Since Q has simple roots and a>0, omega_ext=t_+^(1/2) h(t) with analytic h near0, zero outward. Expanding formal transpose gives V locally a finite sum

    Z(t)=sum_(j=0)^M d^j/dt^j [t_+^(1/2) h_j(t)]

for analytic h_j, orientation signs absorbed into h_j. Suppose interior restriction of Z zero. Take M+1 causal primitives locally, termwise:
    W(t)=sum_j I^(M+1−j)[t_+^(1/2) h_j(t)].
For n≥1, repeated integral from0 on t>0, zero on t<0, yields
    I^n[t_+^(1/2) h(t)]=t_+^(n+1/2) a_n(t),
with a_n analytic by integrating convergent h(tξ) series against integrable ξ^(1/2)(1−ξ)^(n−1)/(n−1)!. Distribution derivative of order n recovers the original locally integrable function; no arbitrary integration constants or deltas. Then W=t_+^(3/2) A(t) with analytic A and distribution derivative order M+1 equals Z. If Z=0 on positive interval, W there is polynomial of degree≤M. A nonzero analytic A has integer leading zero order, making t^(3/2)A have noninteger leading power incompatible with a nonzero ordinary polynomial. Thus A identically zero near0, W zero distribution, Z=0 near endpoint. If V vanished throughout interior, this argument at both endpoints plus compact support would force V=0 globally, contradiction. Hence V(v)=E_op^tr omega(v) nonzero ordinary analytic function in (a,c).

Choose the explicit integer endpoint order

    N = 3M+2.                                                   (9)

For B1=Q^N P1 with real polynomial P1, transfer all derivatives of E_op onto omega by ordinary IBP. At an endpoint, derivative order l of smooth polynomial coefficient times omega is O(t^(1/2−l)); derivative order j−1−l of B1 is O(t^(N−j+1+l)), for j≤M. Thus boundary terms vanish by N−j+3/2>0; final ordinary integrals converge by N+1/2−j>−1. Consequently exactly S_B1(0)=∫_a^c Q^N P1 V dv. Signed integrable density Q^N V not identically zero, so polynomial density on compact interval supplies some fixed real P1 with nonzero pairing. No computation or degree optimization.

Choose B0=Q^N in K0, B1 as just chosen in K1. Write a_(i,j)(p), S_i for these stencil coefficients and (8). At DC,
    a_(0,0)(0)= A_0^(K0)(0) Q(0)^N !=0,
since constant coefficient in (5) uses only offset0 and Euler eigenvalue0, and Q(0)=−ac !=0 (polynomial evaluation not physical admitted v=0). For all p a_(1,0)=0, and S_1(0)!=0. We used N only to regularize, not to force any particular principal coefficient nonvanishing.

## 5. Actual single-transform syzygy and log contrast

Set the final entire finite transforms

    F_j(p)= W_j(p) [a_(0,j)(p) S_1(p) − a_(1,j)(p) S_0(p)].      (10)

Both coefficient vectors separately annihilate all d rational stencil constraints, so (10) nulls every physical clear and positive-shift cross Mellin equation by (4),(5). Remaining untagged actual cross cancels by antisymmetry S_0 S_1−S_1 S_0. Only ONE unshifted physical D transform contraction occurs in each summand in (10); positive b bases were used only for rational annihilation, not source support. At j=0, a1=0 identically and W_0=p prod_(beta>0)(p+beta). Therefore

    F_0(0)=0,
    F_0'(0)= (prod_(beta>0)beta) A_0^(K0)(0) Q(0)^N S_1(0) !=0. (11)

No common primitive division, endpoint distributions or smoothing shift invoked. All coefficients and transforms real for p real.

## 6. Exact regularity budget on CLOSED single log hull

Each polynomial coefficient a_(i,j) has p-degree≤D_max. In (5) each cofactor polynomial substitution has differential order≤D_max in v, with polynomial coefficients; acting on input Q^N P can lose at most D_max zero order at each simple endpoint. Thus coefficient-wise in p the v-polynomials after (5) retain factor Q^(N−D_max). The untagged contraction L_0(p,j) corresponds to applying prod_(beta>0)(p+beta+2E_v) to (5), increasing both p-degree and differential order by at most r. Therefore all resulting polynomial-in-v coefficient factors divisible by Q^(N−M), with p-degree at most M. By actual (3) push forward to log variable z=−log y, v=e^(−2z), hull J=[−log u,−log ell]; physical density eta(z)=(4/pi)sqrt(Q(v)), zero outside. Each S_i is a finite sum of p^h multipliers, h≤M, times transforms of true ordinary densities eta(z) Q(e^(−2z))^(N−M) times a polynomial in e^(−2z). At both endpoints Q has simple zero in z as e^(−2z)>0 and derivative nonzero. Thus each zero-extended log density has inward local power N−M+1/2 = 2M+5/2, times smooth analytic factor. It is globally C^(2M+2), with vanishing derivatives through that order at endpoints. Multiplication by p^h corresponds to ordinary compact derivative (LT kernel exp(−pz), IBP sign +); through h≤M yields real compact C^(M+2) S_i inverse densities. External multiplier W_j a_(i,j) has p-degree at most (r+1)+D_max=M+1. At most that many further ordinary derivatives leave C¹ compact inverse densities of F_j on SAME closed J. No atom, delta derivative, convolution, widening or smooth slack. Input polynomial degree may large, but cannot affect this derivative order bound: only fixed cofactor degrees and fixed number r do.

At contact, translate by delta=log L+log u, placing J exactly on [log L,log S]; for larger bracket use same lower placement. Denote real inverse densities g_j after translation with transforms P_j(p)=exp(−p delta) F_j(p). A common translation factor preserves all row nulls and preserves derivative (11) because F0(0)=0. Set f_j(s)=s^(2j−1) g_j(log s), ordinary bounded continuous coefficients supported within admitted closed bracket, with zero endpoints for contact. The exact real Jacobian gives

    P_j(p)=∫_L^S s^(−p−2j) f_j(s)ds.

Thus ∫f0=0 and ∫log(s/s_ref) f0=−P0'(0)!=0.

## 7. Actual full-law physical lift and interpretation

For each b in B and each literal physical clipped component K_comp in {P(y),rho²P(y/rho),C(y)}, consider continuous real response R_b(r0)=∫s^b K_comp(r0 s) sum_j r0^(2j) f_j(s) ds with r0 physical Fourier radial frequency. It is bounded near0 and upper compact supported. Its actual Mellin integral at argument zeta is

    sum_j K_comp*(zeta+2j) P_j(zeta−b).

Choose Re zeta sufficiently right so p=zeta−b lies in regular domain, all Mellin integrals absolutely convergent and finite rational denominator factors nonzero, for all finitely many b. Restore actual multipliers (2)–(4), cross (3), and syzygy (10); expression zero. Compact positive spectral bracket, bounded finite coefficients and clipped kernels give Fubini and ordinary Fourier uniqueness along that log-radius vertical line, yielding R_b identically zero for every r0>0 and at0 by continuity. Thus true normalized hard annulus total and every named b-weighted pre-square Fourier difference vanish. No inactive native branch, auxiliary measured row or synthetic channel.

Choose smooth real nonnegative unit spatial bump chi compact inside int K, and smooth unit positive-reserve spatial baseline p0 strictly positive on supp chi. Put bounded real joint signed density

    V_source(s,x)=sum_j f_j(s)(−Delta_x)^j chi(x),

in the angular Fourier convention with multiplier |k|^(2j). Its true spectral marginal is f0 ds since derivatives of positive order integrate zero; mass zero, true log pairing nonzero. Actual Fourier source times pupil equals chi-hat times the above radial polynomial response. Therefore all named b-weighted physical detector fields identical for the signed difference; square integration preserves zero, as do all given legal finite power masks. For fixed number finite exclusive marks T_l, residual HIT O and common true MISS M, total ordinary and all T_l vanish for the difference; O=total−sum_l T_l and M=1−total also equal. Choose fixed continuous positive spectral unit baseline q0 over entire bracket, then sufficiently small fixed epsilon>0 gives genuine positive normalized joint densities q0 p0 ±epsilon V_source, common admitted spatial/spectral compact bounds. Endpoint density functions bounded and vanish, no spectral atom or widened support; true log scalar gap equals −2epsilon F0'(0) !=0. Number and magnitudes of powers fixed; no quantitative uniform amplitude or conditioning across menus. The r=0 constant-mask situation is already ordinary single-contact alias; no extra case needed for the present r≥1 theorem.

This is a finite NONNEGATIVE real-power class endpoint theorem, not arbitrary analytic/rational/measurable mask or negative-shift equality. The separate all-real strict-width theorem cannot imply negative-shift contact. All equalities concern exact full physical fields and scalar, not practical acquisition, finite true n or noise, covariance, real hardware, or arbitrary spectral prior. Independent mathematical and physical checks required before promotion.
