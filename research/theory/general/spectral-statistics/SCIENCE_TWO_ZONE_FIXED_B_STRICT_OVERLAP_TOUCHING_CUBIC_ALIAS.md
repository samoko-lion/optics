**New recovery-stage exact analytic author proof, independent static mathematical PASS.** Fixed known b∈(0,1], same normalized pupil. Strict overlap vector and touching endpoint flux actual positive raw full-law aliases, common closed positive q, η=1,d=0, compact endpoint reserve. b-dependent coefficients; no uniform b→0, arbitrary apodization or rate.

# Fixed partially transmitting circular core: exact strict-overlap and touching cubic aliases

Status: direct mathematical extension for independent audit. This is a known two-zone amplitude pupil, not arbitrary radial apodization, uncertain throughput, wavelength-varying core transmission, a rate or a real device. The original hard-annulus manuscript remains unchanged.

## 1. Actual normalized two-zone pupil

Fix obstruction/core radius ratio \(0<\rho<1\) and fixed attenuation amplitude \(0<b\le1\). On the normalized outer unit disk, use the real pupil amplitude \(A=D_1-bD_\rho\), where \(D_a\) is the radius-\(a\) disk indicator. Its amplitude in the inner disk is \(1-b\), and \(1\) in the remaining annulus. Its normalized optical energy is \(\pi Z_b\), with \(Z_b=1-(2b-b^2)\rho^2>0\). By the actual autocorrelation overlap formula the normalized transfer is
\[
 H_{\rho,b}(y)=\frac{H_c(y)+c H_c(y/\rho)-2b C(y)}{Z_b},
 \qquad c=b^2\rho^2>0 .
\]
Here \(H_c\) is the physical normalized clear-unit-disk OTF (zero beyond \(1\)), and \(C(y)=A_{1,\rho}(2y)/\pi\) the actual mixed disk overlap, constant \(\rho^2\) through \(\ell=(1-\rho)/2\), zero from \(u=(1+\rho)/2\), partial between. Thus \(H_{\rho,b}(0)=1\). The optical branch shapes and edge locations are exactly the same three as for the hard annulus. This is declared true unit incidence at the normalized optical plane; no comparison of entrance-pupil energy between different attenuations is assumed.

Use the same known reciprocal outer-cutoff bracket \([L,U]\subset(0,\infty)\), known positive normalized density \(q(s)\) continuous through the closed endpoints (uniform included), unit efficiency, zero phase, compact actual post-shear conditional unit sky profiles and stipulated true square HIT/pooled MISS. The selected true target is \(\tau(s)=A_\tau s^3,\ A_\tau=(\int q(s)s^3ds)^{-1}\). The lower constructions use the compatible strict positive common spatial baseline and selected tensor/support reserve (only on the paired supports in the strict-overlap construction; through the closed band for touching). Distinct selected same-trace positive covariance tensors imply distinct actual stretches under the stipulated selected intrinsic aggregate isotropy. The two compared sources use the same known \(b,\rho,q\); no attenuation uncertainty.

## 2. Strict overlap \(\rho U>L\): modify just one vector row

