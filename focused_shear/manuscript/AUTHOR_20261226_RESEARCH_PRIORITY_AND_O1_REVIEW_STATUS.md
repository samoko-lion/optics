# 2026-12-26 author research checkpoint: close prior art, scientific scope, and review status
Internal AI-assisted research evidence note, not submission prose. No new theorem, optical run, empirical validation, hardware design, human sign-off or priority clearance.

## 1. Precise recent mathematical neighbors (primary versions checked)

| Source | Existing result | Boundary for this project |
| --- | --- | --- |
| [Nguyen & Nguyen, arXiv:2611.29836v1, 22 Nov 2026](https://arxiv.org/html/2611.29836v1), §3 Theorems 3.1–3.2 | In a one-dimensional Gaussian mixture with arbitrary joint position and variance law confined to a known compact set, empty interior of the allowed variance projection suffices for full mixing-law uniqueness. General uniqueness reduces to the nontrivial connected scale components. | Prior art directly establishes scale-gap/support effects. The observation kernel, support class and full-law target differ from the reviewed hard-annulus continuous scalar classifier. No universal novelty claim. |
| [Le, Bariletto, Rinaldo & Ho, arXiv:2608.08597v1, Aug 2026](https://arxiv.org/html/2608.08597v1), §4.1 Theorem 1 | A nontrivial parameter differential relation on a ball, together with a positive lower density bound there, gives a distinct mixing law with the same observable density. | General parameter-PDE obstruction to mixture uniqueness predates this project. It does not by itself classify named pure spectral scalar functionals for the specific annular observation model. No assertion that the theorem's assumptions transfer. |
| [Greenshtein & Ritov, arXiv:2607.07516v1, July 2026](https://arxiv.org/html/2607.07516v1), §4.4 Example 5 | For fixed-size binomial mixtures, the observation probabilities determine the first K mixing moments, without in general fixing the full mixing distribution. | Recoverable functionals of nonidentifiable mixture laws are already a recognized statistical problem. The project's potential specificity is its exact particular optical information classification, not the general distinction. |

All three are preprints. An independently read bounded comparison is not an exhaustive priority review. A meaningful unresolved scholarly question is whether any primary result on non-Gaussian, band-limited joint position-scale mixtures already subsumes the specific continuous target classification under the exact reported model. Do not characterize generic null spaces, gaps, or differential obstructions as first discoveries.

## 2. Weak-lensing relevance and a negative control

- [Kamath, Meyers & Burchat, arXiv:1907.04459](https://arxiv.org/pdf/1907.04459), §2.2 and §3, Fig. 2 and Eq. 17: their construction matches the integrated SED and observed unsheared image of two model galaxies, but the estimated response to an imposed shear can differ. This is important published context against casually equating global spectrum knowledge with shear calibration. It is not an established counterexample satisfying all our source-positivity, support, or observation assumptions.
- [Eriksen & Hoekstra, DOI 10.1093/mnras/sty830](https://arxiv.org/pdf/1707.04334), §2 Eqs. 5–8 and §5: effective PSF size in their model is a photon-weighted instrument-specific average of single-wavelength size squared; their nominal simulated power-law exponent is 0.55. This is a concrete example of a physically motivated scalar, not identification of our cubic/log summaries with that quantity or with shear.
- [Euclid Collaboration, Csizi et al., arXiv:2612.27397v1](https://arxiv.org/html/2612.27397v1), 16 Dec 2026, §§4.2, 4.8 and 5.1: templates selected by observed colour and redshift and paired image simulations are used to assess colour-gradient contributions to ensemble estimator biases; the study reports multiplicative differences of roughly 0.002 for two estimators in its sample. These are simulation-based, method-specific, group-level results; not a directly measured per-object shear or an observed pure incident scalar. No new application claim follows.
- [Er et al., MNRAS 476 (2018), DOI 10.1093/mnras/sty685](https://arxiv.org/pdf/1708.06085), §3 Eq. 9/Fig. 2: the obscured-Airy simulation proxy uses obscuration 1/3 and nominal 550–920 nm reference wavelengths. It supplies context for existing ideal-model results only. Nominal bands are not proven hard spectral supports in a flight instrument.
- [Welikala et al., arXiv:2510.11156v2](https://arxiv.org/html/2510.11156v2), abstract and §§7–8: dust-aware galaxy modeling finds small typical gradients with substantial asymmetric scatter. This gives source-prior context, not a new admission or transfer of a quantitative calibration bound.

The credible scientific framing remains exact optical information, with weak lensing its motivation. Pure cubic/log incident summaries are not established sufficient statistics for weak-lensing measurement or calibration. A manuscript must not describe the optical results as solving this astrophysical calibration problem, or conflate a complete ideal law with finite noisy data.

## 3. Visible status reconciliation (frozen v178 original preserved)

The integrated source `SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md` is deliberately frozen. Its HTML comment records completed agent reviews, while the visible candidate wording at lines 5, 108–109 and 111 describes the historical status at author-seal time. The following six source-linked named receipts explicitly report agent PASS:

- Integrated: [mathematics](SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART_MATH_REVIEW.md), [physical scope](SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART_PHYSICAL_REVIEW.md).
- Strict-cross log donor: [mathematics](SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY_MATH_REVIEW.md), [physical scope](SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY_PHYSICAL_REVIEW.md).
- Contact/overlap log donor: [mathematics](SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS_MATH_REVIEW.md), [physical scope](SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS_PHYSICAL_REVIEW.md).

Thus the dated present status is **independent agent review PASS on the stated model; human verification pending**. No original file changed, no implication is re-proved here, and this is not a human sign-off. In a browsable repository the referenced frozen proof and audit leaves are within the full checkpoint archive; recover using its manifest, rather than assuming an ordinary tracked copy exists.

## 4. Decision and meaningful next acceptance gate

Prioritize an independently human-reproduced verdict (PASS/REPAIR/HOLD, with a precise document/section/equation and reasoning) for the existing O1–O3 chain in [human sign-off checklist](AUTHOR_HUMAN_LED_REPRODUCIBILITY_SIGNOFF_CHECKLIST.md). Do not substitute more agent reviews or a repeated arithmetic receipt for that external result. The new literature matrix is a genuine contextual advance; it narrows claim boundaries and prioritizes a concrete scientific relevance question, not a new optical discovery. No submission or external contact. Preserve the complete current recovery bundle and independent Library copy.

## 5. Exact historical-name navigation correction

A subsequent independent read-only comparison resolved five legacy names in O1 §6 to staged files. These are not missing proofs. Three staged copies contain the complete donor text with a wrapper; two bodies match after removing trailing line whitespace only. This is evidence of text equivalence, not a claim of original file byte identity.

| Legacy donor name (date suffix 20261223 or 20261224) | Actual staged file | Comparison |
| --- | --- | --- |
| optics_fixed_hard_annulus_and_finite_radial_step_actual_piecewise_overlap_Dfinite_weak_annihilator_compact_adjoint_full_law_positive_spectral_polynomial_alias_20261224.md | [weak annihilator](SCIENCE_HARD_ANNULUS_FINITE_STEP_ACTUAL_WEAK_DFINITE_ANNIHILATOR_RAW_SPECTRAL_ALIAS.md) | trailing whitespace only at body line 79 |
| optics_fixed_clear_and_integer_polynomial_radial_pupil_pure_spectral_continuous_target_exact_full_law_classifier_and_finite_supplied_continuous_moment_span_relative_interior_adjoint_20261224.md | [continuous scalar necessary span](SCIENCE_CLEAR_INTEGER_POLYNOMIAL_PUPIL_CONTINUOUS_PURE_SPECTRAL_EXACT_CLASSIFIER.md) | complete donor body with wrapper |
| optics_hard_annulus_strictly_separated_clear_cutoff_collar_actual_sum_lip_recovery_unknown_spectral_incident_scalar_s_cubed_exact_observability_20261224.md | [strict separator cubic scalar](SCIENCE_HARD_ANNULUS_STRICT_SEPARATOR_INCIDENT_CUBIC_SCALAR_OBSERVABILITY.md) | trailing whitespace only at body lines 25, 42 |
| optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md | [cubic alias endpoint record](SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS.md) | complete donor body with wrapper |
| optics_annular_cross_only_lips_log_recovery_independent_collar_20261223.md | [cross log row](SCIENCE_ANNULAR_CROSS_ONLY_LOG_ROW_SUFFICIENCY.md) | complete donor body with wrapper |

All paths in this table are relative to the note inside the recovered project; frozen sources are unmodified. Navigation is now explicit, but it is not proof verification.
