**Author-side verified reproduction guide.** The five proof-support checkers were actually executed; no real or simulated optical measurements are claimed.

# Author arithmetic checkers: reproduction guide

This directory contains five small, actually executed author-side **coefficient/algebra fixtures** supporting the proof packets. They are not numerical diffraction simulations, data-model fits, instrument calibrations, photon-count experiments or end-to-end proof verifiers. An arithmetic PASS is evidence for the stated finite symbolic identities only. The mathematical results, including the actual optical law, positive compact source lift, spectral continuation, weak transition treatment, count-law bounds and conditional assumptions, must be checked in the separate proof sources and independent analytic reviews.

## Fixture inventory and run records

| Exact script in this directory | Recorded run document | Scope |
|---|---|---|
| [verify_author_algebra.py](verify_author_algebra.py) | [RUN_RECEIPT.md](RUN_RECEIPT.md) | Earlier finite author algebra checks; recorded normal three PASS and three deliberate negative rejections. |
| [verify_rational_hankel.py](verify_rational_hankel.py) | [RATIONAL_HANKEL_RUN_RECEIPT.md](RATIONAL_HANKEL_RUN_RECEIPT.md) | Exact rational Hankel/algebra coefficient checks, distinct from a numerical propagation/integration calculation. |
| [verify_core_counterpair.py](verify_core_counterpair.py) | [CORE_COUNTERPAIR_RUN_RECEIPT.md](CORE_COUNTERPAIR_RUN_RECEIPT.md) | Finite exact operator/spectral/spatial/support checks associated with the core counterpair; recorded four normal PASS checks and deliberate negative rejection controls. Not a numerical realization of the full positive optical pair. |
| [verify_connected_0_to_3.py](verify_connected_0_to_3.py) | [CONNECTED_0_TO_3_FIXTURE_ACTUAL_RUN_RECEIPT.md](CONNECTED_0_TO_3_FIXTURE_ACTUAL_RUN_RECEIPT.md) | Exact polynomial/Fraction rank, span, selected-target versus fixed-chart, confluence and redesign identities. Normal and deliberate negative cases. |
| [verify_annular_threshold_fraction.py](verify_annular_threshold_fraction.py) | [ANNULAR_THRESHOLD_FRACTION_FIXTURE_ACTUAL_RUN_RECEIPT.md](ANNULAR_THRESHOLD_FRACTION_FIXTURE_ACTUAL_RUN_RECEIPT.md) | Exact rational strict-disjoint/contact/overlap geometry, limiting vector determinant, touching endpoint/DC flux and fixed-order compensation polynomial identities through m=3. Normal and deliberate negative cases. |

All five scripts have been executed in the preserved author workflow; no new execution is implied by this README. Their linked run documents are **observed execution receipts**, not merely hand-expected outputs in an inert source note. The current package manifest, each run record and exact source contents govern identity. Use the corresponding recorded invocation and outcome for any claimed replay of the older three checks; no unverified CLI switches are supplied in this guide.

## How to reproduce the two recent frozen fixtures

Run from the directory containing these files, after validating the package/source pins against the accompanying run records and manifest. The two recent scripts require only a normal Python 3 interpreter and standard-library exact rational arithmetic. Use assertions enabled, no inherited optimization; -E prevents Python environment overrides and -B prevents bytecode-file writes. No optical libraries, external datasets or downloads are needed for these two arithmetic fixtures. A future local rerun is a new reproduction, not the historical observed run. Do not execute any optical producer by treating this README as authorization.

### Connected target fixture

Normal:

    python3 -E -B verify_connected_0_to_3.py

Expected exit 0, one JSON record indicating coefficient-algebra-only PASS. The frozen expected record is:

    {"fixed_chart":[5,6,4],"fixture":"connected-0-3-fractions-v1","intrinsic_negative_controls":"PASS","one":[2,3,4,4],"scope":"coefficient-algebra-only","selected":{"l_map_rank":5,"l_normal_rank":1,"q_det":"-10/19","quotient_rank":3,"redesigned":[6,6,7]},"status":"PASS","three":{"design_rank":8,"l_map_rank":6,"q_map_rank":8,"q_normal_rank":2,"q_nullity":1,"quotient_rank":3},"zero":[2,2]}

