# Moderate-gap two-band power lower by separating the low sign roots

**Reviewed scope:** fixed cutoff pair, known shifts and weights, common positive disks and strict aggregate-isotropic pullback. The same degree-dependent χ_m is used both in solving the moment null and in the compact physical perturbation. Centered pre-aperture Taylor cancellation, then integrate the real square. Exponents 3/13 at 1/2 and 13/54 at 7/10 are lower bounds with explicit subpower loss. The threshold sqrt(2(sqrt(2)−1)) is a sufficient open interval, not necessary or sharp, and gains/constants are not uniform at its boundary.

New analytic donor subsequently independently reviewed. It changes only the leakage estimate of the independently checked wide-gap radial-nullspace construction. The target is a genuine strict improvement over leading exponent 1/4 at fixed clear-Airy cutoff ratios 1/2 and 7/10, under the same compact conditional source and true-square/known-phase conditions. This is not a universal crossover or an optimal exponent.

## Model, nullspace and source degree

Fix two known clear-Airy cutoffs \(\kappa_-<\kappa_+\), fixed known positive band masses, and exact known phase shifts. The broad compact smooth source prior admits strictly positive small conditional disks with common optical center after the known shifts (common phase and a common centered positive baseline suffice), as well as strict support and moment slack. The physical aperture is one fixed square, and actual causal adaptive HIT/MISS poses come from the fixed bounded region X. A point arm does not change the lower if it is an identical independent factor or identical conditional kernel in the complete record law.

Put \(a=(\kappa_-/\kappa_+)^2\), choose \(0<a<b<c<d<1\), and let \(t=|k|^2/\kappa_+^2\). For each m choose the very same compact radial convolution bump χ_m used in the physical realization below, with Fourier transform in [1/2,1] on the known passband, write \(w_\pm(t)=t^2\widehat\chi(\kappa_+\sqrt{t})H_{\kappa_\pm}(\kappa_+\sqrt{t})\). The low weight vanishes for t>a, both weights are bounded and they have strictly positive floors on the fixed low interior [a/4,a/2] and high interior [c,d], respectively. For \(0<\lambda<1\), let \(L=\lceil\lambda m\rceil,\ m_2=m-L,\ D=2m-L\). Choose a nonzero pair of real polynomials \(p_1,p_2\) of degrees at most m and \(m_2\) in the homogeneous nullspace
\[
 \int_0^1 t^r[w_-(t)p_1(t)+w_+(t)t^L p_2(t)]\,dt=0,\quad r=0,\ldots,D .
 \tag{1}
\]
Dimension gives existence (D+2 coefficients, D+1 rows), but not the target. Normalize \(\max(\|p_1\|_{\infty,[0,1]},\|p_2\|_{\infty,[0,1]})=1\).

## Factor the sign test before transferring across the overlap

Let \(p_1^0=p_1-p_1(0)\). Construct a sign polynomial \(V=\pm V_1V_0V_2\), where \(V_1\) contains the interior sign-changing roots of \(p_1^0\) in (0,a), \(V_2\) those of \(p_2\) in (b,1), and \(V_0\) is one bridge factor with root in (a,b) when necessary, otherwise one. Omit a sign requirement when its polynomial vanishes identically. Thus \(V p_1^0\ge0\) on [0,a] and \(Vp_2\ge0\) on [b,1]. All roots are real in [0,1], its leading coefficient is ±1, and the degree is at most \((m-1)+m_2+1=D\), because \(p_1^0\) is divisible by t. In particular \(|V|\le1\) on [0,1] and \(|V|\ge1\) on \(|z|=2\).

