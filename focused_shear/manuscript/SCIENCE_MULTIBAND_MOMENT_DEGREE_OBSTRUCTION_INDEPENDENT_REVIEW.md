# Independent audit: ordinary-moment degree barriers in the truncated band model

**PASS with scope made explicit.** The statements below concern exact linear reconstruction in a formal spectral-polynomial model, and one specified factorial-error proof template. They do not constitute a minimax lower bound or an obstruction to all approximately valid aggregate duals.

## Full-tuple rank and the factorial template

For \(B\) fixed distinct positive radial Airy cutoffs, take the even-degree spin block
\[
 P_j(k)=(k_1^2-k_2^2)\,p_j(|k|^2),\qquad
 \deg p_j\le m,\qquad d=2m+2 .
\]
This real block has dimension \(B(m+1)\). Its mass, first jets and quadratic trace vanish. With radial OTFs and integration on the centered disk, only the cosine spin-2 harmonic of an ordinary polynomial test contributes. At total test degree at most \(N\), that harmonic is \((k_1^2-k_2^2)q(|k|^2)\), with \(\deg q\le\lfloor(N-2)/2\rfloor\). The sine harmonic integrates to zero; odd degrees supply no such harmonic. The number of potentially independent ordinary moment functionals is therefore at most \(\lfloor N/2\rfloor\). For \(N<Bd\) this is strictly less than \(B(m+1)\). The resulting nonzero tuple in the moment nullspace is not the zero spectral mixture: on the top active annulus only the top band is present, its OTF is positive, and a polynomial vanishing on that annulus is identically zero; repeat downward. Thus exact universal full-tuple control in this polynomial model needs \(N\ge Bd\). This is a necessary condition for the displayed **even** block, not sufficiency at that degree and not a count of observed poses.

For the specific architecture which separately pays leading budgets \(\delta N!\) and \(1/d!\), with only subleading exponential factors, \(N!\ge(d!)^B\) when \(N\ge Bd\). Writing \(D=\log(1/\delta)\), requiring both budgets to be of order at most \(\delta^\gamma\) forces \(\log d!\ge\gamma D-o(D)\) and \(\log N!\le(1-\gamma)D+o(D)\); hence \(\gamma\le1/(B+1)\). Taking \(N=Bd\) and \(d\log d\sim D/(B+1)\) balances those leading budgets, but does not supply a norm inequality at that degree. With near-parametric forward estimation this template only gives the nominal exponent \(1/[2(B+1)]\). These are ceilings on this **two-budget argument**, not lower bounds on the actual optical errors or on rates of other estimators.

## Aggregate second spin at exactly \(N=d\)

For the formal spin differences the constant and first jets are zero in each band. Multiplication by the common known square inverse locally at zero and by the corresponding exact inverse phase therefore leaves the quadratic coefficients unchanged; centralization adds no difference because the first aggregate jets coincide. Up to one fixed nonzero constant the desired row is \(\sum_j p_j(0)\). Set \(R_j=\kappa_j^2\) and \(u=|k|^2\). The squared cosine spin factor contributes \(u^2\), radial integration contributes a constant times \(du\), and the relevant measure is
\[
 \mu_{R_j}(du)=u^2 H_1(\sqrt{u/R_j})\,\mathbf1_{[0,R_j]}(u)\,du .
\]
All angular constants are common and can be incorporated into the test normalization. Exact reconstruction by the ordinary moments would force one test polynomial \(q\) to satisfy \(\int p q\,d\mu_{R_j}=p(0)\) for every \(\deg p\le m\) and every \(j\), because each input block can vary independently. This row-space test is necessary even for a nonlinear exact reconstruction on the full linear polynomial model: an exactly recovered linear row must vanish on the ordinary-moment kernel.

At \(N=d\), the tested \(q\) has degree at most \(m\); a single band's positive weight makes the evaluation representer unique. Under \(u=R v\) it is \(q_R(u)=R^{-3}q_1(u/R)\), with \(q_1\ne0\) from the test \(p=1\). A nonzero degree-\(k\) coefficient scales as \(R^{-(k+3)}\), so distinct positive cutoffs do not share the required polynomial. Hence at \(N=d\), for \(B>1\), a formal null tuple exists with nonzero aggregate spin. This argument **does not** establish failure at \(d+o(d)\). At higher degree the exact dual question has entries \(R_b^{j+\ell+3}\int_0^1 v^{j+\ell+2}H_1(\sqrt v)\,dv\). The stated moment formula is correct: exchanging the integrals in the Airy overlap gives \(4/[\pi(s+1)]\int_0^1t^{2s+2}\sqrt{1-t^2}\,dt\), whose beta integral equals \((2s+2)!/[4^{s+1}(s+1)!(s+2)!(s+1)]\).

## Absolute window leakage, and what remains open

From any fixed nonnull inner square of the lower-band disk to the fixed target disk, the ordinary coefficient estimate propagates polynomial sup norms by at most \(C^{s+1}\) for degree \(s\). If a window is at least \(e^{-C_0d}\) in target supremum while uniformly at most \(e^{-c d\log d}\) on the lower disk, then \((s+1)\log C\ge c d\log d-C_0d\), hence \(s=\Omega(d\log d)\). This excludes a degree-\(O(d)\) **uniform absolute leakage** tactic, not signed cancellation or the existing absorption of exponential leakage. If the lower-window condition includes an optical multiplier, use an inner region where that multiplier has a fixed positive floor; do not infer such a floor at a transfer zero.

A formal null tuple need not equal the full spectra of two admissible positive compact physical sources. Higher jets and actual pose data have not been matched. An approximate aggregate dual may exploit the compact-source factorial bounds and need not recover arbitrary tuples or implement uniform absolute spectral localization. Its coefficient cost and Taylor-scale residual are still unproved; no multi-band quarter-power, exact endpoint, paid phase, minimax, or hardware statement follows. No runs, acquisitions, data access, or repository edits.
