# Two smooth exclusive spectral tags for d=(s²,s⁴): a robust conditional design

**Reviewed scope:** Fixed orientation γ>0 triangle in T2,T3 contrasts, two independent tags / three exclusive HIT categories, direct ideal raw contrast shot majorant <4.58 vs 8 for stated coordinate comparator, not global design optimum, attained shear RMSE/Fisher or read savings. Actual known spectrum/selected target normalization and independent spatial acceptance.

**Analytic design for a stipulated equal-kernel categorical law, not a device or a globally optimal experiment.** Use the existing clear-Airy tag model with known spectral throughput, unit-gain weighting or matched prewindow throughput target (so \(a=\tau/\eta\) constant), compact known inverse-cutoff interval \(s=m+\Delta u,\,-1\le u\le1,\ 0<\Delta<m\). Any two fixed spatial conversion factors multiplying \(s^2,s^4\) can be carried through the coefficients. Three exclusive hit categories mean two tags plus their residual. True pooled MISS is still one category, with zero score. This design uses each incident photon only once.

## Exact row span and a declared optimization problem

Take \(z(u)=(T_2(u),T_3(u))=(2u^2-1,4u^3-3u)\). Multiplying the second row by \(u\) yields \(2uT_3=T_4+T_2\). With \(1,s\) and the two contrast rows and their \(s\)-weighted counterparts, both coordinates of d are exactly represented. Explicitly, modulo an affine function of \(s\),
\[
 s^2=(\Delta^2/2)T_2,\qquad
 s^4=(3m^2\Delta^2+3\Delta^4/8)T_2
     +(3m\Delta^3/4)T_3+(\Delta^3/4)s T_3 .
\]
Thus the actual quartic phase uses a cubic contrast and its *already available* cusp-weighted centroid row, not a third label. The one-tag impossibility for simultaneously spanning \(s^2,s^4\) follows by the degree cross-multiplication argument in the existing weighted-tag donor. That is minimality only in the stated DC row architecture.

For any affine encoding \(p_j(u)=b_j+M_jz(u)\) with three exclusive probabilities, minimize the robust raw-mark objective
\[
  \sup_{u\in[-1,1]}\lambda_{\max}\!\left(\sum_j p_j(u)D_jD_j^\top\right),
 \quad \sum_j p_j(u)=1,\ p_j(u)\ge0,\quad \sum_j p_j(u)D_j=z(u).
\]
Here \(D_j\) is the actual two-vector recorded when category j hits. This is an interpretable majorant on conditional shot covariance calibrated in standardized contrast units, not a Fisher/risk optimum. Unknown capture at a pose cannot make the majorant too optimistic since the conditional marks are multiplied by a genuine hit probability. We optimize its one-dimensional attenuation exactly within the following fixed orientation and equal-baseline family.

## Smooth triangular encoding and exact reserve

Let \(v_0=(-1,0)\), \(v_\pm=(1/2,\pm\sqrt3/2)\), \(p_j=(1+\gamma v_j^\top z)/3\), \(D_j=2v_j/\gamma\). The \(v\)'s have zero sum and \(\sum_jv_jv_j^\top=3I/2\); this verifies the decoder exactly and also means \(\sum p_j=1\). Let \(A=\max_{u,j}(-v_j^\top z(u))\). Symmetry in u and a derivative check give
\[
 t_*=(2\sqrt7-1)/(6\sqrt3),\qquad
 A=\tfrac12+t_*^2+4\sqrt3\,t_*^3,\qquad 1<A<6/5.
\]
Indeed \(v_0\) contributes at most one. For the other vertices minimize \(u^2-\tfrac12-\tfrac{\sqrt3}{2}|4u^3-3u|\) on \(0\le u\le1\). On \([0,\sqrt3/2]\) its sole interior minimum is at \(t_*\), and stationarity gives the displayed A. At \(u=1/2\) the deficit is \(1/4+\sqrt3/2>1\). On \([\sqrt3/2,1]\) the function decreases to \((1-\sqrt3)/2>-1\). The exact inequalities \(t_*<5/12\), \(\sqrt3<7/4\) bound A by \(\tfrac12+25/144+875/1728<6/5\). Thus \(\gamma=5/6\) is a strictly positive probability reserve, and \(\gamma=1/A\) is the true largest admissible attenuation parameter in this family if boundary zeros are allowed.

