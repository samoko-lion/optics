> Archived author-only theorem with independent static PASS; candidate wording preserved. No new run or device validation.

> Copy guards from audit: choose χ nonnegative of unit L1 norm for the literal C_Q bound, and require nonzero aperture reserve on |k|≤2r_Q.

# Explicit spectral and spatial scales in the matched-tag subpower bounds

**Conditional mathematical refinement, pending independent review.** Keep the actual same-kernel true-incidence matching-tag experiment and broad compact source class. This extends the spectral-annihilation lower calculation to expose its dependence on the inverse-cutoff bandwidth and the fixed spatial extent, and checks the uniformity of the inherited guarded upper through a **fixed known** annular threshold. No fitted leading constant, universal tag-design rate, changing-band theorem, numerical run, or practical device claim.

## 1. Fixed bandwidth and calibrated geometry

Let uniform reciprocal outer cutoff \(s\in[L,U]\), \(0<L<U\), with unit efficiency at the declared normalized incidence plane. Write actual cutoff \(\kappa=1/s\), endpoints \(\kappa_- =1/U,\ \kappa_+=1/L\), and the dimensionless inverse-band ratio
\[
 a=\kappa_-/\kappa_+=L/U\in(0,1).
\]
The density in \(\kappa\) is \(q_\kappa=1/[(U-L)\kappa^2]\). Use the exact calibrated color-only conditional-HIT tag \(h(s)=s^3/(2U^3)\) and normalized target \(\tau(s)=A s^3\), \(A=4(U-L)/(U^4-L^4)\), as in the previous matching-tag rule. Its actual prewindow mass is
\[
 m_T=(1+a+a^2+a^3)/8\in[1/8,1/2],
\]
and \(h/m_T=\tau\) relative to the admitted \(s\)-law. Thus ideal normalized target matching here does not presume a vanishing tag mass.

The hard-annulus pupil ratio is known and in a fixed compact interval \(I_\rho=[\rho_{\min},\rho_{\max}]\subset(0,1)\) containing the contact value \(\rho_c=a\) if one wants a through-threshold comparison. Actual square apertures, known registration, poses and fresh unit incidents with tagged HIT/other HIT/true pooled MISS are unchanged. The broad source class contains a common fixed centered positive radial baseline with strict compact-support, spatial perturbation, positive selected tensor and physical pullback reserves, and admits arbitrary bounded measurable color spin coefficients. Let the allowed spatial pose closure lie in a radius-\(P\) ball; the physical square has fixed area \(|Q|\) and corner radius \(Q_*\); the compact unit derivative bump \(\chi\) lies in radius \(R_\chi\) within the reserve. Set
\[
 \Lambda=\kappa_+(P+Q_*+R_\chi).
\]
This is a dimensionless bound on the Fourier phase in the actual response integral. All geometry, bandwidth, pupil interval and reserves are fixed in the following asymptotics.

## 2. Explicit inverse-band spectral separation exponent

