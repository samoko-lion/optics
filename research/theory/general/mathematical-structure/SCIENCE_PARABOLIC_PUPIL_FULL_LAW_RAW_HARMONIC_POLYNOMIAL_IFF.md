<!-- Independent mathematical and physical scope reviews PASS; see paired review documents. New proof record, not recovered original bytes. -->

# Fixed parabolic radial pupil: exact harmonic iff for unweighted raw polynomial moments under FULL actual ordinary law, broad unknown joint spectra
**New exact full-law nonharmonic ambiguity theorem candidate, independent review requested.** Fixed known normalized compact parabolic radial amplitude A(ξ)=(1−|ξ|²)_+, known calibrated reciprocal outer cutoff s∈[L,S], 0<L<S, fixed spatial admission compact disk K_R with R>0 (or known compact containing a nonempty open ball), fixed registered square, unit admitted true gain, zero chromatic displacement, fixed normalized wavelength dilation. Arbitrary true positive joint probabilities on [L,S]×K_R, spectral marginal and spatial dependence unknown and unrestricted. The entire actual ordinary registered-square mean law (one HIT/pooled MISS each true incident) identifies **precisely the harmonic polynomials among unweighted real spatial raw polynomial moments** in this broad class. Necessity here is a genuine all-real full actual optical equality of distinct normalized positive source pairs, not merely parity-only row ambiguity. In particular raw spatial trace ∫|x|² differs. This is a fixed parabolic pupil statement, not uniform all pupils (clear pupil has constant even row and identifies all unweighted moments). No centered covariance/shear, finite noise/counts, statistical bridge or optical execution.

## 1. Held literal parabolic pupil and exact sharp necessity target
Use dual-reviewed actual parabolic formula `SCIENCE_PARABOLIC_APODIZER_SINGULAR_VARIATION_FULL_JOINT_UNIQUENESS_AND_ROW_OBSTRUCTION.md`. For actual normalized overlap y∈[0,1],
\[
 H(y)=\frac{32}{5π}\Big[I_2(y)+ y(1-y²)^{5/2}-5y² I_1(y)\Big],
 \quad I_j(y)=\int_y^1 (1-u²)^{j+1/2}du.
\tag{1}
\]
Actual clipped H(y)=0 for y≥1; energy of original pupil π/3, normalized PSF nonnegative unit mass. H(0)=1. For any true P, actual pre-square Fourier is F_P(k)=∫H(s|k|)e^{−ik·x}dP with compact bandwidth and integrable source intensity. Full actual registered-square mean its convolution with known aperture up to known sign. Ordinary MISS complement.
Sufficiency of harmonic raw moments for any fixed admitted normalized radial compact OTF established independently (exact angular DC limit), and for this m=1 also via native even parity μ0+6Δ_x μ2=0 under actual equal-law differences. Test against harmonic polynomial times compact cutoff equal1 near spatial support yields ∫p d(P+−P−)=0. We now construct for **every nonharmonic real polynomial p** actual full equality yet different ∫p, not just a missing extraction technique or even-row-only construction.

## 2. Exact actual clipped second-order ODE on positive y
From (1), for 0<y<1 set R_3(y)=(1−y²)^{3/2}, R_5(y)=(1−y²)^{5/2}. I_2(y)=(5/6)I_1(y)−(1/6)yR_5(y) by differentiating each side and both zero at1 (derivative of yR5=(1−6y²)R3). Therefore
\[
 H(y)=\frac{16}{3π}\big[(1-6y²)I_1(y)+y R_5(y)\big].
\]
Direct differentiating (or cancellation in (1)) gives
\[
 H'(y)=-\frac{64}{π}y I_1(y),\qquad H''(y)=-\frac{64}{π}(I_1(y)-yR_3(y)).
\]
Hence
\[
 (1-y²)H''(y)+(7y-2/y)H'(y)=\frac{64}{π}[(1-6y²)I_1(y)+yR_5(y)]=12H(y).
\tag{2}
\]
All coefficients exact, no analytic continuation to actual exterior. At cutoff y↑1, I1=O((1−y)^{5/2}), R3=O((1−y)^{3/2}), H→0 by true overlap (also formula), H′→0, H″→0. Thus actual clipped H extended 0 above1 is C² across cutoff, (2) holds for every positive y including y=1 (and exterior trivially). No hidden delta or boundary flux at moving physical cutoff in this second-order identity. The 1/y coefficient need not be evaluated at y=0; at the Fourier t=0 case below use H(0)=1 independently.

Let t=|k|≥0 real and h_t(s)=H(st). For t>0 and s in positive bracket, (2) becomes
\[
 (L_0+t² L_1)h_t=0,\quad L_0=\partial_s²-\frac2s\partial_s,\quad L_1=-s²\partial_s²+7s\partial_s-12 .
\tag{3}
\]
Indeed chain rule derivatives H′ times t and H″ times t²; 7s t²−2/s and constant −12t² correct. Valid as ordinary continuous coefficients and derivatives for all s>0 even if st=1, because clipped moving boundary C². For t=0, h_0(s)=1, L0 annihilates it, so (3) valid **all real t≥0**. No native signed/exterior branch used as a physical multiplier.

