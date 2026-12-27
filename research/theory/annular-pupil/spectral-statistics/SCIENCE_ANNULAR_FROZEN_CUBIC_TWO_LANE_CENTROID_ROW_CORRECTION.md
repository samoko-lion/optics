> Author-only independent static PASS. No experimental/device claim.

# Known chromatic means in the frozen cubic tag: exact finite centroid-row correction and its summary boundary

**New exact-law author note, pending review.** This is a narrow extension of the distinct-branch blur and matched-reference tensor proofs, and the prior affine cusp–centroid correction. It characterizes a sufficient row span using the actual residual HIT lane as well as the tag, with an explicit boundary for the finite moment summaries. It is not an arbitrary-phase full-law classification, rate transfer, device, data or optical run.

## 1. Actual admitted two-lane model

Let the known true incident spectral law be \(\nu\) on a fixed positive reciprocal outer cutoff bracket \(s\in[L,U]\), with known positive scalar survival \(\eta(s)\) and the frozen cubic proportional route
\[
 h(s)=\frac{s^3}{2U^3},\qquad
 w_T(s)=\eta(s)h(s),\quad w_O(s)=\eta(s)[1-h(s)] .
\]
In the original uniform [1,3] normalized unit-gain benchmark, \(h=s^3/54\). Both branch prewindow masses \(\beta_j=\int w_j\,d\nu>0\) (\(j=T,O\)) are known. The desired selected true spectral probability is \(d\upsilon=\tau\,d\nu\) with \(\tau=w_T/\beta_T\); in that benchmark \(\tau=s^3/10\).

Use the actual distinct-branch law: after gain an actual color-only route assigns a path, then the known registered respective square capture produces T or O if that path captures, otherwise M; gain rejection is M as well. Thus \(p_T=\int w_T J_{T,s}d\nu,\ p_O=\int w_O J_{O,s}d\nu,\ p_M=1-p_T-p_O\). This is one true incident opportunity and one exclusive mark. The residual O lane is an actual measured field; it is not the old nominal ordinary untagged annulus unless a separate equal-kernel premise makes the merge valid.

The same true pre-optical compact conditional source \(X_s\) enters both paths. Each admitted branch has a known centered normalized base hard-annular pupil, in the same calibrated spatial units, with a compact outer frequency bracket and known linear cusp coefficient \(a_j(s)\) on a common real near-DC interval. It suffices here that
\[
 H_{j,s}(tv)=1-a_j(s)|t|+O(|t|^3).
\]
For a known fixed radius ratio \(\rho_j\) and same reciprocal cutoff \(s\), \(a_j(s)=c_j s,\ c_j=4/[\pi(1-\rho_j)]>0\); a known fixed scale factor in the branch's outer cutoff can be absorbed into \(c_j\). The proof below keeps the actual \(a_j\) where appropriate. A generic unqualified O spatial kernel is **not** assumed to supply the s-weighted row.

Branch j has extra normalized incoherent displacement \(U_{j,s}\), independent of the conditional source position given s, with finite second moment integrated against \(w_jd\nu/\beta_j\). Its conditional mean \(d_j(s)\) may vary with color. The desired correction will require the tag mean law \(d_T(s)\) known. Each branch's actual same-state registered point reference law uses the same **normalized effective** spectral weighting \(w_j d\nu/\beta_j\) as that science branch; its actual prewindow mass is independently known and need not equal \(\beta_j\). The actual blur state within each branch matches between point and source. The point emitter's achromatic position \(r_0\) is common across the two co-registered reference paths (or their relative origins are known); it need not be known absolutely. A qualification by independently known branch mean laws and absolute registration is an alternative to these reference centroid comparisons. A different unqualified achromatic origin in each lane would require a separate relative-center correction.

For both T and O the actual diffraction OTF's compact support, followed by any normalized incoherent displacement, gives compact-frequency real-analytic spatial square means, by the held distinct-branch theorem. Exact open-pose fields and the known nonzero near-DC square factors therefore supply the exact near-DC optical fields. Arbitrary real-frequency nonanalytic displacement characteristics are allowed under the finite integrated second-moment premise; no outer-band continuation of such a characteristic or noisy Fourier measurement is assumed.

## 2. Actual science/point centroid rows in both lanes

