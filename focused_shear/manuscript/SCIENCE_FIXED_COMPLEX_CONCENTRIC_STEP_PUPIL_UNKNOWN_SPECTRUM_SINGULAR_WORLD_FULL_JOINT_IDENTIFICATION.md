# Fixed known finite concentric complex disk-step pupil extends singular positive-world exact joint uniqueness with unknown spectrum
**Analytic extension candidate, independent review requested.** Consider fixed known wavelength-invariant normalized concentric complex amplitude step pupil, written as a finite sum of disk indicators with distinct positive radii r_j (merge identical disks and drop zero combined coefficients), outer nonzero radius normalized to 1. Relative complex amplitudes c_j fixed, normalized total pupil energy nonzero. True normalized spatial PSF scales by the known positive reciprocal outer cutoff s∈[L,S], L>0. Unit admitted gain, zero chromatic displacement, same fixed known native square, actual ordinary HIT or pooled MISS. Two arbitrary positive compact joint probability laws P^± on [L,S]×K_R, with **unknown possibly different arbitrary spectral marginals**, satisfy identical actual mean on a nonempty open real 2D pose patch. If spatial marginal of only one positive world is singular relative to planar area, then the two full joint laws coincide. No common spectral density or per-color mass prior. This is fixed finite disk step shape only, not arbitrary apodization, unknown calibration, arbitrary diffuse injectivity, finite counts/noise, or apparatus.

## 1. Actual physical diagonal/cross pupil and signed central germ
Previously physically admitted normalized OTF, with actual radial argument y=s|k|, pupil shift separation 2y:
\[
H(y)=\frac{\sum_j|c_j|^2r_j^2P_{\rm clip}(y/r_j)+2\sum_{j<l}\operatorname{Re}(c_j\overline c_l)C_{jl}(y)}{Z},
\quad Z=E/π>0.
\]
P_clip genuine clear normalized disk overlap (zero at/above normalized radius1), C_jl genuine unequal radii overlap divided by π, constant min(r_j,r_l)^2 for y≤|r_j−r_l|/2, extinct at/above (r_j+r_l)/2. This is literal autocorrelation of given complex finite disk sum: ordered cross overlaps coincide by radial symmetry, combine to real coefficients. H real radial, |H|≤1 by Cauchy–Schwarz autocorrelation, compact support y≤1, not necessarily nonnegative away from center. Physical incoherent intensity normalized squared modulus nonnegative, known scale. Define
\[
 C_0=2\sum_{j<l}\operatorname{Re}(c_j\overline c_l)\min(r_j,r_l)^2,\quad D_0=\sum_j |c_j|^2r_j^2 .
\]
Normalization Z=D_0+C_0>0 exactly at zero. Complex phases can produce negative C_0; never need C_0 positive.

Let Δ=P^+−P^- finite signed joint measure, TV≤2. For actual pre-square Fourier of real pose mean difference,
\[
 F(k)=\int H(s|k|)e^{-ik\cdot x}dΔ(s,x).
\]
True square convolution factor continuous nonzero near0, bounded frequency support |k|≤1/L and normalized positive integrable PSF yield actual mean difference entire in complex spatial pose by compact frequency inverse, hence real analytic. Equality on open real 2D patch ⇒ plane equality ⇒ F zero near0 (only local square-factor division, no division through remote sinc zeros, no new Fourier observation).

Choose real unit direction e and native signed coordinate z. Let G(z)=∫ e^{-iz e·x}dΔ, entire. Finite distinct radii and compact s supply fixed positive guard: |z|S below every r_j and every positive half-difference |r_j−r_l|/2 (guard for pairs vacuous if one). On corresponding true real central signed intervals all same-radius clear terms active and all unequal cross terms literally saturated. The native clear primitive P analytic near0 obeys P(z)+P(−z)=2. Therefore the **actual** two analytic germs from positive/negative radial signed means are
\[
 A_\pm(z)=Z^{-1}\int [\sum_j |c_j|^2r_j^2P(\pm sz/r_j)+C_0] e^{-iz e\cdot x}dΔ.
\]
A_+ zero on small positive real signed interval, A_- zero on small negative, both analytically zero. Their average is exactly (D_0+C_0)G/Z=G. Thus G≡0 entire for every e; true unweighted total spatial marginal difference μ_0=0 by all-direction Fourier uniqueness. **Unknown spectral marginals need not have equal any weighted masses to obtain this.**

In particular, if positive P^+ spatial marginal is supported on area-zero Borel set N, then its equal positive counterpart P^- spatial marginal also supported there. Positivity forces |Δ|≤P^++P^- supported on [L,S]×N, so every bounded spectral-weighted signed spatial marginal is singular. Alternatively whole theorem also shows Δ=0 directly if spatial total-variation marginal of Δ singular (without assuming individually singular worlds). No prior support of competitor imposed.

## 2. Genuine native upper diagonal-clear sum, no mixed overlap continuation
Because G=0, the **same true source** central A_+ zero implies
\[
 \sum_j|c_j|^2r_j^2\int P(sz/r_j)e^{-iz e\cdot x}dΔ=0
\]
locally. Continue each clear primitive to its genuine native upper-half-plane branch P_+, anchored at real active center, root branch at ±1 on boundary. For fixed positive s,r_j, z↦sz/r_j maps upper half-plane to itself, no branch edge crossed inside. Uniform compact holomorphic bounds on compact upper z sets and all permitted s justify integration of finite Δ (including spectral atoms), and finitely many terms. Thus sum zero throughout upper half-plane. Crucially no analytic continuation of actual moving/clipped unequal overlap, no hypothetical separately measured clear component, and no assumption of positive total H. The removal of all mixed terms uses only their **actually saturated constant central value** and identified G.

