# Finite mode-selective TV regularity forces contact zeros and a compact-support factorial bound on true group covariance ambiguity

**Copy guard:** for fixed aR the factorial envelope eventually decreases with k, not necessarily monotonically at small orders for large support. One may take the minimum over valid weaker-order bounds. This is only an exact equal-law fiber cap.

**Archive v121 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**New exact-law quantitative structural bound, not finite-noisy stability or statistical rate.** Under the same fixed exceptional hard-annular two-band model, if a single angular projection of the effective conditional difference has a one-sided TV-\(C^k\) representative at either touching endpoint, its entire aggregate characteristic has contact zero multiplicity at least \(r=k+3\). The angular harmonic parity gives these zeros at both signed radii. Compact spatial support then turns those exact zeros into a factorial bound on the corresponding DC moments by a real Hermite interpolation/Rolle argument. In particular an m=2 spin difference has a trace-free raw-second-moment ambiguity bound \(16R^2(t_*R)^{2r}/(2r+2)!\) in the actual normalized selected group. Equal true means convert this to a central-spin bound; a genuine common trace or separate trace control is needed for normalized shear. Finite k does not by this theorem imply exact identification, and no actual positive saturating alias, noisy extrapolation or dose claim follows.

## 1. Exact model, actual cap and angular projection dependencies

Use the same fixed known normalized hard annulus \(\rho=\sqrt2-1,\ c=1/\rho,\ell=(1-\rho)/2,\ u=(1+\rho)/2,\ u/\ell=c\). Positive continuous known incident density q, unit admitted gain, zero calibrated phase shift, actual registered square and nonempty open 2D pose patch. The actual source laws are individually nonnegative, conditionally unit normalized and supported in a common disk \(K_R=\{|X|\le R\}\) about the calibrated spatial origin; \(R>0\) is fixed. Independent measurable conditional morphology allowed across the two disjoint windows \(B_1=[1,c]\) and \(B_2=[c^2,c^3]\). Comparison is between two worlds with exactly equal actual complete union field, not a small discrepancy. The accepted exact split of summed clear and mixed-cross physical fields then makes each field difference zero on all rays. No separate observed Fourier or cross-field channel.

Set \(M_i(s)=q(s)(\mu_s^{(1)}-\mu_s^{(2)})\), \(\Gamma_i=\int_{B_i}M_i(s)\,ds\), \(G_i(k)=\widehat{\Gamma_i}(k)\) with Fourier convention \(e^{-ik\cdot X}\). The actual selected total masses \(m_i=\int_{B_i}q(s)ds\) are known and positive. Each signed difference has flux zero; \(\|\Gamma_i\|_{\rm TV}\le2m_i\) for the total variation **norm**, and \(\Gamma_1+\Gamma_2=0\) by central cross saturation and transform injectivity. The contact radius is \(t_*=\ell/c=u/c^2>0\).

Use the independently accepted angular projection from the preceding finite-harmonic endpoint theorem:
\[
\mathcal P_m\mu=\frac1{2\pi}\int_0^{2\pi} e^{im\theta}(R_\theta)_\#\mu\,d\theta,\qquad m\in\mathbb Z.
\]
It is a bounded weak/product-measure integral, not a presumed TV-Bochner-continuous rotation curve: \(\|\mathcal P_m\mu\|_{\rm TV}\le\|\mu\|_{\rm TV}\). Its Fourier transform on a real ray \(t e_\phi\) is the angular mode m of \(\widehat\mu\), explicitly
\[
\widehat{\mathcal P_m\mu}(t e_\phi)=e^{im\phi}\frac1{2\pi}\int_0^{2\pi}e^{-im\psi}\widehat\mu(t e_\psi)d\psi .
\]
The projection preserves support in \(K_R\), is bounded linear on complex measures, and commutes with the actual radial cap and spectral integration by finite-mass Fubini. In particular the derivative identifications below need no TV-continuity of rotation itself and allow atomic spatial distributions.

