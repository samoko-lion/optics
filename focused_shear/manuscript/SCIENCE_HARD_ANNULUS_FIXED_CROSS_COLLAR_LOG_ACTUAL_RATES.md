> Independent mathematical static PASS, physical scope follow-up requested. Fixed strict cross collar only; no gap/equality rate, no optical run.

# Fixed strict cross-only collar: actual finite-count log-row upper with moving clear edges, and a sharper guarded subcase

**New analytic candidate for independent audit.** No optical/numerical execution. The exact cross-only logarithmic recovery is held; the new task is honest finite-count stability of that proof. The complete cross collar does not in general exclude moving inner/outer clear cutoffs, so the raw guarded flat-top estimate cannot simply be used there. We distinguish a general inverse-log-power upper and an explicitly narrower fixed-edge-free subcollar with subpower upper. Neither is a claim of optimal count or joint closing-collar asymptotics.

## 1. Fixed known calibrated model, target and count

Keep a hard annulus of fixed strictly interior known obstruction ratio 0<ρ<1, the normalized true admitted plane at unit throughput, zero chromatic displacement and registered square Q=[−1/2,1/2]². The known spectral law is uniform q(ds)=ds/(U−L) on a fixed compact bracket 0<L<U<∞, s the reciprocal outer OTF cutoff. Its normalized physical transfer is
\[
H_\rho(y)=\frac{H_c(y)+\rho^2H_c(y/\rho)-2C_\rho(y)}{1-\rho^2}.
\]
Here H_c is the normalized clear Airy overlap, zero beyond unit cutoff. Define l=(1−ρ)/2>0 and u=(1+ρ)/2. The mixed normalized disk overlap is C_ρ(y)=ρ² for 0≤y≤l, C_ρ(y)=0 for y≥u, with the partial-overlap branch between. Require **the sole fixed strict cross collar**
\[
 I=(l/L,u/U)\ne\varnothing. \tag{1}
\]
No assumption of separated inner and outer clear supports is made. This is a fixed positive width, not an estimate uniform as that width closes, not equality at contact, and not an arbitrary or unknown gain or pupil.

Unknown color conditional sky-source probabilities μ_s vary measurably inside one fixed compact spatial support in a radius R ball. The log-weighted true moments are first and raw second rows ∫log(s/L) m_s dq and ∫log(s/L) T_s dq. A particular normalized nonnegative target is
\[
 \tau_{\log}(s)=\frac{\log(s/L)}{M_{\log}},\qquad
 M_{\log}=\int\log(s/L)q(ds)>0 .
\]
Assume fixed positive minimum eigenvalue reserve for its central covariance. Estimate this normalized covariance and, if desired, its usual reduced tensor-shear functional g=(Σ11−Σ22,2Σ12)/(trΣ+2√detΣ). The interpretation as true common shear requires selected intrinsic aggregate isotropy and inverse-stretch support slack in each admitted world. There is no per-color isotropy premise.

Use the same actual raw optical count experiment: independent true incidents, recorded iid uniform real poses in a fixed bounded nonempty two-dimensional fitting square D, one observed untagged HIT or true MISS at each incidence. The known optical state is supplied. No extra reference, detected-only renormalization, ideal Fourier ordinate, or separately observed C_ρ component is assumed. For a lower allow all common fresh predictable poses in one fixed compact region containing D; the broad lower subprior includes a smooth centered radial baseline with positive density on a smaller disk, strict support/tensor/pullback reserve and small smooth spatial spin perturbations there with arbitrary bounded spectral coefficients.

The claims under these fixed hypotheses are:

* For every fixed strict collar (1), some constants C,c>0 and θ>0 (all allowed to depend on the whole fixed geometry and source prior) give sufficient actual iid worst-class RMSE
\[
 \mathcal R^*_{\rm iid}(n;\tau_{\log})
 \le C\left(\frac{(\log\log n)^2}{\log n}\right)^\theta+D_g/n
 \quad(n\text{ sufficiently large}). \tag{2}
\]
This is an inverse-log-power upper only, and θ can be small.

