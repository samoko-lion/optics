<!-- Independent mathematical and physical scope reviews PASS; see paired review documents. New proof record, not recovered original bytes. -->

# Every fixed integer m≥1 polynomial radial pupil: exact clipped second-order ODE and actual full-law raw harmonic-polynomial iff
**New analytic theorem candidate for independent math and physical review.** Fixed known normalized real nonnegative radial polynomial pupil A_m(ξ)=(1−|ξ|²)_+^m for integer m≥1, positive compact calibrated reciprocal outer cutoff s∈[L,S], L<S, fixed wavelength-invariant normalized dilation, unit admitted true gain/zero chromatic displacement, fixed registered square. True arbitrary positive unit joint probabilities on [L,S]×K_R (or other fixed spatial compact containing nonempty open ball), arbitrary unknown spectral marginal and spatial dependence. Under complete actual ordinary HIT/MISS mean law on an open real 2D pose patch, the identified unweighted real raw **polynomial** spatial moments are exactly harmonic polynomial ones. For every nonharmonic polynomial p, construct two actual positive normalized smooth compact joint source laws of this same physical model, identical full optical means at every real pose yet different ∫p(x)dP. In particular raw spatial second trace not identified. This is not merely an equal-even-row pair. It extends the independently submitted explicit m=1 full-law construction using a new general exact ODE proof. No claim for arbitrary smooth/radial/complex pupil, fixed supplied spectral marginal, thin spatial support, centered covariance/shear, finite noise/counts, statistics or hardware.

## 1. Actual normalized OTF and accepted native Stieltjes/center premises
Use separately math-reviewed all-m exact analytic source `optics_fixed_integer_m_compact_radial_polynomial_apodizer_general_native_even_Stieltjes_exterior_singular_variation_exact_joint_uniqueness_and_finite_spatial_atom_positive_world_support_20261224.md` and its independent Redteam receipt. For original unit disk m-pupil amplitude A_m, let E_m=∫A_m²=π/(2m+1). Actual H_m(|y|)=E_m^-1∫A_m(ξ)A_m(ξ−2y)dξ, y∈R², radial continuous, ≤1, strictly positive for 0≤|y|<1, zero at/above1. Normalized true spatial intensity nonnegative unit PSF with given dilation; no physical exterior analytic values beyond cutoff.
The already verified native signed germ H_{m,nat}(z) has even polynomial in w=z²
\[
 Q_m(w)=\sum_{r=0}^m (-1)^r q_{m,r}w^r,\qquad
 q_{m,r}=\frac{(2m+1)4^r(m!)^2(2m-2r)!}{r!(m-r)!^2(2m-r+1)!},\quad q_{m,0}=1 .
\tag{1}
\]
The actual forward donor `optics_fixed_compact_radial_polynomial_apodizer_integer_m_native_even_polynomial_exact_beta_coefficients_first_odd_and_outer_edge_physical_forward_theorem_20261224.md` yields these exact beta values and genuine odd native first degree 2m+1 (higher odd analytic), also physical clipped edge vanishing exponent 2m+3/2 with analytic prefactor. Thus near zero H_{m,nat}(z)=Q_m(z²)+z^{2m+1}B_m(z²) with B_m analytic. The all-m independent Stieltjes derivation yields in upper-right exterior |z|>1,
\[
 H_+(z)=R_m(z²)-\frac{2i}{π}Q_m(z²)\operatorname{Log}z+\sum_{n≥1}p_n z^{-2n},\qquad
 p_n=\frac{i}{π}M_n,\quad M_n=\int_0^1 v^{n-1}H_m(\sqrt v)dv .
\tag{2}
\]
R_m polynomial degree≤2m+1, H_+ genuine upper native branch anchored active near zero. All p_n nonzero by physical H positivity. Series uniformly absolutely convergent on exterior compact radii; analytic derivatives termwise there. These are the precise prior analytic premises. We derive an exact recurrence for M_n from *actual compact overlap* and use (2) and true central parity to establish a native ODE: no guessed equation from asymptotic shape alone.

