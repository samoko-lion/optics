# Actual shared-source clear spin hierarchy yields an explicit small-support algebraic ambiguity cap

**Stronger full central covariance power cap is separately dual-audited in SCIENCE_HARD_ANNULUS_ACTUAL_SMALL_SUPPORT_FULL_CENTRAL_COVARIANCE_POWER_CAP.md; this raw-spin proof is retained as a precursor.**

**Archive v125 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**New quantitative exact-fiber refinement at fixed known optics, not fixed-positive-radius identification or a finite-noisy rate.** The independently math-audited true same-source odd Taylor hierarchy gives an explicit relative raw-spin ambiguity upper \(C_i (R/S)^\beta\) with a fixed positive exponent \(\beta\) as source support shrinks, by approximating the actual group indicator with an odd spectral polynomial of controlled coefficient norm. This holds for arbitrary compact unit conditional profiles, no radial-slot restriction, spectral smoothness, extra optical channels or actual ambiguity pair required. No simulation, parameters fitted to data, or claim of sharpness.

## 1. Actual fixed model and hierarchy

Use the previously accepted normalized hard-annulus model \(\rho=\sqrt2-1,\ c=1/\rho,\ u/\ell=c\) with fixed admitted disjoint groups \(B_1=[1,c],B_2=[c^2,c^3]\). Set \(U=B_1\cup B_2\), \(S=c^3\), known positive continuous true q on \([1,S]\), fixed unit gain, known zero displacement, actual registered square and nonempty open 2D pose patch. Every admitted conditional profile is a nonnegative spatial probability supported in a common disk \(K_R=\{|X|\le R\}\); arbitrary measurable spectral dependence. We vary only the upper compact source radius R (small-support regime), keeping the calibrated physical forward law, spectral bands and true group masses \(m_i=\int_{B_i}q(s)ds>0\) fixed. Denote \(Q_U=\int_Uq\), known positive (≤1 when the incident q is normalized on the whole bracket).

All s and R in the proof use the fixed dimensionless coordinates of the original optical theorem, with reciprocal cutoff normalized by its lower value to s≥1, frequency t in the corresponding inverse spatial unit, and transform convention \(e^{-it e\cdot X}\). Equivalently, if physical Fourier variable \(k_{\rm phys}=\kappa_0 t\) uses the fixed reference cutoff \(\kappa_0\), then \(X=\kappa_0 X_{\rm phys}\), so \(R=\kappa_0 R_{\rm phys}\) is dimensionless; s is physical reciprocal cutoff divided by the fixed \(\kappa_0^{-1}\). The relative raw-spin ratio to R² is unchanged by this fixed spatial change of units. No physical R or \(\kappa_0\) numerical value inferred.

