# Uniform-in-order norm ledger for the near-log-contact truncated Mellin lower

**Archival status:** independent mathematical and physical-scope PASS for this stated model and restricted claim. No numerical execution, hardware inference, or unreviewed extension.

**New analytic candidate for independent mathematical/physical review.** This strengthens the constants ledger of the fixed-order truncated auxiliary hull proof; it does **not** choose a growing order N(n,δ) or assert an improved combined minimax rate. All constants below are made uniform in N and sufficiently small positive δ by retaining the product-factor structure and using explicitly normalized spatial polynomial bumps smoothed inside the fixed positivity reserve. The allowed target gap decreases with order. No numerical calculation or execution. The preceding fixed-order proof is a separate donor.

## 1. Common model and precise scope

Keep the actual fixed calibrated hard-annulus model of the fixed-order donor optics_hard_annulus_near_log_contact_fixed_order_Mellin_hull_truncation_actual_count_lower_20261223.md: s in fixed positive bracket [L,U] with a single fixed known normalized continuous spectral density q(s)>0 through its endpoints, unit efficiency at the stipulated normalized admitted plane, zero chromatic shift, fixed physical square, known ρ approaching ρ_*=(U−L)/(U+L) from above, δ=ρ−ρ_*. Restrict to a compact known right neighborhood [ρ_*,ρ_*+δ_0^initial]⊂(0,1). Fix strictly positive normalized target τ(s)=a_0+a_1 log(s/L), a_1≠0, ∫τ q=1. The actual admitted class consists of compact color-conditional unit sources with fixed spatial support, fixed positive selected covariance reserve and an admissible common radial baseline p_* possessing one fixed positive-density inner spatial reserve. For physical reduced shear also require selected intrinsic isotropy under corresponding inverse determinant-one stretch and strict support slack. The class must admit the arbitrarily small spatially smooth compact perturbations constructed below; no fixed all-order spectral or spatial smoothness envelope, per-color radiality, or finite-dimensional source family is implied.

All constants may depend on this fixed band, spectral/target coefficients, compact ratio neighborhood, support/positive density/selected-tensor reserve, square and bounded pose region. We will exhibit constants A>1, C_A,C_B,C_K,c_*>0 and N_0≥7, δ_0>0 depending *only on those fixed ingredients*, not on N≥N_0 or 0<δ≤δ_0. For a deterministic order-specific amplitude
\[
 \alpha_N=c_*\exp[-C_A N\log(N+1)]
\]
the actual positive pair at the known supplied ρ has
\[
 \text{target distance }\Delta_N(\rho)\ge c_1\exp[-C_B N\log(N+1)]>0,
 \qquad
 \sup_p|\Delta Y_{N,\rho}(p)|\le C_K\alpha_N A^N\delta^{N-11/2}.
 \tag{1}
\]
The same actual causal true H/M chain argument then bounds KL by C n α_N² A^(2N) δ^(2N−11), with constant independent of N and δ. This is an order-indexed bound, deliberately not optimized here. It retains the decrease in gap; even a large-order formal optical cancellation is not a nonvanishing-gap lower unless source positivity and target mass are separately controlled.

## 2. Accepted polynomial syzygy: keep its product-factor structure in the constants

