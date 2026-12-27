> Independent physical scope/author primary desk note for the separate quadrature-core optical model; not device or priority validation.

# Known complex core coefficient errors: normalized mixed-overlap residual and actual raw probability debit

**Analytic model/calibration scope only.** This follows the ideal quadrature-core physical admission SCIENCE_QUADRATURE_CORE_ACTUAL_PUPIL_NORMALIZATION_PHYSICAL_SCOPE.md. It gives a deterministic forward discrepancy allowance between admitted calibrated pupil states. It is not an exact target threshold under unknown phase, a count/noise inversion guarantee, a real material or hardware design, or an optical run.

## Actual complex coefficient and normalized transfer

The frozen ideal concentric scalar pupil is \(D_1+i\beta D_\rho\), fixed known finite real \(\beta\ne0\) and \(0<\rho<1\). A calibrated actual core coefficient \(\zeta\in\mathbb C\) gives \(D_1+\zeta D_\rho\). Its relative core field is \(1+\zeta\), not \(\zeta\). Keeping the same outer cutoff map and physical ratio, write \(y=s|k|\), \(u=\operatorname{Re}\zeta\), \(H_i(y)=H_c(y/\rho)\), and \(C_\rho(y)\) for the mixed disk overlap divided by \(\pi\). The mixed autocorrelation contributions are now \(2u C_\rho\). Thus the exact shape and power are
\[
 Z_\zeta=1+\rho^2(|\zeta|^2+2u)
         =1-\rho^2+\rho^2|1+\zeta|^2\ge1-\rho^2>0,\qquad
 H_\zeta(y)=\frac{H_c(y)+|\zeta|^2\rho^2 H_i(y)+2u C_\rho(y)}{Z_\zeta}.
\]
The physical incoherent PSF conditional on passage is normalized nonnegative (even if an OTF contribution has a signed coefficient). Its compact outer support is retained. The frozen ideal normalized diagonal sum \(H_0\) uses \(\zeta_0=i\beta\) and \(Z_0=1+\beta^2\rho^2\), with no mixed contribution. A nonzero real coefficient \(u\) restores an actual mixed branch across the inner/outer overlap interval. The scalar normalization changes with it.

Subtracting the ideal sum exactly yields
\[
 H_\zeta-H_0
 =\frac{\rho^2(|\zeta|^2-\beta^2)(H_i-H_0)
        +2u(C_\rho-\rho^2 H_0)}{Z_\zeta}.
\]
Because \(H_i,H_0\in[0,1]\) for the ideal positive diagonal sum and \(0\le C_\rho\le\rho^2\), a global real-frequency bound is
\[
 \sup_{y\ge0}|H_\zeta(y)-H_0(y)|
 \le
 \frac{\rho^2\{\,||\zeta|^2-\beta^2|+2|u|\,\}}{1-\rho^2}.
\]
If an independently supplied calibrated complex field error obeys \(|\zeta-i\beta|\le r\), this is at most
\[
 E_H=\frac{\rho^2 r(2|\beta|+r+2)}{1-\rho^2}.
\]
The same bound applies colorwise under a uniform such bound on the known actual family \(\zeta(s)\), with ideal beta and actual \(\rho,s\) mapping fixed. It covers all actual branch activity/clipping, not just a Taylor interval.

Preferably the calibration refers to the actual core field relative to the outer zone: \(a e^{i\psi}=1+\zeta\). The ideal amplitude and phase are \(a_0=\sqrt{1+\beta^2}\), \(\psi_0=\arg(1+i\beta)\). If known amplitude and phase deviations satisfy \(|a-a_0|\le e_a,\ |\psi-\psi_0|\le e_\psi\) (radians, choose a matched phase branch), then
\[
 |\zeta-i\beta|=|a e^{i\psi}-a_0 e^{i\psi_0}|
 \le e_a+a_0 e_\psi .
\]
Here \(|e^{i\psi}-e^{i\psi_0}|\le|\psi-\psi_0|\). Alternatively if calibrating the added complex coefficient directly rather than the whole core, \(\zeta=\beta' e^{i(\pi/2+\phi)}\) for \(\beta>0\), then the diagonal coefficient error is \(|\beta'^2-\beta^2|\) and mixed coefficient is \(2\operatorname{Re}\zeta=-2\beta'\sin\phi\). An amplitude-only change preserving exact quadrature modifies diagonal weights but creates no mixed term; a phase-axis error generally creates one. In the color-dependent case even pure quadrature amplitude changes may alter the spectral weights used by a fixed-coefficient exact theorem.

## Separate actual scalar gain and raw count law

For passive relative amplitude the actual common scalar factor must obey \(\gamma_\zeta\le1/\max(1,|1+\zeta|)\), at every admitted color. Its uniform-disc pre-pupil transmission factor is \(\gamma_\zeta^2 Z_\zeta\le1\), independent of the post-normalized spatial shape convention. If the same scalar \(\gamma\) is used and is legal in both states, the difference of these bare power fractions is at most \(\gamma^2\rho^2(||\zeta|^2-\beta^2|+2|u|)\); if the scalars differ, compare their actual products. Additional losses, spectrum and incidence-plane accounting determine the actual known prewindow survival \(\eta_\zeta(s)\) separately. A unit-admitted conditional optical state is not equal incident power at the upstream entrance.

For a common admitted compact conditional unit source law, common cutoff map and actual registered square Q, compare known nominal and actual kernels and their actual known/bounded true-incidence survival functions \(\eta_0,\eta_\zeta\in[0,1]\). The normalized transfer error is compactly supported on the common physical angular-frequency disk \(|k|\le\kappa_{\max}=1/L\); the square Fourier multiplier is bounded by \(|Q|\). Source characteristic magnitude is at most one. Absolute inverse Fourier integration therefore bounds the conditional capture probability difference by
\[
 |J_{\zeta,s}(p)-J_{0,s}(p)|
 \le C_Q E_H,\qquad C_Q=\frac{|Q|\kappa_{\max}^2}{4\pi}
\]
uniformly on the stipulated real pose domain (indeed this forward bound does not grow with p). The actual unconditioned HIT probabilities then obey
\[
 |p_{H,\zeta}(p)-p_{H,0}(p)|
 \le C_Q E_H\int\eta_\zeta\,d\nu + \int|\eta_\zeta-\eta_0|d\nu .
\]
This uses the decomposition of their difference into the actual-gain-weighted kernel error and the scalar gain error multiplied by a conditional nominal capture in [0,1]. True pooled MISS changes by the negative amount. The bound compares the **same** conditional source with a deterministic calibrated operator mismatch, not a pair of different unknown source morphologies or postselected captured hits. Color-only known routing could be included as the actual additional bounded row weight under its own common-state kernel assumption; no device route is assumed.

This permits a rigorous deterministic raw-operator allowance if the actual gain and complex field residuals are independently bounded at the declared true plane and registered aperture. It does not say that a small forward error allows the ideal exact threshold to transfer, because exact identifiability is a property of a fixed known operator and the conditioning problem is separate. With actual nonzero \(u\) one would need to admit the real mixed branch in the known operator proof; with unknown \(u\) there is an unknown operator nuisance. A separately established nominal inverse modulus for a specified known model could use a supplied raw discrepancy allowance, not assume the nominal field exactly equals the actual. No numerical tolerance, physical fabrication feasibility, count guarantee or survey calibration follows. No run.
