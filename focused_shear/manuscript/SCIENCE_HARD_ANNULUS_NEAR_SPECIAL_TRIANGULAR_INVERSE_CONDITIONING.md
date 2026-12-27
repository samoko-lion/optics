**Archive status 2026-12-24: independent mathematical and physical-scope reviews PASS within the stated model.** Original historical candidate language below is retained with this updated review status. No physical validation, priority certification, or execution follows.

# Hard-annular signed gap rows near the special obstruction: explicit triangular-minor inverse and certified row-error propagation

**Short algebraic/conditioning candidate for independent review.** Use the actual hard-annular mixed-cross gap rows and the distinct-outer-cluster triangular sufficient rank certificate. With known non-special rho we bound one explicit row inverse, including near rho=1/sqrt(2), and show the sharp amplification of that chosen two-row representation in the concrete degeneracy example with genuine fixed protected gap positions. This is conditioning of the recovered signed gap **rows**, not full optical-law sensitivity or a minimax lower. No unknown-rho calibration inference, moving-geometry optical stability, new rate or implementation. No execution.

## 1. Fixed signed-cluster minor and potential small diagonal

Use the notation of SCIENCE_HARD_ANNULUS_SIGNED_CLUSTER_TRIANGULAR_RANK_SPECIAL_DEGENERACY.md. This is the actual fixed known normalized hard-annular pupil and gap-row extraction theorem, with all true edge intervals clustered (outer, inner, cross upper and zero-increment cross lower). Put z=rho², Z=1−z. The unnormalized signed increment matrix A has columns

A_{:,i}=e_(o_i)−2z e_(x_i)+z e_(p_i),

where row indices are the descending-radius clusters containing outer, cross-upper and inner transition intervals. Their physical threshold ordering forces o_i≤x_i≤p_i. Let L_c be the unit lower-triangular cumulative sum matrix, so the actual normalized gap-row source-moment matrix is R=L_c A/Z. Include all actual below-cluster gaps and central last gap. Lower-cross transition clusters carry zero increment but can merge others, and are thus not deleted from physical cluster construction.

Suppose all outer rows o_i are distinct, sorted increasing along with the group columns. Select these K rows of A to form the square minor T. It is lower triangular. Its diagonal entries t_i are

1                 if x_i>o_i,
1−2z              if x_i=o_i<p_i,
1−z               if o_i=x_i=p_i.

All off-diagonal entries have absolute value at most 2 for 0<z<1: no distinct-column outer contribution appears off diagonal of this chosen minor, and any remaining signed cross/inner contributions are −2z, z or their combined −z (zeros otherwise). A fixed cluster pattern therefore gives fixed off-diagonal support along a known rho bracket away from the endpoints, except irrelevant zero slots; this is algebraic, not a bound on optical response derivatives as rho changes.

For known z≠1/2, put

delta=|1−2z|∈(0,1],
c=1−z_max>0

where z≤z_max<1 is a fixed chosen known compact upper bound around the regime in question (for a single given z use c=1−z). Call an index weak if its diagonal is 1−2z, i.e. outer and cross-upper share a cluster but inner belongs later. All other diagonals have absolute value at least c. The special obstruction is meaningful even if z is known exactly; the chosen row weights may become small due to signed arithmetic cancellation.

## 2. Explicit inverse bound by finite directed paths

Write T=D+N, D diagonal, N strictly lower triangular. Then

T^-1 = (I+D^-1 N)^-1 D^-1
      = Σ_(k=0)^(K−1) (−D^-1 N)^k D^-1.                     (1)

The series is finite by exact nilpotence. For an entry in row i and column j, expansion (1) is a sum over strictly increasing directed paths of indices

j=i_0<i_1<...<i_k=i

with N_(i_t,i_(t−1)) nonzero for each edge, including singleton paths for diagonal entries. The magnitude of a path term is at most the absolute product of its k off-diagonal edge entries divided by the product of its k+1 visited diagonal entries. All visited vertices are distinct. Let p be the maximum number of weak diagonal vertices visited by any such nonzero path (p=0 if no weak vertex). For a fixed pattern p≤number of weak diagonals≤K.

Since off-diagonal |N|≤2 and stable |t_i|≥c, every path term satisfies

|term|≤2^k c^(−k−1) delta^(−p).

Indeed if a path visits q≤p weak vertices, its denominator is at least c^(k+1−q) delta^q; expanding the bound with all c factors and exponent p is conservative since 0<c≤1,0<delta≤1. For a given ending row i, the number of possible increasing paths of length k over all starting columns is at most binomial(i−1,k) (choose its previous k vertices; missing edges only remove paths). Summing their absolute contributions yields the explicit row-sum norm upper

||T^-1||_infty ≤ c^-1 (1+2/c)^(K−1) delta^(−p).              (2)

This inequality needs no favorable cancellation and handles all signs of known z−1/2. If weak vertices cannot occur together on a directed path, the singular factor exponent is one regardless of how many isolated weak diagonals; the coarser exponent number-of-weak applies always. If none are weak then p=0 and there is no delta cost in this selected inverse bound. At exact delta=0 the formula does not apply if a weak diagonal is present. A singular chosen minor does not settle full row rank or full-law identifiability.

## 3. Certified raw row-error propagation, with no optical noise claim

