<!-- Independent mathematical and physical scope reviews PASS for this declared result. New proof record, not recovered original bytes. -->

# Hard-annular continuous pure spectral rows: no known q needed for the strict cross log recovery, and cubic touching witnesses are log-neutral

Narrow deterministic mathematical candidate, independent review requested. Same fixed calibrated normalized hard annulus (0<\rho<1), registered known native square, unit admitted gain and zero displacement, positive compact nondegenerate spectral bracket [L,S], arbitrary positive unit joint source probability P on [L,S]×K, fixed compact spatial admission K with an interior ball for positive alias lifts. Spectral marginal is unknown, arbitrary dependence on position. Actual exact ordinary HIT/MISS mean field on nonempty open real two-dimensional pose patch. No conditional moment, covariance/shear, finite/noisy or other pupil claim.

## 1. Exact incident scalar log when the cross collar is strict

Write \(l=(1-\rho)/2,u=(1+\rho)/2,Z=1-\rho^2\). Physical normalized hard-annular OTF is \(H_\rho(y)=[P_{clip}(y)+\rho^2P_{clip}(y/\rho)-2C_\rho(y)]/Z\), with actual clear disk P_clip and actual normalized mixed overlap C. Here P_clip refers to a known optical function, not the joint source P. Actual square convolution of the normalized bandlimited pre-square field is real analytic in the pose, so equality on open pose patch implies equality globally, and known square Fourier factor nonzero near origin determines the pre-square field there. The same factor's zero sets have empty interior; pre-square field is continuous, so its full real Fourier values are exactly determined. No Fourier data or auxiliary optical channel is added.

For direction e, set \(G(z)=\int e^{-iz e\cdot x}dP(s,x)\), an entire characteristic by compact support. Same-source positive/negative native optical germs around zero have even hard-annular optical part 1 and saturated cross C=ρ². Thus their half sum determines G(z). Adding back the saturated cross term determines native summed clear germ \(A(z)=\int[P_{native}(sz)+\rho^2P_{native}(sz/\rho)]e^{-iz e\cdot x}dP\). Its two actual analytic continuations through upper and lower half-planes give opposite imaginary clear lips beyond each component cutoff and the real active clear value inside each cutoff; at cutoff both lips vanish. Arithmetic average gives the physically clipped, real-frequency summed clear field on positive t, always with the *same* source factor (no conjugation). All integrands are uniformly bounded approaching compact real nonzero t by compact s and x and continuity of those clear lips. This already audited sum split works regardless of inner/outer clear-support overlap. Subtract the measured total annular Fourier field multiplied by Z, divide by 2, to determine the isolated **physical cross** field
\[
Y_c(t)=\int C_\rho(ts)e^{-it e\cdot x}dP(s,x).
\]
Dependencies: strict scalar cubic donor optics_hard_annulus_strictly_separated_clear_cutoff_collar_actual_sum_lip_recovery_unknown_spectral_incident_scalar_s_cubed_exact_observability_20261224.md and previous complete cross-only separation donor optics_annular_cross_only_lips_log_recovery_independent_collar_20261223.md. Only the sum split is needed, not strict clear separation.

Suppose \(l/L<u/S\) (equivalently \(S/L<u/l\)). A real t₀ inside the nonempty interval (l/L,u/S) is in the strictly partial mixed-overlap branch for every s∈[L,S]. The physical derivative there is
\[
 C_\rho'(y)=-\frac{4}{\pi y}\sqrt{(u^2-y^2)(y^2-l^2)}.
\]
Choose its partial primitive with the actual real value at t₀s. Continue the same branch through the upper-right sector of |z|<u/S, circumventing the full lower-edge real interval [l/S,l/L] from above to a small positive z<l/S. A common path for all compact color arguments is available because the upper threshold is always ≥u/S, while the lower thresholds lie on the real interval; take positive real endpoints strictly away from all thresholds and the interior path with positive imaginary part. On a finite chain of small disks covering the path every s-scaled germ has a coherent branch from its real partial germ. The branch analytic continuation of C may differ from physical saturated C at the small endpoint; we do not equate them. Compactness, strict separation of the path from the moving singularities, and bounded entire source factors permit continuation under the finite joint integral. For the small positive z, on this common chosen branch
\[
 C_{cont}(sz)= c\log(sz)+b+E(s^2z^2),
\qquad c\ne0,\quad E(0)=0,
\]
where E analytic near zero. Indeed the derivative continues to c/y plus analytic odd powers, with \(c=-(4/\pi)(\pm i l u)\ne0\), and the constant b is determined by the fixed pupil and continuation branch. The logarithm convention is anchored by the upper path, with log(sz)=log z+log s for positive s and small positive z (any branch additive constant is absorbed into b). All constants independent of s, since the s-scaled paths are homotopic within the same partial-to-small-positive branch. The common origin expansion is uniform for s∈[L,S]; compact x gives uniform bounded spatial phases.