Expanding the three rank-one matrices, the uncentered conditional second matrix, given a hit at this cutoff, has eigenvalues \(2/\gamma^2\pm\|z\|_2/\gamma\); the traceless linear part follows directly from the third moments of the three regular vertices. Its worst maximum eigenvalue is exactly \(2/\gamma^2+\sqrt2/\gamma\) since both endpoints have \(\|z\|=\sqrt2\). It decreases with \(\gamma\), so saturation is the exact optimizer within this one-parameter family, not all encodings. The strict \(\gamma=5/6\) choice gives
\[
 72/25+(6/5)\sqrt2<4.58 .
\]
For the simple independent-coordinate use of the same three exclusive categories \(p_1=(1+z_1)/4,p_2=(1+z_2)/4,p_0=1-p_1-p_2\), decode with \(D=(4\,1_1-1,4\,1_2-1)\) on HIT. The raw second matrix has diagonal \(3+2z_i\), off-diagonal \(-1-z_1-z_2\), maximum eigenvalue at most 8 by convexity on the containing square and exactly 8 at \(z=(1,1)\). This cleanly isolates a probability-design gain for the same two standardized contrasts. Any across-row deconvolution must still retain the actual joint covariance; the bound compares shot majorants, not attained shear RMSE.

At a physical pose under the stipulated common conditional hit kernel, the actual vector mark is \(D_j\) on a category hit and 0 on MISS. Thus the raw second matrix is bounded by \(J_1(x)[72/25+(6/5)\sqrt2]I\), with \(J_1\le\bar\eta=\int\eta d\nu\). Relative to the known prewindow \(\bar\eta\), normalized contrast-mark variance is bounded by this constant divided by \(\bar\eta\) per incident. There are \(n\) actual incident trials and a fixed known pose-design dilution; no normalization by the count of hits, no invented new shot arm, and no electronic covariance claim.

## Conditioning versus normalized coordinate tags and the physical boundary

If the normalized admitted \(\eta\,d\nu/\bar\eta\) law in u has density \(\ge c_*>0\) relative to uniform \([-1,1]\), the residual Gram in \(T_2,T_3,T_4\) after affine terms has minimum eigenvalue \(\ge c_*/6\). Check in the uniform law using \(T_2=4P_2/3-1/3,\ T_3=8P_3/5-3P_1/5,\ T_4=64P_4/35-16P_2/21-1/15\). If the Legendre coefficients in degrees 2,3,4 are \(C_2,C_3,C_4\), the inverse coefficient norm squared is at most \(9C_2^2/8+25C_3^2/64+2025C_4^2/4096\), at most six times \(\sum C_j^2/(2j+1)\). Taking the infimum over affine subtraction and applying the density floor proves the bound. The available rows recover this chart by fixed triangular mixing: \(T_4=2uT_3-T_2\). Converting \(uT_3\) to \(sT_3\) costs the known factor \(1/\Delta\) for a *standardized quartic*; this is not a uniform physical narrow-band bound or a claim from support without density coverage. In the actual unstandardized d coordinate expansion above this factor is compensated by the \(\Delta^4\) row coefficient.

For comparison, direct range-normalized coordinates \(z^{\rm dir}_j\) from \(s^2,s^4\) are each mapped to [−1,1]. Write \(\beta=\Delta/m\). The quartic direct row's \(u^4\) coefficient is \(\beta^3/[4(1+\beta^2)]\); the only \(u^5\) term in the augmented two-tag span is from \(u z^{\rm dir}_2\), so that coefficient must be zero in any exact representation of \(T_4\). Consequently the direct quartic tag coefficient must be exactly \(32(1+\beta^2)/\beta^3\), versus the Chebyshev reconstruction \(2uT_3-T_2\). For the actual \(s^4\) target this forces at least \(4m^3\Delta(1+\beta^2)\) on the direct contrast, while the displayed Chebyshev tag coefficients are of order \(\Delta^2\) on a known fixed m chart. These are comparisons of normalized contrast conditioning and exact coefficient/noise upper budgets, not a universal lower on full-likelihood estimators or a guarantee of equal gain for actual science. For general selected target weights additional contrast directions may be required; the design applies unchanged to any two bounded contrast coordinates that satisfy the actual \(a,ad\) span, but is not a generic three-direction optimization.

Finally smooth strictly positive abstract probabilities do not imply exact physical realizability. The separately audited finite globally unitary causal boundary prevents **any** finite closed full-band port family from providing these exact \(s^2,s^4\) DC span identities, although positive rational approximants on the compact admitted band exist. Use actual calibrated probabilities and common spatial/temporal kernels. If their residuals are \(\epsilon_j\), the known decoder incurs at most \(\max_j\|D_j\|\sum_j\epsilon_j\) pointwise contrast bias, and the resulting true phase cross-row residual costs at most \(2R\|d-\tilde d\|_{L^1}\) for shifted positions of norm ≤R with exact pure phase moments. This is an optical-model allowance with the usual SPD guard, not a port calibration or read saving. No execution, hardware, or new optical evidence.

Physical boundary dependency: optics_equal_kernel_spectral_ports_passive_causal_realizability_independent_audit_20261223.md. Weighted categorical and phase-row dependencies are the separately audited continuum-tag donors.
