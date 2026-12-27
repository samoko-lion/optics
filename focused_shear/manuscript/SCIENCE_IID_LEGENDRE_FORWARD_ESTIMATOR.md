# Known-phase fixed-pose-domain science: a direct polynomial moment upper

Internal analytic research record, independently cross-checked; human verification unrecorded.

Use the same fixed registered bounded open 2D pose domain \(U\), known normalized cutoff/phase model, and known true incident count \(n\). Each independent trial draws its registered pose uniformly on \(U\) and reports true hit/MISS with raw mean \(J(z)\). The fitting square \(B\subset U\), of half-side \(r\) and known pose mass \(\alpha>0\), is fixed before sampling and is the square used by the deterministic bounded-patch Hölder comparison. All \(n\) trials, including those outside \(B\), are paid. The exact shifts are given, not estimated from point trials.

## Direct empirical polynomial coefficients

Map \(B\) affinely to \([-1,1]^2\); its conditional design is uniform. Let \(\psi_j(t)=\sqrt{2j+1}P_j(t)\), where \(P_j\) is the ordinary Legendre polynomial. Let \(K_m(t,u)\) be the projection kernel of the products \(\psi_j(t_1)\psi_\ell(t_2)\), \(0\le j,\ell\le m\), with respect to this normalized uniform design. For \(t\in[-1,1]^2\),
\[
 K_m(t,t)\le(m+1)^4,\qquad
 {\mathbb E}_{u\mid B}K_m(t,u)^2=K_m(t,t),\qquad
 |K_m(t,u)|\le(m+1)^4 .
\]
These follow from orthonormality, \(|P_j|\le1\) on the real interval, and Cauchy–Schwarz. If \(B_i\) is the hit indicator and \(t_i\) the normalized in-square pose, the estimate
\[
 \widehat J_m(t)=\frac{1}{n\alpha}
               \sum_{i=1}^n \mathbf1_{\{Z_i\in B\}}B_iK_m(t,t_i)
\]
is the direct empirical Legendre moment estimate, unbiased for the tensor projection \(\Pi_mJ\). The denominator is known incident normalization, not the realized in-square sample size or the number of hits.

At any fixed evaluation point \(t\) the unnormalized summand has second moment at most \(\alpha(m+1)^4\) and range at most \(2(m+1)^4\), including zero for trials outside \(B\). For \(m\ge1\) take the deterministic mathematical evaluation grid of spacing \(1/(2m^2)\) on \([-1,1]^2\), with \(G_m=(4m^2+1)^2\) points; **these are not more observed poses**. With \(x=\log(2G_m/\delta)\), Bernstein and a union bound give a simultaneous grid error at most
\[
 b_{n,m,\delta}
  =(m+1)^2\sqrt{\frac{2x}{n\alpha}}
   +\frac{4(m+1)^4x}{3n\alpha}
\]
around \(\Pi_mJ\). The error polynomial has degree at most \(m\) in each coordinate. Coordinatewise Markov inequalities bound each derivative in normalized coordinates by \(m^2\) times its spatial sup. A nearest grid point is within \(1/(4m^2)\) in each coordinate, so the sup error is at most twice its grid maximum. Thus no unknown design regression matrix or stochastic condition-number assumption is used.

## Analytic projection bias and bounded-risk fit

The admissible mean has \(\widehat J(k)=0\) outside \(|k|\le K=\kappa_B\) and \(|\widehat J(k)|\le |Q|\) on the real disk. Taylor-expand \(e^{ik\cdot(z-z_0)}\) around the physical square center \(z_0\) in the Fourier inversion. The real-line remainder and \(|z-z_0|\le\sqrt2 r\) give a real polynomial of total degree at most \(m\) with uniform error bounded by
\[
 E_m=\frac{|Q|K^2}{4\pi}\frac{(\sqrt2 rK)^{m+1}}{(m+1)!}.
\]
It lies in the tensor projection space. The projection maps \(L^\infty\) to itself with norm at most \((m+1)^2\), since the projection kernel's conditional \(L^1\) norm is at most \(\sqrt{K_m(t,t)}\). Thus with probability at least \(1-\delta\),
\[
 \|\widehat J_m-J\|_{\infty,B}\le R_{n,m,\delta}
 :=2b_{n,m,\delta}+[1+(m+1)^2]E_m.
\]
One may clip the estimate to \([0,1]\) after this bound. For sufficiently large \(n\), predeclare \(m=\lceil\log n/\log\log n\rceil\) and \(\delta_n=n^{-2}\). The bias including the projection factor is \(n^{-1+o(1)}\). For fixed pose mass and geometry the stochastic radius, and hence the total upper radius, is
\[
 R_n=O\!\left(\frac{(\log n)^{5/2}}{(\log\log n)^2\sqrt n}\right).
\]

Choose an admitted forward curve within \(R_n\) of the best sup fit to the empirical polynomial. Measurability follows by fixing a countable dense family of admitted continuous forward curves on \(B\), with one associated admitted shear for each, and selecting the first index within positive tolerance of the infimum; the coefficient observations are measurable and the sup distance is continuous in them. On the good event the true and fitted **admitted continuous means** differ by at most \(3R_n\). The audited exact-known-phase, fixed-gap Hölder modulus with exponent \(\beta>0\), at that same square, then bounds the shear error by \(C(3R_n)^\beta\). Return the fitted admitted shear, of compact diameter \(D_g\), so the exceptional squared error contributes at most \(D_g^2 n^{-2}\). The sufficient unconditional worst-case RMSE is
\[
 O(R_n^\beta)+D_g/n=n^{-\beta/2+o(1)}\quad\text{as an upper envelope}.
\]
Here the audited \(\beta\le1/4\), so the exceptional term is smaller. This improves the forward statistical exponent of the Lipschitz histogram without changing the acquisition. It gives no optimality, root-\(n\) shear assertion, noisy-phase or shrinking-gap transfer, or practical dose. No numerical work or optical run.