* If in addition there is a nonempty open **subcollar avoiding both moving clear-edge supports**,
\[
 I'\subset I\setminus\big([1/U,1/L]\cup[\rho/U,\rho/L]\big),
 \tag{3}
\]
then the same actual experiment has the stronger sufficient upper C exp(−c log n/loglog n)+D_g/n. For (3), every admitted color's outer and inner clear term is either uniformly active or uniformly inactive on a closed subinterval of I'. All margins are fixed strictly positive.

* The broad-source actual adaptive minimax lower for the normalized log target is c exp(−C log n/loglog n) under (1), including (3); in particular the broad lower prior still precludes every uniform fixed algebraic rate n^−γ with γ>0. This matches upper **order only** in case (3). For the general strict collar (1) with moving clear edges there is no matching rate proved, and in particular no inverse-log-power lower is established. An identical independently supplied reference contributes no pair information.

The first two results concern covariance as well, replacing D_g by its diameter. Constants are not matched to earlier cubic-target bounds.

## 2. Fixed guarded central input and raw global Fourier error

Let ΔY be the difference of two actual admitted raw HIT mean fields at the same known state with sup_D|ΔY|≤δ. Fourier convention: negative sign in the forward transform, inverse factor (2π)^−2. With W the known square Fourier factor, \hat Y(k)=W(k)F(k), where F(k)=∫H_ρ(s|k|)\widehat μ_s(k)q(ds). Global Fourier support is |k|≤1/L; |\widehat{ΔY}|≤2. Write B=log(1/δ), J=floor[B/(4 log B)] for small δ. The held real interpolation proof (§2.1 of optics_airy_annular_near_contact_actual_iid_strongest_upper_self_contained_reader_proof_20261223.md) gives
\[
 \sup_{|p-p_0|≤R_{sp}}|ΔY(p)|≤C e^{-cJ},\qquad
 R_{sp}=J\big/(4e/L).
 \tag{4}
\]
Here p_0 is the midpoint of a fixed inscribed ball in D; translation phase is known and can be removed. The formula means R_sp=J/(4e κ_max)=JL/(4e). For directional derivative order j, compact Fourier support gives a uniform bound Cκ_max^j. Equally spaced real Lagrange nodes in the inscribed interval have amplification [e(R_sp+r_0)/r_0]^J and remainder at most C[eκ_max(R_sp+r_0)/(J+1)]^{J+1}. This is precisely the previously reviewed derivation, with κ_max=1/L fixed.

Two different Fourier consequences are needed.

