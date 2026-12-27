> Independent mathematical and physical static PASS; specified known calibrated hard annulus/target class, no actual run, unknown operator or general pupil result.

# Hard annulus: one cross collar suffices for the exact logarithmic color moment

**Separate author analytical candidate, independent review required.** New sufficiency follows by combining the held physical summed-clear boundary averaging with the earlier analytic cross primitive residue proof. It does not classify log weights outside the stated collar, does not assert an arbitrary nonpolynomial iff, and supplements rather than changes the complete polynomial theorem. No numerical optics, finite-dose or instrument claim.

## 1. Same calibrated physical model, weaker cross collar

Fix known normalized uniformly illuminated real annulus \(D_1-D_\rho\), \(0<\rho<1\). Use \(s\in[L,U]\subset(0,\infty)\), known normalized unit-incidence positive continuous density \(q\), unit efficiency, no chromatic displacement, independent measurable conditional unit laws with common compact spatial support. Ordinary complete actual registered square HIT/MISS field on a nonempty open 2D pose patch. For lower corollaries, use the same broad positive density and support reserves as the audited cubic overlap and touching counterpairs.

Let \(l=(1-\rho)/2,\ u=(1+\rho)/2\), and \(C(y)=A_{1,\rho}(2y)/\pi\) be the actual cross overlap, constant at \(\rho^2\) for \(0\le y\le l\), partial on \((l,u)\), zero for \(y\ge u\). Then the exact normalized optical field determines the first and raw second moments weighted by \(\log(s/s_{\rm ref})\) for a fixed reference unit \(s_{\rm ref}>0\), under the sole additional geometric guard
\[
 \boxed{l/L<u/U}\qquad
 \text{equivalently } U/L<u/l=(1+\rho)/(1-\rho).
\tag{1}
\]
This is the existence of one interval on which every cross overlap is partial. No exposed physical outer-only collar or inner inactive/active collar is required. In particular \(\rho U<L\) is *not* required for this log row.

## 2. Recover the actual cross field, without auxiliary channels

Equality of the complete physical square field on the open patch determines equality of the entire intensity Fourier field by compact-frequency real analyticity and square-factor deconvolution off its zero lines, then continuity. Work on a signed real ray \(t v\), \(|v|=1\), with \(\Phi_s(t)=\int e^{-it v\cdot x}u_s(dx)\) and \(G_j(t)=\int q s^j\Phi_s(t)ds\). Each is entire, uniformly bounded on compact complex sets by the common spatial support.

The earlier independently audited hidden summed-clear proof optics_annular_broad_summed_clear_boundary_split_s3_recovery_20261223.md, §1, applies **for every width**, without imposing the separate collar used later for the cubic. In detail the actual scaled annular field is
\[
 A(t)=(1-\rho^2)\widehat I(tv)
     =Y_{\rm clear}(t)-2Y_c(t),\quad
 Y_{\rm clear}=\int q[H_c(|t|s)+\rho^2H_c(|t|s/\rho)]\Phi_s(t)ds,\quad
 Y_c=\int q C(|t|s)\Phi_s(t)ds .
\]
Near zero the cross field is exactly \(\rho^2G_0(t)\). From the two actual signed central annular analytic germs, their sum gives \(2(1-\rho^2)G_0\) by the clear identity \(h(-z)=2-h(z)\). Thus \(G_0\) is determined entire. Adding \(2\rho^2G_0\) to the positive annular central germ determines the clear-sum analytic function in both right quarter-planes. The arithmetic average of its two boundary lips gives the actual real positive clear-sum field, since for a clear truncated transfer \(H_c(y)=[h(y+i0)+h(y-i0)]/2\) holds for every \(y\ge0\). In particular for \(y>1\) the two continued primitive values are opposite imaginary, starting at their common zero at the extinction. Bounded branch limits on compact real intervals and compact \(s\)-range justify the integral limit. The same source factor \(\Phi_s(t)\) multiplies both lips; one must not replace the average by the real part when the source factor is complex. Repeat in opposite real direction to obtain \(Y_{\rm clear}\) on negative rays. Therefore the actual physical cross field is exactly determined as
\[
 Y_c=(Y_{\rm clear}-A)/2 .
\]
No added clear/cross channel measurement is used, no hidden support separation is assumed. This first step is exact algebraic use of analytic uniqueness, not a stable noisy field subtraction claim.

## 3. One cross-active collar and common log branch

