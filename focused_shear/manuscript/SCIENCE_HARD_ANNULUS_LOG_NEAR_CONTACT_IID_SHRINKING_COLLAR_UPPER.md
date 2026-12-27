# Recovery-side near-log-cross-contact: actual iid sufficient count condition from a shrinking cross collar

**Archival status:** mathematical and physical-scope independent PASS; retain stated model, source prior, fixed-order or mask-family boundaries. No numerical execution or practical device claim.

**New analytic candidate pending independent math/physical review.** This quantifies the earlier general moving-clear-edge, fixed-cross-collar log reconstruction as the known obstruction ratio approaches log contact from the strictly identifiable side. It deliberately retains the safe absolute raw Fourier and physical clear-lip error, rather than importing a subpower guarded estimate on a collar which may contain moving clear edges. No optimality, numerical dose, hardware or varying-bandwidth claim. The audited fixed-pair necessary condition is much weaker.

## 1. Fixed band, known ratio sequence, raw incidence, target

Fix reciprocal cutoff bracket 0<L<U<∞, known q(ds)=ds/(U−L), unit efficiency at the stipulated normalized admitted plane, zero chromatic shift, and fixed registered square Q=[−1/2,1/2]^2. Take the known normalized hard annulus with
\[
 H_\rho(y)=\{H_c(y)+\rho^2H_c(y/\rho)-2C_\rho(y)\}/(1-\rho^2).
\]
Here H_c is the clipped normalized clear Airy OTF, and C_ρ is the mixed disk overlap divided by outer pupil area. Its partial branch is for l<y<u where l=(1−ρ)/2,u=(1+ρ)/2, with saturation ρ² below and zero above that branch. Fix the log cross-contact ratio ρ_*=(U−L)/(U+L). Restrict the supplied known ratios to a fixed compact one-sided neighborhood ρ∈(ρ_*,ρ_*+η_0]⊂(0,1), with η_0 small enough for the fixed geometric bounds below. The physical real cross collar I_ρ=(l/L,u/U) has width and center
\[
 d=u/U-l/L=\frac{L+U}{2LU}(\rho-\rho_*)>0,\qquad
 x_d=\tfrac12(l/L+u/U).
\]
Let x_*=l(ρ_*)/L=u(ρ_*)/U>0. Thus x_d→x_*>0 and d→0; the gap d is *cross-only*, not the separate inner/outer clear cutoff gap.

The unknown sky probability laws conditional on s have one fixed compact spatial support (radius R) and arbitrary measurable color dependence. The desired fixed target is a positive normalized log-affine τ(s)=a_0+a_1 log(s/L), a_1≠0, ∫τ q=1. Equivalently recover its log row and the always-identified unweighted row. The selected central covariance has a fixed positive eigenvalue reserve; physical reduced shear additionally requires the stipulated selected intrinsic aggregate isotropy and inverse-stretch support slack. Otherwise it is the normalized observed pre-optical tensor functional. All source/prior, spectrum, target and calibration conventions remain fixed as ρ varies. No label, source/reference arm or known latent color is supplied.

At each actual true incident, record the real registered pose and untagged physical square HIT or true MISS. Use n independent fresh incidents at iid uniform poses in the same fixed bounded nonempty 2D fitting square D. The supplied ratio is known, not estimated. Entrance pupil area varies with known ρ; the declared normalized admitted incidence count is held, not upstream throughput/exposure equivalence.

