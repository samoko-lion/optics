# Independent calibration gate for a known low-rank chromatic source

**Status: a concrete public-data candidate exists, but exact source-prior and optical-operator admission is HOLD.** This is a bounded document-only check. No object was selected, archive/cube downloaded, fit executed, external party contacted, or real instrument qualified. The result does not reopen the separate Euclid COSMOS projection gate.

## 1. What must be independently supplied

The restricted exact theorem assumes normalized conditional spatial laws of the form
\[
 \mu_s=(1-h(s))\mu_A+h(s)\mu_B
\]
with fixed, compact, registered, nonnegative unit component laws, known incident spectral density \(q\), and known photon fraction \(h\in[0,1]\). A low-rank source model is extra information, not a consequence of a single broadband record. The same reasoning extends as an admission specification to several known mixing weights; it is not a generic rank-three recovery theorem.

For actual spectra, measure the component flux densities in a consistently registered sufficiently complete aperture. If \(F_{j,\lambda}\) is energy flux per wavelength, the incident photon weight is proportional to \(\lambda F_{j,\lambda}/(hc)\) times the wavelength-to-\(s\) Jacobian. When using the effective admitted spectrum instead, also include the calibrated common wavelength throughput. Then
\[
 h(s)=\frac{A_B(s)}{A_A(s)+A_B(s)},\qquad
 q(s)=\frac{A_A(s)+A_B(s)}{\int (A_A+A_B)}.
\]
The common wavelength-only throughput cancels in the fraction but changes the effective spectral density. An unresolved composite SED, stellar-mass B/T, or a band-integrated flux fraction is not this continuum function. Distinct spatially varying component throughput would require a different model.

Independent calibration should therefore supply (a) separate component flux/SED estimates and uncertainties on the admitted interval, (b) evidence that the normalized spatial distributions are achromatic across the components' spectra, or a certified residual for their approximation, (c) the common registered aperture, flux completeness, wavelength/throughput mapping, PSFs and uncertainty, and (d) intervals for the appropriate spectral moments and the rank margin. The ideal optical theorem also needs its own independent known normalized pupil/cutoff and actual pose/count admission. It does not follow from the galaxy calibration.

## 2. A directly testable algebraic gate, conditional on that prior

For the already audited two-component theorem the useful spectral leverage is
\[
 D=\mathbb E_q[sh]-\mathbb E_q[s]\mathbb E_q[h]
   =\operatorname{Cov}_q(s,h)\ne0.
\]
The published theorem's special fixed example has \(q=1/2\), \(s\in[1,3]\), \(h=s/4\), yielding \(D=1/12\). A real calibration must instead bound its own \(D\); use jointly propagated moment uncertainty (or sound conservative intervals) with zero excluded. A sign-separated margin verifies only the spectral rank condition, not the exact source model.

If an affine fraction \(h=a+bs\) is independently stipulated, a calibrated photometric response \(T_i\) to the common photon measure gives
\[
 r_i=\frac{\int qT_i h}{\int qT_i}
     =a+b\bar s_i,\qquad
 \bar s_i=\frac{\int qT_i s}{\int qT_i}.
\]
Two distinct effective \(\bar s_i\) supply a full-rank two-coefficient calibration within this assumed affine model. These are response-weighted means, not just filter labels or nominal pivot wavelengths. Additional bands/held-out spectral information can test residuals and conditioning. Finite band measurements alone cannot prove that the continuum fraction really is affine. Likewise an empirical fit choosing two component templates cannot establish exact component separability by construction. A useful approximate admission needs separate limits on spectral-weight error and conditional spatial residual (e.g. a calibrated integral of their TV discrepancy against q), plus the target's support/tensor reserve. No finite-dose/shear-error transfer is asserted here.

## 3. Direct primary-source evidence: two feasible calibration-side candidates

