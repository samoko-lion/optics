# A gap-uniform algebraic Fourier modulus for two known clear-Airy cutoffs

**Internal analytic research record, independently cross-checked; human verification unrecorded.** Two admitted worlds share a fixed physically registered square \(Q\) of pitch \(p\), the same supplied exact two cutoffs \(\kappa_-\le\kappa_+\) in \([\kappa_{\min},\kappa_{\max}]\subset(0,\infty)\), and the same exact signed phase offsets \(d_\pm\). No lower on either band mass or cutoff spacing is needed. The weighted shifted pre-Airy source measures \(\nu_{w,j}\), \(j\in\{-,+\}\), are positive with total mass one in each world and uniform absolute compact support. Their tensor after subtracting the optical shift and centralizing is \(T_w=\tau_w S_w^2\) with determinant-one SPD \(S_w\), uniform positive isotropic intrinsic covariance floor, and a compact shear range. Individual conditional profiles can be nonradial and have arbitrary centroids; no spatial/spectral factorization. Normalization is per prewindow admitted incidence. We compare admissible fields, not analytic continuations of empirical noise.

Write \(h=\log(\kappa_+/\kappa_-)\) and assume a known modulus \(\|d_+-d_-\|\le\omega(h)\) with \(\omega(0)=0\), if the common phase is assumed continuous. Both optical shifts have a uniform absolute bound in the registered coordinates. On each of the two detector axes and the unit diagonal, suppose \(E\) bounds the **raw square-aperture Fourier discrepancy divided by the square area** on two fixed real intervals \([a,2a]\), \([-2a,-a]\), chosen below the smallest cutoff and away from square zeros as below. These intervals do not shrink when \(h\) does. The result is conditional on this Fourier input; a separate bounded-spatial-patch comparison can supply it, at a slower scale.

## 1. Separate the two signed analytic branches without a thin annulus

Use angular Fourier convention \(\widehat\nu(k)=\int e^{-ik\cdot y}\,d\nu(y)\). On one ray \(e\), let \(F_j(z)=\int e^{-iz e\cdot y}\,d(\nu_{1,j}-\nu_{2,j})(y)\). Each is entire with a common bound on any fixed complex disk from absolute compact support and the mass ceiling. The normalized physical aperture multiplier is \(W_e(t)=\sinc(pte_x/2)\sinc(pte_y/2)\), with \(\sinc u=\sin(u)/u\). Divide it only on the real intervals, never in a complex domain. The de-pixelized observed difference for real \(t\) is \(\sum_j H_{\kappa_j}(|t|)F_j(t)\), where the normalized clear Airy OTF near zero has **two different analytic restrictions**:
\[
 H_\kappa(|t|)=
 \begin{cases}
  1-A_\kappa(t),&t>0,\\
  1+A_\kappa(t),&t<0,
 \end{cases}
 \qquad
 A_\kappa(z)=\frac4\pi\int_0^{z/\kappa}(1-u^2)^{1/2}\,du .
\]
The branch of the root is one at zero and analytic for \(|z|<\kappa\); integration defines an odd analytic function. This is the normalized disk-overlap OTF, not a derivative expansion of the observed intensity and not a statement that the two restrictions agree analytically.

Fix \(R=\kappa_{\min}/2\), \(r=a/2\), and choose a predeclared \(0<a<R/10\) with \(pa\le\pi/2\). The known \(|W_e|\) on the intervals is then at least \((2/\pi)^2\), uniformly on all three rays. The two differences
\[
 B_+(z)=\sum_j(1-A_{\kappa_j}(z))F_j(z),
 \qquad
 B_-(z)=\sum_j(1+A_{\kappa_j}(z))F_j(z)
\]
are uniformly bounded by \(M\) on \(|z|\le R\), and their respective real node values on the indicated positive/negative intervals are bounded by \((\pi/2)^2 E\). Each branch includes **both bands**. This argument starts with continuous translated-aperture Fourier means; it is not an alias-free native-lattice claim.

For \(N\ge2\), use equally spaced nodes including both endpoints of each of the two intervals. On \(|z|\le r\), ordinary equispaced Lagrange interpolation gives
\[
 |B_\pm(z)|\le C E Q_0^{N-1}+\frac{R}{R-r}M q_0^N,
 \qquad Q_0=2\mathrm e(r+2a)/a=5\mathrm e,\quad
 q_0=(r+2a)/(R-2a)<1 .
\]
Indeed each numerator factor is at most \(r+2a\), and the product of denominators at node \(\ell\) is \((a/(N-1))^{N-1}\ell!(N-1-\ell)!\); summing and using \((N-1)!\ge((N-1)/\mathrm e)^{N-1}\) bounds the first term. The contour interpolation remainder on \(|\zeta|=R\) has product quotient at most \(q_0^N\) and Cauchy factor \(\le R/(R-r)\). The reflection of the nodes for the negative branch changes none of these constants. Taking \(N\) of order \(\log(1/E)/(\log Q_0+\log(1/q_0))\), rounded to a nearby integer, gives
\[
 \sup_{|z|\le r}|B_\pm(z)|\le C_a E^{\theta_a},
 \qquad
 \theta_a=\frac{\log(1/q_0)}{\log Q_0+\log(1/q_0)}.
\]
For any fixed target \(0<\theta<1\), \(a\) can be chosen once sufficiently small that \(\theta_a\ge\theta\). Constants (including Cauchy derivative constants) worsen as \(a\) shrinks; there is no uniform claim as \(\theta\uparrow1\). For \(E=0\), identity on either corresponding real interval gives that branch difference zero without interpolation.

