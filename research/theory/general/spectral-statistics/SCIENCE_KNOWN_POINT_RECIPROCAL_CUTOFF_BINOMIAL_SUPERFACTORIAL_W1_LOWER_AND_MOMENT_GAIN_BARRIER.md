# Reciprocal-color binomial spectra: stronger deterministic W1 lower and a direct odd-moment amplification barrier

**New actual bounded-window lower and quantitative obstruction to a direct geometrically conditioned spectral-moment decoder.** In the same known-point ordinary clear-Airy or known hard-annular normalized circle pupil model, use even/odd positive binomial spectral probabilities on equally spaced **cutoff \(\kappa=1/s\)** nodes, rather than equally spaced reciprocal-cutoff s nodes. The true finite-square capture kernel is entire of exponential type up to its known quadratic scale factor in \(\kappa\) on bounded pose windows. This yields a superfactorial-scale actual raw mean gap \(C(C_0/N)^N\) while W1 in the calibrated reciprocal s coordinate is at least \(c/N\), improving the earlier inverse-log lower to \(\log\log(1/\delta)/\log(1/\delta)\). Further, the single fixed odd spectral moment \(\int s\,d\nu\) of these same spectra has an explicit gap bounded below exponentially in N: therefore **even this fixed moment** cannot be approximated to geometric uniform error by linear signed pose weights of only geometric total-variation amplification in the same order variable. A precise superpolynomial gain lower as error tolerance shrinks follows. This is an actual source/kernel finite-window obstacle to that direct moment-dual strategy, not a claim excluding all nonlinear inverses, all approximation modes, or proving the optimal W1 upper. No statistics, finite counts, covariance, simulation or code.

## 1. Same fixed actual model and inverse modulus

Fix the known normalized unobscured clear disk or fixed real hard annulus, known calibrated reciprocal cutoff \(s\in[L,S]\subset(0,\infty)\) with \(0<L<S<\infty\), known fixed native square W of positive finite area, zero shift/unit admitted gain, known common compact point \(x_0\). True unknown joint incident probability \(\nu(ds)\delta_{x_0}(dx)\) with arbitrary positive spectral probability on the entire fixed known interval (atoms allowed). At actual real pose p ordinary true HIT mean \(Y_\nu(p)=\int K(s,p-x_0)d\nu(s)\) with the actual square integrated normalized monochromatic PSF; pooled true MISS \(1-Y_\nu(p)\). No new tag, separate channels or unknown calibration. Fix a nonempty bounded axial line segment \(\Omega\) as in the prior exact one-line spectral theorem (the estimates in this note actually hold for any fixed bounded real pose set). Let
\[
 d_\Omega(\nu,\nu')=\sup_{p\in\Omega}|Y_\nu(p)-Y_{\nu'}(p)|.
\]
Known-incidence probability TV per pose equals this HIT difference; MISS same. We measure W1 in calibrated s coordinate, cost \(|s-s'|\). Exact deterministic pairwise ambiguity modulus \(\omega(\delta)=\sup\{W_1(\nu,\nu'):d_\Omega\le\delta\}\) over these arbitrary true spectral probabilities. Same fixed known point, not broad spatial class.

Compare the accepted former binomial construction on evenly spaced **s** nodes, using holomorphic \(s\ne0\) capture and Bernstein ellipse for \(Ce^{-cN}\) mean gap and inverse-log lower. We now exploit a different exact analytic variable of the *same physical model*; true spectra in s are still arbitrary admitted positive laws, so they may live at the pushforwards of the following cutoff nodes. No unknown cutoff map: \(\kappa=1/s\) fixed invertible known chart on the positive compact bracket.

## 2. Actual square kernel in reciprocal variable is entire in true cutoff \(\kappa\)