**Claim (sufficient only).** There are constants c,C,B_0 fixed independently of small positive d such that two admitted actual raw HIT fields differing at most δ on D, with B=log(1/δ)≥B_0, J=floor[B/(4 log B)], have
\[
 \|\Delta\Sigma_\tau\|+\|\Delta g_\tau\|
 \le C\exp[-c d\log J]. \tag{1}
\]
All constants may depend on L,U, fixed compact ρ neighborhood, support/tensor reserve, square and fitting/pose geometry. Actual fixed-iid admitted-fit estimation consequently satisfies worst-class RMSE
\[
 \boxed{\displaystyle
 \mathcal R^*_{\rm iid}(n,d)\le
 C\exp[-c d\log\log n]+D_g/n }
 \tag{2}
\]
for all sufficiently large n, uniformly over these supplied known d>0. Thus d_n loglog n→∞, equivalently (ρ_n−ρ_*) loglog n→∞, is sufficient for this estimator's upper bound to vanish. This is conservative and does not approach the audited fixed-pair necessary n d_n²→∞. Formula (1) has no recovery content at d=0; the held positive equality alias has nonzero target gap there.

## 2. Uniform raw inputs even with moving clear edges

Write Y for actual raw square HIT field; negative Fourier sign, inverse (2π)^−2:
\[
 \widehat Y(k)=W(k) F(k),\quad
 F(k)=\int H_\rho(s|k|)\widehat\mu_s(k)q(ds),\quad W=\widehat{1_Q}.
\]
Its global frequency support is |k|≤1/L, |\widehat Y|≤|Q|=1. In particular every raw-field difference obeys the same uniform derivative bounds in real poses as the previously audited near-contact reader proof. At sup_D pair error δ, real ray interpolation at J+1 nodes within the fixed inscribed fitting ball about p_0 gives
\[
 \sup_{|p-p_0|≤R_{sp}}|\Delta Y(p)|≤C e^{-cJ},
 \qquad R_{sp}=JL/(4e).
\]
Indeed the nodal amplification is [e(R_sp+r_0)/r_0]^J and the derivative remainder C[e(R_sp+r_0)/(L(J+1))]^(J+1), from compact frequency support. All constants are independent of d here.

The actual normalized annular PSF has a uniform spatial envelope C(1+|x|)^−3 over this compact supplied ρ bracket and positive cutoff range s∈[L,U]: its radial amplitude is a difference of the two disk Airy amplitudes, with J_1(z)/z=O(z^−3/2) at large real z, their scales uniformly bounded and nonzero, and normalization 1−ρ² bounded away zero. Compact source support and fixed square preserve the bound for Y(p), with a larger constant. Thus its absolute mass tail outside the above real ball is O(1/R_sp). Apply inside-ball interpolation and the absolute tails of both fields. Without any local Fourier differentiability assumption this gives
\[
 \sup_{k\in\mathbb R^2}|\widehat{\Delta Y}(k)|≤C/J.\tag{3}
\]
This raw comparison holds at moving clear edge frequencies as well. In particular it avoids the invalid step of supposing the actual clipped broadband Fourier field is analytic with uniform tube on a shrinking cross collar merely because every cross term is partial there.

Choose three fixed moment rays v_j, a rotation of e_1,e_2,(e_1+e_2)/√2, such that none has W(x_* v_j)=0. Such a rotation exists: sinc zero lines at fixed nonzero radius x_* meet the circle in finitely many directions (only finitely many nonzero multiples of 2π are in its coordinate range); exclude their finite angle shifts for the three rays. Rotate all three so the usual vector/tensor polarization remains valid. The known square factor then has a uniform nonzero floor for each ray at t near x_*. Decrease the one-sided ratio neighborhood if needed so all shrinking cross collars lie inside these fixed real frequency neighborhoods. This prevents an additional hidden aperture-zero conditioning factor even if a canonical axis/diagonal happened to meet a sinc zero at contact.

