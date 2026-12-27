# Independent recovery audit: 12 historical external replay source streams and the stage narrative

**PASS for all 12 source-byte identities and for inert inclusion under the static safety/provenance rules below.** No preserved script was executed, imported or compiled. No retrieval URL was followed. No science, calibration, blind-input or other data payload was read; no fit, simulation, waveform, observational replay, or Git edit was performed. SHA-256 was used solely as byte integrity checking. The static narrative review is separate from original source authentication.

## Exact source identities

I extracted each source stream using its documented original LF convention, checked the byte count and hashed the preserved literal bytes, and located each full digest again in an older stage-specific historical record (not just in the new extraction map). All matched.

| Stage/source role | Bytes | Matched historical SHA-256 |
|---|---:|---|
| 362 STIS historical GD153 scorer | 5092 | `6b7f54da9e11ad4c6ba13456f790df81c63155a49f484687d3869769a0f86302` |
| 367 STIS modern frozen mask | 4358 | `e322e568780dd49b2b4fd8daff1d43e7f41c1f37c5369df759a14b6616ae5154` |
| 370 TESS raw compression | 3219 | `e9f78a374480e8dc6d37ec5a287b49e68008d63dde369bdb32f0c13b0ad1b0c1` |
| 380 Gaia same-sample fit | 3193 | `0a3bd73f8fe700f7a434f29d1571e6bf983c70f7cc070869789f15ea54d77579` |
| 381 Gaia bright-control fit | 3492 | `d1e4edbbef57bae12df6a78b8693b2927874d3ea0a8f8b497e2e9f54731ed513` |
| 381 Gaia text-format parity check | 1640 | `9f112fdde58fcc3aa650ae4debb3208946f8bd23247e480baa38c86a31af77ca` |
| 382 Gaia fixed probe injection | 2536 | `16046935c94ec8a7b1bf604af32c2f11e818da638cc94c45bddbfc8020384ec5` |
| 386 NIRISS six-spectrum fit | 2238 | `62679b0026d717fdb65585fb4a9b3e9b2f6bda83c25f553b164c4f8c742657cc` |
| 387 NIRISS native cross profile | 1461 | `2c8d71b3c2e0f2cadea4d83f99af707477f171bff3d77951faccbb0c813c456c` |
| 388 NIRISS WCS geometry | 1834 | `1943d63b23c606ca7f0ac8349234610199dd4df7cf4947791872236e5ae38203` |
| 388 NIRISS cross-only closure | 1809 | `ef98f5a122c55753868113a1c302c9e90a265c058d44e398ff3e02f52fa63095` |
| 390 NIRISS equal-dwell Fisher | 3792 | `8e1462ad4e0940e3bef9ed8a5e3e3409c9cdf23318ddfdc250aeeca20a8b7451` |

LF convention is nonuniform: 367 STIS, 370 TESS and 380 Gaia fit need the documented extra terminal LF; 381 Gaia bright fit has no terminal LF; all others in this table have one. These are original source streams given new descriptive archive labels, **not** proven original relative filenames in the absent post358 package. Do not normalize their line endings, strip originals, or modify content while retaining the old hash. A new per-member recovery manifest is distinct from the absent historical 92-member manifest and full Stage358 archive.

## Inert inclusion and path screening