The continued known cross integral satisfies
\[
 \frac{Y_{c,cont}(z)-(c\log z+b)G(z)}{c}
 =\int\log(s)e^{-iz e\cdot x}dP+\frac1c\int E(s^2z^2)e^{-iz e\cdot x}dP.
\]
The remainder is O(z²) as z↓0. Consequently the exact actual field determines its limit \(\int\log s\,dP\). This extraction only takes the scalar leading coefficient, not any spatial derivative. It requires no known q, no conditional normalization of per-color masses used to correct a second spatial moment, and no additional incident spectral row: G is already known from the actual signed germs. At strict cross separation, log is identified whether or not clear supports separate, including clear touching. Nothing in this argument treats cross collar equality as an open interval.

## 2. Already accepted cubic touching signed density has zero DC log contrast

For cross overlap, to make a complete continuous span classification one needs true pure log alias evidence, rather than merely exhibiting a cubic alias. Conversely an existing cubic counterpair need not automatically rule out a mixed cubic+log row. Here the actual cubic construction is stronger: it is exactly log-neutral.

In accepted author optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md §§2–3 and independent Redteam audit, on [a,b] with a=ρb the bounded smooth closed-color polynomial Green test F(s,z)=Σ z^j f_j(s) has exact optical null at all actual real r; at z=0 its endpoint derivative functionals, up to finite scalar factors and the common denominator D(0)=1, are \(M_0D_s f\) at a and b, with
\[
 M_0=-s^{-1}D_s^2-2s^{-2}D_s.
\]
Therefore each boundary functional vanishes on log s: D_s log s=s^{-1}, and
\[
 M_0(s^{-1})=-s^{-1}(2s^{-3})-2s^{-2}(-s^{-2})=0.
\]
The held operator at zero has log s in its kernel, so the same Green identity on the smooth log test gives
\[
 \int_a^b \log(s) f_0(s)ds=0.
\]
Equivalently this is the particular evaluated boundary-row case of the previously audited strategy obstruction optics_annular_log_target_endpoint_green_flux_obstruction_20261223.md. No new operator or endpoint regularity required.

The already accepted unspun lift in SCIENCE_HARD_ANNULUS_PURE_SPECTRAL_POLYNOMIAL_EXACT_CLASSIFIER_SEPARATION_THRESHOLD.md multiplies each f_j by (-Δ_x)^jχ(x), χ normalized positive smooth compact. Thus its signed spectral marginal really is f₀(s)ds; its unit positive pair has zero differences in 1,s,log s, and nonzero difference in s³. For strict clear overlap ρS>L, embed the same touching interval strictly inside [L,S], extend its actual signed density by zero outside, and retain all four exact integral facts. No spectral differentiation after this extension. This is a genuine scalar contrast, not the prior zero-per-color spin construction.

## 3. Scope and exact conditional reduction

The independently developed actual D-finite compact adjoint gives necessary full-law continuous scalar span \(\operatorname{span}\{1,s,s^3,\log s\}\); this follows from the distributional Euler row \(E^2(E-1)(E-3)\) and compact test positivity on the stated broad class. Outside the span there exists an actual positive full-law pair. See optics_fixed_clear_and_integer_polynomial_radial_pupil_pure_spectral_continuous_target_exact_full_law_classifier_and_finite_supplied_continuous_moment_span_relative_interior_adjoint_20261224.md for the distribution test, and known annulus D-finite donor therein. Within the span, mass and s always known, cubic known if ρS<L, and log known if l/L<u/S by §1. At or above clear contact any coefficient of s³ is excluded even in a mixed row by §2, because the cubic alias annihilates log exactly.

A full pure-log alias at and beyond cross contact (l/L≥u/S) with nonzero incident ∫log s contrast would therefore complete the remaining scalar classification, independently of its s³ contrast. In clear-separated case s³ contrast of any actual alias automatically vanishes; in clear-contact/overlap case cubic has already been excluded by §2. Lower is separately checking the previously audited Mellin cross-touching unspin identity for this exact missing step. **This note does not assert that log alias until independently established.** Unconditional consequences here: if both strict separations hold the full necessary four-dimensional span is exactly identified; if cross separation strict but clear contact/overlap holds, exactly {1,s,log s}; otherwise the cubic coefficient exclusion and necessary span remain, log unresolved by this note. If the separate actual log alias passes, the natural completed answer is independent admission of s³ and log according to their two strict inequalities, but this is only a conditional algebraic reduction here.

No fixed-known q restriction, extra measured color labels, noisy field continuation, centered covariance, statistical or practical performance claim.
