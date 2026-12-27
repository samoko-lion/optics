# Generic 4N−1 actual axial poses have the sharp fixed-point finite-N spectral W1 exponent

**Candidate deterministic corollary for review.** Fix exactly the model of the independently mathematically audited sharp bounded-line theorem: known normalized clear disk or one fixed known uniform hard annulus 0<ρ<1, known positive nondegenerate reciprocal cutoff bracket [L,S], known registered side-w square, fixed **known common spatial point** for all colors in both worlds, no chromatic shift, unit admitted gain, true spectral probability one. The fixed scan line is parallel to a square side, with fixed known transverse offset. The prior is all spectral probabilities with at most N atoms, including collisions/zero weights, not a separated-atom prior. Let J be any nonempty bounded open real interval of permitted axial-pose coordinates.

For every integer m≥4N−1, an open dense full-Lebesgue-measure subset of ordered m-tuples of distinct poses in J^m has, for that fixed tuple, a common finite constant C such that for every two admitted spectral probabilities ν,ν̃,
\[
 W_1(ν,ν̃)\le C\left(\max_{1\le i\le m}|J_ν(t_i)-J_{ν̃}(t_i)|\right)^{1/(2N-1)}.
\tag{1}
\]
Here J_ν(t) denotes the actual scalar square HIT mean at that pose (ordinary MISS its complement); there is no extra datum. The exponent is sharp for any such tuple by the held binomial positive-pair obstruction. The joint coordinate W1 is the same spectral cost at a fixed known point. This is not an exact minimum number of poses; no claim for an unknown common point, arbitrary identifying tuple, finite noisy/paid counts, practical conditioning, covariance, or hardware.

## 1. Mass-zero normalized confluent family

Use the author theorem
`SCIENCE_FIXED_KNOWN_POINT_FINITE_SPECTRAL_ATOMS_ACTUAL_BOUNDED_LINE_SHARP_W1_HOLDER_EXPONENT.md`
and its independent mathematical PASS
`SCIENCE_FIXED_KNOWN_POINT_FINITE_SPECTRAL_ATOMS_ACTUAL_BOUNDED_LINE_SHARP_W1_HOLDER_EXPONENT_MATH_REVIEW.md`.
The theorem proves that every finite nonzero spectral derivative jet functional applied to the actual monochromatic axial square mean K(s,t) is a nonzero analytic function of real t. Its proof retains the actual square factors and supports derivative distributions through spectral collisions, exploiting the near-zero Abel logarithm rather than cancelling sinc at remote zeros. K is holomorphic in complex spectral parameter s locally away from zero and entire in axial pose t by fixed normalized compact-frequency spatial scaling.

For r=2,...,2N, let the sorted multiset domain be
\[
 \mathcal D_r=\{(s_1,\ldots,s_r):L\le s_1\le\cdots\le s_r\le S\}.
\]
For a fixed complex contour Γ enclosing [L,S] with positive reserve inside the spectral holomorphy domain, use the divided-difference functionals
\[
 D_j^{\mathbf s}f=(2\pi i)^{-1}\oint_\Gamma
             \frac{f(z)}{\prod_{k=1}^j(z-s_k)}\,dz,\qquad 1\le j\le r.
\]
At repeated nodes these are finite derivative jet functionals; their triangular matrix on monomials through degree r−1 proves linear independence including exact coincidences. D_1[1]=1 and D_j[1]=0 for all j≥2. A signed finite-node contrast σ=ν−ν̃ has total mass zero, so its unique expansion in this functional basis, with its r distinct support nodes after merging/removing zero signed masses, has coefficient of D_1 exactly zero. The r=0 or r=1 contrast is necessarily zero and needs no normalization.

Consequently normalize all possible nonzero contrasts and their confluent extensions by considering the larger compact family
\[
 G_r(\mathbf s,a,t)=\sum_{j=2}^r a_jD_j^{\mathbf s}K(\cdot,t),
 \qquad \mathbf s\in\mathcal D_r,\quad
 (a_2,\ldots,a_r)\in\mathbb S^{r-2}\subset\mathbb R^{r-1}.
\tag{2}
\]
In particular r=2 has sphere S^0={−1,+1}, a zero-dimensional compact discrete manifold. The normalized sum defines a nonzero finite spectral derivative jet functional for *every* tuple in (2), so by the held independence G_r is nonzero as a function of t, even at exact multiset collisions. It is real-valued at real poses.

The contour formula supplies a jointly holomorphic extension in the complex node coordinates inside a common neighborhood of [L,S]^r and complex t: on any smaller compact the denominator stays away from zero on Γ, and the compact contour integral of the joint holomorphic integrand admits differentiation/locally uniform power series. In particular there is a common open real node neighborhood X_r⊃[L,S]^r, allowing also unsorted or slightly out-of-bracket coordinates. Restrict the linear coefficient dependence to analytic local charts of the real sphere. The resulting real-analytic parameter space locally has ambient dimension
\[
                 d_r=r+(r-2)=2r-2 .\tag{3}
\]
For r=2 use the two discrete coefficient charts with the same count 2. The sorted simplex-like multiset constraint and its collision faces can only reduce dimension; we use the full ambient chart dimension in (3). No differentiable inverse of a labeled atom chart or compactness of an off-diagonal state space is assumed.

## 2. Countable root incidence and the generic sample bound

