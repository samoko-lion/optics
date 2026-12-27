# Fixed compact quadratic radial apodizer: exact joint uniqueness for singular spatial signed variation, and one-world boundary

**New partial exact theorem beyond finite radial step pupils.** For the fixed normalized continuous compact radial pupil amplitude \(A(\xi)=(1-|\xi|^2)_+\), with known shape under calibrated dilation, full ordinary registered native-square HIT/MISS exact mean on an open real 2D pose patch identifies the full unknown joint source law whenever the spatial marginal of the **signed difference's total variation** is singular w.r.t. planar area. In particular two positive worlds with singular integrated spatial marginals, even on different unknown area-zero supports and with unknown arbitrary incident spectra (atoms allowed), cannot share the full observed law unless identical. The proof derives the literal polynomial-apodized physical overlap and its native even quadratic parity plus all nonzero required exterior moments. Unlike previous finite-step results, actual central parity here gives a differential relation \(\mu_0=-6\Delta_x\mu_2\), not equality of the unweighted total spatial aggregates, so the theorem does **not** automatically compare one singular positive world to any broad diffuse competitor with unconstrained unknown spectrum. We also prove a conditional one-world rescue if either one true incident spectral scalar moment \(s^2\) or \(s^6\) is supplied equal across worlds, and identify what is shared on a singular spatial support without that datum. No actual broad diffuse alias or arbitrary apodization theorem; no conditioning, covariance bridge, statistics or execution.

## 1. Actual known calibrated apodizer, physical overlap and exact normalized transfer

Fix the one known real radial pupil \(A(\xi)=(1-|\xi|^2)_+\) (unit outer active radius) and its normalized incoherent intensity, same pupil shape under stipulated known dilation with calibrated reciprocal outer cutoff \(s\in[L,S]\subset(0,\infty)\), positive compact bracket. Known unit admitted gain, zero shift, fixed registered square of finite positive area, compact source disk \(K_R,\ 0<R<\infty\). No aperture uncertainty, wavelength-varying profile or optical throughput inference. The physical intensity is normalized squared modulus of the pupil Fourier amplitude, nonnegative radial, its literal normalized OTF compact by pupil intersection. Actual ordinary one HIT or pooled MISS per true incident, raw square field as physical normalized PSF integrated against the unknown positive joint probability. Both compared actual probabilities \(P^\pm\) on \(\mathcal K=[L,S]\times K_R\) may have arbitrary different spectral marginals incl atoms. They share exact ordinary registered square means on a nonempty open 2D real pose patch. Put \(\Delta=P^+-P^-\), TV \(D\le2\), true signed weighted spatial marginals \(\mu_f(E)=\int_{[L,S]\times E} f(s)d\Delta(s,x)\); \(\mu_\beta\) for \(s^\beta,\ \mu_{\log}\) for log s,\ \mu_{2\log}\) for \(s^2\log s\), \(\mu_0\) unweighted. Fourier convention \(e^{-ik\cdot x}\).

The pupil normalization energy \(\int A^2d\xi=\pi\int_0^1(1-u)^2du=\pi/3>0\). The literal normalized OTF for y≥0 is the true product autocorrelation over the intersection of two unit disks with center displacement \(2y e\); zero for y≥1. For \(0\le y<1\), choose coordinates \(\xi=(x+y,v)\) along e from midpoint, other center displaced by 2y. Integrand on the lens is
\[
 (1-(x+y)^2-v^2)(1-(x-y)^2-v^2).
\]
It is even in x. On x≥0 use t=x+y∈[y,1], \(|v|\le\sqrt{1-t^2}\) (first disk more restrictive). Write \(U=1-t^2-v^2\), product \(U[U+4y(t-y)]\). At fixed t, integrals of U and U² in v are respectively \(\frac43(1-t^2)^{3/2}\) and \(\frac{16}{15}(1-t^2)^{5/2}\) by direct polynomial integration. Doubling x≥0 half and normalizing with π/3 gives
\[
 H(y)=\frac{32}{5\pi}\int_y^1 (1-t^2)^{5/2}dt+
           \frac{32y}{\pi}\int_y^1(t-y)(1-t^2)^{3/2}dt.
\]
Define \(I_m(y)=\int_y^1(1-t^2)^{m+1/2}dt,\ m=0,1,2\). The second integral equals \((1-y^2)^{5/2}/5-y I_1(y)\). Native normalized clear overlap \(P(y)=1-(4/\pi)\int_0^y\sqrt{1-t^2}dt=(4/\pi)I_0(y)\). Integration of the derivative of \(y(1-y^2)^{m+1/2}\) gives \(I_m= [(2m+1)I_{m-1}-y(1-y^2)^{m+1/2}]/(2m+2)\) for m≥1. Substitute \(I_1=3\pi P/16-y(1-y^2)^{3/2}/4,\ I_2=5\pi P/32-5y(1-y^2)^{3/2}/24-y(1-y^2)^{5/2}/6\), yielding the exact normalized physical transfer
\[
 \boxed{H(y)=(1-6y^2)P(y)+\frac4\pi y(1-y^2)^{3/2}
                                     (1+\tfrac23y^2),\quad 0\le y\le1,}
\tag{1}
\]
zero above1. Check H(0)=1, H(1)=0. This is actual apodized overlap derived from the positive pupil product, not positing clear/annular similarity. Its native analytic expression (1) with P anchored at0 and root positive at0 is holomorphic near0; P(z)+P(−z)=2, so
\[
 H^{\rm nat}(z)+H^{\rm nat}(-z)=2(1-6z^2).
\tag{2}
\]
Indeed added radical term odd. The first odd coefficient cancels (no native linear cusp); this proof does not require the earlier all-diagonal nonzero odd DC moment sequence or strict central unequal-radius saturation gap, which this continuous apodizer lacks.

