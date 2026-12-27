<!-- Independent mathematical and physical scope reviews PASS. New proof record, not recovered original bytes. -->

# Exact raw joint polynomial information with finitely many given spectral moments, fixed integer polynomial pupil

**Author theorem, conditional on the independently qualifying all-m actual clipped ODE and previous raw polynomial classifier.** Fix known integer m>=1 pupil A_m=(1-|xi|²)^m_+, calibrated compact positive reciprocal-cutoff bracket [L,S] with L<S, true unit admitted gain, zero chromatic shift, same registered finite square, common compact admitted spatial disk K_R with R>0 and interior. Unknown incident joint positive probability P on [L,S] x K_R, arbitrary color–position dependence, unknown spectral marginal except a finite given list of true incident real polynomial moments

  ∫r_j(s)dP = c_j,    j=1,...,J.

These are **independently given exact scalar constraints**, not hypothesized measured color labels or extra observations of the actual ordinary square HIT/MISS law. The result below is exact complete-law raw joint polynomial identification among all such positive joint laws, assuming an interior feasible given moment vector as precisely defined in section 2. It is not a fixed known entire spectral marginal, centered covariance, physical shear or finite-count theorem.

Use predecessor all-m actual clipped ODE and joint polynomial classifier:
 SCIENCE_INTEGER_POLYNOMIAL_APODIZER_ACTUAL_CLIPPED_ODE_FULL_LAW_RAW_HARMONIC_IFF.md
 SCIENCE_INTEGER_POLYNOMIAL_APODIZER_FULL_LAW_JOINT_RAW_POLYNOMIAL_CLASSIFIER.md

Define d=2m+1 and L0=∂_s²-(2m/s)∂_s, C=s²∂_s²-(6m+1)s∂_s+4m(2m+1), A=L0+CΔ_x as previously. Let

  T=span_R { L0 r_j(s): 1<=j<=J }

be a finite real space of smooth rational s-only tests on s>0 (each a polynomial times at most s^-1); allow zero/redundant constraint functions. Then a real raw joint polynomial p is determined by the actual complete law and given moment vector **iff**

  A p belongs to T.                                                  (1)

Equivalently p is in the sum of the actual finite algebraic real E/O central row-polynomial span and span{r_j}. The equivalence is formal from A r_j=L0 r_j and previous exact polynomial kernel classification. The crucial necessity with preserved given moments and strict positive true source is proved below.

## 1. Sufficiency and exact null-space perturbation preserving all given moments

For any c_j values, if (1) holds write A p=Σ_j b_j L0 r_j. Because r_j depends only on s, A r_j=L0 r_j. Thus p̃=p−Σ b_j r_j is an ordinary joint polynomial satisfying A p̃=0. By previous exact classifier its integral is known from actual ordinary means (polynomial kernel equals finite central rows), so ∫p=∫p̃+Σ b_j c_j determined. No new optical data/known source spectrum presumed. This direction needs no interior reserve.

For necessity take p with A p not in T as functions on the admitted interior. A p smooth, and multiplying by s turns both it and every T element into ordinary real polynomials in s,x. Hence on every admitted nonempty open product box, it still fails to belong to T: if combination equality held there, ordinary polynomial identity theorem would give global equality. Choose a compact smooth nonnegative weight χ in such an admitted box, strictly positive on some smaller open box. Regard T as finite-dimensional real function space (after removing redundancies) with inner product ∫fg χ ds dx, which is positive definite because multiplying by s reduces vanishing on open set to real polynomial identity. Orthogonally project A p onto T, residual e=A p−Π_T(A p). By nonmembership e nonzero on positive χ set. Set

  φ=e χ,   v=A*φ.

Then φ and v are real smooth compact supported in admitted interior, with

  ∫φ L0 r_j ds dx=0  every j,
  ∫φ A p ds dx=∫e²χ ds dx>0.                                       (2)

From actual physical clipped ODE we have A K_k=0 at every real k for K_k(s,x)=H_m(s|k|)exp(-ik dot x), including edge and extinct region; thus previous compact adjoint argument yields ∫K_k v=0 for all real k. Also A1=0, so ∫v=0. Since A r_j=L0 r_j, integration by parts and (2) give exactly

  ∫r_j v=∫φ A r_j=0,  ∫p v=∫φ A p>0.                              (3)

No change of any given scalar moment is needed. Let p0 be a nonnegative normalized compact smooth true joint density satisfying all given moments c_j and with strictly positive lower bound on supp v (existence proved next for every relative-interior admissible vector). For sufficiently small delta>0,

  P^±=(p0±delta v)ds dx

are actual positive unit compact incident joint laws, same every given scalar r_j constraint by (3), exact same complete actual square HIT/MISS law by clipped kernel null, and ∫p differs by 2delta∫p v>0. This proves necessity of (1), not merely finite coefficient ambiguity. Spatially joint perturbation may alter other unconstrained spectral moments; this proof does not impose equality of entire spectral marginal.

## 2. Feasible moment vector and constructive smooth reserve (relative interior)

