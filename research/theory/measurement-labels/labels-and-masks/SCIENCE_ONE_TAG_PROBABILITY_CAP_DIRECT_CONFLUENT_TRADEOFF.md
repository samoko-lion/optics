**New recovery-stage document, independently statically audited; not an original historical byte stream.** Same calibrated physical incident target and bounded mask probability/intercept/slope uncertainty within specified one-tag feature families: cap-optimal slope, direct cubic/quad/affine-confluent signed jets orders2/3/5, weighted calibration bias tradeoff. Not cross-basis determinant ordering, photon efficiency or hardware.

# One-tag design under true probability caps: direct target weights versus affine Airy confluence

Analytic low-degree donor, pending independent audit. Same actual fixed registered clear Airy square, \(s\in J=[l,u]\subset(0,\infty)\), known true incident spectrum \(\nu\), known \(\eta(s)=\gamma/s^3\) with \(0<\gamma<l^3\), and zero phase. Same true incident target \(\tau=1\), \(a=s^3/\gamma\), throughout. Conditionals are compact, centered, with directional moments bounded by \(R^j\) through fourth order for a common spatial radius R. Compare one actual wavelength-only HIT tag, residual HIT and pooled true MISS in each candidate design. This is a **fixed family** calibration and reconstruction tradeoff, not a general optimal mask, a hardware realization or a finite-photon optimum.

## 1. Exact probability-cap optimization within each family

