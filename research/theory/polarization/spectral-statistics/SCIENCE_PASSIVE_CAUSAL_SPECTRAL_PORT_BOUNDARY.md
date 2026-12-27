# Equal-spatial-kernel spectral labels: passive causal realizability and a compact-band obstruction

**Reviewed scope:** Pointwise ideal exact probability rows differ from finite square globally lossless analytic causal U; rational inverse powers/exact required span cannot be globally realized in that explicitly closed class. Open column/other frequency model separate; rational approximation with stable factors/cascade, true equal spatial/time acceptance remains separate. No actual hardware impossibility based merely on finite band.

**Analytic apparatus boundary, not a device claim.** A frequency-preserving transfer acts on finitely many traveling-wave port modes, with one occupied input and the same spatial and polarization kernel in every routed output. Use the \(e^{izt}\) transfer convention (a positive delay gives \(e^{iz\tau}\), bounded for \(\Im z>0\)); \(z=\omega\) on the real frequency boundary. The ideal clear-pupil inverse cutoff s is proportional to the inverse positive physical angular frequency on the admitted band. No pulse experiment, hardware choice, reciprocity, material model, or instrument calibration is assumed.

## 1. Algebraic and observation-law baseline

For fixed frequency, any specified probabilities \(h_j(\omega)\ge0\), \(\sum_j h_j=1\), define a unit vector \((\sqrt{h_j}e^{i\phi_j})_j\) and hence the first column of some unitary. A strictly positive smooth family on an interval can be made a smooth pointwise unitary, for instance two ordinary rotations: route \(h_1\) to the first output and route \(h_2/(1-h_1)\) of the residual to the second. This is not yet a causal frequency function.

Precisely the equal-kernel model used by the theorem is a port transformation independent of transverse mode, position, polarization and other latent source state, acting as a scalar coefficient on the same registered spatial field at each admitted frequency. Phase may depend on frequency and port without affecting steady-state integrated intensity, but does not justify equal temporal gating for a variable source: the stated mark law assumes that any delay/window differences are absent or independently absorbed into the same established acceptance kernel. Spatially varying coating, angle-dependent splitter response, differential PSF, relative geometry, polarization sensitivity, port-specific loss or readout censoring are separate errors, not hidden inside \(h_j\).

Per true incident photon at pose x, the exclusive probabilities are
\[
 P(\mathrm{HIT}_j|x)=\int h_j(\omega)\,p_{\rm square}(x\mid\omega)\,\nu(d\omega),\qquad
 P(\mathrm{MISS}|x)=1-\sum_j P(\mathrm{HIT}_j|x).
\]
The residual hit category is counted, not discarded or duplicated. In the lossless case the sum recovers the original raw untagged hit. Photon allocation is still one trial per incident, not n on every port. A changed spatial/temporal kernel cannot be repaired just by knowing the scalar passband. This argument does not equate port outputs with matched detector reads, dark noise or measurement cost.

## 2. Exact obstruction for a finite globally lossless causal square scattering matrix

The explicit class for this obstruction is a **finite square** \(U(z)\), entrywise bounded analytic in the upper half-plane, with unitary boundary values a.e. on the **whole real frequency line**. It is a closed lossless causal scattering idealization with a fixed finite port basis. Band-only passivity or an unknown offband channel dimension is not the same assumption.

Let \(D=\det U\); it is bounded analytic and not identically zero since \(|D|=1\) at the real boundary. The detected output power for input 1 is
\[
 h_j(\omega)=|U_{j1}(\omega)|^2
 =\frac{U_{j1}(\omega)\,\operatorname{adj}(U(\omega))_{1j}}{D(\omega)}
\]
a.e. on the real line. In fact each row's power, or the sum of finitely many powers for grouped outputs, is a ratio of bounded analytic functions. This uses exact full unitarity, not a real-analytic assumption on \(h_j\).

If \(h_j\) equals rational \(R=P/Q\) a.e. on a nontrivial real band away from its poles, then \(Q U_{j1}\operatorname{adj}(U)_{1j}-P D\) has zero boundary values on a set of positive measure. Divide by \((z+i)^M\) with M large enough to make the whole expression bounded analytic; Hardy boundary uniqueness makes it identically zero. For completeness, the bounded analytic uniqueness follows after mapping to the disk and moving a nonzero interior value to the origin: the mean of log modulus there is bounded below by its value at the origin, while boundary vanishing on a positive-measure set forces its negative part integral to diverge by Fatou. Thus the equality to \(R\) holds a.e. globally where Q does not vanish.

For \(s=\omega_*/\omega\) on the band (any fixed unit constant \(\omega_*>0\)), the desired rows proportional to \(s^2,s^4\), with or without bounded affine offsets, diverge in magnitude at real zero when their nonconstant coefficient is nonzero. Exact equality on a finite admitted band is therefore impossible in this class, regardless of the smoothness or order of U. Moreover no **finite** collection of such globally unitary output powers can provide the exact DC identity \(s^2\) or \(s^4\) in \(\mathrm{span}\{1,s,h_j,s h_j\}\) on a set of positive measure. Clear denominators including D and \(\omega\) and apply the same uniqueness to the asserted identity. The right-hand side, continued as a boundary expression, is \(O(1+|\omega|^{-1})\) near zero because all probabilities are in [0,1]; neither polynomial can agree there. This denies that exact *particular DC moment construction* in this class, not other full-field identification by a different tag, a different target or changed laws.

