# Near-log-contact improvement candidate: compact frequency tests avoid pointwise clear-lip precision loss

**Archival status:** independent mathematical and physical-scope PASS for the specified observation law and prior only. No numerical execution or empirical device claim.

**New analytic candidate for independent mathematical/physical audit.** The earlier accepted near-log-contact upper compares pointwise actual raw Fourier and physical clear-lip errors O(log J/J), then crosses a shrinking partial-cross collar with analytic power O(d). This candidate replaces that pointwise error step by compact 2D frequency *test integrals*: polynomial-weight contour shifts bound the clear physical lips even if moving clear cutoffs fill the cross collar. The tests are deterministic functionals of actual raw mean differences, controlled by real spatial extrapolation and ordinary Fourier duality. They are **not measured frequency ordinates, additional component observations, spectral labels or extra source incidences**. No new spectral regularity assumption, numerical run, hardware or matched minimax claim.

## 1. Fixed normalized known model and stated improvement

Use exactly the fixed-band recovery-side model of optics_hard_annulus_near_log_cross_contact_actual_iid_linear_gap_loglog_sufficient_upper_20261223.md: known uniform q on fixed reciprocal support [L,U]⊂(0,∞), unit efficiency at the stipulated normalized admitted plane, zero chromatic displacement, registered unit square Q, known normalized real hard annulus with ratio ρ∈(ρ_*,ρ_*+η]⊂(0,1). Here ρ_*=(U−L)/(U+L) is cross contact, l=(1−ρ)/2,u=(1+ρ)/2, and
\[
 d=u/U-l/L=\frac{L+U}{2LU}(\rho-\rho_*)>0,\qquad
 x_d=\tfrac12(u/U+l/L)\to x_*>0 .
\]
Restrict to a sufficiently small fixed one-sided neighborhood η, with all constants below uniform over it. The unknown conditionals μ_s are arbitrary measurable probability source laws in a common fixed radius-R spatial support; no analytic spectral density, complex q-TV bound on unknown conditionals, endpoint flatness or morphology separability. The fixed positive normalized log-affine target τ=a_0+a_1 log(s/L), a_1≠0, ∫τ q=1, has a fixed positive selected covariance reserve. Physical shear additionally requires the stated selected intrinsic isotropy and inverse-stretch support slack. At each true incident only actual registered square HIT or true MISS is recorded. Fixed iid design: true n fresh incidents, known uniform real poses in the same fixed bounded nonempty 2D fitting square D. All states use the same normalized admitted count convention, not upstream entrance area/exposure equalization.

Let Y_i be the two actual admitted raw HIT means at the same known ratio, with ΔY=Y_1−Y_2 and sup_D|ΔY|≤δ. Let B=log(1/δ), J=floor[B/(4 log B)] for sufficiently small δ. Candidate deterministic pair bound and resulting actual iid upper are
\[
 \|\Delta\Sigma_\tau\|+\|\Delta g_\tau\|\le
 C\exp(-c d^2J),\qquad
 \boxed{\mathcal R^*_{\rm iid}(n,d)\le
 C\exp[-c d^2\log n/\log\log n]+D_g/n .}
 \tag{1}
\]
Constants may depend on the fixed band, state interval, support/tensor and pose reserves, but not d,n. Thus d_n² log n/loglog n→∞ would be sufficient for this actual estimator, weaker than the earlier d_n loglog n→∞ sufficient condition. The previously established necessary fixed/each-fixed-order count bounds and any pending scalar lower are distinct. No recovery asserted at d=0. The proof below derives the improvement by replacing only the pointwise comparison with a high-order integral test; it does not suppose that the *actual* raw Fourier field is analytic in a uniform tube across moving clear cutoffs.

## 2. Real raw-field and central clear-germ inputs

