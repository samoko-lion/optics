**New recovery-stage document, independently statically audited; not an original historical byte stream.** Known rational mask family externally qualified reference spectra/Q/η/d uncertainty; actual paid one histogram per design, singular margin and coefficient radius including frozen nominal offset, distinct raw tag/residual/MISS debit. Positive-real count cost optimum only before integer floor, failed sufficient margin not proof of rank deficiency. No exact target invariance.

# Actual counted point-reference confidence for rational masks with spectral and optical guard errors

Analytic donor, pending independent audit. Finite extension of optics_airy_unknown_rational_mask_actual_point_reference_rank_support_and_calibration_error_20261223.md. Specify \(K=D+1\) fixed physically separate point spectrum/pose designs, with a nonsingular **nominal** reference moment matrix. The fixed known reference geometry is a centered square of side p in the calibrated clear Airy family, \(s\in J=[l,u]\subset(0,\infty)\), actual numerator degrees ≤D and real common positive denominator Q. Optical model and mask are common across actual point and science arms; each design's point location/register is known (any calibrated location error may be included in d). The denominator is in a fixed normalization; a simultaneous \(P,Q\) scaling is not separately identified by physical data. True absolute incidence and all misses are counted; no normalization by successful capture. Calibration envelopes below are assumed externally qualified or have a separately stated coverage/cost. Set an envelope to zero for a quantity known exactly.

## 1. Reference operator error before count noise

Let \(\bar \nu_j,\bar Q,\bar\eta,\bar d\) denote the supplied reference spectra, common denominator, admission and chromatic shift. True \(\nu_j,\eta,d,Q\) obey
\[
 \operatorname{TV}(\nu_j,\bar\nu_j)\le\delta_{\nu,j},\quad
 \|Q-\bar Q\|_\infty\le e_Q,\quad
 \|\eta-\bar\eta\|_\infty\le e_\eta,\quad
 \|d-\bar d\|_\infty\le e_d,\qquad
 Q,\bar Q\ge Q_*>0,\quad 0\le\eta,\bar\eta\le1 .
\]
Here TV of probability laws is the sup over measurable sets, half the total variation norm. If a reference uses actual spectral mixture \( \nu_j=\sum_b w_{jb}\nu_{jb}\), with all group laws normalized, a valid TV guard is
\[
 \delta_{\nu,j}:=\min\left\{1,\tfrac12\sum_b|w_{jb}-\bar w_{jb}|+
 \sum_b\bar w_{jb}\operatorname{TV}(\nu_{jb},\bar\nu_{jb})\right\}
\]
(capped by one), by splitting the weight and conditional-law terms. In particular uncertainty in weights only is enough when all within-band spectra are known and fixed. Band totals alone do not bound the second term.

For the common actual and nominal point square captures \(K_j(s),\bar K_j(s)\),
\[
 |K_j(s)-\bar K_j(s)|\le L_{\rm pix} e_d,\qquad
 L_{\rm pix}=2\sqrt2\,p\,\kappa_+^2/(4\pi),\quad \kappa_+=1/l .
\]
Indeed translating the displacement is equivalent to translating a square; its symmetric difference area is bounded by \(2\sqrt2\,p\) times displacement, and each normalized Airy intensity has uniform peak ≤\(\kappa_+^2/(4\pi)\) by its compact Fourier support and \(|H|\le1\). This bound also applies after averaging over a normalized extended source when doing a same-source science comparison. The point capture remains a calibrated optical function, not inferred from the science morphology.

Write \(\bar b_j(s)=\bar\eta(s)\bar K_j(s)/\bar Q(s)\), \(b_j(s)=\eta(s)K_j(s)/Q(s)\), and \(\phi_k(s)=s^k\), \(0\le k\le D\). The true \(A_{jk}=\int \phi_k b_j\,d\nu_j\) and nominal \(\bar A_{jk}=\int\phi_k\bar b_j\,d\bar\nu_j\) satisfy
\[
 |A_{jk}-\bar A_{jk}|\le d_{jk}:=
  \|\phi_k\|_\infty\left[\frac{e_\eta+L_{\rm pix}e_d}{Q_*}
                          +\frac{e_Q}{Q_*^2}\right]
   +\delta_{\nu,j}\operatorname{osc}_J(\phi_k\bar b_j).
\]
Split the integrand and measure errors; for the latter use the oscillation estimate for a normalized signed difference of equal masses. Put \(d_A=(\sum_{j,k}d_{jk}^2)^{1/2}\). This bounds the actual operator 2-norm error. Let \(\bar\sigma=\sigma_{\min}(\bar A)>0\) be certified. Then \(\sigma_{\min}(A)\ge\bar\sigma-d_A\) by the elementary singular variational bound. The condition \(d_A<\bar\sigma\) is a sufficient robust actual-rank guard, not an impossibility statement when it fails. It is basis-dependent, so use the same fixed coefficient basis everywhere.

## 2. Actual counted calibration, coefficient radius, and reference cost

At design j pay for \(N_j\ge1\) true independent point opportunities and observe one actual exhaustive category per opportunity: a labeled HIT, residual HIT, or true pooled MISS. The histogram is a single multinomial at that design. For I unknown tag numerators enumerate the observed raw tag proportions \(\widehat B_{ji}\); their true means are \(B_{ji}=(A p_i)_j\) for the same coefficient vectors \(p_i\) in both arms. Unobserved wavelengths are integrated using the design law, not labeled after the fact. Put \(x=\log(2IK/\omega)\) and \(r_j=\sqrt{x/(2N_j)}\). Hoeffding applied separately to each label indicator and a union bound give \(|\widehat B_{ji}-B_{ji}|\le r_j\) jointly with conditional confidence ≥\(1-\omega\), without any virtual independence between label columns. More generally combine any externally probabilistic envelope event with the count event by a union bound; its own acquisitions or costs are not free and are not included in these point counts.

