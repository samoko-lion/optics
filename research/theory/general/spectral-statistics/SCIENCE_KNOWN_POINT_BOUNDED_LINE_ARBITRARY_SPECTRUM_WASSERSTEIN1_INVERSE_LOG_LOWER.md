# Actual single-line known-point spectral inverse: positive binomial atoms impose inverse-log W1 lower and exclude every uniform Hölder modulus

**Deterministic stability limitation (independent math and physical PASS), no finite-photon theorem.** In a fixed calibrated normalized clear-Airy or known hard-annular ordinary model, even when the one common spatial point is supplied exactly, arbitrary unknown true incident spectra on the positive compact reciprocal-cutoff bracket cannot be recovered with a uniform Hölder modulus in spectral Wasserstein-1 distance from exact raw square HIT/MISS field differences restricted to any fixed bounded axial line pose segment. Positive binomial even/odd atomic spectra have exact gap \((S-L)/N\) in W1 while their genuine raw mean field discrepancy is at most \(C\lambda^{-N}\) for fixed \(\lambda>1\). Thus the deterministic uniform inverse modulus has an inverse-log **lower** scale. This is compatible with the accepted exact continuous single-line spectral uniqueness theorem and says nothing about a matching upper, numerical conditioning for selected parametric spectra, finite counts or covariance. No simulation/optical execution.

## 1. Held known physical model and deterministic distance

Fix known normalized unobscured clear disk or any fixed known normalized hard annulus, calibrated true reciprocal cutoff \(s\in[L,S]\subset(0,\infty)\) with \(0<L<S<\infty\), known registered centered square W of positive finite area \(A_W\) and finite side length, zero chromatic shift, unit admitted gain. The proof also uses only the normalized known OTF compact support \(|k|\le1\), \(|H(k)|\le1\) at s=1 and literal same known scale dilation, which the held fixed finite concentric complex-zone pupil satisfies; no extension to unknown phase, varying throughput or arbitrary s-dependence claimed. Fix the actual spatial point \(a\in K_R\) once and for all, known, common across all wavelengths; the incident joint positive probability \(\nu(ds)\delta_a(dx)\) has arbitrary spectral probability \(\nu\) on [L,S], unknown, including atoms. True ordinary square HIT mean at pose p is
\[
 Y_\nu(p)=\int_{[L,S]} K(s,p-a)d\nu(s),\quad
 \mathrm{MISS}=1-Y_\nu(p)
\]
with fixed calibrated normalized point-to-square capture kernel K, no spectral tag or independent survival field.