Let \(\alpha=1/S>0,\ \beta=1/L>\alpha\), so \(\kappa\in[\alpha,\beta]\). At unit reciprocal cutoff the actual normalized spatial PSF \(\pi_1(z)\) is entire in complex spatial coordinates, using the bounded compact physical normalized OTF \(H_1(k)\), \(|H_1(k)|\le1\), support \(|k|\le1\):
\[
 \pi_1(z)=(2\pi)^{-2}\int_{|k|\le1}H_1(k)e^{ik\cdot z}dk .
\]
The actual physical scale law \(\pi_s(z)=s^{-2}\pi_1(z/s)\) for real positive s gives, up to fixed centered aperture reflection, the literal point-square capture \(\widetilde K(\kappa,p-x_0)=K(1/\kappa,p-x_0)\)
\[
 \widetilde K(\kappa,p-x_0)=\kappa^2\int_W
                      \pi_1(\kappa(p-x_0+y))dy
 =\frac{\kappa^2}{(2\pi)^2}\int_W\int_{|k|\le1}
                  H_1(k)e^{i\kappa k\cdot(p-x_0+y)}dk\,dy .
\tag{1}
\]
This is a mathematical true-parameter extension entire in \(\kappa\), including zero and arbitrarily large complex values, but only positive real \([\alpha,\beta]\) are physically admitted. No observing virtual \(\kappa\) or complex pose, no assumption clipped \(H_1(s|k|)\) analytic across an individual moving cutoff. The actual bounded p and finite W make a fixed \(B=\sup_{p\in\Omega,y\in W}|p-x_0+y|<\infty\). Write \(v=k\cdot(p-x_0+y)\), so |v|≤B. For each real κ∈[\alpha,\beta], and N≥2,
\[
 \partial_\kappa^N(\kappa^2 e^{i\kappa v})
 = e^{i\kappa v}\left[\kappa^2(iv)^N+2N\kappa(iv)^{N-1}
                             +N(N-1)(iv)^{N-2}\right].
\]
Hence integrating on the actual compact k,y sets,
\[
 \sup_{\kappa\in[\alpha,\beta],p\in\Omega}
        |\partial_\kappa^N\widetilde K(\kappa,p-x_0)|
       \le C_1(N+1)^2 D^N,\qquad D=\max(1,B).
\tag{2}
\]
Here \(C_1\) finite fixed from \(\beta,A_W\) and physical support; termwise differentiation justified by compact integrable domain and bounded real κ and p. The bound has **no N!** because exponential dependence in κ at fixed compact poses/aperture. It holds for clear/hard annulus or the earlier fixed normalized finite concentric complex pupil with known constant shape and literal dilation (normalized compact OTF), not arbitrary moving phase/gain or unbounded pose region.

## 3. Positive cutoff-binomial atomic spectra and superfactorial actual raw gap

