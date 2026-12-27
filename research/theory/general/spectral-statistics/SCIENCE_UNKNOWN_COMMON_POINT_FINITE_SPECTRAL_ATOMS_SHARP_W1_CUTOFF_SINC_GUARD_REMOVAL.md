# Cutoff-sinc guard removal for unknown-common-point finite-N spectral W1: pre-sinc impulse elimination by Abel resolvent and DC parity

**Theorem, independent mathematics and physical reviews PASS.** Under the same actual known normalized clear disk or fixed known uniform hard annulus, positive reciprocal-cutoff bracket [L,S] with L<S, fixed registered native square of any side w>0 and side-aligned axial line, true unit gain/zero chromatic displacement, each world a true spectral probability on at most N atoms and one unknown common spatial point in a fixed compact known-side set, the deterministic sharp bounded-line spectral and position theorem inherits **without** the previous cutoff-sinc guard min_s |A(1/s)|>0. In particular, using actual HIT mean difference δ on any fixed bounded real axial interval of positive length, the result gives
\[
 |\Delta a_1|+|\Delta e|\le C\delta,\qquad W_1(\nu_+,\nu_-)\le C\delta^{1/(2N-1)},\quad e=d^2.
\]
This includes actual outer cutoff frequencies at zeros of the longitudinal square sinc. Same joint known-side exponents and fixed positive binomial ceiling as the guarded theorem, with the N=1 transverse half-power ceiling only under the stated admitted normal-approach geometry. The new proof removes the guard by proving actual pre-sinc tangent equality as a distribution, not by cancelling sinc at its zeros. No unreviewed general pupil, unknown sign, arbitrary continuous spectral prior stability, finite noisy measurements/count, covariance, optical execution or hardware.

## 1. From actual zero tangent to finitely many pre-sinc impulses

Use exact known common-point axial capture K(s,t,e) of the prior guarded donor
`optics_clear_annular_finite_N_unknown_common_point_known_side_actual_axial_line_cutoff_sinc_guard_sharp_spectral_W1_and_location_tangent_reserve_20261224.md`
and independent math PASS
`optics_clear_annular_finite_N_unknown_common_point_known_side_actual_axial_line_cutoff_sinc_guard_sharp_spectral_W1_and_location_tangent_reserve_independent_response_math_audit_20261224.md`.
Its outer-edge and tangent argument, except for local division by the longitudinal sinc at the cutoff, will be reused. In particular the actual normalized line kernel in coordinate t relative to the longitudinal point is
\[
 K(s,t,e)=(2\pi)^{-2}\int e^{iut}A(u)W_e(v)H(s\sqrt{u^2+v^2})\,du\,dv,
\quad
 A(u)=\int_{-w/2}^{w/2}e^{iuy}dy,\quad W_e(v)=A(v)\cos(\sqrt e\,v).
\]
W_e(v) is defined also at e=0 and for complex e by its even power series \(\sum_{n\ge0}(-1)^n(e v^2)^n/(2n)!\) times A(v). H is the actual clipped normalized radial OTF. The fixed optical shape is known; the actual physical radial PSF scales in s and supplies joint s holomorphy near the positive bracket, entire axial coordinate, and fixed real s derivatives of at most polynomial growth along the real line, by the fixed compact native frequency scaling. e derivatives are similarly permitted (the analytic transverse factor and its derivatives have bounded compact-frequency support). Therefore any finitely supported spectral derivative jet functional T applied to K gives a tempered line distribution, with differentiation commuting with Fourier transform; no pointwise differentiability of a moving cutoff is assumed.

Fix a physical base ν, an arbitrary finite positive spectral probability, a₁,e, and suppose a tangent combination
\[
 T[K(\cdot,t,e)]+u_0\partial_{a_1}J_\nu(t+a_1)+v_0\partial_e J_\nu(t+a_1)=0
\]
on an actual real interval of positive length. Analyticity extends to all real t. The centered profile and its spectral/e derivatives are even in t, translation derivative odd and nonzero (positive nonzero integrable physical square trace cannot be constant). Thus u₀=0, exactly as in the guarded theorem. No assumption T[1]=0 needed in this independence proof; eventual actual pair contrasts will have zero mass.

