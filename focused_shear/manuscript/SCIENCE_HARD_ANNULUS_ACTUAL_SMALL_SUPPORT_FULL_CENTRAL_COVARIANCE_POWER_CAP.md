# Actual complete small-support covariance ambiguity from the shared clear centroid, spin and trace hierarchies

**Archive v125 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**New exact-fiber extension of the dual-reviewed small-support raw-spin power.** In the same fixed calibrated two-window hard-annular model, the actual shared-source clear Taylor hierarchy holds also for the dipole (m=±1) and radial raw trace (m=0) modes. With the same explicit odd spectral indicator approximation, their true selected normalized ambiguities are \(O(R(R/S)^\beta)\) for mean and \(O(R^2(R/S)^\beta)\) for raw trace, alongside the established raw-spin bound. Centering then gives a full central covariance ambiguity \(O(R^2(R/S)^\beta)\); a genuine relative selected trace floor \(\chi R^2\) gives normalized spin ambiguity \(O((R/S)^\beta)\). No endpoint spectral regularity, shape rank, common mean, or equality of true traces required for the covariance bound, because their differences are explicitly controlled. This remains a shrinking-support **exact full-equal-law** result at fixed optics, not exact identification for fixed positive R, a noisy estimator, or a real instrument/shear guarantee.

## 1. Fixed actual calibrated model and moment conventions

Use the same known normalized hard annulus \(\rho=\sqrt2-1,\ c=1/\rho,\ u/\ell=c\), fixed disjoint selected groups \(B_1=[1,c]\) and \(B_2=[c^2,c^3]\). Set \(U=B_1\cup B_2,\ S=c^3\); known positive continuous incident density q on \([1,S]\), \(Q_U=\int_Uq>0\), \(m_i=\int_{B_i}q>0\). Unit admitted gain, zero calibrated displacement, same actual registered square. One actual union HIT, other HIT and true MISS. Conditional source laws are nonnegative unit spatial probabilities in a common disk \(K_R=\{|X|\le R\}\), independently measurable across reciprocal cutoff s. Compare two worlds with exactly equal full union mean field on a nonempty open two-dimensional pose patch. Exact actual clear/cross separation from the prior known-operator theorem gives whole physically clipped clear-sum equality; no separate observed clear/cross data.

As in the already dual-reviewed raw-spin power result, \(s\) and \(R\) are dimensionless coordinates of the calibrated optical theorem (minimum reciprocal cutoff rescaled to \(s=1\), Fourier convention \(e^{-it e\cdot X}\)). Vary only the upper spatial radius R, keeping the known optical kernel and all color bands/masses fixed; define \(\varepsilon=R/S\) and assume \(0<R\le S\). No numerical size or real device implication. An actual physical coordinate scaled by the known reference cutoff gives these dimensionless X and R, with covariance divided by R² and trace-normalized spin invariant under that fixed spatial scale.

Let \(M(s)=q(s)(\mu_s^+-\mu_s^-)\), a signed effective probability difference with per-color mass **zero** and \(\|M(s)\|_{\rm TV}\le2q(s)\). True selected group probability worlds \(P_i^\pm=\int_{B_i}q(s)\mu_s^\pm ds/m_i\). Define the relevant effective complex or real moments:
\[
d_\mu(s)=\int (X_1-iX_2)dM(s),\quad
d_2(s)=\int (X_1-iX_2)^2dM(s),\quad
d_0(s)=\int |X|^2dM(s).
\tag{1}
\]
They correspond respectively to true normalized group mean difference, raw trace-free spin vector difference, and raw second trace difference by dividing their group integrals by \(m_i\); complex minus sign convention only reverses the orientation of imaginary coordinate, without changing magnitude. Their elementary per-color bounds are \(|d_\mu|\le2qR,\ |d_2|,|d_0|\le2qR^2\). The actual means of each \(P_i^\pm\) obey \(|\mu_i^\pm|\le R\).

