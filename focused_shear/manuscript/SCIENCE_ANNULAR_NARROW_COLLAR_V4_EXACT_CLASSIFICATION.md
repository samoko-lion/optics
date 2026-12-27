# Exact recovery of the full four-row annular span when spectral collars are exposed

**Reviewed scope:** Known uniform fixed annular pupil and strictly narrow fixed spectrum admitting stated nonempty common active collars. V4 sufficient via analytic branch separation and log jets, necessary only for connected positive density and local strict source support where obstruction nonzero. Arbitrary fixed supported ν only sufficient, broad overlapping supports unresolved. No rate or device.

**Analytic donor, no finite-noise or instrument claim.** Fixed normalized uniformly illuminated annulus, obstruction ratio \(0<\rho<1\), actual translated square with known registered coordinates and exact open 2D raw mean. Retain known positive continuous throughput and fixed incident spectrum, iid untagged true incident photons, and independently variable uniformly compact conditional profiles. Here \(\lambda=1/\kappa\) is the inverse outer OTF cutoff; the spectrum lies in a known positive compact interval \([L,U]\). Orthogonality is not required of the source; offsets and positions use one registered physical coordinate system. The result concerns exact analytic continuation with no error.

## 1. Two sufficient all-support collar conditions

Put \(l=(1-\rho)/2\) and \(u=(1+\rho)/2\). One explicit sufficient pair is
\[
 U/L<1/u,\qquad U/L<u/\max(l,\rho).
\]
These strict conditions give respectively an outer-only collar \(u/L<r<1/U\) and an outer-plus-partial-cross collar \(\max(l,\rho)/L<r<u/U\). In the first, for **every** admitted \(\lambda\), the outer overlap is active on its analytic branch, and the inner and cross overlaps are identically zero. In the second the outer and partial cross are active over the entire support, and the inner is identically zero. For \(\rho=1/2\) this simple sufficient ratio is \(U/L<4/3\). These are mathematical support ratios, not filter/device recommendations.

Some wider collars also suffice. If \(\rho/L<l/U\), the interval \(\rho/L<r<l/U\) also isolates the outer, by subtracting the known constant cross factor against the already recoverable aggregate characteristic. If \(l/L<\rho/U\), the interval \(l/L<r<\rho/U\) is a partial-cross collar with the inner **fully active**, so it can be isolated by subtracting both already recovered active outer and inner terms. The conclusions below need any one of the described outer collars and any one of the described cross collars. Only the outer collar is needed for the \(\lambda^3\) rows.

## 2. Recover \(\lambda^3\) mean and tensor

Fix a real unit direction e and use signed frequency t. Let \(\Phi_\lambda(t)=E[e^{-it e\cdot X}\mid\lambda]\) for the shifted compact source \(X=Z+d(\lambda)\), and \(d\mu=\eta\,d\nu\), \(G_j(t)=\int\lambda^j\Phi_\lambda(t)d\mu\). Uniform compactness gives entire \(\Phi_\lambda\) with a uniform exponential-type bound; each \(G_j\) is entire. Let \(F(te)\) be the true pre-aperture frequency field. Optically bounded support makes the actual square mean real analytic. Exact open-patch equality implies global equality. The square Fourier factor is known; it is nonzero near zero and its zero lines have empty interior, so \(F\) is recovered elsewhere by division off zeros and continuity (or equality on any directional collar after avoiding its discrete zeros). No reconstruction of source profiles is being assumed.

Write the scaled measured field \(\widetilde F(t)=(1-\rho^2)F(te)\) as
\[
  \widetilde F(t)=Y_o(t)+\rho^2Y_i(t)-2Y_c(t),\qquad
  Y_o(t)=\int H_c(|t|\lambda)\Phi_\lambda(t)d\mu,\quad
  Y_i(t)=\int H_c(|t|\lambda/\rho)\Phi_\lambda(t)d\mu ,
\]
with \(Y_c(t)=\int C(|t|\lambda)\Phi_\lambda(t)d\mu\) and \(C(y)=A_{1,\rho}(2y)/\pi\). Here \(H_c\) on real nonnegative input is the usual clear cutoff OTF, zero above one.

For a signed analytic germ write \(H_c^\pm(t\lambda)\) for the germ given by the clear formula evaluated at \(\pm t\lambda\); it is \(1\pm P(t\lambda)\), where
\[
 P(u)=-\frac4\pi u+\frac2{3\pi}u^3+\frac1{10\pi}u^5+O(u^7).
\]
The positive and negative **physical** t intervals determine the corresponding two analytic germs at the **same signed t** by continuation. This is not evaluating two different spatial frequencies and declaring the source factors equal. The fixed Fourier direction e and variable t in \(\Phi_\lambda(t)\) are identical in both analytic identities. Already near DC, the signed annular analytic kernels add to 2 and their common source factor is \(\Phi_\lambda(t)\), so averaging the two total analytic germs gives \(G_0(t)\) exactly. For the scaled \(\widetilde F\) one divides the sum by \(2(1-\rho^2)\).

The outer-only collar obtains \(Y_o^\pm\) from \(\widetilde F\) there. For the other permissible outer collar the same equation follows after adding \(2\rho^2G_0\) there; \(G_0\) was determined as an entire function. The recovered all-active analytic outer branches extend in \(|t|<1/U\). Near DC, where the cross term is exactly \(\rho^2G_0\), subtracting \(Y_o^\pm\) and adding \(2\rho^2G_0\) yields the two inner analytic branches after division by \(\rho^2\); those extend on \(|t|<\rho/U\).

