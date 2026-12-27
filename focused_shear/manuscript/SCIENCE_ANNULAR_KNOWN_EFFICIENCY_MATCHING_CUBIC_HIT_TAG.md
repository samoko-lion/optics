> Archived author-only research source; independently audited statically where paired audit is provided. Candidate wording retained as historical provenance. No new run or instrument validation.

# Known efficiency: cubic-ratio target and one matching source HIT tag

Conditional extension of the independently reviewed hard-annulus exact cubic threshold and same-kernel matching tag. Author mathematical candidate pending independent audit; no run, detector claim, jointly varying calibration theorem or main-manuscript modification.

## 1. Effective spectral measure, true target and actual outcomes

Let \(0<L<U\), and let \(q(s)>0\) be a known continuous probability density on \([L,U]\), \(\int q=1\). Let \(0<\eta(s)\le1\) be fixed known continuous **prewindow** detection throughput at the declared true incidence plane, common to all sources and independent of pose. In this broad exact iff statement require the effective density
\[
 w_0(s)=q(s)\eta(s)\quad\hbox{to satisfy}\quad
 \inf_{[L,U]}w_0>0.
\]
The full closed-bracket floor is especially relevant to physically bounded contact-alias perturbations. All unknown conditional spatial probability laws are measurable in color, compactly spatially supported, with the common positive baseline reserve where needed by the previously proved hard pairs, and positive selected covariance/intrinsic-isotropy reserve for the stated target. No spectral smoothness beyond the declared prior is required; if separate endpoint conditions remove those pairs this statement does not apply.

Take the normalized hard annular OTF with fixed known \(0<\rho<1\), calibrated registration, no chromatic displacement, and common known fixed square aperture. The raw actual translated-square capture at pose \(p\) for a **unit spatial source conditional on retained optical normalization** of color \(s\) is \(J_s(p)\) as in the original model. At the original true incidence plane the actual untagged outcomes have probabilities
\[
 p_H(p)=\int q(s)\eta(s)J_s(p)ds,\qquad p_M(p)=1-p_H(p).
\]
Thus MISS includes both the known throughput rejection and square loss; it does not denote a conditional retained-photon sample.

Fix the desired **prewindow** target weight \(\tau\) normalized under \(q\,ds\), with ratio of the specific cubic form
\[
 a(s)=\tau(s)/\eta(s)=A s^3,\quad
 A=\bigg(\int_L^U q(s)\eta(s)s^3 ds\bigg)^{-1}>0,\qquad
 \tau(s)=A\eta(s)s^3.
\]
The selected raw means and tensor are weighted by \(q\tau\,ds\), and the actual covariance is centered once under this normalized weight; \(\tau\) is not the capture-conditional spectrum.

Choose one calibrated color-only same-kernel conditional-HIT routing probability
\[
 h(s)=s^3/(2U^3),\qquad 0<h(s)\le1/2 .
\]
The three outcome probabilities of the richer, equally paid, true incident experiment are
\[
 p_T(p)=\int q\eta h\,J_s(p)ds,\qquad
 p_O(p)=\int q\eta(1-h)\,J_s(p)ds,\qquad
 p_M(p)=1-\int q\eta J_s(p)ds.
\]
They refer to one actual mutually exclusive tagged HIT / other HIT / true pooled MISS record per incident, not independent source observations. The normalized prewindow tagged mass is known and strictly positive:
\[
 m_T=\int q\eta h\,ds=\frac{1}{2U^3 A},\qquad
 \frac{\eta(s)h(s)}{m_T}=\tau(s).
\]
This is a probability routing choice on the admitted band, not a claimed physical causal splitter design or a calibration of a real receiver. It requires the same calibrated spatial kernel, phase and actual incidence for both HIT branches, with the color-only probability independent of source features conditional on color and HIT.

## 2. Exact matching-tag recovery and untagged threshold

In a fixed signed Fourier ray use the common entire source factor \(\Phi_s(t)\), and the clear analytic branch \(P(t)\) with \(P(-t)=2-P(t)\). On small positive and negative signed real frequencies, before any physical branch edge, the scaled tagged germs have the identities
\[
 \widetilde F_T^\pm(t)
 =\int_L^U q\eta h
   [P(\pm ts)+\rho^2 P(\pm ts/\rho)-2\rho^2]\Phi_s(t)ds.
\]
The physical raw tagged square field is bandlimited. Exact equality on an open spatial 2D pose patch determines its global field, and division by the fixed square Fourier factor near DC is legitimate in this exact statement. As in the already audited matching-tag proof, averaging the two analytic signed germs with identical \(\Phi_s(t)\) gives
\[
 G_T(t)=\frac{\widetilde F_T^+(t)+\widetilde F_T^-(t)}{2(1-\rho^2)}
       =\int_L^U q\eta h\,\Phi_s(t)ds.
\]
The known value \(G_T(0)=m_T\) follows from unit conditional source normalization. Thus \(G_T/m_T\) is exactly the characteristic of the desired \(\tau\)-weighted source. Its first and second directional derivatives give the selected moments, with the original Fourier sign convention, and the axes plus unit diagonal and single centering give the desired covariance. This argument needs no separated cutoff collar and no assumption of per-color intrinsic radiality. For physical shear use the same selected intrinsic-isotropy interpretation, not arbitrary unknown morphology.

