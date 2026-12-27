# Close fixed Airy cutoffs: a limit of worst-root scalar-filter leakage control

**Reviewed scope:** Worst-root uniform scalar-filter overlap device fails at ratio≥sqrt(8/9), not the actual null roots or minimax. Strict a>8/9 gives absolute overlap limitation, larger degree only under W^(1−λ)q<1 for the complete t^L p₂ high-sign-factor (+ bounded bridge).

New static analytic limitation subsequently independently reviewed. It deliberately concerns a **comparison method**, not the true moment nullspace or minimax risk. The moderate-gap lower controls overlap by bounding the high-band leakage against its own retained positive integral uniformly over the possible low-band sign roots. This note proves that for near-colliding fixed cutoffs, replacing the monomial filter by an arbitrary scalar polynomial of the same degree budget cannot make that worst-root pointwise comparison work. It also yields a corresponding absolute-integral limitation in a specified subclass. Actual signed cancellations and actual null-solution root distributions are not bounded here.

## 1. Exact exterior polynomial estimate

Use the two-band radial variable \(t=|k|^2/\kappa_+^2\in[0,1]\), with low cutoff \(a=(\kappa_-/\kappa_+)^2\). Distinguish a leakage interval [0,b] and a retained witness c, with \(0<a<b<c<1\). Let \(s=m-1\) and choose s **distinct** low sign roots \(r_i\in(0,a)\). These really are possible sign patterns of an admissible low degree-m polynomial after subtracting its value at zero: \(p_1^0(t)=t\prod_i(t-r_i)\) is such a polynomial with \(p_1^0(0)=0\). No claim is made that this polynomial is part of any actual moment-null pair. For a filter F of degree at most L let
\[
 V_1(t)=\prod_i(t-r_i),\qquad G(t)=F(t)V_1(t).
\]

On a test interval \([0,\ell]\) with \(\ell<r_i<c\), write \(x(z)=2z/\ell-1\) and
\[
 w(z)=x(z)+\sqrt{x(z)^2-1}>1
 \quad\text{for real }z>\ell.
\]
The polynomial in the reciprocal complex coordinate \(\zeta\)
\[
 h(\zeta)=\zeta^{s+L}G\!\left(\frac{\ell}{4}(\zeta+\zeta^{-1}+2)\right)
\]
has no pole at zero because \(\deg G\le s+L\). On \(|\zeta|=1\), its absolute value is at most \(\|G\|_{\infty,[0,\ell]}\). Each low root gives a zero at \(\zeta_i=1/w(r_i)\in(0,1)\). Divide by the finite Blaschke factors \((\zeta-\zeta_i)/(1-\zeta_i\zeta)\); the quotient is holomorphic in the disk, removable at the specified zeros, and has unchanged boundary modulus. The maximum principle at \(1/w(c)\) therefore gives
\[
 |G(c)|\le \|G\|_{\infty,[0,\ell]}\,w(c)^{s+L}
 \prod_{i=1}^s\frac{w(c)-w(r_i)}{w(c)w(r_i)-1}.
 \tag{1}
\]
This is deterministic and independent of the coefficients of F; F may be chosen after seeing the low roots. If \(G(c)=0\) then the chosen retained anchor simply does not supply positive comparison, rather than passing a normalization test.

## 2. The exact 8/9 squared-ratio barrier for a uniform pointwise comparison

Choose \(\ell=2c/3\), so \(W=w(c)=2+\sqrt3\) and \(W+W^{-1}=4\). For \(r_i/c>8/9\) one has \(x(r_i)=3r_i/c-1>5/3\) and \(w(r_i)>3\). The single-root factor in (1) decreases strictly with \(w(r_i)\), and at 3 it equals \(1/W^2\) because \(W^2(W-3)=3W-1\). Thus, if \(a/c>8/9\), choose all roots distinct inside a fixed small interval near a and strictly above \(8c/9\). There is a fixed \(q<1\) such that every factor times \(W^2\) is at most q. Since \([0,2c/3]\subset[0,b]\), for \(L\le m=s+1\) it follows that
\[
 |F(c)V_1(c)| \le W q^{\,m-1}\sup_{0\le t\le b}|F(t)V_1(t)|.
 \tag{2}
\]
A uniform pointwise suppression of the reverse ratio by a factor exponentially small in m is therefore impossible for these allowed root configurations, for **any** scalar filter of degree at most m. This is not merely a failure of \(t^L\). A fixed-degree bridge or sign polynomial used additionally changes at most a fixed factor in (1).

