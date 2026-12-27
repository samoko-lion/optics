# One calibrated matching log-affine HIT tag: exact endpoint score and actual subpower statistical order without a cross collar

**Independent mathematical and physical scope PASS.** The added label is a stipulated actual color-only equal-kernel routing of a physical HIT, not a new source arm, direct spectral observation, device design or free optical measurement. No computation or simulation. The new lower deals with the simultaneous ordinary and log-affine tag kernels; using only a polynomial spectral annihilator for the ordinary field would not by itself control the known logarithmic tag.

## 1. Model and two fixed lawful tag designs

Keep the normalized known hard-annulus Airy/square experiment with fixed positive spectral bracket [L,U], 0<L<U<∞, s reciprocal outer cutoff, incident q(ds)=ds/(U−L), unit efficiency in the stipulated admitted plane, registered fixed unit square Q, no chromatic displacement. Let the known supplied ratio ρ belong to a fixed compact subset [ρ_-,ρ_+]⊂(0,1); no collar condition is imposed. Its normalized physical radial OTF is
\[
H_\rho(y)=\frac{H_c(y)+\rho^2H_c(y/\rho)-2C_\rho(y)}{1-\rho^2}.
\]
Conditional sky probabilities μ_s vary measurably with color and have one fixed common spatial support in a radius R ball. The desired positive normalized log-affine target is
\[
 \tau(s)=a_0+a_1\log(s/L)>0\quad(L≤s≤U),\qquad
 \int \tau(s)q(ds)=1 .
\]
Both coefficients, the spectrum and optical operator are known and fixed. Strict positivity on the compact bracket implies positive lower and finite upper bounds. A positive reserve is required for the selected central covariance, with intrinsic aggregate isotropy and inverse-pullback spatial slack additionally required for physical common shear. Without that physical premise the target is the normalized observed pre-optical tensor functional. The special constant row needs no added tag for exact identification; the present result concerns either the nonconstant positive log-affine case or its stated inherited constant specialization.

At each true registered incident pose p let J_s(p) be the actual conditional square capture. Route a HIT to tag T with a calibrated probability h(s), independent of within-color shape/position and with the same spatial kernel. Other physical HIT is O and true MISS is M. The full actual mark probabilities are, with exactly one mark per incident,
\[
 p_T(p)=\int h(s)J_s(p)q(ds),\quad
 p_O(p)=\int(1-h(s))J_s(p)q(ds),\quad
 p_M(p)=1-\int J_s(p)q(ds).
\]
Consider either of two explicit fixed designs:

**A. Proportional matching tag.** Let h(s)=c_h τ(s), c_h=1/(2\max τ). This is a legal probability in (0,1/2]. Record scalar score Z=1{T}/c_h; O and MISS both contribute zero. Pre-window target mass is known, and
\[
 E[Z\mid p]=Y_\tau(p):=\int\tau(s)J_s(p)q(ds).
\]

**B. Full-range endpoint routing.** Let
\[
 h_e(s)=\frac{\log(s/L)}{\log(U/L)}\in[0,1].
\]
On O decode Z=τ(L), on T decode Z=τ(U), and on M decode zero. The endpoint identity τ(s)=(1−h_e(s))τ(L)+h_e(s)τ(U) gives precisely the same conditional mean Y_τ. This works even for a negative known log slope, with the actual decoder weights in descending order. No event outside the physical square is assigned a HIT weight. The endpoints h_e=0,1 change the boundary routing only; the integrated actual categories T and O still have strictly positive masses because the incident spectrum has a positive interior bracket. Decoder weights refer to the constant calibrated mask, not to an unrecorded individual color.

Both experiments are actual T/O/M with the same true incident cost n. In B the decoder range is [0,max τ], in A [0,2 max τ]. These are useful explicit bounded-score and shot envelopes (for any actual p, E[Z²|p]≤Z_max Y_τ(p)≤Z_max), not a proof that one tag design minimizes finite-shear risk or hardware read cost. If a separate arm were supplied, its incidents would need to be charged separately; it is not used here.

## 2. Exact and finite-count upper without a cross collar