For comparison, the existing untagged exact cubic support threshold carries over on this particular ratio target and floor-guarded broad prior:

* If \(\rho U<L\), use the original strict-separation signed clear-sum recovery with finite effective measure \(w_0(s)ds\) in place of uniform unit-throughput measure. All analytic bounds and physical arithmetic lip identities require only bounded finite known effective measure and compact conditional spatial support. The hidden outer-only interval remains \((\rho/L,1/U)\). The signed inner-minus-outer cubic cancellation determines the \(s^3\)-weighted effective first and raw second moments, with the known optical correction from \(G_5(0)=\int w_0s^5 ds\), because each conditional mass is one. Multiplication by \(A\) gives the selected \(q\tau\) raw rows. Thus the untagged exact recovery works on the actual per-true-incidence law, without a separately observed color spectrum.
* At contact \(\rho U=L\), retain the exact same optical Green polynomial multiplier \(F(s,z)=\sum_j z^j f_j(s)\) of the established touching proof. It kills \(\int H_\rho(rs)F(s,r^2)ds\) at every real radius and has a nonzero \(\int s^3 f_0(s)ds\). Replace the previous conditional spatial derivative lift's factor \(1/q(s)\) by \(1/w_0(s)\). Because this factor is uniformly bounded on the full closed admitted bracket, the same compact signed spatial perturbation with sufficiently small opposite amplitudes is a valid pair of nonnegative unit normalized conditional sources, on the original full-band reserve. The true optical response weight \(q\eta=w_0\) cancels the lift denominator exactly. All true optical/square HIT fields and true pooled MISS are equal. The selected moment pairing now has coefficient \(q\tau/w_0=A s^3\), hence the trace-free covariance gap is the original nonzero DC pairing multiplied by the known \(A\).
* In strict overlap \(\rho U>L\), use the established disjoint interior interval pair \(I,I/\rho\) and its vector Green adjoints \(f_j,g_j\). The actual conditional increments on these intervals have, respectively, coefficient functions \(f_j(s)/w_0(s)\) and \(\rho\,g_j(\rho s)/w_0(s)\), multiplying the same compact spatial derivative spin lifts. The \(\rho\) still cancels the actual spectral Jacobian under \(s\mapsto s/\rho\). The lower pair's optical cancellation is independent of the spectral sampling density after these divisions. The corresponding selected DC contraction still has target vector \(A s^3(1,\rho^{-3})\), exactly the nonzero direction in the vector-overlap proof. The strict support/positive baseline guards and \(w_0\) floor again permit actual nonnegative normalized sources.

In both hard-pair branches, the spatial derivative perturbations have zero conditional mass and centroid, and only their degree-zero spectral multiplier contributes to the degree-two covariance spin; known throughput rejection is common and does not break equal actual MISS. The original positive tensor and inverse-stretch reserves permit distinct physical shears in the two worlds. The division by the fixed effective density does not require smooth color dependence of the source: measurable conditional laws are the admitted broad prior. Under a different prior imposing forbidden endpoint extinction or very tight infinite-order spectral norm, the same hard pair need not be admitted. In particular mere positivity almost everywhere of \(w_0\) without a suitable reserve for the actual lifting denominator does not prove the contact lower.

It follows that in this **freely designed ideal calibrated color-only shared-kernel extra-HIT-label count model**, for the specified ratio target \(a=A s^3\), known positive floor and broad source class, the minimum number of added visible HIT categories is zero under \(\rho U<L\) and exactly one under \(\rho U\ge L\). The untagged actual positive indistinguishable pairs exclude zero in the latter range, and the explicit matching label above attains one on the same true incidents. No claim for other target weights, unknown efficiency, arbitrary fixed chart, read counts, physical ports or hardware minimum follows.

## 3. A physically interpretable selected incident-target example

If the given known efficiency has the special reciprocal-cubic form
\[
 \eta(s)=c(L/s)^3,\qquad 0<c\le1,
\]
then \(\eta(s)s^3=cL^3\), \(A=1/(cL^3)\), and \(\tau(s)=1\). In other words this is the actual **incident-spectrum** covariance target, not the throughput-reweighted covariance. The same tag has
\[
 \eta(s)h(s)=cL^3/(2U^3)=m_T
\]
constant in color. Its normalized prewindow row is the admitted incident spectrum \(q\), while both untagged rejection loss and square loss remain in the observed pooled MISS. The tag can have a small true per-incidence mass; its cost is not removed by reinterpreting \(n\) captured photons as \(n\) incidents. Here \(w_0\) has the required positive floor if \(q\) does; it fails in general if the efficiency tends to zero at actual endpoints or if the spectrum/throughput is not the stipulated known law. This is an exact calibrated model example, not evidence that an instrument realizes reciprocal-cubic transmission.

