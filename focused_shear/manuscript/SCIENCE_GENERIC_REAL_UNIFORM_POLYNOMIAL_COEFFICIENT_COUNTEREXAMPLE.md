# Polynomial counterexample: real uniform convergence does not give Taylor-coefficient convergence

Generic analysis only, 2026-12-24. One elementary counterexample complementing the preceding Banach-valued uniform-complex-bound lemma. No optical analogy, statistical inference, data or execution.

For integers \(n\ge1\) let the entire scalar polynomial be
\[
                    p_n(z)=\sqrt n\,z(1-z)^n .
\]
On the fixed **closed real interval [0,1], including zero**, the derivative of \(t(1-t)^n\) is \((1-t)^{n-1}(1-(n+1)t)\). Hence its maximum is attained at \(1/(n+1)\), and
\[
 \sup_{0\le t\le1}|p_n(t)|
 =\frac{\sqrt n}{n+1}\left(\frac n{n+1}\right)^n
 \le\frac{\sqrt n}{n+1}\longrightarrow0.
\]
Thus the polynomials converge uniformly, in particular strongly in every finite \(L^p\) on this real interval, to zero. Nevertheless their coefficient of z is \(p_n'(0)=\sqrt n\), which diverges, not merely fails to equal the derivative of the limit. Their constant term is zero throughout.

The omitted common complex-disk bound is genuinely absent: at any fixed negative real point \(-a\), \(a>0\), one has \(|p_n(-a)|=\sqrt n\,a(1+a)^n\to\infty\). Every complex disk about zero contains such a point and thus fails uniform local boundedness for this family. Real uniform convergence, even at the expansion center, does not imply the complex bounds needed for the preceding coefficient-extraction lemma. No other claim.