For |z|>1 in upper half-plane the dual-audited clear primitive expansion is
\[
 P_+(z)= (2i/π)z^2-(2i/π)\operatorname{Log}z+b_P+\sum_{n≥1}p_n z^{-2n},\quad
 p_n=(i/π)\int_0^1v^{n-1}P_{\rm clip}(\sqrt v)dv.
\]
All p_n nonzero, |p_n|≤1/(π n) since true P_clip positive inside and ≤1. This follows integrating the upper root sqrt(1−z²)=−iz(1−z^−2)^1/2 or preceding Stieltjes identity. No physical exterior signal; this is a consequence of the native zero germ. See dual-audited v142 clear/annulus unknown spectral marginal theorem for complete derivation. Take positive real upper boundary t≥max(2,2/L), so st/r_j≥2, series uniformly converges in all admitted s, finite j; native Log(st/r_j)=log s+log t−log r_j. Integrate termwise: constant anchor, log t, log r_j multiply G(t)=0. Thus all-angle exterior identity for actual weighted signed spatial marginals μ_f(A)=∫_{[L,S]×A}f(s)dΔ:
\[
 a,t^2\widehat μ_2(te)+b\,\widehat μ_{\log}(te)+\sum_{n≥1}a_n t^{-2n}\widehat μ_{-2n}(te)=0,\tag{E}
\]
\[
 a=\frac{2i}{π}\sum_j |c_j|^2,\quad
 b=-\frac{2i}{π}\sum_j |c_j|^2r_j^2,\quad
 a_n=p_n\sum_j|c_j|^2r_j^{2+2n}.
\]
Subscripts 2,−2n denote weight s^2,s^−2n; log denotes log s. Correct outer-scale r cancellation in the quadratic coefficient, log constant contribution eliminated by unweighted G only. One could divide all coefficients by positive Z, immaterial. Every coefficient nonzero because each sum consists of nonnegative terms with at least one positive (outermost nonzero coefficient), radii strictly positive, p_n≠0. Bound |a_n|≤(∑|c_j|²)/(π n) since r_j≤1. No cancellation by complex phases, which only affected removed cross constant. No claimed uniformity as radii/c_j or energy vary.

## 3. Singular induction and joint measure recovery
For finite Δ TV D, ||μ_log||TV≤D max|log s|, ||μ_-2n||TV≤D L^-2n. From (E), all real unit directions and t≥max(2,2/L),
\[
 |\widehat μ_2(te)|≤ |a|^{-1} t^{-2} [|b|D\max|\log s|+D\sum_{n≥1}|a_n|(Lt)^{-2n}]=O(t^{-2}).
\]
Low frequency bounded by TV. All-angle decay O((1+|k|²)^−1) implies spatial 2D H^q density for every 0≤q<1 by polar Plancherel, since integrable squared weighted Fourier bound; in particular AC. But every weighted marginal is singular under stated positive-world premise (or singular variation condition), hence μ_2=0. Then (E) and b≠0 imply same O(t^-2) for μ_log, hence zero. Induct for each fixed m≥1 after previous μ_-2n=0: nonzero a_m yields
\[
 |\widehat μ_{-2m}(te)|≤D L^{-2m}|a_m|^{-1}
              \sum_{j≥1}|a_{m+j}|(Lt)^{-2j}=O_m(t^{-2}).
\]
Again AC plus singular ⇒ zero. This does not require uniform m constants or differentiability of spectral measure. All μ_-2m vanish including μ_0. On fixed positive compact calibrated [L,S], polynomials in s^-2 dense in continuous spectral tests by Stone–Weierstrass. Every spatial continuous test times those polynomials integrates to zero against Δ; product test algebra dense on compact product, so signed Δ=0. Thus even initially unknown spectrum and the whole joint source probability exactly recovered; conditional laws determined only a.e. under recovered marginal. No assertion of pointwise conditional at zero-mass colors, uncalibrated wavelengths or latent variables at same s.

## Exact dependencies and scope
Known finite-disk-sum normalized physical formula and signed central coefficients: `optics_fixed_finite_concentric_complex_radial_step_pupil_sharp_finite_N_known_point_axial_spectral_W1_confluent_Abel_extension_physical_dependency_audit_20261224.md` (with physical admission predecessor there). All-angle native clear primitive expansion/positive singular world unknown incident spectrum and Fourier density induction previously dual-audited `optics_clear_Airy_and_known_hard_annulus_unknown_incident_spectral_marginal_singular_positive_world_exact_joint_uniqueness_20261224.md`. The explicit finite diagonal sum exterior coefficients above supply every needed new step. Fixed finite distinct radii essential to strict common central saturation of *all unequal overlaps*; no continuum radial apodizer or wavelength-varying relative complex coefficients assumed. If pupil changes across worlds, or normalization/phase/shift/throughput unknown, this proof does not transfer. This is full exact 2D open-pose ordinary true law, not a finite pixel list, arbitrary spatial competitor uniqueness for diffuse truth, inverse modulus, statistical dose or hardware. Request independent math and physical review. No numerical execution.