Now define \(J_o=(Y_o^+-Y_o^-)/2\), \(J_i=(Y_i^+-Y_i^-)/2\) and \(J_3=J_i-\rho^{-1}J_o\). The first signed term cancels at every wavelength and the exact near-DC expansion is
\[
 \frac{J_3(t)}{c_3t^3}=G_3(t)+\frac{c_5}{c_3}t^2G_5(t)+O(t^4),
 \quad c_3=\frac{2}{3\pi}(\rho^{-3}-\rho^{-1})\ne0,\quad
 c_5=\frac{1}{10\pi}(\rho^{-5}-\rho^{-1}).
\]
All source factors are entire and uniformly bounded on the compact spectral interval, so the remainder is a uniform holomorphic \(O(t^4)\). Subtract \((c_5/c_3)t^2G_5(0)\), known by conditional unit mass and fixed \(d\mu\), to obtain the Taylor jet of \(G_3\) through order 2. Its first and second derivatives give, for each direction, the shifted first and raw second tensor weighted by \(\lambda^3\); directional polarization recovers the tensors. This is genuinely extra to the \(1,\lambda\) DC rows of the unseparated annular mean.

## 3. Recover the logarithmic mean and tensor from the exposed cross branch

In an allowed cross collar, isolate \(Y_c=(Y_o+\rho^2Y_i-\widetilde F)/2\); the physical inner term is either identically zero or its already known all-active analytic germ on that collar. Choose one positive t in the collar and analytically continue the known overlap branch into the upper half t-plane, with \(\Re t>0\), \(|t|<u/U\), around the lower real edge interval \([l/U,l/L]\) to small positive t. This continuation path is simultaneous for all positive \(\lambda\in[L,U]\): the image \(y=t\lambda\) remains away from 0 and the edge points along the interior path. The known real partial-overlap branch on \(l<y<u\) extends to the corresponding simply connected upper-half portion of the disk without those (boundary) singularities, and fixes a single common branch. Compactness gives bounded integrands on each compact path region, so analytic continuation commutes with the spectral integral. Near a small real t after bypassing the lower edge, use the boundary value of this branch, not the absent continuation of the actual saturated physical cross profile.

The exact derivative on the initial overlap branch is \(C'(y)=-4\sqrt{(u^2-y^2)(y^2-l^2)}/(\pi y)\). On the continued branch near y=0,
\[
 C_\mathrm{cont}(y)=c\log y+c_0+c_2y^2+O(y^4),\qquad
 c\ne0,\quad c_2=-\frac{c}{4}(u^{-2}+l^{-2}).
\]
The constants are common across \(\lambda\): \(c\) is the continued derivative's residue at zero, of magnitude \(4ul/\pi\), and \(c_0\) is fixed by the known geometric branch. The sign need not be chosen independently between wavelengths. Choose a fixed inverse-cutoff unit \(\lambda_0>0\); \(\log(t\lambda)\) and \(t\lambda\) use the corresponding unit conventions. At small t the exact continued isolated cross output therefore obeys
\[
 \frac{Y_{c,\mathrm{cont}}(t)-(c\log(t\lambda_0)+c_0)G_0(t)}{c}
 =\int\log(\lambda/\lambda_0)\Phi_\lambda(t)d\mu
     +(c_2/c)t^2 G_2(t)+O(t^4).
\]
Subtract the known \((c_2/c)t^2G_2(0)\) before reading the first and second jets. This yields the log-weighted true shifted centroid and tensor by the same polarization. One may instead retain an arbitrary common fixed \(c_0/c\) additive shift in the log-weight row, since its contribution is a known multiple of the already recovered \(G_0\); the precise known normalized cross geometry fixes it.

## 4. Exact classification with these collars only

Combined with the direct \(1,\lambda\) rows, the above gives the two moment families against every \(v\in V_4=\mathrm{span}\{1,\lambda,\lambda^3,\log(\lambda/\lambda_0)\}\). For target weight \(\tau\ge0,\int\tau d\nu=1\) and \(a=\tau/\eta\), unshift the target using \(a\in V_4\) for shifted first and second rows and \(ad\in V_4^2\) for the shifted first-moment cross term. Remaining phase-only terms are known, and subtracting the true centroid's outer product gives covariance. Under positive aggregate intrinsic isotropy and determinant-one SPD convention this gives exact physical shear. The already derived fourth-order annular local polynomial adjoint has DC kernel exactly \(V_4\) and provides positive compact exact same-law counterexamples when these guards fail in the broad class with local positivity/support and shear slack. Hence there is an exact iff in this *qualified collar class*, not the clear-pupil two-dimensional span. In particular one can take unit gain and positive known weighting proportional to \(1+c\lambda^3\) with \(d=0\), or unit gain and a known shift proportional to \(\log(\lambda/\lambda_0)\) under incident weighting, to distinguish this exact annular result from the clear Airy theorem within the respective purely mathematical model.

Broad admitted spectra may cover every collar with a mixture of active, inactive and cutoff-crossing wavelength branches. We do not replace their integrals by an analytic signed branch across such a region. For those spectra the old \(V_2\) sufficiency and the \(V_4\) necessary guard remain, and the intermediate class is not decided here. No bandwidth limit uniform in obstruction ratio, calibration accuracy, or practical real-spectrum claim.