Intentional negative controls:

    python3 -E -B verify_connected_0_to_3.py --negative confluence-sign
    python3 -E -B verify_connected_0_to_3.py --negative redesign-coordinate

Expected exits 41 and 42 respectively, with exact JSON status EXPECTED_REJECTION and check names fixed_confluent_numerator and redesign_coordinate. These specified nonzero exits are **successful negative tests**: a generic nonzero or a Python exception is not interchangeable. The normal and negative stdout records were matched in the observed run receipt. These finite algebraic cases do not prove the general freely redesigned 0–3 theorem, any fixed-menu full-field identity, actual optical realization of the masks, or a finite-count rate.

### Annular threshold fixture

Frozen source identity at the executed fixture handoff: 8,558 ASCII bytes including terminal LF, SHA-256

    fef320cbf86ab0c7b6a880fc83e561ab83cb10673395697353d04854d22f5fcb

Check exact installed source with the observed receipt before claiming byte-identical reproduction. Normal:

    python3 -E -B verify_annular_threshold_fraction.py

Expected exit 0, stderr empty, stdout exactly these five LF-terminated lines:

    ANNULAR_GEOMETRY PASS margins=-1/4,0,1/2 quarter_collar=1/12
    ANNULAR_VECTOR_DC PASS basis=-288/25 det=124416/3125 cleared=2373046875/2097152
    ANNULAR_TOUCH_DC PASS A0=-8 B0=24 BU=-144 BL=432 cubic=576 pi_derivative_rows=9/2,9
    ANNULAR_COMPENSATION PASS m=1,2,3 marker=1/10 X=1/10 X-D=-1/9
    PASS exact rational coefficient and geometry fixture only

Intentional negative controls (run individually; all four must return their designated statuses with empty stdout and the indicated single stderr line):

    python3 -E -B verify_annular_threshold_fraction.py --mutate-touch-as-disjoint
    python3 -E -B verify_annular_threshold_fraction.py --mutate-target-jacobian
    python3 -E -B verify_annular_threshold_fraction.py --mutate-touch-flux
    python3 -E -B verify_annular_threshold_fraction.py --mutate-binomial-sign

| Mutation | Expected exit | Expected stderr |
|---|---:|---|
| touch-as-disjoint | 41 | FAIL GEOMETRY: strict support classification |
| target-jacobian | 42 | FAIL VECTOR_DC: derivative-jet determinant |
| touch-flux | 43 | FAIL TOUCH_DC: endpoint flux |
| binomial-sign | 44 | FAIL COMPENSATION: lower polynomial coefficients |

These normal and four negative observations agree with the frozen acceptance lines in the recorded run receipt. The fixture does not evaluate a PSF, a physical cutoff square root, a native intensity, a covariance from simulated photons, or the larger-order cancellation family. The exact annular proof (including true clipping, weak transitions and actual positive profiles), the fixed-order and uniform-order statistical lowers, and the qualified iid upper are separate analytic proofs. Observing these few rational examples is not a validation of those complete statements or their real-instrument applicability.

## Receipt and proof review discipline

- Treat the observed script output in its recorded receipt as an arithmetic execution record. A hand-derived expected output, independently static-reviewed donor, or checksum alone is not a run. A rerun with different source bytes is a new provenance and must be labelled as such.
- Match a normal run's exact prescribed output and success exit. Match intentional mutation exits and their designated failure labels, not just an arbitrary error. Check stdout and stderr as recorded. Never suppress assertion checks for older scripts.
- Read the theorem's physical assumptions, exact observation law and independently audited proof. These scripts do not read photon records, measured PSFs or calibration data, do not transform captured-only counts into true incident counts, and do not establish equal physical aperture throughput, read count, exposure, instrument performance, or a universal optimality theorem.
- Keep these five author-side arithmetic checks separate from the older original-byte-recovered nominal 9/225 optical verifiers, any frozen optical quadrature proof, and public-data reference materials. Their admissible replay/provenance rules are different.
- An arithmetic check PASS and a new analytic review can both aid a manuscript, but neither is a real optical simulation or a measured experiment. No new execution was performed in preparing this guide; no frozen optical or numerical HOLD is released by it.

This README is intended for the author proof packet; it makes no publication-priority or experimental-transfer claim.