With forward Fourier convention negative exponent and inverse (2π)^−2,
\[
 \widehat Y(k)=W(k)F(k),\qquad
 F(k)=\int H_\rho(s|k|)\widehat\mu_s(k)q(ds),\quad
 W=\widehat{1_Q}.
\]
The normalized physical intensity is nonnegative mass one, so Y≥0, ∫Y(p)dp=|Q|=1 by integration of capture probability over all poses, |hat Y|≤1, support |k|≤1/L. Thus ||ΔY||_{L¹(\mathbb R²)}≤2 and its real directional spatial derivatives are bounded by C L^−j independently of d. In the same fixed inscribed ball of radius r_0 about p_0 in D, real equally spaced Lagrange interpolation yields
\[
 \sup_{|p-p_0|≤R_{sp}}|\Delta Y(p)|≤C e^{-c_0 J},
 \quad R_{sp}=JL/(4e).
 \tag{2}
\]
This is the audited real-ray argument: degree J nodal-error multiplier at most [e(R_sp+r_0)/r_0]^J and derivative remainder C[e(R_sp+r_0)/(L(J+1))]^(J+1). The fixed p_0 need not be zero, and will be absorbed in the large-R_sp tail geometry.

As in the prior central proof, choose a fixed very small central guarded radius b_0 so every signed real interval ±[b_0,2b_0] on *all* unit rays lies strictly below all optical edges and is separated from zero, on a uniformly analytic local radial tube, with nonzero aperture. These bounds are uniform in direction by rotation-compactness of the small nonzero annulus. The audited compact spatial tensor flat-top on the extrapolated ball, with killed lower Fourier moments and order proportional to radius, then gives C e^(−cJ) for differences of actual raw Fourier fields on this fixed guarded real annulus. It does not apply to the cross collar generally. Divide by known W there and use signed real-segment interpolation (length b_0 and fixed radius ratios, below all edges) for both central analytic germs on every direction. On fixed |r|≤b_0/2 their differences are C e^(−cJ) uniformly in direction, as are both the unweighted source characteristic G_0(r v) and the central all-active clear sum obtained from the identities in the prior proof.

We need the following transverse extension only for mathematical test contours. Fix any of three moment directions v, let v_⊥ be its perpendicular, and use longitudinal complex z and real transverse y. Write k=zv+yv_⊥, and positive-root radial variable
\[
 r(z,y)=\sqrt{z^2+y^2}.
\]
For Re z>0, Im z>0 the square has positive imaginary part; choose the root with Re r>0, Im r>0, and similarly lower-half root. For real z>0 this is the real positive radius. In the upper-right and lower-right longitudinal regions the two all-active clear analytic continuations are
\[
 \mathcal U^{up/down}(z,y)
 =\int [h_c(s r(z,y))+\rho^2 h_c(s r(z,y)/\rho)]
           \widehat\mu_s(zv+yv_\perp)q(ds) ,
\tag{3}
\]
with h_c the normalized clear analytic primitive continued from its central germ on the indicated slit side. The entire compact source factor is unchanged on the two lips. On a fixed real longitudinal interval strictly inside (0,b_0/4), and |y| below a fixed small y_c>0, its real r lies inside the earlier central disk and away from zero. Hence differences of (3) on this real interval have size C e^(−cJ), using the uniform direction central signed average for G_0 and positive branch. The same functions extend analytically to a fixed local complex disk in z at these central points for all such real y; roots are separated from zero and no edge is crossed. A fixed segment interpolation gives the smallness on its interior upper and lower disks.

For z in bounded upper-right half-plane sets away from Re z=0, including their finite positive real lips, the clear primitive is bounded up to the lips (derivative square root bounded on bounded slit-side regions), and the entire source factors are uniformly bounded by compact support. The formula thus has a uniform a priori holomorphic bound as a function of z, also after multiplying known entire W(zv+yv_⊥) (which is bounded on these fixed compact sets). Analytic integration in s follows by uniform compact bounds. For all real t in one fixed positive interval around x_* and all |y|≤y_c, follow a horizontal fixed-height chain in the upper-right region from the small central complex disk to a small fixed-radius disk about t+iH_0, where H_0>0 is fixed less than x_*/8. Chain radii can be chosen as fixed fractions of the height, and the finite number of steps has a uniform bound. Choosing the height H_0 small enough for the starting central disks or first making a finite vertical chain is possible with all geometries fixed. Three-circle gives bound C e^(−c_1J) on a radius-H_0/4 disk about every t+iH_0, with the corresponding lower-half bound by separate continuation. A tangent disk of radius H_0 then gives for every 0<a<H_0/2 at the point t±ia
\[
 |W(t v\pm i a v+yv_\perp)\Delta\mathcal U^{up/down}(t\pm i a,y)|
 \le C\exp(-c_2 a J),\qquad |y|\le y_c .
 \tag{4}
\]
The three-circle power from radius H_0/4 to radial distance H_0−a is at least a/(H_0 log 4). All constants uniform even when real t, y meet individual clear cutoffs. The bound at complex height a is a deterministic consequence of admitted raw field differences, not equality of a physical optical field to an analytic continuation through a cutoff.