On the same three rays take a fixed very small b>0 with ±[b,2b] strictly below every optical edge uniformly over the compact ratio/spectrum range. The known radial root is analytic on a fixed complex frequency tube at these *nonzero real* central frequencies, clear primitives active and mixed cross saturated, square factor nonzero. Compact tube + tensor flat-top cancellation in the independently reviewed reader proof gives C e^(−cJ) Fourier error on just these fixed central intervals. The used flat-top kernel has unit mass, zero signed moments through its chosen order and absolute mth moment ≤C(m+3)^2(C' (m+3)/R_sp)^m; fixed guarded analytic Taylor remainder and m small proportional to R_sp give exponential error (as does the compact-window integral bound from the ball). No extension of this step to moving clear edges is used.

## 3. Uniform raw physical cross-row error O(log J/J)

Fix one chosen ray v and signed coordinate t. Let Φ_s(t)=∫exp(−it v·x)μ_s(dx), G_0(t)=∫Φ_s(t)q(ds), and h_c the clear central analytic primitive with h_c(z)+h_c(−z)=2. In scale \widetilde F=(1−ρ²)F, the signed central primitives are
\[
 \widetilde F^\pm(t)
  =\int[h_c(\pm ts)+\rho^2h_c(\pm ts/\rho)-2\rho^2]\Phi_s(t)q(ds).
\]
Their average gives G_0(t) after division by 1−ρ², and the all-active clear sum germ
\[
 \mathcal U(t)=\widetilde F^+(t)+2\rho^2G_0(t)
     =\int[h_c(ts)+\rho^2h_c(ts/\rho)]\Phi_s(t)q(ds).
\]
Fixed signed real-segment interpolation (length b, midpoint ±3b/2, outer radius 7b, output radius 2b, chosen strictly inside the central analytic disk) gives C e^(−cJ) differences on |t|≤b/2 for both G_0 and U. The known segment error bound ε(5e)^j+(7/5)M(5/13)^(j+1) yields a fixed power of ε. Constants uniform because the central guarded radius and known denominators are fixed.

For the all-active clear-sum analytic continuation to upper/lower half-planes, use the known clear branch from its central germ. On bounded half-plane regions up to their finite real lips, clear primitives and their first derivatives h_c'(z)=−(4/π)√(1−z²) remain bounded; source transform and derivative are uniformly bounded there by compact support. At a real positive t the arithmetic average of the two clear primitive lips equals the actual clipped H_c, including inactive regions whose lips are opposite imaginary. The source factor Φ_s(t) is the same on both lips; conjugating an unknown source is not permitted. Hence the physical summed-clear part is
\[
 D_{clr}(t)=Y_o(t)+\rho^2Y_i(t)
       =\tfrac12(\mathcal U^{up}(t+i0)+\mathcal U^{down}(t-i0)),
\]
and the actual cross component is isolated as
\[
 Y_c(t)=(D_{clr}(t)-\widetilde F(t))/2
          =\int C_\rho(ts)\Phi_s(t)q(ds). \tag{4}
\]
These components are mathematical identities of one observed raw law, not separately measured records.

For all x in one fixed compact positive-real interval around x_* (including every shrinking cross collar), start on the small central disk at fixed height y_0>0 and follow a horizontal chain to x+iy_0. Fixed small radius y_0/4, steps ≤y_0/4, middle y_0/2 and outer 7y_0/8 give fixed positive three-circle powers; bounded chain length gives C e^(−c_1 J) in the small disk about every x+iy_0, and similarly reflected downward. Using the tangent open disk centered x+iy_0 of radius y_0 gives exponent at least h/(y_0 log 4) to the point x+ih for 0<h<y_0/2. Thus upper/lower analytic differences are bounded there by M exp(−c_2 hJ). Their vertical derivatives have common bounds, including near actual clear cutoffs, so descent to the physical lips adds at most C h. Set h=2 log J/(c_2 J) for large J. This yields uniformly in x on the fixed interval
\[
 |\Delta D_{clr}(x)|≤C\log J/J.
\]
Equation (3) and the fixed aperture floor in §2 give the same order for the isolated actual cross difference,
\[
 \sup_{t\in I_\rho}|\Delta Y_c(t)|≤\epsilon_J=C\log J/J .
\tag{5}
\]
This is the exact safe moving-clear-edge input of the fixed-collar log proof, now uniform over the shrinking I_ρ. Equation (5) does not obtain the subpower C e^(−cJ) on these real frequencies. The vertical height h used to estimate the clear lips is not the cross collar gap and does not need to fit inside it; the clear half-plane primitive is analytic off the real cuts regardless of d. There is no extrapolation of the physical partial-cross branch at this stage.

## 4. Small real cross collar to fixed upper-half-plane disk: a linear-gap exponent

Now use the genuine local *partial cross* analytic branch. For every real t∈I_ρ and admitted s, l<ts<u. The normalized derivative is C_ρ'(y)=−4√((u²−y²)(y²−l²))/(π y). Its branch points in signed t for fixed s are ±l/s,±u/s, with all lower positive ones ≤l/L=x_d−d/2, all upper positive ones ≥u/U=x_d+d/2. Thus the disk
\[
 \mathcal K_d=\{|t-x_d|<d/2\}
\]
contains none of these branch points and excludes zero, for sufficiently small fixed neighborhood. For each color continue the derivative matching the positive real partial interval on that disk and integrate from the real center; this gives the analytic C_ρ(ts) primitive there. Along straight paths its derivative with respect to t is uniformly bounded because t is bounded away from zero, s and ρ fixed compact, square root modulus bounded. The real initial primitive is bounded by physical overlap. With compact Φ_s this supplies one uniform holomorphic bound M for the integrated Y_c local lift, independent of d. Branch agreement with the upper-right continuation from the real partial branch is exact.

Take the centered real segment of length λ_d=d/64. Its radius-7λ_d disk is inside the branchpoint-free disk and its radius-2λ_d disk has the reviewed segment interpolation estimate
\[
 \sup_{|t-x_d|≤d/32}|\Delta Y_{c,loc}(t)|≤C\epsilon_J^\alpha
\tag{6}
\]
for fixed α>0, using the same scale-invariant ε(5e)^j+(7/5)M(5/13)^(j+1). All constants here independent of d, even though the physical interval shrinks. Put h_d=d/64 so the disk of radius h_d/4 centered x_d+ih_d lies inside the disk in (6).

The upper-right analytic continuation of the partial cross primitive into the upper half-plane is well-defined throughout a fixed disk tangent to the real line at x_d. Pick a fixed H>0 less than x_*/8, and decrease the ratio neighborhood to have x_d≥x_*/2, h_d<H/2. The disk
\[
 \mathcal D_d=\{|t-(x_d+iH)|<H\}
\]
lies wholly in the upper half-plane, its real parts bounded away from 0, and all branch points are on its excluded real boundary. For each color the branch matching the partial real interval at x_d extends into this simply connected upper-right region. One uniform bound on its values follows by integrating the derivative along the finite straight paths from x_d into the tangent disk; all those paths (except their real partial start) are in the upper right, the denominator |t| has a fixed floor, and scaled endpoints stay in fixed bounded sets. There is no uniform derivative singularity at positive edge points (the derivative is a square root, not its reciprocal). Thus integrated branch and its two-world difference have bound M_1 uniformly on this whole open tangent disk. Its continuation agrees with (6) on the small disk about x_d+ih_d.

Normalize ξ=(t−x_d−iH)/H. The small available disk is centered at a_d=−i(1−h_d/H) with radius h_d/(4H). Apply the disk automorphism
\[
 \zeta=(\xi-a_d)/(1-\overline a_d\xi),\qquad
 \xi=(a_d+\zeta)/(1+\overline a_d\zeta).
\]
For |ζ|≤1/32 the inverse satisfies
\[
 |\xi-a_d|\le(1-|a_d|^2)|\zeta|/(1-|\zeta|)
 \le(2h_d/H)/31<h_d/(4H).
\]
So (6) supplies error ≤C ε_J^α on this fixed ζ-disk, while M_1 is a uniform outer disk bound. For any |ξ|≤1/4 (the fixed-height output disk), the exact automorphism identity gives
\[
 1-|\zeta|^2=\frac{(1-|a_d|^2)(1-|\xi|^2)}
                   {|1-\overline a_d\xi|^2}
 \ge \frac35\frac{h_d}H,\qquad
 1-|\zeta|\ge\frac3{10}\frac{h_d}H.
\]
Consequently three-circle applied from radius 1/32 towards the open unit disk gives power at least c h_d/H, also valid with larger available power if the point is already within radius 1/32. Choose large J so C ε_J^α/M_1<1, then use the fixed uniform bound when the product exponent is small. Combining with (6) yields
\[
 \sup_{|t-(x_d+iH)|≤H/4}|\Delta Y_{c,cont}(t)|
 \le M_1(C\epsilon_J^\alpha/M_1)^{c h_d/H}
 \le C'\exp[-c' d\log J].
\tag{7}
\]
Here log(1/ε_J)=log J−loglog J−log C≥c'' log J eventually. This linear-gap power is from analytic propagation **from the shrinking collar into the fixed upper half-plane**. It requires no measurements at complex t. In particular we do not claim a stronger propagation exponent or an actual-law lower bounding that exponent.

