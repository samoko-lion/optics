**Stage v134: independent mathematical and physical-scope static reviews PASS. No experiment or numerical execution.**

# Finite-state approximation of a residual science fiber: Hausdorff continuity of finite-reference risk

Author short classical decision lemma, 2026-12-24. General compact two-stream model only. No optical inference, numerical work, marked design, allocation rate or manuscript task. It clarifies the topology behind finite-state approximation, and is distinct from the earlier upper-semicontinuity result for changing exact science-law fibers.

Use the accepted generic model: compact metric state class \(\mathcal K\), continuous scalar target g, known actual one-record reference law \(Q_\theta\) TV-continuous in state, complete science law \(P_\theta\), and a fixed finite paid reference size \(m\ge0\). The two actual streams are conditionally independent iid within their own fixed known designs. For an exact science-law fiber \(C=\{\theta:P_\theta=p\}\), the residual value \(W_m(p)\) is the finite-reference minimax risk with the science law p known. More generally for any nonempty compact **restriction** \(C\subset\mathcal K\) define
\[
 W_m[C]=\inf_d\sup_{\theta\in C} \mathbb E_{Q_\theta^{\otimes m}}
                                  (d-g(\theta))^2 .
\]
The rule receives only the actual m reference records (and the known chosen restriction); every record is paid. The action interval \(I=[g_{\min},g_{\max}]\) is fixed across restrictions and contains their scalar target ranges. Nearest projection into I never increases risk, so restrict to measurable I-valued reference decisions, allowing randomization if desired. Squared loss and all estimands are then uniformly bounded. Let \(D=g_{\max}-g_{\min}\), assume D>0 (otherwise all values vanish), and use TV as sup-event/half-L¹ distance.

## The explicit approximation topology

For any state restriction C, form its compact **reference-law/target image**
\[
      Z_m(C)=\{(Q_\theta^{\otimes m},g(\theta)):\theta\in C\}.
\]
This is a subset of actual m-record probability laws paired with target value. On this space use the metric
\[
 \rho((\mu,a),(\nu,b))=D^2{\rm TV}(\mu,\nu)+2D|a-b|.
\]
For m=0 the product law is the common empty record; the same metric on law-target pairs is legitimate. Compactness of the image follows from compact C, TV continuity of Q, the finite product bound \({\rm TV}(Q_\theta^{\otimes m},Q_{\theta'}^{\otimes m})\le m\,{\rm TV}(Q_\theta,Q_{\theta'})\), and continuity of g. Hausdorff distance means the maximum of the two directed set distances with respect to \(\rho\).

**Claim.** For any two nonempty compact restrictions C,C' of the same generic experiment,
\[
           |W_m[C]-W_m[C']|
        \le d_H^\rho\bigl(Z_m(C),Z_m(C')\bigr).
\]
More precisely, if only \(e=\sup_{z'\in Z_m(C')}\inf_{z\in Z_m(C)}\rho(z',z)\) is controlled, then \(W_m[C']\le W_m[C]+e\).

**Proof.** For any fixed bounded decision d, write \(r_d(\mu,a)=\int(d-a)^2\,d\mu\). Its risk change is bounded by
\[
 |r_d(\mu,a)-r_d(\nu,b)|
 \le D^2{\rm TV}(\mu,\nu)+2D|a-b|,
\]
because the loss at a fixed target is in [0,\(D^2\)], and subtracting two squared losses with action and targets in I gives a pointwise difference at most \(2D|a-b|\). For a randomized rule, first take conditional expected loss; the same bound holds. This bound is uniform over every decision rule, including discontinuous rules. Thus \(r_d\) is 1-Lipschitz on the law-target image in metric \(\rho\). Taking suprema over the two compact sets gives
\[
 \sup_{Z_m(C')}r_d\ \le\ \sup_{Z_m(C)}r_d+e
\]
for every d, and reversing sets gives the opposite inequality with the reverse directed distance. Infimize over the identical action/decision class to prove the claim; no optimal-rule attainment or selection assumption. No new minmax theorem required.

## Consequences and limit caveat

If finite approximating state sets \(C_k\) have \(Z_m(C_k)\to Z_m(C)\) in this Hausdorff metric, then \(W_m[C_k]\to W_m[C]\). In particular, finite nets inside a compact exact science fiber provide convergence (from below when \(C_k\subset C\)); they need not have a prescribed common cardinality. Even ordinary two-sided Hausdorff convergence of nonempty compact restrictions \(C_k\to C\) in the original compact state-space metric implies the requisite image convergence, because \(\theta\mapsto(Q_\theta^{\otimes m},g(\theta))\) is uniformly continuous in \(\rho\). The estimate is explicit in their image approximation error, not a sampling/optical approximation rate or a uniform fixed finite-state prior-size bound.

There is no assertion that convergence of science-law labels \(p_k\to p\) alone implies such two-sided Hausdorff convergence of their exact fibers. Compactness gives the upper directed continuity compatible with the earlier upper-semicontinuity of \(W_m(p)\), but a limiting fiber can acquire extra states and targets not approximated within the nearby exact fibers. Hence this lemma does not turn the earlier USC statement into full continuity in p. It applies to finite-state approximations of a fixed restriction under the declared TV/target topology, not merely weak convergence of reference laws or actual optical calibration changes. Classical bounded-risk continuity only, no optical example or execution.
