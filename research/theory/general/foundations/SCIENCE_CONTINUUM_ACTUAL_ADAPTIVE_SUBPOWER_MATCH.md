# An adaptive finite-dose subpower lower for exact continuum Airy recovery

**Reviewed scope:** Actual causal full-record adaptive lower and same-class iid upper bracket exp[-Θ(log n/loglog n)] in two fixed explicitly admitted models: unit-gain d=0 ordinary, and η=1/κ,h=κ−1,d=0 on [1,2], τ=1. Same bounded pose domain containing open fitting square, known spectrum, strict compact positive aggregate-isotropic source prior. Z=H+T actual mark gives weighted mean E[K], not another photon. Constants not matched, no uniform continuum/real filter claim.

**Proposed analytic lower, subsequently independently reviewed.** This is a lower for full actual categorical pose records under any common adaptive policy, not just the derivative-moment proof method. It uses a fixed, known continuum spectrum and actual fixed square. In a unit-gain untagged example and in a particular model where one smooth calibrated tag is necessary and sufficient for exact target shear, the worst-case RMSE is at least \(c\exp[-C\log n/\log\log n]\). Together with a separately verified same-model upper, this matches the functional subpower scale up to constants, not an exact exponent or a universal lower for all spectral calibrations.

## Fixed optical and physical source model

Use one actual registered centered square \(Q\) translated to poses in a fixed bounded domain; the closure of the pose domain can be used for all uniform floors and bounds. Cutoffs are \(\kappa\in[1,2]\) in one fixed radian normalization with a fixed known continuous incident probability density bounded below on a positive-length interior interval, e.g. uniform. Target weighting is \(\tau=1\) relative to true incidence, and known chromatic displacement is zero. Conditional optics are normalized circular clear Airy. The two distinct experiments used below are:

* **Ordinary unit gain:** \(\eta=1\), HIT/MISS only. The target is exactly identified by the ordinary continuum near-DC moment under aggregate intrinsic tensor isotropy.
* **An actually needed one-tag example:** \(\eta(\kappa)=1/\kappa\), \(h(\kappa)=\kappa-1\), equivalent calibrated residual tag \(1-h\), and pooled MISS. Each true incident produces one categorical record. A calibration-compatible lossless label, conditional on cutoff, has no dependence on spatial origin or hit except for that cutoff; both branches share their actual spatial kernel and efficiency. The ordinary field is the coarsening. The untagged efficiency classification independently exhibits an exact target alias since \(a=\tau/\eta=\kappa\) is not reciprocal-affine in this model's admitted broad class. The one tag fixes that exact obstruction: \(a=1+h\), \(d=0\), so the weighted first and quadratic raw jets from these two rows recover the selected covariance. This exact sufficiency for this example needs no real cubic jet; broader weighted phase conditions are separate.

Select a strictly admissible aligned post-shear baseline probability \(f_0\) with compact support slack and a positive density floor on a small common disk, stable positive target covariance \(T_0\), and shear prior interior. Choose a fixed smooth compact centered radial probability bump \(\chi\) supported strictly inside that disk, and \(f_\star=(\partial_1^2-\partial_2^2)\chi\). The signed bump has zero mass, first moments, mixed moment and trace, and second matrix \(2\operatorname{diag}(1,-1)\). The physical profiles will be \(f_\kappa^\pm=f_0\pm t_0 b_m(\kappa) f_\star\) with one fixed sufficiently small \(t_0>0\). Since \(|b_m|\le1\), they are nonnegative with \(f^\pm_\kappa\ge f_0/2\), unit conditional masses, fixed uniform compact spatial support and the same centroids. The broad source prior allows independently varying conditional shapes; here the spectral coefficient is itself a real polynomial, not an artificial singular spectral law. Strict support and positive tensor reserves are retained uniformly for all \(m\).

## A smooth, bounded spectral moment null with nonzero target