Define \(R_0=(\sqrt d+\sqrt c)/(\sqrt d-\sqrt c)\), and
\[
 g_\lambda=\frac{\lambda^\lambda}{(1+\lambda)^{1+\lambda}},\qquad
 G_\lambda=\max\left\{(b/c)^\lambda,\
          g_\lambda\frac{(a/c)^{1+\lambda}}{1-a/c}\right\}.
 \tag{2}
\]
A sufficient leakage guard is
\[
 G_\lambda R_0^{\,2(1-\lambda)}<1. \tag{3}
\]
Here is the distinction from extrapolating the whole sign test: every low root \(z\in[0,a]\) is compared directly to the t^L filter. For \(t\in[0,b]\),
\[
 (t/c)^\lambda\frac{|t-z|}{c-z}\le G_\lambda .
\]
If \(t\ge z\), the ratio without the power is at most \(b/c\), since \((b-z)/(c-z)\le b/c\). If \(t<z\), the maximum of \(t^\lambda(z-t)\) on [0,z] is \(g_\lambda z^{1+\lambda}\); divide by \(c^\lambda(c-z)\) and increase z to a. With s=deg \(V_1\le m-1\), allocate an exponent λ to each of its s roots, leaving at least \(\lambda(m-s)\) from \(L\ge\lambda m\). Since \(V_1(c)>0\), this proves
\[
 t^L |V_1(t)|\le c^L V_1(c)G_\lambda^m
 \quad(0\le t\le b).
 \tag{4}
\]
On [c,d] one instead has \(V_1(t)\ge V_1(c)\), \(t^L\ge c^L\), and \(|V_0(t)|\ge \min(1,c-b)>0\). On [0,b], \(|V_0|\le1\). Thus, writing \(I_+=\int_b^1|Vp_2|t^Lw_+\), its lower bound contains \(c^L V_1(c)\int_c^d|V_2p_2|\) times a fixed positive constant, while the overlap leakage has absolute value at most a constant times \(c^L V_1(c)G_\lambda^m\sup_{[0,b]}|V_2p_2|\).

Only \(V_2p_2\), of degree at most \(2(m-L)\), now needs Legendre extrapolation. The real affine coordinates from [c,d] on [0,b] have modulus at most \((c+d)/(d-c)\), so a degree-q Legendre term grows by at most \(R_0^q\); its coefficients cost \(O(q+1)\) times the L¹ norm on [c,d]. Therefore the absolute leakage is at most
\[
 C(m+1)^2[G_\lambda R_0^{2(1-\lambda)}]^m I_+\le I_+/2
\]
for all sufficiently large m by (3). This is absorption of the actual overlapping high transfer below b, not a disjoint-band approximation.

Test (1) with V. With \(I_-=\int_0^a |Vp_1^0|w_-\), and using \(|\int Vw_-|\le1\), the preceding bound gives \(|p_1(0)|\ge I_-+I_+/2\). On each of the two fixed positive interior intervals, Legendre norm propagation from the interval L¹ norm to the circle \(|z|=2\) costs at most an exponential in polynomial degree (e.g. the usual binomial formula for the Legendre coefficients on its fixed affine coordinates). Apply this to \(VU\) for \(U=p_1^0\) and \(U=p_2\), respectively; the monic-root bound on the circle and maximum modulus imply
\[
 \int_J|V U|\ge e^{-O(m)}\|U\|_{\infty,[0,1]} .
\]
The high factor \(c^L\) is itself only exponentially small in m. If \(|p_1(0)|<1/2\), normalization forces one of \(\|p_1^0\|_\infty,\|p_2\|_\infty\) to be ≥1/2. In either case the true aggregate target obeys \(|p_1(0)|\ge c_1 e^{-C_1m}\).

## Exact examples and non-universal sufficient range

For \(\lambda\ge1/2\), \(g_\lambda\le g_{1/2}=2/(3\sqrt3)<1/2\) by differentiating \(\log g_\lambda\). If \(a/c\le2/3\), the second term in (2) is therefore no greater than \((a/c)^\lambda\le(b/c)^\lambda\). Two explicit choices, with all inequalities strict:

