# Near log cross contact: fixed-order auxiliary Mellin-hull truncation gives actual moving-source count lower

**Archival status:** mathematical and physical-scope independent PASS; retain stated model, source prior, fixed-order or mask-family boundaries. No numerical execution or practical device claim.

**New analytic candidate for independent mathematical/physical audit.** Uses the independently accepted polynomial-Mellin equality construction, strengthened endpoint powers, and a single truncated strip of an auxiliary signed spectral cancellation hull. The actual admitted spectrum remains exactly the original fixed closed band; no photon is gained, taken or observed outside it. For every separately fixed cancellation order this gives a positive bounded actual pair with a small optical residual. No growing-order choice, common-in-order target gap, optimal rate, optical execution or hardware inference.

## 1. Fixed actual admitted experiment and statement

Fix 0<L<U, known uniform incident q(ds)=ds/(U−L) (or one fixed strictly positive continuous density q on [L,U] with normalized total), unit efficiency at the stipulated normalized admitted plane, zero chromatic displacement, and fixed registered square Q. The known normalized hard-annulus obstruction ratio approaches cross contact from the strict log-identifiable side:
\[
 \rho_*=(U-L)/(U+L),\quad \rho>\rho_*,\quad
 l=(1-\rho)/2,\ u=(1+\rho)/2,\quad \delta=\rho-\rho_*>0 .
\]
Restrict to a fixed sufficiently small compact right neighborhood of ρ_* within (0,1); its size can decrease for each proved fixed-order construction. The calibrated optical transfer is
\[
 H_\rho(y)=\{H_c(y)+\rho^2 H_c(y/\rho)-2C_\rho(y)\}/(1-\rho^2)
]
of the actual normalized hard pupil with clipped clear H_c and mixed overlap C_ρ. The actual cross collar is (l/L,u/U) of positive width d_c=(L+U)δ/(2LU). All genuine incident spectra remain q on the fixed [L,U]; the normalized budget is at the admitted plane, not equal upstream entrance area/power as ρ changes.

Let the fixed target τ(s)=a_0+a_1 log(s/L)>0, a_1≠0, ∫τ q=1. Fix one broad source prior of arbitrary measurable compact color conditionals, with a common strict spatial positivity reserve for bounded perturbations of a smooth radial baseline p_*, fixed support/tensor reserve, and no requirement of per-color radiality or all-order spectral flatness. It admits arbitrary spatially smooth compact perturbations that are sufficiently small in density and meet these physical reserves. If physical common shear is used, require the usual selected intrinsic aggregate isotropy and inverse-stretch support slack, not per-color isotropy. Otherwise estimate the normalized observed pre-optical selected covariance/shear functional. The class is fixed as ρ and n vary; it admits separately fixed higher finite derivative perturbations of the baseline with sufficiently small positive amplitudes.

At each true incident a known registered real square pose in a fixed compact allowed region yields one actual untagged HIT or true MISS. Permit arbitrary common causal fresh predictable pose policies knowing the supplied ρ, and count all n incidences. No source spectral label, complex/real Fourier observation or capture-conditioned count. An identical independent point reference, if separately supplied, gives no information between the two worlds.

**Claim.** For every separately fixed integer m≥1 there are constants δ_m>0, Δ_m>0, C_m<∞, all allowed to depend on m and the fixed model/prior but not on δ,n, such that for 0<δ≤δ_m the actual untagged broad-class minimax RMSE over bounded causal policies satisfies
\[
 \boxed{\displaystyle
  \mathcal R^*_{\rm causal}(n,\rho;\tau)
    \ge \frac{\Delta_m}{2\sqrt2}
       \exp[-C_m n\delta^{2m}/2] .}
 \tag{1}
\]
This implies uniform consistency along a strict-side sequence ρ_n→ρ_* requires n δ_n^{2m}→∞ for **every fixed** m (equivalently the same with d_{c,n}). The construction for each m is independent of n and no Δ_m or C_m uniformity in m is asserted. In particular no increasing m=m(n) argument is claimed. This strengthens the accepted fixed-equality-source near-contact necessary nδ²→∞. It is not an optimal or sufficient count criterion, and remains far from the separate conservative iid upper.

