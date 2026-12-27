> Independent static PASS; exact separate branch/point model only.

# Distinct tagged blur: common reference centroid, chromatic mean cross term, and a narrow exact no-go

**Author exact-law follow-up, for separate review.** This isolates the centering premise in the independently audited distinct-branch blur theorem and its paid-reference tensor interpretation. The affine correction reuses the previously audited near-DC science/point cusp–centroid argument (not a new general phase classifier). The nonlinear example directly applies the held annular DC-kernel null construction. No optical execution, calibrated hardware, finite reference accuracy or count-rate transfer.

## 1. What an actual matched centered reference calibrates

Retain the known normalized hard-annular base \(H_\rho(s|k|)\), compact positive cutoff bracket, exact matched selected spectral probability measure \(\upsilon=\tau\nu\), and actual tagged branch with known prewindow mass A. There is a separately paid point law with the same normalized effective spectrum \(\upsilon\), its own known actual prewindow mass, same base pupil and actual same conditional extra blur state. Each is observed by its qualified exact open real square-pose mean. Routing can be pre-capture into distinct spatial branches as in the already established theorem; no equal-kernel merge is inferred.

Now allow the normalized conditional displacement \(U_s\) in the tagged branch to have an arbitrary mean \(d(s)\), with finite selected integrated second moment, independent of source position \(X_s\) given s. The point emitter is at an achromatic common location \(r_0\), possibly unknown. Let \(Y=X+U\) be the effective spatial source immediately before known base diffraction, and \(Z=r_0+U'\) the corresponding point, where \(U'\mid s\) has the actual same conditional law as \(U\mid s\). Expectations and covariances below use the normalized selected measure \(\upsilon\). The source is compact; the additional blur need not be.

The previous compact-OTF product argument applies unchanged when the blur is not centered: the actual tagged and reference raw square fields both have compact frequency support even for arbitrary finite-second-moment displacement laws, so exact equality on an open real spatial patch implies global equality. Divide the known aperture factor only near DC, and divide the respective actual known prewindow tag masses. Let \(F_Y,F_Z\) denote the resulting normalized optical fields. They determine the effective means and centered second tensors of Y and Z by the real cusp expansion, not by ordinary image spatial moments of diffraction wings.

Write the true conditional source mean \(m_s=E[X\mid s]\) and conditional displacement mean \(d(s)=E[U\mid s]\), their selected averages \(\bar m,\bar d\). Conditional independence gives
\[
 \Sigma_Y=\Sigma_X+\Sigma_U+M+M^T,\qquad
 M=E_\upsilon[(m_s-\bar m)(d(s)-\bar d)^T],
\]
\[
 \Sigma_Z=\Sigma_U
  =E_\upsilon[\operatorname{Cov}(U\mid s)]
      +\operatorname{Cov}_\upsilon(d(s)).
\]
The unknown achromatic point location \(r_0\) cancels in the actual central reference tensor; it need not be known or the same as the science's common origin. Even if \(d(s)\) is unknown, a matched reference can infer \(\Sigma_U\) as its own selected central tensor. **It does not generally eliminate the source–chromatic-centroid cross \(M+M^T\).** Nor does a reference's zero aggregate shift or known aggregate second tensor certify zero mean conditional on every color. An unknown chromatically moving point emitter would introduce its own actual color-dependent shift and is not this reference premise.

If \(d(s)\) is an arbitrary unknown common achromatic constant, the cross is zero. Conditional centering in the previous theorem may therefore be relaxed to an unknown common displacement mean independent of color, calibrating the common centered blur tensor via the reference's own centroid subtraction. Another sufficient condition is independently tied conditional source centroids \(m_s=\bar m\), or a separately known cross \(M\). These are distinct physical assumptions; they are not consequences of a centered aggregate source or an unqualified matched point.

## 2. Exact affine chromatic mean correction with finite blur moment only

The earlier reviewed clear-Airy science/point affine chromatic shift correction (optics_airy_affine_inverse_cutoff_near_DC_science_point_cancellation_public_donor_20261223.md and independent audit) uses the linear known optical cusp to recover a color-weighted centroid. Here the annular cusp has the same inverse-cutoff dependence and the additional random displacement only requires a finite selected second moment; the following directly transfers that mechanism.

