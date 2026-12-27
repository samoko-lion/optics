# Frozen 15×15 score bound with an actual point anchor

**New reconstruction from the preserved analytic large-crop proof; not original file bytes.** Uses the unmodified nominal signed row, not a new estimator, optical simulation or such an error measurement.

Keep the registered 15×15 top hats, \(p=0.10''\), nominal normalized monochromatic Airy \(p k_c=5\), aligned \(a\in[1.0200,1.0212]\), known admitted incident flux, and compact radial prior of the [nominal certificate](../airy_capture_size_bounds/PROOF.md). Its half-light lower radius \(0.059''\) gives intrinsic \(M_2\ge m_*=0.17405\) pitch². Copy the one-representative row \(w_X\) from the exact integer \`weights0\` literal in [the authenticated nominal 15×15 checker](../airy_capture_size_bounds/verify_larger_stamp_upper.py) (integer scale \(10^{-10}\)); \(w_Y\) is the transpose. Do not spread weights over reflected pixels. Extend both by zero outside the retained cells. Let \(s=w_X+w_Y\), \(q=w_X-w_Y\), and use \(W_s,W_q\) for the corresponding piecewise constant spatial weights, excluding the explicit factor \(\pi\).

For the nominal matched-point-subtracted scores \(T_0=X_0+Y_0\), \(Q_0=X_0-Y_0\), \(D_0=Q_0/T_0\), the certified shell error \(e<3.276\times10^{-7}\) per diagonal yields
\[
  T_0\ge T_*=(1-2e_*)m_*=0.17404988596244,\qquad
  |D_0-d(g)|\le b_0=\frac{2e_*}{1-2e_*},
  \quad e_*=3.276\times10^{-7},\quad d(g)=\frac{2g}{1+g^2}.
\]
Indeed the two diagonal error coefficients in \(Q_0-d(g)T_0\) have absolute values summing to 2. The model interval has \(|D_0|<0.044\) and \(d'(g)>1.99\).

Let the actual registered normalized science PSF be \(P_s\), the point projection used for subtraction come from normalized \(P_r\), and the sheared intrinsic probability be \(\nu\). For a row \(W\), the score is \(\pi\langle W,P_s*\nu-P_r\rangle\), at the same absolute known incident normalization. Define
\[
 E=\frac{\|P_s-P_0\|_1+\|P_r-P_0\|_1}{2}.
\]
Pairing a bounded weight with the signed mass-zero error and centering that weight at its middle value bounds its effect by \(\pi E\,\operatorname{osc}(W)\), including zeros. The frozen recorded rows have \(O_s=\operatorname{osc}W_s=64.8329862844\) and \(O_R=\sup_{|d|\le 0.044}\operatorname{osc}(W_q-dW_s)=95.548538306\). Exact row enumeration with the outside value zero and convexity in \(d\) reduce the latter check to the two endpoints; the converse endpoints are mirror-transpose paired. These are weight ranges, not estimates of measured scatter.

For actual \(D=(Q_0+\Delta Q)/(T_0+\Delta T)\), the identity \(D-D_0=(\Delta Q-D_0\Delta T)/(T_0+\Delta T)\) gives the following upper on the diameter of equal calibrated observations:
\[
 U(E)=\frac{2}{1.99}\left[
 b_0+\frac{\pi E O_R}{T_*-\pi E O_s}
 \right],\qquad T_*>\pi E O_s .
\]
One can substitute \(b_R/(T_*-b_T)\) for the norm-based fraction if the signed projected residuals have separately certified bounds \(b_R,b_T\) in the same score units. Matched actual \(P_s=P_r=P\) gives \(E=\|P-P_0\|_1=2\delta\). A relative science/reference mismatch without an absolute nominal anchor does not bound \(E\). Corrected-score equality requires a common known applied point projection or equality of the calibrated projected reference means as part of the joint observation; equal raw science across unrelated point states is insufficient. For the upper one must retain the relevant native means (ideal native counts do); arbitrary common noninjective censoring is not enough.

The recorded conservative rational checks with \(\pi<22/7\) give \(U(10^{-7})<0.000175\), \(U(6.70\times10^{-7})<0.001164\), and \(U(1.60\times10^{-11})<6.863\times10^{-7}\). Here the inputs are **full \(L^1\)** when point and science match, not probability TV. The first value is the [joint quantitative result](QUANTITATIVE_RADIUS.md) only after the 3×3 witness is separately preserved in that same registered common \(P\). The latter two are isolated upper fences, not lower-existence radii. This is absolute identification diameter and no practical or finite-dose claim.
