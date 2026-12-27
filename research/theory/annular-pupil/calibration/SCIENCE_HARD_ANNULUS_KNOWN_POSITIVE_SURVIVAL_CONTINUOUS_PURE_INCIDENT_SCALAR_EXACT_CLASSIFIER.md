<!-- Independent mathematical and physical scope reviews PASS for known continuous positive-floor survival only. New proof record. -->

# Known strictly positive continuous survival: exact continuous pure incident spectral classifier for a hard annulus

**New narrow deterministic theorem candidate; independent mathematical and physical scope review requested.** Fixed known normalized hard-annular pupil 0<ρ<1, positive nondegenerate calibrated reciprocal cutoff bracket [L,S], fixed registered native square, zero displacement, arbitrary nonnegative unit true incident joint probability P(ds,dx) on [L,S]×K with common compact spatial support having nonempty interior. Unknown spectral marginal and arbitrary color/position dependence. Known color-only survival η:[L,S]→(0,1] continuous, strictly positive on the closed band, hence η_*:=min η>0. Survival depends only on calibrated s, independently of position/pose; surviving PSF normalized, unit admitted kernel. Actual ordinary HIT/MISS complete exact mean field on nonempty open real 2D pose patch. True unit total before survival; MISS pools rejection and spatial miss. No label, extra reference, measured spectral q, unknown optics, vanishing η, centered covariance, finite-count or statistical claim.

Let W be accepted ordinary unit-admitted hard-annular continuous pure spectral row space (v178): with l=(1−ρ)/2,u=(1+ρ)/2 and fixed s_ref>0,
\[
 W=\operatorname{span}_{\mathbb R}\left(
 \{1,s\}\cup\{s^3:\rho S<L\}\cup\{\log(s/s_{ref}):lS<uL\}\right).
\]
Both guards strict; equality is failure. The result here is
\[
 \boxed{T_f(P)=\int f(s)dP\text{ identified for continuous real }f
       \iff f\in\operatorname{span}\{1\}+\eta W.}\tag{1}
\]
The independently known true mass 1 is an additional constraint, not automatically a common known surviving mass; thus multiplying W by η is sufficient but not always the entire space. Redundancies in displayed span allowed (e.g. η constant, or 1/η∈W).

## 1. Actual finite effective measure; sufficient rows

Let Q(s,x;p) be known normalized monochromatic square capture probability for a survivor. Actual HIT mean for true unit incidence is
\[
  J_\eta(p)=\int \eta(s)Q(s,x;p)dP(s,x),
\]
true MISS 1−Jη; no separate survival observation. Define finite positive effective joint measure E=ηP (multiplication on spectral coordinate). Its mass m_E=∫ηdP lies in [η_*,1]. Two worlds of equal actual open-patch fields have equal ordinary effective fields; this extends to all poses by known compact-bandwidth real-analytic argument. Their effective masses agree since the integral of actual square mean over all poses is known square area times E mass (Tonelli/normalization, also DC Fourier). This is mathematically inferred prewindow surviving mass, not a measured retained/captured fraction. Normalize E by that *common positive* mass, apply accepted ordinary W sufficiency to legal positive unit submeasures E/m_E on same bracket/support, then multiply back. Therefore ∫w dE=∫ηw dP known for w∈W. Actual true ∫1dP known independently from incident unit normalization. All rows in span{1}+ηW sufficient. Same proof if considering fixed finite known true spectral moments, add their span.

## 2. Annihilator of the actual bounded-null density family

Let N be the real vector space of all bounded real Lebesgue joint density v(s,x), supported in [L,S] times some compact spatial set contained in int K, whose **actual ordinary unit-admitted** pre-square field vanishes at every real Fourier k for the fixed known hard annulus. Interpret D=v ds dx as signed finite joint measure. Allow any such compact interior spatial support (finite unions remain compact interior), and no spectral smoothness or spectral endpoint-vanishing requirement. N is a linear space of actual full-field nulls, with total mass zero from true normalized Hρ(0)=1. For every D∈N let
\[
 \Lambda_f(D)=\int f(s)\,dD(s,x)
\]
for continuous real f on the fixed closed band. Then
\[
 \{f\in C([L,S];\mathbb R):\ \Lambda_f|_N=0\}=W.\tag{2}
\]

Proof of (2): each actual D has zero total. If D nonzero, its positive and negative Jordan parts have equal finite positive mass, and actual ordinary fields equal. Normalize both to unit positive compact supported source laws; apply accepted ordinary exact scalar W. Thus W annihilates every D∈N, without needing N selected by positive priors or a normalization ambiguity. Conversely the accepted full ordinary classifier proof supplies actual bounded signed density witnesses in N for every continuous f∉W: outside the four-dimensional indicial span use smooth compact actual weak D-finite adjoint, detecting nonzero distribution P₀(Euler)f; for failed cubic direction use bounded closed-band touching Green-flux lift (interior subband extension under strict overlap) with unit spatial χ and no spin derivative, nonzero cubic pairing and zero log, 1,s; for failed log direction use bounded exact cross-contact/strict-overlap Mellin coefficient lift, nonzero log pairing and zero cubic,1,s. These are actual pre-square Fourier nulls for every real k with bounded densities supported on spatial compact interior. In the four-dimensional span the failed directions are separately excluded, including mixtures, by their exact orthogonal pairings. Thus any excluded f has a D in N with nonzero scalar. References: optics_fixed_hard_annulus_unknown_joint_spectrum_actual_full_law_complete_continuous_pure_spectral_row_classifier_independent_clear_and_cross_thresholds_candidate_20261224.md and its math/physical PASS; constituent actual D-finite and cubic/log lift proofs therein. Importantly (2) is the annihilator of the **bounded density null space**, not inference merely from arbitrary positive source nonidentification if those witnesses did not have a bounded lift. No surjectivity or closure needed.