At real positive t and fixed real y the arithmetic average of the two correctly continued clear lips of (3) is precisely the physical summed clear term
\[
 D_{clr}(tv+yv_\perp)
 =\int [H_c(s\sqrt{t^2+y^2})+\rho^2 H_c(s\sqrt{t^2+y^2}/\rho)]
                                           \widehat\mu_s(tv+yv_\perp)q(ds).
\]
Above an individual clear cutoff the two primitive boundary values are opposite purely imaginary; below they both equal the real clear overlap. Hence their arithmetic average clips correctly at every admitted color, also at the edge. This statement does not take a real part or conjugate the unknown source. The physical mixed component is Y_c(k)=∫C_ρ(s|k|)hat μ_s(k)q(ds), and the actual raw relation is
\[
 (1-\rho^2)\widehat Y(k)=W(k) D_{clr}(k)-2 W(k)Y_c(k).
 \tag{5}
\]
All components are identities about the one observed field.

## 3. Explicit polynomial reproducing test and uniform derivative/tail bounds

For integer M≥1 use the fixed real interval weight w_M(x)=(1−x²)^M, −1≤x≤1. On polynomials of degree ≤M the weighted L² inner product is positive definite. There exists a unique real polynomial q_M of degree≤M such that
\[
 \int_{-1}^1 w_M(x)q_M(x)p(x)dx=p(0)
\]
for all such p (finite-dimensional Riesz representation). Define K_M(x)=w_M(x)q_M(x) on [-1,1], zero outside. Its integral is one; its signed moments from order 1 through M vanish. We need quantitative bounds not an unspecified ill-conditioned evaluation inverse.

On [-1/2,1/2], w_M≥(3/4)^M. The shifted/scaled Legendre polynomials √(2j+1) P_j(2x) are orthonormal on this interval. Since |P_j(0)|≤1, Cauchy–Schwarz on this basis gives |p(0)|≤(M+1)||p||_{L²([-1/2,1/2])}. Therefore
\[
 \|q_M\|_{L^2(w_M)}\le(M+1)(4/3)^{M/2},\qquad
 \|q_M\|_{L^2([-1/2,1/2])}\le(M+1)(4/3)^M .
\]
For control of complex values and high derivatives, expand q_M in that scaled Legendre basis; each expansion coefficient magnitude is bounded by this last norm. The coefficient ℓ¹ norm of P_j(2x) grows at most exponentially: the elementary recurrence P_{j+1}(2x)=[2(2j+1)/(j+1)]xP_j(2x)−[j/(j+1)]P_{j−1}(2x) implies its coefficient norm ≤4 times the preceding plus the next preceding norm, with base 1 and 2. Thus it is ≤5^(j+1). Summing the M+1 terms absorbs polynomial factors and gives ||q_M||_{coeff}≤e^(C_3 M) after one fixed increase of C_3. Then ||w_M q_M||_{coeff}≤2^M e^(C_3 M), degree ≤3M. In particular for one fixed C_4>0:
\[
 \|K_M\|_{L^1}\le e^{C_4M},\quad
 \sup_{|z|≤2}|(1-z^2)^M q_M(z)|\le e^{C_4 M},\quad
 \|K_M^{(M)}\|_{L^1}\le e^{C_4 M}(3M)^M .
 \tag{6}
\]
The last bound uses ordinary polynomial derivatives on [-1,1]. All derivatives through order M−1 vanish at ±1, so the zero extension's Mth weak derivative is that integrable piecewise derivative, with no endpoint masses. Thus Fourier integration by parts M times gives
\[
 |\widehat K_M(\omega)|\le
 \min(e^{C_4M}, e^{C_4M}(3M/|\omega|)^M)
 \quad(\omega\ne0),
 \tag{7}
\]
with the first bound at zero. This is a controlled frequency-test tail, not a radial optical intensity approximation.

