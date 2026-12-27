# Actual polynomial conditional morphology: fixed P2/P3 component-independent identification

**Archival status:** independent mathematical and physical-scope PASS for the fixed actual source model or explicitly delimited proof template. No arbitrary source, rate optimality or empirical performance claim.

**Author structural corollary for independent review.** Uses the accepted fixed rank-three and rank-four actual branch-row proofs without extending their optical rank. Unknown spatial coefficients are finite signed measures in a known polynomial color subspace. The polynomial condition concerns the **whole actual conditional spatial law**, not merely its first/second moments and not unknown arbitrary spectral fractions. No numerical, finite-dose or instrument claim.

## 1. Two fixed calibrated overlap models

In both models known normalized real hard-annular pupil \(D_1-D_\rho\), reciprocal outer cutoff \(s\in[1,3]\), known normalized true incident \(q=1/2\), unit efficiency, zero chromatic phase, actual ordinary exact registered square HIT/true complement MISS field on nonempty open 2D pose patch. One physical annular field, not separately acquired clear/cross channels. The components/conditional probabilities all have a common compact spatial support.

- **Model P2:** fixed \(\rho=1/2\), exact known geometry in the accepted three-component overlap proof (clear overlap and cross contact). Impose only that the actual conditional family is polynomial in \(s\) of degree at most two as a measure-valued function.
- **Model P3:** fixed \(\rho=2/5\), exact known geometry in the accepted four-component overlap proof (both clear and cross strict overlap). Impose only that the actual conditional family is polynomial in \(s\) of degree at most three as a measure-valued function.

Precisely, in the respective model \(d=2\) or \(3\), require
\[
 \mu_s=\sum_{j=0}^d s^j\nu_j
\tag{1}
\]
for unknown real finite **signed** spatial measures \(\nu_j\) supported in the same compact disk, with \(\mu_s\) an actual nonnegative unit probability for admitted \(s\). Equality (1) may initially be specified \(q\,ds\)-almost everywhere. Since its right side is continuous in spatial TV norm in s, nonnegativity/unit mass on a dense full-measure set gives these properties throughout the closed interval for this natural polynomial representative (\(q>0\)). The ordinary mass polynomial is identically one, so \(\nu_0\) has mass 1, \(\nu_j\) for \(j\ge1\) have mass zero. The signed coefficient measures may be negative; they are **not** themselves unknown positive emission components or photon streams. Only the full physical family (1) is required positive.

One equivalent way to specify this restriction, without explicitly supplying its coefficients, is that for every continuous spatial test function on the compact support its conditional integral is a polynomial in s of degree \(\le d\) on the full interval. Choose \(d+1\) distinct admitted s-values and take the finite signed coefficient measures obtained by ordinary Vandermonde interpolation of the actual probability measures there. Uniqueness of scalar polynomial interpolation for every test proves (1). This is a constraint on the complete law, much stronger than only polynomial dependence of selected moment tensors. The model is physically nonempty (the previously used strictly positive polynomial mixtures of compact probability components satisfy it) and accommodates unknown polynomial spectral fractions or signed coefficient representations not given by a particular positive decomposition.

**Claim.** In each respective fixed optical model, the true full conditional family (1) is exactly identified by the actual complete ordinary field. The coefficient measures \(\nu_j\) are uniquely determined in their fixed monomial coordinates. Consequently all known integrable incident target moment rows and normalized positive selected covariances are identified. Unknown named positive spatial component/spectral decompositions representing the same family need not be identified. No extra measured labels or arbitrary-degree claim.

## 2. Recoverable branch coefficient matrix in a different basis

The accepted earlier proofs establish the following **actual inferred row matrices** in these same fixed geometries, by compact-frequency real analytic square-field recovery and the two signed central germs of the one measured physical field. These rows are all determinable from that field, not extra observations or estimates of optical continuation errors.