For integer N≥2 let \(h=(\beta-\alpha)/N\), nodes \(\kappa_j=\alpha+jh,\ j=0,\ldots,N\). On the true cutoff coordinate define normalized positive atomic spectra
\[
 \xi_N^+=2^{1-N}\sum_{j\,\mathrm{even}}\binom Nj\delta_{\kappa_j},\qquad
 \xi_N^-=2^{1-N}\sum_{j\,\mathrm{odd}}\binom Nj\delta_{\kappa_j}.
\]
Both total mass1, disjoint supports, each mass positive by even/odd binomial sums. Their pushforwards \(\nu_N^\pm=(\kappa\mapsto1/\kappa)_\#\xi_N^\pm\) are actual permitted positive spectra on s at the same fixed known spatial point. True incidence unchanged. Signed nth finite difference identity with repeated fundamental theorem of calculus gives for each smooth scalar f on [α,β]
\[
 \left|\int f\,d(\xi_N^+-\xi_N^-)\right|
 =2^{1-N}\big|{\Delta}_h^N f(\alpha)\big|
 \le 2^{1-N}h^N \sup_{[\alpha,\beta]}|f^{(N)}|.
\tag{3}
\]
Indeed \(\Delta_h^N f(\alpha)\) is the integral of \(f^{(N)}(\alpha+u_1+\cdots+u_N)\) over \([0,h]^N\), all actual κ arguments in admitted bracket; sum sign differs only by \((-1)^N\). No approximate moment fit.

Apply (3) to the actual real pose capture (1) and the uniform derivative (2):
\[
 d_\Omega(\nu_N^+,\nu_N^-)
 \le 2^{1-N} h^N C_1(N+1)^2 D^N
 \le C(C_0/N)^N
\tag{4}
\]
for fixed positive finite \(C,C_0\) independent of N. The last absorbs \((N+1)^2\le4^N\) and h=(β−α)/N. This is uniformly on the actual bounded mean pose set; MISS discrepancy identical. It is strictly stronger than a mere geometric-in-N error. No bound on all unbounded p, no intensity smoothing, hidden exact kernel differences or changed calibration. Each world singular point source, so by the accepted exact continuum known-point theorem distinct spectra do not give exactly equal full line laws; (4) is smallness, not full-law alias.

On the cutoff κ interval standard 1D W1 of these even/odd binomial spectra is exactly h: the signed CDF on \([\kappa_j,\kappa_{j+1})\) equals \(2^{1-N}(-1)^j\binom{N-1}j\) by alternating Pascal sum, and W1 is sum h times absolute cumulative over the intervals (monotone transport attains minimum crossing each edge). Under s=1/κ, positive bracket implies
\[
 |1/\kappa-1/\kappa'|=\frac{|\kappa-\kappa'|}{\kappa\kappa'}
 \ge \beta^{-2}|\kappa-\kappa'| .
\]
Every s transport coupling pushes back to a κ coupling, so the true target calibrated s-distance obeys
\[
 W_1(\nu_N^+,\nu_N^-)\ \ge\ \beta^{-2}h
                 =\frac{\beta-\alpha}{\beta^2 N}.
\tag{5}
\]
No exchange of metrics without this explicit known calibration guard.

For \(\Lambda=\log(C/\delta)\) sufficiently large (increase C≥1 if needed), choose \(N=\lceil 2\Lambda/\log\Lambda\rceil\). For large Λ, \(\log(N/C_0)\ge\frac12\log\Lambda\), so \(N\log(N/C_0)\ge\Lambda\), and (4)≤δ. Also \(N\le3\Lambda/\log\Lambda\) for all sufficiently large Λ. Thus (5) gives the quantitative lower
\[
 \boxed{\displaystyle \omega(\delta)\ge
   \frac{\beta-\alpha}{3\beta^2}\,
      \frac{\log\log(C/\delta)}{\log(C/\delta)}
        \quad\text{for sufficiently small }\delta>0.}
\tag{6}
\]
This improves the prior \(c/\log(1/\delta)\) deterministic lower in the same fixed physical norm/model. It is still **not** matched to the accepted conservative \(C/\log\log(1/\delta)\) upper. No rate equality, fixed baseline lower, finite common atom count prior (N increases), target covariance, or finite counted risk.

## 4. Even one fixed native odd spectral moment has exponential separation

The same true spectral pairs give a useful test for direct moment-recovery strategies. Consider the fixed target weight \(f(s)=s\), i.e. the first reciprocal-color odd moment appearing in the genuine native small-radial-frequency expansion. This is the scalar incident spectral mean, not a spatial shape/shear variable. Exactly
\[
 \begin{split}
 G_N
  &:=\int s\,d(\nu_N^+-\nu_N^-)
    =2^{1-N}\sum_{j=0}^N\frac{(-1)^j\binom Nj}{\alpha+jh}\\
  &=2^{1-N}\int_0^\infty e^{-\alpha u}(1-e^{-h u})^Ndu\\
  &=\frac{2^{1-N} N! h^N}{\prod_{j=0}^N(\alpha+jh)}>0 .
 \end{split}
\tag{7}
\]
First integral uses \(1/\kappa_j=\int_0^\infty e^{-\kappa_j u}du\) and finite binomial sum. Last line uses substitution \(v=e^{-h u}\), \(h^{-1}\int_0^1 v^{\alpha/h-1}(1-v)^N dv\), elementary beta integral via N integrations by parts. All terms physical true spectra; no extrapolated parameter needed for target. Denominator ≤\(\beta^{N+1}\) and \(N!\ge(N/e)^N\) yield
\[
 G_N\ge \frac2\beta q^N,\qquad
 q=\frac{\beta-\alpha}{2e\beta}\in(0,1).
\tag{8}
\]
Thus while W1 separation ≥c/N addresses full joint spectral metric, even one fixed much smoother weight has a gap at least geometric, not superfactorial. From (4),(8) one immediately also excludes any uniform Hölder inverse for the fixed scalar moment \(\int s\,d\nu\) on the bounded actual mean segment. This does not say that mean weight is unidentifiable; exact line spectra/that mean are uniquely determined in the held model.

## 5. Quantitative obstruction to exponentially conditioned bounded-line moment dual recovery

A precise meaning of a direct linear moment dual from bounded actual raw mean norm is the following. For any finite signed Borel measure \(\lambda\) on the bounded pose set \(\Omega\), consider its linear weighted actual mean row
\[
 V_\lambda(s)=\int_\Omega K(s,p-x_0)d\lambda(p).
\]
Its gain against (bounded real) mean perturbations is at most \(\|\lambda\|_{\rm TV}\); this includes finite signed pose combinations and, on compact interval closure, any bounded continuous-field linear functional via Riesz. Allow an arbitrary constant row c (known true incident mass1, hence cancels in any pair). Suppose one attempts to approximate the single first odd spectral weight uniformly:
\[
 \sup_{s\in[L,S]}|s-c-V_\lambda(s)|\le\epsilon .
\tag{9}
\]
Applying to the actual spectral difference with signed mass0 and TV2, (4),(8) imply for every N≥2
\[
 \frac2\beta q^N \le 2\epsilon
          +C\|\lambda\|_{\rm TV}(C_0/N)^N .
\tag{10}
\]
This is derived from literal mean integration \(\int V_\lambda d(\nu_N^+-\nu_N^-)=\int (Y_+-Y_-)d\lambda\), finite Fubini. No Fourier samples or analytic-continuation oracle in the dual. Thus whenever \(2\epsilon\le \beta^{-1}q^N\), aperture/pose gain must satisfy
\[
 \|\lambda\|_{\rm TV}\ge c_2(qN/C_0)^N.
\tag{11}
\]
In particular a row with error exponentially small in degree/order N of size below a fixed multiple of q^N requires superfactorial-scale gain, at least \(\exp(N\log N-C_3N)\). More intrinsically, put \(b=-\log q>0,\ M=\log(1/\epsilon)\), take \(N=\lfloor M/(2b)\rfloor\) for sufficiently small ε. Then q^N≥\(\sqrt\epsilon\), so condition \(2\epsilon\le\beta^{-1}q^N\) holds eventually. From (11) there are fixed \(c_3>0,\epsilon_0>0\) such that **any** actual bounded-pose finite signed measure satisfying (9) for \(0<\epsilon<\epsilon_0\) obeys
\[
 \boxed{\displaystyle
 \log\|\lambda\|_{\rm TV}\ \ge\
      c_3\,\log(1/\epsilon)\log\log(1/\epsilon).}
\tag{12}
\]
The constant known-mass offset c arbitrary, so cannot evade this using a color-only unit-flux row.

In particular no sequence of actual signed bounded-segment pose weights can achieve geometric error \(Ce^{-a m}\) and total variation amplification at most \(C'e^{b'm}\) for fixed a>0,b'<\infty as degree/order m→∞, even for the fixed first odd weight s. For residual ≤Ce^-am apply (12) with that allowed upper error (or (10) directly with N∝m small fraction), forcing log gain ≥c m log m for large m. This is the precise direct analytic-dual barrier: one cannot obtain geometric spectral moment-test accuracy with merely geometric data amplification in a common order parameter for this actual finite-window line kernel. It does **not** exclude supergeometric gain methods, weaker approximation accuracy/gain tradeoffs, adaptive selection of linear target functions, or a nonlinear inverse achieving better W1 than the current conservative upper. No statement about other independently admitted observables or unbounded pose windows.

Both (6) and (12) are deterministic actual information bounds in the fixed known-point unknown-spectrum model with fixed bounded complete pose norm. They preserve true positive probability spectra and actual full ordinary HIT/MISS normalization. No count/dose, covariance, empirical slope or simulation. Independent math and physical scope review requested.
