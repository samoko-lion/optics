# Actual adaptive attenuation lower for the complex rational Airy chart

**Reviewed scope:** Actual ordinary HIT/MISS exact same-law null, all four tag contrasts attenuated by known λ, same fixed admitted chart and positive compact support. True category floors and adaptive KL give subpower lower with effective nλ², bounded count positive floor. Pairs with independently audited iid upper on same prior, fixed X with fitting square; no unknown m, no hardware. Centered actual Q (otherwise W(-k) convention).

**Proposed analytic lower subsequently independently reviewed.** It concerns the actual full categorical experiment with known non-even complex-inner rational chart, \(d=(s^2,s^4)\), and a fixed bounded pose patch. The lower depends on \(n\lambda^2\), with exact ordinary equality and no fictitious additional independent observations. If joined to the separately audited same-class upper, it matches the subpower inversion scale at the same effective dose, not constants or a hardware threshold.

## One fixed chart and two physical candidate sources

Use cutoff \(\kappa\) on a fixed compact positive interval, with known incident density \(q(\kappa)\) positive and bounded below on some interior subinterval. Set \(s=1/\kappa,\ d(\kappa)=(\kappa^{-2},\kappa^{-4})\), unit efficiency and normalized clear Airy conditional optics. Fix the actual square \(Q\), centered at the registered origin and bounded registered pose domain, and \(W=\widehat{\mathbf 1_Q}/|Q|\). Use a single genuinely paid incident with either a tag HIT, residual HIT, or pooled true MISS. The four measured tag probabilities are
\[
 h_j=p+\lambda w_j,\qquad p=1/12,\quad
 w_j(\kappa)=\frac{\kappa^{4-j}}{(1+\kappa^2)^2},\quad j=0,1,2,3,\qquad
 |\lambda|\le1/24 .
\]
The residual probability is \(1-\sum h_j\). Thus every measured tag has a floor \(1/24\), and the residual a floor \(1/2\), uniformly; the common spatial/polarization/time law is stipulated at each cutoff. For each fixed known nonzero \(\lambda\) this is the independently audited complex-inner chart with exact full-law recovery. The physical transfer parameters, including \(\lambda\), are shared between the two alternatives, and fixed across all trials of any one experiment. We allow a known different \(\lambda=\lambda_n\) in a different count experiment; a policy cannot adapt it on the fly.

Choose a small active spectral neighborhood \(I\) about an interior \(\kappa_0\), put \(x_0=d(\kappa_0)\), and take a common centered compact probability baseline \(f_0\), with strict positive shape, support and target-shear slack, in the *post-shear pre-phase* plane. Choose a centered smooth compact unit bump \(\chi\) so that all its translates by \(a_\kappa=x_0-d(\kappa)\) on \(I\) are strictly inside the baseline's positive region. This uses only continuity of the known shift on the physical admitted interval; it does not require the analytic continuation of those spatial translates to zero cutoff. Pick a fixed nonnegative smooth spectral bump \(\varphi\) supported compactly in \(I\), positive on an inner subinterval, and put \(A(\kappa)=(1+\kappa^2)^4\). The target here is true incident covariance, \(\tau=1\).

