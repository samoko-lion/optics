# Generic finite exact pose samples separate every source with at most N joint spectral-spatial atoms

**Exact deterministic finite-parameter result, with collisions and zero weights allowed.** In the held calibrated ordinary normalized clear disk or fixed hard annulus, unknown-spectrum singular-world full-law uniqueness implies that, on the compact class of positive joint laws with at most N atoms in the known (s,x) product, almost every sufficiently large finite tuple of actual real pose means separates all distinct source laws. A sufficient number is m=8N−1 for two-dimensional registered poses and scalar HIT mean. Proof uses only joint real analyticity of the actual square capture in parameters/poses and a countable local implicit-function incidence argument. It does not assume a uniform finite vanishing-order bound, a global germ-Noetherian step, minimum atom separation, known positions or distinct parameterization. True MISS redundant. No optimized necessary sample count, explicit pose choice, noisy inverse/rate, finite-photon or experiment.

## 1. Model and finite atomic parameterization

Same known unit-normalized unobscured clear Airy disk or any fixed known real hard annulus 0<rho<1, calibrated reciprocal outer cutoff s∈[L,S]⊂(0,∞), fixed registered finite square aperture W, unit admitted gain, zero chromatic shift, compact disk K_R with R finite positive, true one ordinary HIT or pooled MISS per incident. Source is any unknown positive joint probability P on that compact product (unknown spectral marginal). Actual observation at real pose p is scalar HIT mean
    Y_P(p)=∫ K(s,p−x)dP(s,x)
and MISS 1−Y_P(p). No separate observed spectrum/complex frequency field. Fix an arbitrary nonempty open real 2D allowed pose patch D (one can restrict to a smaller bounded open square there).

Restrict true class to at most N **joint** spectral-spatial atoms, N fixed positive integer:
    P_theta=Σ_{j=1}^N w_j δ_{(s_j,x_j)},  w_j≥0, Σw_j=1,
    s_j∈[L,S], x_j∈K_R.
States with fewer atoms padded by zero weights; repeated s or x separately, coincident full joint atoms and permutations allowed. Parametrize by theta=(s_j,x_{j,1},x_{j,2} for j=1..N; w_1,...,w_{N−1}) in R^d with
    d=3N+N−1=4N−1,
and w_N=1−Σ_{j<N}w_j. This compact parameter set Theta includes all permitted collisions/simplex boundary. The parameterization map may be many-to-one; the theorem separates DISTINCT MEASURES, not distinct padded tuples representing the same law.

Each such positive joint law has singular integrated spatial marginal supported on finitely many spatial locations. The independently dual-PASS unknown-spectrum theorem [unknown-spectrum joint identification theorem](../../annular-pupil/restricted-source-classes/SCIENCE_KNOWN_CLEAR_AND_ANNULAR_PUPIL_UNKNOWN_SPECTRUM_SINGULAR_WORLD_JOINT_IDENTIFICATION.md) says it is identified against every broad positive compact competitor by complete actual real-pose means on any nonempty open patch. Therefore for any theta,theta′∈Theta with P_theta≠P_theta′, the difference Y_theta(p)−Y_theta′(p) is not identically zero on any nonempty open subset of D. This uses actual continuum source uniqueness, not known component labels or a priori parameter injectivity.

## 2. Genuine real-analytic dependence of the square capture

The actual normalized monochromatic pre-square PSF has scaling pi_s(y)=s^−2 pi_1(y/s) on real positive s, from the actual scaled OTF H_rho(s|k|). The normalized pi_1 is entire in spatial complex vector y via its inverse Fourier integral on the fixed bounded optical support; uniform on compact complex y from bounded integrable compact OTF. Thus
    K(s,p−x)=∫_W s^−2 pi_1((p+u−x)/s) du                         (1)
is jointly holomorphic in complex p,x and s≠0 locally, by fixed finite aperture integration and uniform compact-local bounds; on real s>0 exactly the actual physical point-to-square capture. This analyticity in the spatial capture parameters does NOT assert analyticity of the clipped native OTF in s at moving Fourier cutoffs. No new complex observations; only regularity of the known actual real mean function.