- For fixed \(\rho=1/2,[1,3]\), the three-row exact matrix in optics_hard_annulus_known_three_color_components_positive_quadratic_fractions_actual_third_branch_row_candidate_20261223.md is full rank on a nonempty real interval just above \(t_0=l/U=1/12\) and below the inner clear extinction onset \(\rho/U=1/6\). (That donor also has a separate strict-clear example; the overlap example is used here.) The rows are the entire \(G_0\) known from the two signed germs, the all-active true clear-sum row \(\int q g_t(s)\phi_s(t)ds\) from its central analytic continuation, and actual cross departure from saturation \(\int q(\rho^2-C(ts))\phi_s(t)ds\), recovered by subtracting the true optical total from the known clear sum. Normalization of this last row by its known positive coefficient integral gives a limiting endpoint evaluation \(P(U)\); the limiting first two polynomial functionals and this evaluation are independent on \(P_2\), by the audited monotone covariance proof. The fixed earlier basis was
\[
 \bar w_1=s/8,\quad \bar w_2=s^2/24,\quad
 \bar w_0=1-\bar w_1-\bar w_2 ,
\]
which is precisely a basis of \(P_2\).
- For fixed \(\rho=2/5,[1,3]\), optics_hard_annulus_known_component_rank_from_actual_recoverable_branch_rows_and_fixed_four_component_overlap_candidate_20261223.md has a full-rank four-row actual matrix on a nonempty interval just above \(t_1=\rho/U=2/15\) and below outer extinction onset \(1/U=1/3\). The rows are \(G_0\), actual summed-clear arithmetic average of its two determined continuation lips, the actual cross correction (subtracting the total), and the **analytic clear-sum lip difference** (deduced from those same known analytic germs, not a physical transmission outside cutoff or separately measured signal). Near \(t_1\) the last positive known coefficient kernel shrinks to the high endpoint, so after its known mass normalization it tends to evaluation at U. The limiting coefficient functions are independent on \(P_3\) by the accepted convex \(c(g)\) root/chord argument. Its fixed earlier basis was
\[
 \bar w_1=s/12,\quad \bar w_2=s^2/36,\quad \bar w_3=s^3/108,\quad
 \bar w_0=1-\bar w_1-\bar w_2-\bar w_3,
\]
which is a basis of \(P_3\).

In both cases the branch inference uses only the known q/pupil and exact whole actual field; it made no assumption that the spatial coefficient functions multiplying a given spectral basis were themselves individually positive. We exploit that linearity now, not a transfer of positivity from the old named components.

Fix a real unit ray \(e\), let \(\Psi_j(t)=\int e^{-it e\cdot x}\nu_j(dx)\). These are entire by finite signed compact support. The actual conditional Fourier factor is \(\phi_s(t)=\sum s^j\Psi_j(t)\) on that ray. For each of the already recovered row kernels \(K_r(t,s)\) from the applicable optical proof, its known scalar value is therefore
\[
 Y_r(t)=\int q(s)K_r(t,s)\phi_s(t)ds
       =\sum_{j=0}^d M_{rj}(t)\Psi_j(t),\qquad
 M_{rj}(t)=\int q(s)K_r(t,s)s^j ds .
\tag{2}
\]
Let \(C\) be the constant change-of-basis matrix defined by the earlier actual polynomial fractions \((\bar w_0(s),\dots,\bar w_d(s))=(1,s,\dots,s^d)C\). It is invertible in both cases (positive weights are irrelevant to the linear algebra; each highest-degree coefficient is nonzero and the residual fraction adds the nonzero constant). The audited earlier full-rank matrix in that basis is precisely \(\bar M(t)=M(t)C\). Thus the monomial matrix \(M(t)\) has rank \(d+1\) on the *same* nonempty real interval. No additional branch or new optical rank test is needed.

For two actual allowed polynomial conditional families with equal actual square laws, the known row values in (2) coincide. Invert the monomial row matrix pointwise on its fixed real interval to get equality of all \(\Psi_j(t)\) there. Compact finite signed support makes these analytic functions entire, so identity uniqueness gives equality on each full signed ray. Repeat in all real unit directions. Fourier uniqueness for compact finite signed measures gives equality of each \(\nu_j\); the polynomial representation (1) then gives equality of the actual conditional families for every admitted s (or their natural a.e. measure representative). This proves the strong full-law result, not just selected raw moment equivalence. No statement about the stable inference of these exact analytic row values from noisy observations follows.

## 3. Every fixed integrable true target