In real \(L^2(\nu)\), let \(r_m=1-\Pi_{\mathcal P_m^0}1\), where \(\mathcal P_m^0=\operatorname{span}\{\kappa,\ldots,\kappa^m\}\). This positive-interval polynomial is uniquely defined, \(r_m(0)=1\) algebraically, and
\[
 \int r_m \kappa^j\,d\nu=0\quad(1\le j\le m),\qquad
 \int r_m\,d\nu=\int r_m^2\,d\nu .
\]
Let \(b_m=r_m/\|r_m\|_{\infty,[1,2]}\). A fixed actual inner spectral interval has a positive density floor. Expanding a degree-\(m\) polynomial in its rescaled Legendre basis there, Cauchy–Schwarz bounds coefficients by its \(L^2(\nu)\) norm and real evaluation on the whole fixed interval \([0,2]\) costs at most \(C e^{C m}\) by polynomial extrapolation. Applied at zero and then on the admitted interval, this gives
\[
 \|r_m\|_{L^2(\nu)}\ge c e^{-Cm},\qquad
 \|r_m\|_{\infty,[1,2]}\le C e^{Cm}\|r_m\|_{L^2(\nu)} .
\]
Thus \(\int b_m\ge c e^{-Cm}\). No cutoff at zero is observed; the evaluation there just certifies the target separation of a spectral polynomial supported on the real admitted interval.

The selected spin gap is \(8t_0\int b_m\,d\nu\), with trace and mean exactly fixed. It changes actual aligned reduced shear by at least a fixed multiple of that gap on the positive interior bracket, because the normalized spin-to-shear map is smooth and strictly monotone on this compact aligned submodel. To realize exact aggregate intrinsic isotropy, set \(S_\pm=T_\pm^{1/2}/(\det T_\pm)^{1/4}\) in each world and pull back **every** conditional physical profile by \(S_\pm^{-1}\). Each resulting aggregate intrinsic covariance is \((\det T_\pm)^{1/2}I\), and the assumed compact/support and positivity slack persists for the chosen small \(t_0\). No fixed intrinsic size, per-cutoff isotropy or individually radial intrinsic morphology is assumed.

## Actual pose law is exponentially closer than the parameter