An extra finite set of unobserved outputs does not avoid the proof if the complete scattering remains square/analytic and globally unitary: every finite grouped probability still has the adjugate identity. By contrast if unitarity is true only on the considered band, outside it the adjugate need not represent conjugate amplitudes, so the global probability contradiction is unavailable. No blanket impossibility for an actual optical band, open systems, time-dependent switches, or infinite-mode dilations follows from this theorem.

## 3. Exact one-input causal column, and constructive approximation by finite lossless ports

The physical role of full square completion is substantive. With only a **single-input-output column** required, extend strictly positive \(h_j\) from the compact band to bounded positive probabilities on the whole real line with exact sum one. In disk coordinates one may take outer scalar amplitudes with log boundary modulus \(\tfrac12\log h_j\): exponentiate its analytic Poisson extension with harmonic conjugate. Their squared boundary moduli equal \(h_j\) and sum to one. The column is bounded analytic and contractive inside because \(|f_j|^2\le P h_j\) by Jensen and hence the sum is ≤1, and the boundary map preserves total energy for that occupied input. This does not supply the other input columns of a finite globally unitary device; the preceding obstruction says such a completion cannot retain those exact polynomial rows. If real impulse responses are desired, choose even real probability extensions and the compatible outer phase convention.

For **arbitrarily accurate approximation** inside the closed finite-port causal class, there is an explicit mathematical two-stage construction with strict probability slack. Approximate the desired two scalar rotation probabilities \(t_1=h_1\) and \(t_2=h_2/(1-h_1)\) on the compact positive band. Take a fixed \(\Omega>0\) and \(v=\omega^2/(\omega^2+\Omega^2)\); this is one-to-one on the positive admitted band. Extend \(t_i(v)\) continuously to [0,1] within its strict margin, for example by keeping endpoint values constant outside the admitted range. Bernstein polynomials approximate uniformly and preserve the entire probability range as convex hulls of their sampled values. Thus the resulting \(t_i(\omega)\) are even rational, uniformly bounded away from 0 and 1 on the whole real line, with finite positive limits at infinity.

For each such rational t choose scalar rational \(f,g\), analytic bounded in the upper plane, with boundary powers t and \(1-t\). Rational spectral factors exist directly: in the right-half-plane Laplace coordinate \(p=-iz\), split zeros and poles of the resulting even real rational functions between reflected half-planes, choose stable factors with the left-half-plane roots and real coefficients by pairing conjugates, and normalize at zero. The strict margins exclude imaginary-axis zero or poles, and finite nonzero limits at infinity make these factors proper. For the \(\omega\) coordinate let \(f^\#(z)=\overline{f(\bar z)}\) and likewise g. Pick a finite scalar Blaschke product \(\theta\) whose zeros cancel the upper-plane poles of both reflected factors with multiplicity. Then
\[
 \begin{pmatrix}f&-\theta g^\#\\g&\theta f^\#\end{pmatrix}
\]
is rational bounded analytic and exactly unitary at every real boundary frequency, with the desired two powers. Coefficient pairing also allows the standard real-response symmetry. Rational proper stable entries have causal impulse responses by their pole expansion. Embed two such blocks in three ports and cascade on the first block's residual arm, to get powers \(t_1,(1-t_1)t_2,(1-t_1)(1-t_2)\). Products preserve losslessness and causality and converge uniformly to the desired target powers on the compact band. This constructs scattering functions; it does not certify a spatially factorized physical implementation, fixed hardware complexity, reciprocity, feasible timing, or fabrication.

## 4. Approximate span transfer and honest resource interpretation

For the unit-gain incident target with \(d_j=c_j s^{2j}\), j=1,2, consider desired \(h_j=\alpha_j s^{2j}\) with fixed positive scales chosen to leave nonzero residual. If calibrated implemented probabilities \(\widetilde h_j\) are within uniform \(\epsilon_j\) on band, approximate \(d_j\) by \((c_j/\alpha_j)\widetilde h_j\). Offsets in h can be removed with the untagged row if used. For exact raw means and actual equal-kernel marks, untagged jets still identify the aggregate shifted mean and shifted raw tensor, and the labeled means identify \(\int\widetilde h_j E[X\mid\omega]d\nu\). Retain independently known pure phase terms, including \(\int dd^\top d\nu\), exactly. If \(|X|\le L\), this decoder's deterministic true covariance allowance from the unresolved cross rows is
\[
 2L\,\|d-\widetilde d\|_{L^1(\nu;\mathbb R^2)}
 \ \le\ 2L\,\sqrt{\sum_{j=1}^2(|c_j|\,\epsilon_j/\alpha_j)^2},
\]
and an equal-law pair diameter from this calculation is at most twice that. One may instead use the true calibrated \(L^1\) span approximation with all reachable \(h_j,s h_j\) rows. The factor \(\alpha_j^{-1}\) explicitly penalizes weak tag contrast. This is an allowance, not a lower bound on every decoder or a finite-sample rate. Applying the covariance bound to shear separately requires the established positive tensor/calibration guard.

All terms live at the same true incident plane and one real port mark per photon, with loss/capture properly debited. The analytic existence and approximation results alone give no detector savings and no admission of any empirical port response.