## 2. Exact physical overlap Stieltjes moment and recurrence
Let J_m=∫A_m=π/(m+1) by polar integration. Introduce auxiliary independent planar X,Y with radial probability density A_m/J_m (these are mathematical pupil-domain integration variables, not optical source random variables or measured photons). For integer n≥1 and p=n−1, polar y variable and literal overlap give
\[
 M_n=\frac1π\int_{\mathbb R²}|y|^{2n-2}H_m(|y|)dy
     =\frac{J_m²}{π E_m 4^n}\mathbb E|X-Y|^{2p}
     =\frac{2m+1}{4^n(m+1)^2}\mathbb E|X-Y|^{2p}.\tag{3}
\]
First equality by v=r² and physical support radius1. Second change real shift u=2y, factor dy=du/4 and radial power factor 2^-(2n−2), net 4^-n, then integrate actual convolution over differences; Fubini since bounded compact pupil.
For j≥0, normalized radial moments
\[
 \mathbb E|X|^{2j}=(m+1)\int_0^1v^j(1-v)^m dv=\frac{j!(m+1)!}{(m+j+1)!}.
\]
Write planar complex coordinate Z=X1+iX2 and W=Y1+iY2. Expand (Z−W)^p(bar Z−bar W)^p. Independent rotation symmetries kill unequal exponents of Z and bar Z (and W); matching terms have sign squared = positive. Hence
\[
 \begin{split}
 E_p:=\mathbb E|X-Y|^{2p}
 &=\sum_{j=0}^p\binom pj^2\frac{j!(m+1)!}{(m+j+1)!}
                        \frac{(p-j)!(m+1)!}{(m+p-j+1)!}\\
 &=\frac{(p!)^2((m+1)!)²}{((m+p+1)!)²}
                 \sum_{j=0}^p\binom{m+p+1}{j}\binom{m+p+1}{p-j}\\
 &=\frac{p!((m+1)!)²(2m+2p+2)!}{((m+p+1)!)²(2m+p+2)!}.
 \end{split}\tag{4}
\]
The last sum by Vandermonde = binom(2m+2p+2,p), from coefficient of u^p in (1+u)^(m+p+1)(1+u)^(m+p+1). Consequently
\[
 M_1=\frac{2m+1}{4(m+1)^2},\qquad
 \frac{M_{n+1}}{M_n}=\frac14\frac{n(2m+2n+2)(2m+2n+1)}{(m+n+1)^2(2m+n+2)}
 =\frac{n(n+m+1/2)}{(n+m+1)(n+2m+2)}.\tag{5}
\]
All physical moment constants real positive, no sample estimation. In particular p_{n+1}/p_n same ratio.

## 3. Hypergeometric differential equation proved for genuine native branch
Put c=1/2−m and define differential operator in w
\[
 \mathcal L=w(1-w)\partial_w^2+(c+3mw)\partial_w-m(2m+1).
\]
For integer exponent j (including negative),
\[
 \mathcal L w^j=j(j+c-1) w^{j-1}-(j-m)(j-2m-1)w^j .\tag{6}
\]
From exact coefficients u_r=(-1)^r q_(m,r) in (1), direct factorial ratio for r<m:
\[
 \frac{u_{r+1}}{u_r}
 =-\frac{2(m-r)(2m-r+1)}{(r+1)(2m-2r-1)}
 =\frac{(r-m)(r-2m-1)}{(r+1)(r+c)}.
\]
All denominators nonzero (half-integer c); highest r=m diagonal in (6) zero, and derivative at r=0 no negative term. Thus \(\mathcal L Q_m=0\) exactly.