Let \(\Omega\) be any fixed bounded horizontal side-aligned real pose segment \(p=(t,b_0)\), e.g. nonempty open segment with finite endpoints. Define raw deterministic field discrepancy
\[
 d_{\Omega}(\nu,\nu')=\sup_{p\in\Omega}|Y_\nu(p)-Y_{\nu'}(p)|.
\tag{1}
\]
True MISS discrepancy identical; probability TV of the two-category one-incident vector at p is exactly the same absolute HIT discrepancy (full two-coordinate probability-vector L¹ is twice it). Exact mean fields only, not a model of mean precision achieved by any finite exposure or direct Fourier samples. The spectral target distance is ordinary Wasserstein–1 on the calibrated s interval with cost \(|s-s'|\). The prior independently accepted single-axis common-point theorem shows exact continuum line means identify arbitrary spectrum when point known. We prove a quantitative deterministic obstruction to a common Hölder inverse, despite that exact injectivity.

## 2. Genuine positive atomic spectra and their exact Wasserstein-1 separation

For each integer \(N\ge1\) set \(h=(S-L)/N>0\), \(s_j=L+jh,\ j=0,\ldots,N\). Define genuine true incident spectral probabilities
\[
 \nu_N^+=2^{1-N}\sum_{\substack{0\le j\le N\\ j\text{ even}}}
         \binom Nj\delta_{s_j},\qquad
 \nu_N^-=2^{1-N}\sum_{\substack{0\le j\le N\\ j\text{ odd}}}
         \binom Nj\delta_{s_j}.
\tag{2}
\]
All displayed masses positive, total mass each exactly1 because even/odd binomial sums equal \(2^{N-1}\). Different actual spectra with same known spatial point, fixed calibrated operator and true incident unit normalization. Signed difference
\[
 \Delta_N=2^{1-N}\sum_{j=0}^N(-1)^j\binom Nj\delta_{s_j}
\]
has total variation exactly2 (disjoint supports), and annihilates every polynomial in s of degree <N, by Nth finite difference identity (up to common sign \((-1)^N\)). This is a deterministic exact moment cancellation, no data fitting.

For \(s\in[s_j,s_{j+1})\) and j=0,\ldots,N−1, its cumulative mass equals
\[
 C_j=2^{1-N}\sum_{i=0}^j(-1)^i\binom Ni
    =2^{1-N}(-1)^j\binom{N-1}j .
\]
The alternating partial binomial sum follows directly by Pascal identity/telescoping and holds also j=0,N−1. In one dimension W1 for ordered nodes equals the sum over adjacent intervals of length times absolute signed cumulative mass. For a self-contained verification in this discrete case: the cost of transporting between two nodes is h times the number of crossed adjacent edges. Net mass crossing edge j must equal C_j, so any coupling has cost at least \(h\sum |C_j|\). Order-preserving (quantile) matching of the ordered positive source and target masses has no crossing of any one edge in both directions, and therefore achieves exactly that bound (allow mass splitting). Consequently
\[
 W_1(\nu_N^+,\nu_N^-)
   = h\,2^{1-N}\sum_{j=0}^{N-1}\binom{N-1}j
   = h=\frac{S-L}{N}.
\tag{3}
\]
This gap is exact in calibrated s, not a statement about spatial covariance (both worlds same point), nor total variation or a physical wavelength scale without a specified mapping.

## 3. Actual point-square kernel holomorphy in s and uniform polynomial approximation on the fixed pose segment

Let \(\pi_1\) be the actual normalized monochromatic spatial PSF at reciprocal cutoff 1 in the same calibrated pupil. With Fourier convention \(e^{-ik\cdot x}\) its transfer \(H_1(k)\) bounded in modulus by 1 (normalized pupil autocorrelation), support \(|k|\le1\). Thus
\[
 \pi_1(z)=(2\pi)^{-2}\int_{|k|\le1}H_1(k)e^{ik\cdot z}\,dk
\]
entire in complex spatial coordinates z, with uniform bound \(|\pi_1(z)|\le(4\pi)^{-1}e^{|\Im z|}\) from disk area π and \(|k|\le1\). The known actual dilation gives real positive s PSF \(\pi_s(u)=s^{-2}\pi_1(u/s)\), exactly by Fourier scaling in two dimensions. Hence actual real square capture
\[
 K(s,p-a)=\int_W s^{-2}\pi_1((p-a+y)/s)dy
\tag{4}
\]
(up to irrelevant aperture reflection for centered W) extends holomorphically in complex \(s\ne0\) for fixed real p, by local compact domination of entire \(\pi_1\). This is the actual spatial kernel's parameter analyticity under its known dilation, not analyticity of the clipped physical transfer pointwise in s across a moving cutoff, or an additional observed complex frequency.

Let \(c=(L+S)/2\), \(a_s=(S-L)/2>0\), and transform s=c+a_s z from real interval [-1,1]. Choose any fixed Bernstein ellipse parameter \(\lambda>1\) such that the closed ellipse in s stays in \(\Re s\ge L/2\), with strict positive gap to 0. For example \(\lambda=1+\min(1,L/(2a_s))\) works: the ellipse real semi-axis in z is \((\lambda+\lambda^{-1})/2<\lambda\), so leftmost s >\(c-a_s\lambda\ge L/2\). Compact ellipse is contained in the holomorphic s-domain with room. Since \(\Omega\) bounded and W finite, define \(B=\sup_{p\in\Omega,y\in W}|p-a+y|<\infty\). On this common s ellipse \(|s|\ge L/2\) and \(|\Im((p-a+y)/s)|\le 2B/L\), even if p real only bounded. Thus from (4) one fixed uniform bound is
\[
 |K(s,p-a)|\le M=\frac{A_W}{\pi L^2}e^{2B/L}
 \quad(p\in\Omega,\ s\text{ on/inside chosen ellipse}).
\tag{5}
\]
No estimate over unbounded poses asserted by this complex-s argument.

Elementary Chebyshev polynomial approximation with all constants: for fixed p, let \(f_p(z)=K(c+a_s z,p-a)\), holomorphic on a neighborhood of closed ellipse and bound M on it. The pullback \(f_p((\zeta+\zeta^{-1})/2)\) holomorphic on annulus containing \(\lambda^{-1}\le|\zeta|\le\lambda\), symmetric under \(\zeta\leftrightarrow\zeta^{-1}\). Its Laurent coefficients \(b_j(p)\) satisfy \(b_{-j}=b_j\) and \(|b_j(p)|\le M\lambda^{-j}\) for j≥0 by Cauchy on outer circle |\(\zeta\)|=λ. On real z∈[-1,1] the resulting series \(b_0+2\sum_{j\ge1} b_j T_j(z)\) converges uniformly absolutely since \(T_j\) usual Chebyshev and \(|T_j(z)|\le1\). Truncating at degree N−1 and translating back to s yields a polynomial \(Q_{p,N-1}(s)\) of degree <N with uniform bound
\[
 \sup_{s\in[L,S]}|K(s,p-a)-Q_{p,N-1}(s)|
        \le \frac{2M\lambda^{-N}}{1-\lambda^{-1}},
              \quad p\in\Omega.
\tag{6}
\]
No need to compute it or observe complex s, and coefficients may depend on p; only uniform error constant used.

## 4. Deterministic raw field small, hence lower scale for any uniform inverse

By the exact polynomial annihilation in §2 and TV two, for each actual p
\[
 |Y_{\nu_N^+}(p)-Y_{\nu_N^-}(p)|
   =\left|\int(K(s,p-a)-Q_{p,N-1}(s))d\Delta_N(s)\right|
   \le C\lambda^{-N},\qquad
 C=\frac{4M}{1-\lambda^{-1}}.
\tag{7}
\]
Thus same bound for actual complete ordinary mean discrepancy (1) uniformly on the chosen bounded segment. All optical fields actual physical real s, real poses, same normalized known pupil, no virtual analytic continuation as data. Combining (3),(7) excludes any uniform Hölder inverse from this raw field norm to calibrated spectral W1 over the admitted arbitrary spectral class: for any fixed \(\alpha>0,C_\alpha<\infty\), a bound \(W_1\le C_\alpha d_\Omega^\alpha\) on all true spectra would give \((S-L)/N\le C_\alpha(C\lambda^{-N})^\alpha\) for every N, impossible as N→∞.

More precisely define the deterministic inverse ambiguity modulus
\[
 \omega(\delta)=\sup\{W_1(\nu,\nu'):
          \nu,\nu'\text{ positive true spectral probabilities on }[L,S],
          \ d_\Omega(\nu,\nu')\le\delta\}.
\]
For \(0<\delta<C\), choose \(N=\max(1,\lceil\log(C/\delta)/\log\lambda\rceil)\). Then (7)≤δ and \(N\le \log(C/\delta)/\log\lambda+1\), giving the explicit inverse-log **lower**
\[
 \boxed{\displaystyle
 \omega(\delta)\ \ge\
 \frac{(S-L)\log\lambda}{\log(C/\delta)+\log\lambda}.}
\tag{8}
\]
No matching upper, optimal lower constant, conditional spectral density regularity, inverse-log rate in any other metric, or statistical lower/estimator implied. In particular this compatible with the accepted exact single common point one-line spectral injectivity and qualitative compact inverse continuity in weak/W1 on the fixed compact spectral domain: the spectra in (2) change with N and their W1 gap tends to zero, but not with any common positive power of the raw mean error. It does not show fixed distinct spectral pair same complete law or apply to one fixed finite atom count bound N0. The pose segment is fixed bounded; the complex-s bound not uniform over all p→∞, so the obstruction pertains precisely to this deterministic bounded complete mean norm. No finite incidence counts, noise model, confidence, covariance, numerical evaluation, practical dose or hardware claim.

Independent math and physical reviews PASS; see accompanying files.