Dependencies: accepted Redteam actual same-source spin hierarchy (independent math/physical PASS) and dual-PASS
\(\texttt{optics\_hard\_annulus\_exceptional\_contact\_actual\_clear\_same\_source\_odd\_spin\_hierarchy\_explicit\_small\_support\_power\_ambiguity\_upper\_20261224.md}\).
The latter proved the fixed odd-polynomial coefficient approximation and uniform hierarchy ratio used below. This refinement supplies the two other actual angular moment rows and exact covariance propagation, not a different optical model.

## 2. Three projected source Taylor series and exact parity-separated equations

Use the accepted angular projection
\(\mathcal P_m\mu=(2\pi)^{-1}\int_0^{2\pi}e^{im\theta}(R_\theta)_\#\mu\,d\theta\)
defined by the weak finite product measure, bounded on TV and preserving the disk, no assumed TV-Bochner continuity of moving atoms. Thus \(\|\mathcal P_mM(s)\|_{\rm TV}\le2q(s)\). Its Fourier transform is the selected angular harmonic. Along real unit first-coordinate ray continuing to complex t, write the three projected series
\[
E_a(s,t)=\widehat{\mathcal P_{m_a}M(s)}(t e_1)
      =\sum_{j\ge0}e_{a,j}(s)t^{d_a+2j}
\]
for \(a\in\{\mu,2,0\}\), with \((m_\mu,m_2,m_0)=(1,2,0)\), \((d_\mu^{\rm degree},d_2^{\rm degree},d_0^{\rm degree})=(1,2,2)\). Here and below use \(d_a^{\rm degree}\) or D_a to distinguish the integer spatial order from the moment function \(d_a(s)\) in (1). Mode 1 has only odd powers and starts at t; mode 2 has only even powers and starts at t². **Mode 0 also starts at t² because \(\int M(s)=0\) for every effective conditional difference**, not simply for the union aggregate. This exact mass normalization prevents a constant-mode source term from mixing into the leading trace row.

For clarity write \(D_\mu=1,\ D_2=D_0=2\). Uniform compact-source Fourier Taylor gives
\[
|e_{a,j}(s)|\le\frac{2q(s)R^{D_a+2j}}{(D_a+2j)!}.
\tag{2}
\]
The exact leading coefficients are
\[
e_{\mu,0}=-\frac i2\,d_\mu(s),\qquad
e_{2,0}=-\frac18\,d_2(s),\qquad
e_{0,0}=-\frac14\,d_0(s).
\tag{3}
\]
Indeed \(k\cdot X=(t/2)[e^{i\phi}(X_1-iX_2)+e^{-i\phi}(X_1+iX_2)]\). The linear term \(-ik\cdot X\) has mode 1 coefficient \(-it(X_1-iX_2)/2\). The quadratic term \(-(k\cdot X)^2/2\) has mode 2 coefficient \(-t^2(X_1-iX_2)^2/8\), and its mode 0 coefficient \(-t^2 |X|^2/4\). Angular projection with the stated sign convention selects exactly these modes; real M implies conjugate spatial moment comparisons for the negative companion harmonic. Per-color mass zero eliminates the constant term of mode 0. These identities hold for arbitrary signed finite measures with compact support (no density assumption).

Set conversion magnitudes \(\Lambda_\mu=2,\ \Lambda_2=8,\ \Lambda_0=4\), so \(|d_a|=\Lambda_a|e_{a,0}|\), with a fixed complex/sign multiplier independent of s. The actual fully active central clear integral for each projected mode has the literal shared source factor
\[
0=\int_U [P(st)+\rho^2 P(st/\rho)]E_a(s,t)ds
=\int_U\left[(1+\rho^2)+\sum_{\ell\ge0}b_\ell (st)^{2\ell+1}\right]
E_a(s,t)ds ,
\tag{4}
\]
where \(P'(y)=-(4/\pi)\sqrt{1-y^2},P(0)=1\), \(p_\ell=-(4/\pi)(-1)^\ell \binom{1/2}{\ell}/(2\ell+1)\neq0\) and \(b_\ell=p_\ell(1+\rho^{1-2\ell})\neq0\) as in the accepted spin hierarchy. Actual exact field ⇒ central analytic equality, justified by compact s-bracket, uniform compact Fourier bounds and convergence on a fixed sufficiently small central t-disk. Rotation projection commutes with the actual radial clear multiplier and spectral integration. No assumption of separate observations or noisy analytic continuation.

For each a, the constant clear kernel term in (4) has a power series with t parity \(D_a\pmod2\). All odd clear monomials times \(E_a\) have the opposite parity \(D_a+1\pmod2\). For m=1 the constant terms therefore occupy **odd** t powers and the odd-clear terms **even** t powers; for m=0 and m=2 the constant terms are even and the odd-clear terms odd. There is no mixing between these two coefficient families. Identity (4) yields separately
\[
\int_U e_{a,j}(s)ds=0\quad(j\ge0),\qquad
\sum_{j=0}^N b_{N-j}\int_U s^{2(N-j)+1}e_{a,j}(s)ds=0
\quad(N\ge0).
\tag{5}
\]
The second equation is the coefficient of \(t^{D_a+2N+1}\), hence N=0 and the constant leading term give the actual exact rows
\(\int_U d_a=0,\ \int_U s\,d_a=0\) for each of the three moments. All N>0 equations include higher spatial moments of the very same source; none has been dropped. This is a genuine global relation of the actual clear integral, not a free independent branch construction.

## 3. Uniform hierarchy bound and the same controlled odd spectral approximation

For N≥1, isolate \(j=0\) in the second (5), use (2),(3) and the previously reviewed ratio \(|b_{N-j}/b_N|\le7^j\), \(1\le j\le N\). This gives for each moment type
\[
\left|\int_U s^{2N+1}d_a(s)ds\right|
\le 2\Lambda_a\sum_{j=1}^N 7^j
 \frac{R^{D_a+2j}}{(D_a+2j)!}
 \int_U q(s)s^{2(N-j)+1}ds.
\tag{6}
\]
Let \(C_{7,D}=\sum_{j=1}^\infty 7^j/(D+2j)!<\infty\) for D=1,2; constants are fixed positive and need no numerical evaluation. Since s≤S and \(0<\varepsilon=R/S\le1\), divide (6) by \(R^{D_a}\) to obtain the uniform-in-N bound
\[
\frac{1}{R^{D_a}}\left|\int_U s^{2N+1}d_a(s)ds\right|
\le 2\Lambda_a Q_U S^{2N+1}C_{7,D_a}\varepsilon^2 .
\tag{7}
\]
The old spin coefficient had \(2\Lambda_2=16\); here mean coefficient is 4, trace coefficient is 8. No finite-spectral-degree or derivative-bound assumptions.

Subtract any finite real odd polynomial \(L(s)=\sum_n\beta_n s^{2n+1}\) from \(1_{B_i}\) in the group integral; degree one term exactly disappears by \(\int s\,d_a=0\). Using the per-color bound \(|d_a(s)|\le2q(s)R^{D_a}\), for \(\delta_{a,i}=m_i^{-1}|\int_{B_i}d_a(s)ds|\) this yields
\[
\frac{\delta_{a,i}}{R^{D_a}}
\le\frac{2Q_U}{m_i}\|1_{B_i}-L\|_{\infty,U}
 +\frac{2\Lambda_a Q_U C_{7,D_a}}{m_i}
     \varepsilon^2\sum_{N\ge1}|\beta_N|S^{2N+1}.
\tag{8}
\]
All normalization is the actual known prewindow probability mass; not a detected/captured conditional distribution.

Invoke exactly the prior verified polynomial family, briefly restated to pin constants. Let \(y=s^2/S^2\), \(\lambda=S^{-2}=c^{-6}\), lower/upper gap endpoints \(y_-=c^{-4},\ y_+=c^{-2}\), half gap \(g=(y_+-y_-)/2>0\), threshold \(\theta=(y_++y_-)/2\). For integer J≥0, \(H_{J,1}(y)=\sum_{j\le\lfloor J\theta\rfloor}\binom Jj y^j(1-y)^{J-j}\) and \(H_{J,2}=1-H_{J,1}\). These approximate the two actual disjoint group indicators on U with sup error ≤ \(e^{-2Jg^2}\), coefficients norm ≤\(3^J\). For \(T_J(y)=\sum_{\ell=0}^J \binom{2\ell}{\ell}4^{-\ell}(1-y)^\ell\), the reciprocal-square-root error on \([\lambda,1]\) is ≤\(\lambda^{-1}(1-\lambda)^{J+1}\), coefficient norm ≤\(2^{J+1}\). The products \(L_{J,i}(s)= (s/S)T_J(s^2/S^2)H_{J,i}(s^2/S^2)\) are real odd polynomials. With fixed
\[
\kappa=\min\{2g^2,-\log(1-\lambda)\}>0,\quad C_{\rm app}=1+\lambda^{-1},
\]
they have sup error ≤\(C_{\rm app}e^{-\kappa J}\) and scaled coefficient norm \(\sum_{N\ge0}|\beta_N|S^{2N+1}\le2\,6^J\). All details were independently accepted in the earlier raw-spin power proof; this uses its identical family, not optimized differently across moment types.

Insert into (8):
\[
\frac{\delta_{a,i}}{R^{D_a}}\le A_i e^{-\kappa J}
     +B_{a,i}\varepsilon^2 6^J,\quad
A_i=\frac{2Q_U C_{\rm app}}{m_i},\quad
B_{a,i}=\frac{4\Lambda_a Q_U C_{7,D_a}}{m_i}.
\tag{9}
\]
Explicitly \(B_{\mu,i}=8Q_U C_{7,1}/m_i\), \(B_{2,i}=32Q_U C_{7,2}/m_i\), \(B_{0,i}=16Q_U C_{7,2}/m_i\). Reuse the same deterministic radius-based choice
\[
J=\left\lfloor\frac{2\log(1/\varepsilon)}{\kappa+\log6}\right\rfloor,\qquad
\beta=\frac{2\kappa}{\kappa+\log6}>0,\qquad
C_{a,i}=A_i e^\kappa+B_{a,i}.
\tag{10}
\]
It gives \(e^{-\kappa J}\le e^\kappa\varepsilon^\beta\), \(\varepsilon^2 6^J\le\varepsilon^\beta\) for \(0<\varepsilon\le1\). Hence the three actual normalized raw moment bounds are
\[
\boxed{
|\Delta\mu_i|\le C_{\mu,i}R\varepsilon^\beta,\qquad
|\Delta S_{\mathrm{raw},i}|\le C_{2,i}R^2\varepsilon^\beta,\qquad
|\Delta T_{\mathrm{raw},i}|\le C_{0,i}R^2\varepsilon^\beta .
}
\tag{11}
\]
Each may be intersected with the elementary diameter bound \(2R^{D_a}\). No rates or numerical constants fitted; all C's and the common exponent depend only on fixed known geometry and q/masses, not conditional morphology or R. All three hold simultaneously for the same arbitrary actual equal-law pair, because the whole actual clear integral and all projections hold for that pair.

## 4. True central covariance and normalized spin with relative trace guard

For actual selected group probability \(P_i^\pm\), let \(\eta^\pm=\int(X_1-iX_2)dP_i^\pm\) be the complex mean, \(S_\mathrm{raw}^\pm=\int(X_1-iX_2)^2dP_i^\pm\), \(T_\mathrm{raw}^\pm=\int|X|^2dP_i^\pm\). Its genuinely centered covariance \(\Sigma_i^\pm\) has complex central spin \(S_\mathrm{cen}^\pm=S_\mathrm{raw}^\pm-(\eta^\pm)^2\) and trace \(T_\mathrm{cen}^\pm=T_\mathrm{raw}^\pm-|\eta^\pm|^2\). Because both supports are \(K_R\), \(|\eta^\pm|\le R\), and
\[
|(\eta^+)^2-(\eta^-)^2|
\le2R|\eta^+-\eta^-|,\qquad
\big||\eta^+|^2-|\eta^-|^2\big|
\le2R|\eta^+-\eta^-|.
\]
Therefore from (11)
\[
|\Delta S_\mathrm{cen}|\le (C_{2,i}+2C_{\mu,i})R^2\varepsilon^\beta,\qquad
|\Delta T_\mathrm{cen}|\le (C_{0,i}+2C_{\mu,i})R^2\varepsilon^\beta .
\tag{12}
\]
No common means or trace equality has been presumed; the actual group centroid is subtracted in each world and its discrepancy explicitly debited. For a real symmetric \(2\times2\) tensor D, \(\|D\|_F^2=[(\operatorname{tr}D)^2+|\operatorname{spin}D|^2]/2\). Consequently
\[
\boxed{
\|\Sigma_i^+-\Sigma_i^-\|_F
\le \frac{\sqrt{(C_{2,i}+2C_{\mu,i})^2+(C_{0,i}+2C_{\mu,i})^2}}{\sqrt2}
\,R^2\varepsilon^\beta .
}
\tag{13}
\]
This is a uniform full central covariance ambiguity bound in the shrinking-support exact-equal-law regime. In absolute calibrated coordinates it is a power beyond the trivial covariance scale R², but it can be conservative at any specified finite R. It implies a relative full covariance difference tends to zero as R→0, not exact identity at a positive R.

For normalized central spin \(E^\pm=S_\mathrm{cen}^\pm/T_\mathrm{cen}^\pm\), impose the genuine relative true trace floor
\[
T_\mathrm{cen}^\pm\ge\chi R^2,\qquad \chi>0\ \text{fixed in the shrinking-support class}.
\tag{14}
\]
It is not automatic from support or unit flux: a concentrated unresolved probability can have arbitrarily small trace. Positive semidefinite covariance gives \(|S_\mathrm{cen}^\pm|\le T_\mathrm{cen}^\pm\). Therefore
\[
|E^+-E^-|\le
 \frac{|\Delta S_\mathrm{cen}|+|\Delta T_\mathrm{cen}|}{\chi R^2}
 \le \frac{C_{2,i}+C_{0,i}+4C_{\mu,i}}{\chi}\,\varepsilon^\beta .
\tag{15}
\]
This compares the actual trace-normalized covariance spin. It is not yet a generic physical shear bound without the distinct target-specific intrinsic-isotropy, shear-chart and shape margin conditions. In particular a common absolute positive trace independent of R would eventually be inconsistent with these shrinking disks; (14) is the meaningful relative floor and is not a mere assertion of trace>0.

**Scope and audit request.** All statements concern exact full union mean equality of actual positive compact unit conditionals, at the same fixed known hard-annular geometry and true q. The raw moment relations exploit the single shared conditional morphology in the known real physical clear kernel. No finite-order endpoint regularity, arbitrary radial-slot expansion, common means, or equality of actual group traces assumed for (13); (15) adds the true relative trace floor only. The resulting power \(\beta\) is sufficient, not sharp. Finite noisy confidence, fixed-R identification, exact minimax rate, practical optical tolerances and apparatus are not addressed. Independent review requested for m=0 conditional zero mass and parity, leading moment factors, uniform hierarchy/known scaled coefficients, centering/Frobenius identity and trace-floor comparison. No numerical execution, optics data or run.