Fix a sphere chart and an admissible pair (s,a) in (2). If G_r(s,a,t)=0 at a real pose t in J, there is a finite least positive integer k such that ∂_t^k G_r(s,a,t)≠0, because the genuine analytic axial function is not identically zero. All lower derivatives vanish at that root. Suppose all m sampled values vanish at a tuple (t_1,...,t_m)∈J^m; select these integers k_1,...,k_m. On the ambient open chart in X_r × sphere chart × J^m impose the m equations
\[
 H_i(\mathbf s,a,t_1,\ldots,t_m)
        =\partial_t^{k_i-1}G_r(\mathbf s,a,t_i)=0,\quad i=1,\ldots,m .
\]
At the bad incidence point their m×m Jacobian in pose-coordinate directions is diagonal with nonzero entries ∂_t^{k_i}G_r(s,a,t_i). The implicit-function theorem makes their zero locus, locally where these diagonal entries are nonzero, a smooth codimension-m manifold of dimension d_r. Each bad incidence is contained in one such manifold (not necessarily equal to it), for a countable choice of derivative-order tuple and a finite or countable sphere atlas. By second countability each regular manifold has a countable cover by local coordinate charts, further exhausted by compact pieces on which its smooth parameterization/composed pose projection is Lipschitz. The projection to the m-dimensional pose tuple space therefore has Lebesgue measure zero whenever m>d_r: each compact Lipschitz image of a bounded subset of R^{d_r} in R^m for d_r<m is null, as follows also by subdividing the parameter domain and summing small cube volumes. Countable unions preserve nullity. This proof does not demand a uniform bound on root orders or a proper projection of the off-equivalence incidence set.

Since max_{2≤r≤2N} d_r=4N−2, every m≥4N−1 is sufficient to make the bad pose tuples null simultaneously over all finitely many r. Coincident sampled coordinates are a finite union of null diagonals, so one may require distinct poses without changing the full-measure conclusion. The method is the standard real-analytic finite-experiment incidence idea. Classical precedent: E.D. Sontag, “For Differential Equations with r Parameters, 2r + 1 Experiments Are Enough for Identification,” J. Nonlinear Sci. 12 (2002), 553–583, DOI 10.1007/s00332-002-0506-0, §2 Theorem 2 and Lemma 2.1 (pp. 563–564; author-hosted published PDF https://sontaglab.org/FTPDIR/ident-experiments.pdf). The previous verified primary-source note is `SCIENCE_GENERIC_ANALYTIC_FINITE_EXACT_EVALUATIONS_CLASSICAL_LEMMA.md`. Here the dimension is that of an already normalized *single confluent contrast* family, not twice the dimension of a state parameter family; we use only the elementary scalar-root argument just proved, not a new general sampling principle.

## 3. Compactness upgrades generic exact nonvanishing to sharp stability

For a good fixed tuple p=(t_1,...,t_m), compactness of the true sorted multiset domain × unit sphere and continuity of (2) give
\[
 \gamma_{r,p}:=\min_{\mathbf s\in\mathcal D_r,\ a\in\mathbb S^{r-2}}
                \max_i|G_r(\mathbf s,a,t_i)|>0
              \quad(2\le r\le2N).
\tag{4}
\]
This is exactly the uniform confluent norm reserve needed in the earlier bounded-line proof, with actual sample max norm in place of line sup norm. No atom separation is introduced. Each γ_{r,p} is continuous in the pose tuple locally in J^m: on the compact parameter domain joint continuity gives uniform pose continuity on every compact small neighborhood of p. Thus the set where all γ_{r,p}>0, intersected with the open distinct-coordinate condition, is open. Since its complement is null in the open J^m, this good set is also dense. Compact normalized contrast, rather than merely continuum-state exact injectivity, is why the open assertion is valid here.

For any nonzero admitted contrast σ with r distinct support nodes expand σ=Σ_{j=2}^r b_jD_j. Normalize by ||b||₂. Equation (4) gives ||b||₂≤δ/γ_{r,p} for δ=max_i|∫K(s,t_i)dσ(s)|. Uniform bounds of D_j on monomials through degree 2N−1 give all those moment differences bounded by C_pδ. Apply precisely the elementary smoothing/Newton interpolation inequality from the held theorem: for r nodes and mass-one positive pair with maximum moment difference ε through degree r−1, 1-Lipschitz test mollification at scale h, Newton interpolation on its distinct nodes, and the monomial coefficient bound O(h^{-(r−2)}) give W1≤C(h+εh^{-(r−2)}). Choosing h=ε^{1/(r−1)} at small ε and using the fixed bracket diameter otherwise yields W1≤C ε^{1/(r−1)}. Since r≤2N and actual probability max discrepancy≤1, (1) follows after fixed finite constant changes. The zero contrast and N=1 cases are covered: for N=1 the above generic sufficient count is m≥3 and exponent is 1, not a claim of a three-pose minimum.

The independent ceiling donor `SCIENCE_FINITE_SPECTRAL_ATOMS_COMMON_POINT_WASSERSTEIN1_HOLDER_EXPONENT_CEILING.md` gives positive normalized N-atom binomial pairs on shrinking 2N distinct nodes with precisely W1=h and actual finite-pose discrepancy ≤C h^{2N−1}. This ceiling holds for every fixed such tuple; together with (1) it proves the sharp uniform exponent for the stated generic tuples. It does not give an exponent for lesser sample counts, every exact-identifying finite tuple, or the unknown common point class. The finite constants can be ill-conditioned, and no evaluated sample placement or dose is supplied. No execution.