## 2. Only *low-order* jets of one component need the gap

Put \(L=(B_-+B_+)/2=F_++F_-\) and \(K=(B_--B_+)/2=\sum_j A_{\kappa_j}F_j\). The jet coefficients of \(L\) through order two and of \(K-A_{\kappa_-}L\) through order two are \(O(E^\theta)\) by the disk bound and Cauchy's coefficient inequality. Exactly,
\[
 K-A_{\kappa_-}L=(A_{\kappa_+}-A_{\kappa_-})F_+ .
\]
The odd factor on the right has no constant or quadratic term. Its linear coefficient is
\[
 c_1=\frac4\pi(\kappa_+^{-1}-\kappa_-^{-1}),\qquad
 |c_1|\ge\frac4{\pi\kappa_{\max}}\,h\quad(h>0)
\]
by \(\kappa_-^{-1}-\kappa_+^{-1}=(e^h-1)/\kappa_+\). Therefore the respective \(z^1,z^2\) coefficients of \(K-A_{\kappa_-}L\) are precisely \(c_1F_+(0)\), \(c_1F_+'(0)\). Compactness also bounds these weighted band moments by a constant regardless of \(E\). With \(u=E^\theta\), this gives \(|F_+(0)|+|F_+'(0)|\le C\min(1,u/h)\). There is no division by either band mass and no complex-frequency division by an OTF or a vanishing factor.

The difference of the **de-shifted whole** characteristics is exactly
\[
 D_e(z)=e^{iz e\cdot d_-}L(z)+
       \left(e^{iz e\cdot d_+}-e^{iz e\cdot d_-}\right) F_+(z).
\]
The difference-of-phases factor vanishes at zero. Its first and second derivatives there are bounded by fixed constants times \(\|d_+-d_-\|\) under the absolute phase bounds. Thus neither \(F_+''(0)\) nor a division by another spectral gap is needed to bound the degree-two *aggregate* jet. Uniformly over the admitted worlds,
\[
 |D_e'(0)|+|D_e''(0)|
 \le C\left[u+\omega(h)\min(1,u/h)\right].
\]
At exact coalescence with common continuous phase, the offsets agree and the second term is identically zero; directly use \(D_e=e^{iz e\cdot d_-}L\). With a fixed noncoalescing phase pair at exact collision, this last argument is unavailable.

The first jets on two coordinate rays and the second jets on those plus the unit diagonal give the aggregate raw centroid and tensor. Centralization is Lipschitz on the bounded centroid bracket, and the shear map is Lipschitz on the fixed positive tensor bracket. For example
\[
 g(T)=\frac{(T_{11}-T_{22},\,2T_{12})}
             {\operatorname{tr}T+2\sqrt{\det T}}
\]
follows from the positive square root of a two-by-two SPD matrix and is smooth on that bracket. The displayed bound therefore applies (up to a fixed constant) to both tensor and reduced-shear differences.

## 3. Consequences and limits

* A common Hölder-\(\alpha\) phase envelope \(\omega(h)\le L_\phi h^\alpha\), \(0<\alpha\le1\), gives \(\|g_1-g_2\|\le C_\theta E^{\theta\alpha}\) **uniformly in the known gap**, since \(h\le u\) costs at most \(L_\phi u^\alpha\), and \(h>u\) costs at most \(L_\phi u h^{\alpha-1}\le L_\phi u^\alpha\). In particular a uniformly Lipschitz common phase gives \(E^\theta\) for every fixed \(\theta<1\). For noncoalescing phases and positive gap, use the explicit \(u+\|d_+-d_-\|\min(1,u/h)\) guard, not a gap-uniform conclusion.
* A known continuous general modulus can instead retain \(\sup_h\omega(h)\min(1,u/h)\); its convergence to zero follows by splitting at any fixed small \(h_0>0\), then taking \(u\to0\) and \(h_0\to0\). No separate trace/phase point record is supplied here. Phase offsets and cutoff lists agree exactly across the compared fields.
* The existing **admissible** pure-Airy patch-to-Fourier modulus, \(E\lesssim\log B/B\) with \(B=\log(1/\delta_{\rm patch})\), may be composed; this gives \((\log B/B)^{\theta\alpha}\), not an algebraic rate in spatial noise or a finite-dose lower bound. For a prescribed physical random-pose model this can feed the ordinary admitted-field fit, but no new read, detector, arbitrary-noise continuation, or sensor claim is included.
* This is distinct from assumptions of a spatial tag. There are only two optical branch equations; nothing here separates three or more unknown source characteristic functions, nor does it handle unknown cutoffs, relative phase errors, blind optical blur, arbitrary diffraction pupils, collapsed 1D scan data, or a finite observed spatial grid on its own.