For \(\widehat p_i=\bar A^{-1}\widehat B_{\cdot i}\), the following coefficient radii are valid on that event:
\[
 \|\widehat p_i-p_i\|_2
 \le \frac{\|r\|_2+d_A P_*}{\bar\sigma},
 \qquad
 \|\widehat p_i-p_i\|_2
 \le \frac{\|r\|_2+d_A\|\widehat p_i\|_2}{\bar\sigma-d_A}
       \quad (d_A<\bar\sigma).
\]
For the first use \(\bar A(\widehat p_i-p_i)=\widehat B_{\cdot i}-B_{\cdot i}+(A-\bar A)p_i\). For the second, use the analogous identity with A and \(\widehat p_i\). One may take a known uniform coefficient cap \(P_*\) from legal \(0\le P_i/Q\le1\): at any \(K\) distinct fixed nodes the values are bounded by \(Q^*=\sup_J\bar Q+e_Q\), so \(P_*=\|V^{-1}\|_2\sqrt K\,Q^*\) with known monomial Vandermonde V. A coefficient ball need not itself describe a legal numerator/residual. Use the legal feasible confidence set, or a known legal nominal \(\bar p_i\) and add its verified distance to the plug-in \(\widehat p_i\) to the radius. If no science span/pivot guard is certified at the chosen nominal point, do not claim that downstream bound.

Actual cost can be accounted for without a random captured-count denominator. Let \(c_j>0\) be a known cost per true point incidence at design j and \(C_{\rm ref}=\sum_j c_j N_j\) (unit cost gives the actual \(\sum N_j\) point opportunities). Before outcomes, a uniform coefficient target radius \(R>0\) for the first certificate is feasible by this argument only with positive statistical slack \(\mu=\bar\sigma R-d_AP_*>0\). Noise requires \(\sum_j 1/N_j\le2\mu^2/x\). In the continuous relaxation the least cost satisfying this sufficient condition is
\[
 C_0=\frac{x}{2\mu^2}\left(\sum_j\sqrt{c_j}\right)^2,
 \qquad
 N_j^{\,0}=\frac{C_0}{(\sum_b\sqrt{c_b})\sqrt{c_j}} .
\]
This follows from Cauchy–Schwarz; it optimizes this scalar certificate only, not estimation risk. Round upward to integer true counts, costing at most \(C_0+\sum_jc_j\), or declare that a fixed budget does not certify the requested radius under this recipe. The systematic term \(d_A P_*\) is a floor for this bound, not a claimed fundamental lower or a reason to rerun identical reference photons indefinitely. All these counts belong to the separately paid point arm; no additional science sample or hardware exposure is obtained by calibrating.

## 3. Explicit raw science debit, after observed calibration

Fix an actually legal frozen nominal mask \( \bar h_i=\bar P_i/\bar Q\) with known coordinates \(\bar p_i\). If \(\rho_i\) is either verified plug-in radius in §2, the bound to this nominal is explicitly \(R_i=\rho_i+\|\widehat p_i-\bar p_i\|_2\); choosing a nominal does not make it confidence-centered. If \(\bar p_i\) is checked to belong to the same coefficient ball of radius \(\rho_i\), then \(R_i\le2\rho_i\). Put \(F_*=\sup_{s\in J}\|(\phi_0(s),\ldots,\phi_D(s))\|_2\). Since \(\bar h_i\in[0,1]\),
\[
 \|h_i-\bar h_i\|_\infty\le\frac{F_*R_i+e_Q}{Q_*}.
\]
In comparing the same admitted science conditional source at the actual and frozen optics, the geometric capture stays between 0 and 1 and its shift difference obeys the same Lipschitz bound. For the fixed independently admitted science spectrum this gives at every registered pose the raw debits
\[
 \begin{split}
 b_i^{\rm sci}&=\min\{1,(F_*R_i+e_Q)/Q_*+e_\eta+L_{\rm pix}e_d\},\\
 b_{\rm res}^{\rm sci}&=\min\{1,\sum_i(F_*R_i+e_Q)/Q_*+e_\eta+L_{\rm pix}e_d\},\\
 b_{\rm MISS}^{\rm sci}&=\min\{1,e_\eta+L_{\rm pix}e_d\}.
 \end{split}
\]
The last has no tag contribution because tag+residual is the ordinary HIT. These are single-world physical model deviations, not independent observations and not a fitted signal/shot error. If two candidates use different admitted calibrations, project both to the **same** frozen nominal operator, and add their debits (once per compared world) to any true raw science discrepancy. Only then invoke an already checked nominal target inverse with its own pivot, span, support, eigenvalue and calibration matching conditions. This applies to a target functional held fixed on the two pre-phase source laws (e.g. the same known incident target weighting), with the projected sources admitted in the nominal class. If the desired target itself changes with uncertain optical gains/spectrum, its definition and any direct target-weight error need a separate guard.

A small reference coefficient tolerance does not ensure exact target membership for every true confluence space: span changes and singular designs may persist. The triangle bound compares to exact fixed nominal hypotheses; it is only an approximate certificate and makes no uniform exact identification claim across changing spans. Failed calibration rank, insufficient external spectral profile knowledge, or failed checked nominal science target guard must be reported as such. No practical dose, hardware, optical computation, or run.