For a detected branch with spectral function \(q\) (\(q=1\) in the ordinary experiment, \(q=h,1-h\) in the tagged one), define the response of the signed spatial bump to the actual true hit at pose \(x\). In radian Fourier convention, putting \(W=\widehat{\mathbf1_Q}/|Q|\) and changing variables from \(k\) to \(\kappa \xi\) on the Airy-disk support yields the real restriction of
\[
 L_{q,x}(z)=\frac{|Q|}{(2\pi)^2}\,z^2\,\eta(z)q(z)
    \int_{|\xi|\le1}H_1(|\xi|)\,
    W(z\xi)\widehat f_\star(z\xi)e^{iz\,x\cdot\xi}\,d\xi .
\]
The fixed \(H_1\) and unit disk are real, not an evaluation of an unphysical OTF at a complex radial cutoff. The factors \(W\) and \(\widehat\chi\) are entire transforms of compact measures; \(\widehat f_\star(z\xi)=z^2(\xi_2^2-\xi_1^2)\widehat\chi(z\xi)\). Thus \(L_{q,x}(z)=z^4\eta(z)q(z)\) times an entire exponential-type function, with a uniform growth bound \(C(1+|z|)^{C'}e^{C''|z|}\) for all \(x\) in the actual bounded pose domain. For unit gain this vanishes at zero; in the tagged example \(\eta(z)=1/z\), \(q=z-1\) or \(2-z\), so the pole is removable and it still vanishes at zero for **both branches**. No radial approximation to the square occurs. The true MISS response is the negative sum of the HIT changes, by true incidence normalization.

Cauchy on a complex cutoff circle of radius comparable to \(m\) gives a uniform degree-\(m\) Taylor remainder on the physically admitted \([1,2]\) of at most \(C(C_1/m)^m\), absorbing fixed polynomial factors. Since the constant Taylor term is zero, all Taylor terms through degree \(m\) cancel when integrated against \(b_m\,d\nu\). Therefore
\[
 \sup_x |p_{q,+}(x)-p_{q,-}(x)|\le C(C_1/m)^m
\]
for each actual detected branch, and also for the complementary pooled MISS with a differing fixed constant. These are bounds on the actual pose likelihood, not on a list of ordinary moments or chosen Fourier ordinates.

All true baseline hit-or-miss probabilities have uniform positive floors on the bounded pose domain. In detail, for compact possible source positions, cutoff interval and pose closure, the conditional positive normalized Airy hit probability for the actual square has a positive minimum and a maximum strictly below one: the Airy density is nonnegative and positive off its measure-zero rings, so the positive-area square and its complement each have positive mass, and the integrals are continuous on the compact domain. In the tagged example each known \(q\) has positive \(\nu\)-mean weighted by \(\eta\), hence each baseline tagged HIT floor is positive even though the tag probability vanishes at an endpoint. Pooled MISS also has a positive floor. Nonnegative efficiency and pointwise density domination \(f_\kappa^\pm\ge f_0/2\) transfer all these floors to both alternatives (including MISS, whose integrand is nonnegative).

## Adaptive minimax consequence and all-count convention

For a fixed history, the common causal pose-selection kernel (possibly randomized) adds no likelihood contrast. The categorical KL conditional on this pose is at most the sum of squared probability differences divided by the comparison-world category probabilities, hence uniformly at most \(C(C_1/m)^{2m}\). The KL chain gives
\[
 {\rm KL}(P_{+,n}\|P_{-,n})\le Cn(C_1/m)^{2m}
\]
for **any** such policy using \(n\) paid true incidents and the actual full available marks. An additional reference, if considered, must be an identical independent factor or identical conditional kernel; this theorem supplies none. Select \(m=\lceil\log n/\log\log n\rceil\) for \(n\ge n_0\) large enough. Then \(\log(Cn(C_1/m)^{2m})=-\log n+o(\log n)\); the KL is at most \(1/8\) for every sufficiently large \(n\). Pinsker gives TV at most \(1/4\). On the equal-prior two-world problem, classifying by the closer target to any estimator makes squared error at least \((\Delta g/2)^2\) on a wrong decision. Thus minimax RMSE is at least \(\Delta g\sqrt{(1-\mathrm{TV})/8}\), where \(\Delta g\ge c e^{-Cm}\). For \(n<n_0\), freeze the particular \(m(n_0)\) witness and use the same uniform chain bound; adjusting constants extends the statement to all \(n\ge1\) with the positive scale function
\[
 c\exp\!\left[-C\,\frac{\log(e+n)}{\log\log(e^e+n)}\right].
\]
No policy-dependent choice of optical geometry or dose is made; only the admissible hard sources vary with \(n\).

In the unit gain example, and in the exactly matched tagged efficiency example when its separately qualified existing upper is used, the sufficient iid upper is \(C'\exp[-c'\log n/\log\log n]\). Iid poses are allowed in the adaptive experiment, so the two bounds give the same logarithmic functional scale for these shared classes. They do not identify an exact constant inside that exponent, and the result does not transfer automatically to different tag/phase regularity, fixed finite cutoffs, field-growing poses, independently informative point or color truth, or tighter shape priors. This is an actual finite-sample lower for full records, unlike the earlier polynomial-dual budget obstruction. No computation, data or detector experiment.

**Optional fixed spectral-regularity reserve.** The bounded \(b_m\) polynomial need not have derivatives uniformly bounded in \(m\) as written. If a fixed finite spectral \(C^s\) budget is part of the prior and the constant baseline has strict slack, Markov on \([1,2]\) bounds its \(j\)th derivative by \(C_s m^{2j}\); replacing \(t_0\) by \(t_0 m^{-2s}\) keeps that budget and changes the lower only by a polynomial factor in \(m\), absorbed in \(\exp[-C m]\). A fixed bounded complex spectral neighborhood with a separately admitted analytic norm can similarly be handled by exponential polynomial extrapolation and an amplitude \(t_m=t_0 e^{-C m}\). Either attenuation only decreases KL and preserves the same leading subpower form. These are optional admissibility refinements, not claims for all morphology ties or rigid per-band priors.