Scale \(x=\kappa/\kappa_+\in[a,1]\). Let \(V_m=\operatorname{span}(x,\dots,x^m)\) and \(D_m=\operatorname{dist}_{L^1([a,1])}(1,V_m)\). Define
\[
 \gamma(a)=\operatorname{arcosh}\frac{1+a}{1-a}
           =\log\frac{1+\sqrt a}{1-\sqrt a}.
\]
There is the sharper two-sided spectral approximation bound
\[
 \frac{1-a}{8m^2}e^{-m\gamma(a)}
      \le D_m\le 2(1-a)e^{-m\gamma(a)},\qquad m\ge1.
\]
To verify it, a residual polynomial \(P=1-v\) has degree at most \(m\) and \(P(0)=1\). Map \([a,1]\) to \([-1,1]\) affinely; the exterior point zero maps to \(-(1+a)/(1-a)\). If a real polynomial has supremum \(M\) on this interval, its absolute value at that exterior point is at most \(M T_m((1+a)/(1-a))\). Indeed otherwise a multiple of the polynomial with smaller than unit sup that equals the Chebyshev polynomial at the exterior point, subtracted from the latter, would have at least \(m\) interior alternating-sign roots plus the exterior root, a degree contradiction. Here \(T_m(\cosh\gamma)=\cosh(m\gamma)\le e^{m\gamma}\), so \(M\ge e^{-m\gamma}\). By the standard Markov derivative bound after interval rescaling, \(\|P'\|_\infty\le 2m^2 M/(1-a)\). On at least one adjacent interval of length \((1-a)/(4m^2)\) from a maximizing point one has \(|P|\ge M/2\). This proves the lower bound on its \(L^1\) norm and hence on the distance. The upper follows by taking the affinely mapped Chebyshev residual divided by its exterior value, so its value at zero is one and its sup is at most \(2e^{-m\gamma}\).

By real \(L^1/L^\infty\) dual separation (as in the previous tagged lower), choose a measurable \(|b_m(x)|\le1\) annihilating \(x^j\) for \(j=1,\dots,m\), with \(\int_a^1 b_m dx=D_m>0\). In particular the spectral pairing exponent in this *specific* power-annihilation family is \(\gamma(a)\), up to polynomial factors, not an unspecified \(e^{-Cm}\). As the fixed bandwidth narrows (\(a\uparrow1\)), \(\gamma(a)\sim\log[4/(1-a)]\); as it broadens toward \(a=0\), \(\gamma(a)\sim2\sqrt a\). These are just statements about this spectral quotient and do not establish changing-band optical estimation asymptotics.

## 3. Actual pair and phase-cutoff scale, with an explicit finite-order lower

Let \(T=\partial_1^2-\partial_2^2\). Use the same unit compact even \(\chi\) and perturb each positive conditional density by
\[
 f^\pm_\kappa=f_0\pm\alpha\,\frac{x^3 b_m(x)}{\kappa_+q_\kappa(\kappa)}\,T\chi,\qquad x=\kappa/\kappa_+.
\]
The scalar color coefficient is bounded in magnitude by \((U-L)\kappa_+=(1-a)/a\). Thus a single positive fixed amplitude \(\alpha\) depending on the fixed bracket and common baseline/spatial derivative reserve, but not on \(m\) or \(\rho\), ensures \(f^\pm_\kappa\ge f_0/2\), unit conditional mass and zero centroid. Choose it also to maintain the selected tensor and inverse-pullback margins. This is a constant rescaling of the previous spectral perturbation mechanism, not a new source measurement.

The selected spin pairing is \(A\kappa_+^{-3}\int_a^1 b_m dx\) before the common spatial spin tensor and amplitude. Here \(A\kappa_+^{-3}=4a^3/(1+a+a^2+a^3)>0\). The resulting normalized reduced shear gap is at least
\[
 c_{\rm amp}\frac{1-a}{m^2}\,e^{-m\gamma(a)}
\]
with positive fixed \(c_{\rm amp}\) depending on the amplitude, spatial tensor reserve and normalized target factor. For instance for baseline covariance \(\mu_0 I\), the signed selected raw spin amount is \(2\alpha A\kappa_+^{-3}\int b_m\), and the reduced shear gap is at least this quantity divided by \(\mu_0\). The previous radial positive baseline/trace-free gap argument provides the physical selected-isotropy pullbacks.

From the actual normalized-scale annular inverse Fourier integral and spin integration by parts, the signed capture kernel at a real permitted pose has
\[
 K(\kappa,p)=\frac{-\kappa^4}{(2\pi)^2}
 \int_{|\xi|\le1}H_\rho(|\xi|)(\xi_1^2-\xi_2^2)
              \int_{p+Q}\int\chi(u)e^{i\kappa\,\xi\cdot(y-u)}du\,dy\,d^2\xi .
\]
Its power series in \(x\) after \(\kappa=\kappa_+x\) has factor \(\kappa_+^4x^4\) and coefficient absolute bounds \(C_Q\Lambda^j/j!\), where \(C_Q=|Q|/(4\pi)\) is a safe common bound from \(|H_\rho|\le1\), \(|\xi_1^2-\xi_2^2|\le1\), unit bump mass and the unit integration disk area. These bounds are uniform in \(\rho\), actual bounded pose and admissible real frequency range.

The all-HIT perturbation is \(2\alpha\int_a^1 x^3 b_m(x)K(\kappa_+ x,p)dx\). The tagged-HIT perturbation is \(2\alpha(a^3/2)\int b_m(x)K(\kappa_+x,p)dx\), since \(h=(a^3/2)x^{-3}\). Other HIT and MISS follow by subtraction. Orthogonality kills every power up to \(m\); the maximum true categorical contrast at any permissible pose is bounded by
\[
 C_{\rm raw} \sum_{j\ge m-6}\frac{\Lambda^j}{j!},\qquad
 C_{\rm raw}=4\alpha C_Q\kappa_+^4(1-a)
\]
for \(m\ge7\). This is a safe upper for all three rows, not an asserted exact value of the probabilities. If \(j_0=m-6\) and \(j_0+1\ge2\Lambda\), the sum is at most \(2(\exp(1)\Lambda/j_0)^{j_0}\).

The three-category actual baseline floor is uniform over \(\rho\in I_\rho\), admitted \(\kappa\) and bounded poses: physical normalized annular intensity varies continuously in these calibrated parameters by its bounded compact normalized Fourier-scale representation and the continuous disk overlaps, and remains nonnegative, nonzero and real analytic. The actual square capture and complement are strictly positive everywhere for the baseline, and the same holds for its actual tagged/other HITs since the two fixed probabilities are positive throughout this compact color bracket. Taking the compact minimum, and using \(f^\pm\ge f_0/2\), gives one actual categorical lower bound \(\zeta>0\), which can depend on the fixed bracket, pupil and spatial geometry. No entrance-pupil flux guarantee follows from this normalized floor.

The same true categorical KL bound and common-history chain rule as in the previous lower therefore guarantee KL at most \(1/2\) whenever
\[
 j_0+1\ge2\Lambda,\quad j_0>0,\qquad
 2j_0\log\frac{j_0}{\exp(1)\Lambda}
 \ \ge\ \log\frac{24 n C_{\rm raw}^2}{\zeta}.
\]
Indeed KL is at most \(3nC_{\rm raw}^2/\zeta\) times the squared tail. The displayed conditions use the exact fixed compact phase scale \(\Lambda\) and actual categorical floor; they are not a computed practical order or photon dose. The same two-point squared-risk argument consequently gives
\[
 \mathcal R^\star(n;\rho)\ge
 c_{\rm amp}'\,\frac{1-a}{m^2}e^{-m\gamma(a)}
\]
for any such \(m\), in the actual bounded fresh causal experiment with the same matching tag. Here \(\mathcal R^\star\) is the minimax RMSE over common-history policies and estimators and the declared broad source prior.

For fixed bracket/geometry/floors, \(m=\lceil(1+\epsilon)\log n/(2\log\log n)\rceil+6\) meets the conditions eventually for every fixed \(\epsilon>0\). In particular the lower bound supplies the candidate **one-sided** leading-exponent ceiling
\[
 \limsup_{n\to\infty}\ \sup_{\rho\in I_\rho}
 \frac{\log(1/\mathcal R^\star(n;\rho))\log\log n}{\log n}
 \ \le\ \gamma(a)/2.
\]
This follows by taking those fixed \(\epsilon\)'s down to zero after the limit; no varying-order amplitude choice is omitted. The spatial support and pose extent occur in \(\Lambda\) and the onset/floor/amplitude constants, not in this particular fixed-geometry leading quotient bound. This is not an equality for the minimax leading constant: the power-annihilation family is only one valid lower construction.

## 4. Uniform upper scale and its guarded-domain dependence

Use the independently reviewed actual matching-tag upper and standalone hard-annulus raw flat-top/central interpolation proof. The fixed signed near-DC estimate can be made uniform across \(I_\rho\), including contact, without invoking the hidden collar. Let
\[
 c_{\rm edge}=\min(\rho_{\min},(1-\rho_{\max})/2)>0,\quad
 a_g=\min(\kappa_-c_{\rm edge}/100,\ r_Q),\quad r_*=a_g/4 ,
\]
where \(r_Q>0\) is a fixed small known aperture reserve so the square Fourier factor stays nonzero on the real frequencies \(\pm[a_g,2a_g]\). The first physical clear/mixed edge is at least \(\kappa_-c_{\rm edge}\). On a complex directional disk \(|z|\le r_*\) about any of these real frequency points \(k\), the radial branch exists: \(|(k+zu)\cdot(k+zu)-|k|^2|\le2|k||z|+|z|^2\le(9/16)|k|^2\) for any real unit \(u\). Its square-root magnitude is at most \(5|k|/4\le 5a_g/2\). Thus every inner or outer analytic clear argument remains safely within \(|y|<1\), and the local mixed term is its constant known saturated branch. The same bounds with a slightly smaller complex vector neighborhood justify the full Taylor polynomial used in the guarded flat-top proof. Conditional compact source transforms contribute a tube bound of the form \(C\exp[r_*(R_{\rm src}+Q_*+|p_0|)]\) (enlarge constants for the full complex tube), where \(p_0\) is the fixed center used to shift the fitting patch. The aperture and uniform ratio-dependent known optical terms have finite common bounds. This is an a priori majorant, not data.

For the audited moving flat-top sequence the global guarded Taylor remainder can use \(C(2/r_*)^m|q|^m\), with the compact-tube bound in \(C\). The generous inherited absolute-moment estimate then gives a window remainder \(C M^2(C' M/(r_*R_{\rm sp}))^m\) with \(M=m+3\), where \(R_{\rm sp}\) is the extrapolated spatial radius. Choose \(m=\lfloor c_1 r_*R_{\rm sp}\rfloor\) with fixed sufficiently small absolute \(c_1>0\); for large enough \(R_{\rm sp}\) this gives an exponential \(C\exp(-c_2 r_*R_{\rm sp})\). Real-ray raw spatial extrapolation from the actual fitting ball has \(R_{\rm sp}\) proportional to \((B/\log B)/\kappa_+\), \(B=\log(1/\delta)\), and its own exponential-bound rate in \(B/\log B\). Thus the conservative guarded Fourier exponent coefficient can be taken to have the form of a sufficiently small universal factor times \(\min(1,r_*/\kappa_+)\) for sufficiently large \(B\), with fixed guard/mass/support/pose dependent prefactor and onset. This is a sufficient coefficient scaling for this proof, not optimal.

The fixed signed real segment interpolation uses interval width \(a_g\) and the same relative disk geometry (centers \(\pm3a_g/2\), outer \(7a_g\), output \(2a_g\)); these stay strictly before the first optical edge. Its Hölder exponent is fixed independent of \(a_g\) by rescaling. The exact signed matching-tag average has uniform nonzero \(1-\rho^2\) and fixed known \(m_T\). Fixed-order Cauchy on a disk of radius proportional to \(a_g\) adds a prefactor depending on \(a_g^{-1}\), mass and positive tensor reserve, not a shrinking-contact exponent. Therefore the already audited actual iid count proof yields a conservative upper of form
\[
 \mathcal R_{\rm iid}(n;\rho)\le
 C_{\rm prior}\exp[-c_{\rm suff}\log n/\log\log n]+D_g/n,
 \qquad c_{\rm suff}=c_{\rm abs}\min(1,r_*/\kappa_+)
\]
for a sufficiently small fixed factor \(c_{\rm abs}>0\), with the prefactor/onset dependent on the fixed guards and all known geometry. The explicit actual bin feasible-fit concentration is unchanged. No practical numerical value of \(c_{\rm abs}\) or the count has been evaluated in this note. In particular this construction loses factors when the fixed protected small-frequency interval is very small relative to the outer bandwidth.

Both the lower and upper order bounds are therefore uniform across a fixed compact calibrated \(\rho\)-interval through \(\rho=L/U\), under the same broad matching-tag source law and supplied calibrated known ratio. This is because the matched weighted central average bypasses the hidden-collar gap; the lower uses no closing-gap alias. It is logically independent of untagged support contact instability. The lower leading coefficient ceiling \(\gamma(a)/2\) and this conservative upper coefficient scaling are **not** matched; the gap is substantial especially for very broad spectral ratios or the narrowband limit. No varying-bandwidth/narrowband-to-monochromatic transition, unknown pupil, vanishing throughput or variable tag contrast theorem follows. The compact-support and pose bounds above are fixed; changing those with \(n\) changes actual floors, majorants, amplitude and the Taylor order requirement.

Dependencies: actual matched-tag adaptive subpower obstruction author candidate SCIENCE_ANNULAR_MATCHING_CUBIC_TAG_ACTUAL_ADAPTIVE_SUBPOWER_LOWER.md (separate independent audit as routed); audited matching-tag law/upper and standalone guarded raw-field proof; the Chebyshev exterior alternation and ordinary Markov derivative inequality are classical polynomial facts. No optical evaluation, numerical truncation selection, or claim of an optimal coefficient.