For two exactly full-equal union-law worlds put \(M(s)=q(s)(\mu_s^+-\mu_s^-)\) and \(d(s)=\int(X_1-iX_2)^2dM(s)\). Their actual normalized selected raw-spin difference magnitude is \(|\int_{B_i}d|/m_i\), with \(|d(s)|\le2R^2q(s)\). The accepted exact clipped clear-sum split and bounded angular mode-2 projection give the following author-audited global **same-source** hierarchy, not virtual component measurements:
\[
\int_Ud=0,\quad \int_Us\,d=0,
\]
\[
\left|\int_U s^{2N+1}d(s)ds\right|
\le16\sum_{j=1}^{N}\left|\frac{b_{N-j}}{b_N}\right|
\frac{R^{2+2j}}{(2+2j)!}
\int_Uq(s)s^{2(N-j)+1}ds,\quad N\ge1 .
\tag{1}
\]
Here the known clear primitive \(P'(y)=-(4/\pi)\sqrt{1-y^2}\), \(P(0)=1\) has odd Taylor coefficients
\(p_j=-(4/\pi)(-1)^j\binom{1/2}{j}/(2j+1)\), and \(b_j=p_j(1+\rho^{1-2j})\). Formula (1) follows from the exact shared physical clear integral with projected source ray series \(E(s,t)=\sum_{j\ge0}e_j(s)t^{2+2j}\): its odd coefficient at \(t^{2N+3}\) is \(\sum_{j=0}^Nb_{N-j}\int s^{2(N-j)+1}e_j=0\), \(e_0=-d/8\), \(|e_j|\le2q(s)R^{2+2j}/(2+2j)!\). Thus higher spatial moments remain in the bound; they have not been assumed zero.

Reference author \(\texttt{optics\_hard\_annulus\_exceptional\_contact\_actual\_same\_source\_clear\_spin\_odd\_Taylor\_global\_moment\_hierarchy\_and\_small\_support\_relative\_ambiguity\_bound\_20261224.md}\), independent math PASS same stem \(\texttt{\_independent\_math\_audit\_20261224.md}\). The new proof below strengthens that actual deterministic small-support limit to an explicit power.

## 2. Uniform coefficient ratio and hierarchy debit

For \(\ell=1\), \(|p_0/p_1|=6\). For each integer \(\ell\ge2\), binomial recurrence gives
\[
\left|\frac{p_{\ell-1}}{p_\ell}\right|
=\frac{\ell}{\ell-3/2}\frac{2\ell+1}{2\ell-1}
\le 4\frac53=\frac{20}3<7 .
\]
Both rational positive factors decrease for \(\ell\ge2\), so their maxima occur at 2. Since \(0<\rho<1\),
\[
\frac{1+\rho^{3-2\ell}}{1+\rho^{1-2\ell}}\le1,
\]
hence \(|b_{\ell-1}/b_\ell|\le7\) for every \(\ell\ge1\), and by telescoping
\[
|b_{N-j}/b_N|\le7^j,\qquad 1\le j\le N.
\tag{2}
\]
Signs of the coefficients are immaterial to this upper bound, and none is zero.

Let \(\varepsilon=R/S\) and first assume \(0<R\le S\), so \(0<\varepsilon\le1\). Define the fixed convergent positive constant
\[
C_7=\sum_{j=1}^\infty\frac{7^j}{(2j+2)!}<\infty .
\]
For example \(C_7\le e^{\sqrt7}/7\), by comparing to even terms of the exponential series; no numerical evaluation needed. Bound the weighted color moment in (1) by \(Q_U S^{2(N-j)+1}\) (all s≤S). Divide by R² and apply (2), using \(\varepsilon^{2j}\le\varepsilon^2\) for j≥1, to get
\[
\frac1{R^2}\left|\int_U s^{2N+1}d(s)ds\right|
\le16Q_U S^{2N+1}\sum_{j=1}^N\frac{(7\varepsilon^2)^j}{(2j+2)!}
\le16Q_U S^{2N+1} C_7\varepsilon^2 .
\tag{3}
\]
This useful uniform-in-N bound retains the actual higher-spatial-moment debit as \(O(\varepsilon^2)\) times the natural spectral scale of the monomial; it does not assert those terms disappear at fixed R.

For any finite real odd polynomial \(L(s)=\sum_{N=0}^D\beta_Ns^{2N+1}\), subtract L from the real target-group indicator under the integral \(\int_U1_{B_i}d\), using \(\int_U s\,d=0\) for N=0 and (3) for N≥1. Therefore uniformly over every actual equal-law pair,
\[
\frac{|\Delta\mathrm{raw\ spin}_i|}{R^2}
\le \frac{2Q_U}{m_i}\|1_{B_i}-L\|_{\infty,U}
+\frac{16Q_U C_7}{m_i}\varepsilon^2
\sum_{N\ge1}|\beta_N|S^{2N+1}.
\tag{4}
\]
The right side concerns true prewindow masses and moments. No source class further imposed. It suffices to construct a family of L with simultaneous gap-approximation and scaled coefficient-norm bounds.

## 3. Fixed separated-band indicator approximant and coefficient norm

Use the dimensionless spectral coordinate \(y=s^2/S^2\in[\lambda,1]\), \(\lambda=S^{-2}=c^{-6}>0\). The first actual interval maps into \([\lambda,y_-]\) with \(y_-=c^{-4}\); the second maps into \([y_+,1]\) with \(y_+=c^{-2}\). Thus \(0<\lambda<y_-<y_+<1\). Fix the midpoint \(\theta=(y_-+y_+)/2\) and gap half-width \(g=(y_+-y_-)/2>0\).

For integer \(J\ge1\), define the polynomial
\[
H_{J,1}(y)=\sum_{j=0}^{\lfloor J\theta\rfloor}\binom Jj y^j(1-y)^{J-j},
\qquad
H_{J,2}(y)=\sum_{j=\lfloor J\theta\rfloor+1}^{J}\binom Jj y^j(1-y)^{J-j}.
\tag{5}
\]
They sum to1 and belong to \([0,1]\) on y∈[0,1]. The Bernoulli binomial tail bound gives \(|H_{J,i}-1_{B_i}(s)|\le e^{-2Jg^2}\) uniformly on U: for \(y\le y_-\), complementary tail \(X>\lfloor J\theta\rfloor\) implies \(X/J>\theta\) and deviation≥g; for \(y\ge y_+\), lower tail implies \(X/J\le\theta\) and deviation≥g. For completeness the elementary tail bound follows for each centered Bernoulli from log-mgf second derivative equal to the variance of a tilted Bernoulli, ≤1/4; zero value/derivative at tilt0 give log-mgf≤t²/8. The sum of J independent Bernoulli variables and exponential Markov with \(t=4g\) (or negative tilt) gives the exponent \(-2Jg^2\). No rounding penalty or exact probability evaluation needed.

For a polynomial in y write coefficient norm \(\|Q\|_{\mathrm{coef},1}=\sum |\text{coefficients}|\); triangle inequality and convolution imply submultiplicativity. Each summand in (5) has norm≤\(\binom Jj2^{J-j}\), so
\[
\|H_{J,i}\|_{\mathrm{coef},1}\le
\sum_{j=0}^J\binom Jj2^{J-j}=3^J .
\tag{6}
\]
To make a polynomial in the allowed **odd** powers of s, approximate \(1/\sqrt y\) on the positive compact interval by the truncated binomial series:
\[
T_J(y)=\sum_{\ell=0}^J \frac{\binom{2\ell}{\ell}}{4^\ell}(1-y)^\ell .
\tag{7}
\]
Since the coefficients are between 0 and1 and \(y\in[\lambda,1]\), the real binomial series gives
\(0\le y^{-1/2}-T_J(y)\le (1-\lambda)^{J+1}/\lambda\).
The coefficient norm satisfies
\[
\|T_J\|_{\mathrm{coef},1}\le\sum_{\ell=0}^J2^\ell\le2^{J+1}.
\tag{8}
\]
Now choose the real spectral polynomial
\[
L_{J,i}(s)=\frac{s}{S}\,T_J(s^2/S^2)\,H_{J,i}(s^2/S^2).
\tag{9}
\]
It is an odd polynomial with degree ≤\(4J+1\), exactly in the allowed hierarchy. Using \(s/S=\sqrt y\le1\), \(|H_{J,i}|\le1\), (5),(7) gives
\[
\|1_{B_i}-L_{J,i}\|_{\infty,U}
\le e^{-2Jg^2}+\lambda^{-1}(1-\lambda)^{J+1}
\le C_{\rm app}e^{-\kappa J},
\]
\[
\kappa=\min\{2g^2,-\log(1-\lambda)\}>0,\qquad
C_{\rm app}=1+\lambda^{-1}.
\tag{10}
\]
For J=0 define (5) by the same formulas (zero-trial sum; \(H_{0,1}=1,H_{0,2}=0\)); (6)–(10) still hold, possibly trivial residual bound.
If \(T_J H_{J,i}=\sum_{N=0}^{2J}a_N y^N\), then writing (9) as \(L=\sum_N\beta_Ns^{2N+1}\) yields \(\beta_N=a_NS^{-(2N+1)}\). In particular the exact scaled coefficient norm needed in (4) is bounded by
\[
\sum_{N\ge0}|\beta_N|S^{2N+1}
=\sum_{N\ge0}|a_N|
\le 2\cdot6^J .
\tag{11}
\]
This controls the *actual color row coefficients*, not merely values of the approximating polynomial or an unscaled power basis. No assumption of favorable cancellations among coefficients.

## 4. Explicit shrinking-support power

Insert (10),(11) into (4), dropping the nonnegative N=0 coefficient from the bound if desired:
\[
\frac{|\Delta\mathrm{raw\ spin}_i|}{R^2}
\le A_i e^{-\kappa J}+B_i\varepsilon^2 6^J,
\quad
A_i=\frac{2Q_U C_{\rm app}}{m_i},\qquad
B_i=\frac{32Q_U C_7}{m_i}.
\tag{12}
\]
All constants depend only on fixed known band/mass and the exact optical normalization, not on individual profiles, finite derivative norms or R. Choose the deterministic integer degree parameter from the prescribed radius bound:
\[
J(R)=\left\lfloor\frac{2\log(S/R)}{\kappa+\log6}\right\rfloor\ge0,\qquad
\beta=\frac{2\kappa}{\kappa+\log6}>0 .
\tag{13}
\]
For \(\varepsilon=R/S\in(0,1]\), this gives \(e^{-\kappa J}\le e^\kappa\varepsilon^\beta\) and \(\varepsilon^2 6^J\le\varepsilon^\beta\) by \(J\le2\log(1/\varepsilon)/(\kappa+\log6)<J+1\). Thus
\[
\boxed{
\sup_{\substack{\text{actual full-union equal-law pairs}\\
\text{unit compact conditionals in }K_R}}
\frac{|\Delta\mathrm{raw\ spin}_i|}{R^2}
\le\min\left\{2,\,
       (A_i e^\kappa+B_i)(R/S)^\beta\right\},\qquad
0<R\le S .
}
\tag{14}
\]
The min includes the elementary true raw-spin diameter bound \(2R^2\) from positivity and unit selected normalization. Integer J is chosen before any pair comparison, solely from fixed source-support upper bound and known geometry. There is no assertion that \(J\to\infty\) at fixed positive R is safe; (12) instead shows the explicit polynomial-coefficient/higher-spatial-moment tradeoff. Estimate (14) is a generally conservative **positive power in shrinking true spatial support** at fixed known optics. It requires neither positive same-law counterpair existence nor optima. It may be quantitatively loose, and no exponent optimality or actual instrument magnitude claimed.

**Scope and guards.** The theorem is a quantitative uniform exact-fiber upper bound for raw selected spin only. The admitted q, disjoint windows, actual known pupil/square and source coordinates remain fixed as R changes. Common actual group means convert raw spin equality/bound to central spin; otherwise a separate centroid debit is needed. Normalized ellipticity or a physical shear estimate additionally needs genuine true selected trace control (which may itself shrink with R); the relative R² normalization by itself does not guarantee a trace floor. If finite endpoint TV mode smoothness is also assumed, the separate exact Hermite factorial cap can be intersected; no such premise was needed here. This type of small-R power does not establish exact identification at any fixed positive R, a physical positive ambiguity lower, finite photon modulus or a noisy estimator. Independent audit requested of the uniform ratio (2), scaled spectral coefficient bounds, binomial threshold rounding, J optimization, true prewindow normalization and scope. No numerical computation or optical run.