In particular cutoff ratios \(\kappa_-/\kappa_+\ge\sqrt{8/9}\) satisfy this obstruction at every fixed \(c\in(a,1)\). At equality \(a=8/9\) the constants are not uniform as \(c\uparrow1\), and the retained optical floor at the cutoff endpoint is not positive. Ratios 0.95 through 0.999 are strictly inside the obstructed regime. For context, the previous successful sufficient condition based on the monomial/rootwise guard worked below the ratio \(\sqrt{2(\sqrt2-1)}\). Neither threshold is an experiment-optimal crossover: the interval between the two is unresolved by these comparisons, and a true lower via another mechanism could exist at any larger fixed ratio.

The value 8/9 is the best sufficient obstruction produced by this particular one-interval Blaschke bound with \(L\le m\). For \(\ell=\eta c\), the criterion for \(w(r_i)>w(c)+w(c)^{-1}-1\) is \(r_i/c>1-\eta(1-\eta)/(4-3\eta)\), minimized at \(\eta=2/3\). This is an optimization of the bound, not of physical radial moment systems.

## 3. Absolute integral version, and why it is still not a lower impossibility

For fixed \(a>8/9\), take all low sign roots \(r_i\) in a fixed interval \([r_*,a)\) with \(r_*>8/9\). For **every** c in [b,1], \(r_i/c\ge r_*\) and \(r_i<c\). Thus the same fixed \(q<1\) works uniformly in (1) and \([0,2c/3]\subset[0,2/3]\subset[0,b]\). It follows that
\[
 \|G\|_{\infty,[b,1]}
 \le W^{L-s}q^s\|G\|_{\infty,[0,2/3]} . \tag{4}
\]
The radial high Airy weight \(w_+(t)=t^2 H_{\kappa_+}(\kappa_+\sqrt t)\widehat\chi(\kappa_+\sqrt t)\) satisfies \(w_+(t)\ge c_1t^2\) on [0,2/3] and is bounded on [b,1] under the same compact positive bump reserve (\(\widehat\chi\ge1/2\) on the passband).

A polynomial of degree O(m) has a derivative sup on [0,2/3] at most \(C m^3\) times its own sup there: expand in Chebyshev polynomials on that interval; each Chebyshev coefficient is bounded by twice the sup, and the kth Chebyshev derivative sup is at most \(Ck^2\) by the sine-angle identity. Therefore around a maximizer, including the one-sided boundary case, there is an interval of length at least \(c m^{-3}\) with |G| at least half its sup. The \(t^2\) weight on such an interval costs at worst its integral adjacent to zero, at least \(c m^{-9}\). In consequence
\[
 \int_0^b |G|w_+\ge c m^{-9}\|G\|_{\infty,[0,2/3]},
 \qquad
 \int_b^1 |G|w_+\le C W^{L-s}q^s\|G\|_{\infty,[0,2/3]}.
\]
If \(G\ne0\) and \(L\le m\), this makes the absolute overlap exponentially larger than the retained high integral, not smaller, in these allowed worst-root configurations. If one folds into F also the high sign factors of the earlier construction, the degree becomes at most \((2-\lambda)m+O(1)\) for high localization degree \(\lceil\lambda m\rceil\); the same absolute comparison fails when \(\lambda\) is sufficiently close to one that \(W^{1-\lambda}q<1\).

The obstruction is only to **root-uniform** domination of absolute leakage by high retained energy. Neither the sign of the actual leakage integral nor the root distribution forced by simultaneous Airy moments is controlled here. In particular, a genuinely coupled signed moment proof might exclude these adverse low roots, or exploit cancellation within their overlap; this note does not establish that any true moment-null pair has the bad roots, and does not rule out improved exponents, reach a sharp crossover, or manufacture a calibration alias. Known phases, true compact sources and the actual aperture remain as in the prior model; no new experiment or adaptive rate is inferred here. Static proof only: no data, searches, numerical/optical runs, or repository action.