Let b_s(y)=H(s√y) for y≥0 and zero otherwise, b_ν=∫b_s dν, b_T=T[b_s] as compact y-distribution. For a compact smooth test φ,
\[
 \langle b_s,\phi\rangle=s^{-2}\int_0^1H(\sqrt z)\phi(z/s^2)\,dz.
\]
This proves smooth distribution dependence on real positive s including all support endpoints. Choose M strictly larger than the uniform upper support in y for a slightly enlarged fixed positive s bracket. Reverse the coordinate and set g_s(q)=b_s(M−q), g_ν=b_ν(M−q), g_T=b_T(M−q) as distributions, supported in some fixed [q_*,M] with q_*>0. Define causal locally integrable kernels (zero for nonpositive q)
\[
 \ell(q)=q_+^{-1/2},\qquad
 k_e(q)=\mathbf1_{q>0}q^{-1/2}W_e(\sqrt q).
\]
Here q_+^{-1/2} means the ordinary locally integrable positive-side power, not a finite-part extension. Let a dot denote ∂_e at the fixed physical e. The actual longitudinal Fourier coefficient at u>0 is (2π)^{-1} A(u) times the transverse integral of b_s, which by y=u²+v² equals
\[
 \int_{u^2}^{\infty}(y-u^2)^{-1/2}W_e(\sqrt{y-u^2})b_s(y)\,dy
 =(k_e*g_s)(M-u^2).
\]
The two transverse signs and Jacobian give exactly this power. This equality differentiates as distributions for each compact positive-u range, also at moving edges: convolution by k_e with compact g_s is smooth in s in the local distribution sense, since pairing with a compact q test integrates that test against the fixed locally integrable causal kernel, giving a smooth test of the compact-support g_s variable. A common cutoff for g_s and compact tests validates differentiation, and the pullback q=M−u² is a smooth diffeomorphism for u>0. Equivalently one can test the actual 1D Fourier transform in u compactly supported away from zero, then differentiate the compact distribution expression. The e derivative of k_e is also locally integrable, by the even power series in e and q. Consequently the entire zero tangent after Fourier transform yields on the full q<M interval
\[
 A(\sqrt{M-q})D(q)=0 \quad\hbox{in distributions},\qquad
 D=k_e*g_T+v_0\,\dot k_e*g_\nu. \tag{2}
\]
This is multiplication by a smooth coefficient on q<M, not division at its zeros.

The positive real zeros of A(u)=2sin(wu/2)/u are simple and discrete, all at nonzero frequencies. D is causal and vanishes for q<q_*. On q<M, its only possible support is therefore a finite set q_i=M−u_i²∈[q_*,M), where u_i>0 is a square-sinc zero. They are distinct. At each such point the multiplier in (2) has a simple zero; locally divide by its remaining nonzero smooth factor to get (q−q_i)D=0. For any local smooth test φ, decompose φ(q)=φ(q_i)χ(q)+(q−q_i)ψ(q) with a smooth compact χ equal to one near q_i, to see the distribution is a multiple of δ_{q_i}, not any delta derivative. Thus there exist finitely many scalar α_i such that
\[
 D=\sum_i\alpha_i\delta_{q_i}\qquad\hbox{on }(-\infty,M). \tag{3}
\]
Away from these points the same nonzero-multiplier argument gives zero. Any possible support at q≥M is irrelevant below because all convolutions used next are causal. The simple zeros can indeed hide a delta algebraically; the following parity removes it physically.

## 2. Causal Abel resolvent, including the impulse response