* **Cutoff ratio 1/2:** \(a=1/4,\ b=51/200,\ c=16/25,\ d=(99/100)^2,\ \lambda=5/6\). Then \(G_\lambda=(b/c)^\lambda,\ b/c=51/128<2/5,\ R_0=179/19<19/2\). Raising (3) to the sixth power, its left side is at most \((b/c)^5 R_0^2<(2/5)^5(19/2)^2=2888/3125<1\).
* **Cutoff ratio 7/10:** \(a=49/100,\ b=491/1000,\ c=(23/25)^2,\ d=(999/1000)^2,\ \lambda=12/13\). Here \(a/c<2/3,\ b/c=2455/4232<7/12,\ R_0=1919/79<25\). Raise (3) to the thirteenth power: \((b/c)^{12}R_0^2<(7/12)^{12}\cdot625<1\), since \((7/12)^3<1/5\).

More generally, for any fixed \(a<2(\sqrt 2-1)\), choose \(c\in(a,1)\) with \(a/c<2(\sqrt2-1)\), followed by \(b\in(a,c)\) and d in (c,1). At \(\lambda=1\), formula (2) gives \(G_1<1\) because its second term is \((a/c)^2/[4(1-a/c)]<1\), and the extrapolation factor in (3) is one. Continuity then supplies a fixed \(\lambda<1\) sufficiently close to one satisfying (3). Equivalently the construction works at any fixed cutoff ratio below \(\sqrt{2(\sqrt 2-1)}\) with a suitable choice, albeit potentially a very small exponent improvement. This is a sufficient crossover from this proof, not a necessary threshold or an obstruction at larger ratios.

## True aperture and lower rates

As in the independently checked wide-gap construction, realize the pre-phase signed source spectra as a common small compact radial smooth bump times the spin polynomial \(k_2^2-k_1^2\), times \(p_1(t)\) or \(t^L p_2(t)\), translated to the respective pre-phase centers. Its total differential degree is \(M=2m+2\). Each signed component has zero flux, centroid, trace and mixed moment; the high spin is zero, while the low spin is \(4p_1(0)\). True shifted optical centers agree and polar integration reduces centered pre-aperture Taylor coefficients through degree \(2D+3\) to the moments in (1). The physical square is integrated **after** this pre-aperture cancellation on the enlarged real set X+Q, with factorial Taylor remainder of order \(2D+4=(2-\lambda)M+O(1)\). No radial approximation to the square is used.

Convolving a small fixed radial smooth bump with M small uniform disks gives the controlled \((CM)^M\) derivative cost for this degree and does not change compact support, by the first-derivative boundary-measure allocation. Polynomial coefficient cost is only exponential because \(\|p_i\|_\infty\le1\) on [0,1]. Take a common perturbation amplitude \(t_M=e^{-M\log M-O(M)}\) with a sufficiently large linear debit, divided by each fixed positive band weight when inserted into its conditional density. Positivity, compact support and strict tensor reserves hold; the patch mean difference is at most \(e^{-(3-\lambda)M\log M}\), while the weighted spin gap is at least \(e^{-M\log M-O(M)}\) by the target bound. The conditional Bernoulli KL chain bound for n paid causal HIT/MISS shots is at most Cn times the squared uniform mean discrepancy, with identical independent point factor or identical conditional reference kernel contributing zero KL. Choose even M with \(2(3-\lambda)M\log M\) just above \(\log n\) plus a fixed margin; harmonic-overlap two-point risk yields
\[
 R_n\ge c\,n^{-1/[2(3-\lambda)]}\exp[-C\log n/\log\log n].
\]
Thus the two concrete examples give leading lower exponents **3/13 at ratio 1/2** and **13/54 at ratio 7/10**, both strictly below 1/4. The aligned actual shear pullback under the strict aggregate-isotropic covariance class is unchanged from the audited lower. No statement is made for fixed exact intrinsic size, full radial morphology, arbitrary nonoverlapping shifted supports, passive whole-plane measurements, or minimax optimality. All analysis is static; no data, numerical or optical runs, external search or repository action.
