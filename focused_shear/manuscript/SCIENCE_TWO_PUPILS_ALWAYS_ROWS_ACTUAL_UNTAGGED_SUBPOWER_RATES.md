> Independent mathematical and physical static PASS within stated actual model/guard. No experiment, numerical run, hardware or all-weight inference.

# Always-identified untagged spectral rows 1 and s: actual finite-count subpower order uniform through optical contact

**New analytic candidate for independent audit.** No numerical/optical execution, new hardware, or full polynomial-target rate classification is claimed. The new point is that the two always-identified rows have no closing-collar penalty in a bounded-pose true-incident experiment, yet their estimation is still genuinely subalgebraic on the broad conditional-source class. This is distinct from the cubic target's conditional identification and prior near-contact bounds.

## 1. Shared known model, true count and targets

Take reciprocal outer cutoff s uniform on [1,3], spectral probability q(ds)=ds/2, unit efficiency at the specified normalized admitted plane, zero chromatic displacement, and fixed registered physical square Q=[−1/2,1/2]^2. Consider either the known centered hard annulus,
\[
H_A(y)=\frac{H_c(y)+\rho^2 H_c(y/\rho)-2C_\rho(y)}{1-\rho^2},
\]
or the known centered quadrature-core pupil D_1+iβD_ρ with its normalized transfer
\[
H_Q(y)=\frac{H_c(y)+\beta^2\rho^2 H_c(y/\rho)}{1+\beta^2\rho^2}.
\]
Here H_c is the unit-cutoff normalized clear Airy transfer and C_ρ is the normalized mixed disk overlap, exactly ρ² for y≤(1−ρ)/2. In the second model β>0 is fixed and known. In either model let the supplied known ρ∈[1/4,1/2], comprising both sides and exact contact ρ_c=1/3. These are positive normalized physical incoherent kernels; no equivalence of entrance throughput across pupils is presumed.

Conditional sky source probabilities μ_s have arbitrary measurable spectral dependence, one common compact spatial support in a fixed radius R ball, and no per-color radiality requirement. For each selected normalized target row separately, suppose the central covariance has a fixed positive eigenvalue floor. The two principal targets are
\[
 \tau_0(s)=1,\qquad \tau_1(s)=s/2.
\]
Their integral against q is one. Write their true pre-optical selected mean m, raw second tensor T, and central covariance Σ=T−mm^\top. The reported normalized tensor shear is
\[
g(\Sigma)=\frac{(\Sigma_{11}-\Sigma_{22},\ 2\Sigma_{12})}
 {\operatorname{tr}\Sigma+2\sqrt{\det\Sigma}}.
\]
A physical common shear additionally requires the usual selected aggregate intrinsic isotropy and inverse-stretch support slack; otherwise this is a functional of the selected observed pre-optical tensor alone.

At each known real registered pose p an actual true incident is logged as untagged square HIT with probability Y(p), or true MISS with probability 1−Y(p). Use the original fixed bounded nonempty 2D fitting square D for n independent true incidents with iid uniform logged poses. For lower bounds allow any common causal policy choosing fresh predictable poses in one fixed compact allowed region containing D. An identical independent reference may be added to the lower pair, but no extra spectral source marks or measured Fourier ordinate are assumed. The calibrated kernel is supplied, not estimated. The held broad lower subprior admits a smooth centered radial f_0 with covariance μ_0 I, positive density on a smaller compact disk and strict spatial/tensor/pullback reserve, and sufficiently small smooth spatial trace-free perturbations there with arbitrary bounded measurable color coefficients.

Under these conditions separately for p=0 and p=1, there are c,C>0 and n_0 finite, uniform in the supplied ρ on the above compact interval (for quadrature fixed β), such that
\[
 c\exp[-C \log n/\log\log n]
 \ \le\ \mathcal R^*_{\rm causal}(n;\tau_p)
 \ \le\ \mathcal R^*_{\rm iid}(n;\tau_p)
 \ \le\ C\exp[-c \log n/\log\log n]+D_g/n \tag{1}
\]
for n≥n_0, where the risk is worst-class RMSE of the indicated selected normalized shear. The same subpower order holds for central covariance estimation with the corresponding bounded output diameter. Constants in the exponent are not matched. The lower is valid even if adaptive policy and estimator depend on the supplied ρ. In particular there is neither a loss of identifiability at contact for either target nor an algebraic-power rate uniformly on this broad class.

## 2. Exact central signed extraction of both rows