For either chosen design the physical mean Y_τ is a normalized positive source-weighted optical field: the weighting is pre-window with known ∫τ q=1, not conditioning on the observed number of retained/tagged hits. Its Fourier transform equals the known square W times
\[
 F_\tau(k)=\int \tau(s)H_\rho(s|k|)\widehat μ_s(k)q(ds).
\]
Exact equality of the weighted raw means on a nonempty open spatial 2D patch implies global equality by compact optical bandwidth. Divide by W only on the known protected DC neighborhood. For a fixed real unit ray v use common signed coordinate t and \Phi_s(t)=∫e^{-it v·x}μ_s(dx). The two signed scaled central analytic primitives are
\[
 \widetilde F_\tau^\pm(t)
  =\int\tau(s)[h_c(\pm ts)+\rho^2h_c(\pm ts/\rho)-2\rho^2]\Phi_s(t)q(ds)
\]
with h_c(z)=1−(4/π)∫_0^z√(1−u²)du, since the mixed term is saturated below (1−ρ)/2. The same \Phi_s(t) multiplies both signed analytic branches. The clear identity h_c(z)+h_c(−z)=2 gives exactly
\[
 G_\tau(t)=\int\tau(s)\Phi_s(t)q(ds)
       =\frac{\widetilde F_\tau^+(t)+\widetilde F_\tau^-(t)}
               {2(1-\rho^2)} .
\]
Thus one extra ideal calibrated HIT label suffices for exact log-affine covariance identification without any cross-only collar or inner/outer clear separation. G_τ(0)=1. The directional first and raw second moments are iG_τ'(0) and −G_τ''(0); three fixed rays, normalize/center once, and positive tensor reserve give the target. The known denominator is bounded away from zero on the fixed compact ρ range. No logarithmic singularity continuation or optical log-jet is required because the actual target weighting is already supplied by the label's conditional expectation. If a fixed strict cross collar exists the held untagged theorem may give identification with no added label; in the absence of that collar no general untagged log necessity/minimum is claimed here. In particular this is not an assertion at a closed/equality cross collar about the untagged law.

For finite counts let n independent true incidents have recorded iid uniform poses in the fixed bounded nonempty 2D fitting square D. At each actual recorded mark compute either of the above bounded Z, without conditioning on HIT. On the compact fixed known ratio range the first positive central optical edge is at least min(ρ_-,(1−ρ_+)/2)/U>0; the aperture W is nonzero in some fixed DC neighborhood. Hence a single fixed guarded interval family ±[b_0,2b_0] of nonzero frequencies on three rays admits uniform local analytic tubes free of every cusp or edge for all supplied ρ, with b_0 sufficiently small. The weighted spectral measure is positive mass one, so raw Fourier magnitude ≤1 and support |k|≤1/L; raw mean spatial derivatives are bounded at the same scale. Compact source transform bounds are identical to those in the independently reviewed matching-cubic-tag upper, optics_annular_calibrated_matching_cubic_HIT_tag_uniform_subpower_and_approx_row_20261223.md, §§2–3. These hypotheses do not require τ or h to be spectral-polynomial.