| Primary source | What is documented | What is not certified |
|---|---|---|
| Dimauro et al. (2018), *Multiwavelength bulge-disc decomposition in CANDELS*, MNRAS 478, 5410–5426, [DOI 10.1093/mnras/sty1379](https://doi.org/10.1093/mnras/sty1379), [primary full paper](https://academic.oup.com/mnras/article/478/4/5410/5004864), §§5.3, 6–8. | About 17,600 H-selected objects, four to seven imaging bands (roughly 430–1600 nm). The paper explicitly reports component SED points with band flux uncertainties, stellar-population SED fits with 500 Monte Carlo realizations for derived quantities, and three released tables linked by identifier. The selected-model/Gold table has per-band structural measurements/errors; other tables give alternative fits/classification and derived stellar populations. Typical reported magnitude errors are about 0.2 for bulges and 0.1 for discs, worsening for faint components. Section 5.3 describes simulation-based error assignment and coupling of multi-band fits; the original GALFIT error estimates are not sufficient. The paper's [project page](https://lerma.obspm.fr/huertas/form_CANDELS) is a release locator. | Not exact conditional photon fractions over a continuum or independent spatial profiles. Component SEDs and structural parameters are inferred from a multiband model, not known physical source truth. The quoted typical errors are not a rigorous joint per-target uncertainty region. A complete cross-component/cross-wavelength functional covariance was not verified. |
| Johnston, Häußler, Jegatheesan et al. (2022), *BUDDI-MaNGA I*, MNRAS 514, 6120–6140, [DOI 10.1093/mnras/stac1725](https://doi.org/10.1093/mnras/stac1725), [primary arXiv](https://arxiv.org/abs/2206.08877); Jegatheesan et al. (2024), *BUDDI-MaNGA III*, A&A 684 A32, [primary full text](https://arxiv.org/html/2402.00959v1). | Spatially resolved IFU spectroscopy enables parametric decomposition of a galaxy's component spectra. The follow-on DR17 study reports component spectra for 1,452 decomposed galaxies. In the 2022 Data Availability statement, underlying MaNGA data/VACs were public; release of its additional decomposition products was described as future work after DR17 fits. | I have not independently verified a currently public full component spectral-vector product with the needed component/wavelength joint covariance. The historical availability statement cannot establish that later products remain unavailable. Parametric decompositions carry source-profile and wavelength-dependent fitting assumptions. |
| [Official SDSS DR17 MaNGA data model](https://www.sdss4.org/dr17/manga/manga-data/data-model/), [official access](https://www.sdss4.org/dr17/manga/manga-data/data-access/). | Public LOGCUBE/LINCUBE data include wavelength, spectral energy flux, inverse variance, masks, LSF/resolution and exposure metadata. LOGCUBE has 4,563 logarithmic wavelength samples and 0.5 arcsec spaxels; LINCUBE spans approximately 3622–10353 Å. Flux is in energy units per Å per spaxel. Reconstructed broad-band images/PSF estimates and spatial correlations, plus independent griz preimaging flux, inverse variance and PSF, are documented. | The standard DRP/DAP products do not supply true decomposed bulge/disc conditional laws. Per-voxel inverse variance is not a joint two-component continuum uncertainty envelope. Finite field, wavelength resolution, masked samples, component confusion, lines/kinematics, aperture completeness and PSF/flux calibration need checks before a known-fraction model is admitted. |

## 4. Relation to the already checked color-gradient literature

- Voigt et al. (2012), MNRAS 421, 1385, [DOI 10.1111/j.1365-2966.2011.20395.x](https://doi.org/10.1111/j.1365-2966.2011.20395.x), §2.5 Eqs. 9–11 and §§4–6, explicitly model a sum of component-specific chromatic convolutions and use a known composite SED but infer component color information using multiband observations. The composite SED is not a known decomposition.
- Semboloni et al. (2013), [DOI 10.1093/mnras/stt602](https://doi.org/10.1093/mnras/stt602), §2 Eqs. 1–5 and §5.1 Eqs. 22–25, introduce wavelength-weighted photon quadrupoles and fit an affine local spectral model from two filters. Their simulations stipulate component SED templates/B/T as inputs; empirical affine interpolation is not a calibration of the exact known-fraction continuum assumed here.
- Er et al. (2018), MNRAS 476, 5645, [DOI 10.1093/mnras/sty685](https://doi.org/10.1093/mnras/sty685), §3 Eqs. 8–9 and the multiband reconstruction sections, use component templates and infer local SEDs from band imagery. This is relevant prior modeling practice, not evidence of a known exact fraction or real annular target-row transfer.

These works make the restricted prior scientifically recognizable. They do not convert a fit into the known source information assumed by an exact inverse theorem.

## 5. Proposed concrete public-data gate, not yet opened

**First choice: one CANDELS Gold two-component entry, with all relevant bands and uncertainty.** The publication documents the needed band-level component measurements and uncertainties; choose no target until the independent gate is approved. Predeclare the comparison band, require a stable cross-table identifier, separately nonzero component fluxes and uncertainty, measured per-band profile and PSF calibration, and the actual response-weighted definitions above. Use the finite band constraints to screen/falsify a prescribed affine mixing model and seek a rank margin. Do not fit the same broadband image and call the recovered fractions independent. Reserve distinct calibration bands or independently acquired spectroscopy; keep any held-out broad image independent. A good fit is not proof of exact continuum rank.

**Stronger possible next gate: independent MaNGA DR17 spatial spectroscopy.** Only if genuinely separated component spectra, aperture-completeness/registration and an uncertainty model are available can their photon-converted moments supply the rank interval above. This is a realistic source-calibration side experiment in existing public data, not a claim the IFU already provides the exact prior. No plate-IFU or other target key has been selected. No data were inspected at object level.

**Decision rule:** until one such independent receipt supplies (i) calibrated (q,h) or sound moment bounds with nonzero rank margin, (ii) source-model residual and flux/registration envelope, and (iii) independently qualified broad-image operator, mark exact transfer **HOLD**. Finite-band rank conditioning can still be a useful negative/positive *model-based* calibration check without (iii). Any external calibration uses a different information budget from the theorem's one-image law. There is no claimed real instrument performance, demonstrated shear recovery, exact model admission, or literature priority.