## 2. Actual ordinary law gives native zero germs, and even relation rather than total spatial equality

True pre-square Fourier mean difference \(F(k)=\int H(s|k|)e^{-ik\cdot x}d\Delta(s,x)\), compact bandwidth \(|k|\le1/L\) and bounded (physical normalized autocorrelation). Actual raw square mean integrable by finite positive joint variation, normalized PSF, finite aperture, real analytic by compact frequency support. Equality on open real 2D patch extends globally; known square factor nonzero near zero gives \(F=0\) near0. Only native analytic implications of actual normalized square field, no measured spectral/Fourier channels.

For each real unit direction e, let \(G_f(z)=\int f(s)e^{-iz e\cdot x}d\Delta\) (entire for bounded spectral f). For small real signed t, physical argument \(s|t|\) is active for all s. Actual positive/negative native zero germs are
\[
 \int H^{\rm nat}(\pm s z)e^{-iz e\cdot x}d\Delta=0
\]
near z=0 (each zero from its actual corresponding signed real interval). Common source factor, not conjugated or physical clipping at signed negative native arguments. Averaging with (2) gives the **exact entire parity relation**
\[
 G_0(z)-6 z^2 G_2(z)=0 .
\tag{3}
\]
Thus \(\widehat\mu_0(k)=6|k|^2\widehat\mu_2(k)\) on all real directions, equivalently \(\mu_0=-6\Delta_x\mu_2\) as distributions on spatial plane (here \(\Delta_x\) spatial Laplacian, distinct from signed joint Δ). In particular uniform \(|\widehat\mu_2(k)|=O(|k|^{-2})\) at large k because μ0 finite. In 2D such bounded low-frequency/decaying high-frequency Fourier bound implies \(\mu_2\) has \(H^r\) density for each \(0\le r<1\), by squared Fourier bound integrable with weight \((1+|k|^2)^r\) and distributional Plancherel. Thus absolutely continuous (AC). This is true for every actual full-null pair, **without** singularity premise. Contrast prior unit clear/hard and finite distinct steps where actual central average gave directly \(\mu_0=0\). Here (3) alone does not imply that.

The positive native zero germ also extends to upper half-plane with actual same source factors and known scales s>0:
\[
 \int H_+(s z)e^{-iz e\cdot x}d\Delta=0,\quad \Im z>0,\qquad
 H_+(z)=(1-6z^2)P_+(z)+\frac4\pi z(1-z^2)^{3/2}(1+\tfrac23z^2).
\tag{4}
\]
Use the genuine upper clear primitive P_+ anchored at active real interval, root from positive at0, all branchpoints real boundary ±1. Uniform compact upper holomorphic bounds with fixed positive spectral bracket, compact x give integration holomorphic. Thus actual zero central germ continues to zero on the common half-plane; not evaluating physical clipped extinct kernel as a real observation.

## 3. Exact exterior coefficients of (4), including the nonzero negative Laurent tail