Accordingly the map
    Y(theta,p)=Σ w_j K(s_j,p−x_j)
has a genuine joint real-analytic extension to an open parameter/pose domain with all s_j>0, arbitrary real x_j,p and unconstrained real weight coordinates (define w_N affinely). Outside actual Theta this is only a mathematical extension, not extra admitted source states. It provides derivatives on neighborhood of every allowed boundary/collision tuple. In particular
    h(theta,theta′,p)=Y(theta,p)−Y(theta′,p)
is jointly real analytic, and every pose partial derivative is C^1 jointly there.

## 3. Countable incidence argument without uniform vanishing-order or analytic Noetherian assumption

Take any integer m>2d. Consider the set of bad sample configurations p=(p_1,...,p_m)∈D^m for which there exist theta,theta′∈Theta representing **distinct** measures but satisfying
    h(theta,theta′,p_j)=0,  j=1,...,m.                          (2)
We show it has 2m-dimensional Lebesgue outer measure zero.

For each such incidence point and each j, h(theta,theta′,·) is a nonzero real-analytic function that cannot vanish on any open neighborhood within D (by actual continuum uniqueness). At p_j where its value is zero, not all of its pose derivatives can vanish: otherwise its real-analytic Taylor series zero locally would give equality on an open pose patch and hence same measure. Let k_j≥1 be the least derivative order with some nonzero derivative ∂^β h at p_j, |β|=k_j. Choose a coordinate i_j∈{1,2} with β_{i_j}>0 and set α_j=β−e_{i_j}, of order k_j−1. Then
    ∂_p^{α_j}h(theta,theta′,p_j)=0,
    ∂_{p_{j,i_j}} ∂_p^{α_j}h(theta,theta′,p_j) ≠0.              (3)
First equality follows by minimal order, second from chosen nonzero derivative. No uniform bound on k_j across pairs (especially near collisions) required.

For each fixed tuple of choices (α_j,i_j)_{j=1}^m, define in the open analytic extension of parameter pairs and D^m the m equations
    G_j(theta,theta′,p_1,...,p_m)
      =∂_p^{α_j}h(theta,theta′,p_j)=0,
and retain the open condition ∂_{p_{j,i_j}} G_j≠0 for each j. At every point of this set, the m×m Jacobian with respect to the selected distinct coordinates (p_{1,i_1},...,p_{m,i_m}) is diagonal with these nonzero entries, since G_j depends on pose p_j but not other samples. The implicit-function theorem therefore makes this set locally a C^1 (indeed analytic) graph manifold of dimension
    (2d+2m)−m = 2d+m
in the full pair-and-samples ambient Euclidean space. This does not need Theta smooth: set defined in open extended coordinates, original allowed incidence subset of it. Coincident pose values still distinct coordinate variables before the diagonal Jacobian; no hidden disjoint pose assumption.

Each such derivative-level set is second countable and covered by countably many local C^1 charts. Its projection onto sample coordinates in R^(2m) is locally a C^1 image of dimension 2d+m<2m, hence has Lebesgue measure zero. For explicit elementary justification, restrict each chart to countably many compact coordinate subregions with bounded derivative (local Lipschitz); subdivide a bounded region in k=2d+m variables into small boxes of side epsilon, its Lipschitz image covered by O(epsilon^-k) boxes of volume O(epsilon^(2m)), total tends zero because k<2m. Countable subregions/charts preserve nullity. Linear projection preserves the local Lipschitz bound; no global compactness of this manifold or definability theorem needed.

The choices of multiindices and i_j constitute a countable set. Every incidence point (2) with unequal actual P is in one of these derivative-level manifolds by (3). Consequently all bad sample tuples are contained in a countable union of projected null sets, hence have Lebesgue outer measure zero. Parameter pairs that are distinct tuples but yield the same actual P may have identically zero h (e.g. permutation, zero weight, joint collision); they are intentionally excluded from bad set and need not satisfy (3). No assumption of avoiding their neighborhood or uniformly controlling orders near them.