For completeness the inherited deterministic construction compares two admitted weighted raw fields differing by at most δ on D. Real ray interpolation of J+1 equally spaced nodes in a fixed inscribed interval, J=floor[B/(4 log B)], B=log(1/δ), yields sup agreement ≤C exp(−cJ) on a real ball of radius JL/(4e). Its amplification is [e(R+r_0)/r_0]^J and its derivative remainder C[e(R+r_0)/(L(J+1))]^{J+1}. The compact tensor flat-top window supported inside that ball has unit integral Fourier kernel and killed lower signed moments; the bounded guarded analytic tubes control global Taylor remainder, with order proportional to ball radius and fixed tube width. The guarded Fourier error is C exp(−cJ); on the fixed signed real intervals divide by the known aperture floor. This is the reviewed raw-field construction, not an additional measured field. The fixed real-segment complex interpolation on the two signed germs then yields the same order C exp(−c'J) on a fixed disk about zero. Its Lagrange error bound ε(5e)^j+(7/5)M(5/13)^{j+1} gives fixed positive power of ε. This is precisely the fixed-guarded part of the earlier matching-tag proof, with no collar-dependent step. Apply the exact signed average above and fixed-order Cauchy/polarization to get the pairwise mean/raw-second difference bound, then center under spatial support and use the selected SPD reserve. Thus
\[
 \|Δ\Sigma_\tau\|+\|Δg_\tau\|
    ≤ C\exp[-c B/\log B].
\]
All constants may depend on the fixed compact optical ratio range, spectral bracket, τ, source and pose bounds. No unknown pupil estimation or joint vanishing throughput is included.

To convert to actual iid risk partition D into m_n² equal bins, m_n asymptotic to (n/log n)^(1/4). True incident counts (including MISS) in all bins exceed n/(2m_n²) except vanishing union Chernoff bound. Conditional on bin assignments the independent actual bounded Z scores have the correct bin means; add raw spatial Lipschitz binning bias. Union Hoeffding yields sup_{p∈D}|hat(Y_τ)−Y_τ|≤r_n=C(log n/n)^(1/4) with failure ≤n^−2. The score range constants are fixed in either design; no independence between separate outcomes on the same incidence is presumed. Choose an admitted optical/source fit to this weighted histogram within r_n of its best sup error. A deterministic selection per finite incident-bin and T/O/M count vector is measurable and the true admitted source is a competitor. Truth and fit actual weighted raw fields then differ by at most 3r_n on the good event. Output the fit's bounded selected target, so RMSE on failure contributes at most D_g/n. Consequently
\[
 \boxed{\displaystyle
 \mathcal R^*_{\rm iid}(n;\tau,h)
 \le C\exp[-c\log n/\log\log n]+D_g/n .}
 \tag{1}
\]
The bound holds under both fixed routing designs uniformly over the stated known compact ratio range, including any cross-support or cubic-support contact. This is not a conclusion at a poorly conditioned *untagged* cross-collar boundary. It does not rank finite sample sizes against another target or guarantee a particular dose.

## 3. Simultaneous spectral annihilation for the actual log-affine tag and ordinary law

Here the actual lower must make all observed T/O/M rows close. The ordinary cutoff moment construction used for polynomial matching tags does not directly annihilate log-weighted moments. The following multiplicity-two exponential-polynomial construction addresses the new tag.

Write κ=1/s, x=log κ in the fixed interval [A,B]=[−log U,−log L]. The known transformed spectral probability density is q_x=e^{-x}/(U−L), with a fixed positive floor. Both the chosen tag h and target τ are affine functions of x, with τ(x)=p_0+p_1x>0 on the interval. For integer m≥1 consider the real differential polynomial
\[
 P_m(D)=\prod_{j=1}^m(D-j)^2,\qquad D=d/dx.
\]
It annihilates e^{jx} and x e^{jx} for each j=1,…,m, and
\[
 P_m(0)=(m!)^2,\qquad P'_m(0)=-2\left(\sum_{j=1}^m1/j\right)(m!)^2 .
\]
The derivative here is of the polynomial in its scalar argument. Since τ is affine,
\[
 P_m(D)\tau=(m!)^2(\tau-2H_m\tau'),\qquad H_m=\sum_{j=1}^m1/j.
\tag{2}
\]

Choose a fixed closed interior subinterval [x_0−r,x_0+r] in [A,B] with r>0. Define the nonnegative compact polynomial bump
\[
 \psi_m(x)=
 \begin{cases}
 (1-((x-x_0)/r)^2)^{2m+1},& |x-x_0|≤r,\\
 0,&\text{otherwise}.
 \end{cases}
\]
Its derivatives through order 2m vanish at the two support endpoints; zero extension has the needed C^{2m} regularity. For k≤2m the sum of magnitudes of the original polynomial coefficients is 2^{2m+1}, its degree is 4m+2, and differentiation in x adds r^−k, so
\[
 \|\psi_m^{(k)}\|_\infty≤2^{2m+1}(C_r m)^k,qquad
 C_r=6/r .
\]
The adjoint P_m(D)^* is P_m(−D) with real constant coefficients. Its absolute coefficient sum evaluated at C_r m is no greater than ∏_{j=1}^m(C_r m+j)^2≤((C_r+1)m)^{2m}. Thus set the explicit upper scale
\[
 N_m=2^{2m+1}((C_r+1)m)^{2m},\qquad
 b_m=\pm P_m(-D)\psi_m/N_m .
\]
It is supported on the fixed interior subinterval and |b_m|≤1. Using m!≥(m/e)^m, N_m≤(m!)² e^{C_1m} for a fixed C_1. Integration by parts up to order 2m is valid with the vanishing endpoint terms; equivalently the compact weak derivatives agree with these piecewise classical derivatives and have no endpoint masses. Hence exactly
\[
 \int e^{jx}b_m(x)dx=\int x e^{jx}b_m(x)dx=0
 \qquad (1≤j≤m). \tag{3}
\]
This kills ordinary and affine-log-weighted cutoff powers simultaneously, without using any observed spectral coefficients.

There is also a nonzero target pairing, with sign chosen positive. Equation (2) and adjoint integration give
\[
 \int \tau(x)b_m(x)dx
 =\pm\frac{(m!)^2}{N_m}\int\psi_m(x)\big(\tau(x)-2H_m\tau'\big)dx.
\tag{4}
\]
If τ'≤0, strict positivity gives a uniform positive integrand multiplier. If τ'>0, the multiplier is uniformly negative with magnitude at least one for every sufficiently large m since H_m→∞ and τ has fixed finite maximum. The τ'=0 constant case also has a positive floor. Choose the sign accordingly; finitely many small m are not needed for an asymptotic lower. Since \int\psi_m≥r(3/4)^{2m+1} by the central half-radius interval, (4) implies
\[
 \int \tau b_m dx≥c_2 e^{-C_2 m}
 \quad\text{for all sufficiently large }m .
\tag{5}
\]
All constants depend on the fixed bracket/target/bump placement, not n or ρ. This construction is adapted to the fixed log-affine row. It is not an arbitrary smooth/analytic mask theorem or an assumption of all-order uniform derivative bounds on the unknown spectrum.

## 4. Positive actual spin pair, same admitted spectrum and labels

For the lower suppose the broad admitted source class includes a fixed smooth centered radial baseline f_0 with positive density on a smaller spatial disk, strictly positive selected covariance μ_0 I, support slack (and inverse-stretch slack for the physical shear interpretation). Let χ be a fixed nonnegative centered even unit-mass smooth compact bump in that disk, and T_s=∂_1²−∂_2² act spatially on χ. Use the actual conditional densities
\[
 f_x^\pm(y)=f_0(y)\pm\alpha b_m(x)\,T_s\chi(y)/q_x(x).
\tag{6}
\]
Choose fixed α>0 sufficiently small that both densities are ≥f_0/2 everywhere and obey the stated spatial/tensor reserves for all m. This is possible from the fixed positive floor q_x, |b_m|≤1 and compact positive baseline support around the bump. The conditional masses remain exactly one and all centroids stay zero by integration by parts. Spectral law, normalized calibrated optical state and actual tag probabilities are exactly the same in both worlds.

The selected central covariance tensors are now
\[
 \Sigma_\pm=\mu_0 I\pm 2\alpha
      \left(\int \tau(x)b_m(x)dx\right)\operatorname{diag}(1,-1).
\]
Their trace is unchanged, eigenvalues strictly positive, gap ≥c e^(−Cm) by (5). The normalized tensor shear gap has this lower order as well (the two common denominators are ≤4μ_0). If physical shear is required, each world admits its selected isotropic intrinsic tensor after the corresponding inverse determinant-one stretch, using the stipulated strict support slack; no per-color radiality is asserted.

The actual normalized cutoff scaling of the physical intensity yields the signed spin square response at a real bounded pose p:
\[
 K(\kappa,p)=\frac{-\kappa^4}{(2\pi)^2}
 \int_{|\xi|≤1}H_\rho(|\xi|)(\xi_1^2-\xi_2^2)
 \int_{p+Q}\int\chi(y)e^{i\kappa\xi\cdot(z-y)}dy\,dz\,d^2\xi .
\]
This is exactly the true square convolution of T_sχ with the normalized physical intensity, by the cutoff scale and two integrations by parts. Since real pose region, square and bump support are fixed compact, it has convergent expansion K=Σ_{k≥0}A_k(p)κ^{k+4}, |A_k(p)|≤C M^k/k!, uniformly on that pose region and the fixed compact ρ range by |H_ρ|≤1. The true positive optical intensity is used for real κ only. The analytic Taylor envelope is a proof tool, not a physical field with arbitrary complex cutoff.

The actual ordinary HIT and T differences in (6) are respectively
\[
 Δp_H(p)=2\alpha\int b_m(x)K(e^x,p)dx,\qquad
 Δp_T(p)=2\alpha\int h(x)b_m(x)K(e^x,p)dx .
\]
Each h in §1 is affine in x. For every k+4≤m, both e^{(k+4)x} and its product by h(x) are annihilated exactly by (3). Thus the expansions have only the factorial tail beginning at k≥m−3. The finite shift in starting index, fixed bracket κ≤1/L and fixed bounded h give
\[
 \sup_p\max_{c=T,O,M}|Δp_c(p)|≤C(C'/m)^m
 \tag{7}
\]
for sufficiently large m, since O difference is H−T and MISS difference is −H. The fixed index shift can be absorbed in the exponential constant C' using k!≥(k/e)^k. These are differences of the *actual* finite mark probabilities for every real allowed pose; no observed Fourier/spectral samples are included.

## 5. Adaptive true categorical experiment and subpower lower

For the fixed baseline, convolution of the nonnegative normalized physical intensity with f_0 is a nonnegative real-analytic unit intensity for each κ and supplied ρ (compact optical Fourier support). A translated square interior and its nonempty open complement must each have positive mass, since otherwise a unit real-analytic density vanishes on an open set. The square capture depends continuously on κ,ρ and bounded p by bounded inverse Fourier integration over the physical square. The fixed positive compact κ interval, compact ρ range and compact pose region therefore give positive lower bounds on conditional baseline HIT and MISS. Each actual mark T and O has positive spectral integral of its routing probability; this holds even for endpoint routing because h_e and 1−h_e are positive on the spectral interior with fixed positive mass. Thus the three actual baseline category probabilities have a fixed positive floor. Both perturbed worlds retain at least half this floor by f_x^±≥f_0/2 with unit conditional masses. In particular MISS is the genuine unretained probability and not a normalized captured-only complement.

For two such categorical laws, log u≤u−1 gives per-pose KL ≤Σ_c(Δp_c)^2/p_c^−. From (7) this is bounded by C(C'/m)^{2m}. Under a common causal policy with fresh predictable bounded poses the action kernel conditional on each common recorded past is equal in these two worlds, although the realized action distributions need not agree. The KL chain rule therefore bounds full actual n-incident transcript KL by C n(C'/m)^{2m}, also when the policy uses common independent randomization. An identical independently supplied reference contributes no KL. Choose the integer m=ceil(log n/loglog n) for large n; m log m=(1+o(1))log n makes this KL tend to zero uniformly over such policies and supplied ratio range. For large n TV≤1/2 by Pinsker. The nearer-target test from any estimator incurs error at least half the target gap on a wrong decision, and its equal-prior error is at least (1−TV)/2. Thus maximal RMSE is at least one quarter of the gap, giving
\[
 \boxed{\displaystyle
 \mathcal R^*_{\rm causal}(n;\tau,h)\ge
   c\exp[-C\log n/\log\log n] .}
 \tag{8}
\]
The covariance lower has the same order. This is the broad arbitrary-color conditionals model, not a finite-dimensional/radial-per-color or uniformly regular spectral prior unless separately shown to include (6).

Since causal policies include the fixed iid design, (1) and (8) yield exp[−Θ(log n/loglog n)] subpower order for the same actual fixed matching log-affine chart (either A or B), under the shared broad prior. Leading constants are not matched; no finite-count crossover, optimum tag scaling or minimax channel allocation is claimed. The proof is uniform across the compact known ρ range without any hidden or exposed collar and does not require a spectral gap or any positivity margin on an untagged log-germ inversion. For an already calibrated strict cross collar the distinct untagged log upper in optics_annular_fixed_cross_collar_log_target_actual_iid_and_adaptive_subpower_lower_20261223.md remains as separately guarded; broader strict-collar rate improvement by this tag is not proven to be necessary or an optimal quantitative gain because that untagged upper may not be sharp. For absent/equality cross collars a no-tag exact log converse is not supplied by this argument.

**Review scope.** Upper is the earlier audited fixed central matching-row transfer to a bounded actual endpoint score with fixed known normalization; new lower is the direct fixed multiplicity-two spectral differential annihilator (2)–(5) and actual T/O/M normalized KL pair. No general higher polynomial, weighted-throughput, arbitrary mask, unknown pupil, unknown selector, other source prior, optical device or read-count inference; no numerical verification.