At inward touching endpoint i let \(s_1^*=c,\sigma_1=-1,a_1=\ell,\epsilon_1=+1\) for i=1, or \(s_2^*=c^2,\sigma_2=+1,a_2=u,\epsilon_2=-1\) for i=2. Write \(s=s_i^*+\sigma_i x,\ x\ge0\), and \(t_i(h)=a_i/(s_i^*+\sigma_i h)\) for cap width h>0 small. Then \(t_i(0)=t_*,t_i'(0)=-\sigma_i t_*/s_i^*\ne0\). The true mixed-cross cap has positive real analytic edge factor \(A_i\) as in accepted direct half-power theorem, and its projected exact identity is
\[
\int_0^h (h-x)^{3/2}A_i(t_i(h)(h-x))\,
  \widehat{\mathcal P_m M_i(s_i^*+\sigma_i x)}(t_i(h)e)\,dx
=\epsilon_i\rho^2 t_i(h)^{-3/2}\widehat{\mathcal P_m\Gamma_1}(t_i(h)e).
\tag{1}
\]
For B1 this is actual loss from saturation above cross contact; for B2 it is the remaining active clipped cap below contact. These are exact identities derived from the full physical law, not virtual observed probabilities. Prior independently accepted references: direct half-power contact theorem and \(\texttt{optics\_hard\_annulus\_exceptional\_contact\_finite\_angular\_harmonic\_nonsmooth\_endpoint\_aggregate\_mode\_projection\_and\_covariance\_identification\_20261224.md}\).

## 2. Finite one-sided TV-\(C^k\) gives signed contact multiplicity \(r=k+3\)

For a fixed integer \(m\) and fixed nonnegative integer k assume, at **either** actual contacting endpoint i, that
\[
x\longmapsto \mathcal P_m M_i(s_i^*+\sigma_i x)
\]
has a one-sided TV-\(C^k\) representative on a small closed interval \(0\le x\le h_0\). This is a condition on the effective q-weighted signed source difference, not on arbitrary unweighted color profiles when q is merely continuous. It is also a pairwise condition, automatic if both worlds' projected effective profiles share that regularity. Each fixed derivative is bounded on this compact interval by TV continuity, but no numerical uniform derivative envelope between worlds is required for the exact-law conclusion. Different angular modes may satisfy the premise at different endpoints.

Substitute \(x=hv\) in (1). The left becomes \(h^{5/2}D(h)\). Its quotient D is one-sided \(C^k\) through zero: fixed integrable weight \((1-v)^{3/2}\), analytic known optical factors/compositions, and the compact support of the TV-\(C^k\) conditional measure curve bound all required derivatives of the Fourier test. Differentiate under the fixed v integral through order k, exactly as the all-order angular theorem but stopping at k. The right side T(h) is an analytic germ since the aggregate is compact and \(t_i(0)>0\).

Suppose T is nonzero with first nonzero integer Taylor order n. Bounded D first forces \(n\ge3\). Then \(D(h)=h^{n-5/2}d(h)\) for h>0, with d analytic \(d(0)\ne0\). If \(n\le k+2\), the exponent \(p=n-5/2\) is a positive noninteger half-integer smaller than k (for k=0 the case is already excluded by n≥3). Differentiating \(n-2\) times gives a nonzero leading coefficient times \(h^{-1/2}\), all higher terms less singular, where \(n-2\le k\). This contradicts continuity of the corresponding derivative at zero. Thus
\[
n\ge k+3=:r.
\tag{2}
\]
If T is identically zero there is nothing to prove. The nonzero analytic scalar prefactor on the right of (1) and the local analytic change \(h\mapsto t_i(h)\) with nonzero derivative preserve finite root multiplicity, so
\[
\frac{d^j}{dt^j}\widehat{\mathcal P_m\Gamma_1}(te)\bigg|_{t=t_*}=0,
\qquad j=0,1,\ldots,r-1,\quad \forall e .
\tag{3}
\]
The same holds for \(\Gamma_2=-\Gamma_1\). This is an exact multiplicity statement independent of the size of the finite TV derivative bounds. The local exponent is sharp only as the elementary analytic-versus-finite-smooth compatibility test (\(h^{k+3}=h^{5/2}h^{k+1/2}\), the quotient is \(C^k\) but not \(C^{k+1}\)); no claim that any actual full-law positive source pair attains the minimum.

## 3. Whole angular entire factor and both signed contact zeros

For either actual selected group \(\Gamma=\Gamma_i\), let \(\Gamma_m=\mathcal P_m\Gamma\), a compact possibly complex signed measure. In complex k coordinates \(z_+=k_1+ik_2, z_-=k_1-ik_2,w=z_+z_-=k_1^2+k_2^2\), the single angular mode restriction means
\[
\widehat{\Gamma_m}(k)=Z_m(k)F_m(w),\quad
Z_m=\begin{cases}z_+^m&m>0,\\1&m=0,\\z_-^{-m}&m<0,\end{cases}
\tag{4}
\]
for one-variable entire \(F_m\). This follows exactly as the finite-harmonic theorem: in the entire two-variable series, all monomials \(z_+^p z_-^q\) except \(p-q=m\) vanish by angular projection on each real radius, then series uniqueness in the radius. Group the remaining series in w; Cauchy estimates on arbitrarily large polydisks give its convergence on every compact w. With \(d=|m|\), along a fixed real first-coordinate ray continued to signed complex t,
\[
f(t):=\widehat{\Gamma_m}(t e_1)=t^d F_m(t^2)
\tag{5}
\]
entire, and \(f(-t)=(-1)^d f(t)\). Since \(t_*>0\), its root multiplicity (3) is equivalent to multiplicity ≥r of \(F_m\) at \(w_*=t_*^2\). It follows that
\[
F_m(w)=(w-w_*)^r H_m(w),\quad H_m\ \text{entire},\qquad
f(t)=t^d(t^2-t_*^2)^rH_m(t^2).
\tag{6}
\]
In particular f has zeros of at least r at **both** signed real contacts \(+t_*\) and \(-t_*\). This exploits actual angular selection, not an unjustified relation of different source profile radii. Formula (6) is a whole entire angular-mode factor, not only an asymptotic statement at fixed t. If m=0, actual per-color flux zero additionally gives \(F_0(0)=0\), so f has at least a double zero at t=0.

## 4. Explicit Hermite factorial bound for the relevant DC Taylor coefficient

We state and prove a one-variable bound requiring only compact spatial radius R and the above exact zeros. Let \(M=\|\Gamma_m\|_{\rm TV}\), so \(M\le2m_i\) and for every nonnegative integer N and real t
\[
|f^{(N)}(t)|=\left|\int (-iX_1)^N e^{-itX_1}\,d\Gamma_m(X)\right|\le M R^N.
\tag{7}
\]
The stronger complex form \(|f^{(N)}(z)|\le M R^N e^{R|\Im z|}\) gives the usual entire Fourier exponential-type envelope, but only the real-axis derivative bound is needed below.

Set \(a=t_*\), and first consider \(d=|m|\) with the factor (6). The polynomial
\[
p(t)=C\,t^d(t^2-a^2)^r,\qquad C=F_m(0)/(-a^2)^r,
\tag{8}
\]
of degree \(N=d+2r\) is the exact Hermite interpolant matching f at both signed contact nodes to derivative order r−1 and at t=0 to order d. Indeed both f,p have (at least) r-fold zeros at each of ±a, both vanish through d−1 at zero (empty condition for d=0), and both have coefficient of \(t^d\) equal to \(F_m(0)\). Their difference has N+1 zeros counting multiplicity on \([-a,a]\).

If \(C=0\), the target coefficient bound holds trivially. Otherwise choose the unit complex phase \(e^{-i\arg C}\), and let \(g(t)=\operatorname{Re}(e^{-i\arg C}f(t))\). The real polynomial \(p_0(t)=|C|t^d(t^2-a^2)^r\) matches the same real jets of g. Generalized Rolle's theorem gives some \(\xi\in[-a,a]\) where \((g-p_0)^{(N)}(\xi)=0\): each differentiation retains the repeated zeros with multiplicity decreased by one and produces one between each pair of successive distinct zeros, hence total counted zeros decrease by at most one per differentiation. A zero function or additional zeros only strengthens existence. Since \(p_0^{(N)}=N!|C|\), (7) yields
\[
\boxed{|F_m(0)|\le \frac{M R^{d+2r} a^{2r}}{(d+2r)!}.}
\tag{9}
\]
This handles complex-valued harmonics rigorously without a mean-value theorem for complex derivatives. It uses both signed contact zeros plus the angular order at zero, improving the simpler one-sided Taylor estimate from a single radius.

For m=0, when interested in the raw trace rather than the zero flux, write \(F_0(w)=w\widetilde F_0(w)\). Equation (6) still forces \(\widetilde F_0\) to have the r-fold zero at \(a^2\ne0\), and \(f(t)=t^2\widetilde F_0(t^2)\). Apply exactly (8)–(9) with d=2 and \(\widetilde F_0(0)=F'_0(0)\) in place of \(F_m(0)\). Thus
\[
 |F'_0(0)|\le \frac{M R^{2+2r}a^{2r}}{(2+2r)!}.
\tag{10}
\]
There is no extra assumption of vanishing raw trace. The mass zero and m=0 parity supply the double origin zero. Statements (9),(10) are upper bounds on the ambiguity of the indicated exact group DC coefficients, not recovery algorithms.

## 5. True normalized centroid, spin and trace bounds

Let the two true normalized selected group spatial distributions be \(P_i^{(j)}=m_i^{-1}\int_{B_i}q(s)\mu_s^{(j)}ds\), \(j=1,2\), with support \(K_R\). Define raw spin vector as the complex number \(\int(X_1+iX_2)^2\,dP\), raw trace \(\int|X|^2\,dP\), and mean vector identified with \(\int(X_1+iX_2)\,dP\). The real/imaginary spin coordinates are precisely raw \((M_{11}-M_{22},2M_{12})\). The m=1 and m=2 leading coefficients of the original aggregate difference's angular Fourier expansion are
\[
F_1(0)=-\frac{i}{2}\int(X_1-iX_2)\,d\Gamma_i,\qquad
F_2(0)=-\frac18\int(X_1-iX_2)^2\,d\Gamma_i.
\tag{11}
\]
For m=0 its \(w\)-linear coefficient is
\[
F'_0(0)=-\frac14\int|X|^2\,d\Gamma_i.
\tag{12}
\]
Indeed \(k\cdot X=(t/2)(e^{i\phi}(X_1-iX_2)+e^{-i\phi}(X_1+iX_2))\); expand \(e^{-ik\cdot X}\) through order two and select angular harmonics. Since \(\Gamma_i\) is real signed, magnitude of the corresponding complex plus/minus spatial moments is the same. All coefficient formulas use directly the aggregate difference \(\Gamma_i\) and its angular projection, not a probability normalization of the signed projected row.

If mode 2 satisfies the projected effective TV-\(C^{k_2}\) premise at one contacting endpoint, set \(r_2=k_2+3\). Combine (9) for d=2, (11), and \(M\le2m_i\) to obtain
\[
\boxed{\delta_2:=|\Delta(\text{true normalized raw spin})|
 \le \frac{16R^2(aR)^{2r_2}}{(2r_2+2)!}.}
\tag{13}
\]
This is the requested fixed compact-source spin ambiguity bound. It is useful as a factorial suppression in the exact enforced contact smoothness order for fixed aR, although it can be loose at small k or very broad support; the elementary unconditional bound \(\delta_2\le2R^2\) may be intersected with it. The mode-2 regularity premise alone says nothing about group centroid differences and cannot automatically turn (13) into central spin.

If separately mode 1 satisfies the same finite-order premise with \(r_1=k_1+3\) (possibly at the other endpoint), similarly
\[
\delta_1:=|\Delta(\text{true normalized mean})|
\le \frac{4R(aR)^{2r_1}}{(2r_1+1)!}.
\tag{14}
\]
If means are independently known identical, or mode 1 is one-sided TV-\(C^\infty\) at a contacting endpoint, simply use \(\delta_1=0\). Likewise mode 0 finite-order premise \(r_0=k_0+3\), (10),(12) yield
\[
\delta_0:=|\Delta(\text{true normalized raw trace})|
\le\frac{8R^2(aR)^{2r_0}}{(2r_0+2)!}.
\tag{15}
\]
With either group actual mean norm at most R, the change in its squared complex centroid and in its squared centroid norm is bounded by \(2R\delta_1\). Hence central covariance spin difference is at most \(\delta_2+2R\delta_1\), and central covariance trace difference at most \(\delta_0+2R\delta_1\), when the separate mode bounds apply. If true means coincide, the central spin difference is exactly the raw spin difference; if additionally the true selected central traces coincide, (13) immediately controls all possible covariance discrepancies through its two trace-free entries.

For normalized ellipticity (the central spin divided by trace), a common genuine trace \(T\ge T_*>0\) gives spin-normalized difference ≤\((\delta_2+2R\delta_1)/T_*\). With two possibly unequal actual covariance traces \(T_1,T_2\ge T_*\), use positivity of each covariance \(|S_j|\le T_j\), where \(S_j\) is its central spin. Then \(|S_1/T_1-S_2/T_2|\le (|\Delta S|+|\Delta T|)/T_*\), giving \((\delta_2+\delta_0+4R\delta_1)/T_*\) provided all three mode premises or equivalent independent bounds. This is an ellipticity comparison in a calibrated group target; if invoking true shear, the separate target-specific intrinsic-isotropy pullback convention still applies. No claim that merely a common trace floor supplies a common trace, and no statement for arbitrary in-group spectral reweighting.

## Scope and limitations

This is a pure exact-fiber upper bound under pairwise finite-mode effective TV regularity at touching and common compact spatial radius. It does not require a numerical derivative envelope, but it requires exact full optical field equality to enforce exact analytic contact zeros. Increasing the assumed finite integer k decreases the derived ambiguity factorially for fixed aR; no photon-number rate, noisy analytic continuation bound, minimax matching constant, or finite-C^k positive alias is established. The analytic test in §2 leaves room for actual nonzero aggregate modes at every finite k; additional global field constraints could shrink the ambiguity further, and no sharpness of (13) is claimed. As an independent check, letting k grow without bound for the *same* pair forces all such DC ambiguity bounds to zero, consistent with the already accepted all-order exact mode theorem (which in fact identifies the entire mode, not only moments). No execution, simulation, fit, hardware or new full null. Independent review requested of the finite half-integer order, both signed angular zeros, Hermite phase/Rolle count, exact moment normalization factors, and mean/trace guards.