For complex contour shifts a stronger endpoint estimate holds: at z=±1+i a with |a|≤κ≤1/2,
\[
 |(1-z^2)^M q_M(z)|\le e^{C_5 M}(3|a|)^M .
 \tag{8}
\]
It uses |1-z²|≤3|a| and the polynomial q_M coefficient bound at |z|≤2. Fix κ>0 so small that e^(C_5+C_4)(3κ)≤e^(−2). This suppresses vertical side terms even after multiplication by the other real test's L¹ norm. Constants κ,C_4,C_5 are absolute kernel constants; independent of d or M.

## 4. Test the actual raw Fourier difference using only real raw-field control

Choose the same three fixed rotated moment rays as the earlier upper: rotate e_1,e_2,(e_1+e_2)/√2 by an angle avoiding all finite W zero directions at radius x_*. This is possible since an individual square sinc-zero line meets that fixed circle in finitely many points and only finitely many line indices meet the circle. Then for all sufficiently small d, W is bounded away from zero along all three rays near x_d.

For each of these directions and every real t in the centered cross subinterval |t−x_d|≤d/128, put k_0=t v. Set h=γ d with a fixed small γ>0 to be chosen for the analytic cross Taylor radius in §6; decrease the known state neighborhood as needed so h≤y_c, κh<H_0/2 and every test rectangle lies in the fixed positive real neighborhood of x_* in longitudinal coordinate. Define the signed tensor frequency functional
\[
 \mathcal L_{M,h,k_0}(B)=
 \int_{-1}^1\int_{-1}^1 K_M(x)K_M(y)
 B(k_0+h x v+h y v_\perp) \,dxdy .
 \tag{9}
\]
Here B is a mathematical field on real spatial frequencies, and the test is an ordinary integral (no oracle). For B=hat(ΔY), since ΔY∈L¹ and K compact bounded, Fourier Fubini yields exactly
\[
 \mathcal L(\widehat{\Delta Y})
 =\int_{\mathbb R^2}\Delta Y(p)e^{-ik_0\cdot p}
           \widehat K_M(h p\cdot v)\widehat K_M(h p\cdot v_\perp) dp .
 \tag{10}
\]
Jacobian h² has already canceled because (9) is written in dimensionless test coordinates; this identity is direct Fourier evaluation, not a measured spectral integral. The real spatial field here is the true square HIT mean difference, not the unresolved point intensity.

Inside the real extrapolated ball from (2) bound (10) by C R_sp² exp(−c_0J+2C_4 M). Outside it, for sufficiently large J, |p|≥R_sp/2 (p_0 fixed); in the orthonormal basis v,v_⊥ at least one coordinate has magnitude ≥R_sp/(2√2). Apply (7) to that coordinate and its first bound to the other. Since ||ΔY||_1≤2, the outside integral is ≤C exp(2C_4 M)(C M/(h R_sp))^M. This controls **all spatial directions** even for a very elongated oscillatory test along a single coordinate: the tensor product supplies decay in at least one coordinate for every point outside the ball. No absolute Airy mass-tail rate or square deconvolution is needed for this step.

Choose M=floor(κ_M h J) with one sufficiently small fixed κ_M>0. When hJ is large enough so M≥1, h R_sp=(L/(4e))hJ allows κ_M so small that the outside bound is ≤C e^(−2M). Also M≤κ_M h_max J, so the inside term is ≤C e^(−c_0 J/2) after absorbing R_sp². We may later further decrease κ_M but all constants remain independent of d. When hJ is above a fixed threshold, M≥c hJ; consequently
\[
 |\mathcal L(\widehat{\Delta Y})|\le C e^{-c hJ}.
 \tag{11}
\]
For bounded hJ the ultimate cross bound can use the trivial uniform field bound with larger C, no positive-degree kernel required. We will only work with the functional where M≥1.

## 5. Contour test of the physical summed-clear lips: no pointwise boundary loss