Use notation of the fixed-order donor, based on the dual-audited equality optical null: l=(1−ρ)/2, u=(1+ρ)/2, a=l², b=u², θ=ρ², Q_v(v)=(v−a)(b−v), D_v=v∂_v. The clear-null polynomial operator is
\[
 \mathfrak A_B(p,v)=\theta(p+2D_v+1)(p+2D_v+3)B
 -(1+\theta)v(p+2D_v+4)(p+2D_v+3)B
 +v^2(p+2D_v+4)(p+2D_v+6)B .
\]
Take B_0=Q_v^N and B_1=v Q_v^N \mathcal N_ρ(v), with fixed-degree polynomial \mathcal N_ρ of the accepted adjoint formula in that donor. The coefficients of \mathcal N_ρ are polynomials in a,b,θ and are bounded on the compact ratio neighborhood, its degree is at most six, and \mathcal N_ρ(b)>0. Define the coefficient polynomials A_{B,j}(p), clear-null vectors a_j^{spec},b_j^{spec}, cross transforms D_j(p), S_a=∑a_j^{spec}D_j, S_b=∑b_j^{spec}D_j, and
\[
 F_j(p)=(p+2j)(a_j^{spec}S_b-b_j^{spec}S_a)
\]
as in the accepted algebra. Their largest j is at most J_N=2N+9. The exact three physical clipped overlap Mellin rows are null identically by the clear two-row rational identity and cross antisymmetry. This algebra is the same for all N. We use the conservative derivative count of the existing accepted equality construction (at most five log derivatives), not the separately proposed sharpened fractional-transpose identity.

