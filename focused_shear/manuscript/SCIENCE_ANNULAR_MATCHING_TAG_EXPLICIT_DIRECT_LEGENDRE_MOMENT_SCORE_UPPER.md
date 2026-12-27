> Author-only independent static PASS. No experimental/device claim.

> Physical normalization copy guard: the registered square Q is pitch-one, |Q|=1; if different fixed area, retain that known factor throughout mass/Fourier bounds. No new sampled field.

# Explicit linear direct-moment scores for the actual bounded-pose annular matching HIT tag

**Author analytic candidate, pending independent readback.** This supplies usable symbolic score weights and a bias/noise upper, beyond the earlier Hahn–Banach existence. It uses finite Legendre projection and known compact-window/signed-interpolation adjoints, not nonlinear raw-field fitting. It is the same calibrated physical categorical law and fixed source class as the matching-tag theorem. No leading-constant match, score optimization, real experiment, numerical implementation or new optical evaluation is asserted.

## 1. Fixed actual experiment, known normalization and target

Use known normalized hard-annulus OTF, known fixed ratio \(\rho\) in a compact interval within \((0,1)\) (may cross the original threshold), reciprocal cutoff \(s\in[L,U]\) uniform under \(q\,ds\), unit throughput at the declared incidence, zero displacement and fixed registered square aperture \(Q\). Let compact conditional spatial probability sources vary measurably across color, all lying in one fixed bounded spatial support \(K\). Fix the exact matching probability row \(h=s^3/(2U^3)\) (for \([1,3]\), \(h=s^3/54\)) with known normalized prewindow mass \(\bar h=\int qh>0\), so \(\tau=h/\bar h\) is the normalized cubic target. This same-kernel ideal routing law has three actual outcomes tagged HIT, other HIT, true MISS per original true incident. No captured-count normalization, extra incident observation, measured Fourier sample or oracle is given.

Take \(n\) iid recorded real poses uniform on the same fixed fitting square \(D=p_0+[-b,b]^2\), \(b>0\), and fresh conditional photon outcomes. Write \(Z_i=1\) on the actual tagged HIT category and zero on both other HIT and MISS. Its raw conditional mean is \(p_T(p_i)\). All true incidents are retained and charged. Since \(0\le J_s(p)\le1\), \(0\le p_T(p)\le\bar h\). Let \(x=p-p_0\), \(\lambda\) be uniform probability on \([-b,b]^2\), and for proof purposes put
\[
 f(x)=p_T(p_0+x)/\bar h .
\]
Division by this *known prewindow label mass* is only deterministic scaling. It is not conditioning on seeing a tag; the actual score below uses every \(Z_i\), including both kinds of zeros. The normalized \(f\) has unit spatial integral in pitch-one square units, actual compact optical bandwidth \(\kappa_+=1/L\), and \(|\widehat f(k)|\le1\). Its Fourier transform equals the known phase \(e^{ik\cdot p_0}\) times the normalized selected raw transform \(W(k)\int q\tau(s)H_\rho(s|k|)\widehat\mu_s(k)ds\). The target is the normalized selected raw first/second spatial moments and derived central covariance; physical reduced shear additionally uses the same positive selected covariance/intrinsic-isotropy reserve. No per-color radial shape assumption.