- Only Stage362 runtime code connects to network endpoints: anonymous public STScI MAST FITS and HST CRDS HTTP Range retrieval for specifically identified, previously analyzed public inputs. It writes local cache/training products if executed. Its historically held science splits are published archive content already used in that replay, **not** the separate unreleased live blind escrow. This audit neither contacted those services nor reopened these splits. Other source streams invoke historical local analysis routines or load named local files from prior stages; none needs an authenticated data request in the preserved body. Some would write local fit/Jacobian/cache/verdict artifacts if run.
- Eight streams embed generic, non-portable project temporary-directory paths: Gaia 380, both 381 files and 382; NIRISS 386, both 388 files and 390. The other four use relative files and/or the public provider URLs. No personal account names, secret/authorization/cookie fields, private-note or session paths, opaque current workspace IDs, blind-truth file keys or restricted payload routing appear in the 12 bodies. The ordinary stage-directory strings describe past execution layout, not a protected access capability. Include as **inert historical source only**, with a non-portability/no-execution/no-retrieval README. Where an archive prohibits even these obsolete local path literals, hold that exact source and name/hash a separate portable derivative; never claim the adjusted text matches the original.
- A source hash says nothing about presence, byte identity, calibration or rights of its historical FITS/HDF5/NPZ inputs or stdout. Do not fetch, include or duplicate raw observation inputs, credentials, blind keys or the private extraction map. Previously sealed public archive components stay intact and distinct; no new extraction of their science members here.

## Narrative acceptance and copy corrections

The historical results are faithful to the saved receipts with these tight wording edits. They concern the older public replay gates, not the main ideal Airy/shear proof or empirical transfer.

1. **NIRISS:** replace “in the current calibration” by “in the historical reprocessing pinned here (`jwst_1584.pmap`)”; release IDs of an older notebook and this specific historical processing should not be presented as a fresh API check. If retaining the Stage390 numeric example, give its conditioning: cross width 1.5 px, astrometric-prior SD .10″, independent nominal wavelength-zero-point prior SD 1 nm and diagonal noise model. It is equal modeled useful dwell, not measured A/B precision. Retain residual RMS 4.39–12.16 and the Stage391 nontransfer of local calibrated priors; the third-pair Stage389 result was withheld from the recalculation's fit only, **not chronologically blind**. Specify the six extracted and matched native products/arrays as missing dependencies rather than recovered source bytes.
2. **STIS:** the same-visit contrasts use the named coherent cross-power, not absolute photometric precision. Keep the one pre-fixed blue subblock reversal on the July check, unscored June 25 reciprocal training and strict 77/100 (<80) modern stop. The documented Stage364 substitutions not reproducing the source digest are a missing original, not a validation failure of the historical result. Retain no inference about contemporaneous lamp/science observations or general resource superiority.
3. **TESS:** the Stage370 old result digest identifies the historical 80-row body but does not recover it. Clarify “other preserved whole-source texts were not admitted as hash-matched in this recovery”; at least Stage371 has a historical source pin, which is not the same as a verified matching body. Keep the Stage374 29-pixel aperture/time/QUALITY conditions and Stage375 scope: recorded corrections leave the decay mismatch unchanged in that aperture, no support for reconstructing a physical 2-s flash or for identifying the cause. Virtual-column residual supports the offset transformation only, not native lossy quantization inversion.
4. **Gaia and PACE:** exact text-format equality covers the named released CSV/VOTable subset, not original FITS/unreleased precision or catalogue fit parity. The probes are fixed injected pseudo-spectrum sensitivities, not measured lines, and narrower/larger probe findings do not produce a physical retention prescription. PACE metadata and prior-model context do not supply contemporaneous matched effective-radius truth or an isolated calibration-error mode.
5. **F444W/MUSE:** the earlier intact archive is a separate verified object. “Center beats both symmetric pairs” is a same-reference-star, fixed held-out center-target detector-space diagnostic, not independent pointings/contrast/throughput, equal total science budget, or a qualified extra-roll-versus-dither decision. The science ROI can subtract real structure; the blind injection was not performed. If there is any ambiguity about a proposed public held object's provenance, omit its identifier and keep the coarse morphology/HOLD scope. Do not describe this as a scientific replay of the existing sealed survey transfer gate.

There is no original complete historical tree restoration, new raw inputs or outputs, code-run receipt, new prior-art search, instrument calibration, or new survey result. Stage359–396 narrative is a fresh scope/provenance reconstruction; its own new digest is distinct from the individually authenticated source bytes.