For \(r=1,2,3\), let \(A_r=u^r-l^r>0\), \(x_r(s)=2(s^r-l^r)/A_r-1\in[-1,1]\), and nominal \(h_r=b+\lambda_r x_r(s)\). The same cap \(0<p_-<p_+<1\) must hold for all wavelengths of the true mask \(b+\Delta b+(\lambda_r+\Delta\lambda)x_r\), with independent known tolerances \(|\Delta b|\le e_0,\ |\Delta\lambda|\le e_1\). A positive residual probability is thereby protected as well. Put \(B=(p_+-p_-)/2\). The exact largest admissible nominal \(|\lambda_r|\) is \(B-e_0-e_1\), achieved at \(b=(p_++p_-)/2\), provided this is nonnegative. Indeed the range over independent perturbations and both feature endpoints is precisely \([b-e_0-|\lambda_r|-e_1,b+e_0+|\lambda_r|+e_1]\). The maximum of the **worst true feature slope magnitude** is then \((B-e_0-2e_1)_+\); positive protection requires \(B>e_0+2e_1\). If additionally a fixed mathematical slope budget \(\|h'_{\rm true}\|_\infty\le L_h\) is required for admissibility, replace the maximum nominal slope by
\[
 \Lambda_r=\min\{B-e_0-e_1,\ L_h A_r/(2r u^{r-1})-e_1\};
\]
there is no robust feasible nominal when this is negative, and no protected nonzero feature slope when \(\Lambda_r\le e_1\). This is again attained with the midpoint intercept. The optimization uses actual probability caps, not spectral intensity weights of arbitrary scale.

Express the nominal tag as \(h_r=b_r+a_r s^r\), \(a_r=2\lambda_r/A_r\) and \(b_r=b-\lambda_r(1+2l^r/A_r)\). The fixed feature-degree basis relates the protected \(|\lambda_r|\) to the relevant algebraic pivot. For \(r=2,3\) the order-zero leading four generators \(1,h_r,s,s h_r\) have nonzero determinant of magnitude \(a_r^2\) on their respective monomial pivots \(1,s,s^r,s^{r+1}\). For \(r=1\) the order-zero rank is three, and the leading coefficient of the minor of \(1,h_1,U,h_1U\) on \(1,s,s^2,s^3\) is \(a_1^2/6\) in \(w=t^2\), using \(U=s-ws^3/6+\cdots\). For example after the constant column in the latter, the other three rows to the relevant order are \((a_1,0,0)\), \((1,0,-w/6)\), \((b_1,a_1,-b_1 w/6)\). Thus within each fixed family the probability optimum maximizes its protected slope/pivot magnitude. **Do not compare these numerical determinants across families:** they use different monomials, dimensions of physical coefficient units, and orders in w. The scientifically comparable objects below use one incident target, known flux corrections and weighted mask error in the same physical units.

## 2. Three actual signed-jet codes for the same true tensor

Fix a real unit direction and let \(M_j(s)\) be the post-shear directional spatial raw moment of order j, so centered conditionals make the requested directional incident covariance \(T=(1/\gamma)\int\eta s^3 M_2\,d\nu\). Define actual analytic de-apertured signed half-ray germs \(F_i^\pm\) as in the existing exact confluence theorem (the plus branch comes from the positive actual ray, the minus branch from the negative actual ray). Let \(S_i=(F_i^++F_i^-)/2\) and \(D_i=(F_i^- -F_i^+)/(2(4/\pi)t)\), with removable t=0. Subscripts 0 and H denote the ordinary summed HIT and the actual tagged HIT field respectively. With \(\Phi_s\) the spatial characteristic factor,
\[
 S_i=\int\eta h_i\Phi_s\,d\nu,\qquad
 D_i=\int\eta h_i U(t^2,s)\Phi_s\,d\nu,\qquad
 U=s-\tfrac16t^2s^3-\tfrac1{40}t^4s^5+O(t^6),
\]
where \(h_0=1\). Let \(J_5=\int\eta s^5\,d\nu\) be the exact known optical flux integral.

- **Cubic direct tag \(r=3\)** encodes \(s^3=(h_3-b_3)/a_3\) in the ordinary even/analytic sum rows. Its exact nominal code is
\[
 \widehat T_3=-\frac{2}{\gamma a_3}
   \big([t^2]S_H-b_3[t^2]S_0\big).
\]
It uses actual raw signed jets through order two and no Airy \(s^5\) correction.

- **Quadratic direct-by-odd-row tag \(r=2\)** encodes \(s^3=(s h_2-b_2s)/a_2\). Its exact nominal code is
\[
 \widehat T_2=-\frac{2}{\gamma a_2}
   \big([t^2]D_H-b_2[t^2]D_0\big)-\frac{J_5}{3\gamma}.
\]
It uses actual raw signed jets through order three. The \(s^3\) coefficient of U combines with tag weight \(s^2\), which is why subtracting the known optical \(J_5\) term is necessary.

- **Affine confluence tag \(r=1\)** nominally obtains the row \(s=(h_1-b_1)/a_1\), then uses \(-6t^{-2}(U-s)=s^3+(3/20)t^2s^5+O(t^4)\). The exact nominal code is
\[
 \widehat T_1=\frac{12}{\gamma}
       \left([t^4]D_0-\frac{[t^4]S_H-b_1[t^4]S_0}{a_1}\right)
       +\frac{3J_5}{10\gamma}.
\]
It uses actual raw signed jets through order five and a different exact optical \(J_5\) term. On actual perturbed masks the finite-coefficient formula is still the specified linear estimator; no assumption that the resulting divided germ retains a removable singularity is necessary.

These are sufficient exact codes under the nominal calibration; no statement is made that their orders are minimal among all reconstructions. Computation of jets from finite raw pose/count data is a separate qualified inverse task. The two branches do not provide independent photons or extra optical passes, and this common direct comparison does not treat tagged and summed ordinary records as independent.

## 3. Same measured mask error, different spatial-moment debits

In each design let \(e=\int\eta|h_{\rm true}-h_r|\,d\nu\) be its separately certified weighted mask error, allowing even a legal out-of-family perturbation in this step. Keep the nominal code fixed. Let \(\delta h=h_{\rm true}-h_r\). For the same source conditionals the exact systematic changes in the three finite coefficient reports are
\[
 \widehat T_3-T=\frac{1}{\gamma a_3}\int\eta\,\delta h\,M_2\,d\nu,\qquad
 \widehat T_2-T=\frac{1}{\gamma a_2}\int\eta\,\delta h\,(sM_2+s^3/3)\,d\nu,
\]
\[
 \widehat T_1-T=-\frac{1}{2\gamma a_1}\int\eta\,\delta h\,M_4\,d\nu .
\]
The quadratic route pays the difference of an optical mass correction when the actual mask varies; blindly canceling it would omit the \(s^3/3\) term. The affine route uses the fourth source moment because \( [t^4]\Phi_s=M_4(s)/24\); its known nominal \(J_5\) correction and the entire ordinary field are common across the same-source comparison. Therefore the weighted mask-error multipliers of these three specific codes are bounded respectively by
\[
 \frac{R^2}{\gamma|a_3|},\qquad
 \frac{uR^2+u^3/3}{\gamma|a_2|},\qquad
 \frac{R^4}{2\gamma|a_1|}.
\]
Under equal probability-cap saturation (and no stricter slope cap) \(|a_3|/|a_1|=(u-l)/(u^3-l^3)\), so the affine-to-cubic **calibration-only bound ratio** is
\[
 \frac{R^2}{2(u^2+ul+l^2)} .
\]
In particular a sufficiently compact source has a smaller certificate for mask-calibration bias under affine confluence than under direct cubic weighting, despite the higher jet order. Conversely a direct code may be better if the actual raw field supports much more accurate low jets than high jets. If a stringent mathematical slope cap is binding, the feature budgets above account for the finer cubic spectral slope. An independently quantified error in actual raw Taylor coefficients contributes in addition, with their explicitly displayed code coefficients (e.g. affine weighs \([t^4]D_0\) by \(12/\gamma\) and \([t^4]S_H\) by \(12/(\gamma|a_1|)\)). No cross-code ordering is asserted for realistic count noise, unknown optical mass terms, or fixed-pose implementation.

The pivot optimization in §1 requires the stated within-family coefficient uncertainty; \(\mathcal V\) need not survive a general nearby analytic mask outside the family. The weighted \(L^1\) sensitivity in §3 is approximate and remains conditional on supplied actual jets. No inferred true target-span invariance or exact out-of-family identifiability. No optics, datasets, cost prediction, implementation or run.
