# Prelocked CANDELS Gold affine component-fraction screening (document-only HOLD)

**Purpose:** a small falsifiable photometric diagnostic of a stipulated affine component photon fraction, not validation of the ideal optical theorem, recovery from one image, or a shear measurement. No table payload, target identifier, or fit has been obtained. This prelock is conditional on a verified public table/schema and genuinely separate validation photometry. **Current decision: HOLD.**

## 1. Primary release check

Dimauro et al., *A catalog of polychromatic bulge-disc decompositions of ~17.600 galaxies in CANDELS*, MNRAS 478, 5410–5426 (2018), [DOI 10.1093/mnras/sty1379](https://doi.org/10.1093/mnras/sty1379), [publisher full text](https://academic.oup.com/mnras/article/478/4/5410/5004864), [author preprint 1803.10234](https://arxiv.org/abs/1803.10234).

- Section 2 documents the F160W-selected sample (F160W <23), AB magnitudes, bands, common resampled geometry, and restriction to objects with four or more bands. GOODS-S and GOODS-N have seven possible bands: optical F435W, F606W, F775W, F850L (HST F850LP) and NIR F105W, F125W, F160W.
- Sections 5.2–5.3 and 6 document component band magnitudes/fluxes, associated simulated/alternative-fit error estimates, and uncertainty in derived SEDs. Section 7 documents a Gold best-model table with all bands and individual errors, companion all-model/CNN table, and separate derived-population table joined by a unique identifier. Estimated stellar-mass B/T is NOT the desired component flux fraction.
- The paper supplies this exact [project release URL](https://lerma.obspm.fr/huertas/form_CANDELS). Direct access from the current web tool returned inaccessible. A CDS/VizieR metadata-only lookup found no verified catalog schema; the guessed journal accession was inaccessible, NOT an authenticated catalog ID. No alternative official mirror of the Gold table or literal column names was verified. Therefore there is **documentary release evidence**, not a successful current retrieval or a verified field schema.
- The paper explicitly reports a simultaneous all-band fit and coupled errors (§5.3). Holding out one catalogue column from a later affine regression does not make its underlying estimated component photometry independent. No independently withheld-band component product was verified. Do NOT present a split of the Gold columns alone as a validation experiment.

The existing publication evidence supports the following required semantic fields, **not fabricated FITS/CSV labels**: release/version, unambiguous unique source ID + field, selected model/configuration identifier, missing/fit-quality convention, per-band measured apparent bulge and disc AB magnitudes (or linear component flux in a common calibrated unit), their same-band uncertainty/error estimates and any separately documented systematic calibration terms; F160W detection magnitude and component classification. Separate stellar-population-model SEDs, stellar mass B/T, rest-frame colors, and a total-galaxy magnitude alone cannot substitute. Author README/data dictionary and actual validation of the field units, missing-value sentinel, uncertainty meaning, and table joins are a strict pre-execution requirement. The §7 description is not a substitute for those literal schema checks.

## 2. Frozen selection and split, only if the metadata gate opens

One field: GOODS-S. One class: the Gold two-component bulge+exponential configuration (not pure components and not pseudobulge), under the documented release's model-selection mapping. Require coverage in all seven named bands and finite usable values and applicable uncertainties for both components; independent validation availability in the three designated held-out bands. Require training-side F160W selection from the original sample. Do not make any selection on measured color trend, fitted slope, validation residual, or inferred shear.

Sort all eligible rows by the release's canonical unique ID using its documented numeric/string ordering; take the first 16, no replacement of unfavorable cases. Preserve rejected counts/reasons and ordered IDs in a future receipt. The sample is a deliberately narrow deterministic pilot, not a representative galaxy population. Stop if fewer than 16 eligible objects or the ID mapping is not verified. No target or actual counts are presently known.

| Use | Fixed bands |
|---|---|
| Fit the affine spectral-fraction coefficients | F435W, F606W, F125W, F160W |
| Never use in coefficient fitting or selecting a favorable trend; predict then compare | F775W, F850LP, F105W |

The validation-side component magnitude must come from a documented independent measurement, e.g. frozen component templates constructed only with the training information and independently measured against held-out imaging/PSF, or pre-existing independently calibrated component spectra/photometry. It must not be the all-band Gold decomposition reused as if independent. Any training fit must specifically exclude the validation pixels and spectral fit influence. Common calibration systematics or a shared template uncertainty need a joint error model; separate filters alone do not prove independence. No such re-fit is authorized or run here. A Gold-only split could be called an INTERNAL catalogue self-consistency diagnostic under a separately approved scope, with no independent validation or statistical significance. This prelock does not authorize upgrading it.

## 3. Calibration needed independently of the fitted fractions

Use a predeclared dimensionless spectral coordinate \(x=(s-L)/(U-L)\in[0,1]\), with known observed-frame reciprocal diffraction cutoff \(s\propto\lambda\) within the ideal model. Do not infer the closed support endpoints from nominal band names. Fix a calibrated spectral interval and account for any out-of-interval throughput/contribution; if support or truncation bias is unknown, stop.

For an independently supplied total energy-flux spectrum \(F_{\lambda,\mathrm{tot}}\), form the normalized incident photon measure \(q(x)\,dx\) from \(\lambda F_{\lambda,\mathrm{tot}}\,d\lambda/(hc)\), restricted to the predeclared interval with stated normalization. Use a separately calibrated common photometric response \(T_i(x)\) for each actual band:
\[
 \bar x_i=\frac{\int_0^1 q(x)T_i(x)x\,dx}{\int_0^1 q(x)T_i(x)\,dx},\qquad
 r_i=\frac{\int qT_i h}{\int qT_i}.
\]
Calibrate the total SED independently of held-out component photometry; do not estimate it from a fit to the full held-out component vector. Each denominator must be strictly positive and each effective mean must carry a defensible error interval. If using an effective already-admitted q instead, use the correct relative response \(T_i/T_B\) only on actual common support (not multiply the target throughput twice). Nominal filter central/pivot wavelengths, AB flux points alone, or a flat-SED assumption selected to reduce residuals do not establish these means.

Official response-document locators checked: [STScI ACS system throughputs](https://www.stsci.edu/hst/instrumentation/acs/instrument-design/system-throughputs) documents end-to-end wavelength-dependent response and time-dependent files; [ACS handbook §10.3](https://hst-docs.stsci.edu/acsihb/chapter-10-imaging-reference-material/10-3-throughputs-and-correction-tables), [WFC3 handbook §7.5](https://hst-docs.stsci.edu/wfc3ihb/chapter-7-ir-imaging-with-wfc3/7-5-ir-spectral-elements) documents IR system responses and generation of tabulated curves. Actual epoch, observation grouping, detector-response convention, aperture/zeropoint, throughput/calibration version and uncertainty must be matched to the release, not substituted from an unrelated current curve. These are documentation, not a response-curve download or validation.

For same-band calibrated AB magnitudes, define bulge fraction
\[
 r_i=(1+10^{0.4(m_{B,i}-m_{D,i})})^{-1}.
\]
This cancels the common band normalization, gives the response-weighted photon/count ratio under that common response, and is not a flux fraction at a single wavelength. If \([m_{B,i}^-,m_{B,i}^+]\), \([m_{D,i}^-,m_{D,i}^+]\) are valid intervals, monotonicity gives
\[
 r_i^-=(1+10^{0.4(m_{B,i}^+-m_{D,i}^-)})^{-1},\quad
 r_i^+=(1+10^{0.4(m_{B,i}^- -m_{D,i}^+)})^{-1}.
\]
For calibrated linear positive component count/rate values use the same ratio and monotone endpoint bounds. A quoted magnitude error is not automatically a guaranteed interval or independent Gaussian standard deviation: a diagnostic width of two quoted random-error units plus the magnitude of any separately documented systematic correction may be reported as a sensitivity convention, but never as calibrated joint 95% confidence. If uncertainty meanings or needed systematic bounds are absent, do not claim a robust rank or validation PASS.

## 4. Frozen diagnostic acceptance

Hypothesis \(h(x)=a+b x\) with \(0\le a\le1,\ 0\le a+b\le1\); no additional nonlinear basis or post-hoc filter removal. For each band take the independent calibrated \(\bar x_i\)-interval and \(r_i\)-interval. Treat their Cartesian uncertainty rectangle as conservative unless a tighter joint region is supplied. A candidate coefficient pair is compatible with a band if the range of \(a+b\bar x_i\) on that interval intersects its observed \(r_i\)-interval.

1. On the four training bands only, form the complete physically constrained feasible coefficient set \(C\). Require at least two independent effective-mean intervals strictly separated; require positive admitted spectral variance. Empty \(C\) is an affine-model inconsistency under the admitted error envelopes, not permission to retune.
2. A conditional rank-margin PASS requires \(\inf_{(a,b)\in C}|b|>0\) and a positive lower bound for \(\mathrm{Var}_q(x)\). For any admitted exact affine model, the determinant in this coordinate is \(D_x=b\mathrm{Var}_q(x)\); report its signed interval, not only a best-fit slope. Do not use the held-out data to tighten this precomputed margin. With missing q/calibration bounds the margin is HOLD.
3. Freeze prediction sets for all three validation bands by carrying \(C\) and the independently calibrated effective-mean intervals forward. Reveal independent component photometry only after freezing. Report whether each observation interval intersects the corresponding prediction and whether the *same* coefficient pair can satisfy all the validation intervals together. The latter is necessary because separate pairwise matches may require different coefficients.
4. Outcomes: (i) training and joint validation compatible + sign-separated conditional margin = diagnostic support on this bounded pilot; (ii) joint validation incompatible = falsification of this stipulated affine model within the declared uncertainty envelopes; (iii) zero-inclusive margin or very wide validation predictions, even with compatibility = inconclusive; (iv) missing data, uncertainty, independence, response or support = HOLD. No p-value or exact-physics claim. Report all 16 outcomes, full per-band intervals/widths and denominators, missingness and split provenance, with no replacement of failures. Do not claim a survey success rate or an exact shape/continuum prior.

## 5. Stop condition and next authorized deliverable

At present the Gold endpoint/schema and independent held-out component data are not verified, and no independent source-specific photon q or effective \(\bar x_i\) calibration is in hand. These are real blockers, even before the separate ideal pupil/pose/count admission. **Do not download a large catalog, substitute an unrelated public catalog, select a promising row, or fit anything.** Only reopen upon obtaining an authenticated bounded schema/row-access path and the listed calibration/validation receipts, under explicit authorization. The existing Euclid same-state projection gate is unchanged. A useful result here may be rejection of a simple source prior; it is not an optical hardware or physical shear-validation claim.
