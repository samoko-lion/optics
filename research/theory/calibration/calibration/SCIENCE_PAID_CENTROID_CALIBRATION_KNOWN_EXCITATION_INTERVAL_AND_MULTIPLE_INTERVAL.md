**New recovery-stage document, independently statically audited; not an original historical byte stream.** Actual selected sign/count finite-mode law. Known nonzero excitation calibrated slope with matched finite max terms and exact leading deterministic split; unknown excitation interval attained target floor; multiple independent Cartesian box refs worst floor best single, true joint constraint can remove. Separate paid science/reference counts and variance-proxy objective; no arbitrary optical, adaptive or physical split claim.

# Interval-calibrated reference excitation: exact ambiguity and paid margin

**Same finite-mode sign/count experiment, not imaging or apparatus.** Each true incident produces a signed bounded true-centroid read on HIT or one true MISS. Known row mass p and sign scale R, common unknown selector slope \(\alpha\in[a,A]\) with \(0<a\le A\), science target \(\theta\in[-\Theta,\Theta]\), \(\Theta>0\), and reference excitation \(c\in I=[c_-,c_+]\) are otherwise rectangular. Science and reference streams are independently paid at fixed true \(n_s,n_c\), with common actual spectral weight family \(u=p+\alpha\varphi\) and identified zero base. All displayed parameter values satisfy the prior physical selector and strict sign-probability guards. The interval represents actual indistinguishable allowed alternatives given the supplied external calibration record; if the raw calibration record itself distinguishes values of c, it is extra data and must not be replaced by this lower-bound model.

Per stream the sign/HIT category probabilities are \((p\pm x/R)/2\) with true MISS \(1-p\), where \(x=\alpha\theta\) for science and \(y=\alpha c\) for reference. Thus the independent product record, even at arbitrarily high counts in both streams, identifies only the two products \((x,y)\). Both streams are required to speak of their individual exact product laws; a stream with zero budget supplies no new product.

## 1. Exact identified set and attained global floor

For a feasible pair \((x,y)\), set
\[
 \mathcal A(x,y)=[a,A]\cap[|x|/\Theta,\infty)
                 \cap\{v>0:y/v\in I\}.
\]
This is a nonempty closed interval. For \(y=0\) the last condition is vacuous iff \(0\in I\), otherwise there is no feasible state. For \(y\ne0\) restrict I to the sign of y and let \([\ell,h]\) denote its nonnegative absolute endpoints, admitting \(\ell=0\) as a limit if the interval meets zero; intersect with \([|y|/h,|y|/\ell]\) and interpret upper endpoint \(+\infty\) when \(\ell=0\). The exact target identified set is \(\{x/v:v\in\mathcal A(x,y)\}\), with both endpoints in the admitted rectangle. It is a singleton when \(x=0\) or the slope fiber is a singleton. Thus exact identification at some products need not imply uniform identification.

Write \(r_0=A/a\). If I is one-signed and bounded away from zero, with absolute endpoints \(0<\ell\le h\), put \(r=\min(r_0,h/\ell)\); if \(0\in I\), put \(r=r_0\). The exact largest target diameter and worst noiseless minimax RMSE are
\[
 W_\infty=\Theta(1-1/r),\qquad F=\tfrac12W_\infty .
\]
Indeed any two slopes with equal reference product have ratio at most r (unless the reference product is zero, in which case its only usable cap is \(r_0\)); two science targets with the same nonzero product then obey the same sign and reciprocal ratio, giving gap at most \(\Theta(1-1/r)\). To attain it choose slopes a and ar, and targets \(\Theta,\Theta/r\); on a one-signed interval choose calibrator magnitudes \(r\ell,\ell\) with its common sign, whereas if I contains zero choose c=0 in both worlds. These give identical true MISS and actual whole sign laws in both paid streams, for every pair of budgets. The two target values give minimax RMSE at least half their gap by averaging squared losses on the common law; this is not a lower from an uncalibrated optical image. Given exact products the midpoint of each identified interval attains the global F. Uniform exact identification is equivalent to \(r=1\): a known slope or a singleton nonzero excitation; a singleton zero excitation cannot remove a nontrivial slope uncertainty.

If \(h/\ell\ge r_0\), or I includes zero, the exact worst floor equals the science-only floor \(F_0=\Theta(1-a/A)/2\). A paid reference can still narrow certain nonzero-product fibers but cannot reduce the worst-case floor compared with ignoring it. A fixed nonzero lever of known relative width improves this worst floor only when the relative excitation interval is narrower than the prior slope ratio. All assertions are target \(\theta\) statements in the admitted finite mode.