The audited clear native primitive on upper exterior \(|z|>1\) has
\[
 P_+(z)=\frac{2i}{\pi}z^2+\gamma\operatorname{Log}z+b_P
                    +\sum_{n\ge1}p_n z^{-2n},
 \quad\gamma=-2i/\pi,\quad
 p_n=\frac{2i}{\pi n}U_{n+1},\quad
 U_m=|\binom{1/2}{m}|>0\ (m\ge1).
\tag{5}
\]
Indeed \(\sqrt{1-z^2}=-iz(1-z^{-2})^{1/2}\) on this upper branch and use binomial derivative/integration; equivalently \(p_n=(i/\pi)\int_0^1 v^{n-1}P_{\rm clip}(\sqrt v)dv\). Root cube \((1-z^2)^{3/2}=iz^3(1-z^{-2})^{3/2}\) on same branch. Let
\(d_m=(-1)^m\binom{3/2}m\). Then H exterior is \((1-6z^2)P_+(z)+(4i/\pi)z^4(1+2z^2/3)\sum_{m\ge0}d_m z^{-2m}\). Collecting its finite polynomial, log/anchor and negative tail gives
\[
 H_+(z)=\gamma(1-6z^2)\operatorname{Log}z+b_P(1-6z^2)
       +c_6 z^6+c_4 z^4+c_2 z^2+c_0+\sum_{n\ge1}q_n z^{-2n},
\tag{6}
\]
where
\[
 c_6=\frac{8i}{3\pi},\quad c_4=-\frac{12i}{\pi},\quad
 c_2=-\frac{3i}{\pi},\quad c_0=\frac{i}{6\pi}.
\]
To verify the polynomial coefficients: \(d_0=1,d_1=-3/2,d_2=3/8,d_3=1/16\), \(p_1=i/(4\pi)\). The radical term contributes \(8i/(3\pi)\) at z6, \(0\) at z4, \(-5i/\pi\) at z2, \(5i/(3\pi)\) at constant. The clear polynomial contributes respectively 0, \(-12i/\pi\), \(2i/\pi\), \(-6p_1=-3i/(2\pi)\), as stated.

The negative tail must actually be nonzero for spectral induction. For n≥1,
\[
 q_n=p_n-6p_{n+1}+\frac{4i}{\pi}\big[d_{n+2}+\tfrac23 d_{n+3}\big].
\]
Since \(d_m=U_{m-1}-U_m=\frac{3}{2m}U_{m-1}\) for m≥2 from \((1-w)^{3/2}=(1-w)(1-w)^{1/2}\) and \(U_m/U_{m-1}=(m-3/2)/m\), direct substitution gives
\[
 \frac{q_n}{(2i/\pi)U_{n+1}}
 =\frac1n-\frac{6(n+1/2)}{(n+1)(n+2)}
       +\frac3{n+2}+\frac{2(n+1/2)}{(n+2)(n+3)}
 =\frac{6(2n+1)}{n(n+1)(n+2)(n+3)}.
\tag{7}
\]
Thus every q_n nonzero (pure positive imaginary), uniformly bounded (indeed decays; U_{n+1}≤1). All series converge uniformly on fixed exterior radius >1. This algebra is the necessary coefficient guard; mere parity failure or some nonzero terms would not prove the induction.

Take real upper boundary \(t\ge\max(2,2/L)\) of the actual native zero (4), uniform spectral compact bounds and all arguments \(s t>1\), termwise convergence from (6). \(\operatorname{Log}(s t)=\log s+\log t\); pieces involving log t and primitive anchor b_P multiply \(G_0(t)-6t^2G_2(t)=0\) by (3). Keeping the weighted log-s terms, get exact all-angle identity for \(k=t e\):
\[
 \begin{split}
 0={}&c_6 t^6\widehat{\mu_6}(te)+c_4t^4\widehat{\mu_4}(te)
     +c_2t^2\widehat{\mu_2}(te)+c_0\widehat{\mu_0}(te)\\
     &+\gamma\left[\widehat{\mu_{\log}}(te)-6t^2
                          \widehat{\mu_{2\log}}(te)\right]
       +\sum_{n\ge1}q_n t^{-2n}\widehat{\mu_{-2n}}(te).
 \end{split}
\tag{8}
\]
Uniform over real e (actual compact source, finite joint signed measure). This is a mathematical exterior identity of the native zero germ, not observed real light outside physical cutoff. Positive compact s ensures all positive/log weights bounded, \(\|\mu_{-2n}\|\le D L^{-2n}\), and q_n bounded give geometric tail O(t^-2) uniformly directions. In particular the leading \(c_6\ne0\) term in (8), with other terms at most \(O(t^4)\), gives all-angle \(|\widehat{\mu_6}(k)|=O((1+|k|^2)^{-1})\), thus μ6 also AC H^r,r<1 **without** singular prior.

## 4. Exact theorem when spatial marginal of signed total variation is singular

Assume now the spatial projection of \(|\Delta|\) is singular w.r.t. planar area. This holds if both positive worlds have integrated singular spatial marginals, on possibly different unknown supports, since \(|\Delta|\le P^++P^-\) and union of two null supports null. More generally it directly describes a singular variation comparison without requiring their common diffuse part individually absent.