**Fixed central guarded patches.** On three rays v=e_1,e_2,(e_1+e_2)/√2 choose a fixed a>0 so small that the ±[a,2a] real segments and the radius-7a interpolation contours about their midpoints are strictly inside |t|<min(ρ,l)/U and W nonzero on the real segments. Their nonzero real radial frequencies have a common analytic tube. The known radial square root can be chosen locally, all clear primitives are active, the cross is saturated, and the compact source transforms are entire with uniform bounds. The reviewed compact tensor flat-top of the same reader proof §2.2–3 therefore gives |\widehat{ΔY}(tv)|≤C e^(−cJ) on these guarded segments. Briefly its compact spatial window supported inside (4) has Fourier kernel of unit mass, killed polynomial moments through m−1, absolute mth moment ≤C(m+3)^2(C'(m+3)/R_sp)^m. The uniformly bounded analytic tube gives a global real Taylor-remainder bound C(C''|k|)^m by splitting local and outside-tube displacements. Choose m small proportional to R_sp, and combine cancellation with (4)'s windowed integral bound. The error is exponential in J. This proof of a *guarded* estimate applies only at the indicated central segments here.

**All real frequencies, including moving clear cutoffs.** At fixed ρ,L,U the actual normalized hard annular PSF intensity has a uniform spatial envelope C(1+|x|)^−3. One way to see this is the two disk amplitudes in the normalized pupil Fourier transform, each proportional to J_1(z)/z with fixed nonzero bounded reciprocal scales; J_1(z)=O(z^−1/2) at large real z. Squaring their difference gives the stated envelope, with fixed known normalization. Compact source support and the fixed square convolution preserve it for the actual HIT field (with increased constant). Hence ∫_{|p-p_0|>R_sp}Y(p)dp≤C/R_sp, also for the second field. Combine (4) inside this ball and this absolute tail outside, **without** local Fourier analyticity, to obtain
\[
 \sup_{k\in\mathbb R^2}|\widehat{ΔY}(k)|
    ≤ C R_{sp}^2e^{-cJ}+C/R_{sp}≤C/J . \tag{5}
\]
The tail is O(1/R_sp), not a second-moment assertion about the optical intensity. The center p_0 and fixed aperture/source shifts only increase the uniform tail constant. Equation (5) is deterministic analysis of mean differences, not new measurements at distant poses.

If a subcollar (3) exists, choose a fixed closed interior positive-length subinterval avoiding the discrete W zeros of all three rays. There the outer and inner clear terms are each uniformly active or inactive, and the cross partial branch is uniformly analytic on a small complex tube. Then and **only under this additional guard or another certified local analyticity proof** may the earlier fixed guarded flat-top be applied directly to obtain C e^(−cJ) there in place of (5). More generally choose just a fixed closed interior interval I_0 of (1) avoiding those aperture zeros, which is possible since they are discrete in each of the three directions. In all cases W has a fixed positive absolute floor on I_0. There need not be such an edge-free subcollar: e.g. ρ=1/2,L=1,U=2 gives I=(1/4,3/8) contained in the moving inner-clear edge interval [1/4,1/2]. The general proof below therefore does not silently assume it.

## 3. Quantitative physical summed-clear lips and isolated cross real interval

Fix one ray v and use the common signed variable t, \Phi_s(t)=∫exp(−it v·x)μ_s(dx). Let h(z)=1−(4/π)∫_0^z√(1−w²)dw be the central clear analytic primitive, with h(−z)=2−h(z). Let G_0(t)=∫\Phi_s(t)q(ds). Define \widetilde F=(1−ρ²)F(tv) on the real physical axis; its two central analytic germs are
\[
 \widetilde F^\pm(t)=\int[h(\pm ts)+\rho^2 h(\pm ts/\rho)-2\rho^2]\Phi_s(t)q(ds).
\]
Then G_0=(\widetilde F^++\widetilde F^-)/(2(1−ρ²)). The fixed central estimate in §2, multiplication/division by the known bounded constants and known aperture factor, and reviewed real-segment complex interpolation give C exp(−cJ) for both germ differences and G_0 difference on the fixed disk |t|≤a/2. The interpolation uses interval length a, midpoint ±3a/2, outer radius 7a, output radius 2a; Lagrange error ε(5e)^j+(7/5)M(5/13)^{j+1} gives a fixed power of ε. Thus the central all-active clear-sum germ
\[
 \mathcal U(t)=\widetilde F^+(t)+2\rho^2G_0(t)
              =\int[h(ts)+\rho^2 h(ts/\rho)]\Phi_s(t)q(ds)
\]
has difference bounded by C e^(−cJ) on the same disk.

Its upper and lower analytic continuations into the two half-planes use the same clear branch in each summand and the same entire source factor. They are uniformly bounded on any fixed bounded half-plane region including its finite real lips. This follows from the bounded normalized clear primitive on bounded slit-side sets and the compact source transform; a derivative h'(z)=−(4/π)√(1−z²) is bounded there, even as a branch point is approached from a lip. For a real x>0 the arithmetic average of the two clear primitive lips equals the physical H_c(x), active below one and zero above one. Above the cutoff the two primitive boundary values are opposite imaginary, matching their common value zero at the edge. Therefore for every real t>0
\[
 D_c(t):=Y_o(t)+\rho^2Y_i(t)
  = (\mathcal U^{up}(t+i0)+\mathcal U^{down}(t-i0))/2,\qquad
 Y_c(t)=(D_c(t)-\widetilde F(t))/2. \tag{6}
\]
These are algebraic/analytic relations of the *one* true optical mean. The source characteristic is multiplied unchanged, so taking a complex conjugate or real part of one source-dependent lip instead of arithmetic average is not correct.

Choose fixed y_0>0 sufficiently small that the radius-y_0/4 disk about iy_0 is in the small central disk. Follow the radius-y_0/4 horizontal disk chain at height y_0 from iy_0 to x+iy_0 for any x in I_0, with step lengths ≤y_0/4, intermediate radius y_0/2, outer 7y_0/8. On this fixed compact region the number of steps is uniformly bounded over x∈I_0; the three-circle powers are fixed positive. Hence Δ\mathcal U^up is bounded by M e^(−c_1J) on each small disk about x+iy_0; reflect for the lower continuation.

For any 0<h<y_0/2 the point x+ih is within radius y_0−h of center x+iy_0. The tangent open disk of radius y_0 remains in the upper half-plane, with uniform bound M. By three-circle (outer radius tending up to y_0), the exponent to that point from radius y_0/4 is at least h/(y_0 log 4). Thus
\[
 |Δ\mathcal U^{up/down}(x\pm ih)|≤M e^{-c_2 hJ}.
\]
Across the vertical segments t=x±ih to t=x±i0 all scaled clear derivatives remain uniformly bounded on this fixed compact set, also at their limiting cutoffs. The entire source derivative is uniformly bounded there as well. Integration in s gives a uniform Lipschitz bound in vertical height for each lip individually. Accordingly (6) yields
\[
 \sup_{x\in I_0}|ΔD_c(x)|≤C(e^{-c_2hJ}+h).
\]
For large J choose h=(2/c_2) log J/J<y_0/2, giving C log J/J. The fixed aperture inverse and (5) now imply
\[
 \sup_{I_0}|ΔY_c|≤ C\frac{\log J}{J}. \tag{7}
\]
This estimate holds even when I_0 overlaps clear cutoff intervals. A boundary limit point is not treated as having the central analytic continuation's original precision.

**Stronger edge-free subcase.** Under (3), choose I_0 strictly inside the edge-free subcollar as above. About each of its points choose a fixed-radius complex disk missing every clear branch point for all admitted colors. Both clear lips extend into that disk by integrating their matching clear analytic square-root derivatives; bounded compactness gives uniform primitive and source bounds. One may descend the horizontal chain to fixed small positive/negative heights inside those local disks, then apply three-circle through the disks to reach the real centers, with only fixed positive powers. The local lifts agree with the corresponding real lip values; thus their arithmetic average gives the actual physical clear sum there, with exponential difference C e^(−cJ). This is the fixed-margin use of §§3–4 of the reviewed hard-annulus proof, no shrinking gap. Since the raw full Fourier difference also has C e^(−cJ) on I_0 by the extra guard in §2, its isolated cross difference in (6) has the same subpower input:
\[
 \sup_{I_0}|ΔY_c|≤C e^{-cJ}\quad\text{under (3)}. \tag{8}
\]
In the general moving-edge case (8) is not obtained by this pointwise argument.

## 4. Fixed complex recovery of the true logarithmic row

For all x∈I_0⊂(l/L,u/U) and every admitted s, l<xs<u. The isolated cross integral Y_c therefore has a uniformly bounded common analytic partial branch near I_0, regardless of the moving clear cutoffs. Its derivative in normalized y is
\[
 C_\rho'(y)=-\frac4{\pi y}\sqrt{(u^2-y^2)(y^2-l^2)} .
\]
Choose the branch matching the real partial interval and its continuation through the upper-right complex region around the lower edge to small positive t. Concretely, an interior point in I_0 leads into the upper-half portion of |t|<u/U, with Re t>0, then along a fixed path to a small positive t_b<l/U by bypassing the real branch points [l/U,l/L]. Choose positive t_b sufficiently small compared with min(ρ,l)/U and a; the path's interior stays a fixed positive distance from zero and from all edge points, and its last part lies in a fixed branchpoint-free disk about t_b. No continuation of the *physical saturated* cross kernel across its edge is asserted.

For every s, the images along this one path remain in the common upper-right y-region matching the same branch. The compact spectral bracket and fixed path give uniformly bounded derivative/primitive/source transforms in finitely many path neighborhoods. Thus once the isolated cross analytic field difference is ≤ε on I_0, fixed real-segment Lagrange to a complex disk and a fixed finite covering chain of overlapping continuation disks give ≤C ε^θ1 in a fixed disk about t_b, for some θ1>0. To make the initial interpolation precise choose a subinterval of I_0 of length a_c small enough that its radius-7a_c midpoint disk contains no partial branch point for any color. The initial radius-2a_c disk gets the same fixed power estimate as in §3. Along the fixed path choose smaller overlapping disks with uniform ratio inner/middle/outer radii; positive reserves follow from compactness of the chosen path in the analytic region. Hadamard three-circle gives a fixed positive power at each step, with total power their finite product. This is deterministic continuation of the *isolated partial branch*, not a direct inferred component measurement. Constants all depend on the fixed path and collar geometry.

For clarity verify the near-zero logarithmic operation independently of clear terms. The continued C has expansion
\[
 C_{\rm cont}(y)=c\log y+c_0+c_2y^2+O(y^4),\quad
 |c|=4ul/\pi>0,\quad c_2=-(c/4)(u^{-2}+l^{-2}).
\]
Indeed the chosen square-root product near zero is ±iul times the even analytic square root of (1−y²/u²)(1−y²/l²), which gives the stated derivative residue and quadratic coefficient after integration. The unit-normalized geometry fixes the common continued residue sign and c_0. There is no independent choice of branches per color. Subtract the known log t part on the chosen branch, and define
\[
 K_{\log}(t)=\frac{Y_{c,cont}(t)-(c\log(tL)+c_0)G_0(t)}c
       -\frac{c_2}{c}t^2G_2(0),\qquad
 G_2(t)=\int s^2\Phi_s(t)q(ds).
\]
The right side extends holomorphically through t=0 on a fixed small disk: after subtracting \log(tL), the remaining log row is \log(s/L) and the primitive's remaining terms form an even analytic series. Uniform convergence follows from |ts|<l on a strict smaller disk and compact source transform bounds. Its Taylor expansion is
\[
 K_{\log}(t)
   =\int\log(s/L)\Phi_s(t)q(ds)
    +(c_2/c)t^2\{G_2(t)-G_2(0)\}+O(t^4).
\]
The second term vanishes to order three; G_2(0) is a known spectral unit-mass moment. Thus the first and second Taylor derivatives equal the actual desired log-row directional first and raw second moments up to the usual factors i and −1. No need to estimate an unknown second-moment tensor of the optical intensity.

Take t_b so small that a fixed positive segment near t_b lies inside both its obtained continuation disk and the original |t|≤a/2 disk for G_0. Also ensure the log-corrected holomorphic extension has a larger fixed neighborhood of that segment and zero. The known log(tL) is bounded on that segment. Its two-world K_log difference therefore has bound C(ε^θ1+e^(−cJ)), both worlds have a uniform extension bound, and the known G_2(0) cancels exactly. From this fixed segment, a further finite cover of overlapping disks inside the log-corrected holomorphic disk transfers a fixed positive power to a fixed disk about zero. As before start with a sufficiently short subsegment and the explicit radius ratios, then three-circle up to the DC disk. This avoids requiring the first continuation disk itself to reach t=0 or bounding the unsusbtracted logarithm there.

Fixed-order Cauchy and three-ray polarization then bound the desired log moment vector and tensor difference by C(ε^θ+e^(−c'J)), after possibly decreasing θ>0 and c'>0. M_log is fixed and positive. Normalize, center once, and apply the uniform covariance-reserve Lipschitz map. Equations (7) and (8) give respectively pairwise deterministic estimates
\[
 \|Δ\Sigma_{\log}\|+\|Δg_{\log}\|
 \le
 \begin{cases}
 C(\log J/J)^\theta,& \text{strict collar (1)},\\
 C e^{-cJ},& \text{additional fixed guard (3)} .
 \end{cases} \tag{9}
\]
All intermediate moment operations are based on actual optical fields and known spectral constants for the same state.

## 5. Actual fixed-iid count conversion

For each incident the observed score 1{HIT} is zero on actual MISS. Its conditional mean is the actual raw square Y(p). The raw compact Fourier support supplies a uniform real spatial Lipschitz bound. Partition D into m_n² equal bins with m_n asymptotic to (n/log n)^(1/4). The count of incident poses in each bin is at least n/(2m_n²) except probability ≤m_n² e^(−n/(8m_n²)). Conditional on bin assignments the fresh marks are independent bounded Bernoulli with their bin means (or condition on exact positions and add the within-bin Lipschitz bias). Union Hoeffding and the mesh bias give sup_D|\widehat Y−Y|≤r_n=C(log n/n)^(1/4) with failure at most n^−2. This uses *all actual n* draws, not only retained hits.

At the same supplied fixed known state choose an admitted approximate sup-fit to the finite-bin means within r_n of the infimum. A deterministic choice for each finite observed count vector gives measurability; true source is a feasible competitor. On the good event truth and fit actual raw mean differ by at most 3r_n on D, so (9) applies to this genuine admitted pair. The bounded output target diameter controls exception RMSE by D_g/n. Inserting B=log(1/(3r_n)), J=floor[B/(4log B)] gives J asymptotic to a positive constant times log n/loglog n. Ergo log J/J≤C(loglog n)^2/log n, proving (2), and e^(−cJ) gives the stronger subcase upper. If δ=0 the exact held theorem gives zero discrepancy. No finite-count continuation oracle is used.

## 6. Distinct actual adaptive log-target lower

This lower is optional to the upper proof but clarifies that direct log recovery by a cross collar need not make the broad statistical problem algebraic. It does not provide an inverse-log lower or optimal general gap dependence.

Change variables κ=1/s in the fixed positive interval [a,b]=[1/U,1/L], q_κ=1/((U−L)κ²). Put κ=c_κ+d_κ x, x∈[−1,1], c_κ=(a+b)/2, d_κ=(b−a)/2>0. For m≥1 choose b_m(κ) to be the real Legendre polynomial P_m(x) with sign chosen so its log-target pairing is positive. Classical Rodrigues orthogonality and the bound |P_m(x)|≤1 on [−1,1] give |b_m|≤1 and ∫κ^j b_m(κ)dκ=0 for 0≤j<m. For completeness the latter follows by integrating Rodrigues' m derivatives against a polynomial of degree smaller than m, and the former follows from the usual Laplace integral of P_m(cos θ) as the average of (cos θ+i sin θ cos φ)^m with integrand magnitude at most 1.

The normalized log target is τ_log(κ)=log(b/κ)/M_log. For f(x)=log(b/(c_κ+d_κ x)), f^(m)(x)=(-1)^m(m−1)! d_κ^m/(c_κ+d_κ x)^m. Integrating Rodrigues by parts m times (all endpoint terms vanish) gives
\[
 \left|\int_{-1}^1 f(x)P_m(x)dx\right|
  =\frac{d_\kappa^m}{2^m m}
    \int_{-1}^1\frac{(1-x^2)^m}{(c_\kappa+d_\kappa x)^m}dx
  \ge \frac{1}{m}\left(\frac{3d_\kappa}{8b}\right)^m .
\]
Restrict the integral to [−1/2,1/2] to get the lower. Including Jacobian d_κ and known M_log factor proves ∫τ_log b_m dκ≥c' e^(−C'm). No Legendre coefficients of an unobserved spectral sample are used: this is solely a source adversary.

Use one fixed nonnegative unit-mass centered even smooth compact spatial bump χ within the radial baseline's positive disk; T=∂_1²−∂_2² acts on χ. Define
\[
 f_\kappa^\pm(x)=f_0(x)\pm\alpha b_m(\kappa)T\chi(x)/q_\kappa.
\]
The fixed spectral density floor on [a,b] and baseline positivity permit one fixed α>0 so both densities are at least f_0/2 and meet support/tensor reserves for all m. Mass and centroid remain unchanged at every κ by integration by parts. The selected covariance is exactly
\[
 \mu_0 I\pm 2\alpha\left(\int\tau_{\log}b_m\,d\kappa\right)
                       \operatorname{diag}(1,-1).
\]
It has strict positive eigenvalues, fixed trace, and target/shear gap ≥c e^(−Cm); admitted inverse-stretch support slack permits the corresponding selected intrinsic isotropic pullbacks. This does not keep all per-color intrinsic tensors isotropic, which is not required by this prior.

By the actual normalized cutoff scaling the true signed spatial spin response to the translated physical square is
\[
 K(\kappa,p)=\frac{-\kappa^4}{(2\pi)^2}
 \int_{|\xi|≤1}H_\rho(|\xi|)(\xi_1^2-\xi_2^2)
 \int_{p+Q}\int\chi(x)e^{i\kappa\xi\cdot(y-x)}dx\,dy\,d^2\xi .
\]
This follows from the physical inverse Fourier intensity and the two spatial derivative integrations by parts. For bounded actual poses K=Σ_{j≥0}A_j(p)κ^{j+4}, |A_j(p)|≤C M^j/j! by compact spatial bounds and |H_ρ|≤1. The actual HIT probability difference is 2α∫b_m K dκ, MISS difference its negative. Powers through degree m−1 vanish, so the remaining fixed-start-shift tail on the compact κ interval is ≤C (C'/m)^m. The constant absorbs the fixed upper b and fixed shift; this is a difference of actual true per-pose raw probabilities, not a direct Fourier observation.

The baseline positive unit normalized physical intensity after compact convolution is real analytic, nonnegative and not identically zero. Every actual bounded square's interior and open complement have strictly positive mass. Compactness in allowed poses and κ, continuity by inverse Fourier integration, and integration in q supply positive HIT and true MISS floors. The pair retains at least half these floors by f^±≥f_0/2 and conditional unit masses. Uniform per-pose Bernoulli KL ≤Σ_categories (Δp)^2/p^- follows from log x≤x−1. A common causal pose policy has equal conditional action kernel given common history, so full n-incident KL ≤C n(C'/m)^{2m}. Choosing m=ceil(log n/loglog n) gives KL tending to zero uniformly even over those policies. An identical independently supplied point reference contributes no KL. Pinsker and the equal-prior nearer-target decision imply maximal RMSE at least one quarter of the target gap for sufficiently large n. This proves c exp(−C log n/loglog n). With (3) it matches only order of the sufficient upper; without (3) the upper and lower remain separated.

## 7. Scope and known dependencies

The exact arithmetic clear-lips decomposition and logarithmic jet identification were established in optics_annular_cross_only_lips_log_recovery_independent_collar_20261223.md and optics_annular_fixed_spectral_collars_V4_exact_shear_identification_20261223.md with their independent audits. The guarded raw-field extrapolation and true-count fit come from the reviewed reader sheet cited above. New audit items are (i) valid use of absolute real spatial tail despite moving clear cutoff overlap, (ii) tangent-disk vertical lip error and explicit log J/J rather than treating physical lips as measured C e^(−cJ), (iii) fixed partial-branch/log-corrected analytic propagation, (iv) stronger guarded subcase stated only under (3), and (v) the direct actual Legendre-log hard pair. The proof imposes fixed known calibration, fixed positive strict cross collar, fixed source/pose bounds and known spectral law; no cross-collar-equality, varying width, log-row converse, generic complex anisotropic pupil, unknown gain or dose threshold claim. The cubic target has different separation geometry and independently established actual upper/lower; this result gives no general practical ranking of their required counts.