For each fixed real dimensionless transverse y∈[-1,1], the longitudinal complex variable for the test is z∈[-1,1]+i[0,κ] and actual frequency (t+h z)v+h y v_⊥. Let V^{up}(z,y) be W times Δ\mathcal U^{up}(t+h z,h y). It is holomorphic in z on the interior upper rectangle by (3), uniformly bounded there up to real lips, and continuous to those lips even when a real point is an individual clear cutoff. These facts hold uniformly over all admitted s because the clear primitive is bounded continuous on each finite slit side and the source factors are entire compact; dominated convergence gives the integrated lip. The lower analogue uses the separate lower rectangle. On z=x+iκ with x∈[-1,1], (4) with actual height κh and real longitudinal t+hx gives
\[
 |V^{up}(x+i\kappa,y)|\le C e^{-c_7 hJ},
\]
and the same for the lower top; c_7>0 includes fixed κ. Uniformity holds for transverse |hy|≤h≤y_c. No extension through real clear branch points is required.

The one-dimensional integral of the upper boundary lip against K_M(x) can be shifted within the rectangle since the test factor k_M(z)=(1−z²)^M q_M(z) is an entire polynomial. Apply Cauchy contour theorem first starting at imaginary height ε>0, with the two vertical sides and horizontal top. Let ε↓0; bounded continuous lip and fixed polynomial allow dominated convergence. The resultant bottom integral equals the top integral plus vertical-side integrals with orientations of no concern for their absolute bounds. On top use (6) and above V bound; on vertical sides use uniform V bound and (8). Including the second real test |K_M(y)| and integrating y, the absolute double integral is at most
\[
 C e^{2C_4' M-c_7 hJ}
   +C e^{(C_5+C_4)M}(3\kappa)^M
 \le C e^{2C_4' M-c_7 hJ}+C e^{-2M}.
\]
Here C_4' fixed may be enlarged; the height κ makes the second term valid by construction, including the transverse test norm. The same argument holds for the lower lip with downward rectangle, independently of the upper source factor. Decrease κ_M in M=floor(κ_M hJ) so 2C_4'M≤c_7 hJ/2; (11) still holds. Since M comparable to hJ for large hJ, each lip's test is bounded by C e^(−c hJ). The physical summed-clear term is the *arithmetic* average of these two real lips. Therefore
\[
 |\mathcal L(W\,\Delta D_{clr})|\le C e^{-c hJ}. \tag{12}
\]
This bypasses the earlier O(vertical height) pointwise physical lip descent error. Moving clear cutoffs on the real interval are allowed, because the contour's interior is strictly in the half-plane where the chosen analytic branch exists. At no point is an actual *clipped* real clear component assumed holomorphic across those cutoffs.

Equations (5), (11) and (12) yield
\[
 |\mathcal L(W\,\Delta Y_c)|\le C e^{-c hJ}. \tag{13}
\]
All three test terms are deterministic identities of comparisons of true raw admitted fields with a supplied common operator, using mathematical continuations of clear components. They are not three independent data records. We still need to convert a cross integral into an accurately localized value; its actual partial analytic branch makes this possible.

## 6. Reproducing the isolated partial-cross value on a box of width proportional to gap

For k_0=t v with |t−x_d|≤d/128, the real radial center lies at distance at least 63d/128 from both endpoints of I_ρ. Consider complex coordinates ζ,η around k_0, namely k=(t+ζ)v+η v_⊥, independent complex variables. On a polydisc |ζ|,|η|≤β d, with one fixed sufficiently small β>0, the root r=√[(t+ζ)^2+η²] is analytic matching positive real at center, and |r−t|≤C(|ζ|+|η|)≤d/8. This follows from t≥x_*/2 and the uniformly bounded derivative of the analytic positive root in a fixed complex neighborhood of the positive radial center (or rationalize difference with denominator r+t bounded away zero). Choose β small enough for the last inequality across the compact centers. The branchpoints as radial t variable of C_ρ(sr) are ±l/s,±u/s, each real; positive lower ones ≤l/L, upper ≥u/U. Thus this radial polydisc image excludes every cross branch point and zero, uniformly in s. The partial-cross branch C_ρ(sr) matching the center value has a holomorphic bounded lift there, obtained by integrating its normalized derivative from the radial center; derivative has fixed bound because r stays away zero and the square-root factors have bounded moduli. This lift agrees with the actual partial cross on neighboring real frequencies, by the strict collar. Entire W and compact source factors preserve the uniform holomorphic bound. Hence
\[
 A(\zeta,\eta):=W((t+\zeta)v+\eta v_\perp)
      \int C_\rho(s r)\,\Delta\widehat\mu_s((t+\zeta)v+\eta v_\perp)q(ds)
]
is holomorphic and uniformly bounded on this polydisc. In the integral Δhat μ is the difference of the two entire source transforms, and C_ρ is the same known optical branch for both worlds.

Choose h=γ d with γ/β sufficiently small (<1/2). For the real rectangle |ζ|,|η|≤h, A is the actual W ΔY_c. Cauchy bounds its two-variable Taylor coefficient of ζ^i η^j by M_0(β d)^{−i−j}, since the polydisc radii are βd. Truncate in each coordinate at degree M; the sum of all remaining terms has pointwise error on the h rectangle ≤2M_0(γ/β)^(M+1)/(1−γ/β)^2. Exact reproduction of each polynomial of degree≤M by K_M means the product test (9) evaluates this rectangular Taylor polynomial at (0,0). By (6) its integrated remainder is at most C exp(2C_4 M)(γ/β)^(M+1). Fix γ sufficiently small so this is ≤C e^(−M). This choice depends only on the analytic and polynomial constants, not d,J. The parameter order is: select β and kernel constants, κ, then γ, and finally κ_M small for the raw/clear tests. Shrink known neighborhood as needed to keep all fixed central/transverse constraints.

Therefore (13) implies the true value estimate
\[
 |W(k_0)\Delta Y_c(k_0)|
 =|A(0,0)|\le C e^{-c hJ}+C e^{-M}\le C e^{-c' dJ}
\]
when hJ large; use a larger C and trivial actual cross bound when hJ bounded. Divide by the fixed real aperture floor on our chosen rays. Uniformly on their centered real cross subintervals,
\[
 \boxed{\displaystyle \sup_{|t-x_d|\le d/128}|\Delta Y_c(tv)|
                   \le C\exp(-c dJ).}
 \tag{14}
\]
This is the genuinely new moving-edge estimate. Its proof is not a positive averaging approximation of individual observed Fourier ordinates: the signed reproduction kernel exactly cancels the low Taylor terms of the *analytic isolated cross*, and its integration of the actual raw field is bounded via (10). No local derivative bound on the full physical mixed raw Fourier field in that region has been used.

## 7. Shrinking cross continuation and actual finite-count conversion

The remaining analytic log recovery is precisely the already reviewed shrinking-cross-collar tangent geometry, with (14) as improved input. Briefly the actual partial cross germ on the real collar extends holomorphically through the disk |t−x_d|<d/2 because lower branchpoints are ≤x_d−d/2 and upper ≥x_d+d/2 for all colors; its value and derivatives needed for the primitive are uniformly bounded away from t=0. Use centered interval length d/64 (the interval in (14)), outer disk radius 7d/64 and output radius 2d/64; real-segment Lagrange comparison ε(5e)^j+(7/5)M(5/13)^(j+1) yields fixed power of ε=C e^(−c dJ) on the small disk. If dJ is too small to make ε a small relative bound, use the uniform holomorphic bound instead; the final statement with larger constant remains valid.

In a fixed-height tangent upper-half disk centered x_d+iH, H<x_*/8, the small subdisk about x_d+i(d/64) of radius d/256 lies inside the available local disk. Normalize to unit disk with small center a_d=−i(1−(d/64)/H). The Möbius automorphism ζ=(ξ−a_d)/(1−\bar a_d ξ) maps a preimage disk about zero of radius 1/32 into the available small disk; for |ξ|≤1/4, the identity 1−|ζ|²=(1−|a_d|²)(1−|ξ|²)/|1−\bar a_d ξ|²≥c d yields three-circle propagation power ≥c'd toward that fixed interior disk. The partial cross upper analytic branch is uniformly bounded on this tangent disk by the fixed known derivative away from zero and compact support. Thus exponential error e^(−c dJ) becomes e^(−c d² J) at fixed interior. This is the reviewed tangent disk step of the separate d loglog n upper, with only input replaced. A fixed upper-right chain to small positive t_b<l_min/(8U) avoiding all real edges/zero, and the common continued logarithmic correction, retain a fixed positive power:
\[
 C_{\rho,cont}(y)=c_\rho\log y+c_{0,\rho}+c_{2,\rho}y²+O(y⁴),
 \qquad |c_\rho|=4ul/\pi>0,\quad
 c_{2,\rho}=-(c_\rho/4)(u^{-2}+l^{-2}).
\]
The known constants and extension bounds are uniform in compact ρ. Subtract (c_ρ log(tL)+c_{0,ρ})G_0(t) from continued isolated field, divide by c_ρ, then subtract (c_{2,ρ}/c_ρ)t²G_2(0) (known spectral unit mass moment). The resulting holomorphic fixed central disk field has Taylor jet through order two equal to ∫log(s/L)Φ_s(t)q(ds). A fixed positive segment where the log is bounded, followed by fixed interpolation to DC and Cauchy estimates, gives the log moment differences with exponential error e^(−c d²J). G_0 direct moments have still smaller e^(−cJ) error. These steps are exactly those of the earlier rigorous log continuation proof; no extra spectral control is now introduced. Polarize the three rotated rays, combine τ's known affine row, center once, and apply the positive selected SPD reserve. This proves the deterministic (1).

For actual n fixed iid true incidents use Bernoulli score 1{HIT} including zero on true MISS. Bin into m_n² equal pose cells with m_n asymptotic to (n/log n)^(1/4); true incident occupancy Chernoff, conditional independent bounded marks at iid poses and uniform real raw Lipschitz bin bias yield sup raw mean estimation error r_n=C(log n/n)^(1/4) on D except probability ≤n^−2. Choose a measurable admitted approximate fit at the same supplied known ratio per finite incident/HIT count vector, with fit excess ≤r_n. True source is feasible, so actual admitted pair truth/fit differs ≤3r_n on D. Apply the deterministic bound above to those **actual admitted fields**, not to an assumed measured continuation of the histogram. Since J_n proportional to log n/loglog n and output bounded, exceptional RMSE contributes D_g/n. This proves the candidate upper (1), with no need to implement the polynomial tests as a physical measurement scheme. The resulting estimator is still the same actual admitted-fit experiment; the tests are a proof of its inverse stability.

## 8. Improvement, remaining barrier and independent audit gates

The previous pointwise bound retained a vertical lip approximation loss O(a) at height a, leading via balance e^(−c a J)+a to only O(log J/J) for isolated cross point error. Equations (9)–(14) rigorously replace that tentative pointwise step if independently accepted: contour displacement of the weighted lip integral uses height proportional to box width h and exponential endpoint suppression, while the 2D compact real frequency tests' inverse-transform tails are controlled over *all* spatial directions within/outside the actual extrapolated raw field ball. The final shrinking-collar-to-fixed-interior continuation still loses power proportional to d. No stronger exponent for that remaining step or actual-law lower bounding it is claimed. The candidate thus gives d² log n/loglog n→∞ sufficient versus prior d loglog n→∞ sufficient. This is a meaningful larger near-contact recovery range, not a rate match with the separately audited fixed-order/superpolynomial necessary conditions or pending uniform-order scalar lower.

Neither assuming complex source spectral TV regularity nor directly observing target moments was necessary. Compact spatial support, actual q-weighted source probabilities, known fixed normalized pupil and same fixed bracket provide the stated analytic half-plane bounds; the frequency-test method is a deterministic comparison technique on these actual raw fields. The unknown q-conditional source profiles need not be complex analytic in color, and no complex continuation in s is assumed. The method gains no extra detected/undetected marks, point stream, independently measured optical channels, or calibration oracle.

**Review gates.** Check uniform central clear estimates on fixed transverse small real y and analytic longitudinal root in right upper/lower quadrant; the weighted polynomial reproducing kernel coefficient/derivative/side bounds; real raw square Fourier Fubini with true L1 mass and all-direction test tails; both clear contour shifts across the boundary by dominated convergence (without continuing actual clipped law); analytic partial cross polydisc and signed reproduction; uniform h~d, M~hJ constants and bounded-hJ fallback; and use of previously audited tangent/log/iid proof at its exact scope. Existing fixed-collar/moving-edge input proof and prior near-contact tangent upper remain distinct until this audit passes. No numerical execution, optical data, arbitrary source-class or pupil transfer, equality recovery, or upstream throughput/read-cost claim.