For any effective random vector \(V=Y\) or \(Z\), use the same signed real Fourier convention \(e^{-ik\cdot x}\), unit direction v and normalized field \(F_V\). For t near zero the known normalized annular transfer has \(H_\rho(s|t|)=1-c_\rho s|t|+O(|t|^3)\), \(c_\rho=4/[\pi(1-\rho)]\). The finite selected second moment of V gives the integrated Taylor remainder \(o(t^2)\) by the dominated argument in the preceding theorem. Thus for \(t\downarrow0\),
\[
 \operatorname{Re} F_V(tv)=1-c_\rho E_\upsilon s\,t-\tfrac12t^2 E[(v\cdot V)^2]+o(t^2),
\]
\[
 \operatorname{Im} F_V(tv)=-t\,E[v\cdot V]
       +c_\rho t^2 E[s(v\cdot V)]+o(t^2).
\]
The real quadratic and imaginary linear terms give the centered covariance after actual mean extraction. The imaginary quadratic **after subtraction of its actual linear slope** gives the vector \(E[sV]\), and hence
\(D_V=\operatorname{Cov}(V,s)=E[sV]-E[V]E[s]\).
Both are exact real-near-DC coefficient identities; no third moment, smooth spectrum, analytic displacement transform, or Airy image spatial moment is needed. A separate unknown common achromatic origin changes \(E[V]\) but leaves the covariance and \(D_V\) invariant.

Assume now the conditional displacement mean belongs to the fixed affine-in-reciprocal-cutoff class
\[
 d(s)=d_0+s\,d_1,\quad d_0,d_1\in\mathbb R^2 .
\]
Its parameters need not be given in advance if the exact matched reference is qualified and \(\operatorname{Var}_\upsilon(s)>0\). In fact \(D_Z=\operatorname{Cov}_\upsilon(d(s),s)=d_1\operatorname{Var}_\upsilon(s)\), since reference center is constant. Thus \(d_1\) is recovered from the point; \(d_0\) and point center may remain confounded without affecting the source covariance. The science/reference difference \(D_Y-D_Z=D_X\) is exactly the selected source color-centroid cross vector, including arbitrary conditional source centroid variation. In this affine conditional-mean class \(M=D_Xd_1^T\), yielding
\[
 \boxed{\ \Sigma_X=\Sigma_Y-\Sigma_Z
     -(D_Y-D_Z)d_1^T-d_1(D_Y-D_Z)^T\ } .
\]
Three fixed directions for the symmetric tensors and two for the cross vectors suffice. If selected spectral variance is zero, the supported displacement mean is constant and the earlier ordinary central-tensor subtraction suffices; no nonzero slope can be inferred from that collapsed spectrum. This direct correction needs only the reference's same selected spectrum and same actual branch displacement state within each world. It permits arbitrary color-varying conditional centered covariance and arbitrary nonanalytic finite-second-moment displacement kernels around their affine means. It says nothing about estimating an arbitrary nonaffine mean law, or about reference mismatch/noisy finite-photon jets. If the common mean is separately known and affine, the same formula can use that known slope instead.

## 3. A concrete exact nonlinear counterexample, even with an actual full matched reference

Failure of simple covariance subtraction for arbitrary means need not be merely an algebraic inconvenience. The held broad annular exact-null construction already supplies a physical counterexample to dropping the conditional-centering/other correction guard in the class: optics_annular_pupil_continuum_DC_rows_and_polynomial_annihilator_exact_alias_20261223.md and its independent audit. Use it here with a **specific legal matching tag**, not a new universal phase or frozen cubic-mask classifier.

Take one known fixed hard-annular pupil at any admitted \(0<\rho<1\), true uniform \(s\in[1,3]\), unit admitted gain, and ordinary true incident covariance target \(\tau=1\). A constant routing \(h\equiv h_0\in(0,1)\) is a legal matching tag with \(\eta h=A\tau=h_0\). Give the actual tagged path a known deterministic conditional displacement \(K_s=\delta_{d(s)}\) (point mass) with
\[
 d(s)=\varepsilon_d s^2 e_1,\qquad \varepsilon_d>0
\]
sufficiently small for fixed physical support slack. Its per-color covariance about its conditional mean is zero, its selected second moment is finite, and it is the same known physical state in the compared worlds and reference. This chromatic translation is not affine in s. For the other path one may use the same base annulus and displacement followed by any one fixed known additional normalized achromatic blur \(L\), so the actual paths may be distinct but fully calibrated. Both true HIT probabilities use their respective known registered square and the two constant spectral assignment fractions, with pooled MISS as complement. The point law in both paths is identical across the source alternatives below, even if the actual full point fields (rather than only their moments) are supplied.

