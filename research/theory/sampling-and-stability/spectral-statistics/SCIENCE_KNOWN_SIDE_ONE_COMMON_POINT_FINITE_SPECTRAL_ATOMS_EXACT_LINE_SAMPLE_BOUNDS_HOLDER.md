# Finite spectral atoms on one known-side common-point line: exact generic sample bound and W₁ continuity

Short deterministic specialization, 2026-12-24. Combines only held single-common-point continuum identification, generic analytic finite-response sampling and the relative Łojasiewicz finite-atom W₁ lemma. No new optical calculation, exact minimum, finite noisy/shot, covariance or statistical claim.

## Fixed common-point family and continuum premise

Use the previously accepted exact known normalized clear-disk or fixed hard-annular model: true unit incident probability, known positive color bracket \([L,S]\) with \(0<L<S\), zero chromatic displacement, same registered centered known square and side-aligned axial line \(p=(t,b_0)\), same compact spatial disk \(K_R\) with R>0. Assume the known line is strictly outside this disk (\(|b_0|>R\) for disk centered at the origin), or an equivalent known-side restriction that removes the reflection ambiguity and retains nonempty spatial interior for the lower bound. Every state has **one common spatial point** \(a\in K_R\) across all its colors, with an unknown spectral probability having at most N atoms:
\[
 \mu_\theta(ds,dx)=\sum_{i=1}^N w_i\,\delta_{s_i}(ds)\delta_a(dx),\qquad
 \theta\in\Delta_{N-1}\times[L,S]^N\times K_R .
\]
Here N≥1 is fixed, \(w_i\ge0,\sum_iw_i=1\); repetitions and zero weights allowed. The true spectral marginal is not additionally fixed or supplied. Each actual exact scalar evaluation is the true line square-HIT probability (MISS redundant), not a separately measured Fourier or spectral sample.

The independently accepted one-line theorem identifies any two such common-point worlds from equal actual mean traces on a nonempty open axial segment: along-line center, magnitude of transverse offset and entire true incident spectrum agree; known one-side support excludes the only reflection. This continuum result even holds for arbitrary positive spectral probabilities within the common-single-point class, but the finite-evaluation consequence below uses the finite N cap.

Held continuum proofs: SCIENCE_KNOWN_PUPIL_ONE_COMMON_POINT_SINGLE_NATIVE_SQUARE_LINE_OFFSET_MAGNITUDE_AND_ARBITRARY_SPECTRUM.md and the separate SCIENCE_KNOWN_PUPIL_ONE_COMMON_POINT_SINGLE_NATIVE_SQUARE_LINE_OFFSET_MAGNITUDE_AND_ARBITRARY_SPECTRUM_INDEPENDENT_DERIVATION.md (both independent mathematics accepted).

## Generic exact finite line evaluations; separate dimension lower

There are \(d=(N-1)+N+2=2N+1\) independent ambient analytic parameter coordinates (use the weights' affine simplex coordinates). The actual line-mean response is jointly real analytic in these coordinates and t through all admissible collisions/zero weights: the already reviewed normalized point-square kernel representation uses the compact-frequency entire native spatial PSF \(\pi_1\) with scaling \(s^{-2}\pi_1((p+u-a)/s)\) integrated over the fixed square u. Since s stays in a compact positive bracket, this has a locally holomorphic parameter/pose extension by finite integration and compact bounds, and the weighted finite sums are analytic also at repeated s or zero weights. This uses actual spatial kernel scaling, not a branch assignment for a moving clipped Fourier cutoff. No spectral smoothness prior is implied.

Apply the held generic analytic universal-distinguishing theorem (Sontag, J. Nonlinear Sci. 12 (2002) 553–583, DOI [10.1007/s00332-002-0506-0](https://sontaglab.org/FTPDIR/ident-experiments.pdf), §2 Theorem 2; see the accepted countable IFT incidence proof in SCIENCE_GENERIC_ANALYTIC_FINITE_EXACT_EVALUATIONS_CLASSICAL_LEMMA.md). Continuum equality identifies the joint measure, not its padded label tuple. Consequently for almost every tuple of
\[
                         2d+1=4N+3
\]
distinct t positions in any chosen nonempty open real axial interval, their **exact scalar** means determine the joint measure throughout this fixed finite-N common-point class. Good tuples contain a dense Gδ. Nothing asserts a prescribed equally spaced tuple, a uniform margin among tuples, or optimal cardinality.

For the separate lower, choose N disjoint open subintervals of (L,S), one spectral atom in each, strictly positive normalized weights and common a in the spatial interior on the known side. This gives a nonempty open chart in \(\mathbb R^{2N+1}\) whose labels are injective **as measures**: each interval has one weighted atom and the common positive spatial support identifies a. A continuous m-scalar data map determining every measure in the class restricts to an injection of this chart into \(\mathbb R^m\). For \(m<2N+1\), append zero coordinates and Brouwer invariance of domain contradicts open image in \(\mathbb R^{2N+1}\) contained in a proper coordinate subspace. Thus at least \(2N+1\) independent real scalar output coordinates are necessary for this global exact identification. With one scalar HIT mean per line pose these are pose counts; no claim of an exact minimum between lower and generic upper.

## W₁ Hölder inverse at any one verified exact identifying tuple

The labelled domain is compact semialgebraic, including common-point constraint, padded zero weights and collisions. The equality locus of the two joint measures is semialgebraic by the common finite transport-matrix test (row and column sums of weights, positive transport only between equal joint locations \((s_i,a)\)); this holds on the restricted common-point parameter pairs as well. At any fixed exact identifying tuple above, the analytic squared measurement difference has this locus as its relative zero set. The previously established compact relative Łojasiewicz lemma plus Lipschitz map from weighted labelled atoms to joint W₁ therefore applies on this domain (repeat a as the spatial coordinate of each atom, a fixed Lipschitz coordinate embedding). There exist some constants \(C>0,0<\gamma\le1\) with
\[
 W_1(\mu_\theta,\mu_{\theta'})
       \le C\,\|\text{exact line-mean vector}(\theta)
                       -\text{exact line-mean vector}(\theta')\|^\gamma
\]
uniformly on this admitted finite spectral-atom common-point class. Source: SCIENCE_FIXED_FINITE_JOINT_ATOMS_EXACT_IDENTIFYING_POSE_WASSERSTEIN1_HOLDER_INVERSE.md, using the relative compact theorem of Bierstone–Milman, IHÉS 67 (1988), Theorem 6.4. Some exponent/constant exist only; neither is evaluated and no label stability follows.

**Scope:** Known-side line removes reflection; the finite N spectral cap is essential for this finite-dimensional argument. No finite collection is asserted to identify arbitrary unrestricted spectra, unknown spectra outside the cap, multiple spatial points or diffuse broad competitors. No TV stability, exact minimum, practical dose or finite noisy/shot conclusion. No additional optical model, data acquisition or execution.