## 5. Fixed continuation, remove known log singularity, extract target rows

For this small compact ratio neighborhood both l and u are bounded away from zero and the minimum l/U stays positive. Fix a very small t_b>0 less than l_min/(8U) and less than b/16, and fix a positive height for a horizontal path to t_b+iH. Continue the partial cross upper branch from the disk around x_d+iH along the fixed-height upper-right horizontal segment to t_b+iH, then vertically to t_b. The branch is the same common upper-right branch matching the partial real interval. Along the horizontal path the distance to all real branch points is fixed positive; along the descending small-real path t_b is uniformly to the left of every positive lower branch point. The path's real part is at least t_b>0, so the derivative/primitive and source compact bounds are uniform independent of d. All required coverings can use a finite bounded number of overlapping disks with fixed lower radii and fixed three-circle powers. Their final disk about t_b also admits a local analytic extension matching the upper branch down to the real line below all lower edges. This is not the physical saturated cross kernel there. The smallness (7) transfers with fixed positive power and becomes C exp(−c d log J) on a fixed small disk around t_b.

On this common branch near zero the normalized derivative residue and analytic expansion are as in the held exact log proof:
\[
 C_{\rho,cont}(y)=c_\rho\log y+c_{0,\rho}+c_{2,\rho}y^2+O(y^4),\quad
 |c_\rho|=4ul/\pi,quad c_{2,\rho}=-\frac{c_\rho}4(u^{-2}+l^{-2}).
\]
The branch is chosen consistently, fixed by the partial real overlap and continuation through the upper quadrant. Both c_ρ and its reciprocal have uniform magnitude bounds on the compact ratio range. The known c_{0,ρ} also has a uniform finite bound: fix a common small y_0 below l_min/4, evaluate the actual chosen analytic primitive by a bounded derivative path from the real partial midpoint y=1/2 through the upper-right region to y_0, and subtract the known log and convergent even analytic terms. Since all path denominators are uniformly away zero, its value and the remainder are bounded. The near-zero power series after subtracting the residue log has uniform analytic bounds on any fixed smaller disk |y|<l_min. This follows directly by expanding (1−y²/u²)^(1/2)(1−y²/l²)^(1/2); coefficients are uniformly bounded on strict smaller radii. The source transform follows its fixed compact bound.