Write ||P||_{coeff}=∑_j|P_j| for the coefficient ℓ¹ norm; it is submultiplicative. All polynomial factors of fixed degree occurring in \mathfrak A_B, Q_v, v\mathcal N_ρ and their finitely many derivatives have uniform bounded coefficient norms on the compact ρ neighborhood. Crucially do not estimate arbitrary division by Q_v^(N−2): factor it by the product rule instead. If V(v) is either fixed-degree factor 1 or v\mathcal N_ρ, then ordinary derivatives of Q_v^N V through order two are combinations of
\[
 Q_v^N V^{(r)},\quad
 NQ_v^{N-1}Q_v' V^{(r)},\quad
 N(N-1)Q_v^{N-2}(Q_v')^2 V,\quad
 NQ_v^{N-1}Q_v''V,
\]
with bounded fixed coefficients and r≤2. Multiplication by v,v² and use of Euler derivative preserve this structure. After factoring Q_v^(N−2), the remaining polynomial degrees are bounded by an absolute finite degree independent of N, and the coefficients are bounded by C(N+1)^2. Thus for each r=0,1,2 the coefficient of p^r in \mathfrak A_B has the exact form Q_v^(N−2) P_{B,r,ρ,N}(v), where deg(P_{B,r})≤D_0 fixed, and
\[
 \sum_{r=0}^2||P_{B,r,\rho,N}||_{coeff}\le C(N+1)^2 .
\tag{2}
\]
This yields the aggregate bound, not just an individual coefficient bound,
\[
 \sum_{j,r}|[p^r]A_{B,j}(p)|
 \le C A_0^N(N+1)^2
\tag{3}
\]
since ||Q_v||_{coeff} is uniformly bounded. Here and below all symbols A_i can be enlarged to be >1. No coefficient division conditioning or exponentially many uncontrolled product terms occurs.

## 3. Uniform spectral coefficient and endpoint estimates

In w=−log y the actual clipped cross-derivative density pushed forward to its compact log hull J_ρ=[−log u,−log l] is η_ρ(w)=(4/π)√Q_v(e^{-2w}), zero elsewhere. D_j(p) is the bilateral Laplace transform of η_ρ e^(−2jw). By (2),
\[
 S_B(p)=\sum_{r=0}^2 p^r\mathscr L[G_{B,r}](p),\qquad
 G_{B,r}(w)=\frac4\pi [Q_v(e^{-2w})]^{N-3/2}
                       P_{B,r,\rho,N}(e^{-2w}) \quad(w\in J_\rho),
\]
with zero extension outside. This equality is obtained by collecting polynomial coefficients under the finite cross integral; it is exact. All these densities vanish sufficiently strongly for the derivatives used below.

Use Q_w(w)=Q_v(e^{-2w}). Since a,b are uniformly positive and separated over compact ρ, the endpoints of J_ρ lie in a common compact interval and Q_w has simple distinct zeros with slopes bounded away from zero. Choose one fixed-width one-sided endpoint neighborhood at each end (take its width ≤1), disjoint for every supplied ρ. At the upper endpoint w_+=−log l, put t=w_+−w. On that neighborhood write
\[
 Q_w(w_+-t)=t R_\rho(t),\quad
 0<R_{min}\le R_\rho(t)\le R_{max}<\infty.
\]
The smooth quotient R_ρ and its derivatives through order five are uniformly bounded (divide at the simple root or use the integral factorization of Q_w'). The lower endpoint is identical with reversed distance. Derivatives of R_ρ(t)^(N−3/2) through fixed order ≤5 are bounded by C A_1^N(N+1)^5: differentiate as powers of a positive uniformly bounded factor with uniformly bounded reciprocal and fixed-order derivatives. Derivatives of t^(N−3/2) through k≤5 yield factors at most C(N+1)^5 and reduce the exponent by k. Equation (2) bounds the fixed-degree P_{B,r}(e^{-2w}) and all its log-coordinate derivatives through order five by C(N+1)^2. Product rule at a **fixed** number of derivatives consequently gives, with possibly enlarged A_1 and one fixed polynomial power K,
\[
 |\partial_w^k G_{B,r}(w)|\le
 C A_1^N (N+1)^K t^{N-3/2-k},\qquad 0\le k\le5,
 \tag{4}
\]
on either endpoint neighborhood. A factor t of nonnegative residual exponent is bounded there because its width ≤1. On the whole hull supnorm of these derivatives is at most C A_1^N(N+1)^K: away from the endpoint neighborhoods Q_w is uniformly positive and bounded, so the same derivative-of-positive-power argument applies, and (4) handles endpoints. For N≥7 these derivatives extend continuously by zero through order five; the compact distribution derivatives agree with the ordinary bounded functions without boundary atoms. This verifies the fixed derivative order uniformly even for increasing polynomial exponent N, not a uniform all-order smoothness statement.

By (3) the sum over j of coefficient norms of (p+2j)a_j^{spec} (or b_j^{spec}) is bounded by C A_0^N(N+1)^3, since j≤2N+9. The finite-degree p polynomial multiplying each S_B uses at most three external derivatives; the S_B density representation uses at most two more. Thus the underlying compact inverse Laplace functions \mathcal G_{j,ρ,N} of F_j are ordinary real linear combinations of at most five derivatives in (4). Summing the coefficient bounds over j and the finite r gives, after increasing a single exponential constant A_2 to absorb fixed polynomial factors,
\[
 \sum_j\sup_{w\in J_\rho}|\mathcal G_{j,\rho,N}(w)|\le C A_2^N,\qquad
 \sum_j|\mathcal G_{j,\rho,N}(w_+-t)|\le
       C A_2^N t^{N-13/2}\quad(0\le t\le t_0),
 \tag{5}
\]
and analogously at the other endpoint. This uses only p-degree ≤5, not a derivative count increasing with N in the spectral coordinate. For k<5, t^(N−3/2−k)≤t^(N−13/2) when t≤1. These constants are independent of N and δ. The spectral degree grows, but its coefficient norm is exponential rather than an uncontrolled inverse conditioning.

Translate by log L+log u and return to s as before, f_j(s)=s^(2j−1)\mathcal G_j(log s−log L−log u). The auxiliary signed hull is [L,U_ρ], U_ρ=L u/l. Its excess log width e_ρ=log(U_ρ/U)>0 obeys cδ≤e_ρ≤Cδ. Sup U_ρ finite fixed. Since j≤2N+9, the factors s^(2j−1) (and the Jacobian in ds=s dw) are bounded by another exponential A_3^N on the fixed positive enlarged compact s interval. Factors r^(2j) for 0≤r≤1/L are bounded by another exponential in N. Restrict δ_0^initial if needed so e_ρ<t_0. From the upper endpoint estimate (5), the omitted auxiliary strip yields
\[
 \sup_{r\ge0}\left|\int_U^{U_\rho}H_\rho(rs)\sum_jr^{2j}f_j(s)ds\right|
 \le C A_4^N\frac{e_\rho^{N-11/2}}{N-11/2}
 \le C A^N\delta^{N-11/2}.
 \tag{6}
\]
For r>1/L the physical component is zero; denominator N−11/2≥3/2. The factor from e_ρ proportional to δ is absorbed in A. Also \sum_j||f_j||_∞≤C A^N on their whole auxiliary hull (and hence admitted band), and every omitted-strip integral against a fixed bounded scalar weight has that same C A^N δ^(N−11/2) bound. Exact Mellin null on full auxiliary hull makes (6) the actual restricted optical residual. The auxiliary hull contains *signed coefficient functions* only, not a spectral density of extra photons or an allowed alternative larger source band.

## 4. Uniform lower bound on the full log pairing and controlled trimming

At p=0 the accepted adjoint identity gives
\[
 S_b(0)=\frac2\pi\int_a^b Q_v(v)^{N-3/2}\mathcal N_\rho(v)^2dv.
\]
Its lower bound can be made exponential uniformly in N. At v=b, \mathcal N_ρ(b)>0 uniformly on the compact ρ neighborhood by its explicit expression. Parameterize v=a+(b−a)z; by uniform continuity select one fixed subinterval in z strictly below 1 and above 0, sufficiently near 1, with |\mathcal N_ρ(v)|≥c_0>0 throughout. On that fixed interior interval Q_v(v)≥q_0>0 and b−a has a positive floor. Hence S_b(0)≥c B_0^(−N) with B_0 fixed >1. Similarly ab has uniform positive floor and θ≥θ_min>0. Since a_0^{spec}(0)=3θ(−ab)^N and b_0^{spec}=0, the translated full auxiliary hull integrals satisfy exactly
\[
 \int_L^{U_\rho}f_0(s)ds=0,\qquad
 \left|\int_L^{U_\rho}\tau(s)f_0(s)ds\right|
 =|a_1|3\theta(ab)^N S_b(0)\ge c B^{-N}.
 \tag{7}
\]
Here the affine log formula for τ is extended only as a bounded scalar weight on the auxiliary compact strip. It is not a normalized physical target on that strip. The sign is irrelevant. The common translation does not change the Mellin derivative at zero because F_0(0)=0.

On the actual restricted band the omitted integral in (7) has absolute value ≤C A^N δ^(N−11/2) by (6). Divide by c B^(−N). Choose one fixed δ_0≤δ_0^initial, δ_0<1 so AB δ_0≤1/2 (enlarge A to include all constants if needed). For N≥7 and δ≤δ_0 this relative bound is ≤C' δ_0^(−11/2)(AB δ_0)^N, since δ^(N−11/2) is increasing with δ for every such N. Choose N_0 fixed sufficiently large that this is ≤1/2 for every N≥N_0. Consequently
\[
 \left|\int_L^U\tau(s) f_{0,\rho,N}(s)ds\right|\ge \tfrac12 c B^{-N}
 \quad(N\ge N_0,\ 0<\delta\le\delta_0).
 \tag{8}
\]
This is a uniform target-retention estimate with exponentially decreasing order dependence; it is not merely pointwise continuity in δ at each N.

## 5. Explicit normalized smooth spatial bump and simultaneous positivity reserve

The spatial derivative burden is the substantial amplitude cost. We now give a single independent-in-order construction of an N-dependent normalized bump whose required derivative norms are controlled.

Choose a fixed small square [−r,r]^2 centered inside the common positive spatial disk of p_*, with room for convolving by another fixed nonnegative even unit-mass C∞ bump κ_0 whose support is sufficiently small that the resulting total support stays in that disk. Fix r and κ_0 independently of N,δ. Let M_N=4N+22 and
\[
 P_N(x_1,x_2)=\prod_{i=1}^2(1-(x_i/r)^2)^{M_N}\mathbf 1_{\{|x_i|\le r,\ i=1,2\}},
 \qquad W_N=P_N/\int P_N.
\]
This is a nonnegative even mass-normalized compact spatial function (the indicator means restriction to the square; no derivative discontinuity at the degrees used). On the central half-square both factors ≥(3/4)^{M_N}; hence ∫P_N≥r²(3/4)^{2M_N} and the normalization is ≤C A_5^N. The polynomial coefficient sum in the rescaled variables (x_i/r) is 2^(2M_N). Total partial derivative order k multiplies this sup estimate on the unit square by at most (2M_N/r)^k. Each one-dimensional endpoint zero has order M_N; zero extension has ordinary continuous derivatives through order M_N−1 as used here, with no boundary terms in the corresponding weak derivatives. Thus for every multi-index |β|=k≤4N+20,
\[
 \|\partial^\beta W_N\|_\infty\le C A_6^N(C_r N)^k .
\]
Set χ_N=W_N*κ_0. It is C∞, nonnegative, mass one, even, centered, shares the fixed compact positivity reserve, and the above required derivative bounds persist by convolution with nonnegative L¹-norm-one κ_0. In particular no assumption of a fixed C∞ bump having arbitrarily small high derivatives is made. The roughly factorial-order derivative growth is explicit.

The spatial spin operator T=∂_1²−∂_2² and (-Δ_x)^j Tχ_N have total derivative degree 2j+2≤4N+20 and coefficient ℓ¹ norm ≤2^(j+1) for j≤J_N. Therefore
\[
 \max_{j\le J_N}\|(-\Delta_x)^j T\chi_N\|_\infty
 \le\exp[C_6 N\log(N+1)]
\]
after absorbing fixed A_i,C_r factors. Combine with the aggregate spectral sup norm \sum_j||f_j||∞≤C A^N from §3 and the fixed q_min>0 to bound the actual density perturbation before scaling, everywhere on the actual [L,U] times spatial support, by exp[C_A N log(N+1)] with sufficiently large fixed C_A. Set
\[
 \alpha_N=c_*\exp[-C_A N\log(N+1)]>0
\]
for a single small fixed c_*>0 chosen from the strict baseline positive density and selected tensor/support slack. Then the actual conditional sources
\[
 u_{\pm,N,\rho}(s,x)=p_*(x)\pm\alpha_N q(s)^{-1}
            \sum_{j=0}^{J_N}f_{j,\rho,N}(s)(-\Delta_x)^jT\chi_N(x),
 \qquad L\le s\le U,
\]
are at least p_*/2 for every N≥N_0, all small δ, s and x. The perturbative support is fixed within the baseline. By the derivative integration identities all conditional masses are exactly one and conditional centroids zero; each j≥1 term has zero second moment, j=0 contributes exactly 2diag(1,−1) since ∫χ_N=1. The uniform sup perturbation bound also permits keeping the actual selected central covariance in its strict positive reserve by one fixed decrease of c_* (support and volume fixed, τ positive normalized). If physical intrinsic inverse-stretch support is required use the same strict margin for this sufficiently small actual spin. This construction respects a broad compact-source prior and keeps actual q unchanged, not an all-orders smoothness cap on the source family or a per-color radiality restriction. Spectral coefficient functions are ordinary bounded; the actual band restriction is permitted.

Equation (8) gives the selected covariance tensors μ_0 I±2α_N I_{N,ρ}diag(1,−1), where |I_{N,ρ}|≥c B^(−N). Their equal trace and positive tensor reserve imply target covariance or normalized two-component shear gap
\[
 \Delta_N(\rho)\ge c_1\alpha_N B^{-N}
   \ge c_2\exp[-C_B N\log(N+1)]
\tag{9}
\]
for a fixed C_B. The right-hand side decreases with N. The direct amplitude cost is from retaining genuine density positivity in the presence of high spatial derivatives, not a spectral determinant bound. Nothing here proves a nonvanishing gap under growing order or sharpness of this particular derivative envelope.

## 6. Uniform actual H/M pair optical and likelihood bounds

All actual source laws above are defined only for the stipulated [L,U]. The actual pre-aperture optical difference for the normalized annulus is
\[
 \Delta F(k)=2\alpha_N\widehat{T\chi_N}(k)
          \int_L^U H_\rho(|k|s)\sum_j |k|^{2j} f_j(s)ds .
\]
The auxiliary full signed cancellation plus (6) bounds the integral by C A^N δ^(N−11/2). Since χ_N is nonnegative unit mass, |hat(Tχ_N)(k)|≤|k|² on real frequencies, independently of the growing derivative order and normalization; this is simply Fourier differentiation and |hatχ_N|≤1. The actual optical support is |k|≤1/L, and multiplying by the known square W (|W|≤|Q|) and Fourier inverting supplies
\[
 \sup_{p\in\mathbb R^2}|\Delta Y(p)|\le C_K\alpha_N A^N\delta^{N-11/2}.
\]
Actual MISS probability difference is its negative. This establishes (1) jointly with (9). No actual OTF sample, component record or extra photon is observed.

The baseline genuine HIT and true MISS probabilities have one common positive lower floor over the fixed compact known ratio, spectral and allowed real pose regions, by nonnegative unit real-analytic spatial intensity and compactness of the normalized square convolution. This is the previously audited fixed-order argument and is independent of N because the baseline p_* is fixed and all actual u_±≥p_*/2 with unit conditional mass. The conditional mark probabilities remain bounded below by one positive constant for all N≥N_0 and 0<δ≤δ_0. Per-pose actual categorical KL is thus at most C α_N² A^(2N)δ^(2N−11). The common causal next-pose policy has the same conditional action law given the same recorded past and calibrated ρ, so chain KL of all true incident H/M transcripts satisfies
\[
 D_{KL}(\mathbb P_{+,n,\rho,N}\|\mathbb P_{-,n,\rho,N})
       \le C n\alpha_N^2 A^{2N}\delta^{2N-11}.
 \tag{10}
\]
An identical separately supplied point law contributes no pair KL.

Combining the same two-world posterior/affinity inequality of the fixed-order donor with (9)–(10), the *order-indexed* broad true causal RMSE bound is
\[
 \mathcal R^*_{causal}(n,\rho)
 \ge \frac{\Delta_N(\rho)}{2\sqrt2}
       \exp[-C n\alpha_N^2 A^{2N}\delta^{2N-11}/2]
 \ge c_3 e^{-C_B N\log(N+1)}
       \exp[-C n\alpha_N^2 A^{2N}\delta^{2N-11}/2].
\]
It holds for each N in the stated uniform range if this entire ledger is independently accepted. The presence of α_N in the likelihood bound does not justify canceling its cost in the target gap. We do **not** select N as a function of n,δ, optimize the display, claim any improved joint minimax order, or infer a new uniform consistency boundary beyond the fixed-order lower. Such consequences remain separate decisions after independent review. A leading-constant/sharp amplitude result is not supplied.

**Audit target and dependencies.** Actual exact clipped Mellin syzygy and positivity formula for arbitrary fixed polynomial B from the dual-audited equality proof; preceding fixed-order Mellin truncation and count proof for the same band/prior; new uniform product-factor estimates (2)–(5), normalized C∞ spatial bump construction with finite high derivative requirement, uniform full log pairing and strip retention, explicit α_N and actual likelihood bounds. The pending sharper fractional-transpose endpoint formula is intentionally unnecessary here. All constants are allowed to depend on fixed geometric/spectral/spatial margins and known targets; none need depend on N,δ. No outside-band photons, changing source/optical calibration law beyond supplied ratio, adaptive order, regularity-uniform higher prior, numerical execution or instrument claim.
