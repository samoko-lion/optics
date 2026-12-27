# Compact two-stream minimax limits: joint exact fibers versus one finite paid stream

**Archive v128 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author mathematical candidate, 2026-12-24. General fixed statistical experiment, not a new optics design, numerical computation, adaptive policy, manuscript arrangement or hardware conclusion. Independent static review requested.

## Model and statement

Let \(\mathcal K\) be a nonempty compact metric state space and \(g:\mathcal K\to\mathbb R\) a continuous scalar target. A state \(\theta\) determines two actual one-record probability laws \(P_\theta\) (science) and \(Q_\theta\) (reference/calibration) on fixed compact metric record spaces \(\mathcal X,\mathcal Y\). Assume their maps are continuous in TV. This holds, in particular, for fixed known pose distributions and complete finite-category conditional observation fields continuous in the uniform pose norm: a record contains the actual pose and one actual mark, and its joint law uses the known pose measure. If full support on the allowed pose domain is given and fields are continuous, equality of these joint laws is equivalent to equality of the corresponding complete fields. Otherwise use equality of the actually recorded laws, not an unobserved action domain.

Observe exactly \(n\) science and \(m\) reference records, with joint law \(P_\theta^{\otimes n}\otimes Q_\theta^{\otimes m}\). The streams are independent conditional on the common unknown state and each is iid within its stated fixed design. Both sample sizes are paid; no free exact reference is supplied. A shared latent source or frame variable violating conditional independence is a different experiment. Define the minimax squared scalar risk
\[
 V_{n,m}=\inf_{\widehat g}\sup_{\theta\in\mathcal K}
        \mathbb E_\theta(\widehat g-g(\theta))^2 .
\]
We can restrict actions to the compact target interval \(I=[g_{\min},g_{\max}]\) without increasing loss (nearest projection). Write \(D=\operatorname{diam}I\); all losses are then in [0,\(D^2\)]. If D=0 everything is zero.

**Both streams growing.** As \(n,m\to\infty\) along any sequence,
\[
 V_{n,m}\longrightarrow R_{PQ}^2,\qquad
 R_{PQ}=\tfrac12\sup_{(p,q)\in(P,Q)(\mathcal K)}
           \operatorname{diam}\{g(\theta):P_\theta=p,\ Q_\theta=q\}.
\]
These are exact *joint* one-record law fibers of the two actual paid types, not fibers of either stream alone and not a spectrum-conditioned normalization.

**One stream fixed.** For fixed \(m\ge0\), write \(\mathcal K_p=\{\theta:P_\theta=p\}\) and
\[
 W_m(p)=\inf_{d:\mathcal Y^m\to I}\
      \sup_{\theta\in\mathcal K_p}
         \mathbb E_{Q_\theta^{\otimes m}}(d-g(\theta))^2 ,
 \qquad W_m=\sup_{p\in P(\mathcal K)} W_m(p).
\]
Here the rule in each fiber is allowed to know p exactly; it must still use only the actual finite m reference records to distinguish states within that fiber. Measurable bounded decisions suffice, and randomized decisions cannot improve squared loss. Then
\[
                   \lim_{n\to\infty} V_{n,m}=W_m.
\]
Symmetrically interchange P,n and Q,m when the science sample is fixed and the reference grows. In general the latter limit is a finite-experiment minimax problem on each exact infinite-stream-law fiber, **not** a Chebyshev radius of the joint exact-law fibers. When m=0 it reduces to the science-alone scalar fiber half-diameter squared. No common rate of convergence is claimed.

## Uniform actual-law approximation prerequisite

On compact \(\mathcal X,\mathcal Y\) use the bounded-Lipschitz metric \(d_{\rm BL}\) on probability laws: sup over real functions bounded by one and Lipschitz constant at most one. It metrizes weak convergence; continuous TV maps in particular have compact images in this metric. For each fixed error tolerance \(u>0\), the test class admits a finite sup-norm \(u/4\) net by Arzelà-Ascoli. A union bound and Hoeffding on actual iid bounded test observations show, uniformly over probability laws on the given space,
\[
 \Pr(d_{\rm BL}(\widehat P_k,P)>u)\le
       \min\{1,2L(u)e^{-ku^2/8}\},
\]
where L(u) is the finite test-net cardinality and \(\widehat P_k\) is the empirical law. This is a qualitative uniform consistency fact; no evaluated L(u) or rate is needed. The empirical estimate uses actual complete records, not a separate exact observation field. The same applies to Q. It also supplies a simple measurable finite-choice confidence estimator, since distance from each of finitely many fixed candidate laws to an empirical law is a measurable function. Use the sum metric for ordered pairs of laws.

We use twice the following compactness step. If a continuous risk or bounded deterministic-action loss function is uniformly ≤B on one exact fiber of a continuous law map \(F\), then for every ε>0 there exists an open neighborhood of the fiber's image y on which that risk is ≤B+ε for all states with image in the neighborhood. Otherwise choose a sequence of violating states with images converging to y; compactness gives a convergent subsequence into the exact fiber, contradicting continuity. This assertion is for a particular chosen decision/risk. No continuous globally optimal choice of decisions across fibers is assumed.

## Proof: both streams grow

For any exact joint fiber select two states whose targets attain its scalar extrema (compactness). Their actual joint observation law is identical for every n,m. Hence the estimator output has a common distribution on these states, and its mean, by Jensen, has worst squared distance at least the squared half-width. Taking the largest fiber gives \(V_{n,m}\ge R_{PQ}^2\) for every n,m. This uses scalar extrema, not a vector half-diameter identity.