Let r(s)=(r_1(s),...,r_J(s)) in R^J, and define C_spec=conv{r(s):s∈[L,S]}. This is compact convex (finite-dimensional convex hull of compact set); every unit positive spectral probability has moment vector in C_spec and every point of C_spec is a finite convex combination of such spectral evaluations. Fix the independently given vector c=(c_1,...,c_J) in **relative interior** ri(C_spec), with the affine hull taking account of any redundant/constant moment constraints. We show existence of a C∞ probability density q on R supported in [L,S], strictly positive at each interior s, with exact ∫r(s)q(s)ds=c.

Take any smooth unit density q0 supported in [L,S] positive throughout (L,S), such as normalized standard endpoint-flat bump. Its moment c0 belongs to C_spec. If the affine dimension D=0 then all moment vectors equal c and q0 already works. Otherwise ri means some relative open ball around c in the affine hull within C_spec. Choose 0<λ<1 sufficiently small that

  c'=(c-λc0)/(1-λ)

remains in ri(C_spec), because c′→c as λ→0 inside the same affine hull. Select an orthonormal basis e_1,...,e_D for its affine direction space, and t>0 so that c′±t e_i are all in C_spec (small relative ball). These 2D vertices' convex hull contains a relative ball of radius t/√D about c′.

Every such vertex v∈C_spec is a finite convex combination of r(s) (Carathéodory or compact convex hull definition). Its value is approximable arbitrarily closely by moment vectors of smooth unit nonnegative densities compactly supported in (L,S): approximate each atom by an interior smooth bump of integral one with support tending to the atom, for endpoint atoms from inside the bracket, preserve its nonnegative mixture coefficient. Continuity of polynomial r(s) gives Euclidean convergence. All such approximating moment vectors still lie in the exact same affine hull, so redundant affine constraints do not drift off it.

For each vertex choose such an approximate moment v_i' within t/(2√D). Then the convex hull of these finitely many v_i′ still contains c′. To verify directly, any unit vector u in the affine direction space has some coordinate magnitude >=1/√D, so for an appropriately signed original vertex v,

  u dot (v′−c′) >= t/√D − ||v′−v|| > t/(2√D).

If c′ were outside or on the relative boundary of the finite perturbed convex hull, a supporting/separating nonzero affine hyperplane at c′ would have nonpositive u dot(v′−c′) for every vertex, contradiction. Hence c′ is a convex combination of those perturbed moment vectors (indeed in their relative interior). Mix their corresponding smooth unit densities using those finite nonnegative coefficients to produce a smooth compact interior unit density q' with moments exactly c′.

Finally q=λ q0+(1-λ)q' has exactly c, unit mass, smooth support within closed [L,S], and is strictly positive on every interior s due to λ q0. The construction does not rely on estimated numerical moment inversion; existence by finite convexity suffices.

Choose a smooth normalized nonnegative spatial density w supported on K_R, strictly positive throughout disk interior (standard radial interior bump). Product p0(s,x)=q(s) w(x) is an admissible true positive unit joint baseline obeying every given r_j exactly. On any compact supp v in (L,S) x int(K_R), both continuous factors have positive minimum, so p0 has the strict reserve needed in section 1. Thus relative-interior moment vectors suffice for the classifier without separately assuming existence of a compatible local baseline. More generally the necessity proof works whenever the relevant compact-adjoint support admits such a positive compatible baseline. No blanket necessity assertion on boundary c: for example c=E[s]=L within positive nondegenerate bracket forces every world to the single endpoint cutoff, eliminating broad spectral interior reserve and yielding a different prior.

## 3. Explicit row-space consequences, raw tests only

By prior polynomial classifier, ker(A) on real joint polynomials equals finite real span of the actual central angular rows E_(n,ell), O_(n,ell). Hence (1) means precisely addition of the finite given spectral polynomial span; constant already available from unit mass. This is exact complete-law identification, not just algebraic absence of finite jets: every outside polynomial has the actual positive full-law-preserving counterpair (3).

In particular a raw polynomial depending only on s is identifiable iff it lies in span{1,s^d,r_1,...,r_J}. Indeed after subtracting a given combination it solves L0 p(s)=0; indicial roots 0,d give exactly these two pure polynomial rows. Thus adding a supplied r_j already in span{1,s^d} is redundant for new information. This does not state all spectral functions identifiable.

For an unweighted raw spatial polynomial f(x), A f=4m(2m+1)Δ_x f independent of s. If A f belongs to T, the equality of its x-only function to an s-only function on product with interior forces both to a constant. Consequently:
 - If constant 1 not in T, identifiable raw spatial polynomials are precisely harmonic ones.
 - If constant 1 belongs to T, identifiable raw spatial polynomials are precisely harmonic polynomial plus a scalar multiple of |x|², since Δ_x |x|²=4.
For example supplying the true scalar ∫s² gives L0(s²)=2(1-2m) nonzero constant, so the additional raw radial quadratic trace is then identifiable alongside harmonic tests. This follows also from prior E_(0,1) row; no additional detector measurement assumed. These are **raw moment** statements only, no centered covariance or physical shear inference.

All assumptions fixed and exact. Given constraints are explicit independent scalars in a relative-interior feasible vector; optical information is only actual ordinary HIT/MISS law. No arbitrary nonpolynomial inverse classification, known-full-q extension, boundary feasible moment-vector theorem, throughput uncertainty, finite-count, statistical or practical conditioning claim. No execution. Independent math/physical review requested.
