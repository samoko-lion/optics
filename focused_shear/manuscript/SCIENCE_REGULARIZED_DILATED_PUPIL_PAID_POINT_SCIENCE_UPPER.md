# A separately paid fixed-count shear upper for regularized common-dilation optics

**Reviewed scope:** Two actual independently paid point/science streams, known absolute spectral row weights, common known ACHROMATIC point phase and full support sinc guard, true open patches and countable joint admitted fit; fixed BV example error point(loglog n_p/log n_p)^1/24 + science(loglog n_s/log n_s)^2/9 and bounded joint failure. Rate-preserving schedules not optimal split; separate point cold-start lower is polynomial and not tight.

**Conditional stochastic theorem, no photon prescription or rate optimality.** Use the same bounded-patch deterministic matched-point theorem in optics_dilated_pupil_regularization_capture_floor_transfer_sup_and_shear_modulus_20261223.md, specifically its common-known-phase point calibration with a full-support fixed square-sinc guard. Both inputs below are actual categorical incident experiments, not an assumed noisy measurement of the whole mean field.

## Fixed laws

Take \(n_p\) independently paid true point-reference incidents with the known absolute prewindow spectrum and normalized point-source state, iid uniform registered poses on a fixed bounded patch, and true HIT/MISS (including all losses). Separately take \(n_s\) true science incidents, with known actual \(w_i(s)\) in each exclusive tagged HIT port, true pooled MISS and any residual hit, on its own fixed registered iid uniform pose patch. An all-port ordinary HIT, if used, is a coarsening of the science draw, not another observation stream. The two experiments can be independent, but our good-event composition uses only a union bound. Each patch has a fixed interior fitting square B_p or B_s with known design probability \(\pi_p,\pi_s>0\). Incidents landing outside a fitting square are still counted. No denominator uses realized hits.

Use one shared common-dilated pupil, with fixed support, translation reserve or zero-extended BV/L∞ and positive power bound, real even normalized transfer or independently qualified DC odd-phase control, fixed compact source and positive covariance reserve. The science and point optical state is genuinely common. The target spectral/phase-cross span is the *matched-point* span: \(\tau=\sum_i c_i w_i\), and each coordinate of \(\sum_i c_i w_i d_i\) lies in \(\operatorname{span}\{w_i\}\), with known calibrated bounded coefficients. No change to the deterministic theorem's near-DC support, registration, or exact pupil dilation requirements. The known-chromatic-phase point variant would require a separate near-DC optical modulus; a positive-radius local window alone is not substituted here.

## Construct the empirical forward confidence events

On each fitted square, use the tensor Legendre projection of order m in each axis. Its reproducing kernel \(K_m(x,y)\) satisfies \(K_m(x,x)\le(m+1)^4\). For one row of one stream, \(Y\) is the actual unit indicator from that record, or its deterministic coarse indicator, with \(E[Y\mid X=x]\le v\), the known positive prewindow row mass. Estimate on the fixed square by
\[
 \widehat J(x)=\frac1n\sum_{j=1}^n
   \frac{1_{\{X_j\in B\}}Y_j}{\pi}K_m(x,X_j).
\]
Expectation is the projection because the conditional pose distribution on B is uniform. The unconditional variance per unaveraged kernel term is at most \(v K_m(x,x)/\pi\) and its centered range is at most \(2(m+1)^4/\pi\). Use a fixed Markov mesh with O((m+1)^4) evaluation points and the finite union of tag rows (the mesh is not acquired poses). Uniform compact Fourier support of the actual raw means gives fixed factorial approximation bias, and projection costs at most \((m+1)^2\) in the sup norm. For mesh log factor x the simultaneous radius has form
\[
 R=C\left[(m+1)^2\sqrt{v x/(n\pi)}
      +(m+1)^4x/(n\pi)
      +v(1+(m+1)^2)C_0^{m+1}/(m+1)!\right].
\]
Missing events give zero to positive hit rows and continue to spend full incident count. There is no independence assumption across science tags. Fixed v, π, support and finite row count give \(R=n^{-1/2+o(1)}\) at failure \(n^{-2}\), using a sufficiently large constant times \(\log n/\log\log n\) for m and \(x=O(\log n)\). Equivalently relative positive-row radius \(R/v\) uses effective \(n\pi v\), not the realized catalog count. Zero-mass rows are omitted only when the admitted target span still holds on the remaining rows.

## One physically admitted measurable joint fit

In the product of spaces of continuous raw fields on B_p and B_s take a fixed countable dense family of tuples from exactly the admitted **joint** physical models; associate one admitted pupil/source/shear to every tuple. Separability suffices, without compactness of all model parameters. Minimize the maximum radius-normalized sup discrepancies to the estimated point and science fields, up to additive one, by choosing the first countable candidate within one of the infimum. Sup discrepancies of continuous fields are measurable; the chosen shear is thus measurable and stays in the bounded true bracket. On the event all declared empirical errors are inside their radii, the true model has normalized loss at most one and the chosen model at most two, so their actual raw fields differ by at most three radii in every row. This is not direct analytic continuation of an arbitrary noisy fit, and fitting pupil/support separately in the two streams would not guarantee the same input to the theorem.

## Explicit finite-n certificate, and only a rate-preserving allocation statement

For n sufficiently large write \(b(n)=\log\log n/\log n\), capping bounds in the remaining finite region. If \(\beta\) is a global transfer Hölder exponent and \(\alpha\) its qualified real DC exponent (with residual imaginary control), the deterministic point weak-to-sup step gives \(C b(n_p)^{\beta/[2(3+\beta)]}\); the direct near-DC science sup step gives \(C b(n_s)^{2\beta/(2+\beta)}\). Compose their sum with the matched covariance/shear exponent \(\alpha/(2+\alpha)\). Thus with
\[
 a_p=\frac{\alpha\beta}{2(2+\alpha)(3+\beta)},\qquad
 a_s=\frac{2\alpha\beta}{(2+\alpha)(2+\beta)}
\]
and \(\mathcal D_g\) the physical shear bracket diameter,
\[
 \sup_\theta \sqrt{E_\theta\|\widehat g-g\|^2}
 \le C_p b(n_p)^{a_p}+C_s b(n_s)^{a_s}
       +\mathcal D_g\sqrt{n_p^{-2}+n_s^{-2}} .
\]
This follows by splitting good-event squared error from bounded exceptional squared error. All rates are sufficient and uniform only over the declared fixed geometry, spectral/phase, pupil-regularity and target-conditioning envelope. Under bounded BV amplitude, \(\beta=\alpha=1\), giving \(a_p=1/24,\ a_s=2/9\). Under exact phase/cross row and properly registered fixed independent experiments, no further exposure/read equivalence follows. A clipping or fitting procedure using a different astrophysical target or different apparent capture would not instantiate this theorem.

With total N, equal split already gives the slower \(b(N)^{a_p}\) order, and all fixed positive fractions have that same leading rate. Because this upper is point-limited, a mathematically rate-preserving alternative is \(n_s=\lceil\exp[(\log N)^q]\rceil\), \(a_p/a_s<q<1\), \(n_p=N-n_s\) for large N. Then \(b(n_s)^{a_s}=o(b(N)^{a_p})\), and the bad-event terms are also smaller. For BV the ratio is \(3/16\). This only illustrates the slack of the **particular sufficient proof**; it is not a necessary science/point split, finite-dose optimum, feasible observational schedule, or any claim of fewer physical detector reads. No computation or experiment was performed.
