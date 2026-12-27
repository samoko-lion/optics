# Author-only reviewer FAQ: exact spectral HIT-label minimum for two pure incident scalars

**Editorial synthesis only, using accepted v231 and v215.** Do not treat this FAQ as new proof, new optical acquisition, numerical result, device proposal, or resolution of any later open problem. The aim is to keep claims simultaneously precise, modest, and useful.

## Q1. What is actually optimized?

The number of **added mutually exclusive spectral HIT labels** in an ideal fixed, known, calibrated hard-annular imaging chart. One normalized physical pupil, unit admitted gain, zero chromatic displacement, known registered native square; one exhaustive outcome per true incidence. A label becomes a color-only routing probability conditional on an actual spatial HIT. The residual ordinary HIT and pooled true MISS are retained. We optimize over legal masks within each explicitly defined design class, not over changes to pupil, detector, throughput, incident budget, or a fixed menu of installed filters.

The exact targets are the two **pure incident scalar** moments ∫s³ dP and ∫log(s/s_ref) dP for a broad unknown nonnegative unit joint spectral/spatial source on a positive compact band [L,S] and common compact spatial support with interior. These are not per-color reconstruction, centered image covariance, intrinsic shear, or unrestricted source recovery.

## Q2. Which observation model is meant by “exact recovery”?

Equality of complete exact mean fields of each actual category on a nonempty open two-dimensional square-pose patch. This is an ideal law-identification problem: if two admitted positive source worlds give the same fields, must the target pair agree? The proofs use the known physical clipped transfer and exact law consequences, not direct measurements of separated annular components, a noiseless wavelength oracle, or an extra flux channel.

An added label is a distinct outcome of the same incidence. It is **not** an additional photon, independent image, repeated exposure, free detector read, or measurement conditional on a retained HIT count. Ordinary plus marked HIT categories still exhaust captured events; MISS is pooled from the true incidence.

## Q3. What exactly do the two minimum tables say?

Let ρ∈(0,1) be the known annular obstruction ratio, W=log(S/L), d=−logρ and b=log((1+ρ)/(1−ρ)). The ordinary exact-law baseline identifies both scalars only while W<min(d,b). The two accepted restricted design results are:

| Added spectral HIT labels | Real-analytic mask class (v231) | Deterministic finite-step class (v215) |
|---|---|---|
| 0 | W<min(d,b) | W<min(d,b) |
| 1 | min(d,b)≤W<max(d,b) | min(d,b)≤W<d+min(d,b) |
| 2 | W>max(d,b) | W≥d+min(d,b) |
| Unresolved | W=max(d,b): only 1 or 2 | None within the stated finite-step class |

If d=b, the analytic middle interval is empty. Smaller-threshold equality is included in the one-label analytic regime when thresholds differ. The **larger analytic contact remains open in v231**. Do not fill it using later partial subclasses, by continuity from a strict inequality, or by the other class's result. The finite-step equality at its own upper threshold is included in its accepted two-label result. Here a deterministic finite-step design consists of finitely many interval stripes (endpoint assignment handled as in the underlying proof), with exactly one color assigned to each actual HIT; three total HIT colors mean two added labels.

## Q4. Why do the thresholds differ? Is one class better than the other?

The classes are **not nested**. Real-analytic masks may route stochastically as a smooth function of color; a nonconstant deterministic finite-step stripe changes color discontinuously at interval boundaries, so is not analytic. Conversely a nonconstant genuinely graded analytic probability is not a deterministic finite-step assignment. Constants may belong to both.

The comparison exposes a distinction between exact information obtainable under these two design constraints. It is not a universal ranking of spectral acquisition techniques. In width regimes where a finite-step one-label design is accepted and the analytic class requires two, that is an exact difference between these two constrained optimization problems, not a claim that arbitrary discontinuous hardware is superior, or that all graded/nonanalytic masks require any stated number. The two-label upper constructions use the legal design class named in their respective theorem.

## Q5. Is anything asserted about finite dose, noisy data, or practical efficiency?

No. Exact equality/identifiability of mean fields is not a stability estimate. Analytic continuation and exact field inversion can be ill-conditioned; a positive equal-law counterpair is an exact impossibility certificate, not a calibrated effect size. The upper label constructions establish mathematical sufficiency given complete exact fields, not exposure requirements, variance, photon efficiency, throughput equivalence, calibration tolerance, manufacturable routing, or any experimentally validated improvement.

Even a single added spectral label that is sufficient in the exact chart need not be statistically preferable to two labels at a finite true incident budget. These two results do not optimize finite-sample risk, adaptive policies, computational cost, hardware resources, or general measurement channels.

## Q6. What do the necessity results exclude?

Within the stated broad source prior and each fixed known operator, fewer labels than the tabulated minimum in the proved regimes cannot identify this **particular two-scalar target pair** within its named mask class. The analytic proof's exhaustive case cover concerns fixed known legal analytic masks; the finite-step proof concerns finite deterministic assignments. Both use actual full-category physical-law counterpairs, not just a failure of a finite DC summary. No claim is made about all measurable masks, time-varying/multi-kernel labels, unknown gain/phase, differing pupil design, prior restrictions on true spectra, or full-source identification.

A matching tag may be obtained by legal affine normalization of a target scalar in the ideal chart. This is a statement about an admissible abstract conditional probability, not proof that a real instrument implements that probability with the same physical capture kernel. True incident normalization and the genuine pooled MISS are part of the model and cannot be replaced by label-normalized retained counts.

## Author proof map (not additional claims)

- v231 integrated analytic author: `SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER.md`; its separate math/physical reviews. It combines same-model accepted actual alias subclasses into the strict-both analytic lower and uses direct matching tags for sufficiency.
- v215 integrated finite deterministic author: `SCIENCE_HARD_ANNULUS_THREE_CYCLIC_COLORS_EXACT_DETERMINISTIC_STEP_0_1_2_MIN.md`; its separate reviews. Uses v213 binary finite-step sharp width obstruction/sufficiency and explicit cyclic three-color construction.
- Both rely on the accepted ordinary hard-annulus continuous pure-spectral row classifier. Neither claims hardware or finite-dose validation. Keep the manuscript wording confined to these exact statements; preserve the open analytic larger equality.