For \(a\in L^1([1,3],qds;\mathbb R)\) a **known** target weight, compact support implies well-defined true first/second rows. Their actual raw tensors satisfy
\[
 M_\ell(a)=\int q(s)a(s)\int x^{\otimes\ell}\mu_s(dx)ds
          =\sum_{j=0}^d\left(\int q a s^j\,ds\right)
                          \int x^{\otimes\ell}\nu_j(dx),\qquad\ell=1,2.
\]
The signed coefficient moments are known by the identified measures; no separate positivity is required of them. If \(a\ge0\) with known positive mass, divide these raw rows by that mass and centralize once to obtain the normalized actual selected covariance. This includes true known cubic or log-affine targets that were unavailable in the unrestricted independently varying per-color source model at the same geometries. The source restriction, not a new optical channel, changes that conclusion. Physical normalized shear identification additionally requires its usual selected aggregate intrinsic covariance isotropy prior, not a claim about individually radial source laws. Unknown decomposition-dependent target weights are not automatically known from the conditional-family result.

## 4. Unknown component fractions in the known span and a legal decomposition gauge

If a source is expressed as an unknown mixture of any finite number of compact unit nonnegative spatial components with unknown nonnegative fractions that sum to one, and all these fraction functions are polynomial of degree \(\le d\), then its actual conditional family (1) follows simply by collecting signed coefficient measures. The theorem identifies that **actual family** in the specified optical model; it does not determine the originally named mixture components or fraction functions.

For an explicit positive non-permutation gauge in each previously audited positive basis above, choose distinct centered compact component probabilities for components 1 and 2, with unequal true covariance (e.g. scaled smooth radial unit bumps of two radii), and positive unit probabilities for the other components. On the actual band in both bases,
\[
 r(s)=\frac{\bar w_2(s)}{\bar w_1(s)+\bar w_2(s)}
      =\frac{s}{3+s}\in[1/4,1/2].
\]
Set \(\alpha=1/8,\ \beta=3/4\) and change the two named components to
\[
 \tilde\mu_1=(1-\alpha)\mu_1+\alpha\mu_2,\qquad
 \tilde\mu_2=(1-\beta)\mu_1+\beta\mu_2 .
\]
Set their new absolute fraction polynomials to
\[
 \widetilde w_1=\frac{\beta(\bar w_1+\bar w_2)-\bar w_2}{\beta-\alpha},
 \quad
 \widetilde w_2=\frac{\bar w_2-\alpha(\bar w_1+\bar w_2)}{\beta-\alpha};
\]
all other fractions and components unchanged. These are still in \(P_d\), strictly positive throughout \([1,3]\) because \(\alpha<r(s)<\beta\), and their sum is exactly \(\bar w_1+\bar w_2\). All fractions remain normalized and all named component laws are unit nonnegative compact. Direct expansion gives exactly the same actual conditional measure \(\mu_s\) at every s. The two named components and their individual covariance tensors have changed (choose their centers equal and variances different as above), and their physical spectral fractions have changed; this is not merely a label swap. Hence no optical measurement depending only on the actual conditional family can distinguish these decompositions, even though the actual family and all its known selected covariance targets are identified in the fixed models above. No assertion that every particular source decomposition has inequivalent alternatives (additional known anchor spectra could remove a gauge), and no characterization of all possible multi-component parameter gauges is attempted.

## 5. Exact boundary of what is not established

Unknown fractions need not themselves belong to the known polynomial span for the theorem to apply, **provided** their induced actual conditional family nonetheless does (e.g. coinciding components or exact cancellations). It is that actual affine/low-degree measure property that is essential. Conversely if fractions are wholly unknown and no exact polynomial-span restriction on the resulting conditional family is given, the finite known matrix (2) cannot simply be asserted; the actual source factor is then not represented by these finitely many known powers and common entire signed coefficients. This proof gives no general identifiability or nonidentifiability result for such an unknown-spectra class, arbitrary nonlinear fractions, unknown component count, degree beyond the two specified fixed optical ranks, unknown calibration or derivative-only/moment-only polynomial assumptions. In particular one must not infer source-family identification merely from knowing a numerical component count when the span itself is unknown. No empirical result, finite-count rate, new optical channel or detector design is claimed.
