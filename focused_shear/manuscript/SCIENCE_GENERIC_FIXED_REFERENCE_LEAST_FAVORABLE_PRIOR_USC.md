**Stage v132 verification: independently audited mathematics and scope PASS. Generic abstract decision theory, not actual optical realization or experimental evidence.**

# Finite residual reference minimax: least favorable priors and upper semicontinuity

Author mathematical candidate, 2026-12-24. Generic compact fixed two-stream decision theory, extending the accepted scalar residual-fiber value in optics_generic_compact_paid_independent_science_reference_two_streams_scalar_squared_minimax_joint_fibers_vs_fixed_side_experiment_20261224.md. No optics construction, execution, allocation rate, policy comparison or manuscript arrangement. Independent static review requested.

## Model and claims

Let \(\mathcal K\) be a nonempty compact metric state space, \(g:\mathcal K\to\mathbb R\) continuous, and \(P_\theta,Q_\theta\) the science and reference one-record laws on fixed compact metric record spaces, continuous in TV as in the accepted actual complete-field model. Sample streams are independent conditional on the state and iid within their known fixed designs. Fix finite paid reference count \(m\ge0\). Let \(\mathcal Y_P=P(\mathcal K)\), endowed with TV (or the compatible bounded-Lipschitz image topology), and \(\mathcal K_p=\{\theta:P_\theta=p\}\) be the compact nonempty exact science-law fiber for p∈\(\mathcal Y_P\). Project scalar decisions into the compact target interval \(I=[g_{\min},g_{\max}]\); let \(D=\operatorname{diam}I\). Thus squared loss is bounded by \(D^2\). The accepted residual value is
\[
 W_m(p)=\inf_d\sup_{\theta\in\mathcal K_p}
       L_d(\theta),\quad
 L_d(\theta)=\mathbb E_{Q_\theta^{\otimes m}}(d-g(\theta))^2,\qquad
 W_m=\sup_{p\in\mathcal Y_P}W_m(p).
\]
Here d is a bounded measurable finite-reference decision rule with p known; it is not a decision based on an exact reference law. Ignore the trivial D=0 case.

For a Borel probability prior \(\pi\) supported on \(\mathcal K_p\), define its squared-loss Bayes value \(B_m(\pi)=\inf_d\int L_d\,d\pi\). We prove:
\[
 \boxed{\quad W_m(p)=
        \sup_{\pi\ \text{finitely supported on }\mathcal K_p}B_m(\pi)
        = \max_{\pi\in\mathcal P(\mathcal K_p)}B_m(\pi).\quad}
\]
The maximum over all priors is attained, not necessarily by a finite prior of a universally bounded support size. In addition p↦\(W_m(p)\) is upper semicontinuous on the compact science-law image, hence its worst value \(W_m\) is attained on some science fiber. Full continuity is not asserted. The limiting two-stream decision theorem remains expressed in terms of the actual finite-reference minimax value, not a joint-law radius with free calibration.

## Equicontinuity of the bounded finite-reference risk family