Let \(L_\varrho\) be the actual clear-Airy cutoff operator acting at a fixed radial Fourier frequency \(\varrho=|k|\):
\[
 L_\varrho=\kappa(\kappa^2-\varrho^2)\partial_\kappa^2+
                       (2\kappa^2-3\varrho^2)\partial_\kappa .
\]
The audited distributional identity \(L_\varrho H_\kappa(\varrho)=0\) holds through the transmitting cutoff; \(H\) and \(H'_\kappa\) are continuous there, \(H''_\kappa\) locally integrable. Denote the two pieces of the formal transpose by \(L_\varrho^t b=A_0[b]+\varrho^2 B_0[b]\), with \(A_0[b]=(\kappa^3b)''-(2\kappa^2b)'\) and \(B_0[b]=-(\kappa b)''+(3b)'\). Here \(t\) on the operator denotes the real bilinear transpose, not complex adjoint.

## Spectral null and its true tensor target

On \(I\) define \(g(\kappa)=A(\kappa)L_0 d_1(\kappa)=2A(\kappa)/\kappa\). In \(L^2(\varphi\,d\kappa)\), let \(r_m=g-\Pi_{\operatorname{span}(\kappa,\ldots,\kappa^m)}g\) and \(u_m=r_m/\|r_m\|_{\infty,I}\). Then
\[
 \int \varphi u_m \kappa^j\,d\kappa=0\ (1\le j\le m),\qquad
 \int \varphi u_m g\,d\kappa
       =\|r_m\|_{L^2(\varphi)}^2/\|r_m\|_{\infty,I}.
\]
Indeed \(\kappa r_m\) is a real polynomial of degree at most \(\max(8,m+1)\) with value \(2\) at zero. Polynomial evaluation at zero from an interior interval where \(\varphi>0\) costs \(e^{C(m+1)}\) in \(L^2\) by Legendre extrapolation, giving \(\|r_m\|_{L^2(\varphi)}\ge e^{-C(m+1)}\). Propagating to all of the fixed \(I\) gives \(\|r_m\|_{\infty,I}\le e^{C(m+1)}\|r_m\|_{L^2(\varphi)}\); division by positive \(\kappa\) on \(I\) is a fixed factor. Thus \(\int\varphi u_m g\ge e^{-C(m+1)}\). Moreover, \(\kappa u_m\) is the above degree polynomial with uniformly bounded sup on \(I\), so Markov and division by \(\kappa\) give \(\|u_m^{(j)}\|_{\infty,I}\le C(m+9)^{2j}\) for \(j=0,1,2\). This last bound is on the normalized residual, not obtained by dividing two unrelated norm estimates.

Put \(b_m=A\varphi u_m\) and \(v_m=\int b_m L_0 d\,d\kappa\). Its first component is the strictly positive target pairing above, since \(L_0 d=(2/\kappa,12/\kappa^3)\). Choose a unit spatial direction \(e_m\perp v_m\). Use the signed conditional dipole perturbation whose Fourier transform is
\[
 \widehat\psi_{\kappa,m}(k)=q(\kappa)^{-1}(ik\cdot e_m)\widehat\chi(k)
          e^{-ik\cdot a_\kappa}\,[A_0[b_m](\kappa)+|k|^2B_0[b_m](\kappa)] .
\]
It is zero outside the fixed active spectral support. In real position it is a real combination of the fixed shifted dipole \(\partial_{e_m}\chi\) and its signed Laplacian, with \(q^{-1}\) bounded on that support. It has zero conditional mass. The spectral coefficient derivatives just counted show that the perturbation's spatial sup is \(O((m+9)^4)\) uniformly, with support strictly inside the same baseline disk. Therefore the physical alternatives \(f_\kappa^\pm=f_0\pm t_m\psi_{\kappa,m}\) with \(t_m=t_*(m+9)^{-4}\) for a sufficiently small fixed \(t_*>0\) have \(f_\kappa^\pm\ge f_0/2\), unit conditional masses, compact support and uniformly strict reserves. No derivatives of \(q\) are needed.

For the aggregate true first moment the dipole contributes \(-e_m\int A_0[b_m]=0\) because \(L_0 1=0\). Its true raw second matrix contributes
\[
 -\int A_0[b_m]\,(a_\kappa e_m^\top+e_m a_\kappa^\top)\,d\kappa
 =v_m e_m^\top+e_m v_m^\top ;
\]
the order-three spatial correction has zero second moment, and \(a_\kappa=x_0-d(\kappa)\). Thus the true central tensor gap between the positive source worlds is \(2t_m(v_m e_m^\top+e_m v_m^\top)\), nonzero and traceless. This is an actual change in source covariance, not a registered phase shift. Its norm is \(\ge e^{-C(m+1)}\), absorbing only the polynomial attenuation. The two positive tensors with common trace determine distinct determinant-one SPD shears with separation \(\ge c e^{-Cm}\) on the strict compact bracket; the direction can vary with \(m\), but the bracket constants are fixed. Pull back each whole conditional source by that world's common positive determinant-one shear to obtain exact aggregate intrinsic isotropy and preserve strict compact support slack. No constraint of fixed *individual* chromatic centroid or exact intrinsic size is assumed.

## Ordinary equality, rational weighted analytic kernels, and the actual law

Before any window, the ordinary intensity difference has the spatial Fourier factor \(2t_m(ik\cdot e_m)\widehat\chi(k)e^{-ik\cdot x_0}\int H_\kappa(|k|) L_{|k|}^t b_m(\kappa)\,d\kappa=0\). The phase-aligned translates removed the supplied optical \(d\); the exact Airy adjoint identity then applies. Thus ordinary HIT and true pooled MISS are **exactly equal at every pose**, not merely close, for every \(m\).

For one \(w_j\) branch, the same frequency integral with \(w_j H_\kappa\) has spectral pairing
\(\int b_m L_\varrho(w_j H_\kappa)\,d\kappa\).
No boundary terms occur on the active interior support, and the transmitting threshold is handled by the same audited weak identity. The nonzero terms after using \(L_\varrho H=0\) are
\[
 \kappa(\kappa^2-\varrho^2) w_j'' H_\kappa+
 (2\kappa^2-3\varrho^2)w_j'H_\kappa+
 2\kappa(\kappa^2-\varrho^2) w_j' \partial_\kappa H_\kappa .
\]
The cutoff derivative here is at **fixed** spatial frequency. On the transmitting unit disk after \(k=\kappa \xi\),
\(\partial_\kappa H_\kappa=(4/\pi)\kappa^{-1}|\xi|\sqrt{1-|\xi|^2}\); outside the cutoff the ordinary remaining weights are zero, with no delta. In these terms replace the factors by \(\kappa^3(1-|\xi|^2)w_j''H_1\), \(\kappa^2(2-3|\xi|^2)w'_j H_1\), and \(2(4/\pi)\kappa^2(1-|\xi|^2)|\xi|\sqrt{1-|\xi|^2}w'_j\), respectively.

The aperture and dipole multipliers multiply those terms by
\[
 (|Q|/(2\pi)^2)\,\kappa^2 W(\kappa\xi)(i\kappa\xi\cdot e_m)
       \widehat\chi(\kappa\xi)e^{i\kappa\xi\cdot(x-x_0)} .
\]
The frequency integral is over the **fixed unit disk**, with actual normalized native square factor \(W\). The factor \(A=(1+\kappa^2)^4\) from \(b_m\) clears the rational denominators of both \(w'_j\) and \(w''_j\). All remaining cutoff polynomials vanish at zero at least to order five after area and dipole factors; the angular edge weights in \(\xi\) are fixed integrable functions. The resulting cutoff kernel \(K_{j,x,e_m}(z)\), paired against \(\varphi u_m\,d\kappa\), is entire of uniform exponential type in \(z\) up to a fixed polynomial growth, since square and source factors have compact support and poses and unit \(e_m\) are uniformly bounded. It vanishes at zero. This analyticity is of the rescaled actual likelihood perturbation in the cutoff variable after phase alignment and denominator clearing; it does not analytically continue an uncalibrated detector, move a physical cutoff outside the band, or approximate the actual aperture.

Taylor's degree-\(m\) remainder on the positive physical cutoff interval is \(\le C(C_1/m)^m\) by taking Cauchy radius proportional to \(m\). The nonconstant Taylor terms through degree \(m\) cancel by the fixed spectral projection. Thus for every allowed pose
\[
 |\Delta J_{w_j}(x)|\le C t_m(C_1/m)^m,\qquad
 |\Delta J_{h_j}(x)|=|\lambda|\,|\Delta J_{w_j}(x)| .
\]
The residual HIT changes by minus the sum of those four differences and MISS is unchanged. The factor \(\lambda\) is exact because the pooled ordinary row is exactly equal. There is no second independent pooled record.

## Effective count and matching scope

Every true baseline hit/total miss has uniform positive margins on the bounded pose closure, since normalized Airy capture over the actual nonzero square is strictly between zero and one on the compact real geometry. The branch routing margins also give a positive baseline floor for each of the four tags and residual, uniformly in all \(|\lambda|\le1/24\); physically dominated positive alternatives inherit them. The one-incident categorical KL at any common pose is at most \(C\lambda^2 t_m^2(C_1/m)^{2m}\) by the squared-probability-difference bound with these positive floors. For any common causal registered pose policy (including randomized policies), the choice of pose conditional on the same history contributes zero KL. Thus full-record \({\rm KL}\le Cn\lambda^2(C_1/m)^{2m}\). The same statement with extra data requires an identical conditional kernel; it does not give an uncharged independent source- or phase-revealing reference.

Write \(N=n\lambda^2\). For \(N\) above a fixed threshold choose \(m=\lceil\log N/\log\log N\rceil\), increased to a fixed floor if needed. The KL is \(\le1/8\) eventually for all \(N\), and equal-prior testing plus Pinsker lower bounds minimax RMSE by a constant times the shear separation. When \(N\) is bounded, fix a sufficiently large \(m\) for that bounded range and retain a positive constant lower. At \(\lambda=0\) all actual branch differences are identically zero, including any fixed such physical pair. Thus one may state the all-\(n\) uniform result
\[
 R_{n,\lambda}\ \ge\
 c\exp\!\left[-C\frac{\log(e+n\lambda^2)}
                     {\log\log(e^e+n\lambda^2)}\right]
 \qquad (n\ge1,\ |\lambda|\le1/24)
\]
for the actual full categorical experiment. This is a worst-case lower for policies, not a complexity bound for polynomial summary methods. It also covers fixed known \(\lambda=\lambda_n\) varying across \(n\) without making any adaptive-choice claim about \(\lambda\) within a single experiment.

In the same exactly calibrated complex chart with same true incidence, bounded known poses, known d, compact broad parent and no informative extra observations, the higher-confluent signed-germ iid upper is \(C'\exp[-c'\log n_{\rm eff}/\log\log n_{\rm eff}]\) when \(n_{\rm eff}\) diverges, with bounded fallback otherwise, and \(n_{\rm eff}=n\lambda^2/[p(1-p)+|\lambda|]\) uniformly comparable to \(n\lambda^2\). Iid is a permitted causal policy. If that upper and this lower are both independently accepted on the shared source class, they match the effective-count subpower scale, not the constants. This is the abstract complex-response comparison only; the real-response even rational exact ambiguity is a distinct physical scope. No runs, data, practical detector precision, narrower spectral-source analytic/tied classes, or hardware validation are claimed.