The accepted annular polynomial-in-\(z=|k|^2\) differential annihilator \(L_z\) has \(L_zH_\rho(s|k|)=0\) weakly on the positive spectral range and
\(\ker L_0=V_4=\operatorname{span}\{1,s,s^3,\log(s/s_0)\}\). Choose a real smooth spectral test compact in a strict interior \(s\)-interval, denoted b, such that with \(L_z^*b=\sum_{j=0}^J z^j f_j(s)\), the actual DC pairing \(\int s^2 f_0(s)ds\ne0\). This exists since \(s^2\notin V_4\); also \(\int f_0(s)ds=0\) since \(L_0 1=0\). These are exactly the previously audited null-operator properties; no new ODE or optical edge proof.

With \(q=1/2\), choose a common real smooth centered even unit spatial bump \(\chi\) supported inside a fixed positive radial baseline reserve disk with room for the bounded translations \(-d(s)\). To avoid conflating the spectral coefficient \(f_0(s)\) above with a spatial baseline, denote the latter \(f_*(x)\). It is normalized compact centered radial and has strictly positive selected covariance. Form the real signed conditional dipole
\[
 u_s(x)=q^{-1}\sum_{j=0}^J f_j(s)(-\Delta_x)^j\partial_{e_2}\chi(x+d(s)).
\]
All terms have zero conditional mass; the finite-order compact derivative bounds on the strict spectral support and the fixed positive spatial reserve give actual nonnegative normalized compact conditional pairs \(f_*(x)\pm\varepsilon_u u_s(x)\) for sufficiently small nonzero fixed \(\varepsilon_u\). Higher color-profile smoothness beyond the admitted class is not needed. Because the actual known displacement is \(+d(s)\), the shifted derivative bump has one common Fourier phase after optics. Along any k its perturbative transform after the tagged diffraction is proportional to
\[
 i k_2\widehat\chi(k)\int H_\rho(s|k|)\sum_j |k|^{2j}f_j(s)\,ds=0 .
\]
The constant routing fractions do not alter this null, and the other path simply multiplies it by the known achromatic blur characteristic. Hence the complete actual T/O/M science law agrees at every registered pose. The common known pupil, deterministic chromatic shift, point and other-path relay are the same within the pair and the supplied reference experiment.

Its true selected aggregate mean perturbation is zero, since only the spectral DC term contributes to first moments and \(\int f_0ds=0\). But the real selected second-tensor perturbation is
\[
 e_2m^T+me_2^T,\qquad
 m=\int d(s)f_0(s)ds=\varepsilon_d e_1\int s^2 f_0(s)ds\ne0 .
\]
Indeed integration by parts gives \(\int xx^T\partial_{e_2}\chi(x+d(s))dx=e_2d(s)^T+d(s)e_2^T\), and higher Laplacian powers have zero degree-two moments. Thus the two actual selected covariances differ by a nonzero trace-free cross tensor, while sharing the aggregate center and trace. With the strict baseline tensor/support slack their own determinant-one inverse stretches give admissible positive selected intrinsic aggregate-isotropic covariances and distinct physical shears. The source conditional centroids do differ in correlation with color, as permitted; exactly this variation compensates the source covariance after the known nonlinear displacement.

This concrete example has known phase/mean map, same actual full point reference and known spatial laws for the two declared paths. It disproves extension of the centered/affine correction to **arbitrary** conditional mean laws in the broad matching-tag family. It uses a constant matching tag for the incident target \(\tau=1\); it does not establish failure for the main fixed cubic label, a different calibrated additional row, or all known nonlinear maps. In particular no conclusion is made about the intermediate annular \(V_4\setminus V_2\) observability region. It is the held nonaffine phase obstruction translated into a particular legal tagged law, not a second claim of universal novelty.

## Remaining calibrations and scope

A matched point's weighted central tensor alone is not evidence of per-color centered blur, nor a substitute for qualifying affine means or source–color centroids. The actual science/point spectral matching, known mass, pupil/registration, fixed point position across color, same conditional displacement state and conditional independence must be established. Unknown chromatic point displacement, source-correlated blur, or unsupported finite-second-moment/tensor reserves are separate model failures. All results use exact raw category laws/open-pose analytic inference and actual selected tensors, with true incident and reference budgets distinct. No finite-reference uncertainty scale, changed-kernel equal-budget comparison, prior-independent phase classifier, real device or optical run is claimed here.
