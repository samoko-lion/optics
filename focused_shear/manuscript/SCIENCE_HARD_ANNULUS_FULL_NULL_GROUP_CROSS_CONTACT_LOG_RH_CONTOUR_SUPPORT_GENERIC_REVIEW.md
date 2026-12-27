# Independent Response check: entire remainder contour support (§4, equation 18 only)

**PASS, generic one-dimensional Fourier analysis.** Reviewed only the contour step following (18) in SCIENCE_HARD_ANNULUS_FULL_NULL_GROUP_CROSS_CONTACT_LOG_RH_COMPLETION.md. The entire nature of W and the stated global bound are hypotheses of this check, not independently derived from optical/RH equations.

If \(W\) is entire with \(|W(z)|\le C(1+|z|^2)^{-1}e^{R|\Im z|}\), then \(W\in L^1(\mathbb R)\), and
\[
          w(x)=\frac1{2\pi}\int_{\mathbb R}W(t)e^{itx}\,dt
\]
is continuous by dominated convergence. For \(x>R\) and fixed \(y>0\), apply Cauchy's theorem to the entire integrand \(W(z)e^{izx}\) on the rectangle with vertices \(\pm T,\pm T+iy\). On each vertical side \(z=\pm T+i\eta\), \(0\le\eta\le y\), its modulus is at most \(C e^{-(x-R)\eta}/(1+T^2+\eta^2)\le C/(1+T^2)\), so the vertical integrals tend to zero as \(T\to\infty\) at fixed y. Both horizontal integrals converge absolutely. Hence
\[
 |w(x)|\le\frac{C}{2\pi}e^{-(x-R)y}
                       \int_{\mathbb R}\frac{dt}{1+t^2+y^2}
       =\frac{C e^{-(x-R)y}}{2\sqrt{1+y^2}}.
\]
Let y→∞ to get w(x)=0 for x>R. For x<−R shift down instead; the factor is \(e^{(R+x)y}\) and vanishes in the limit. Thus w is continuous, supported on [−R,R] and integrable. (Continuity also fixes zero boundary values.) With the forward convention \(\widehat w(t)=\int_{\mathbb R}w(x)e^{-itx}dx\), standard integrable Fourier inversion gives \(\widehat w=W\) on the real line, first a.e. then everywhere by continuity. Compact support of w gives an entire Fourier extension that agrees with W by the identity theorem, if this extension is needed. The factor \(1/(2\pi)\), sign, and horizontal integral denominator are correct.

This is a one-dimensional directional statement: if the bound concerns a unit spatial ray with R its projection-support radius, x is that scalar projected coordinate. The estimate uses the stated directional exponential type (for a nonunit parameterization the type must be scaled accordingly). This creates a possibly complex signed continuous remainder, not a positive unit probability, a simultaneous two-dimensional compact spatial preimage consistent across all directions, or an additional recorded component. It applies to each direction/entire scalar factor satisfying the same bound separately. No assertion of the antecedent W bound, global RH compatibility, optical realization, covariance, or statistical inference checked. No correction to the contour step.
