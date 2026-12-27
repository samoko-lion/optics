# Primary precedent check: conditional-unbiased multivariate finite score codes

Author-side bounded literature scope record, not a manuscript revision or novelty claim. Two focused search queries on vector quantization, convex hull, randomized unbiased rounding and minimum variance; two primary papers read, with the primary publisher record checked for the stronger one. No datasets, optical runs, new tools or hardware interpretation.

## 1. Strongest exact mathematical comparator: dual quantization (2012)

Gilles Pagès and Benedikt Wilbertz, *Intrinsic Stationarity for Vector Quantization: Foundation of Dual Quantization*, SIAM Journal on Numerical Analysis **50**(2), 747–780 (2012), [published DOI 10.1137/110827041](https://doi.org/10.1137/110827041). [Authors' accessible arXiv:1010.4642v2 text](https://arxiv.org/pdf/1010.4642v2) (27 March 2012). Equation/theorem locators below refer to this accessible author version, not a silently assumed matching published pagination.

- §1 Eq. (4) requires a random finite-grid vertex output J_\Gamma(\xi) whose mean equals the actual input \xi in conv(\Gamma). Eq. (5) minimizes the pth-power expected approximation error over grids of bounded cardinality and such random maps. Eq. (6) is already the fixed-grid conditional LP:
  \[
  \min_{\lambda\ge0,\;\sum_i\lambda_i=1,\;\sum_i\lambda_i c_i=x}
  \sum_i\lambda_i\|c_i-x\|^p .
  \]
  The random map is based on input x, not on an unknown latent variable inferred from a compressed record.
- §§2.1–2.2 fixed-grid LP discussion (Definition 2, local problem labelled (LP), Eq. (10) constraints, Proposition 4) establishes convex-hull feasibility; basic feasible solutions use at most d+1 affinely independent grid points for dimension d. Proposition 5 is primal/dual LP equality.
- §3 Theorem 4 establishes Delaunay-simplex optimality for fixed grid full affine dimension, Euclidean norm and p=2. Barycentric coordinates minimize squared-norm error on an appropriate simplex; this is not a PSD-order optimum in all directions.
- §5.1 Eq. (25) gives the one-dimensional adjacent-grid result. On neighboring values l≤x≤u, probabilities (u−x)/(u−l), (x−l)/(u−l) have conditional variance (x−l)(u−x). Among mixtures on a fixed real grid with that mean, this is the least variance; at x exactly a grid value deterministic output suffices. The formula follows at once by setting p=2 in the authors' integrand, not an optical result.

**Direct implication for our claim boundary.** Conditional unbiased finite vector codebook feasibility, scalar adjacent rounding, reduction of fixed-code weighted squared error to a finite LP and the existence of a d+1-point supported pointwise optimizer are established mathematical ideas. The usual Euclidean trace-error objective is substantially weaker than a claim of simultaneous matrix covariance dominance. Replacing squared distance by (c_i−x)^T W(c_i−x) for a fixed positive-definite W is just a linear coordinate change of this LP; semidefinite weights give a corresponding linear objective. Neither this algebra nor the convex-hull feasibility condition should be presented as new.

## 2. Explicit modern variance/cardinality comparator (2021)

Venkata Gandikota, Daniel Kane, Raj Kumar Maity, Arya Mazumdar, *vqSGD: Vector Quantized Stochastic Gradient Descent*, Proceedings of AISTATS 2021, PMLR **130**, 2197–2205, [publisher text and metadata](https://proceedings.mlr.press/v130/gandikota21a.html), [full primary text](https://proceedings.mlr.press/v130/gandikota21a/gandikota21a.pdf).

§4 Eq. (1) assumes the known fixed codebook C contains the unit ball in its convex hull, which lies inside the radius-R ball. Express x as a convex combination; output the corresponding vector with those probabilities. Lemma 1 gives E Q_C(x)=x, and Lemma 2 bounds Euclidean mean squared error by R² and the output norm by R. §5.3.1 and Proposition 9 analyze a cross-polytope construction; §6 uses a d+1-point simplex in privacy analysis. The communication cost depends on log|C|, with an extra norm value unless a known bound removes it (§4 Remark 1). Thus even multivariate unbiased code cardinality versus error is established, with concrete non-Cartesian designs. This source concerns communication of gradients already known to the encoder and scalar Euclidean error over that domain, not optical science records or target-dependent spatial inverses.

## 3. Exact comparison to a direct optical score module

Use a fixed known true-incident colour density q, fixed known survival efficiency \(\eta(s)\in[0,1]\), fixed effective registered conditional pupil and native square. Two known normalized prewindow target weights satisfy \(\tau_i\ge0,\int q\tau_i=1\) and are blind-free (\(\tau_i=0\) q-a.e. on \(\eta=0\)). At physical pose z, let p_H(s,z) denote the conditional square capture probability given survival after averaging the actual conditional source, so true conditional HIT probability is \(\eta p_H\). Let the direct vector row be \(a(s)=(\tau_1/\eta,\tau_2/\eta)\) on surviving support; the blind region needs no score. A fixed finite constant vector codebook can only cover an essentially bounded vector row on \(\lambda(ds)=q\eta ds\). If a true HIT is routed to exactly one calibrated mark j with probabilities h_j(s) independent of latent spatial origin/blur conditional on colour and HIT, and decoder vector c_j (MISS score zero), direct recovery requires

\[
h_j\ge0,\quad \sum_j h_j(s)=1,\quad \sum_j h_j(s)c_j=a(s)\quad(\lambda\text{-a.e.}).
\]

This finite codebook statement is precisely the conditional-unbiased convex-hull geometry above. The *physical* first and second moments are, on the actual per-incident categorical law,

\[
E[W]=\int q(s)\eta(s)p_H(s,z)a(s)\,ds,\qquad
E[WW^T]=\int q(s)\eta(s)p_H(s,z)\sum_j h_j(s)c_jc_j^T\,ds.
\]

With a colour-observed oracle score 1_H a(s), the excess covariance is the PSD integral of q η p_H times
\(\sum h_j c_jc_j^T-a(s)a(s)^T\). The oracle is an analytical comparison, not an extra optical channel or an authorized observation. The additional spectral mark selects probabilities at the time of HIT; ordinary broadband HIT alone supplies no a(s) or colour value. All these matrix identities follow from conditional expectation; do not claim either paper proves an optical covariance theorem.

Three distinctions matter:
1. A single scalar adjacent rounding least variance does not optimize a simultaneous vector covariance in every quadratic direction. Even a fixed codebook illustrates: at x=0 with C={e_1,-e_1,e_2,-e_2}, two opposite-pair randomizations have covariances diag(1,0) and diag(0,1). Any common PSD lower feasible covariance would be zero, impossible because every output has unit norm and the mean is zero. This is just an elementary warning about partial order, not a new paper-level result.
2. A trace-minimizing known metric, fixed total alphabet, and per-colour feasible LP are separate from freely choosing code vertices, common masks, multiple target-specific experiments, or optimizing all optical estimators. The fixed-grid LP uses the particular input row and criterion. For p=2 the conditional mean is constrained; other targets and off-diagonal covariances cannot be assumed resource-free. None of these generic quantization papers proves a universal best experiment in Blackwell or PSD order.
3. Actual optical weighting includes q η p_H and the chosen spatial inference method, possible dependence of unknown p_H on source, centering of selected covariance, finite true incidence budget and explicit pupil-dependent identifiability. One actual mark or MISS is one observation. Postprocessing the same ordinary optical HIT cannot recreate colour-dependent mark probabilities. Direct-score optimality alone need not imply complete-field optimality and should not be extrapolated to arbitrary spatial-pose adaptive procedures.

## 4. Bounded author recommendation

Credit dual quantization for the exact conditional-unbiased finite-codebook and LP mathematics; cite vqSGD only if discussing code cardinality versus Euclidean variance. No reason to headline multivariate stochastic rounding, simplex/barycentric construction or scalar-optimal rounding as new. The candidate two-target optical Loewner/Pareto theorem is not yet established in this note. Any distinct contribution must be stated with the new actual optical category law, target weights, shared true-incidence budget and separately audited comparison/positive source converses. This check does not rule out closer literature in multiobjective or optical coding, prove priority, or make a hardware feasibility claim. Keep supplementary to frozen main three-claim paper.