We will construct fixed real score coefficients for each needed scalar raw moment; their population expectation approximates that moment with bias \(\le C e^{-cJ}\) and their variance as an empirical mean is \(\le C e^{2J\log(J+1)+C'J}/(n\bar h)\), for a chosen integer total degree \(J\) and sufficiently large \(J\). Constants are prior-dependent and uniform over the stated known compact ratio interval.

## 2. Actual iid Legendre coefficient scores

Let \(P_j\) be the ordinary Legendre polynomial on \([-1,1]\). For indices \(\alpha=(i,j)\) with \(i+j\le J\) set
\[
 \psi_\alpha(x)=\sqrt{(2i+1)(2j+1)}
       P_i(x_1/b)P_j(x_2/b).
\]
These are orthonormal for the **probability** measure \(\lambda\) on the real fitting square. They span exactly the total-degree-\(\le J\) real polynomials. Write \(d_J=(J+1)(J+2)/2\) and \(c_\alpha=\int f\psi_\alpha d\lambda\). The actual unbiased coefficient scores are
\[
 \widehat c_\alpha=\frac1{n\bar h}\sum_{r=1}^n
       Z_r\,\psi_\alpha(p_r-p_0).
\]
For any complex coefficient vector \(u\), independence of true incidents and the pointwise bound \(p_T\le\bar h\) give
\[
 \mathbb E\left|u^*(\widehat c-c)\right|^2
 \le \frac1{n\bar h^2}
      \int p_T(p_0+x)|u^*\psi(x)|^2d\lambda(x)
 \le \frac{\|u\|_2^2}{n\bar h}.
\]
Equivalently the real coefficient covariance is bounded in PSD order by \(I/(n\bar h)\). There is no independence assumption between the different projection coefficients or inferred moments. The explicit known \(\bar h\) in this bound is a variance reserve, not a claim that \(n\bar h\) is an observed accepted sample count. No estimated denominator is used.

## 3. Deterministic extrapolation of the total-degree projection

Let \(\Pi_J f=\sum c_\alpha\psi_\alpha\). We need its mathematical approximation on an expanding ball to define the later adjoint; no such larger pose record will be acquired.

Fourier inversion and the compact optical bandwidth bound the spatial Taylor polynomial \(T_J f\) at the origin of total degree \(J\). For real \(|x|\le R\), the integral remainder for \(e^{i k\cdot x}\), with \(|e^{i\theta}|=1\) for real \(\theta\), gives
\[
 \sup_{|x|\le R}|f-T_J f|\le C_0\frac{(\kappa_+R)^{J+1}}{(J+1)!}
 \le C_0\left[\frac{\exp(1)\kappa_+R}{J+1}\right]^{J+1}.
\]
The Fourier \(L^1\) bound in \(C_0\) is uniform in the admitted source and known ratio range; the known center phase has unit modulus on real frequencies. On the actual fitting square this Taylor error is at most
\[
 \varepsilon_J=C_0\left[\frac{\exp(1)\kappa_+\sqrt2 b}{J+1}\right]^{J+1}.
\]
Since \(\Pi_J T_J f=T_J f\) and projection is an \(L^2(\lambda)\) contraction, the Euclidean norm of the coefficient vector of \(\Pi_J(f-T_J f)\) is at most \(\varepsilon_J\).

For real \(u\), \(|P_i(u)|\le(1+2|u|)^i\). For example the recurrence with coefficients bounded by the linear factor \(2|u|\) and preceding polynomial factor one proves this inductively from \(P_0,P_1\): with \(A=1+2|u|\), \(2|u|A^i+A^{i-1}\le A^{i+1}\). Hence on the radius-\(R\) ball,
\[
 \left(\sum_{i+j\le J}|\psi_{ij}(x)|^2\right)^{1/2}
 \le C_1(J+1)^2(1+2R/b)^J =: B_J(R).
\]
The deterministic projection error there is \(\varepsilon_J B_J(R)\) plus the Taylor error on that ball. Choose the fixed small value \(\nu=1/(64\exp(1))\) and put \(R_J=\nu J/\kappa_+\). For large \(J\) (depending only on the fixed geometry), the Taylor factor on the ball is \(\le1/64\), and
\[
 \frac{\exp(1)\kappa_+\sqrt2 b}{J+1}(1+2R_J/b)
 \longrightarrow 2\exp(1)\sqrt2\,\nu=\sqrt2/32<1/4 .
\]
The polynomial prefactors can be absorbed. Thus
\[
 \sup_{|x|\le R_J}|\Pi_J f-f|\le C_2 e^{-c_2J}.
\]
This explicitly uses the total-degree rather than a tensor square-degree projection; the former reproduces the Taylor polynomial with the required single factorial total order. It is a population bias proof, not extrapolation of a noisy image treated as measured.

## 4. A fixed finite collection of guarded real Fourier functionals

Use the already reviewed flat-top window construction, now as a known linear functional on the polynomial. Choose fixed positive \(A>b_w\) with \(\sqrt2(A+b_w)<1\). Let \(u_M\) be the one-dimensional indicator of \([-A,A]\) convolved with \(M\) normalized uniform boxes on \([-b_w/M,b_w/M]\). The product window \(w_{M,R}(x)=u_M(x_1/R)u_M(x_2/R)\) is between zero and one, compactly contained in \(|x|\le R\), and equals one near zero. Its Fourier transform is the explicit scaling/product of
\[
 \widehat u_M(\omega)=2A\,\operatorname{sinc}(A\omega)
                            \operatorname{sinc}(b_w\omega/M)^M.
\]
These are mathematically known functions, not measured intensities.

Choose fixed \(a_0>0\) small enough that the signed intervals \(\pm[a_0,2a_0]\) on the three real moment rays are inside a known nonzero aperture neighborhood, away from zero and uniformly below all annular first edges. Ensure \(9a_0\) is below the first-edge radius through the declared ratio range, which is possible since \(L,U\) and ratio endpoints are fixed positive and separated from degenerate pupils. The actual normalized tagged Fourier field has a uniform local holomorphic frequency tube about these guarded real intervals of some radius \(r_*>0\): the radial square root is locally analytic, the clear branches fully active, the cross constant, and the compact source transforms, square factor and known shift phase uniformly bounded there. Its real global Fourier bound is one. Spectral analyticity of the source is not needed. These are exactly the checked raw-field flat-top remainder hypotheses.

For clarity, the deterministic flat-top estimate used here is only its local Fourier approximation, not the earlier real-patch interpolation step. Let \(m\ge1\), \(M=m+3\). The unscaled sinc power envelope and rescaling give, for \(K_{M,R}=(2\pi)^{-2}\widehat w_{M,R}\),
\[
 \int |q|^m |K_{M,R}(q)|dq\le C M^2(C' M/R)^m,\quad
 \int K_{M,R}=1,\quad
 \int q^\beta K_{M,R}(q)dq=0\ (1\le|\beta|<m).
\]
The normalized window is constant near the origin, giving the Fourier moment cancellations; the absolute moment follows by splitting each sinc envelope at \(M/b_w\), and the details are in the reviewed raw-field proof. A degree-\((m-1)\) Taylor polynomial of the true \(\widehat f(k-q)\) at a real guarded \(k\) thus cancels under convolution except its constant. Uniform local Cauchy bounds and global real boundedness bound the global remainder by \(C(C''|q|/r_*)^m\): locally use the geometric analytic tail, and outside half the fixed radius bound the polynomial terms and the real spectrum. With \(R=R_J\) choose \(m_J=\lfloor c_w r_* R_J\rfloor\) for fixed sufficiently small \(c_w>0\), \(M_J=m_J+3\). For sufficiently large \(J\) the window error
\[
 |\widehat{f w_{M_J,R_J}}(k)-\widehat f(k)|
 \le C M_J^2(C' M_J/(r_*R_J))^{m_J}
 \le C e^{-cJ}
\]
is uniform on the guarded real intervals. No extension through a physical edge is assumed.

Now define the explicit known Fourier functionals of the real polynomial basis,
\[
 V_{\alpha,J}(k)=\int_{\mathbb R^2}
           w_{M_J,R_J}(x)\psi_\alpha(x)e^{-ik\cdot x}dx .
\]
These are fixed integrals of a known polynomial times the analytic window. They can equivalently be specified without any optical calculation: if \(\psi_\alpha(x)=\sum_\beta d_{\alpha,\beta}x^\beta\), then
\[
 V_{\alpha,J}(k)=\sum_\beta d_{\alpha,\beta}i^{|\beta|}
                  \partial_k^\beta \widehat w_{M_J,R_J}(k).
\]
The sinc product above fixes the window transform and its scaling exactly; apparent values at zero use its removable analytic value. No numerical evaluation is performed here. The norm bound from §3 is
\[
 \|(V_{\alpha,J}(k))_\alpha\|_2
  \le \int w_{M_J,R_J}(x)
           \|(\psi_\alpha(x))_\alpha\|_2 dx
  \le C R_J^2 B_J(R_J).
\]

The population coefficient linear combination \(\sum_\alpha c_\alpha V_{\alpha,J}(k)\) is \(\widehat{(\Pi_J f) w}(k)\). Its difference from the true windowed Fourier transform is at most \(C R_J^2 e^{-c_2 J}\), by the deterministic population projection bound on the window support. Hence it approximates \(\widehat f(k)\) at all the fixed guarded real nodes with uniform error \(C e^{-c_3 J}\), after absorbing polynomials. Remove the known real translation phase and divide by the known square factor only at those protected nodes, and scale by \(1-\rho^2\). The resulting linear functional for each node approximates the true scaled **normalized** tagged pre-aperture transform with the same exponential bias. It is not an observed Fourier datum.

## 5. Explicit signed analytic interpolation adjoint for the selected raw moments

For a fixed real ray \(v\), write \(P(z)=1-(4/\pi)\int_0^z\sqrt{1-u^2}\,du\), the signed clear analytic branch with \(P(-z)=2-P(z)\). The true normalized tagged scaled positive/negative central germs are
\[
 \widetilde F^\pm(t)=\int q(s)\tau(s)
 [P(\pm ts)+\rho^2P(\pm ts/\rho)-2\rho^2]\Phi_s(t)\,ds.
\]
Here \(\Phi_s(t)=\int e^{-itv\cdot u}d\mu_s(u)\) is the same entire source factor in both signed germs. They are uniformly bounded holomorphic in the fixed central disk of radius exceeding \(9a_0\). The actual normalized transform is their physical restriction on the appropriate sign intervals. The exact arithmetic sum identity gives the normalized selected source characteristic
\[
 G_\tau(t)=\frac{\widetilde F^+(t)+\widetilde F^-(t)}{2(1-\rho^2)} .
\]
Its value at zero is one by known mass. The matching row is why no hidden collar or continued per-band shape oracle is necessary.

Choose \(j_J=\lfloor\theta J\rfloor\) for a fixed sufficiently small \(\theta>0\) below \(c_3/(2\log(5\exp(1)))\); take sufficiently large \(J\) so \(j_J\ge1\). On each real interval \([a_0,2a_0]\) and \([-2a_0,-a_0]\), use \(j_J+1\) equally spaced nodes \(t_{\sigma,l}\), \(\sigma=+,-\), and ordinary Lagrange basis polynomials \(L_{\sigma,l}(t)\). The same reviewed complex interpolation estimate has absolute basis sum at most \((5\exp(1))^{j_J}\) on the radius-\(2a_0\) disk about each interval center, containing the fixed central disk \(|t|\le a_0/2\). Its analytic interpolation remainder for the true germ is at most \(C(5/13)^{j_J+1}\), by the radius-\(7a_0\) contour in its known analytic domain.

Construct the two interpolants using the population coefficient approximations from §4 at those actual real frequency nodes (a linear mathematical functional of the raw real-pose coefficients). Their deterministic error on the fixed central disk is at most
\[
 C\{e^{-c_3J}(5\exp(1))^{j_J}+(5/13)^{j_J+1}\}
 \le C e^{-c_4J}
\]
by the fixed choice of \(\theta\). Arithmetic averaging with the stated \(2(1-\rho^2)\) denominator preserves the bound. A fixed Cauchy radius inside the central disk then gives the same exponential-order bias for derivative orders \(k=1,2\) of \(G_\tau\). These derivatives are \(-i\) times the selected directional first moment and minus its raw second directional moment. They are read from explicit polynomial interpolants, not numerical differentiation of a measured Fourier function.

The full actual score is now explicit. Let \(d_1=i\), \(d_2=-1\), so the desired real directional moment of order \(k\) is \(d_kG_\tau^{(k)}(0)\). Define real weights
\[
 \ell^{v,k}_{J,\alpha}=\operatorname{Re}\left[
 \frac{d_k}{2(1-\rho^2)}
 \sum_{\sigma=\pm}\sum_{l=0}^{j_J} L_{\sigma,l}^{(k)}(0)
     \frac{(1-\rho^2)e^{-it_{\sigma,l} v\cdot p_0}}{W(t_{\sigma,l}v)}
                V_{\alpha,J}(t_{\sigma,l}v)
 \right].
\]
All factors are known functions of the supplied optics, pose square and fixed polynomial order. In particular the \(1-\rho^2\) factors are merely the scaled-germ conventions and could be cancelled. The real-part operation on the final derivative extracts its real physical moment; it is not replacing one signed optical germ by the conjugate of the source factor.

The actual estimator for that raw moment is **one empirical linear score**
\[
 \widehat M_{v,k}=\sum_\alpha\ell^{v,k}_{J,\alpha}\widehat c_\alpha
  =\frac1{n\bar h}\sum_{r=1}^n Z_r
                  \sum_\alpha \ell^{v,k}_{J,\alpha}\psi_\alpha(p_r-p_0).
\]
No field-fit minimization, exact-frequency oracle, true complex data, additional poses or count streams are used. The population calculations are proofs of its deterministic bias. In particular \(|\mathbb E\widehat M_{v,k}-M_{v,k}|\le C e^{-c_4J}\).

## 6. Explicit weight and shot-noise bound, choice of degree

On a fixed small central circle, the Lagrange basis sum bound and Cauchy's derivative formula give
\[
 \sum_l|L_{\sigma,l}^{(k)}(0)|\le
 C_k(5\exp(1))^{j_J},\qquad k=1,2.
\]
Indeed integrate the absolute sums on a fixed radius, producing the fixed factor \(k!r^{-k}\). The square factor reserve, fixed phase on real nodes and known annular normalization are bounded. Combining these with the node-vector norm in §4 yields
\[
 \|\ell^{v,k}_J\|_2
 \le C R_J^2 B_J(R_J)(5\exp(1))^{j_J}
 \le C'\exp[J\log(J+1)+C''J]
\]
for all sufficiently large \(J\). The leading \(J\log J\) term is the cost of total-degree extrapolation from the fixed actual pose square to the proof window of radius proportional to \(J\), not acquired higher resolution.

The actual coefficient covariance bound in §2 now gives the RMSE estimate
\[
 \left(\mathbb E|\widehat M_{v,k}-M_{v,k}|^2\right)^{1/2}
 \le C e^{-cJ}
      +\frac{C\exp[J\log(J+1)+C'J]}{\sqrt{n\bar h}} .
\]
This bound applies to the actual single-label score, treating every other HIT and true MISS as zero and taking no conditional-on-tag sample. The known normalization cost appears only as \(1/\sqrt{\bar h}\) in this variance bound. Different moment scores can share the same incident record, and are generally correlated.

For any fixed \(0<\zeta<1/2\), take
\[
 J(n)=\left\lfloor\zeta\,\frac{\log n}{\log\log n}\right\rfloor
\]
for sufficiently large \(n\). Then \(J\log(J+1)=(\zeta+o(1))\log n\), and the stochastic term is at most a fixed negative power of \(n\) times the fixed \(\bar h^{-1/2}\) for large \(n\). The deterministic term gives
\[
 {\rm RMSE}(\widehat M_{v,k})\le C_\zeta
       \exp[-c_\zeta\log n/\log\log n].
\]
The mathematical weights may be very large; no assertion of practical floating arithmetic, engineering exposure or optimal leading coefficient follows. This is an explicit constructive order bound consistent with the previously proved lower on direct linear score norms.

## 7. Optional bounded nonlinear centering and normalized target output

Use the two coordinate rays for the selected mean vector and the axes plus unit diagonal for the full raw second tensor (linear polarization of the directional second moments). All come from the explicit scores on the same recorded incidents. By the finite number of components, the vector/tensor \(L^2\) error has the same order by summing scalar mean squared errors with fixed coefficient factors; independence across components is unnecessary.

If the common spatial support lies in radius \(R_{\rm src}\), project the estimated mean and symmetric raw second tensor onto known bounded Euclidean/Frobenius balls containing the actual selected raw moments. Euclidean projection onto these closed convex balls is nonexpansive with respect to any contained true vector. Center once using \(\widehat\Sigma_0=\widehat R-\widehat m\widehat m^T\); its error is bounded by the raw tensor error plus \(2R_{\rm src}\) times the mean error on the clipped mean ball. Then project onto a known nonempty convex compact positive tensor set containing all actual selected covariances (minimum eigenvalue at least the stated reserve, and a fixed upper norm bound). This projection is nonexpansive in Frobenius norm relative to truth. The normalized reduced-shear map on that set is uniformly Lipschitz, so the nonlinear postprocessed tensor/shear output retains the same RMSE upper order. The centering and tensor projection are fixed postprocessing of explicit empirical **linear** raw-moment scores, not a claim that the nonlinear shear itself is a single linear functional.

This upper is uniform through the known annular threshold because the matching tag only needs the fixed guarded central branch, not a shrinking hidden collar. It holds on the broad compact measurable class and thus on its separately stated finite smoothness or analytic-envelope subclasses. It makes no sharper leading coefficient or matching optimality assertion relative to the existing adaptive spectral lower/direct-score norm obstruction. No claim of physical realizability of the tag, absolute entrance flux equality, real instrument calibration or fitted hardware follows.

Dependencies: independently reviewed matching-tag exact law and moment extraction; the guarded flat-top absolute-moment/Taylor lemma and signed-segment interpolation in the standalone actual-iid hard-annulus strongest proof (only the fixed central guarded components); the new explicit Legendre projection and linear adjoint argument above. This is a paper construction; weights have not been numerically evaluated.
