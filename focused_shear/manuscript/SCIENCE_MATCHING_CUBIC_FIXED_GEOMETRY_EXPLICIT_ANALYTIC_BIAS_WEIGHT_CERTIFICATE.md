**Archive status 2026-12-24: independent mathematical and physical-scope reviews PASS within the stated model.** Original historical candidate language below is retained with this updated review status. No physical validation, priority certification, or execution follows.

# Fully specified analytic finite-degree bias bound for the fixed calibrated cubic fixture

**Reproducibility corollary of the reviewed direct raw moment score, not a new optical theorem or estimated practical performance.** Fix the accepted hard-annulus instance ρ=1/2, s∈[1,3] uniform dq=ds/2, normalized unit admitted gain, zero displacement, centered unit native square Q=[−1/2,1/2]², τ=s³/10 and calibrated h=s³/54. Its known actual score on true T/O/M is Z=(27/5) I_T; the safe second-moment reserve V=27/5 follows from E[Z|p]=J_τ(p)≤1. True iid uniform poses on D=p_0+[-b,b]², known b>0, and known common positive spatial support radius R_s>0 supply the only further geometric parameters. These b,p_0,R_s were left as supplied fixed prior/design bounds in the accepted proof, not measured numeric values in the archived fixture. We give an explicit sufficient symbolic bound for any specified b,p_0,R_s,J and auxiliary interpolation degrees; nothing is numerically evaluated here.

This specializes the actual matching cubic theorem `optics_annular_calibrated_matching_cubic_HIT_tag_uniform_subpower_and_approx_row_20261223.md` and the explicit direct-score construction `optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md`, with the fixed central intervals of their reviewed raw flat-top argument. The latest confidence ledger `SCIENCE_MATCHING_CUBIC_LOG_ACTUAL_DIRECT_TAG_CONFIDENCE_CERTIFICATE.md` defines the joint dimensionless raw-moment matrix A_J, case-specific residual over true source points, and finite-confidence radius. This note supplies an explicit conservative upper for that residual and its row norm in this fixed optical fixture, with no hidden unspecified continuation constants.

## 1. Exact constants for the actual pose projection and local analytic tube

Use Fourier transform ∫e^(−ik·p) f(p)dp and inverse (2π)^(−2). For any fixed color s and source point x with |x|≤R_s, let f(y)=K_s(p_0+y−x) be its true point native-square capture field in fitting-square coordinates. The same bounds hold for any normalized positive mixture. Then

f_hat(k)=e^(ik·(p_0−x)) W_Q(k) H_ρ(s|k|),    W_Q(k)=sinc(k_1/2)sinc(k_2/2).

It has real Fourier support |k|≤1 and |f_hat|≤1, so the Fourier inversion L¹ constant is C_0=1/(4π). Let integer J≥1, proof-ball radius R_v>0, d_J=(J+1)(J+2)/2, and

    B_basis=(2J+1)√d_J (1+2R_v/b)^J,
    E_proj=C_0 [R_v^(J+1)+B_basis(√2 b)^(J+1)]/(J+1)!.

Indeed the total-degree spatial Taylor remainder is at most C_0 R^(J+1)/(J+1)! on real radius R using the integral remainder of exp(i k·y). On the actual fitting square use R=√2 b. Probability-orthonormal Legendre projection Π_J reproduces that Taylor polynomial and contracts L², so the coefficient norm of its residual projection is ≤the fitting-square Taylor error. The real ordinary Legendre recurrence gives |P_i(u)|≤(1+2|u|)^i. Thus on the proof ball the tensor total-degree basis Euclidean norm is bounded by B_basis (each basis normalization ≤2J+1, count d_J). Hence ||Π_J f−f||_∞ on that ball ≤E_proj exactly as defined. R_v is only mathematical extrapolation, not an acquired pose.