Use convolution of distributions supported on a half-line, defined locally because on every bounded output interval the causal convolution uses only a bounded preceding interval. It is associative there; convolution by a causal distribution and distributional derivative preserve the lower support bound, so two inputs equal below M yield equal convolutions below M. All kernels here are causal. In particular the ordinary Abel convolution for q>0 is
\[
 (\ell*k_e)(q)=C_e(q)=\int_0^1 [z(1-z)]^{-1/2}W_e(\sqrt{qz})dz .
\]
It extends entire in complex q and e locally by the even-series formula for W_e and integrable fixed beta weight. Its constant C_e(0)=πw is independent of e. Define the entire function Q_e(q)=C_e'(q)/(πw), where prime is q derivative, and write Q_e^+ for its ordinary causal extension. Then the distribution identities with the zero-negative-time convention are
\[
 (\pi w)^{-1}\partial_q(\ell*k_e)=\delta_0+Q_e^+,\qquad
 (\pi w)^{-1}\partial_q(\ell*\dot k_e)=\dot Q_e^+ .
\]
The delta in the first identity is the jump C_e(0); none arises in the second because that jump has derivative zero in e. Apply \((\pi w)^{-1}\partial_q(\ell*)\) to (3). Equality persists for q<M, giving
\[
 (\delta_0+Q_e^+)*g_T+v_0\,\dot Q_e^+*g_\nu
     =(\pi w)^{-1}\sum_i\alpha_i\,\ell'(q-q_i). \tag{4}
\]
The derivative ℓ′ is its literal distribution derivative, not a nonintegrable ordinary function across zero.

The inverse of δ₀+Q_e^+ among causal distributions is δ₀+R_e^+, with R_e entire in q and defined for positive q by the locally convergent Volterra series
\[
 R_e(q)=\sum_{n\ge1}(-1)^n Q_e^{*n}(q).
\]
Here Q_e^{*n} on q>0 is n-fold causal convolution, extended to complex q by complex straight-segment integrals. Indeed if M_R=max_{|z|≤R}|Q_e(z)|, then the n-fold analytic convolution on |q|≤R is bounded by \(M_R^n|q|^{n-1}/(n-1)!\) by its simplex formula. This implies local uniform convergence to an entire function and permits termwise ordinary convolution on finite positive intervals. Multiplication by δ₀+Q_e^+ then telescopes exactly to δ₀. No Laplace transform outside its domain, positivity of R_e, or division by an assumed zero-free transform is required.

Define entire h_e(q)=dot Q_e(q)+ (R_e * dot Q_e)(q) by the same complex segment formula; h_e^+=(δ₀+R_e^+)*dot Q_e^+. Define the causal distribution
\[
 \eta_e=(\pi w)^{-1}\partial_q[(\delta_0+R_e^+)*\ell].
\]
Convolving (4) with the causal inverse thus gives, still on q<M,
\[
       g_T=-v_0\,h_e^+*g_\nu+\sum_i\alpha_i\,\eta_e(q-q_i). \tag{5}
\]
For real q>0 the latter distribution away from its origin is the explicit ordinary analytic-branch function
\[
 \eta_e(q)=-\frac{1}{2\pi w}q^{-3/2}+q^{-1/2} E_e(q),
 \qquad E_e\ \text{entire}. \tag{6}
\]
To verify, \((R_e^+*\ell)(q)=q^{1/2}\int_0^1 R_e(q(1-z))z^{-1/2}dz=q^{1/2}B_e(q)\) for q>0 with B_e entire by compact integration; derivative is q^{-1/2}(B_e/2+q B_e′). The ℓ′ ordinary restriction is −q^{-3/2}/2, giving (6) including the exact nonzero coefficient. On a complex neighborhood of any positive q one uses the root branch positive on the real positive axis. Its leading pole as q↓0 cannot be canceled by the analytic E_e term. Nothing in this step assigns a pointwise value to the impulse-origin distribution.

## 3. Protected DC parity eliminates all hidden impulses

