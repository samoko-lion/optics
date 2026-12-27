# Deterministic Hölder W₁ inverse on a compact finite-atom class

Generic finite-parameter stability lemma, 2026-12-24. Conditional on a fixed exact identifying analytic measurement map. No optical execution, finite-noisy/shot inference, covariance/estimator bridge, optimal exponent or practical stability constant.

## Model, collisions and exact identifying measurements

Let \(J\subset\mathbb R^k\) be a nonempty compact semialgebraic support set for the joint coordinates (for instance, bounded color interval times compact spatial disk, with a fixed Euclidean metric). Fix finite N≥1 and represent every normalized positive measure on J with at most N atoms by
\[
 \theta=(w_1,\ldots,w_N,z_1,\ldots,z_N)\in
 \Theta=\Delta_{N-1}\times J^N,\qquad
 \mu_\theta=\sum_{i=1}^N w_i\delta_{z_i},
\]
where \(w_i\ge0,\ \sum_iw_i=1\). Zero weights, repeated locations and arbitrary label permutations are retained. The labelled domain is compact semialgebraic; no positive weight floor or separation is needed. Denote the diameter of J by D. Use the ordinary 1-Wasserstein metric for probability measures on J with this fixed Euclidean ground cost.

Suppose a fixed finite vector of real exact measurement values \(F(\theta)\in\mathbb R^m\) is real analytic on an open neighborhood of the compact labelled domain (including the zero-weight/collision boundary); its restriction depends only on the measure. Suppose it is identifying **on this compact measure class**:
\[
               F(\theta)=F(\theta')\quad\Longleftrightarrow\quad
               \mu_\theta=\mu_{\theta'} .
\tag{1}
\]
For example a separately established generic exact finite point-evaluation identification result may supply (1) when its analytic and continuum equivalence assumptions are satisfied. This lemma neither establishes that prior continuum injectivity nor re-proves a sampling theorem.

**Claim.** There exist constants \(C<\infty\) and \(0<\gamma\le1\), depending on the fixed model/domain/N/measurement map, such that
\[
           W_1(\mu_\theta,\mu_{\theta'})
               \le C\,\|F(\theta)-F(\theta')\|^\gamma
        \qquad\forall\,\theta,\theta'\in\Theta .
\tag{2}
\]
No computable value of γ or C is asserted. This is a uniform deterministic measure-metric upper, not stability for the arbitrary choice of labels.

## Relative Łojasiewicz inequality on the feasible pair domain

Let \(K=\Theta\times\Theta\) be the compact labelled pair domain, and
\[
                  Z=\{(\theta,\theta')\in K:\mu_\theta=\mu_{\theta'}\}.
\]
Z is compact and nonempty (contains the diagonal). It is semialgebraic, including collisions and zero weights, as can be seen through transport variables \(T_{ij}\ge0\): equality of the measures is equivalent to existence of T with
\[
    \sum_j T_{ij}=w_i,\quad \sum_i T_{ij}=w'_j,\qquad
              T_{ij}|z_i-z'_j|^2=0\quad \forall i,j .
\]
These are polynomial constraints. If the measures are equal, at each common location split the total weight among its labels on the two sides, for example by the product of weights divided by that location's positive total; zero-total labels carry zero. Conversely these constraints only transport positive mass between equal locations, giving equality of the two measures. Existential projection of this semialgebraic set is semialgebraic by Tarski–Seidenberg. Compactness also follows since T entries lie in [0,1], closed constraints, and the projection is compact.

Use the classical **relative compact subanalytic Łojasiewicz inequality**. A verified primary reference is Edward Bierstone and Pierre D. Milman, *Semianalytic and subanalytic sets*, Publications Mathématiques de l'IHÉS 67 (1988), pp. 5–42, DOI [10.1007/BF02699126](https://pmihes.centre-mersenne.org/articles/10.1007/BF02699126/), [published PDF](https://www.numdam.org/item/10.1007/BF02699126.pdf). Theorem 6.4 and Remark 6.5 on printed p. 34 apply to subanalytic functions on a set K with compact graphs: if the zero set of one is contained in the other's, the first absolute value bounds a positive constant times a positive power of the second. Remark 3.11 also gives the subanalyticity of the distance function. The theorem is a classical result, not novelty here.

On this compact feasible K take
\[
 f(\theta,\theta')=\|F(\theta)-F(\theta')\|^2,\qquad
 g(\theta,\theta')=\operatorname{dist}_{\mathbb R^{2N(k+1)}}((\theta,\theta'),Z).
\]
The squared difference is real analytic on a neighborhood restricted to compact semialgebraic K, hence subanalytic with compact graph. The distance to the compact semialgebraic Z is continuous semialgebraic (e.g. express the minimizing attainable distance with real quantified polynomial norm constraints), hence also subanalytic with compact graph. By (1) their zero sets **within K** coincide. Apply Theorem 6.4 on K to obtain constants c,r>0 with \(f\ge c g^r\) throughout K, so
\[
 \operatorname{dist}((\theta,\theta'),Z)
       \le c^{-1/r}\|F(\theta)-F(\theta')\|^{2/r}.
\tag{3}
\]
It is essential to apply the inequality on the feasible pair domain and its relative zero set, not to estimate distance to arbitrary zeros of an analytic ambient extension outside the admissible simplex/support. Such extraneous zeros need not encode equal measures.

## W₁ control by distance to an equal-measure parameter pair

For two labelled parameters θ and \(\widetilde\theta\), couple the common mass \(\min(w_i,\widetilde w_i)\) from \(z_i\) to \(\widetilde z_i\) for each label i. The remaining equal masses on the two sides are \(\tfrac12\|w-\widetilde w\|_1\). Transport them by any coupling inside J; cost at most D times this remaining mass. Consequently,
\[
 \begin{split}
 W_1(\mu_\theta,\mu_{\widetilde\theta})
 &\le\sum_i\min(w_i,\widetilde w_i)|z_i-\widetilde z_i|
              +\tfrac D2\|w-\widetilde w\|_1\\
 &\le\left(\sum_i|z_i-\widetilde z_i|^2\right)^{1/2}
               +\tfrac{D\sqrt N}{2}\|w-\widetilde w\|_2
 \le C_0\|\theta-\widetilde\theta\|_2 ,
 \end{split}
\]
where \(C_0=(1+D^2N/4)^{1/2}\) for these full labelled Euclidean coordinates. For the first bound in the second line use that the common masses sum to at most one; their weighted positional sum is at most the maximum position discrepancy. The coupling is valid even when atoms collide or some weights vanish, and makes no assertion about unique optimal label matching.

By compactness of Z choose a nearest feasible pair \((\widetilde\theta,\widetilde\theta')\in Z\) to \((\theta,\theta')\). Their measures are exactly equal, so triangle inequality gives
\[
 W_1(\mu_\theta,\mu_{\theta'})
    \le W_1(\mu_\theta,\mu_{\widetilde\theta})
           +W_1(\mu_{\widetilde\theta'},\mu_{\theta'})
    \le\sqrt2 C_0\operatorname{dist}((\theta,\theta'),Z).
\]
Combine with (3) to prove (2), initially exponent 2/r; if needed decrease it to \(\gamma=\min(1,2/r)\) and adjust the finite constant using the bounded measurement image (or use \(W_1\le D\) when the measurement gap≥1). No optimal exponent is computed.

**Boundaries.** This controls measures in W₁, not labelled locations/weights individually, and not TV (nearby atom locations can change TV discontinuously). It relies on fixed finite N, compact feasible semialgebraic parameters and ambient analyticity/identification at the chosen exact finite measurements. It does not assert an exponent uniform as N changes, across designs, nonanalytic priors or broad/diffuse competitors outside the admitted class. This is not an evaluated noise tolerance, dose, conditioned covariance or statistical result. No execution.