Use the held vector cofactor proof (optics_annular_strict_circle_cutoff_overlap_general_cubic_target_vector_alias_20261223.md). Choose disjoint compactly interior intervals \(I\Subset(L,\rho U)\), \(I/\rho\Subset(L,U)\) with positive width, parametrizing the high color by \(s/\rho\), \(s\in I\), Jacobian \(ds/\rho\). At \(w=r^2\), \(w_j=w/\rho^{2j}\), put \(H_j=H_c(rs/\rho^j)\), \(C_j=C(rs/\rho^j)\). Exactly five vector constraints suffice:
\[
 (H_0,0),\quad(0,H_2),\quad(cH_1,H_1),\quad(C_0,0),\quad(0,C_1).
\tag{1}
\]
Indeed the actual total numerator on two amplitudes \(f,g\) is
\((H_0+cH_1-2bC_0)f+(H_1+cH_2-2bC_1)g\). Only the shared middle row has changed from the held five-row table; scalar rescalings of isolated rows are unnecessary. The rational active derivative entries in columns \(D_s,D_s^2,D_s^3\) remain the old entries \(1,R,R'+R^2\), since each scalar branch logarithmic derivative is independent of \(b\). Use exactly the old denominator polynomial
\[
 E=s\prod_{j=0}^2(1-w_js^2)\prod_{j=0}^1
       (1-w_js^2/\ell^2)(1-w_js^2/u^2)
\]
with all literal factors retained. Entries have denominators dividing \(E^2\). The first three rows have rank at most two at \(w=0\), so the signed five-row cofactors after multiplying by \(E^{10}\) still have the algebraic common factor \(w\). The polynomial operator with coefficients \(E^3(E^{10}\,\mathrm{cofactor}/w)\) annihilates all actual rows of (1), including inactive constant pieces and actual transitions, by precisely the held cubic edge-zero argument. The shared middle row consists of the same actual \(H_1\) at each component; multiplication by its fixed real constant \(c\) does not change an edge order. No new coincident-root assumption or pole evaluation.

The new limiting target pairing can be computed explicitly. As in the held proof scale the active circle rows to derivative jets of the primitives \(U_j=s-w_j s^3/6+O(w^2)\), and cross rows to derivative jets with limit \(\log s\), scale product \(s^{-2}\) at DC. Subtract \(c\) times row one and row two from shared row three, then divide by \(w\). Its two components are
\[
 \frac{c(U_1-U_0)}{w},\qquad\frac{U_1-U_2}{w}.
\]
Their limiting primitive vector is \(-d s^3(b^2,-\rho^{-4})\), where \(d=(1-\rho^2)/6>0\). The other four row primitives are \((s,0),(0,s),(\log s,0),(0,\log s)\). Append the actual target row \(h_*=A_\tau s^3(1,\rho^{-3})\), because the high interval Jacobian is already included in \(g\). In the two component bases consisting of derivative jets of \(s,\log s,s^3\), the determinant factor from the mixed cubic row and the target row (after the same row permutation as the held proof) is \(d A_\tau(b^2\rho^{-3}+\rho^{-4})>0\). Each component basis determinant is \(-18/s^2\), and the row permutation is the same. Restoring the cleared factors at \(E(s,0)=s\), including the \(s^{-2}\) scale product, gives
\[
 P_0 h_*=
 \frac{s^{13}}{s^{-2}}\,
 \frac{324d A_\tau(b^2\rho^{-3}+\rho^{-4})}{s^4}
 =54 A_\tau(1-\rho^2)(b^2\rho^{-3}+\rho^{-4})s^{11}>0.
\tag{2}
\]
There is no degeneracy of this target contraction at a fixed admissible \(b\).

Take the real formal transpose of the two-component operator on a nonzero nonnegative smooth compact spectral test in \(I\). This yields real polynomial-in-\(w\) amplitudes \(f,g\) supported in \(I\), killing the actual five vector optical rows and having nonzero cubic pairing by (2). For a fixed centered even compact unit bump \(\chi\) in the common positive reserve, \(T=\partial_1^2-\partial_2^2\), lift using the physical conditional Fourier differences proportional to
\[
 \widehat{T\chi}(k)\,f(s,w)/q(s)\quad(s\in I),\qquad
 \widehat{T\chi}(k)\,\rho\,g(\rho s,w)/q(s)\quad(s\in I/\rho).
\]
They vanish elsewhere. The factor \(\rho\) cancels the true high-color Jacobian, both in the optical and target integral. Replacing \(w^j\) by \((-\Delta_x)^j\) gives actual real smooth compact signed conditional densities with zero mass and first spatial moment at every color. Opposite sufficiently small amplitudes preserve positivity and unit normalization. The optical equality is genuine for the complete physical \(H_{\rho,b}\) via (1), hence true HIT/MISS equals everywhere. Only the \(w=0\) coefficients contribute degree-two spatial moments, with \(\int xx^\top T\chi\,dx=2\,\mathrm{diag}(1,-1)\). Equation (2) makes the true selected covariance contrast nonzero, trace-free, at common center. Positive tensor/support reserves allow differing same-world selected intrinsic-isotropic shears.

## 3. Touching \(\rho U=L\): adjust the weighted endpoint row

Use the separately accepted hard-annulus scalar endpoint Green-flux construction (optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md). Its fourth-order \(\mathcal L_z=\sum_{j=1}^4 c_j(s,z)D_s^j\), \(z=r^2\), is independent of the scalar coefficients multiplying the three optical overlap pieces. It annihilates every actual piecewise combination with these branches by the same normalized derivative Wronskian and weak fifth-order edge factors. Thus it annihilates the new \(H_{\rho,b}\) as a distribution in the spectral interval: in each active region the derivative is a fixed scalar combination of
\[
 g_o=\sqrt{1-zs^2},\quad
 g_i=\sqrt{1-zs^2/\rho^2},\quad
 g_x=s^{-1}\sqrt{(1-zs^2/\ell^2)(1-zs^2/u^2)}.
\]
The possible residual distributions at the actual transition points are killed by the same fifth-order edge factors. The held DC facts \(c_4(s,0)\ne0\) and \(\mathcal L_0 s^3=0\) are unchanged.

Retain the old rational order-two branch operators \(M_{i,x},M_{o,x}\) and endpoint rational functions \(A_{\rm e}(z),B_{\rm e}(z)\), defined by
\[
 zA_{\rm e}=(M_{i,x}g_o/g_o)|_U,\qquad
 zB_{\rm e}=(M_{o,x}g_i/g_i)|_L.
\]
They are regular at zero, with \(A_{\rm e}(0)=-3D/U,\ B_{\rm e}(0)=3D/L,\ D=\rho^{-2}-1>0\). The scalar branch operator still has \(M_0=-s^{-1}D_s^2-2s^{-2}D_s\), so \(M_0D_s(s^3)=-18/s\).

The outer active derivative of the actual new transfer is \(-4r\,g_o/(\pi Z_b)\); the weighted inner derivative is \(-4b^2\rho r\,g_i/(\pi Z_b)\). Thus prescribe the two endpoint Green functionals
\[
 {\mathsf B}_U(f)=B_{\rm e}(z)(M_{i,x}D_s f)|_U,\qquad
 {\mathsf B}_L(f)=\frac{A_{\rm e}(z)}{b^2\rho}(M_{o,x}D_s f)|_L.
\tag{3}
\]
The fixed \(b>0\) makes this well defined; no uniform inverse as \(b\downarrow0\) is asserted. Evaluated on the actual physical transfer, away from a finite set of endpoint transition and rational singular frequencies, these rows annul the cross and undesired clear derivatives (or constants) and give
\[
\begin{split}
 {\mathsf B}_U(H_{\rho,b})&=
  -\frac{4r}{\pi Z_b}z A_{\rm e} B_{\rm e}\sqrt{[1-U^2z]_+},\\
 {\mathsf B}_L(H_{\rho,b})&=
  -\frac{4r}{\pi Z_b}z A_{\rm e} B_{\rm e}
                 \sqrt{[1-(L/\rho)^2z]_+}.
\end{split}
\]
At touching these actual roots and physical activity flags coincide exactly. On the smooth cubic test at DC, however,
\[
 {\mathsf B}_U(s^3)|_0=-54D/(UL),\qquad
 {\mathsf B}_L(s^3)|_0=54D/(b^2\rho UL).
\]
Their negative boundary difference is
\[
 \frac{54(\rho^{-2}-1)}{UL}(1+1/(b^2\rho))>0.
\tag{4}
\]

The held triangular Green-coefficient solve prescribes endpoint derivatives of the auxiliary test through order 3, now matching (3); all eight rational jets remain regular at zero because \(c_4(L,0)c_4(U,0)\ne0\) and \(b>0\). A common real polynomial in \(z\) clears the denominators with its value 1 at DC. Two-endpoint Hermite interpolation coefficientwise gives a real polynomial auxiliary \(b_{\rm test}(s,z)\) of \(s\)-degree at most seven. Its adjoint output \(F=\mathcal L_z^* b_{\rm test}=\sum z^m f_m(s)\) is a bounded ordinary spectral function on the closed interval. Green identity, the actual weak interior annihilator and equality of the cleared physical endpoint rows give \(\int_L^U H_{\rho,b}(rs)F(s,r^2)ds=0\) away from the finite exceptional set, then everywhere by continuity of the physical integral. No spectral atom or unbounded source is required. At DC the same Green identity and \(\mathcal L_0s^3=0\) give the nonzero \(\int s^3 f_0\) in (4).

The actual physical conditional spin lift \(q(s)^{-1}\sum_m f_m(s)(-\Delta_x)^m T\chi\) preserves the common flux/centroid and compact support; a sufficiently small opposite amplitude preserves positivity using the full closed-band baseline reserve. Optical fields and true square law coincide exactly. Equation (4) changes the selected covariance trace-freely, hence true selected-isotropic shear differs with the usual positive tensor/support slack.

## 4. Scoped conclusion

For any fixed \(0<b\le1\), \(0<\rho<1\), these exact lower constructions produce genuine different-cubic-target positive equal-law sources for strict overlap \(\rho U>L\) or touching \(\rho U=L\), in the same calibrated unit-efficiency zero-phase broadly variable prior. The proof only substitutes actual constant optical scalar coefficients and repeats the checked physical edge/Green identities. It does not assert strict separation recovery here (the independent forward/upper proof handles it), a result at \(b=0\), a bound uniform as \(b\downarrow0\), generic radial amplitude masks, unknown b or changing b with wavelength, any finite-dose rate or instrument performance. The full hard-annulus answer is the special case \(b=1\); the new two-zone result requires its own audit before use.