Take the accepted signed intervals ±[a,2a] on axes and unit diagonal with a=1/1000, r_*=a/8. For real k in such an interval and any real unit u, consider complex z=k+ζu, |ζ|≤r_*. Then |z·z−|k|²|/|k|²≤2/8+1/64=17/64<1, so the local analytic square root matching real |k| exists. Its magnitude is ≤|k|+r_*≤17a/8. Both clear arguments have modulus ≤6(17a/8)<1/4 in this fixed ρ=1/2, s≤3 fixture; the mixed term is the known constant ρ² throughout the actual nearby real neighborhood (first edge ≥1/12). The analytic clear primitive P(z)=1−(4/π)∫_0^z sqrt(1−u²)du has |P|≤2 on |z|≤1/4 by its straight-segment bound. Hence the normalized local annular transfer has modulus ≤(2+(1/4)·2+2·1/4)/(3/4)=4. The square factor as its compact aperture integral has |W_Q(z)|≤exp(r_*/√2), and the shift/source factor has modulus ≤exp[r_*(|p_0|+R_s)]. Thus a Cauchy bound on every such directional complex disk is the explicit

                 M_loc=4 exp[r_*(|p_0|+R_s+1/√2)].

The local functions agree with the actual physical Fourier field on these guarded real intervals; there is no analytic continuation through a physical edge in this step.

## 2. Exact flat-top constants and guarded real-node bias

Choose fixed window constants A_w=1/4, b_w=1/8, so √2(A_w+b_w)<1. For integer m≥1 set M=m+3. Let u_M=1_{[-A_w,A_w]} convolved with M normalized boxes on [-b_w/M,b_w/M], and w_M,Rv(y)=u_M(y_1/R_v)u_M(y_2/R_v). The window is in [0,1], supported in the proof ball, and exactly one near zero. Its unscaled one-axis Fourier product is 2A_w sinc(A_w ξ) sinc(b_wξ/M)^M. For j=0 or j=m,

 ∫|ξ|^j|u_hat_M(ξ)|dξ
 ≤4A_w (M/b_w)^(j+1)[1/(j+1)+1/(M−j−1)]
 ≤6A_w (M/b_w)^(j+1).

The first inequality splits at M/b_w using the sinc envelope; the second uses M=m+3. For K=(2π)^−2 w_hat_M,Rv, scaling and |q|^m≤2^(m−1)(|q_1|^m+|q_2|^m) give the explicit absolute moment bound

             T_m= [36 A_w²/(2π)²](M/b_w)² [2M/(b_w R_v)]^m,
             ∫ |q|^m |K(q)| dq ≤ T_m.

The normalized signed kernel has integral one and lower moments of orders 1,…,m−1 zero by flatness at spatial zero and existence of those absolute moments. For fixed guarded real k and the directional Taylor polynomial of f_hat(k−q) through total degree m−1, the Cauchy bound M_loc radius r_* gives coefficients ≤M_loc r_*^(−j) along any real unit q direction. If |q|≤r_*/2, the local remainder is ≤2M_loc(|q|/r_*)^m. If |q|≥r_*/2, the actual global real |f_hat|≤1 and the sum of polynomial terms bounded by 2M_loc(2|q|/r_*)^m give a global remainder ≤(2M_loc+1)(2|q|/r_*)^m. This latter bound also holds in the small-q region. Moment cancellation under convolution gives

     |(f w_M,Rv)_hat(k)−f_hat(k)| ≤ E_win
      :=(2M_loc+1)(2/r_*)^m T_m.

Replacing f by its population pose Legendre polynomial in the windowed integral adds at most πR_v² E_proj since window≤1. The known real Fourier node linear weights are

     V_α(k)=∫ w_M,Rv(y) ψ_α(y)e^(−ik·y)dy,
     ||V(k)||₂ ≤ πR_v² B_basis.

They use only the known window and Legendre polynomials, no optical data. They are explicit products of sinc derivatives and polynomial coefficients if desired, as in the accepted adjoint proof. On the guarded nodes the known aperture reserve is W_min=(1−a²/6)²>0 by |k_i/2|≤a and sinc≥1−a²/6. Divide those node weights by W_Q and remove e^(ik·p_0) at real nodes. The resulting unscaled pre-square signed node estimates have deterministic uniform absolute bias and coefficient norm bounds

     E_node=(πR_v² E_proj+E_win)/W_min,
     A_node=πR_v² B_basis/W_min.

These are valid for all admitted point s,x and positive normalized mixtures. They may be grossly conservative for small degrees.

## 3. Fixed signed-germ derivative error, coefficient norm and final five-row certificate