Use principal sqrt on upper w, mapping to upper-right z; let G(w)=H_+(√w) analytic for Im w>0. Equation (2) yields for upper exterior
\[
 G(w)=R_m(w)-\frac{i}{π}Q_m(w)\operatorname{Log}w+\sum_{n≥1}p_n w^{-n}.\tag{7}
\]
Principal Log here consistent with upper-right z, Log w=2Log z. Applying (6) termwise to inverse series, for n≥1 coefficients of w^{−n−1} are
\[
 n(n+m+1/2)p_n-(n+1+m)(n+2m+2)p_{n+1}=0
\]
by (5). Only residual w^-1 from the n=1 same-power term remains:
\[
 \mathcal L\sum_{n≥1}p_n w^{-n}=-2(m+1)^2 p_1 w^{-1}=-\frac{i}{π}(m+1/2) w^{-1}.
\tag{8}
\]
No constant or positive powers from the negative series. Meanwhile since LQ=0, product rule gives
\[
 \mathcal L(Q_m\operatorname{Log}w)
 =2(1-w)Q'_m(w)+\left((c-1)/w+(1+3m)\right)Q_m(w).
\tag{9}
\]
Its only negative power coefficient (c−1)w^-1 since Q_m(0)=1. Multiplying by −i/π as in (7) gives +(i/π)(m+1/2)w^-1, exactly cancels (8). Remaining terms from (9) polynomial and L R_m polynomial as well. Consequently **L G(w) equals some polynomial P_*(w)** on open upper exterior. Both analytic on Im w>0, so holds throughout upper w by identity; no assumed cancellation of unknown polynomial anchor coefficients.

To determine polynomial P_* use genuine native center. Near w=0 above axis,
\[
 G(w)=Q_m(w)+w^{m+1/2}B_m(w)
\]
with square root branch anchored positive as already noted. Since LQ=0 and coefficient of second derivative has a factor w, L of the remaining half-integer term is (w^{m-1/2}C_m(w)) with C_m analytic near zero. Set w=z² for small upper-right z. Then
\[
 P_*(z²)=z^{2m-1}C_m(z²).
\]
Left is even analytic in z near0, right odd analytic since m≥1. Equality on an open small upper-right sector ⇒ analytic identity near0; evaluating z and −z forces both zero. Thus P_* identically zero polynomial and **L G=0** on full upper w. This step shows the polynomial/log exterior anchor residual vanishes without needing explicit high degree coefficients. No fake assumption that H_m itself equals Q_m or has real analytic extension through cutoff.