On a common strict small native y interval the actual clear or hard-annular OTF has central constant 1 and only odd powers of s√y. For hard annulus the unequal overlap is saturated there, so H=[H_c(r)+ρ²H_c(r/ρ)−2ρ²]/(1−ρ²); for clear disk its own native odd series. The resulting mixture and spectral jet are ordinary functions
\[
 b_\nu(y)=1+\sqrt y\,f_\nu(y),\qquad b_T(y)=T[1]+\sqrt y\,f_T(y),
\]
with f holomorphic near y=0. This is the normalized physical parity, valid with arbitrary finite jets, including if T[1] happens to be nonzero. Its uniform native radius uses the fixed compact positive spectral bracket. The positive probability ν is normalized one, so the first constant is exactly one.

Let x_i=M−q_i=u_i²>0. For real y>0 sufficiently small compared with the x_i (if there are none use any central radius), equation (5) on q=M−y has ordinary continuous terms there, and reversing variables gives exactly
\[
 b_T(y)=-v_0\int_y^M h_e(u-y)b_\nu(u)du
                       +\sum_i\alpha_i\eta_e(x_i-y). \tag{7}
\]
The base b_ν is continuous for positive real y with compact support (bounded value at zero), so the compact-integral expression
\[
 J_e(y)=\int_0^M h_e(u-y)b_\nu(u)du-\int_{-y}^{0}h_e(z)dz
\]
is entire in y by uniform complex compact bounds and the entire primitive of h_e. Near zero on positive y,
\[
 \int_y^M h_e(u-y)b_\nu(u)du
 =J_e(y)-y^{3/2}\int_0^1 h_e(y(z-1))\sqrt z\, f_\nu(yz)dz ,
\]
where the last bracket is holomorphic at zero. The impulse functions η_e(x_i−y) from (6) are holomorphic in a common neighborhood of y=0 using their positive-argument branches, since every x_i>0. Insert this decomposition into (7) and put y=z². The ordinary analytic parts in y become even analytic in z, the square-root and y^{3/2} parts become odd analytic. Equality on positive real z gives equality of their analytic germs, hence the exact even identity
\[
                 T[1]=-v_0 J_e(y)+\sum_i\alpha_i\eta_e(x_i-y) \tag{8}
\]
near y=0. This uses the actual normalized central parity, not assumed analyticity of the full moving clipped profile or a Fourier observation.

If any α_i is nonzero, take the smallest x_i with nonzero coefficient and omit all zero terms. For real 0≤y<x_i, each remaining x_j−y is positive; both sides of (8) are real analytic there (complex coefficients also allowed, identity applied componentwise). By the ordinary identity principle the equality continues along this interval. As y↑x_i, J_e and every other nonzero impulse term remain bounded, while the term α_iη_e(x_i−y) has nonzero leading \(-\alpha_i(2\pi w)^{-1}(x_i-y)^{-3/2}\), with remainder O((x_i−y)^{-1/2}) by (6). This is impossible. Thus all α_i vanish. By (3) the **entire pre-sinc transverse tangent D is zero as a distribution on q<M**. In particular this conclusion includes every positive-frequency cutoff, even exactly at a longitudinal sinc zero. No global division by sinc, continuation across a moving cutoff, or evaluation of a measured negative-frequency Laplace transform has been invoked.

## 4. Completion of tangent independence without cutoff-sinc guard

We now have the exact same local pre-sinc equality at every positive u that the guarded theorem obtained by dividing by A near each actual cutoff. Its reviewed outer-rim proof applies directly, with no aperture division. Briefly, among finite real spectral nodes of T or contributing positive ν masses select the largest cutoff 1/s₀. Lower cutoff transforms and derivatives vanish in a common small neighborhood; for the hard annulus choose the neighborhood above the known inner and unequal cross endpoints, so its true outer branch is just the nonzero clear diagonal. At x=u² near B(s₀)=s₀^{-2}, the actual Abel profile is \(F(s,x,e)=h_+^2Q(s,e,h)\), \(h=B(s)-x\), with Q(s,e,0)>0 independent of e; ∂_eF=h_+³R, R(s,e,0)≠0. These follow by the literal native clear edge \(H(s√y)=(B-y)_+^{3/2}c(s,y)\) and beta substitution. The changing symbols Q,R here are local outer-edge functions of the prior proof, not the resolvent kernels in §2.