For any bounded rule d taking values in I (including randomized rules), the standard bounded-loss TV inequality gives
\[
 |L_d(\theta)-L_d(\theta')|
 \le D^2\,{\rm TV}(Q_\theta^{\otimes m},Q_{\theta'}^{\otimes m})
       +2D|g(\theta)-g(\theta')|.
\]
The product TV is bounded by \(m\,{\rm TV}(Q_\theta,Q_{\theta'})\) using telescoping and contraction with common kernels; m=0 is the common empty record. The second term follows by subtracting the two scalar squared losses on I. Both law and target maps are uniformly continuous on compact \(\mathcal K\), so the displayed estimate furnishes a common continuity modulus across ALL admissible decisions at fixed m. This is stronger than continuity of each particular optimized rule and does not require d itself to be continuous in the realized record. TV continuity matters; mere weak continuity of the finite-reference law would not supply this result for arbitrary measurable rules.

## Finite support approximation and least favorable prior

Fix a science fiber \(C=\mathcal K_p\) and tolerance \(\epsilon>0\). By compactness and the common modulus, choose a finite subset S of C so that every \(\theta\in C\) is close enough to some member of S to have \(|L_d(\theta)-L_d(\theta_i)|\le\epsilon\) for every decision d. Thus the finite-state minimax value \(W_m(S)=\inf_d\max_{\theta_i\in S}L_d(\theta_i)\) satisfies
\[
                  W_m(S)\le W_m(p)\le W_m(S)+\epsilon.
\]

On the finite state set \(S=\{\theta_1,\ldots,\theta_k\}\), allow randomized measurable decisions with values in I. Their risk vectors form a bounded convex subset of \(\mathbb R^k\), since a state-independent random coin can mix decision rules. Its closure is compact convex and does not change the infimum of the continuous worst-coordinate loss or of a fixed linear prior risk. The simplex of priors on S is compact convex. Apply the standard finite-dimensional bilinear minimax theorem to the closed convex risk-vector set and this simplex:
\[
 W_m(S)=\max_{\pi\in\mathcal P(S)}\inf_d\sum_i\pi(\theta_i)L_d(\theta_i).
\]
Randomization does not improve squared loss, since its mean action conditional on the reference record is a deterministic measurable decision in I with no greater squared risk at any state by Jensen. For a given prior the posterior mean is likewise the usual Bayes rule (the state and record spaces are standard Borel). Thus this finite-state equality uses the same deterministic \(W_m\) and \(B_m\) definitions as above; closure of the risk-vector set causes no change of value.

The finite priors found in this manner yield Bayes values at least \(W_m(p)-\epsilon\). Conversely, every prior Bayes value is at most \(W_m(p)\) by comparing expected risk to worst risk. Since ε is arbitrary, the supremum over finite-support priors is exactly \(W_m(p)\). Finally \(\mathcal P(C)\) is compact in the weak topology. Each \(L_d\) is bounded continuous on C, so \(\pi\mapsto\int L_d\,d\pi\) is continuous there. Its infimum over d, namely \(B_m(\pi)\), is upper semicontinuous. Hence the maximum over all priors is attained and equals the same minimax value (the finite-support supremum already establishes equality of values). This existence assertion does not require a measurable optimizer simultaneously across different fibers. The stronger common modulus would even give continuous Bayes value by a finite uniform-function-net argument, but upper semicontinuity suffices.

## Upper semicontinuity in the exact science law

Let \(p_j\to p\) in \(\mathcal Y_P\) and \(\epsilon>0\). Choose one bounded decision d with \(\sup_{\mathcal K_p}L_d\le W_m(p)+\epsilon\). By compactness and continuity of \(P_\theta,L_d\),
\[
 \limsup_j\sup_{\theta\in\mathcal K_{p_j}} L_d(\theta)
     \le \sup_{\theta\in\mathcal K_p}L_d(\theta).
\]
Indeed, if this failed, choose violating near-maximizing states along a subsequence and then a convergent subsequence in \(\mathcal K\). Its limit lies in \(\mathcal K_p\), and continuity gives the contradiction. As \(W_m(p_j)\le\sup_{\mathcal K_{p_j}}L_d\), take limsup and let ε→0. Thus W_m(p) is upper semicontinuous. Compactness of \(\mathcal Y_P\) now supplies a maximizing science-law fiber. No lower semicontinuity follows in general, because exact fibers can enlarge at a limiting law.

For example take compact \(\mathcal K=[0,1]\times\{-1,1\}\), \(g(t,u)=(1+u)/2\), \(P_{t,u}=\mathrm{Bernoulli}((1+ut)/2)\), and a constant uninformative reference law everywhere. All law maps are TV-continuous. Any science success probability except 1/2 identifies u, so its residual risk is zero; at 1/2 the fiber contains both targets 0 and 1 and residual risk equals 1/4 for any finite m. This is upper semicontinuous but not lower semicontinuous. It is a generic categorical example, not an optical construction.

## No universal finite prior support bound from the scalar dimension and fixed m

Finite-support priors approximate the value; this does not give a uniform small support size. In fact no universal support cap depending only on the scalar target dimension and finite reference count \(m\ge1\) is possible over the stated model class. For an arbitrary even integer \(L\ge4\), take a finite state class of L vertices arranged cyclically, all with the same science law. Put \(g_i=0\) at even vertices and \(g_i=1\) at odd vertices. The reference alphabet consists of the L edge symbols \(e_i\) joining vertex i to i+1 mod L. At vertex i, each reference draw is equiprobable on \(e_{i-1},e_i\). This fixed finite categorical model satisfies all compactness and continuity hypotheses.

For m≥1, if an actual record vector contains two different edges it identifies the true vertex uniquely (distinct incident-edge pairs on this cycle). Otherwise all records bear one edge symbol, and the two possible vertices are that edge's endpoints, with opposite targets. At every state the latter ambiguity event has probability \(2(1/2)^m=2^{1-m}\). The decision that outputs the identified target when possible and 1/2 on all-same-edge records has squared risk \(2^{1-m}/4=2^{-m-1}\) at every state. Under the uniform prior on all vertices each ambiguous edge has equal posterior endpoint probabilities, so this is also the Bayes risk, and hence the minimax value on the common science fiber.

For an arbitrary prior \(\pi=(\pi_i)\), each ambiguous edge event \(e_i,\ldots,e_i\) has probability \(2^{-m}(\pi_i+\pi_{i+1})\). Its posterior target variance is at most 1/4 with equality, if the event has positive probability, exactly when \(\pi_i=\pi_{i+1}\). The total ambiguity probability remains \(2^{1-m}\) for every prior and the other records have zero Bayes risk. Thus a prior attains the minimax value only if every adjacent pair with positive total prior probability has equal weights. Connectedness of the cycle propagates any nonzero prior weight to all vertices with the same weight, so the uniform prior is the unique least favorable prior. It has support L. L is arbitrary with scalar target dimension one and fixed m≥1. Furthermore for each fixed L the set of priors with support strictly less than L is compact, and the finite-alphabet Bayes value is upper semicontinuous; that smaller-support set cannot even attain its value, so for sufficiently tight tolerance the full L support is needed. This is a genuine generic finite-experiment obstruction to a universal support cap (not a claim that no finite-support bound exists when additional record-alphabet or model-size restrictions are imposed). The m=0 no-reference case is the ordinary scalar interval radius and does not need this example.

Thus the accepted fixed-m science-growing limit may be written as a worst attained science-law fiber whose minimax value is the supremum of actual finite-reference Bayes values over finite priors. It need not be captured by two-point priors or any globally fixed small support size. This is classical compact minimax and elementary finite experiment algebra, not a novel general statistical principle, optical pair, allocation prescription or broad risk rate. No execution.