Convert to native real active interval 0<y<1 using G(w)=H_m(√w) boundary and analytic same germ along active branch. Chain rule G'(y²)=H_m'(y)/(2y), G''=(H_m''−H_m'/y)/(4y²). Multiply L G=0 by4:
\[
 \boxed{(1-y²)H''_m(y)+((6m+1)y-2m/y)H'_m(y)-4m(2m+1)H_m(y)=0,\quad 0<y<1 .}\tag{10}
\]
As a check m=1 gives (7y−2/y) and constant −12 from the independently direct parabolic ODE. This new derivation valid fixed every integer m≥1.

## 4. From native active ODE to **actual clipped** ODE and exact signed optical null
Forward actual physical lens edge theorem gives H_m(y)=(1−y)_+^{2m+3/2} times analytic factor near y=1 with positive constant. For m≥1 exponent≥7/2, H,H′,H″ all vanish continuously at y=1 and clipped H is C² there, zero identically beyond. Hence (10) holds as actual clipped equation at every y>0 including cutoff, no delta boundary terms. Coefficients locally smooth y>0, no issue 1/y at0 because t=0 treated separately below.

For any real spatial k, t=|k|≥0 and h_t(s)=H_m(st), actual h_t C² for s>0 (at moving st=1 true derivatives zero). For t>0 (10) multiplied t² becomes
\[
 (L_0+t² L_1)h_t=0,\qquad
 L_0=\partial_s²-\frac{2m}{s}\partial_s,\quad
 L_1=-s²\partial_s²+(6m+1)s\partial_s-4m(2m+1).\tag{11}
\]
For t=0 independently h_0(s)=H_m(0)=1 and L0 annihilates 1. Thus (11) valid every real frequency, including zero and moving actual cutoff. No virtual exterior optical read.

Choose real nonnegative nonzero b∈C_c^∞((L,S)), B=∫b ds>0. The compact real adjoint spectral densities
\[
 f_0=L_0^*b=b''+(2m b/s)',\quad
 f_1=L_1^*b=-(s²b)''-((6m+1)s b)'-4m(2m+1)b
\]
are bounded smooth compact, integrals ∫f0=0, ∫f1=−4m(2m+1)B by compact derivative vanishing. For any real χ∈C_c^∞ of an admitted spatial open ball form actual smooth signed joint perturbation
\[
 d\Sigma(s,x)=[f_0(s)\chi(x)+f_1(s)(-\Delta_x\chi(x))]ds dx .\tag{12}
\]
It is a finite compact signed measure, mass zero (∫f0=0 and ∫Δχ=0). Not a singular derivative density requiring external optical beams. For every real k, Fourier convention exp(−ik·x) and compact IBP in x and s give
\[
 F_\Sigma(k)=\widehat\chi(k)\int H_m(s|k|)(f_0(s)+|k|²f_1(s))ds
 =\widehat\chi(k)\int b(s)(L_0+|k|²L_1)h_{|k|}(s)ds=0.\tag{13}
\]
Actual clipped H everywhere, compact b supports away from spectral endpoints, h_t C² at all s including cutoff, t=0 directly included. Since actual signed source intensity and its square capture integrable from finite Σ and unit PSF, Fourier uniqueness with known true aperture factor yields identical zero perturbation in actual real square mean at all poses (continuity extends a.e. zero). Thus (12) is a genuine full actual ordinary law null direction, not solely an even-row germ. It may change spectral marginal (∫_xΣ =f0(s)∫χ dx); unknown arbitrary spectra essential for this construction.

## 5. Positive normalized probability pairs and harmonic iff
Unweighted spatial signed marginal from (12) equals
\[
 \mu_0^\Sigma(dx)=4m(2m+1)B\,\Delta_x\chi(x) dx.
\]
For any real polynomial p,
\[
 \int p(x)d\Sigma=4m(2m+1)B\int\chi(x)\Delta_x p(x)dx.\tag{14}
\]
For nonharmonic p, Δ_x p nonzero polynomial cannot vanish on nonempty admitted open ball, choose a smaller ball in it where strict fixed sign holds and choose χ smooth compact nonnegative nonzero. Then exact contrast (14) nonzero. For p=|x|², Δ_x p=4, giving signed perturbation contrast 16m(2m+1)B∫χ>0. For harmonic p contrast zero.
Choose normalized nonnegative smooth baseline q0(s)g0(x) with respective strictly positive reserves on compact supp b and supp χ (slightly larger bumps inside the fixed bracket and admitted spatial ball; uniform positive q0 on bracket also feasible). Σ density bounded and compactly supported in their product. For sufficiently small fixed ε>0, true
\[
 P^\pm(ds,dx)=q_0(s)g_0(x)ds dx\ \pm\ ε d\Sigma(s,x)
\]
nonnegative with strict reserves on perturbation support, both exact total true mass1 by masszero Σ. Physical spectra and spatial distributions arbitrary in allowed chart, P^± can differ, no fixed known spectral marginal premise. Both give exact identical full ordinary HIT means by (13), true pooled MISS complements identical, every real pose, but indicated raw p moment differs by (2ε·4m(2m+1)B\intχ\Delta p\ne0). This is full actual optical alias for that raw polynomial test, not merely an even-parity row counterpair.

Harmonic sufficiency already proven by exact actual central parity identity Σ_{r=0}^m q_(m,r) Δ_x^r μ_(2r)=0 under equal actual law, test compact cutoff×harmonic p (cutoff=1 near support) to remove higher Laplacian terms; alternatively independent angular DC raw harmonic theorem for all fixed admitted radial compact H. Thus with §5 necessity **exactly harmonic real spatial polynomials among all raw unweighted polynomial moments identified under full actual ordinary law** on broad spatial-interior/unknown-spectrum prior for every fixed integer m≥1. This contrasts unobscured disk m=0 where constant even native parity identifies entire unweighted spatial marginal (in any formal m0 ODE limit L1 has no constant, this μ0 perturbation vanishes). No generalization to arbitrary smooth radial apodizer or complex pupil, fixed known spectral law or singular-truth prior; positive examples diffuse compact and unknown spectra.

**Review requested.** Dependencies: true all-m Stieltjes/gluing and fixed polynomial forward native parity/edge donors previously independently audited, including physical moment positivity; new exact physical moment recurrence §§2, native differential proof §3, actual clipped adjoint alias §§4–5 require separate math/physical audits. No centered covariance, physical shear, finite sampled/counts, statistical stability or optical computation.
