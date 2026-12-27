# A conservative inverse-log-log deterministic spectral W1 upper from one bounded actual axial square line segment at a known point

**Conservative quantitative upper (independent mathematics and physical PASS), not matching the prior inverse-log lower.** For arbitrary true incident spectral probabilities in a fixed positive compact reciprocal-cutoff bracket, at one known common spatial point in the fixed calibrated normalized clear-Airy or known hard-annular ordinary pupil, the complete actual real axial square mean on any fixed nonempty bounded open line segment has a uniform deterministic inverse modulus in spectral W1 of at most \(C/\log\log(1/\delta)\) for sufficiently small raw sup-mean discrepancy \(\delta>0\). All steps keep the true finite square line restriction with its transverse phase, not a stripe projection. Proof: bounded-bandwidth Taylor/Chebyshev extrapolation to a slowly growing real line interval, uniform actual PSF line-tail bound, sinc-zero removal using a Lip guard, weighted Abel second-kind stability with a derivative debit, then true native DC analytic coefficients and elementary Jackson polynomial tests. No unknown optical state, finite sampled poses, statistical count/dose, numerical work or optimality claim.

The prior independently accepted deterministic positive-binomial pair result gives only a lower \(\gtrsim1/\log(1/\delta)\) in this model. The two log scales here do **not** match. This upper is an analytically conservative bound proved without claiming any of the continuation stages are optimal.

## 1. Fixed actual law, compact spectra, error norm and statement

Known fixed normalized unobscured clear disk or fixed known normalized real concentric hard annulus with \(0<\rho<1\), calibrated reciprocal cutoff \(s\in[L,S]\subset(0,\infty)\) with \(0<L<S<\infty\). Known true ordinary incident probability, unit admitted gain/no chromatic shift, fixed known centered square \(W=[-w/2,w/2]^2,\ w>0\) aligned with coordinates; fixed known common spatial point \(a=(a_1,a_2)\). The unknown true joint probability is \(\nu(ds)\delta_a(dx)\) for arbitrary positive spectral probability ν on [L,S], including atoms. At actual registered horizontal pose \(p=(t,b_0)\), known transverse coordinate b0, true mean
\[
 Y_\nu(t)=\int K_s((t,b_0)-a)d\nu(s),\qquad \mathrm{MISS}=1-Y_\nu(t)
\]
with actual normalized diffraction PSF integrated over the actual finite square, not stripe data. Fix any bounded nonempty open interval of the axial t poses \(I\), and for two spectra \(\nu^\pm\) put
\[
 \sigma=\nu^+-\nu^-,\quad \|\sigma\|_{\rm TV}\le2,\quad
 \delta=\sup_{t\in I}|Y_{\nu^+}(t)-Y_{\nu^-}(t)|.
\tag{1}
\]
Same true MISS discrepancy. The finite aperture, calibration, point, line, spectral bracket and I are fixed throughout. All constants C,c>0 below may depend on those fixed objects, not the pair of true spectra or δ (constants may change between steps). No numerical constant uniform over arbitrary optics or support claimed.