Consequently the corrected log field
\[
 K_{log}(t)=
 \frac{Y_{c,cont}(t)-(c_\rho\log(tL)+c_{0,\rho})G_0(t)}{c_\rho}
 -\frac{c_{2,\rho}}{c_\rho}t^2G_2(0),
 \qquad G_2(t)=\int s^2\Phi_s(t)q(ds),
\]
extends holomorphically through zero in a fixed smaller disk (|ts|<l_min). Its equality of Taylor jets through order 2 follows from
\[
 K_{log}(t)=\int\log(s/L)\Phi_s(t)q(ds)
 + (c_{2,\rho}/c_\rho)t^2\{G_2(t)-G_2(0)\}+O(t^4).
\]
The known G_2(0) is fixed by calibrated spectral law and unit conditional mass; the correction term is O(t³). The choices of t_b and its segment place a fixed small positive segment inside both its continued cross disk and the original fixed G_0 central disk. The known log(tL) is bounded there (we do not treat the uncorrected logarithm as holomorphic at zero). Thus on this segment ΔK_log has error at most C(exp[−c d log J]+e^(−c'J)), with uniformly bounded holomorphic extension near zero. Since d is bounded, the second term can be absorbed. A fixed segment-to-disk interpolation and fixed covering chain inside the corrected holomorphic neighborhood reach a fixed disk about zero, retaining a fixed positive power of the error. Cauchy for orders 1 and 2 gives the directional first and raw second log moments with error C exp(−c d log J). Direct G_0 central row moments have at least as good error. Fixed three rotated moment rays recover the vector and symmetric tensor by polarization. τ affine in log and known mass one combines these rows; then center once and use spatial support and the positive selected covariance reserve for the Lipschitz normalized tensor map. This proves (1).

## 6. Actual count conversion and comparison boundary

The observed per-incidence score is the actual Bernoulli 1{HIT}, zero on true MISS. Split the fixed square D into m_n² bins with m_n asymptotic to (n/log n)^(1/4); lower occupancy by Chernoff and conditional independent bounded marks at iid poses by Hoeffding, with the uniform raw spatial Lipschitz binning bias, give sup mean error ≤r_n=C(log n/n)^(1/4) except probability ≤n^−2. Constants uniform in the supplied compact ratio range. Fix a measurable admitted approximately best fit at the *same known ρ* for each finite binned true-incident/HIT counts, with sup-fit excess ≤r_n. The true admitted field is a competitor. The pair of actual admitted raw fields (truth,fit) differs ≤3r_n on the good event; it is not a record of extrapolated Fourier or complex frequencies. Use (1) and bounded target outputs. Then B_n=log(1/(3r_n)), J_n=floor[B_n/(4 log B_n)] satisfy log J_n≥c loglog n, for sufficiently large n uniformly in d. Failure contributes at most D_g/n in RMSE. This proves (2).

For the same fixed q,L,U,target and unchanged broad class containing the dual-audited actual equality pair, the separately accepted fixed-pair near-cross actual causal H/M lower implies uniform consistency requires n d_n²→∞. That bound uses actual raw pair differences O(d), genuine H/M floors and adaptive chain KL, and remains a necessary condition only. The present sufficient d_n loglog n→∞ is far stronger; no matching or minimax-optimal gap exponent is established. At exact touching no untagged consistency in the broad prior supplied by that positive alias is possible. The calibrated one added actual matching log label is independently known to have no cross collar penalty in this normalized admitted-plane model, but this upper alone does not quantify an optimal gain or lead to a general cost recommendation.

**Audit dependencies and limitations.** Fixed central guarded flat-top and signed interpolation: optics_airy_annular_near_contact_actual_iid_strongest_upper_self_contained_reader_proof_20261223.md. Fixed-collar actual log upper with moving clear edges and exact logarithmic branch: optics_annular_fixed_cross_collar_log_target_actual_iid_and_adaptive_subpower_lower_20261223.md and the held exact cross-only recovery. Near-cross necessary count condition: optics_hard_annulus_log_near_cross_contact_fixed_equality_pair_actual_count_necessary_gap_dose_20261223.md, dual PASS. New components requiring review are uniform raw and clear-lip bounds through small positive cross width including rotated aperture guards; branchpoint-free shrinking disk and tangent automorphism powers from small collar into fixed interior; fixed log-singularity subtraction/constant reserve across known ratios; and actual iid fitting conversion. No arbitrary bandwidth/phase, physical detector, unknown calibration, entrance-flux equalization, equality-endpoint recovery or optical computation.