## 2. Auxiliary full signed optical null with an adjustable fixed endpoint vanishing order

Use exact Mellin notation and the accepted identities of optics_hard_annulus_log_cross_touching_positive_exact_alias_polynomial_syzygy_bounded_spectral_density_candidate_20261223.md. We restate the necessary parts so that the subsequent truncation uses the actual clipped kernels, not analytic continuations of their inactive branches.

Put θ=ρ², a=l², b=u², Q_v(v)=(v−a)(b−v) and D_v=v∂_v. To avoid ambiguity Q_v is a spectral polynomial, not the physical square. Let H^*(p) be the Mellin transform of physical H_c and C^*(p) that of physical C_ρ; for Re p>0 define
\[
 r_j(p)=\prod_{h=0}^{j-1}(p+2h+1)/(p+2h+4),\quad r_0=1,\quad
 D_j(p)=\int_l^u y^{p+2j}[-C_\rho'(y)]dy=(p+2j)C^*(p+2j).
\]
The clear relation is H^*(p+2j)=H^*(p) p r_j(p)/(p+2j); the cross derivative is the actual partial-interval chord expression −C_ρ'(y)=4√((u²−y²)(y²−l²))/(π y), zero elsewhere. All are the real clipped physical kernel Mellin identities.

For any real polynomial B(v) use the accepted polynomial clear-null family
\[
 \mathfrak A_B(p,v)
 =\theta(p+2D_v+1)(p+2D_v+3)B
 -(1+\theta)v(p+2D_v+4)(p+2D_v+3)B
 +v^2(p+2D_v+4)(p+2D_v+6)B.
\]
Writing its finite coefficients as A_{B,j}(p), both sums
\(\sum_j r_j A_{B,j}=0\) and \(\sum_j\theta^{j+1} r_j A_{B,j}=0\) follow termwise for B=v^n by the two consecutive r ratios; the three products have common factor r_n(p)(p+2n+1)(p+2n+3) and multipliers (θ,−(1+θ),1). The identities hold for any polynomial B, not only the original equality-specific degree. These are exact algebraic equalities.

For a separately fixed integer N≥7 choose
\[
 B_0(v)=Q_v(v)^N,\qquad B_1(v)=v Q_v(v)^N\mathcal N_\rho(v),
\]
where \mathcal N_ρ is exactly the accepted polynomial in the equality donor (equation (6) there, independent of N). For completeness, let P_2=4(v−1)(v−θ), P_1=8θ−14(1+θ)v+20v², P_0=3θ−12(1+θ)v+24v², A=vP_2, E=P_2+P_1. Then
\[
 \mathcal N_\rho=(v(A''-E')+P_0)Q_v^2+v(A'-E/2)Q_v Q_v'
       +\tfrac12 v A Q_v Q_v''-\tfrac14 v A (Q_v')^2 .
\]
Primes are v derivatives. These polynomials have fixed degree ≤6 for \mathcal N, coefficients continuous in supplied ρ. The original accepted identity for \mathcal T=\mathfrak A_B(0,v) acting on B is
\[
 \omega=(2/\pi)\sqrt{Q_v}/v,\qquad
 \mathcal T^*\omega=(2/\pi)\mathcal N_\rho/(v Q_v^{3/2}) .
\]
Its endpoint sign \mathcal N_ρ(b)=−b²P_2(b)(Q_v'(b))²/4>0 follows because θ<b<1 and a<b. Two integrations by parts for B_1 have no boundary terms (B_1 vanishes to order at least N at both endpoints). Therefore the equality donor's positivity computation now gives for every fixed N≥7
\[
 S_b(0):=\sum_j A_{B_1,j}(0)D_j(0)
    =\frac2\pi\int_a^b Q_v(v)^{N-3/2}\mathcal N_\rho(v)^2dv>0 .
\tag{2}
\]
This remains strictly positive at ρ_* and continuous in ρ on a fixed compact neighborhood: rescale v=a+(b−a)t to fixed t∈[0,1]; all parameters continuous and the integrand bounded/integrable for fixed N. At v=0 the polynomial B_0 has value (−ab)^N, so the constant coefficient of the clear-null vector is a_0^{spec}(0)=3θ(−ab)^N≠0. B_1 has factor v and the operator does not decrease a monomial degree, so b_0^{spec}(p)=0 for all p. These are coefficient evaluations of real polynomials, not absent-color physical source values.

Write a_j^{spec}=A_{B_0,j}, b_j^{spec}=A_{B_1,j}, S_a=∑a_j^{spec}D_j, S_b=∑b_j^{spec}D_j. All a_j,b_j have degree in p at most 2; the coefficient indices j stop at J_N≤2N+9 (deg B_0=2N, deg B_1≤2N+7, multiplication by v² adds at most two). Zero pad. Define
\[
 F_j(p)=(p+2j)[a_j^{spec}(p) S_b(p)-b_j^{spec}(p) S_a(p)] .
\]
The two clear Mellin identities and antisymmetry of the cross row give exactly
\[
 \sum_j H^*(p+2j)F_j(p)=0,\quad
 \sum_j\rho^{p+2j+2}H^*(p+2j)F_j(p)=0,\quad
 \sum_j C^*(p+2j)F_j(p)=0 \qquad(\Re p>0).
\tag{3}
\]
Thus all three actual physical overlap components cancel, not just a central germ. No computation or change of the accepted operator is used.

## 3. Uniform endpoint bound for one separately fixed N

The support of the cross derivative's real log pushforward density is the compact interval J_ρ=[−log u,−log l]. In coordinate w=−log y its density is η_ρ(w)=(4/π)√Q_v(e^{-2w}) on J_ρ, zero outside. Each D_j(p) is the bilateral Laplace transform of η_ρ(w)e^{-2jw}. Because B_0 and B_1 each contain Q_v^N and the Euler operator in \mathfrak A_B uses at most two v derivatives, every coefficient of each power of p in \mathfrak A_B(p,v) has factor Q_v^{N-2}. Consequently S_a,S_b are finite sums of monomials in p times Laplace transforms of densities of the form
\[
 \eta_\rho(w)Q_v(e^{-2w})^{N-2}P_\rho(e^{-2w})
\]
on J_ρ, zero outside, with polynomial P_ρ of fixed finite degree and coefficients continuous/bounded in ρ at fixed N. Division by the monic-up-to-fixed-leading-coefficient polynomial Q_v^{N-2} can be carried out algebraically on these divisible polynomials, and all such coefficients remain continuous in compact ρ. The shape near either endpoint is a smooth factor times positive one-sided distance ^(N−3/2), since Q_v(e^{-2w}) has distinct simple roots there.

For clarity the endpoint factors and their derivatives can be bounded uniformly in this compact ratio neighborhood for fixed N: a,b stay strictly positive and separated; w endpoints stay in a compact interval; at the upper endpoint w_ρ=−log l one has Q_v(e^{-2w})=(w_ρ−w)R_ρ(w) with R_ρ smooth and uniformly bounded above and below positively on a fixed-width interior endpoint neighborhood. Indeed e^{-2w}−a vanishes simply with nonzero slope and b−e^{-2w} stays positive there. The other endpoint is identical with reversed distance. Coefficients and derivatives of all finite polynomial factors are bounded there; the smooth positive factor to power N−3/2 has bounded derivatives of fixed orders up to five. Thus derivatives of the displayed density through order five obey
\[
 |\partial_w^r f_{density,\rho}(w)|≤C_N\operatorname{dist}(w,\partial J_\rho)^{N-3/2-r},\qquad 0≤r≤5
\]
near either endpoint, uniformly for ρ in the fixed compact neighborhood. In the remaining compact interior they are uniformly bounded. Since N≥7, exponent N−3/2>5, the first five derivatives extend continuously by zero with no boundary atoms or distributional jump terms.

In F_j(p) the prefactor p+2j has degree1, the two external a_j,b_j degree≤2, and S_a,S_b involve at most p² on their densities. Thus F_j is the actual bilateral Laplace transform of a bounded continuous real linear combination of at most five ordinary derivatives of the displayed densities, with support exactly contained in J_ρ. Denote these spectral functions by \mathcal G_{j,ρ}(w), zero off J_ρ. Multiplication by p corresponds to ordinary derivative by compact integration by parts, since all needed boundary terms vanish. Hence
\[
 |\mathcal G_{j,\rho}(w)|≤C_N\operatorname{dist}(w,\partial J_\rho)^{N-13/2}
\tag{4}
\]
near both endpoints, uniformly for fixed N over all finite j; their whole support supnorm is uniformly bounded. The exponent is at least 1/2. This is a fixed-order endpoint estimate on actual ordinary coefficient functions, not a claim of arbitrary-order flatness or bounded coefficients uniform in N.

## 4. Translate the auxiliary hull and trim one narrow signed strip

Translate every \mathcal G_{j,ρ} by the same known amount t_ρ=log L+log u. Its log support is then [log L,log U_ρ] where
\[
 U_\rho=L u/l,\qquad
 e_\rho:=\log(U_\rho/U)=\log(u/l)-\log(U/L)>0 .
\]
At ρ=ρ_* this equals U; at ρ>ρ_* the log hull exceeds the **actual fixed band** on the upper end only. Derivative d/dρ log(u/l)=2/(1−ρ²) is positive bounded on the compact ratio neighborhood. Thus cδ≤e_ρ≤Cδ for ρ close to ρ_*; U_ρ stays in one fixed compact interval. Define
\[
 g_{j,\rho}(w)=\mathcal G_{j,\rho}(w-t_\rho),\quad
 f_{j,\rho}(s)=s^{2j-1}g_{j,\rho}(\log s),
 \quad\mathcal F_\rho(s,z)=\sum_{j=0}^{J_N}z^j f_{j,\rho}(s).
\]
This is an **auxiliary signed coefficient function on [L,U_ρ]**, not an admitted incident spectrum. Its Mellin relation is ∫_L^{U_ρ}s^{−p−2j}f_j(s)ds=e^(−pt_ρ)F_j(p). The common translation preserves (3). As in the dual-reviewed equality proof, Fubini and the actual Mellin scaling y=rs show that for each physical clipped real component K at this supplied ρ,
\[
 \int_L^{U_\rho} K(rs)\mathcal F_\rho(s,r^2)ds=0\qquad\forall r\ge0.
\]
These integrals are bounded continuous in r and compactly upper-supported since L>0; Mellin uniqueness follows by real Fourier uniqueness on a fixed positive vertical line. In particular for the normalized physical annulus H_ρ its full auxiliary signed cancellation is exactly zero.

The actual signed source perturbation will be defined **only on [L,U]**. Restrict the coefficient functions to this band and use the omitted auxiliary strip (U,U_ρ] solely to express the residual:
\[
 \int_L^U H_\rho(rs)\mathcal F_\rho(s,r^2)ds
 =-\int_U^{U_\rho}H_\rho(rs)\mathcal F_\rho(s,r^2)ds. \tag{5}
\]
For r>1/L both sides are zero by the normalized physical optical support; for r≤1/L all powers r^{2j} are bounded constants at this separately fixed N. In log coordinates the upper strip is [log U,log U_ρ], width e_ρ. Equation (4), the bounded factors s^{2j} in f_j(s)ds=s^{2j}g_j(w)dw, and |H_ρ|≤1 give
\[
 \sup_{r\ge0}\left|\int_L^U H_\rho(rs)\mathcal F_\rho(s,r^2)ds\right|
 ≤ C_N\int_0^{e_\rho} t^{N-13/2}dt
 ≤ C_N'\delta^{N-11/2}. \tag{6}
\]
Similarly every auxiliary upper-strip integral of f_j multiplied by any fixed bounded continuous weight on the enlarged compact support is O_N(δ^{N−11/2}). Both estimates are uniform small δ for this fixed N. No photon, spectral probability, shape source, or measured category is supplied outside [L,U]. In particular the extended signed null does not imply a physical spectrum with support U_ρ is shared by either actual world.

## 5. Nonzero actual target gap survives restriction; genuine positive conditional sources

The j=0 Mellin transform obeys F_0(0)=0 and F_0'(0)=a_0^{spec}(0)S_b(0)≠0 using b_0^{spec}=0. Translation leaves this derivative unchanged because F_0(0)=0. It follows by differentiation at p=0 on the compact auxiliary hull that
\[
 \int_L^{U_\rho}f_{0,\rho}(s)ds=0,\qquad
 \int_L^{U_\rho}\log(s/L) f_{0,\rho}(s)ds
 =-3\theta(-ab)^N S_b(0).
\]
For N fixed its magnitude is continuous and strictly positive in a neighborhood of the equality ratio by (2). The known τ formula extends as a bounded affine-log function to the slightly enlarged compact bracket, without any assumption that it is normalized or an admitted target outside [L,U]. Therefore
\[
 \int_L^U\tau(s)f_{0,\rho}(s)ds
 =-a_1\,3\theta(-ab)^N S_b(0)+O_N(\delta^{N-11/2}).
\tag{7}
\]
Since a_1≠0, this is bounded away from zero in magnitude by a positive constant for sufficiently small δ (depending on N). This target retention is critical: an arbitrarily high endpoint decay alone would not imply a nonvanishing target gap.

Use one fixed smooth centered radial unit bump χ of compact support within the strictly positive inner disk of the common compact radial baseline p_*, and T=∂_1²−∂_2². At each supplied ratio define the actual conditional densities for s∈[L,U] only,
\[
 u^{(N)}_{\rho,\pm}(s,x)
 =p_*(x)\pm\alpha_N q(s)^{-1}
    \sum_{j=0}^{J_N} f_{j,\rho}(s)(-\Delta_x)^jT\chi(x).
\tag{8}
\]
Uniform supnorms for fixed N follow from §3 and bounded positive s. The actual q is bounded away zero, the finitely many spatial derivatives are bounded on the fixed positive baseline reserve, and α_N can be chosen one fixed strictly positive scalar sufficiently small, independently of small δ,n. Both densities then satisfy u_±≥p_*/2 and the stated strict physical support/tensor reserves at every admitted color and nearby supplied ratio. All derivative perturbations have exactly zero mass and centroid by compact integration by parts, so both are genuine normalized centered unit conditionals. No requirement of vanishing outside-spectral endpoint jets is assumed; restriction of a bounded continuous coefficient to the closed admitted strip is allowed. The common class in §1 admits such finite perturbations. Although α_N can decrease as N increases, it never decreases with δ or n in this fixed-order construction.

Every j≥1 spatial summand is of order at least four, so only j=0 contributes the selected second tensor. With the baseline covariance μ_0 I, (7) gives
\[
 \Sigma_\pm(\rho)=\mu_0 I
     \pm2\alpha_N\left(\int_L^U\tau(s) f_{0,\rho}(s)ds\right)
                    \operatorname{diag}(1,-1).
\]
They have unchanged trace, zero actual selected centroid, positive eigenvalues and selected covariance/shear distance at least Δ_N>0 independent of sufficiently small δ. The normalized shear denominator is bounded above by 4μ_0 in this trace-preserving pair. If interpreted as physical shear, each world uses the corresponding inverse determinant-one stretch with the stipulated selected intrinsic isotropy and strict support margins; all color-specific masses remain valid. This is a moving-source pair as ρ changes with a uniform target gap for the **fixed** N, not a claim of an arbitrary-order uniformly nonzero gap or of admissibility on a spectrally flat or per-color radial restricted prior.

## 6. Actual square probability residual, true floors, causal KL and count lower

At the same supplied calibrated ρ for both worlds, their actual pre-aperture Fourier difference is
\[
 \Delta F_\rho(k)=2\alpha_N\widehat{T\chi}(k)
      \int_L^U H_\rho(|k|s)\mathcal F_\rho(s,|k|^2)ds.
\]
The compact bumps have bounded Fourier transforms on |k|≤1/L, and the difference is supported there by the physical transfer cutoff. By (6), |ΔF_ρ(k)|≤C_N δ^{N-11/2} uniformly. Actual square raw HIT mean Fourier transform multiplies by W(k)=\widehat{1_Q}(k), with |W|≤|Q|. Bounded support and inverse Fourier integration therefore give the actual probability bound
\[
 \sup_{p\in\mathbb R^2}|Y_{\rho,+}(p)-Y_{\rho,-}(p)|
        ≤C_N'\delta^{N-11/2}. \tag{9}
\]
Actual true MISS difference is its negative. No direct Fourier observations or separately observed clear/cross components are introduced.

For the common baseline p_*, at every real admitted s, supplied ρ in the fixed compact neighborhood and bounded allowed pose, the physical normalized nonnegative Airy intensity convolved with p_* is real analytic, nonzero and integrates to one. Both the interior of the actual square and its nonempty open complement therefore have strictly positive mass. The corresponding square probability is continuous in s,ρ,p by compact inverse Fourier integration, continuous normalized overlaps, and fixed translated-square domain; compactness gives uniform positive conditional HIT and genuine MISS floors. Known q integration preserves the floors. Both actual worlds (8) dominate half the baseline per color, with unit masses, hence retain half these floors uniformly in small δ for fixed N. No conditioning on captured photons or outside-band source leakage enters this probability argument.

For the two actual Bernoulli laws at a common pose, log x≤x−1 gives KL≤Σ_{H,M}(Δp)^2/p^-≤C_N δ^{2N-11}. Under any common causal policy using observed history and the same supplied known ratio, the next pose distribution given a common history is identical, and the mark is the next fresh true incident. The actual full n-incident chain KL therefore satisfies
\[
 D_{KL}(\mathbb P_{+,n,\rho}\|\mathbb P_{-,n,\rho})
       ≤ C_N n\delta^{2N-11}.
\]
An identical independent point law contributes zero KL. The two source worlds, their fixed actual incident spectrum and the calibrated state are the ones in (8), not the auxiliary full spectral hull.

For the two true target values at distance ≥Δ_N, any broad minimax RMSE dominates the equal-prior pair Bayes RMSE. The posterior mean minimal squared risk is at least Δ_N²(1−TV)/4 (exact triangular-discrimination posterior calculation, or the held fixed-pair near-contact proof). For transcript KL K, Hellinger affinity A≥exp(−K/2) by Jensen and TV≤√(1−A²), so 1−TV≥exp(−K)/2. Consequently
\[
 \mathcal R^*_{\rm causal}(n,\rho;\tau)
 \ge \frac{\Delta_N}{2\sqrt2}\exp[-C_N n\delta^{2N-11}/2].
\tag{10}
\]
This stronger exponent is supplied separately for each fixed N. For any prescribed integer m≥1 choose N=m+6≥7; 2N−11=2m+1≥2m. Shrink δ_m≤1, so (10) implies (1). Each such choice has a fixed Δ_m,δ_m,C_m positive finite as described, not constants independent of m.

Thus for a sequence δ_n→0, consistency across the same broad conditional-source prior would require nδ_n^{2m}→∞ for every fixed m: if one such product is bounded on a subsequence, its separately fixed source families (8) give a strictly positive minimax lower there. Equivalently log(1/δ_n)=o(log n) is necessary (all fixed m products diverge iff this ratio tends zero). This excludes every fixed algebraically shrinking contact-distance sequence despite exact identifiability at each strictly positive collar. It does not prove any particular subpolynomial gap sufficient or a combined quantitative lower at a growing N. The actual constants depend on high finite derivative order/positivity scales; no uniform analytic spectral class or all-order smoothness envelope is claimed to admit these families. The independently proposed conservative iid upper at d loglog n→∞ (pending its own review) and the exact matching-tag richer law remain distinct.

**Dependencies and new audit questions.** Equality polynomial family, operator transpose/positivity and Mellin-to-physical null: optics_hard_annulus_log_cross_touching_positive_exact_alias_polynomial_syzygy_bounded_spectral_density_candidate_20261223.md (independent math/physical PASS). Fixed equality-pair posterior/true-floor count logic: optics_hard_annulus_log_near_cross_contact_fixed_equality_pair_actual_count_necessary_gap_dose_20261223.md (dual PASS). New claims for independent review: increase B_0,B_1 endpoint power for any separately fixed N preserving all accepted algebraic identities, uniform bounded derivatives at spectral hull endpoint, auxiliary cancellation/truncation with fixed actual [L,U] and q only, target retention and positive common-source reserve, actual H/M uniform residual and causal KL. No optical or numerical execution, varying-bandwidth result, spectral outside signal, uniform-in-order prior, stronger necessary combined rate, or hardware assertion.