With inverse Fourier factor (2π)^−2, let W=hat(1_Q), F(k)=hat(Y)(k)/W(k) on the known nonzero aperture neighborhood. For a fixed real unit ray v use the common signed coordinate t and entire source transforms Φ_s(t)=∫exp(−it v·x) μ_s(dx). Define the *unnormalized* moment germs
\[
G_j(t)=\int s^j\Phi_s(t)q(ds).
\]
Their zeroth coefficients are known spectral moments; G_0(0)=1, G_1(0)=2 and G_3(0)=10.

Let h_c(z)=1−(4/π)∫_0^z sqrt(1−u²)du be the central clear analytic primitive. It satisfies h_c(−z)=2−h_c(z) and
\[
h_c(z)=1-\frac4\pi z+\frac2{3\pi}z^3+O(z^5).
\]
On both signed central intervals all terms are active and the mixed hard-annulus term is constant. In the present normalized pre-aperture convention their analytic signed continuations (with the *same* source factor Φ_s(t), not two conjugated scenes) are denoted F^+(t),F^−(t). Their arithmetic average and half-difference J(t) satisfy exactly
\[
 \frac{F^+(t)+F^-(t)}2=G_0(t),\qquad
 J(t):=\frac{F^+(t)-F^-(t)}2
       =-c_1 tG_1(t)+c_3t^3G_3(t)+O(t^5). \tag{2}
\]
The coefficients are known:
\[
\begin{array}{c|cc}
&c_1&c_3\\
\text{hard annulus}&(4/\pi)(1+\rho)/(1-\rho^2)
 &(2/(3\pi))(1+1/\rho)/(1-\rho^2)\\
\text{quadrature core}&(4/\pi)(1+\beta^2\rho)/(1+\beta^2\rho^2)
 &(2/(3\pi))(1+\beta^2/\rho)/(1+\beta^2\rho^2).
\end{array}
\]
In particular c_1 has uniform positive lower and finite upper bounds throughout the compact supplied ratio range. Equation (2) uses h_c(±ts), h_c(±ts/ρ) and, only for the hard annulus, the same saturated subtraction 2ρ², with the respective known normalization. The complex remainder is uniform on a fixed smaller disk under the compact support bound. No Fourier second moment of the physical Airy PSF has been assumed.

Let [t^j] denote the Taylor coefficient, not the jth derivative. Then
\[
G_1'(0)=-\frac{[t^2]J}{c_1},\qquad
G_1''(0)=-\frac{2}{c_1}\big([t^3]J-c_3G_3(0)\big). \tag{3}
\]
The known cubic *unit conditional mass* correction in (3) is essential; complete cubic morphology is not needed. G_0' and G_0'' come directly from the signed average. Since our Fourier sign is negative, the directional means and raw second moments are i G_p'(0)/G_p(0) and −G_p''(0)/G_p(0). Three rays e_1,e_2,(e_1+e_2)/sqrt(2) recover their vector and symmetric tensor. Center once after aggregating colors. These operations identify 1 and s throughout contact exactly, using neither an exposed nor hidden collar. The same algebra works for any fixed nonnegative normalized affine target a_0+a_1s, but (1)'s stated primary lower is for the two displayed monomials.

## 3. Actual fixed-iid upper and uniform constants

Use the raw-field portion of the independently reviewed reader sheet optics_airy_annular_near_contact_actual_iid_strongest_upper_self_contained_reader_proof_20261223.md, §§2–3, *stopping before any collar propagation*. Its relevant inputs and proof are as follows.

For a difference D_Y of two admitted actual raw HIT mean fields at the same supplied operator, the global Fourier support is |k|≤1 and |hat(D_Y)|≤2. Consequently all directional real derivatives satisfy sup|∂_v^j D_Y|≤C_0, uniformly in the two models and supplied ρ. If sup_D|D_Y|≤δ let B=log(1/δ), J= floor[B/(4 log B)] and R_sp=J/(4e). Translate to the center of a fixed inscribed ball of radius r_0>0 in D, removing its known Fourier phase later. Real Lagrange interpolation at J+1 equally spaced nodes on each ray across [−r_0,r_0] has nodal-error amplification at most [e(R_sp+r_0)/r_0]^J and derivative remainder bounded by C_0[e(R_sp+r_0)/(J+1)]^{J+1}. Thus for large B the true field difference on the radius-R_sp ball is at most C exp(−cJ).

