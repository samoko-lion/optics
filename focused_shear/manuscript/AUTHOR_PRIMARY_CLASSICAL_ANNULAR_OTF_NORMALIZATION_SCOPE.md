# Classical annular OTF citation and coordinate cross-check (author-only; 2026-12-24)

**PASS for classical optical geometry credit, not for any new inverse theorem.** Read the publisher abstract and a public primary dissertation's explicit application of the same annulus overlap. No new optical calculation run or instrument claim.

## Primary sources and exact scope

- Edward L. O'Neill, *Transfer Function for an Annular Aperture*, JOSA **46**, 285–288 (1956), [doi:10.1364/JOSA.46.000285](https://doi.org/10.1364/JOSA.46.000285). The [publisher abstract](https://opg.optica.org/josa/abstract.cfm?uri=josa-46-4-285) states that the intensity-PSF Fourier transform has an analytic annular expression agreeing with pupil autocorrelation, parametrized by inner/outer radius. His [erratum](https://doi.org/10.1364/JOSA.46.1096_1) is listed by the publisher. Full paper equations and erratum text remained subscription-restricted; do not attribute specific equation numbers or claim direct readback of the corrected 1956 formula.
- M. J. Offside, *A Novel Heterodyne Interferometer for Scanning Optical Microscopy*, University of London/UCL Ph.D. thesis, November 1990, [official institutional full-text repository](https://discovery.ucl.ac.uk/id/eprint/10123866/1/A_novel_heterodyne_interferome.pdf#page=153), §6.2.2, printed pp. 152–154, Fig.6.3 and Eqs.6.11(a–d). Its actual interferometric transfer C12(m;0) is not our incoherent broadband HIT/MISS experiment. For its equal real binary annular pupils, however, the same normalized geometric convolution occurs. Eq.6.11 splits outer, inner and negative cross terms with denominator 1−ε²; (a),(b) give equal-disk terms cut off at normalized frequencies 1 and ε; (c) explicitly gives internal containment and extinction of the cross term at (1−ε)/2 and (1+ε)/2. Fig.6.3 labels outer diameter 2a, inner diameter 2aε, and pupil-center shift mλf; Eq.6.11(d) sets Ω=m/m_max. The thesis cites O'Neill as ref.76 and flags a typographical issue in the earlier expression. The extracted text's auxiliary angle expression is itself suspect on the geometric endpoint test; page image was unavailable. Therefore do not copy that auxiliary-angle formula mechanically. The independently checked geometry below is an unambiguous alternative, not a quotation.

## Exact coordinate and normalization check

Let R be the outer radius, ρR the inner radius (0<ρ<1), D=2R, and d the separation of pupil centers. For disks of radii b,c write K(b,c;d) for their intersection area. It is π min(b,c)² for 0≤d≤|b−c| and zero for d≥b+c. In the strict lens region the elementary sector-minus-triangle expression is

K(b,c;d) = b² acos[(d²+b²−c²)/(2db)]
          + c² acos[(d²+c²−b²)/(2dc)]
          − ½ sqrt[(−d+b+c)(d+b−c)(d−b+c)(d+b+c)].

This follows by splitting the lens at the common chord and using its two circle-sector angles; the radical is four times the triangle area. It avoids all auxiliary-angle and branch-convention ambiguity at tangency.

For the real annular amplitude P=1_{B_R}−1_{B_{ρR}}, expanding its autocorrelation gives the incoherent OTF in the unit admitted mass convention:

H_ρ(t) = [K(R,R;2Rt) + K(ρR,ρR;2Rt) − 2K(R,ρR;2Rt)] / [πR²(1−ρ²)],    t≥0.

Checks: H_ρ(0)=1 since the three area terms at zero give πR²+πρ²R²−2πρ²R²; H_ρ(t)=0 for t≥1. With h(t)=2/π[acos(t)−t sqrt(1−t²)] for 0≤t≤1 and zero above 1, the first two normalized area terms are h(t), ρ²h(t/ρ). The normalized negative cross term is −2ρ² up to ℓ=(1−ρ)/2, the unequal-disk lens value −2K(R,ρR;2Rt)/(πR²) on ℓ<t<u=(1+ρ)/2, and zero beyond u. This matches Offside's explicit three constituent ranges. These are four geometric transition radii ρ,ℓ,u,1 (some can coincide), not four independent observations. Do not use absolute square again: the autocorrelation already is the incoherent OTF. The conditional PSF's zero-frequency normalization is not a finite crop or an incident survival factor.

In image-plane cycles per length, d=λf|ν| for focal length f, so t=λf|ν|/D=|ν|/ν_cut. For angular cycles per radian, d=λ|ν_ang| and t=λ|ν_ang|/D. Thus at a fixed registered geometry, t=s|ξ| after using the theorem's reciprocal-cutoff units; ε=ρ, Ω=t (radial absolute frequency). A 2π factor is needed only if converting from cycles to angular Fourier frequency. Across s∈[L,U], a transition at t=γ spans |ξ|∈[γ/U,γ/L]. The outer/inner intervals separate strictly exactly when ρ/L<1/U, i.e. ρU<L. The cross activation/saturation intervals separate strictly exactly when ℓ/L<u/U, i.e. U/L<(1+ρ)/(1−ρ). Equality means geometric contact, not a proved inverse conclusion from this prior source.

**Manuscript-use recommendation:** cite O'Neill (1956, with erratum) for the conventional optical OTF; give the above self-contained overlap identity and coordinate definitions in the forward model. Offside §6.2.2 is an accessible exact cross-check of normalization, radius ratio and transition ranges, not a claim about incoherent source covariance or a substitute for the original inaccessible equations. The spectral target row classification, positive actual broad-source equal-law converses and true-count results remain separate proof obligations. No priority, telescope-calibration or physical experiment claim.