## 3. Constraint quotient and genuine survival-law positive alias

Write g=1/η continuous bounded on [L,S]. If D∈N changes effective input, the corresponding true incident signed change before survival is D/η (bounded density because η_* positive). Its true mass is \(\Lambda_g(D)\), so a valid true normalized ± lift must satisfy
\[
 D\in N_0:=\ker(\Lambda_g|_N).
\]
The true desired scalar contrast on that lift is \(\Lambda_{f/\eta}(D)\). Both f/η and g continuous on closed band.

Finite-dimensional linear constraint factorization on N: for any real linear functionals a,b on a real vector space, if a vanishes on ker b then a=c b for some real c (if b=0, necessarily a=0; otherwise a factors through the one-dimensional image of b). Apply a=Λ_{f/η}|_N,b=Λ_g|_N. If Λ_{f/η} vanished on N₀, factorization and (2) give f/η−c/η∈W, equivalently f=c+ηw, w∈W. Thus for f outside the space in (1) there exists D∈N₀ with Λ_{f/η}(D)≠0. This is exact linear algebra on actual bounded witnesses; no assumed density of abstract optical null closure.

Choose any true baseline P₀=q₀(s)p₀(x)dsdx, q₀ uniform positive continuous on closed [L,S], p₀ smooth nonnegative compact unit density in K, strictly positive on a neighborhood of the compact spatial support of D (possible because support lies inside int K). The true signed perturbation D/η bounded and supported on this reserve. For fixed sufficiently small ε>0 define genuine nonnegative unit joint probabilities
\[
 P^\pm=P_0\pm\epsilon D/\eta.
\]
Both true unit by D∈N₀. Their actual effective measures ηP^±=ηP₀±εD have exactly equal actual ordinary pre-square fields and hence same square HIT globally and same true pooled MISS. No additional normalization by effective survival imposed: D actual null already has zero total effective mass, distinct from the explicitly enforced true masszero. Desired incident scalar differs by 2εΛ_{f/η}(D)≠0. This is a true positive broad unknown-spectrum counterpair, not failure of sufficient row representation. Together with §1 proves (1). Strict η floor essential to bounded perturbation transfer; no extrapolation to η merely positive pointwise with no lower bound, or to zeros/blind sets.

## 4. Optional exact extension: finitely supplied continuous true incident spectral moments at relative interior

Independently given finitely many real continuous true spectral tests r_1,...,r_m and specified moments c=(c_i), enforce ∫r_i dP=c_i (not η-effective moments). Assume c in relative interior of compact convex moment body
\[
 \mathcal C=\operatorname{conv}\{(r_1(s),\ldots,r_m(s)):s\in[L,S]\}
\subset\mathbb R^m.
\]
Moment-body equality uses arbitrary unit spectral probabilities and finite convex hull compactness in finite dimension. Relative interior includes dimension zero and permits affine redundant constraints. Then within this admitted moment fiber, the exact same reasoning gives
\[
 \boxed{T_f\text{ identified}\iff
 f\in\operatorname{span}\{1,r_1,\ldots,r_m\}+\eta W.}\tag{3}
\]
Suff immediate as in §1. For necessity use the linear map N→R^{m+1}
\[
 D\mapsto (\Lambda_{1/\eta}(D),\Lambda_{r_1/\eta}(D),\ldots,\Lambda_{r_m/\eta}(D)).
\]
If Λ_{f/η} vanished on its kernel, it factors linearly through its image; extend to R^{m+1} by choosing a complementary basis, even if image rank deficient. Therefore f/η−c_0/η−Σ c_j r_j/η annihilates N and belongs to W by (2), which is exactly (3). For f outside choose bounded actual null D in this kernel with nonzero contrast. This true D/η perturbation preserves all given spectral moments, including true total unit.

It remains to admit a positive normalized baseline with the **specified** moment vector and a Lebesgue positive reserve on the actual signed support. Let q₀ be any positive continuous probability density on whole band, with moment vector c₀∈C. For sufficiently small 0<λ<1, c′=(c−λc₀)/(1−λ) lies in C: if affine hull dimension positive, c is surrounded by a relative open ball in its affine hull, and c′ stays within that ball for small λ; if dimension zero, c₀=c′=c. Choose a spectral probability ν′ with moment vector c′ by finite convex combination of curve points (Carathéodory or definition and compactness of finite-dimensional convex hull), including spectral atoms if helpful. The true baseline spectral law λ q₀ds+(1−λ)ν′ has exactly moment c and strictly positive continuous density component λq₀. Use any common smooth compact unit spatial p₀ with strict floor on chosen D support, product baseline on band×K. Then P^±=P₀±εD/η are nonnegative true unit joint probabilities for small ε because bounded Lebesgue perturbation supported under the positive density component. Atomic remainder untouched. They preserve supplied moments exactly, actual effective fields identical, true T_f contrast nonzero. All allowed arbitrary joint probabilities, no fixed-known marginal and no smooth-only spectral prior. This construction is sufficient for every relative-interior c including affine redundancies; no claim for boundary moment fibers (they may impose support restrictions or force additional rows).

No extra tags or observed effective spectral marginal are used. The exact result here is a scalar target-row classification under positive known survival, not identification of entire effective joint or spectral law or numerical stability. All actual kernels, geometry, calibration and η fixed. No vanishing-η extrapolation, covariance, finite-count, hardware or optical execution.

Independent review requested.