On a guarded frequency tube, the compact signed flat-top proof turns this estimate into a guarded real Fourier error of the same stretched-log order. Explicitly use a tensor window w_M(p/R_sp) built from a fixed interval indicator smoothed by M uniform boxes of halfwidth b/M with a fixed b>0, chosen to be exactly one near zero and supported strictly inside the extrapolated ball. With M=m+3, its Fourier kernel K_M has signed moments through degree m−1 equal to those of a unit atom at zero, and ∫|k|^m|K_M(k)|dk≤C M²(C'M/R_sp)^m. This follows from the sinc^M product and the flat-top derivatives at zero. If the raw Fourier difference admits a uniformly bounded directional analytic tube of radius r_*>0 about the guarded points, local Taylor remainder and its global bounded real extension yield |hat(D_Y)(k−q)−P_{m−1}(q)|≤C(2|q|/r_*)^m for all real q. The killed moments then bound the window error by C M²(C'' M/(R_sp r_*))^m. Choose m proportional to R_sp with sufficiently small fixed proportionality; the windowed transform itself is bounded by C R_sp² exp(−cJ). Therefore on the guarded patch,
\[
 |\widehat{D_Y}(k)|\le C\exp[-cB/\log B]. \tag{4}
\]
This is a deterministic comparison of admitted fields, not added observations. The full cited proof supplies the same constants' permissible dependencies.

The necessary tube is uniform through contact for *both* pupils: fix a=1/1000 and the six signed intervals ±[a,2a] on the three rays. The nearest positive noncentral optical edge for either transfer is at least 1/12: inner-clear edge ρ/s≥1/12, and hard-annulus first mixed edge (1−ρ)/(2s)≥1/12. On a sufficiently small fixed complex directional neighborhood of these nonzero real frequencies, choose the radial square-root branch, retain active clear primitives (and saturated hard-annulus cross), and use compact source transform bounds. Known normalized optical coefficients and W are uniformly bounded, with an aperture floor on these real intervals. The no-cusp guard does not shrink or disappear when ρ reaches 1/3. The real bound (4) therefore applies to the corresponding physical signed pre-aperture values of F.

For each signed analytic primitive, transfer the real interval bound to the common disk |t|≤a/2 by the same reviewed scale-fixed real-segment complex interpolation: centered interval length a around ±3a/2, outer analytic disk radius 7a, output radius 2a. Both contours lie strictly below 1/12 in modulus. With j+1 equally spaced nodes and uniform holomorphic bound M_0, Lagrange amplification and the Cauchy contour remainder are bounded by ε(5e)^j+(7/5)M_0(5/13)^{j+1}, where ε is (4) divided by the aperture floor. Choosing j proportional to log(M_0/ε) retains a fixed positive power of ε. Thus both F^+ and F^− differences on the common disk are bounded by C exp[−cB/log B].

Cauchy estimates for coefficients of fixed orders 1,2,3, followed by (2)–(3), give the same deterministic modulus for normalized target directional first and second moments. Specifically the G_3(0) correction is *identical* in both admitted worlds; no error estimate for G_3 is required. Polarization gives the joint vector/tensor bound. The support bound controls centering error by 2R times mean error. On the compact selected SPD reserve the normalized tensor shear map is Lipschitz. We obtain sup-difference comparison
\[
\|\Delta\Sigma_{\tau_p}\|+\|\Delta g_{\tau_p}\|
 \le C\exp[-c B/\log B],\quad p=0,1, \tag{5}
\]
with constants uniform on the whole compact known ratio range. This argument nowhere performs complex propagation to a shrinking collar or divides by its gap.

For the actual iid data use the logged true mark 1{HIT}, zero on MISS, as a bounded Bernoulli outcome at each pose. Divide the fixed fitting square into m_n² equal bins with m_n asymptotic to (n/log n)^(1/4). The bin-occupancy lower n/(2m_n²) fails with probability at most m_n² exp(−n/(8m_n²)). Conditional on the bin assignments, the independent bounded marks have the appropriate bin means (or independent conditional means given exact poses); the union Hoeffding bound and the raw spatial Lipschitz bias O(1/m_n) give sup_D|hat(Y)−Y|≤r_n=C(log n/n)^(1/4) with failure ≤n^−2 after a fixed increase of C. No captured-only conditioning and no extra incidence is used.

At the supplied known optical state, select an admitted model with sup-distance to this finite-bin count mean within r_n of the infimum. A deterministic choice can be fixed for each of the finitely many incident-bin and HIT counts; the true admitted model ensures existence of the approximate fit. All output estimates remain within the bounded admitted target class. On the good event, truth and fit differ by at most 3r_n in actual raw means on D. Equation (5) applies to these two admitted fields, not to a presumed observed analytic continuation of the raw histogram. Since log(1/(3r_n))/loglog(1/(3r_n))≥c' log n/loglog n eventually, and the exceptional contribution to RMSE is at most target diameter D_g/n, this proves the iid upper in (1). The same proof applies to covariance. No dose threshold or leading exponent constant is optimized.

## 4. Actual adaptive lower for the always rows

This is a controlled specialization of the previously independently audited matching-cubic-tag spectral-polynomial obstruction, but now using only the actual untagged record and precisely each of the two always-identified targets.

Change variable to actual cutoff κ=1/s∈[a_0,1] with a_0=1/3; q_κ=1/(2κ²). Write τ_p(κ)=A_p κ^−p, where A_0=1 and A_1=1/2. For each integer m≥1 there is a real measurable b_m with |b_m|≤1,
\[
 \int_{a_0}^1 \kappa^j b_m(\kappa)d\kappa=0\quad(1≤j≤m),
 \qquad \int_{a_0}^1 b_m(\kappa)d\kappa≥c e^{-Cm}. \tag{6}
\]
For completeness quotient L¹ of this interval by span(κ,…,κ^m). For P=1−v, v in that finite span, P(0)=1. Select a point in each of m+1 intervals of length ℓ=(1−a_0)/(2(m+1)), separated by intervening gaps ℓ. Its value is bounded by ||P||₁/ℓ by the interval-average bound. Their mutual separations are at least |i−j|ℓ. Exterior Lagrange evaluation at zero gives 1≤||P||₁ ℓ^−1 2^m/(ℓ^m m!)≤||P||₁ exp(Cm)/c by m!≥(m/e)^m. The quotient norm has this positive lower bound. Its real supporting norm-one functional, extended via Hahn–Banach and represented in L∞, is b_m in (6). The chosen b_m is a source variation, not an observed spectral sample.

Choose one fixed centered even nonnegative unit-mass smooth compact bump χ supported in the positive disk of the baseline and T_s=∂_1²−∂_2² (a spatial spin operator; its subscript is not a spectral derivative). Perturb the actual sky conditional densities by
\[
 f_\kappa^\pm(x)
 = f_0(x)\pm\alpha\frac{\kappa^p b_m(\kappa)}{q_\kappa}\,T_s\chi(x). \tag{7}
\]
For p=0,1 the spectral multiplier is at most 2 in modulus. Choose fixed α>0 small enough to give f_κ^±≥f_0/2, the stipulated support reserve after any required inverse stretch, and positive selected tensor reserve for every m and both signs. Integration by parts preserves unit mass and zero centroid at every color. The selected central covariances are exactly
\[
 \Sigma_\pm=\mu_0 I
  \pm 2\alpha A_p\left(\int b_m\right)\operatorname{diag}(1,-1). \tag{8}
\]
They have equal trace, positive eigenvalues and exact gap at least c e^(−Cm). Their corresponding normalized shear gap inherits this bound (the common denominator for these two tensors is at most 4μ_0). A strictly slack intrinsic support prior admits the world-specific inverse determinant-one stretch giving isotropic selected aggregate in each world. This is not a proof on a per-color radial class.

For the supplied pupil transfer H_ρ in either model, |H_ρ|≤1 and its normalized cutoff scaling writes the true PSF for real κ>0 as
\[
 P_{\rho,\kappa}(x)=\frac{\kappa^2}{(2\pi)^2}
 \int_{|\xi|≤1}H_\rho(|\xi|) e^{i\kappa\xi\cdot x}d^2\xi .
\]
The quadrature notation suppresses its fixed supplied β. The actual signed square response to T_sχ at bounded pose z has the expansion
\[
 K(\kappa,z)=\frac{-\kappa^4}{(2\pi)^2}
 \int_{|\xi|≤1} H_\rho(|\xi|)(\xi_1^2-\xi_2^2)
 \int_{z+Q}\int\chi(x)e^{i\kappa\xi\cdot(y-x)}dx\,dy\,d^2\xi
 =\sum_{j≥0} A_j(z)\kappa^{j+4}.
\]
By fixed compact poses, square and bump, |A_j(z)|≤C M^j/j! uniformly in z and supplied ρ. This is an analytic Taylor envelope in cutoff for the actual signed response, not an actual intensity at complex cutoff. The κ⁴ factor follows from the scaling Jacobian and two spatial derivative integrations by parts.

The actual per-pose HIT difference is exactly 2α∫κ^p b_m K(κ,z)dκ, and the MISS difference is its negative. All powers through degree m are killed in (6); m sufficiently large leaves a factorial tail starting at j≥m−p−3. Because κ≤1, the fixed finite index shift is harmless: both raw probability differences are bounded by C_1(C_2/m)^m uniformly on the compact allowed pose region. This requires only the absolute OTF bound, so its constants need no contact gap.

The baseline positive HIT and MISS probabilities have uniform positive lower bounds over all allowed poses, κ∈[1/3,1], and supplied ρ∈[1/4,1/2], separately for each named calibrated pupil. Indeed every physical nonnegative unit PSF convolved with f_0 is real analytic (compact optical bandwidth) and cannot vanish identically on a nonempty open square or its open complement. The corresponding square integral depends continuously on p, κ and ρ (the known overlap transfer is continuous in these parameters, bounded and compactly supported; use its inverse Fourier integral on the bounded square). The compact ranges therefore give positive extrema for capture and its true complement. Integrate in the known spectrum and use f^±≥f_0/2 to retain half these floors in every perturbed world, including MISS since the spatial sources remain normalized. No lower-tail estimate from observed retained counts is used.

For two such raw Bernoulli laws at a common pose with floors ζ, log x≤x−1 gives KL bounded by Σ_categories(Δp_c)²/p_c^−. The uniform bound above is C(C_2/m)^{2m}. Under every common causal policy, the conditional pose law given the same previously recorded history is equal in the two worlds. The chain rule yields KL of the full n-incident transcripts ≤ C n(C_2/m)^{2m}; an identical independent reference or common independent policy seed contributes no additional KL. Choose m=ceil(log n/loglog n) for large n; then m log m=(1+o(1))log n, so this KL tends to zero uniformly. Pinsker gives TV ≤1/2 eventually. The nearer-target decision from any estimate has error radius at least half the true gap on a wrong decision. Its equal-prior error is ≥(1−TV)/2, so maximal RMSE is ≥one quarter of the gap from (8). With (6) this gives the lower in (1), uniform on the compact supplied optical range. By the inclusion of the iid policy into all causal policies the middle inequality is immediate.

The pair may depend on n and the target; it is not a fixed exact alias. This lower uses arbitrary color variation and actual bounded poses, not a shot-free optical or independently resolved spectral oracle. It does not imply the same lower for restricted finite-dimensional or strictly radial conditional-source classes without a separate admissible construction. The lower does not establish leading equality with (5), or absolute necessity of the chosen estimator's constants.

## 5. Cubic comparison: distinct exact and statistical results

For the normalized cubic row τ_3=s³/10, both named known pupils have the previously established broad-class exact threshold ρU<L (here ρ<1/3). Through contact/overlap the broad prior admitting the audited positive exact counterpairs has nonzero same-law target diameter; at each such fixed state the untagged minimax RMSE cannot vanish, at any n or causal pose policy. That is an exact-law result, unlike §4's close pairs.

On the strictly separated side put d=1/3−ρ>0 (the clear support gap, not chromatic shift). The independently reviewed *separate cubic* actual iid upper gives C exp[−c d^{3/2} log n/loglog n]+D_g/n, using the hidden-collar geometry for hard annulus and transparent physical collar for quadrature core. References: optics_airy_annular_near_contact_actual_iid_strongest_upper_self_contained_reader_proof_20261223.md; optics_quadrature_core_untagged_actual_iid_direct_physical_collar_gap_upper_20261223.md. Fixed β is required in the latter. For every fixed supplied separated state, a direct specialization of §4 using p=3 and A_3=1/10 gives the same subpower lower (κ³/q_κ is still ≤2 and the factorial index shift is fixed). Thus the separated cubic target has the same **fixed-state order**, but its established upper is not gap-uniform. The above lower places no new constraint on optimal joint closing-gap order or leading constants. Existing closing-gap moving-source count lower bounds and their e- or d-dependent necessity conditions remain distinct and are not altered by §4. At ρ=1/3 exact cubic ambiguity and always-row subpower estimation can coexist in the same untagged law.

One already audited direct calibrated matching HIT label makes the cubic target estimable through contact by applying the fixed central average to that actual row. Here the two always rows require **no** extra mark. This contrast is about actual source information and estimation, not the number of device reads or rank of a general optical instrument. No universal rate claim is made for all polynomial mixtures, log weights, unknown gain, arbitrary chromatic shift, another pupil, or external calibration. The same known total gain and normalized incidence convention are used within each comparison.

**Dependencies / review scope.** The inherited raw flat-top and signed segment constants, cubic separated bounds, and exact threshold are the previously audited named proofs. New parts for audit are the explicit normalized dual-pupil coefficient calculation (2)–(3), use of exactly the fixed central guarded proof through [1/4,1/2], true fixed-iid fit bookkeeping, and adaptive lower specialization (7)–(8) including uniform true probability floors. No source code, numerical check or simulation was produced or executed.