The true normalized unscaled signed analytic germs in common t are

 F^±(t)=∫ qτ [P(±ts)+ρ²P(±ts/ρ)−2ρ²]/(1−ρ²) Φ_s(t)ds,

where the same source Φ_s(t) occurs in both. For the fixed signed real intervals centered at ±3a/2, the radius-7a contours have |t|≤17a/2<1/12. Their clear arguments have modulus ≤51a<1/4, and the fixed annular quotient bound 4 above applies. Thus M_g=4 exp[(17a/2)R_s] bounds each true germ there. The known real shift phase has already been removed at node construction. For interpolation degree j≥1 take j+1 equally spaced nodes on each signed interval [a,2a] or its mirror and the ordinary complex Lagrange polynomial of the pre-square node linear functionals. On the radius-2a disk about each center (containing |t|≤a/2), the reviewed absolute basis sum bound is (5e)^j, and the contour remainder bound is (7/5) M_g (5/13)^(j+1), from node/contour distance ≥13a/2 versus numerator ≤5a/2. Define

 E_g=(5e)^j E_node+(7/5)M_g(5/13)^(j+1),
 A_g=(5e)^j A_node.

The two signed interpolant errors are each bounded by E_g, and their coefficient vectors by A_g, on the common central disk. Signed arithmetic average gives the same bounds for the normalized source characteristic G(t), because P(z)+P(−z)=2 and the common normalized annular subtraction is exactly canceled. Fixed Cauchy derivative radius a/2 and Fourier convention give first and second moment scores via multipliers i and −1. Thus in units of X/R_s the directional raw first and second error bounds and row norm bounds respectively are

 B_1=(2/a) E_g/R_s,     B_2=2(2/a)² E_g/R_s²,
 A_1=(2/a) A_g/R_s,     A_2=2(2/a)² A_g/R_s².

The Cauchy norm statement integrates the known analytic coefficient vector before taking its derivative and real part; no differentiation of noisy measured Fourier ordinates. Two axes first moments and axes plus unit-diagonal second moments yield dimensionless raw second off-diagonal as diagonal-ray second minus half the two axial seconds. With symmetric vectorization scaling off-diagonal by √2, its scalar error and row norm are bounded by 2√2 B_2 and 2√2 A_2 respectively. Therefore for the five-row real matrix A_J and its point-source residual r_J(s,x) from the previous finite-confidence note we have explicit

 **B_J^cert=√(2B_1²+10B_2²) ≥ sup_{s,|x|≤R_s} ||r_J(s,x)||₂,**
 **mathcal A_J^cert=√(2A_1²+10A_2²) ≥ ||A_J||_F.**

The displayed expressions are finite analytic inequalities for any chosen J,m,j,R_v. They are a directly specified conservative certificate, not an assertion that those values are small. A tighter rigorous forward residual integral as in the earlier note could reduce conservatism without changing the estimator.

## 4. What is and is not presently reproducible

Parameter selection from the accepted proof can be made explicit in the small-radius regime, e.g. R_v=J/(64e), m=floor(b_w r_* R_v/16) once this is large enough, and choose j sufficiently slowly growing to keep both (5e)^j E_node and (5/13)^j small. The finite expressions above permit a deterministic check for any declared integer choices; no unspecified favorable bias or shot constants are needed. In the asymptotic regime this choice makes the factorial pose projection term exponentially small and the flat-top factor 4M/(b_w R_v r_*) eventually <1/2. It may require extraordinarily large J before even m≥1. We do not pick a favorable numerical degree, support radius or fitting field from thin air.

With supplied known b,p_0,R_s and the chosen degrees, the prior finite-confidence statement gives the explicit conservative physical covariance radius at confidence 1−δ:

 √5 R_s² [B_J^cert+mathcal A_J^cert sqrt((27/5)/(nδ))].

A numerical practical certificate would require those actual declared geometric bounds, degree selection, (optionally) tighter evaluated weight or residual certification, and an independently verified target tolerance; no such evaluation, hardware claim or practical dose is in the accepted proof. This is exactly the reviewed degree-J direct moment-score construction with constants filled in for one previously audited optical fixture. The bound is intentionally transparent even if pessimistic. It neither estimates any real-apparatus calibration mismatch nor changes the known actual same-incidence categorical experiment. No numerical computation, source-code run, simulation or repository edit.