## 2. Finite paid estimate that approaches the **exact** floor

First assume a one-signed interval bounded away from zero, and flip the reference sign to work with \(0<\ell\le c\le h\). Define two noiseless decoder endpoints using
\[
 L(y)=\max(a,y/h),\qquad U(y)=\min(A,y/\ell),\qquad
 G(x,y)=\tfrac12\!\left[\operatorname{clip}_{[-\Theta,\Theta]}(x/L(y))
                       +\operatorname{clip}_{[-\Theta,\Theta]}(x/U(y))\right].
\]
On feasible products this is exactly the target-fiber midpoint, because clipping the extreme quotients imposes the remaining target constraint. For noisy inputs first clip y to \([a\ell,Ah]\); this never increases its error and always gives \(L\le U\). Clipping the output quotients bounds sensitivity even for an unusually large noisy x. For any fixed \(x\) and slope \(v\ge a\), \(v\mapsto\operatorname{clip}(x/v)\) has Lipschitz constant \(\Theta/a\): on its unsaturated branches the derivative has magnitude \(|x|/v^2\le\Theta/v\), and on saturated branches it is zero. Each quotient is \(1/a\)-Lipschitz in x. Since \(L(y),U(y)\) are \(1/h,1/\ell\)-Lipschitz, the common decoder obeys
\[
 |G(\hat x,\hat y)-G(x,y)|
 \le |\hat x-x|/a
     +\frac{\Theta}{2a}(1/\ell+1/h)|\hat y-y|
\]
when using the clip on the noisy y.

Use the respective raw incident means of \(R W\,1_{\rm HIT}\) as \(\hat x,\hat y\) (sign-flipped for a negative reference). The exact mean in each stream is its product, and its variance is at most \(pR^2/n_s\) or \(pR^2/n_c\), including all-miss records. With both counts positive this gives the uniform bounds
\[
 F\ \le\ \mathfrak R(n_s,n_c)
 \ \le\ \min\!\left\{\Theta,\ F+
       \frac{R\sqrt p}{a\sqrt{n_s}}
        +\frac{R\sqrt p\,\Theta}{2a\sqrt{n_c}}\,(1/\ell+1/h)\right\}.
\]
Here \(\mathfrak R\) is minimax RMSE; the lower is the exact equal-law pair, not an asymptotic approximation. The upper follows by pointwise mid-fiber error at most F and Minkowski with both paid product errors; independence is part of the modeled likelihood but is not used to add an optimistic variance cancellation to this bound. If reference cannot improve the worst floor (\(r=r_0\)), the science-only midpoint \(G_0(x)=\frac12[\operatorname{clip}(x/a)+\operatorname{clip}(x/A)]\) instead gives RMSE at most \(F_0+R\sqrt p/(a\sqrt{n_s})\), with no reference cost and regardless of whether I includes zero. The same science-only option is always available if better at a given finite budget. If only reference is paid, the unknown science mode remains unconstrained and the midpoint worst RMSE is \(\Theta\).

## 3. What an allocation can and cannot purchase

For the one-signed reference-improving case, write \(g_s=R\sqrt p/a\) and \(g_c=R\sqrt p\,\Theta(1/\ell+1/h)/(2a)\). Relative to a desired RMSE tolerance \(\epsilon\), first test the irreducible margin: \(\epsilon<F\) is impossible even with exact products; if \(\epsilon>F\), a finite sufficient budget should purchase only the slack \(\epsilon-F\). At fixed total N, the continuous allocation for the displayed conservative additive bound is \(n_c/n_s=(g_c/g_s)^{2/3}\), and its excess over F is \((g_s^{2/3}+g_c^{2/3})^{3/2}/\sqrt N\). Use positive integer ceilings on the chosen sufficient counts, or evaluate the exact bound for nearby integers. The case \(\epsilon=F\) is not certified by this finite upper. This is an optimizer of a sufficient bound, **not** an exact finite-sample optimal division or a lower on how fast statistical excess above F must vanish. The known-excitation optimization uses a different zero-floor objective; do not import its constant here. For \(\ell\downarrow0\) the displayed stable reference inversion weakens, and it is legitimate to choose the science-only bound.

Extra reference or science counts do not shrink a fixed same-law excitation interval. A separately informative source-excitation calibration that narrows the actual interval (and maintains the same true admitted spectrum/selector state) is a different experiment with its own cost and coverage. An interval quoted merely as a conservative confidence statement does not by itself establish that the endpoint worlds have the same metadata law, so it supports the upper on its event but not automatically the equal-law lower. No hardware, optics run, example dose or data.