Under (1), take any \(t_*\in(l/L,u/U)\). Every \(t_*s\) lies strictly between \(l\) and \(u\). Therefore in a real neighborhood of \(t_*\), the recovered actual \(Y_c(t)\) is exactly the integral of one analytic partial-overlap branch, with common margins from both edges. Use its analytic continuation in the right upper quadrant \(\Re t>0,\Im t>0,|t|<u/U\) and then toward the punctured small-positive-\(t\) boundary. For each \(s\in[L,U]\), the scaled point \(y=t s\) lies in the analogous quadrant \(|y|<u\), away from the zero and two real threshold singularities, along every compact interior continuation path. Thus the same optical branch, initially physical in the collar, continues for every color without crossing a branch ambiguity. The quadrant is simply connected; choose the roots in the derivative by their positive real partial-overlap values. The spectral integral continues by uniform compact bounds on each compact path, and intersection with the real analytic collar determines this continuation uniquely. This continuation of the analytic partial branch is **not** the saturated physical \(C\) at small real \(t\).

The actual cross chord formula in \(l<y<u\) yields
\[
 C'(y)=-\frac4{\pi y}\sqrt{u^2-y^2}\sqrt{y^2-l^2}.
\]
In the upper quadrant, near zero the first root tends \(u\), the second \(+il\). Consequently the continuing primitive has the common Laurent-log expansion
\[
 C_{\rm cont}(y)=c_{\log}\log y+c_0+c_2y^2+O(y^4),\qquad
 c_{\log}=-4iul/\pi\ne0,\quad
 c_2=-\tfrac{c_{\log}}{4}(u^{-2}+l^{-2}).
\tag{2}
\]
The sign is fixed by this upper-route choice; both branches and their primitive constant \(c_0\) are determined by the known geometry. To verify (2), expand the derivative's product of roots as \(iul[1-\tfrac12(l^{-2}+u^{-2})y^2+O(y^4)]\) and integrate term by term. The same positive-real reference logarithm has \(\log(ts)=\log(t s_{\rm ref})+\log(s/s_{\rm ref})\) along this branch, since \(s>0\). The reference makes the log argument dimensionless.

It follows at small \(t\) on this continued branch that
\[
 \frac{Y_{c,\rm cont}(t)-[c_{\log}\log(t s_{\rm ref})+c_0]G_0(t)}{c_{\log}}
 =G_{\log}(t)+\frac{c_2}{c_{\log}} t^2 G_2(t)+O(t^4),
\quad
 G_{\log}(t)=\int q\log(s/s_{\rm ref})\Phi_s(t)ds .
\tag{3}
\]
After removal of the explicit log term the left has a holomorphic extension near zero; the expansion is uniform over compact \(s\), and the remainder is holomorphic \(O(t^4)\). If a different common primitive constant convention is used, its additive multiple of the already known \(G_0\) is removed. Conditional unit mass makes \(G_2(0)=\int q s^2\) known. Subtract that known quadratic term in (3) before taking first/second jets. This determines \(G_{\log}'(0)=-i\) times the log-weighted directional first moment and \(G_{\log}''(0)\) equal to minus the log-weighted directional second moment. Coordinate and diagonal rays recover the full vector/tensor. Thus (1) suffices for the actual log row. The nonzero logarithmic residue is a property of the continued cross overlap, not a separate observation or a measurable divergent physical field.

## 4. Consequence within the four-row span, not general nonpolynomial classification outside this collar

Combine the just-proved log row under (1) with the audited hard-annular \(1,s\) central observations and strict-separation cubic recovery. Within the specific space
\[
 V_4=\operatorname{span}\{1,s,s^3,\log(s/s_{\rm ref})\}
\]
the exact identifiable raw first/second rows are then all of \(V_4\) if \(\rho U<L\), and exactly \(\operatorname{span}\{1,s,\log(s/s_{\rm ref})\}\) if \(\rho U\ge L\). Indeed in the second case those three rows have just been proved identified, whereas the independently audited actual positive strict-overlap and separately touching \(s^3\) pairs have different cubic moments at equal complete laws. Every row in \(V_4\) with nonzero cubic coefficient consequently fails if the cubic is unknown: subtract the three known moment combinations. For a direct positive covariance interpretation, the existing spin pairs are centered at every color, so the same known log/linear/constant rows cancel in their selected true central covariance difference. First-vector necessity uses their dipole versions with variable color centroids and fixed unweighted aggregate center, not per-color known centers. As in the polynomial theorem, normalize physically nonnegative target weights of known positive mass then center once. These deductions are only within the displayed four-row space, not an asserted extension to arbitrary nonpolynomial target weights or arbitrary conditional priors.

For example \(\rho=1/2\), \(2\le U/L<3\) satisfies (1) but the scaled clear supports touch or overlap. Thus the logarithmic row is exactly identified while the cubic row genuinely is not. At \(U/L=3\) the strict cross-collar margin fails; this proof gives no pure-log identification or nonidentification there or beyond. It is not a necessary geometry test for the log row. The general mixed local annihilator has DC kernel containing \(\log s\), so it alone cannot settle this outside regime. No finite-photon stability, noisy analytic continuation, generic pupil, unknown cutoff/phase, or physical instrument implementation is implied.
