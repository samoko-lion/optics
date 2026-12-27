> Archived author-only research source; independently audited statically where paired audit is provided. Candidate wording retained as historical provenance. No new run or instrument validation.

# An ideal equal-spatial-kernel routing operator and its physical boundary

**Author-only optical scope note.** This specifies a sufficient abstract physically motivated operator for the actual tagged HIT law. It is not a proposed splitter design, causal fabrication theorem, hardware layout, calibration receipt, detector-cost comparison or practical realization claim. No run or new source.

## Ideal per-frequency scalar routing

At one admitted positive optical frequency (or its known reciprocal-cutoff coordinate s), take the conditional registered spatial field of the established known optical model. A pure single-photon spatial state can be denoted \(\psi_s\); mixtures over positions, shapes and spectral states are then handled by linearity of conditional detection probabilities. The normalized spatial law conditional on optical survival is the previously qualified one.

A sufficient ideal calibrated two-output routing is a unitary acting as \(U_s\otimes I_{\rm spatial}\) on the port and spatial-mode degrees of freedom throughout the whole admitted source/pose class. For example, at each admitted s separately,
\[
 U_s=\begin{pmatrix}
 \sqrt{h(s)} & i\sqrt{1-h(s)}\\
 i\sqrt{1-h(s)} & \sqrt{h(s)}
 \end{pmatrix},
 \qquad 0\le h(s)\le1,
\]
is unitary, and on the first input port its two spatial amplitudes are simply \(\sqrt{h(s)}\,\psi_s\) and \(i\sqrt{1-h(s)}\,\psi_s\). Label the outputs T and O. A uniform scalar phase in an output does not alter its intensity. The field interpretation is an ideal frequency-dependent lossless beamsplitter or equivalent routing after the common known image formation, with no additional spatial-mode modification. The unitary may equivalently be understood with both branches propagated through perfectly matched registered spatial operators. It must act as the stated spatial identity, not merely have the desired color response for a centered point.

For the two output branches require the same qualified normalized registered image kernel, same physical aperture effect up to exactly known co-registration, and no unknown differential spatial, temporal, polarization or detector efficiencies. A single incident photon gives at most one orthogonal-output detection; the probabilities at the two registered square effects add, not multiply. If \(J_s(p)\) is the conditional square capture probability at pose p in the common optical model, the ideal outputs have conditional capture probabilities \(h(s)J_s(p)\) and \([1-h(s)]J_s(p)\). With the original known prewindow scalar survival \(\eta(s)\), and true incident photon color measure \(\nu\), the actual complete recorded categories are
\[
 p_T(p)=\int \eta(s) h(s)J_s(p)d\nu(s),\qquad
 p_O(p)=\int\eta(s)[1-h(s)]J_s(p)d\nu(s),\qquad
 p_M(p)=1-\int\eta(s)J_s(p)d\nu(s).
\]
They are nonnegative, mutually exclusive and exhaustive for every true incident. All upstream gate losses and outside-window non-detections are included in M. In this observation model the output branch of a missed photon is not separately recorded. There is no conditioning on recognized detections, independent wavelength observation, extra state log or second opportunity.

The probability identity only needs h to be a legal calibrated function on the actual admitted positive spectral support. Pointwise existence of the displayed unitary matrices is a mathematical sufficiency statement; it does not establish that any particular desired \(h(s)\), including a cubic shape, can be realized exactly by a finite passive causal real-field optical element over its physical frequency range. Dispersion, frequency continuation, phase, allowed input polarization, rejection/absorption, wavefront dependence and output matching are independent optical realization/calibration questions. None is inferred from the formula. A common uniform scalar loss may be included in the known eta at the declared incidence plane; different known scalar port losses would instead change the actual total gain and effective routing probabilities, requiring their own calibrated law.

## Why a generic filter is not this observation

A uniform one-path scalar amplitude filter, in the special case where its conditional normalized spatial kernel really stays unchanged, alters the photon survival probability. Its rejected photons are lost to MISS; it does not provide the complementary visible HIT row O. Such a filter alone is a different throughput-weighted binary capture experiment, not the same-incidence exclusive tagged experiment above. Obtaining an actual complementary visible row requires that the rejected/other share is retained as a separately distinguishable hit category with the qualified matched spatial effect.

Moreover, if a filter or splitter has position-, angle-, pupil-coordinate-, polarization-, or wavelength-dependent wavefront amplitude/phase across the admitted spatial modes, different relays or blur, focal offsets, fill-factor differences or differential detection state, it may change the actual normalized point response and OTF as well as gain. A scalar photon probability curve or broadband point match alone is not evidence of the required same registered spatial operator. The ideal category probabilities cannot be substituted without an independently qualified operator/calibration or a separately proven mismatch bound.

## Photon opportunities versus real read paths

Compared with the original mathematical alphabet {HIT,MISS}, the ideal law has one additional visible HIT category, {T,O,MISS}. The two hit categories can be collapsed to the old HIT, or one used as the tagged indicator while counting all true opportunities, including all zeros. This is one categorical outcome per incident; it never creates two independent photons or two independent measurements of the same photon. It is not a claim that a physical realization uses one native detector path or that the new category has no read, relay, handling or calibration cost. A two-output implementation could require two real read paths, sensors or separate registered windows, matched electronics, coincidence/exclusivity accounting, and independent calibration. The mathematical minimum number of **added visible HIT categories** is not a minimum number of optical ports, detector reads, instrument components, elapsed exposures or costs.

Any comparison of photon counts must refer to the same true admitted incidence plane and the actual calibrated survival law. If counting before a physical obstructed or attenuated pupil, its transmitted power is a separate wavelength-dependent or known constant gain as applicable; normalized PSFs are not evidence of equal upstream throughput. No finite-dose, survey compatibility, optical prescription or hardware claim follows from this ideal sufficient operator.