Write \(m(s)=E[X_s]\). In branch j the science effective spatial variable is \(Y_j=X_s+U_{j,s}\) and the matched point is \(Z_j=r_0+U'_{j,s}\), with the actual same conditional displacement law. Under the stated extra moment hypotheses, the imaginary linear and quadratic coefficients of their real one-sided t→0 normalized optical fields satisfy the previously derived identities
\[
 \Im F^\mathrm{norm}_{V,j}(tv)
 =-t\,E_j[v^TV]+t^2 E_j[a_j(s)v^TV]+o(t^2),
 \quad E_j[\cdot]=\beta_j^{-1}\int w_j(s)E[\cdot\mid s]d\nu(s).
\]
The remainder uses only the integrated second moment, by dominated real Taylor of the conditional characteristic. The known annular cusp is the source of the second imaginary row; these are not spatial moments of the diffraction image. Both science and point have their own known mass normalization. Subtracting the matched point's coefficients from the science's and multiplying by \(\beta_j\) gives the actual two vector centroid rows per path
\[
 \int w_j(s)[m(s)-r_0]d\nu(s),\qquad
 \int w_j(s)a_j(s)[m(s)-r_0]d\nu(s).
\]
The unknown nonlinear conditional point-path means cancel in these differences because the effective spectral and conditional displacement laws match within that path. The common unknown achromatic point location \(r_0\) is the only residual translation of these centroid rows.

Let the available real row space be
\[
 \mathcal W=\operatorname{span}\{w_T,\ a_Tw_T,\ w_O,\ a_Ow_O\}
\]
as functions on the actual incident spectral measure. Any row in this span has its corresponding centroid moment relative to \(r_0\) determined by a signed arithmetic combination of the observed rows. No new signed physical spectral mark is postulated. For the calibrated two annular branches with \(a_j=c_js\), \(c_j\ne0\),
\[
 \mathcal W=\eta\,\operatorname{span}\{1,s,h,sh\}
            =\eta\,\operatorname{span}\{1,s,s^3,s^4\}.
\]
This uses both actual positive branch probabilities and their complementary relation before capture, not equality of final spatial kernels. With a different known O cusp function use the actual first expression for \(\mathcal W\), rather than assuming the last polynomial span.

## 3. Sufficient known mean-row span for the selected source covariance

The exact T science and point fields give their actual selected effective central tensors \(\Sigma_{Y_T}\) and \(\Sigma_{Z_T}\) by their real quadratic and imaginary linear coefficients. The fixed common point origin cancels in its own covariance. Define \(\bar d_T=\int \tau d_Td\nu\) and \(\bar m=\int\tau m d\nu\). The conditional independence and same actual T displacement state give the exact decomposition
\[
 \Sigma_{Y_T}-\Sigma_{Z_T}
   =\Sigma_{\mathrm{src},\tau}+M+M^T,\qquad
 M=\int\tau(s)(m(s)-\bar m)(d_T(s)-\bar d_T)^T d\nu(s).
\]
This is the actual source–chromatic-mean cross, not an additional PSF second moment. The reference tensor has paid the selected full displacement central covariance, including any between-color mean variation, but not this cross.

For each coordinate \(k=1,2\), require the known displacement row
\[
 r_k(s)=\tau(s)[d_{T,k}(s)-\bar d_{T,k}]\ \in\ \mathcal W .
\]
Since \(\int r_kd\nu=0\), the known arithmetic combination of centroid rows for \(r_k\) gives \(\int r_k(m-r_0)d\nu=\int r_k(m-\bar m)d\nu\). Thus each column of M is exactly determined: the independently unknown common reference point origin is harmless. Subtract \(M+M^T\) from \(\Sigma_{Y_T}-\Sigma_{Z_T}\) to recover the true selected unblurred covariance. Three directions recover each symmetric tensor, and two the first/cusp-centroid vectors. The usual positive selected intrinsic aggregate-isotropy and determinant-one stretch interpretation yields physical reduced shear under its own prior reserve. There is no requirement of identical conditional centroids across color.

Because \(\tau\in\mathcal W\), the row condition can equivalently be written \(\tau d_{T,k}\in\mathcal W\). In the two calibrated annular paths with common s-scale and the actual frozen positive cubic h, dividing out the known positive eta and the scalar normalization shows that this is exactly the following **sufficient** mean-shape class for each coordinate:
\[
 \boxed{\quad d_{T,k}(s)\in\operatorname{span}\{1,\ s,\ s^{-2},\ s^{-3}\}.\quad}
\]
The expansion coefficients carry the appropriate calibrated spatial units (or use powers of the dimensionless \(s/L\)). These are known displacement rows, not a new phase-estimation procedure. With only the T path, \(\mathcal W_T=\operatorname{span}\{\eta h,s\eta h\}\) would give the previously established affine mean class \(d_T\in\operatorname{span}\{1,s\}^2\). The actual calibrated O lane supplies the two additional centroid rows that make these reciprocal-power corrections possible. A full known phase law outside this span may still be recoverable by other information from the actual fields; this proof does not assert otherwise.

## 4. Boundary of the finite centroid summaries, and one full finite-summary alias

If a coordinate of r lies outside \(\mathcal W\) in \(L^1(\nu)\), finite-dimensional norm duality gives a bounded real measurable residual \(b(s)\), \(|b|\le1\), with \(\int w b\,d\nu=0\) for every \(w\in\mathcal W\) but \(\int r_k b\,d\nu\ne0\). This is a rigorous obstruction to determining the needed cross from **these centroid rows alone** over arbitrary admissible conditional centroids. Indeed the alternatives \(m^\pm(s)=\pm\epsilon b(s)v\) for a fixed unit vector v and small fixed \(\epsilon>0\) are realizable by compact shifted positive conditional profiles. Since \(\tau\in\mathcal W\), true selected aggregate means stay zero, and every available centroid row (also relative to an unknown common \(r_0\)) is identical, while \(M^\pm=\pm\epsilon v\{\int\tau b(d_T-\bar d_T)d\nu\}^T\) differ. No purely linear or nonlinear function of the finite supplied centroid summaries can uniformly calculate that cross. This does not by itself establish failure if additional second-tensor, higher spectral or full field information is supplied.

There is also a precise stronger *finite coefficient summary* counterexample in a natural special allowed model, which still does not assert full-field aliasing. Let the two actual branch displacement means be the same bounded known \(d(s)\), with independently normalized actual extra blur about that common mean in each branch; their central blur tensors and known base kernels may differ and the actual matched reference laws are supplied. Suppose some component of \(\tau d\) is outside \(\mathcal W\). Choose b as above and \(u=\int \tau b\,d\,d\nu\ne0\). With a fixed positive centered radial compact baseline of covariance \(\mu I\) and strict spatial/tensor slack, choose a unit \(v\perp u\). Construct actual conditional sources with means \(m^\pm=\pm\epsilon b v\) and conditional covariances
\[
 C_X^\pm(s)=\mu I\mp\epsilon b(s)(v d(s)^T+d(s)v^T).
\]
For small fixed \(\epsilon\) these matrices are uniformly positive since b and d are bounded. They are realized by the appropriately normalized linear pushforward of the radial baseline with covariance \(C_X^\pm\), followed by the specified translation; support and smooth positive interior reserve persist for small perturbations. These are legitimate conditional probability sources, not merely formal moment tensors. Their raw second tensors are \(R_X^\pm=C_X^\pm+\epsilon^2 b^2 vv^T\).

After the actual known displacement in either path, the cross \(m^\pm d^T+d(m^\pm)^T\) exactly cancels the signed term of \(C_X^\pm\). Thus the effective conditional raw second tensor is the same in both worlds in each path, namely
\[
 \mu I+\epsilon^2 b(s)^2 vv^T+E[U_{j,s}U_{j,s}^T\mid s].
\]
The effective means differ only by the signed epsilon-b term, annihilated in every available first and optical-cusp centroid row. Consequently all normalized actual real-linear cusp, imaginary-linear and imaginary-quadratic, and real-quadratic near-DC summaries used above (both T and O), including known masses and complete matched reference, agree. This is an exact equality of those finite summaries of actual positive compact sources under one fixed calibrated operator and one fixed known common shift. The desired selected source mean is zero in both, but the target true central tensors differ by a nonzero trace-free tensor proportional to \(v u^T+u v^T\); positive slack and small \(\epsilon\) supply the selected intrinsic aggregate-isotropy inverse pullback and different physical shears. Thus these stated finite summaries are insufficient for the target on that admitted special class when the row guard fails. The full actual science fields can have different higher coefficients; no full open-field equality is asserted. For two unrelated conditional branch means one must not extrapolate this particular compensating-source construction.

## Scope

The sufficient span and the carefully delimited moment-summary obstruction concern the actual frozen proportional route, known chromatic mean correction, and independently variable physical conditional centroids. They do not show a general necessity criterion for the complete actual T/O/M law, unknown blur means, different source priors, or other fixed/optimized masks. A matched reference's exact first/cusp-centroid and covariance information is separately given in its actual known spectrum and incidence law, not free or virtual optical data. Unknown relative branch registration, a reference with chromatic source motion, unknown kernel moments or an unqualified ordinary-lane cusp defeats the stated row premise. The changed branch observation generally cannot be merged into the original ordinary annular law, and no prior equal-budget or finite-dose result is transferred. No optical run, hardware or practical tolerance is claimed.