For a highest s derivative order j≥3, the top point-supported distribution in ∂_s^jF is nonzero \(2Q_0(B')^j\delta^{(j-3)}(h)\) (orientation sign immaterial), because the remainder h_+³ times analytic has lower point order and derivatives hitting the coefficients reduce order. Other lower jets and the continuous e derivative cannot cancel it. Hence descend until j≤2. On the active h>0 side, the j=2,1,0 and e terms have successive leading orders h^0,h^1,h²,h³ with nonzero coefficients. Eliminate them in that order, forcing the common v₀ times positive ν mass at this node to vanish. Repeat descending cutoffs; ν has unit positive mass, so eventually v₀=0. All T coefficients vanish, and translation u₀=0 already. This proves spectral jets plus longitudinal/squared-transverse location tangents independent for **any** actual finite spectrum base and fixed physical e even at e=0, without (G). No reliance on spectral atom separation.

## 5. Deterministic reserve inheritance and exact limits of this result

The guarded theorem's compact normalized pair proof uses (G) only for its tangent independence. Its continuum exact single-common-point line injectivity (known side, arbitrary spectral probability) already holds without (G), as proved and independently passed in the prior relative Abel/resolvent theorem:
`optics_clear_Airy_known_annulus_one_actual_axial_square_line_unknown_common_point_spectrum_transverse_magnitude_uniqueness_entire_resolvent_DC_parity_negative_Laplace_20261224.md`.
All other premises stay fixed. For actual pair spectra on union r≤2N nodes, express mass-zero signed difference as b_j Newton divided differences from a common protected contour. These remain independent at collisions, with uniformly bounded triangular moment matrix and inverse. Let D=||b||+|Δa₁|+|Δe|. If actual complete bounded-interval mean discrepancy divided by D could tend to zero, compact atomic and point limits give same exact continuum state by injectivity; spectral moment differences and b tend to zero. Normalize by D, take convergent direction subsequence, and split the actual raw difference into the spectral contrast at plus point and the position mean-value integral at minus spectrum. Uniform contour and kernel bounds on compact hulls give a nonzero-normalized limiting tangent, contradicting §4. Thus δ≥cD. The same prior moment-to-W1 smoothing/Newton interpolation proves the sharp spectral exponent 1/(2N−1) with Lipschitz a₁,e. Known side gives |Δd|≤√|Δe| always and Lipschitz |Δd| for d≥d₀>0; projection and fixed-coordinate coupling give joint W1 max/sum bounds. The prior positive normalized shrinking binomial pairs at a fixed point have W1=h with actual mean discrepancy O(h^{2N−1}) for any fixed aperture/pose interval under the kernel derivative bounds, so their ceiling is unchanged. The N=1 on-line normal approach half-power ceiling follows from e=h² when that approach is admitted; no such claim for arbitrary point sets.

The generic finite-sample sharp-reserve result (independently reviewed `optics_clear_annular_finite_N_unknown_common_point_cutoff_sinc_guard_generic_5N_plus_2_exact_axial_samples_joint_tangent_reserve_sharp_spectral_W1_20261224.md`) uses only this tangent nonvanishing and joint kernel analyticity, plus the earlier guard-free exact state-pair injectivity and compactness. Thus removal of (G) transfers to its same m≥5N+2 generic-pose theorem **since both this theorem and that generic theorem received independent PASS**, with no altered sample count or claim of minimality. The proof above itself establishes the bounded complete actual line tangent and deterministic exponent, not a new sampled experiment.

No arbitrary radial pupil theorem, arbitrary spectral prior stability, unknown transverse side, unknown calibration, changing shapes, multiple spatial points, covariance, counts/statistics, numerical conditioning, operation or hardware inference. All transformed quantities are analytical consequences of literal actual axial square line equality, not observed spectra, derivatives, or extra channels. In particular the former sinc-zero guard was a sufficient local proof device; the impulse-resolvent parity argument is the additional required ingredient to remove it in this fixed known clear/annular model. No execution.