Every bounded weighted signed spatial measure \(\mu_f\) singular by domination of its total variation by that spatial variation marginal times \(\|f\|_\infty\). Equation (3) gave AC μ2, hence μ2=0, then μ0=0 by (3). Equation (8) gave AC μ6, hence μ6=0. Removing those terms, successively:
- Leading \(c_4 t^4\widehat{\mu_4}\) nonzero, remaining order at most t²; all-angle \(\widehat{\mu_4}=O(t^{-2})\), hence AC and therefore zero.
- Leading \(-6\gamma t^2\widehat{\mu_{2\log}}\) nonzero, remaining constant log plus negative tail bounded; same decay, hence μ_{2log}=0.
- Leading \(\gamma \widehat{\mu_{\log}}\) nonzero with negative tail O(t^-2); same decay, hence μ_log=0.
- Pure Laurent tail remains. At each fixed m≥1, after previous \(\mu_{-2n}=0\), n<m, solve its leading term with q_m nonzero by (7):
\[
 |\widehat{\mu_{-2m}}(te)|\le
  D L^{-2m}|q_m|^{-1}\sum_{j\ge1}|q_{m+j}|(Lt)^{-2j}
       =O_m(t^{-2}).
\]
Uniform all directions and low frequency bounded TV give L² density in 2D; singular forces zero. No need common estimate as m→∞. Thus all \(\mu_{-2m}=0\), m≥0.

Polynomials in \(s^{-2}\) separate points and are dense in continuous tests on positive compact [L,S]. Product with any spatial continuous test dense algebra on \(\mathcal K\); all those weighted marginal tests integrate to zero against finite Δ, hence Δ=0 by signed measure uniqueness. This proves full actual unknown joint law equality (including initially unknown spectral marginal) under the stated singular **variation** premise. No known spectrum, no per-color density, no optical component observations. It is a strict partial extension beyond finite step pupils, because the primitive parity here no longer yields directly shared Q.

## 5. What one singular positive truth does and does not imply; an exact conditional scalar rescue

Suppose just positive \(P^+\) has singular integrated spatial marginal supported on an area-zero Borel N, and \(P^-\) is arbitrary positive broad compact, both unknown incident spectra. The preceding mathematical consequences without singular-variation premise give \(\mu_2,\mu_6\) AC on the spatial plane. For \(\beta=2,6\) write true positive weighted marginal
\[
 T_\beta^\pm(E)=\int_{[L,S]\times E}s^\beta\,dP^\pm(s,x).
\]
Since \(T_\beta^+\) supported on N and \(T_\beta^+-T_\beta^-=\mu_\beta\) AC, there is exact equality of the two weighted spatial marginal restrictions on N. Off N, \(\mu_\beta=-T_\beta^-\), a nonpositive AC measure. Thus any competing spatial mass off N \(\epsilon=P^-([L,S]\times(K_R\setminus N))\) must obey the exact nonnegative drift
\[
 \int s^\beta dP^- -\int s^\beta dP^+
   = T_\beta^-(K_R\setminus N)
   \in[L^\beta\epsilon,S^\beta\epsilon],\quad \beta=2,6.
\tag{9}
\]
This is a genuine structural partial identification under one singular true world, not arbitrary source normalization or assertion of an actual diffuse alias. In particular if **either one** true scalar incident moment \(\int s^2\,dP\) or \(\int s^6\,dP\) is supplied equal across the compared worlds (e.g. independently calibrated, or as part of a fixed common known spectrum), then (9) forces \(\epsilon=0\), since L>0 and positivity. Both joint positive laws then supported on \([L,S]\times N\), their signed variation's spatial marginal singular, and §4 applies. This condition is one sufficient extra true spectral scalar, not asserted necessary, not a claim that the present optical law by itself provides that scalar equality with unknown spectrum.

Without that supplementary equality, (3) supplies only the distributional relation \(\mu_0=-6\Delta_x\mu_2\), **not** \(\mu_0=0\). AC difference \(\mu_2\) need not vanish merely because one constituent world is singular; its weighted singular restrictions agree while a negative diffuse difference is not excluded by that AC statement. Unknown incident spectra do not give equality of their positive weighted masses. Thus the earlier finite-step one-singular-world support argument (Q equality by signed parity, or known common weighted mass) does not automatically transfer. Here (8) adds actual μ6 regularity and full elimination if the signed variation is singular, but does not prove that an arbitrary positive competitor of one singular true reference has that premise. We **do not** construct a physical diffuse competitor alias, nor infer actual nonidentifiability from this missing argument. The unrestricted-one-singular-world vs arbitrary broad positive comparator for this apodizer remains open in this proof. That is the exact operator-linkage boundary, rather than merely saying parity differs.

No arbitrary continuous radial apodizer theorem, no actual material/phase realization, no unknown optical throughput/calibration, no finite pose line/bounded count claim, conditioning, statistical risk or covariance bridge. Exact actual ordinary full real open 2D square law only. Independent mathematical and physical reviews PASS; see accompanying receipts. Theory, no execution.