## 3. Exact compact smooth signed joint null and spatial raw trace
Choose nonnegative nonzero b∈C_c^∞((L,S)), B=∫b(s)ds>0. Let f0=L0^*b, f1=L1^*b be formal real adjoints in s against Lebesgue (compact integrations by parts):
\[
 f_0=b''+\left(2 b/s\right)',\qquad
 f_1=-(s² b)''-(7s b)'-12 b.
\tag{4}
\]
Both smooth compact spectral support within original b support, finite bounded. Integrals ∫f0=0, ∫f1=−12B (total derivative terms vanish). For any spatial χ∈C_c^∞(B_{\rm in}) real in an admitted open ball, define signed finite **joint measure density**
\[
 d\Sigma(s,x)=\left[f_0(s)\chi(x)+ f_1(s)(-\Delta_x\chi(x))\right]ds\,dx .
\tag{5}
\]
Actual signed total mass zero by ∫f0=0 and compact ∫Δ_xχ=0. This is ordinary actual density of a signed perturbation; no derivative-of-measure fields or nonphysical delta used.

At every real spatial k, radial t=|k|, Fourier of −Δ_xχ is |k|² χhat(k) by compact IBP. Thus true pre-square signed mean Fourier
\[
 \begin{split}
 F_\Sigma(k)&=\int H(st)e^{-ik\cdot x}d\Sigma\\
 &=\widehat\chi(k)\int_L^S H(st)\big[f_0(s)+t² f_1(s)\big]ds\\
 &=\widehat\chi(k)\int_L^S b(s)(L_0+t² L_1)h_t(s)ds=0 .
 \end{split}\tag{6}
\]
Last IBP twice needs only C² h_t, established at actual moving physical cutoff, no endpoint contributions because b compact interior. t=0 valid directly with ∫f0=0, t² term zero. All true OTF values are **literal clipped**, every real k covered; no new Fourier measurements or native analytic assumption. Actual intensity/square mean difference integrable by finite signed source + unit PSF + finite square, true Fourier product F_Σ times aperture =0, so actual difference identically zero as continuous function (Fourier uniqueness) over **all real poses**. Hence any two physical positive probabilities differing by a multiple of (5) have full ordinary exact equal laws, not merely even parity. This is the needed full optical null signed perturbation.

Unweighted spatial marginal of Σ is
\[
 \int d\Sigma(s,x) =12 B\,\Delta_x\chi(x)dx .
\tag{7}
\]
Sign: f1 integral −12B multiplies −Δχ, thus +12BΔχ. Consequently for any real unweighted polynomial p,
\[
 \int p(x)d\Sigma(s,x)=12B\int \chi(x)\Delta_x p(x)dx.\tag{8}
\]
For p=|x|² raw spatial trace, Δ_x p=4, choose any nonnegative nonzero χ, giving 48 B∫χ>0. For every nonharmonic p, Δ_x p nonzero polynomial, cannot vanish on the admitted nonempty open ball, hence choose smaller open ball where it has strict fixed sign, χ nonnegative nonzero compact smooth there. Then contrast (8) nonzero. The signed difference for harmonic p zero as expected by direct IBP. This establishes targeted contrast under full actual pre-square equality, not just parity.

## 4. Positive normalized physical lift in same admitted class
Take smooth nonnegative compact spectral probability q_0 supported inside [L,S] and strictly positive on a neighborhood of supp b (or fixed positive uniform density on bracket), spatial probability g_0 smooth nonnegative compact in admitted interior with strict positive minimum on supp χ. Such bumps possible by compact supports inside nonempty open brackets/ball; choose plateau with larger support and normalize. Baseline positive P_0(ds,dx)=q_0(s)g_0(x)ds dx. Signed density in (5) bounded and supported on supp b×supp χ, where P0 density has uniform strictly positive lower bound. Hence choose ε>0 sufficiently small to ensure
\[
 P^\pm=P_0\pm ε\Sigma
\]
nonnegative everywhere, with positive reserve on perturbation support and compact admitted support. Their mass exactly1 by masszero Σ. Same known pupil, unit admitted true normalization, same registered square; no captured normalization, no hidden extra resource. The two true probabilities have identical full actual hit means by (6), and MISS complements identical, yet raw p moment difference exactly (2ε·12B\int χ\Delta p\ne0). Spatial densities smooth except compact boundary smooth vanish, actual spectra allowed to differ (spectral signed marginal ∫χ f0(s) ds; unknown arbitrary spectral law permits these perturbations, no assumption fixed common spectral weights or external known scalar s²). Both positive source priors admit spatial interior; no singular truth counterexample implied.
Together with actual harmonic sufficiency, this proves harmonic polynomial raw moments are exactly the only unweighted polynomial moments identified by full ordinary law in this broad fixed **m=1 parabolic** pupil. For clear pupil constant native parity gives stronger actual total spatial identity, so this does not generalize harmonic-only necessity to clear disk or all radial compact OTFs. No centered covariance, trace-normalized physical shear, finite-sample/statistical inverse or hardware conclusion. Distinct actual worlds are mathematical positive joint priors; no experiments or optical execution.

Independent mathematical and physical audits requested.
