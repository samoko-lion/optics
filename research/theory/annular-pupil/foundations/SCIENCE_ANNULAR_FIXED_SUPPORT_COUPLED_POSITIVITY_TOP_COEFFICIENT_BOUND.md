> Author-only cancellation-aware necessary condition, independent static PASS. No actual contrast bound without ratio; positivity/simulation HOLD.

> Spectral convention guard: general q requires physical top coefficient sup|f_J^adj/q| with formal DC numerator, or physical q-weighted numerator with physical top coefficient. Fixed q=1 example unaffected.

# A necessary positivity bound for the full coupled polynomial spin lift at fixed support

**Static analytic candidate, no rerun or contrast threshold assertion.** This addresses an important limitation of separate high-derivative norm bounds. It bounds the actual coupled signed spatial perturbation, retaining all derivative cancellations, for a particular class of polynomial Fourier-multiplier witnesses. It is not a universal lower on all source-pair constructions.

Let a common actual spatial support be the disk of radius \(R>0\). At each admitted color \(s\), suppose the physical two conditional probability laws are
\[
 f_s^\pm=f_{*,s}\ \pm\epsilon P_s(-\Delta_x)T\chi,\qquad
 T=\partial_1^2-\partial_2^2,\quad
 P_s(z)=\sum_{m=0}^{J} f_m(s)z^m ,
\]
where \(\chi\) is a fixed smooth compact nonnegative centered unit-mass bump, \(P_s\) is real polynomial in \(z\), and \(\epsilon>0\) is fixed. The actual laws and their signed difference have common disk support; we do not require a particular baseline within it. Nonnegativity and actual unit flux imply \(\|\epsilon P_s(-\Delta)T\chi\|_{\rm var}\le1\), where the norm is total variation mass (one half the difference of two probability laws). This crucially bounds the **entire** signed sum, not its individual derivative terms.

At imaginary angular frequency \(k=iy(1,0)\) with \(y>0\), compact support and that total-variation bound give
\[
 \left|\widehat{\epsilon P_s(-\Delta)T\chi}(iy,0)\right|
 \le e^{Ry}.
\]
Meanwhile the Fourier derivative rule extends to these entire transforms, and
\[
 \widehat{T\chi}(iy,0)=y^2\widehat\chi(iy,0),\qquad
 \widehat\chi(iy,0)=\int e^{y x_1}\chi(x)dx
     \ge e^{y\int x_1\chi}=1
\]
by Jensen, using centered positive unit mass. Hence, without discarding any cancellation among the powers of \(P_s\),
\[
 \epsilon |P_s(-y^2)|\,y^2\le e^{Ry}
 \qquad(y>0).
\tag{1}
\]
This argument does not treat imaginary \(k\) as an observed or physical optical frequency; it is a necessary mathematical inequality from actual positive compact source densities.

Suppose the leading coefficient \(f_J(s)\) is nonzero at a color (otherwise the same statement with that leading coefficient zero is trivial), \(J\ge1\). Fix \(Y>0\); (1) gives \(\epsilon |P_s(z)|\le 4e^{RY}/Y^2\) for every \(z\in[-Y^2,-Y^2/4]\). On this interval of length \(\ell=3Y^2/4\), take \(J+1\) equally spaced real points with spacing \(h=\ell/J\). The exact \(J\)-th finite difference is \(J! h^J f_J(s)\); its absolute value is at most \(2^J\sup|P_s|\) by the alternating binomial sum. Therefore
\[
 \epsilon |f_J(s)|\le\frac{4e^{RY}}{Y^2}
             \frac{2^J}{J!(3Y^2/(4J))^J}.
\]
Take \(Y=(2J+2)/R\) (minimizing \(e^{RY}/Y^{2J+2}\)), and use \(J!\ge(J/\mathrm e)^J\). The resulting necessary bound is
\[
 \boxed{\displaystyle
 \epsilon\,\sup_s|f_J(s)|\le Q_J(R),\qquad
 Q_J(R)=4\exp(2J+2)(8\mathrm e/3)^J
              \left(\frac R{2J+2}\right)^{2J+2}.}
\tag{2}
\]
Use essential supremum if color coefficients are merely measurable. This exponential/factorial-scale penalty at high \(J\) and fixed \(R\) is now a **necessary condition on the fully coupled signed variation**, not the prior separate-derivative sufficient bound. It can be harmless if the highest spectral coefficient is extremely small relative to the desired target DC coefficient; their ratio is the relevant missing witness-specific quantity.

For the exact selected cubic spin lifts under the stipulated known spectrum and normalization \(\tau=A s^3\), only \(f_0\) changes the degree-two spatial moments and unit spin-bump normalization gives the covariance difference
\[
 \Delta\Sigma=4\epsilon A\left(\int s^3 f_0(s)q(s)\,ds\right)
                    \operatorname{diag}(1,-1)
\]
when the conditional multiplier \(P_s\) includes the actual spectral density division, or the equivalent \(4\epsilon A\int s^3 f_0(s)ds\) when the displayed formal adjoint coefficients are defined before dividing by \(q(s)\). In the frozen hard annulus uniform spectrum \(q=1\) there is no distinction, and \(A=4/15,\ \int s^3 f_0=243\). If the selected covariance matrices have common mean/trace and a common positive eigenvalue floor \(\mu_*\), the dimensionless contrast given by this spin magnitude divided by trace (or selected reduced-shear contrast under the isotropic aggregate interpretation) is bounded by a fixed multiple of
\[
 \frac{A\left|\int s^3 f_0\right|\,Q_J(R)}
      {\mu_*\,\sup_s |f_J(s)|}.
\tag{3}
\]
For the signed aligned reduced-shear difference of a radial baseline spin pair, write \(\Sigma_\pm=\mu I\pm d\,\operatorname{diag}(1,-1)\) with \(d=2\epsilon A\int s^3 f_0\); the gap is \(2|d|/(\mu+\sqrt{\mu^2-d^2})\le 2|d|/\mu_*\). Same-trace relative covariance contrast admits an analogous elementary bound. Thus (3) is not simply a statement about enormous raw spatial moments.

**Use and limitation.** To exclude a desired dimensionless contrast such as \(10^{-6}\) for one high-degree witness at a specified reasonable compact radius, one would need an actual lower bound on the top-coefficient/DC ratio \(\sup|f_J|/|\int s^3 f_0|\), the actual degree \(J\) (not a conservative upper ceiling), and the positive target size/tensor bracket. These have not been inferred from the frozen execution or guessed. If a different auxiliary Hermite lift makes its highest coefficient comparatively tiny, (2) may not be restrictive; the preceding separate-derivative norm estimates alone cannot settle this. Equation (2) is invariant under rescaling the entire polynomial \(P_s\) and the reciprocal amplitude. It does not apply unchanged to arbitrary non-polynomial signed differences, spatial factors that are not a common centered nonnegative bump, or derivative operators that are not the specified radial polynomial spin lift. It rules out bypassing the leading-coefficient cost merely by cancellations with lower powers in this class, not the feasibility of all other small-support physical aliases.

No actual coefficients, spectral degree or norm of another witness have been evaluated; the existing frozen illustration is untouched. No parameter sweep, numerical contrast estimate or practical bound follows until the witness-specific ratio and source radius are independently certified.
