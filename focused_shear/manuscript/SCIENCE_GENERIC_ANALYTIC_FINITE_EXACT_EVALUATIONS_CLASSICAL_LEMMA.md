# Generic exact finite point determination for analytic finite-parameter families

Generic deterministic analytic lemma and primary-priority note, 2026-12-24. No optical realization, finite noisy count/estimator, covariance or statistical bridge. The result is a classical universal-distinguishing-set phenomenon, not a novel principle.

## Primary mathematical antecedent

Eduardo D. Sontag, *For Differential Equations with r Parameters, 2r + 1 Experiments Are Enough for Identification*, Journal of Nonlinear Science 12 (2002), 553–583, DOI **10.1007/s00332-002-0506-0**, [author-hosted published paper](https://sontaglab.org/FTPDIR/ident-experiments.pdf), verified §2, especially Theorem 2 and Lemma 2.1 on pp. 563–564. Section 2 treats abstract jointly real-analytic response maps, not necessarily differential equations, and proves generic full-measure sets of \(2r+1\) inputs distinguish every pair distinguishable by the full continuum. Its incidence proof uses dimension at most \(qm+2r-q\) for q observations in an m-dimensional input domain. The paper explicitly credits an earlier version in its reference [33] (1996), and discusses vector-valued responses in §4. This is the correct primary scope; do not claim novelty of generic 2d+1 sampling. The following elementary derivative-cover proof makes the boundary/quotient and noncompact-pair guards explicit for the present abstract question.

## Proposition and exact assumptions

Let \(\Theta\subset\mathbb R^d\) be a compact finite-parameter domain, for example a closed simplex in d independent affine coordinates, possibly with boundaries, collisions, zero coefficients, or redundant parameter labels. Let \(\Omega\subset\mathbb R^k\) be a connected nonempty open evaluation domain, k≥1. Suppose \(f(\theta,p)\in\mathbb R^\ell\), \(\ell<\infty\), is jointly real analytic on an open neighborhood of \(\Theta\times\Omega\). In particular analyticity extends in ambient parameter coordinates through the admissible boundary/collision points, not just the relative interior. The extension need not describe physical objects outside \(\Theta\).

Define continuum equivalence \(\theta\sim\theta'\) exactly when \(f(\theta,p)=f(\theta',p)\) for all p∈Ω. If the given continuum field identifies an underlying measure up to a parametrization redundancy, that is the intended equivalence here; no coordinate injectivity is assumed.

Fix any nonempty relatively compact open evaluation box \(V\) with closure inside Ω. For any integer \(N>2d\), Lebesgue-almost every tuple \((p_1,\ldots,p_N)\in V^N\) satisfies
\[
   [\,f(\theta,p_i)=f(\theta',p_i)\ \forall i\,]
       \quad\Longleftrightarrow\quad\theta\sim\theta'
       \qquad(\text{simultaneously for all }\theta,\theta'\in\Theta).
\]
The good tuples contain a dense \(G_\delta\) subset; they have full \(Nk\)-dimensional Lebesgue measure in V^N. They may be chosen with all locations distinct (the pairwise diagonal tuples are null/meagre). In particular \(2d+1\) such point evaluations suffice for continuum equivalence, and if that identifies the measure, they identify the measure within this parametrized class. This is sufficient generic exact cardinality, not a minimum for a particular family or a conditioning bound.

Here d is a safe number of independent ambient real analytic parameter coordinates. For a simplex first use its affine hull coordinates. Do not substitute a heuristic support-count, a parameter quotient dimension or a fractal dimension without a justified analytic parametrization/stratification of that smaller dimension.

## Countable regular incidence cover (no improper subanalytic projection)

By compactness of \(\Theta\times\overline V\) in the analytic domain, there is an open \(X\subset\mathbb R^d\) containing \(\Theta\) such that f extends real analytically on \(X\times V\). For fixed \(\theta,\theta'\in\Theta\), equality on V would imply equality on all connected Ω by the real-analytic identity theorem. Thus if \(\theta\not\sim\theta'\), at least one scalar coordinate \(\ell_0\) of their difference,
\[
       g_{\ell_0}(\theta,\theta',p)
              = f_{\ell_0}(\theta,p)-f_{\ell_0}(\theta',p),
\]
is not identically zero on V.

Consider a bad incidence point \((\theta,\theta',p_1,\ldots,p_N)\) of an inequivalent pair with all sampled responses equal. At every \(p_i\), the chosen nonidentically-zero scalar analytic function of p vanishes, but not all its p-derivatives vanish there: otherwise its local Taylor series is zero, hence the function is identically zero on connected V. Choose a multi-index \(\alpha_i\) of minimal positive derivative order with \(\partial_p^{\alpha_i}g_{\ell_0}(\theta,\theta',p_i)\ne0\), a coordinate j_i with \((\alpha_i)_{j_i}>0\), and set \(\beta_i=\alpha_i-e_{j_i}\). Minimality gives
\[
  H_i(\theta,\theta',\mathbf p)=
       \partial_p^{\beta_i}g_{\ell_0}(\theta,\theta',p_i)=0,
 \qquad
  \partial_{p_{i,j_i}}H_i\ne0
\]
at this point. Each H_i depends on the common pair and its own p_i, not another sample coordinate. On the open subset of \(X^2\times V^N\) where all those selected derivatives are nonzero, the N-by-N Jacobian of \(H=(H_1,\ldots,H_N)\) with respect to the selected coordinates \(p_{1,j_1},\ldots,p_{N,j_N}\) is diagonal with nonzero diagonal. Hence the zero set of H there is a regular analytic submanifold of codimension N in the ambient dimension \(2d+Nk\), by the implicit function theorem.

There are countably many choices of the multi-indices, finitely many coordinate/component choices for each, and each bad incidence point belongs to one such submanifold. We only need containment in their countable union, not equality or global subanalyticity of the off-equivalence set. Each submanifold has dimension
\[
                         2d+Nk-N<Nk .
\]
Project onto the pose tuple. In countably many local manifold charts the projection is C¹ and locally Lipschitz, so the image has \(Nk\)-dimensional Lebesgue measure zero (a Lipschitz image of a subset of a lower-dimensional Euclidean space is null in the higher dimension). Moreover these second-countable manifolds are covered by countably many compact chart pieces. Each projected compact piece is compact and null, hence nowhere dense in V^N. Therefore the union of all their projections is both null and meagre. The actual bad tuples for \(\Theta\) are a subset of that union. Its complement is contained in the good set and is a dense \(G_\delta\) of full measure. This proves the simultaneous assertion.

The proof directly handles the **noncompactness of inequivalent pairs** inside a compact \(\Theta^2\): they may approach collisions, zero weights and other continuum-equivalent pairs. No compactness of that off-equivalence subset, uniform bound on the minimal derivative order, projection of a nonproper analytic set as a closed set, or unjustified uncountable union of null sets is used. Working in the true ambient analytic coordinates includes the parameter boundary. Alternatively one can use the subanalytic incidence/fiber dimension bound on compact separated pair exhaustions, as in the classical theorem, but that machinery is unnecessary for this elementary cover.

A full-measure/residual good set need not have been proved open, since the bad incidence may accumulate near equivalent pairs; we claim no uniform separation margin. The result needs joint analytic extension in the parameter coordinates and a connected analytic evaluation domain; arbitrary smooth functions, analytic-in-evaluation only with uncontrolled parameter dependence, changing disconnected action domains, infinite-dimensional color profiles, or noisy point estimates are not covered. No particular physical or statistical model has been verified to satisfy these hypotheses here. No execution.