Let y be the vector of true recovered normalized **gap-weighted raw source moment** rows for any one fixed directional moment (or a scalar part of a tensor), and x the vector of unknown true group raw moments in the same units. Then y=R x=L_c A x/Z. To recover an estimate x from certified estimates hat y of all gap rows, difference successive cumulative rows (first against known all-extinct zero), multiply by Z, select the distinct outer rows, and invert T. This is deterministic linear extraction; selection has infinity norm one and ||L_c^-1||_infty≤2. Thus

||hat x−x||_infty ≤2 Z ||T^-1||_infty ||hat y−y||_infty.     (3)

If only coordinatewise unconditional RMS bounds σ on the actual gap-row estimates are certified, the same bound for maximum coordinatewise RMS of group moments follows by triangle/Minkowski, with no assumption of independence (the actual row scores share the same observed incidents). Equation (2) makes the possible inverse amplification explicit in known delta. Tensor polarization is a fixed factor; true selected covariance also needs each group's known prewindow normalization and ordinary centering. For raw unnormalized source rows, division by m_i is a separate condition factor; when using normalized-under-total-m rows, divide by m_i/m as in the existing actual score proof. We do not hide that factor in the optical rank algebra.

This is error propagation for **given certified gap-row estimates**, not a proof that their optical analytic continuation errors are uniform as rho or actual gap positions move. At a known fixed rho and fixed guard geometry the independently reviewed mixed complex-lip score theorem provides such row error estimates; its own optical constants apply in that experiment. Equation (3) tells how any such legitimate row error bound is amplified by this chosen inverse. No lower on the risk of other optical estimators follows. If a rank-deficient or near-rank-deficient representation is chosen, other branch information may allow different row weights and different conditioning.

## 4. Concrete near-special example with genuinely fixed protected gap positions

Use the same two known windows [1,6/5] and [3/2,15/8] within a fixed admitted band [1,2], as in the exact rank-degeneracy example. The special obstruction is rho_*=1/sqrt(2). For known rho in the fixed rational bracket

                            707/1000 ≤rho≤708/1000,

the previous strict cluster overlap/separation inequalities remain valid (in particular 2/3<rho<5/7). The special value lies strictly inside this bracket by squaring. The actual cluster order is:
C_1 = outer 1 + cross-upper 1;
C_2 = inner 1 + outer 2 + cross-upper 2 + inner 2;
C_3 = cross-lower 1;
C_4 = cross-lower 2.

All inequalities are strict across the bracket (outer-1 and cross-upper-1 overlap because u>5/6, their lower bound 5u/6>rho since rho<5/7; inner-1 and group-2 three terms overlap by the same r>2/3/r<4/5 and u>4/5 checks as the held rank example; lower-cross intervals are separate below). In particular the gap between C_1 and C_2 is (rho,5 u/6). A common genuinely fixed subinterval is

                            (709/1000,710/1000),

since max rho=708/1000 and min 5u/6=5(1+707/1000)/12=569/800>710/1000. The lowest lower-cross edge is (8/15)ell=4(1−rho)/15, so e.g. the fixed central signed interval with positive magnitudes in (1/100,1/50) lies strictly below every edge throughout this bracket. Choose aperture-protected subintervals there as usual. These inequalities establish **fixed real status guards** for the algebraic example, not a proof of uniform noisy optical analytic-continuation constants across changing pupil radius.

For each known rho in this bracket the unnormalized increment rows of C_1,C_2 are exactly

(1−2z,0),      (z,1−z),

and the last lower-edge rows are zero increments. Thus the two recovered **normalized gap rows** (the fixed first noncentral gap and the fixed central gap) for true raw group moment vector (x_1,x_2) are

y_1=[(1−2z)/Z] x_1,       y_c=x_1+x_2.

For known rho≠rho_* their exact chosen-row inverse is

x_1=Z y_1/(1−2z),      x_2=y_c−Z y_1/(1−2z).

So certified gap row errors satisfy |δx_1|≤(Z/delta)|δy_1| and |δx_2|≤|δy_c|+(Z/delta)|δy_1|. The induced infinity norm of the two-row inverse is exactly 1+Z/delta. Near the special obstruction its displayed amplification diverges like 1/|1−2rho²|. This is both upper and exact algebraic norm for this chosen representation (take signs of gap-row perturbations to attain its row sum), not an attained physical-statistical noise scenario or information-theoretic lower. At exact rho_*, y_1 is the zero source row, leaving only the central sum; the arithmetic-gap source row method has rank one, as previously established.

An actual normalized hard-annular field in that noncentral gap is not necessarily zero when y_1 is zero: the recovered source row is produced only after exact analytic lip/signed averaging and cancellation of the optical terms. Other data features, including nonaveraged continuations and actual log-weighted constraints, may recover the missing moments. No claim of full-law nonidentifiability, generic instability of this physical pupil, or full minimax sensitivity follows from this fixed chosen-row inverse.

## 5. Scope and review request

This derives only algebraic conditioning and robust propagation of certified raw source-row errors at a known pupil, under the actual signed gap-row theorem, fixed finite clusters, true strict guard geometry and distinct outer rows. The example has a common fixed positive real guard neighborhood near the special obstruction; we did not evaluate optical kernels or prove moving-geometry noisy stability. Unknown rho/uncertain branch membership, robust optical model mismatch, vanishing true collar widths, arbitrary K growth, full-law minimax lower, necessity of row rank, hardware/practical dose or new quantitative rate are outside scope. Independent review requested for finite path inverse, physical fixed gap example and correct interpretation of algebraic amplification. No data, simulation or execution.