**Claim.** There are \(\delta_0>0,C<\infty\) such that for \(0<\delta<\delta_0\),
\[
 W_1(\nu^+,\nu^-)\le \frac{C}{\log\log(1/\delta)}.
\tag{2}
\]
W1 on the calibrated s interval, cost \(|s-s'|\). At δ=0 exact spectral identification by the earlier dual-PASS common-point known-offset line Abel theorem (also follows from zero-data stages here). This is a deterministic inverse statement based on the **entire bounded segment mean norm**, not finite observations or finite true incident estimation.

Optical ingredients use only fixed disk/finite disk-sum amplitude, normalized physical sign-possibly-varying but Lipschitz radial OTF with compact support, and a fixed native central odd analytic germ with nonzero coefficients and exponential lower guard on their magnitude. The earlier fixed finite concentric complex-zone normalized pupil also has these ingredients under stipulated fixed known phases and dilation, but we state the present result for known clear/hard annulus; no arbitrary smooth apodization or gain transfer.

## 2. Actual bounded-bandwidth line Taylor extrapolation to a growing real interval

The already accepted actual axial line Fourier identity supplies a continuous integrable true line mean, \(\int_\mathbb R Y_\nu(t)dt\le w\) by nonnegative Fubini and normalized spatial PSF. Its Fourier transform in t supported in \([-K,K]\) with \(K=1/L\) (true compact outer 2D optical support, retained transverse integration as in §4 below). Choose a closed interval \(t=t_0+x,\ |x|\le b\) of fixed b>0 within I, and write \(f(x)=Y_{\nu^+}(t_0+x)-Y_{\nu^-}(t_0+x)\). Actual \(\|f\|_1\le2w\), Fourier support [-K,K], \(|\widehat f|\le2w\); inverse transform integrable yields entire extension in x. In particular all derivatives at 0 obey
\[
 |f^{(j)}(0)|\le C_0 K^j,\qquad
 C_0=(2\pi)^{-1}(2K)(2w).
\]
This uses measured real mean equality estimates, known bandwidth, not additional observed frequencies. Take Taylor polynomial \(P_m\) of degree m at0. For any X with \(KX/(m+2)\le1/2\), the exponential-series tail and \( (m+1)!\ge((m+1)/e)^{m+1}\) give
\[
 \sup_{|x|\le X}|f(x)-P_m(x)|
       \le 2 C_0\left(\frac{e KX}{m+1}\right)^{m+1}.
\tag{3}
\]
The same for X=b when m large.

For any degree-m polynomial P on real line, Chebyshev expansion on [-b,b] has coefficients of magnitude ≤\(2\|P\|_{[-b,b]}\) (cosine integral representation). On real |x|≤X with X≥b, \(|T_j(x/b)|\le(2X/b)^j\) by the elementary exterior formula for Chebyshev, including |x|≤b by ≤1. Summing the geometric bound gives
\[
 \|P_m\|_{[-X,X]}\le4(2X/b)^m
          \left[\delta+2C_0\left(\frac{e K b}{m+1}\right)^{m+1}\right].
\]
For large m choose \(X=\gamma m\) with fixed small γ>0 such that \(2eK\gamma\le1/4\). Then X≥b eventually, ratio guard in (3) holds, the extrapolated Taylor remainder at b contributes ≤\(C(1/4)^m\), and true Taylor remainder at X bounded similarly. Thus
\[
 \|f\|_{[-X,X]}\le C\,\delta(C X)^m+C e^{-c m}.
\tag{4}
\]
Noisy data are not assumed; this is simply a bound on the difference of two actual entire mean functions obeying (1). Set \(\Lambda=\log(1/\delta)\), choose \(m=\lfloor\Lambda/(4\log\Lambda)\rfloor\) for small δ so m large. Then \(\log(CX)\le2\log\Lambda\), giving first term ≤\(Ce^{-\Lambda/2}\); hence
\[
 X=\gamma m\asymp\Lambda/\log\Lambda,\qquad
 \|f\|_{[-X,X]}\le C e^{-c m}.
\tag{5}
\]
This explicitly restricts growing-interval extrapolation to a scale with control. No uniform continuation of raw δ to the entire real line claimed.

## 3. Uniform true line tail and Fourier discrepancy

We need actual line integrability with a controlled tail, not just bounded bandwidth. For the calibrated clear/hard annulus, the fixed unit-cutoff normalized spatial PSF \(\pi_1(z)\) obeys on real z
\[
 0\le\pi_1(z)\le C/(1+|z|^2).
\tag{6}
\]
A simple bound sufficient here uses physical disk amplitude rather than sharp Airy asymptotics. In normalized pupil coordinates the clear/hard amplitude is finite disk sum (clear disk or outer disk minus inner disk). Its coherent Fourier amplitude at a real u for disk D_r satisfies, by the divergence theorem for u≠0,
\[
 \int_{D_r}e^{i\xi\cdot u}d\xi
 =\frac1{i|u|^2}\int_{\partial D_r}(u\cdot n)e^{i\xi\cdot u}dS,
 \qquad
 \left|\int_{D_r}e^{i\xi\cdot u}d\xi\right|
 \le \min(\pi r^2,2\pi r/|u|).
\]
The normalized intensity is proportional to squared modulus of the finite coherent disk sum with fixed nonzero pupil energy normalization. In the outer-cutoff 1 chart the spatial evaluation of that amplitude is at a fixed unit scaling of z (for pupil autocorrelation displacement 2|k|, u=z/2); fixed scale affects constants only. This gives (6). No need any oscillatory Bessel asymptotics. Analogous bound for a fixed finite complex disk sum, if using that held physical operator.

Actual monochromatic dilation \(\pi_s(z)=s^{-2}\pi_1(z/s)\) with \(s\ge L>0\) yields \(\pi_s(z)\le C/(1+|z|^2)\) uniformly on the fixed bracket. On our line, \(z=(t_0+x,b_0)-a+y,\ y\in W\) with all offsets fixed; \(|z|\ge |x|-C\), so when |x| large each true square point capture \(K_s((t_0+x,b_0)-a)\le C/x^2\) uniformly in s. Positive probability mixing and triangle inequality for f give
\[
 \int_{|x|>X}|f(x)|dx\le C/X
\tag{7}
\]
for X large. Combine with (5): \(\|f\|_1\le 2XCe^{-cm}+C/X\le C/X\) and thus
\[
 \|\widehat f\|_\infty\le C/X .
\tag{8}
\]
This is a mathematical comparison bound on the entire actual line Fourier transform following from the true real mean and known physical tails, not an observed Fourier channel.

## 4. True finite square line transfer, longitudinal zeros and weighted Abel stability

Define the actual signed radial mixture
\[
 B_\sigma(r)=\int H_\rho(sr)d\sigma(s),\quad r\ge0
\]
(clear literal \(P_{\rm clip}\) for ρ=0); continuous, \(\|B_\sigma\|_\infty\le2\), zero for r≥K. It is **uniformly Lipschitz** with a constant independent of σ: the normalized clear transfer is Lipschitz by its bounded active derivative and zero past cutoff. For known hard annulus the actual mixed overlap is Lipschitz in displacement by disk translation area bound. Indeed symmetric difference of a disk and its translate by vector of norm q is contained, for q<r, in the annulus with radii r±q around the first center, of area \(4\pi r q\); for q≥r it has area≤\(2\pi r^2\le2\pi r q\). The change of intersection area with another disk bounded by this symmetric difference. Hence the actual C(y) Lipschitz for calibrated displacement 2y, finite clear/mixed signed combination gives fixed Lip \(H_\rho\) and actual \(B_\sigma\) Lip≤\(2S\,\mathrm{Lip}(H_\rho)\). No false differentiability assumption at cutoff; finite disk-sum version same.

Actual centered 1D square factor
\[
 A(q)=\int_{-w/2}^{w/2}e^{-iqu}du=2\sin(wq/2)/q,\quad A(0)=w .
\]
It is real even on real axis, simple isolated zeros at nonzero \(2\pi n/w\). Known transverse displacement \(d=b_0-a_2\). From exact physical 2D Fourier inverse restricted to our actual line (accepted line theorem),
\[
 \widehat f(k)
  =\frac{1}{2\pi}e^{ik(t_0-a_1)}A(k) T(k),\quad
 T(k)=\int_\mathbb R A(q)\cos(dq)B_\sigma(\sqrt{k^2+q^2})dq .
\tag{9}
\]
The literal transverse aperture and phase retained; not a stripe projection. Derivation: compact 2D Fourier support and fixed point phase, Fubini to write the line's inverse 1D Fourier integral, continuous coefficient equals its transform since f L¹. Factors integrable and supported in compact disk, \(|q|\le K\). Actual sign/conjugation harmless due even q. No new measured channels.

The transverse T is globally uniformly Lipschitz because \(|\sqrt{k^2+q^2}-\sqrt{k'^2+q^2}|\le |k-k'|\), B uniformly Lipschitz, q integration support [-K,K], and \(|A(q)\cos(dq)|\le w\). Thus \(\mathrm{Lip}(T)\le 2K w \mathrm{Lip}(B_\sigma)\), T supported within [-K,K]. From (8),(9),
\[
 \|A T\|_\infty\le C/X .
\]
Remove the *finite simple longitudinal square zeros* with a quantitative debit, not unstable raw division at them. On fixed compact [-K−1,K+1], continuity and simple zeros give constant \(c>0\) such that \(|A(k)|\ge c h\) if k has distance ≥h from all its zeros for sufficiently small h>0 (if none nearby, use positive compact minimum). If a k∈[-K,K] within h of a zero, choose k' at distance h from that zero and all others, with \(|k'-k|\le2h\) and fixed larger compact interval; h less than a quarter of zero spacing suffices. Then \(|T(k)|\le C/(X h)+2\mathrm{Lip}(T)h\). Same first bound away zeros. Choosing \(h=X^{-1/2}\) for X large,
\[
 \varepsilon_T:=\|T\|_\infty\le C X^{-1/2}.
\tag{10}
\]
This is a conservative Lipschitz extension through known zeros; no illusory lower bound on the raw Fourier factor everywhere.

Now set \(M_0=K^2\), \(g(t)=B_\sigma(\sqrt{M_0-t})\), \(0\le t\le M_0\), and actual weighted Abel kernel
\[
 k_d(v)=v^{-1/2}A(\sqrt v)\cos(d\sqrt v),\quad v>0 .
\]
Symmetric transverse q integral and v=q², reverse support coordinate exactly give
\[
 T(\sqrt{M_0-t})=(k_d*g)(t),\qquad 0\le t\le M_0 .
\tag{11}
\]
This is the held true line weighted Abel equation, not an unweighted radial projection. Uniform Lip of B implies uniform 1/2-Hölder bound for g on this interval since \(|\sqrt u-\sqrt v|\le\sqrt{|u-v|}\), with \(\|g\|_\infty\le2\). Put \(l(t)=t^{-1/2}\), \(U=l*k_d\). By the exact prior weighted Abel beta substitution
\[
 U(t)=\int_0^1[(1-z)z]^{-1/2}A(\sqrt{tz})\cos(d\sqrt{tz})\,dz
\]
entire in t by even entire factors; \(U(0)=w\pi>0\), uniformly bounded U',U'' on fixed [0,M0]. All real convolutions locally absolutely integrable; convolve (11) with l:
\[
 J(t)=(U*g)(t)=(l*T(\sqrt{M_0-\cdot}))(t),\qquad
 \|J\|_\infty\le2\sqrt{M_0}\,\varepsilon_T .
\]
Since g continuous, \(J'(t)=w\pi g(t)+\int_0^t U'(t-v)g(v)dv\). Its first term uniformly 1/2-Hölder; second term has a uniform Lipschitz bound by differentiating its smooth kernel once (\(U'(0)g(t)+U''*g(t)\) bounded). Therefore J' uniformly 1/2-Hölder on [0,M0], with constant independent of spectra. One-sided finite-difference estimate at any t, choosing direction of length \(q\le M_0/2\) staying inside interval, gives
\[
 |J'(t)|\le 2\|J\|_\infty/q+C q^{1/2}.
\]
This is just integral of derivative over the adjacent interval with its Hölder remainder; applies also endpoints by continuity. For sufficiently small \(\varepsilon_T>0\) take \(q=\varepsilon_T^{2/3}\), hence \(\|J'\|_\infty\le C\varepsilon_T^{1/3}\). At zero error use exact Abel uniqueness. The second-kind equation for g and Gronwall now yield
\[
 \|B_\sigma\|_\infty=\|g\|_\infty\le C\|J'\|_\infty
     \le C\varepsilon_T^{1/3}\le C X^{-1/6}.
\tag{12}
\]
Thus we obtain a deterministic modest radial norm from the actual bounded line mean without treating Fourier values or derivatives as independently observed.

## 5. Genuine native central analytic propagation and control of spectral odd moments

Write \(\epsilon=\|B_\sigma\|_\infty\). If zero use exact spectral uniqueness. Let \(R_0>0\) fixed small enough such that \(|z|\le R_0\) inside genuine common native central analytic radius of all admitted colors: e.g. clear \(R_0=1/(2S)\), annulus \(R_0=\min(\rho,\ell)/(2S)\) with \(\ell=(1-\rho)/2\). True native central P analytic at0; for hard annulus both clear components active and mixed saturated constant on actual positive part. Thus
\[
 {\cal B}(z)=\int H_\rho^{\rm nat}(s z)d\sigma(s)
              =\sum_{n\ge0} a_n^{(\rho)} z^{2n+1}
                       \int s^{2n+1}d\sigma(s)
\tag{13}
\]
holomorphic on a neighborhood of closed radius \(R_0\), uniformly bounded there by a fixed M (TV≤2). No constant since both ν normalized. On real \(0\le r\le R_0\) it equals actual B_sigma(r), hence |·|≤ε. Need a small **complex** disk bound to quantify coefficients; unlike treating jets observed, derive it from this real smallness.

Take \(r_0=R_0/64\). Taylor polynomial Q_j of degree j at zero has remainder on \(|z|\le r_0\) at most \(C 64^{-j}\) by Cauchy coefficient bound M/R0^n; in particular on [0,r0] its real sup≤\(\epsilon+C64^{-j}\). Expand Q_j in Chebyshev basis of this interval (variable \(\xi=2z/r_0-1\)). For \(|z|\le r_0,\ |\xi|\le3\), elementary Chebyshev recurrence gives \(|T_i(\xi)|\le7^i\) (bound \(|2\xi|\le6\) and induct); expansion coefficients ≤2 interval sup. Thus \(\|Q_j\|_{|z|\le r_0}\le C 8^j(\epsilon+C64^{-j})\). Adding Taylor remainder and choosing \(j=\lfloor \log(1/\epsilon)/(2\log8)\rfloor\) for small ε gives, conservatively,
\[
 \sup_{|z|\le r_0}|{\cal B}(z)|\le C\epsilon^{1/3}.
\tag{14}
\]
Indeed \(8^j\epsilon\le\sqrt\epsilon\), \((8/64)^j\le8\sqrt\epsilon\), and the remaining Taylor error smaller, so even exponent1/2 possible in this fixed proof. We use 1/3 safely. No continuation/noisy estimate outside the fixed protected native central analytic disk.

The active clear odd coefficients \(a_n=-(4/\pi)(-1)^n\binom{1/2}{n}/(2n+1)\) are nonzero. For n≥1, \(|\binom{1/2}{1}|=1/2\), consecutive ratio \((n-1/2)/(n+1)\ge1/4\), so \(1/|a_n|\le C(2n+1)4^n\le C12^n\) including n=0 by constant. In fixed hard annulus the coefficient is \(a_n^{(\rho)}=a_n[1+\rho^{1-2n}]/(1-\rho^2)\), its reciprocal no larger than that of |a_n|; clear direct. Consequently Cauchy at radius r0 in (13),(14) gives for a fixed \(D=\max(1,12/r_0^2)>0\)
\[
 \left|\int s^{2n+1}d\sigma(s)\right|
       \le C\epsilon^{1/3}D^n,\qquad n=0,1,2,\ldots.
\tag{15}
\]
All exponential dependence explicit, no polynomial/DC moment measurements assumed. Fixed multizone self odd coefficients similarly have multiplier bounded below by \(|c_J|^2/Z>0\), but not necessary here.

## 6. Spectral W1 via weighted polynomial tests with elementary Jackson rate and coefficient control

On the compact positive interval W1 has the ordinary dual formula \(\sup_{\operatorname{Lip}f\le1}|\int f\,d\sigma|\) for the normalized probability comparison (equivalently integral of absolute signed cumulative; monotone quantile coupling gives exact cost and piecewise derivative sign test the dual). Normalize each f by f(L)=0 since σ mass0. Then \(\|f\|_\infty\le S-L\). Define on [L²,S²]
\[
 h(y)=f(\sqrt y)/\sqrt y .
\]
The positive L bound gives uniform sup and Lipschitz constants independent of f (use Lip of sqrt and the smooth reciprocal; directly \(|f(s)/s-f(t)/t|\le C|s-t|\)). Set \(c_y=(L^2+S^2)/2\), \(a_y=(S^2-L^2)/2>0\), define \(G(\theta)=h(c_y+a_y\cos\theta)\). It is even 2π-periodic and uniformly Lipschitz in circular distance. We need uniform degree approximation **and** monomial coefficient growth, not just abstract spectral-test density.

For integer \(j\ge2\) use the normalized nonnegative trigonometric Jackson kernel
\[
 {\cal J}_j(\theta)=
 \frac{\big[\sin(j\theta/2)/\sin(\theta/2)\big]^4}
      {\displaystyle\int_{-\pi}^\pi[\sin(jv/2)/\sin(v/2)]^4dv}.
\]
At zero use continuous ratio j. It is an even trigonometric polynomial of degree ≤\(2(j-1)\): the squared ratio is \(|1+e^{i\theta}+\cdots+e^{i(j-1)\theta}|^2\), then square again. The denominator ≥\(c j^3\) by restricting |θ|≤1/j where the ratio ≥\(2j/\pi\) from elementary sine bounds. For |θ|≤π, absolute ratio ≤\(\min(j,\pi/|\theta|)\) by the geometric sum and denominator sine lower bound. Thus numerator's absolute first moment integral \(\int |\theta|\,[\text{ratio}]^4d\theta\le Cj^2\) on splitting at 1/j; normalized moment \(\int|\theta|{\cal J}_j\le C/j\). Convolve \(G_j=G*{\cal J}_j\) on the circle with this unit-integral kernel. It is even trigonometric polynomial of degree ≤\(2j-2\), \(\|G_j-G\|_\infty\le C/j\) by uniform Lip, \(\|G_j\|_\infty\le\|G\|_\infty\). Its cosine coefficients bounded ≤2\(\|G\|_\infty\). Therefore there is real polynomial \(P_j(y)=\sum_{\ell=0}^{2j-2}q_\ell y^\ell\) written as those coefficients times \(T_i((y-c_y)/a_y)\), with
\[
 \|h-P_j\|_{[L^2,S^2]}\le C/j .
\tag{16}
\]

For coefficient control adapted to (15), define polynomial norm \(\|Q\|_D=\sum_\ell |q_\ell|D^\ell\), submultiplicative. For \(\xi(y)=(y-c_y)/a_y\) its norm \(d_0=(D+c_y)/a_y\) fixed finite. Chebyshev recurrence gives \(\|T_i(\xi)\|_D\le(2d_0+1)^i\) by elementary induction. Summing bounded cosine coefficients, for some fixed \(D_1>1\)
\[
 \sum_{\ell=0}^{2j-2}|q_\ell|D^\ell\le C D_1^{2j}.
\tag{17}
\]
This coefficient bound remains uniform over all dual Lipschitz tests, using only compact positive bracket and fixed D from (15).

Now approximate f(s) by \(sP_j(s^2)\); (16) and bounded s give uniform error≤C/j. Integrating against σ TV≤2 and using (15),(17),
\[
 \left|\int f(s)d\sigma(s)\right|
    \le C/j+C\epsilon^{1/3}D_1^{2j}.
\tag{18}
\]
Choose \(j=\lfloor\log(1/\epsilon)/(12\log D_1)\rfloor\) for ε sufficiently small (j≥2). Second term ≤\(C\epsilon^{1/6}\); first ≤\(C/\log(1/\epsilon)\). Taking the dual supremum, the actual radial sup error yields
\[
 W_1(\nu^+,\nu^-)\le C/\log(1/\epsilon),\qquad
                         \epsilon=\|B_\sigma\|_\infty\text{ sufficiently small}.
\tag{19}
\]
No real spectral smoothness or density; arbitrary finite positive spectra, including atoms. This is an actual spectral-moment dual estimate, not a covariance estimator.

## 7. Combine bounds and exact scope

From (12), \(\epsilon\le C X^{-1/6}\) with \(X\asymp\Lambda/\log\Lambda\), \(\Lambda=\log(1/\delta)\) sufficiently large by (5). For small δ, \(\log(1/\epsilon)\ge (1/6)\log X-\log C\gtrsim\log X\asymp\log\Lambda\). If ε=0 spectra exactly equal. Otherwise (19) gives precisely (2). All transforms used mathematically on differences of actual known-pupil ordinary line fields, with bounded-segment real norm propagated using true bandwidth and tails, genuine transverse finite square factors and actual native optical germ. No additional observables, independently accurate Fourier samples, unbounded-real field sup data, or direct stripe profile assumed.

The earlier accepted positive even/odd binomial spectral pair lower at same known point gives deterministic pairwise modulus \(\omega(\delta)\gtrsim1/\log(1/\delta)\) on a fixed bounded line mean segment and excludes any common Hölder inverse. The present theorem places the conservative upper \(\omega(\delta)\lesssim1/\log\log(1/\delta)\) in that same exact model, **not a matched exponent**; the intermediate extrapolation/Fourier tail/double logarithm may be improvable by a different coupled strategy. No inverse-log upper claimed, nor finite-sampled pose, unknown point, unknown survival spectrum, unknown pupil/gain, broad spatial source or practical finite count statement. Deterministic stability of the full exact real mean segment only. Independent mathematics and physical reviews PASS; see accompanying receipts. No execution.