## 4. Conditional inherited finite-incident bound for fixed known efficiency and density

Fix the bracket, density, efficiency, calibrated \(h\), source support/reserve, registered square, bounded real uniform iid fitting square, and ratio range \(\rho\in[\rho_{\min},\rho_{\max}]\subset(0,1)\) (the range may cross \(L/U\)). All these are supplied to the estimator. For the two-world difference of the actual raw tagged field, every hypothesis of the reviewed fixed signed-near-DC raw-flat-top and iid fit proof holds:

* Its Fourier support is \(|k|\le1/L\), and its absolute transform is bounded by \(2|Q|m_T\le2|Q|\) because the nonnegative physical intensity and normalized source make the full raw field integral \(|Q|m_T\) per world. Hence actual spatial Lipschitz and all real-direction derivative bounds used in the patch extrapolation are uniform in \(\rho\). The aperture is common and invertible with a reserve near DC.
* The smallest first-edge radius across the stated ratio range is at least \(\min(\rho_{\min},(1-\rho_{\max})/2)/U>0\). Choose fixed nonzero signed central frequency intervals strictly below this value and in the nonzero square patch, with a fixed guarded complex neighborhood. The local radial branch, clear active terms and saturated cross are analytic there; compact source transforms are uniformly entire. Integration against the fixed bounded spectral measure \(q\eta h\,ds\) preserves the compact holomorphic bounds. No analyticity in color is required. Thus the held real-ray and flat-top argument gives raw Fourier error \(C\exp[-cB/\log B]\) on these fixed intervals for raw tagged mean discrepancy \(\delta\), \(B=\log(1/\delta)\).
* Fixed segment-to-disk analytic interpolation for the two signed germs transfers only a fixed power of that error to a fixed central complex disk, with no shrinking collar. The arithmetic identity of §2 and division by known \(m_T>0\) give the normalized selected characteristic, and fixed-order Cauchy derivatives on fixed rays give moments. The positive covariance reserve and centering map yield a deterministic target-error bound \(C_{\eta,q,h}\exp[-c_{\eta,q,h}B/\log B]\) uniformly in the declared ratio range. The observed raw amplitudes are not first normalized by uncertain capture: the factor \(1/m_T\) is applied here to a known spectral mass after the signed identity. Its cost is absorbed in the fixed constants; no uniform small-efficiency claim is made.
* At each of \(n\) iid uniform real registered poses, score one exactly when the actual outcome is tagged HIT, zero on other HIT and true MISS. This is a bounded Bernoulli score with conditional mean \(p_T\). The existing equal-pose-bin occupancy/Hoeffding concentration and uniform spatial Lipschitz bound give raw histogram sup radius \(C(\log n/n)^{1/4}\) with failure \(n^{-2}\). Use a prechosen measurable admitted approximate fit for each finite bin incident/tagged-HIT count vector at the same known \(q,\eta,h,\rho\); truth is an admitted competitor, giving raw tagged mean discrepancy at most three times that radius on the good event. All \(n\) true incidents are paid.

Applying the deterministic comparison and bounded exceptional shear loss gives
\[
 \mathcal R_{\rm iid}^{\rm tag}(n,\rho;q,\eta)
 \le C_{\eta,q,h}\exp[-c_{\eta,q,h}\log n/\log\log n]+D_g/n
\]
for sufficiently large \(n\), uniformly over the declared known ratio bracket. The constants may depend on \(L,U\), actual effective/tagged masses, pose geometry, source-size/normalization reserve, \(q,\eta,h\), and the fixed ratio bracket. This conditional transfer of the already reviewed fixed-row bound supplies no optimized exponent, joint varying-efficiency/loss guarantee, ratio oracle from point data, or numerical count. It is representative of the same actual HIT/MISS+tag design, not an extrapolation to hardware.

Dependencies: independently reviewed hard-annulus strict-separation/strict-overlap/touching exact threshold and optical Green lifts; independently reviewed unit-throughput matching-tag theorem optics_annular_calibrated_matching_cubic_HIT_tag_uniform_subpower_and_approx_row_20261223.md and its _independent_redteam_audit_20261223.md; held guarded raw flat-top proof and actual count/fit as in optics_airy_annular_near_contact_actual_iid_strongest_upper_self_contained_reader_proof_20261223.md (fixed near-DC and histogram ingredients only). No new optical evaluation.