Thus almost every tuple of m poses in D^m gives an injective map from the **actual measure class** to its vector of exact HIT means. Distinct poses can also be required, as repeated-pose diagonals are null. With d=4N−1,
    m≥2d+1=8N−1                                               (4)
is an explicit sufficient generic sample count. The same tuple separates all allowed theta simultaneously, not just measure-a.e. sources; this follows from projecting the full unequal-pair incidence, rather than a separate probabilistic statement per pair. This proof is a finite-dimensional exact-mean existence theorem, not a proposed random finite-photon design; no numerical pose locations selected.

## 4. Distinct prior and limits

The previously accepted finite fixed pose-list insufficiency [infinite lattice vs finite means](SCIENCE_KNOWN_PUPIL_UNKNOWN_SPECTRUM_INFINITE_NYQUIST_LATTICE_VS_FINITE_MEANS.md) for arbitrary unknown spectrum at even one known fixed spatial atom used distinct smooth positive *continuous spectral* densities and hence infinitely many joint spectral-spatial atoms. It does not contradict (4) for a fixed finite number of joint atoms (bounding only the number of spatial locations while allowing arbitrary continuous spectral profiles would NOT give finite dimensionality or this conclusion).

A single actual HIT mean per pose suffices for this exact separation, MISS complements it under unit incidence probability. No claim that number 8N−1 optimal, that fewer cannot suffice, that any deterministic chosen tuple succeeds, that sample tuples near bad ones have controlled stability, or that the broad diffuse comparator is excluded by these finite data (continuum singular uniqueness against broad used only to ensure nonzero pair analytic function within this fixed finite joint class). Unknown calibration, chromatic efficiency/phase not included. No finite-dose/statistical estimation, measurement hardware, simulation or numerical execution. Independent mathematical and physical-scope review requested.

## Prior positioning and independent argument cross-check

Public Truth independently checked the primary Sontag generic analytic experiment separation theorem (Theorem 2, DOI 10.1007/s00332-002-0506-0) establishing the classical generic 2d+1 parameter/experiment scale. The generic analytic finite-sample principle is therefore NOT a novelty claim here. The present independent countable implicit-function proof specializes that type of principle to the actual calibrated square optical probability law, uses the separately proved singular-world continuum joint identification, and supplies the explicit padded finite-joint-atom dimension d=4N−1 with collisions. No claim that the general prior theorem itself supplies that optical premise, or that 8N−1 is sharper/optimal.

The independently stated Lower design agrees: at every actual root of a nonzero analytic difference, choose the first nonzero pose derivative, then the preceding derivative's zero and nonzero coordinate derivative. For m samples, derivative equations have diagonal nonzero Jacobian on their own selected coordinates; local C¹ manifolds of dimension 2d+m, countable chart cover and projection nullity for m>2d. This checks the matrix, topology and dimension argument without presuming uniformly bounded vanishing order across parameter pairs or any finite-dimensional Noetherian closure argument. The physical compact source tuples can collide or contain zero weights, since only distinct measures are treated as bad pairs, and the local manifolds are in the open extended parameter domain. No additional theorem for broad unknown spectra at finitely many spatial atoms or finite photon data.


Exact primary reference: E.D. Sontag, *For Differential Equations with r Parameters, 2r+1 Experiments Are Enough for Identification*, Journal of Nonlinear Science 12 (2002), 553–583, DOI 10.1007/s00332-002-0506-0; §2.1 Theorem 2/Lemma 2.1, pp.563–564, and §6.8 p.580 on compact inverse continuity. Public's independent primary readback is `optics_primary_Sontag_analytic_generic_finite_pose_identifiability_joint_atom_scope_20261224.md`. Scalar jointly analytic response on connected second-countable analytic manifolds, generic/full-measure 2r+1 distinct inputs preserve equivalence under complete response, not necessarily parameter-label uniqueness. Here analytic ambient extension permits the compact boundary/collision tuple subset with measure equivalence, and the optical exact continuum premise is separate. No new generic separation theorem or noisy-count claim.
