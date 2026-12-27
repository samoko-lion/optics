# Finite paid reference: exact two-point decision lower on a science-law fiber

**Archive v131:** independent mathematics review PASS; generic decision theorem for independent fixed reference records, no optical witness or hardware interpretation.**

Author candidate, 2026-12-24. A short classical decision-theory corollary of the accepted compact two-stream theorem in optics_generic_compact_paid_independent_science_reference_two_streams_scalar_squared_minimax_joint_fibers_vs_fixed_side_experiment_20261224.md. It concerns a generic finite reference experiment, not a new optical pair, acquisition design, allocation rate, numerical experiment or manuscript edit. Independent static review requested.

## Fixed science fiber and actual finite reference law

Use the established compact state class, continuous scalar target \(g\), known true science law \(P_\theta\) and reference law \(Q_\theta\); actual independent iid streams conditional on state. Fix an exact science-law fiber \(\mathcal K_p=\{\theta:P_\theta=p\}\) and two states \(\theta_0,\theta_1\in\mathcal K_p\). Let \(g_0=g(\theta_0)<g_1=g(\theta_1)\), gap \(\Delta=g_1-g_0>0\). For m fixed paid reference records (m=0 allowed), let \(P=Q_{\theta_0}^{\otimes m}\), \(Q=Q_{\theta_1}^{\otimes m}\) be their two actual product laws, with densities \(p_0,p_1\) relative to any dominating measure. These p-indexed densities refer to the reference products, not the common science law p.

As in the accepted theorem, \(W_m(p)\) is the minimax squared target risk of the finite m-reference experiment restricted to that exact science fiber and with p known. Its supremum over p is \(W_m\), the limiting risk as the independent science stream grows and m remains fixed. A two-point restriction of the state class gives a lower bound on this value. On the pair, project decisions into \([g_0,g_1]\) without increasing squared loss; randomization cannot improve the conditional posterior-mean optimum.

## Exact harmonic equal-prior bound and TV/affinity consequences

With equal prior on the two states, the posterior probability of state 1 is \(p_1/(p_0+p_1)\), and the common observation mixture is \((p_0+p_1)/2\). Squared-loss Bayes risk is precisely
\[
 B_{m,1/2}=\frac{\Delta^2}{2}\int\frac{p_0p_1}{p_0+p_1}
      =\frac{\Delta^2}{4}H(P,Q),
 \qquad H(P,Q):=2\int\frac{p_0p_1}{p_0+p_1},
\]
with zero on the zero-density region. This is the harmonic overlap, equal to \(1-\frac12\int(p_0-p_1)^2/(p_0+p_1)\); it is not itself total variation or Hellinger affinity. Since worst risk exceeds any equal-prior average risk and the posterior mean minimizes that average,
\[
                       W_m(p)\ge B_{m,1/2},\qquad W_m\ge W_m(p).
\]

With TV convention \({\rm TV}(P,Q)=\tfrac12\int|p_0-p_1|=1-\int\min(p_0,p_1)\), the pointwise inequality \(2p_0p_1/(p_0+p_1)\ge\min(p_0,p_1)\) gives
\[
                  W_m(p)\ \ge\ \frac{\Delta^2}{4}
                                  [1-{\rm TV}(P,Q)].
\]
For one-record Hellinger affinity \(a=\int\sqrt{dQ_{\theta_0}\,dQ_{\theta_1}}\) (using a common dominating measure), iid product affinity is \(A(P,Q)=a^m\), with value one for m=0. Cauchy-Schwarz yields
\[
 \left(\int\sqrt{p_0p_1}\right)^2
    \le\left(\int\frac{p_0p_1}{p_0+p_1}\right)
       \left(\int(p_0+p_1)\right)=H(P,Q).
\]
AM-GM gives \(H(P,Q)\le A(P,Q)\). Consequently the two simple lower reserves can be combined:
\[
 W_m\ \ge W_m(p)\ \ge\ \frac{\Delta^2}{4}H(P,Q)
       \ \ge\ \frac{\Delta^2}{4}
          \max\{1-{\rm TV}(Q_{\theta_0}^{\otimes m},Q_{\theta_1}^{\otimes m}),
                   a^{2m}\}.
\]
The harmonic lower is the exact equal-prior decision value. Neither a bare testing-error constant nor a monotonic KL-to-risk heuristic is used. In particular it can remain strictly positive for every fixed m when the joint exact-law target fibers are all singletons: any pair in a common science-law fiber with different target and overlapping one-record reference laws has a>0 and this lower is positive. Mutual singularity is the exceptional case in which finite reference can distinguish this pair perfectly. The positive bound concerns the fixed finite product law, not exact reference information.

## Sharpness and equality scope

If the two product laws are identical, their two-state minimax risk is exactly \(\Delta^2/4\) (constant midpoint estimator), and both lower reserves are equalities for that restricted pair. If the reference product laws are swapped by a measurable involution of the record space, their equal-prior posterior-mean rule has equal squared risks in the two states and is minimax on that pair: indeed the rule transforms into \(g_0+g_1\) minus itself under the exchange. This can also be seen by using their symmetric mixture as the dominating measure, so density weights swap. Thus the harmonic equal-prior bound is exact for such symmetric two-state experiments. The full \(W_m(p)\) can be larger if the science fiber contains further states; equality on the pair is not equality on an arbitrary broader fiber.

The TV-only constant \(\Delta^2/4\) is sharp in the finite-reference product setting, not just an identical-law special case. In a generic two-state categorical reference experiment let both states output a shared erasure symbol with probability \(r\in[0,1]\); each remaining outcome identifies its state (disjoint non-erasure symbols). For m iid reference records the all-erasure event has probability \(r^m\) in both states, and every other record vector identifies the state. The exact optimum outputs the common midpoint on that event and the appropriate g value otherwise. Each state has risk \(\Delta^2r^m/4\); Jensen or the equal-prior risk proves minimax equality on the pair. These product laws have TV \(1-r^m\) and harmonic overlap \(r^m\), so attain the bound for the actual product TV. One can choose the two-state science law common and take the states to be the whole science fiber if equality for W_m(p) is desired. This is an elementary abstract sharpness example, not an optical source construction or simulated count.

For a nonsymmetric pair the equal-prior harmonic lower need not be exact minimax: a least-favorable prior may differ from 1/2. For an arbitrary prior \(\pi\) on state 0, the true weighted posterior Bayes risk is
\[
 B_m(\pi)=\Delta^2\pi(1-\pi)
      \int\frac{p_0p_1}{\pi p_0+(1-\pi)p_1};
\]
one may always strengthen the two-state lower by taking its supremum over priors, although no general closed form from TV alone is claimed. We only use the proved simple equal-prior bound and its equality cases here.

Thus the accepted fixed-side limit \(V_{n,m}\to W_m\) inherits finite-reference pair lower bounds even with arbitrarily many independent science records. Conversely, as m diverges the bound may decrease and the joint exact-fiber limit may be zero; the present result does not specify an optimal allocation, convergence rate, or compare different optics/adaptive designs. The harmonic/TV/affinity inequalities and elementary symmetric Bayes decision are classical statistical ingredients; no claim of novelty. No execution.