For the upper, consider the compact joint law image \(F(\mathcal K)\) for \(F=(P,Q)\). At each y take a scalar midpoint \(b_y\) of its target interval hull. Its loss on the fiber is ≤\(R_{PQ}^2\). By the preceding compactness step there is a radius \(2r_y>0\) such that \((b_y-g(\theta))^2\le R_{PQ}^2+\epsilon\) whenever \(d(F(\theta),y)\le2r_y\). The open balls of radius \(r_y\) cover the image; choose a finite subcover with centers \(y_i\), radii \(r_i>0\) and actions \(b_i\). Take \(u>0\) below all \(r_i/2\). Given the two empirical laws \((\widehat P_n,\widehat Q_m)\), select the first index satisfying distance to \(y_i<r_i+u\) and output \(b_i\), using a bounded default if there is no index. The event that the sum of both empirical errors is ≤u has probability approaching one uniformly as both sample sizes grow. On that event a qualifying index exists because the truth belongs to some covering open ball, and every selected center lies within \(r_i+2u\le2r_i\) of the true image. Its loss is ≤\(R_{PQ}^2+\epsilon\). Outside that event loss is ≤\(D^2\). The finite choice is measurable, and the uniform risk upper tends to at most \(R_{PQ}^2+\epsilon\). Let ε→0. This argument neither estimates an entire source uniquely nor prescribes a count allocation; only equality of actual joint law fibers matters.

## Proof: reference sample fixed at m

For the lower, fix one exact science-law fiber p and an arbitrary bounded estimator of both actual streams. On this fiber science data have the same distribution \(p^{\otimes n}\), independent of the finite reference observations. Given a reference record vector z, average the estimator's output over that common science law, including its state-independent randomization. The resulting bounded measurable decision \(d_p(z)\) may depend on p, which is permitted in the definition of \(W_m(p)\). Jensen conditional on z shows its squared risk for every \(\theta\in\mathcal K_p\) is no bigger than the original two-stream risk. Thus that original worst risk on the fiber is at least \(W_m(p)\). Taking the supremum over p and infimum over estimators gives \(V_{n,m}\ge W_m\) for all n. No equality of finite reference distributions across the fiber is assumed; that residual finite experiment is precisely what remains.

For the upper, fix ε>0 and for each p in the compact science-law image choose one bounded measurable reference rule \(d_p\) whose worst squared risk on \(\mathcal K_p\) is ≤\(W_m(p)+\epsilon\le W_m+\epsilon\). Its risk function over the entire state class is continuous. In fact for any bounded rule d, \(G_d(\theta)=\mathbb E_{Q_\theta^{\otimes m}}(d-g(\theta))^2\) obeys
\[
 |G_d(\theta)-G_d(\theta')|
 \le D^2\,{\rm TV}(Q_\theta^{\otimes m},Q_{\theta'}^{\otimes m})
            +2D|g(\theta)-g(\theta')|.
\]
Here total variation gives the bounded-loss expectation difference and the pointwise loss difference is at most \(2D|g-g'|\). For fixed m the product TV is at most \(m\,{\rm TV}(Q_\theta,Q_{\theta'})\) by the standard telescoping/Markov contraction bound; for m=0 it is zero. Therefore continuity holds without assuming that d itself is continuous.

The compactness step now extends the risk of each chosen \(d_p\) to ≤\(W_m+2\epsilon\) on all states with science image in a ball of radius \(2r_p>0\). Choose a finite subcover by balls of radii \(r_i\), as in the previous proof. Select their associated reference rule using **only** the empirical science law and the same first-index criterion with u below all \(r_i/2\); if no index, use a bounded default. On the uniform science-law good event the selected rule has reference risk at most \(W_m+2\epsilon\). Crucially, conditional on that science sample, the finite reference sample remains independent with its same true-state law, so selection of a rule does not alter the reference risk calculation. On the other event bounded loss controls the risk by \(D^2\). Uniform empirical consistency as n→∞ gives limsup≤\(W_m+2\epsilon\), and ε→0 completes the equality. Only finitely many rules are used for each tolerance, avoiding a measurable selection assumption on optimal fiberwise rules.

## Why there is no simple joint-fiber formula at fixed reference size

An elementary two-state statistical example suffices. Let \(\theta\in\{0,1\}\), target \(g(\theta)=\theta\), identical science law in both states, and a reference Bernoulli observation with success probabilities 1/4 and 3/4 in the two states. The joint exact law identifies the state, so \(R_{PQ}=0\) when both streams grow. With m=1 reference record and any number of identical science records, the equal-prior posterior-mean rule is \(d(0)=1/4,d(1)=3/4\). Its squared risk is exactly 3/16 in each state by elementary substitution. Equal-prior Bayes optimality gives a minimax lower of 3/16, and equal per-state risk gives a matching upper. Thus \(W_1=3/16\), neither zero nor the science-alone half-width squared 1/4. This example is exact decision algebra, not a simulation.

In the generic fixed-m case one must account for the finite residual experiment on each exact science fiber, including overlapping reference laws. Joint exact-law fibers characterize what both infinitely many streams can learn, not finite reference measurement noise. If there is only continuity of reference laws in a weak topology rather than TV (or a justified bounded-decision risk-continuity substitute), the neighborhood-risk upper proof need not apply to arbitrary measurable finite-record rules; our stated complete finite-category field model has the required TV continuity. No assertion for noncompact priors, shared unknown per-frame nuisance violating conditional independence, arbitrary adaptive acquisition, physical device or allocation optimization. These are classical compact decision/experiment arguments, not a general priority claim. No execution.
