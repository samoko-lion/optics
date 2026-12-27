# Sharp deterministic W1 exponent for at most N spectral atoms at one fixed known common point

**Candidate theorem for independent mathematical and physical review.** Fix the known normalized clear disk or a known fixed uniform hard annulus 0<ρ<1, the positive calibrated reciprocal-cutoff bracket 0<L<S<∞, the registered native square of side w>0, and one **fixed known common spatial point** x₀ for all colors in both worlds. Zero chromatic displacement, unit admitted gain, true total spectral probability one. The line is horizontal and parallel to a side of the square (or the vertical counterpart by symmetry); its transverse displacement from x₀ is fixed and known, possibly zero. Let I be any fixed compact real axial-pose interval of positive length. For arbitrary spectral probabilities ν,ν̃ with at most N atoms each, collisions and zero weights permitted, let Jν,Jν̃ be their actual square capture means on I. Then there exists a finite constant depending only on the fixed model, I and N such that
\[
 W_1(ν,ν̃)\le C_N \|Jν-Jν̃\|_{C(I)}^{1/(2N-1)}.\tag{1}
\]
The joint W1 for the same fixed x₀ is exactly this spectral W1, using the usual Euclidean coordinate cost. The exponent is optimal as a uniform deterministic Hölder exponent by the separately constructed positive shrinking binomial pairs (see final paragraph). There is also a sufficiently fine fixed finite grid on I for which (1) holds with its max norm; no bound on its size or generic minimum grid size is proved. In particular, this is **not** a sharp upper for the unknown common spatial point model. No measured Fourier samples, no separate stripe field, no counts, no statistical/covariance result or optical execution.

## 1. Actual kernel analyticity and a distributional transverse Abel identity near DC

Use Fourier convention \(\widehat f(k)=\int e^{-ik\cdot x}f(x)dx\); the fixed units calibrate the normalized radial OTF as H(s|k|), zero for s|k|>1. Let t denote the line coordinate relative to the known longitudinal coordinate of x₀, and d the signed fixed transverse displacement. Write
\[
 A(v)=\int_{-w/2}^{w/2} e^{ivy}dy,\qquad W_d(v)=A(v)\cos(dv).
\]
A and W_d are even entire, A(0)=W_d(0)=w. For monochromatic s the actual square mean has the inverse Fourier representation
\[
 K(s,t)=(2\pi)^{-2}\int_{\mathbb R^2}e^{iut} A(u)A(v)e^{ivd}
                     H(s\sqrt{u^2+v^2})\,du\,dv.\tag{2}
\]
All integrations have compact frequency support. This is the line restriction of the actual two-dimensional square-convolved PSF, not a measured stripe-integrated field. True ordinary MISS is 1−K.

The normalized spatial PSF scales as π_s(z)=s^{-2}π_1(z/s), with π_1 entire in two complex spatial coordinates by the compact-frequency inverse integral. Integrating over the fixed square gives K(s,t) holomorphic jointly for complex s away from zero and complex t (locally uniform bounds). Alternatively after k=ξ/s in (2) for real s>0, the fixed compact ξ integral yields |∂_s^j K(s,t)|≤C_j(1+|t|)^j for real t and s in any slightly enlarged fixed positive bracket. Thus differentiation in s also holds as a tempered distribution in t, and its 1D Fourier transform commutes with every fixed finite s derivative. These facts do not require smoothness of the clipped OTF at its moving edges.

We prove that **every nonzero finitely supported spectral jet functional** T (a finite real or complex linear combination of evaluations of finitely many derivatives at finitely many positive s values in [L,S]) has T[K(·,t)] not identically zero on I. Such functionals may be viewed as distributions, with any conventional derivative-of-delta signs absorbed into their coefficients.

For real s near [L,S] define b_s(y)=H(s√y) for y≥0, zero for y<0. Regard b_s as a compactly supported distribution in y. Its dependence on s is C∞ into distributions: for any smooth compact test φ,
\[
 \langle b_s,\phi\rangle=s^{-2}\int_0^1 H(\sqrt z)\phi(z/s^2)dz.\tag{3}
\]
All derivatives of the right side follow by ordinary differentiation of the smooth test and scale factor over the fixed compact z interval. For a slightly enlarged real s bracket the common support lies in [0,M] for some finite M. Apply T to (3) to define the compact finite-order distribution b_T in y, also with support [0,M]. No pointwise differentiated cutoff edge is assumed.

For each physical s, taking the 1D Fourier transform of (2), the coefficient at u is (2π)^{-1}A(u) times
\[
 F_s(x)=\int_x^\infty (y-x)^{-1/2} W_d(\sqrt{y-x}) b_s(y)dy,\qquad x=u^2\ge0.\tag{4}
\]
This is the actual transverse integral using evenness and y=u²+v²; the two signs of v and Jacobian give the displayed factor exactly. Although (4) is an ordinary integral for each positive s, its high spectral derivatives can be distributions at moving edge values. Therefore we do **not** divide by A at its remote discrete zeros or assume continuity there.

Instead fix a small a>0 such that for all s in a real neighborhood of [L,S] and 0≤y≤2a the physical OTF is in its common native central branch, with convergent odd series in s√y. For a clear disk H(r)=1+Σ_{n≥0} c_n r^{2n+1} near r=0, all c_n nonzero, from H'(r)=−(4/π)√(1−r²). For the hard annulus in its central saturated-cross regime,
\[
 H_ρ(r)=\{H_c(r)+ρ^2H_c(r/ρ)-2ρ^2\}/(1-ρ^2);
\]
its odd coefficient is the corresponding clear coefficient times (1+ρ^{1−2n})/(1−ρ²), again nonzero. The constant is exactly 1 in each case. The small a is fixed strictly below all relevant positive branch edges of the known model; clear pupil is the separate native formula, no ρ→0 limit.

Consequently for y∈[0,2a] the distribution b_T is represented by the ordinary function
\[
 b(y)=b_0+\sum_{n\ge0} d_n y^{n+1/2},\qquad b_0=T[1],\quad
 d_n=c_n^{\rm native} T[s^{2n+1}].\tag{5}
\]
The series converges there with its usual differentiated interior bounds after choosing a with a strict radius margin; s derivatives of fixed finite order preserve convergence by holomorphic local uniformity. In particular b is smooth at a. Define b_low as the ordinary function b(y) on [0,a], zero elsewhere, and b_hi=b_T−b_low, a compact distribution supported in [a,M]. For 0<x<a/4 the T derivative of (4) is the ordinary function
\[
 F_T(x)=
 \int_0^{a-x} t^{-1/2}W_d(\sqrt t)b(x+t)dt
 +\langle b_{hi}(y),\chi(y)(y-x)^{-1/2}W_d(\sqrt{y-x})\rangle,\tag{6}
\]
where χ is any fixed smooth compact cutoff equal to one on a neighborhood of [a,M] and supported away from y≤a/2. The second term does not depend on χ within that specification. For |x|<a/4 use the root branch positive for real y−x>0: this high-pairing term is holomorphic in x there. Indeed (y−x)^−1/2 and all finitely many needed y derivatives are uniformly holomorphic and bounded on smaller x disks and the compact χ support; W_d(√z) is entire in z by evenness. Continuity of the compact finite-order distribution gives holomorphy by power-series differentiation. In particular it has bounded derivatives of any fixed order on smaller disks. To justify (6) explicitly, make the same fixed cut at a in b_s before T: the low part is a usual integral with a common central analytic series in s, differentiable under the integral; the high compact distribution has the fixed supported lag test above and differentiation follows from (3). On compact small positive u ranges these operations and bounds also hold under smooth u test integration. Thus the restriction of the actual longitudinal Fourier transform of T[K] to 0<u<√(a/4) has the ordinary smooth coefficient (2π)^{-1}A(u) F_T(u²). This local statement, with no asserted regularity of the differentiated Fourier transform at remote u, is sufficient.

If T[K] vanishes on I, its entire t continuation vanishes on the full real line. Its tempered Fourier transform is therefore zero. Shrink the positive near-zero u interval if needed so A(u)≠0 (A(0)=w>0). Equation (6) and the local smooth coefficient identity imply
\[
                         F_T(x)=0\quad(0<x<x_*),\tag{7}
\]
for some fixed x_*>0. This uses only distributional Fourier uniqueness of an identically zero real trace, not an observed transform.

## 2. A logarithmic small-frequency derivative forces confluent independence

Suppose any d_n in (5) is nonzero, and let n be the least such index. Within 0<y≤a,
\[
 b^{(n+1)}(y)=d_n\kappa_n y^{-1/2}+O(y^{1/2}),\qquad
 \kappa_n=(n+1/2)(n-1/2)\cdots(1/2)>0.\tag{8}
\]
The constant b₀ vanishes under this derivative; existence of (8) follows directly by differentiating the convergent central series. The first (low) term of (6) may be differentiated n+1 times for fixed x>0 under its t integral, with moving upper endpoint. All endpoint terms are bounded as x↓0: the endpoint t=a−x remains away from 0, and b and its needed derivatives near y=a are smooth. The remaining integral is
\[
 \int_0^{a-x}t^{-1/2}W_d(\sqrt t)b^{(n+1)}(x+t)dt.
\]
Use W_d(√t)=w+O(t) on [0,a]. Inserting (8) gives
\[
 d_n\kappa_n w\int_0^{a-x}{dt\over\sqrt{t(t+x)}}+O(1).
\]
Indeed the W_d−w term is bounded by a constant times \(\int t^{1/2}(x+t)^{-1/2}dt\), and the central remainder by a constant times \(\int t^{-1/2}(x+t)^{1/2}dt\); both are bounded uniformly as x↓0. The first integral equals 2 asinh√((a−x)/x)=log(1/x)+O(1). The high term in (6) has bounded n+1 derivative by holomorphy. Thus
\[
              F_T^{(n+1)}(x)= d_n\kappa_n w\log(1/x)+O(1)\quad (x\downarrow0),\tag{9}
\]
contradicting (7) because the displayed coefficient is nonzero. In particular a possible nonzero constant b₀ causes no unbounded contribution or cancellation. This argument remains valid for complex T by its nonzero coefficient magnitude.

It follows that every odd moment T[s^{2n+1}] vanishes. For finitely many distinct positive support points s_i with derivative multiplicities r_i, this forces T=0: at v_i=s_i², ordinary Hermite polynomial interpolation supplies arbitrary prescribed jets in v of orders 0,...,r_i−1. To recall why, the interpolation map on polynomials of degree <Σr_i is square and injective because a polynomial in its kernel is divisible by ∏(v−v_i)^{r_i}. The map p(v)↦s p(s²) has invertible triangular jet transformations at each s_i>0, by the nonzero coordinate derivative 2s_i and multiplication factor s_i. Thus the functions s p(s²), which are exactly finite linear combinations of odd monomials, realize arbitrary jets at the supports of T. A finite jet functional vanishing on all of them is zero. We have proved the required independence of the actual line-capture s-derivative jets of **every finite total multiplicity**, including at endpoints. Crucially this avoids extending the earlier ordinary continuous-measure weighted Abel cancellation through zeros of longitudinal sinc for distributional jets.

## 3. Uniform normalization through coalescences and moment control

Let \(F(s)=K(s,\cdot)|_I\in C(I)\). Fix once and for all a surrounding simple complex contour Γ enclosing [L,S] in the right half-plane, separated from it and lying in the s-holomorphy domain of F. Uniform holomorphy into C(I) follows from the compact spatial and pose integration in §1. For any sorted multiset \(L\le s_1\le\cdots\le s_r\le S\), 1≤r≤2N, let the first j Newton divided-difference functional be
\[
 D_j^{\mathbf s} f={1\over2\pi i}\oint_Γ
             {f(z)\over\prod_{i=1}^j(z-s_i)}dz,\qquad j=1,\dots,r .\tag{10}
\]
For ordinary analytic scalar f at distinct nodes this is the usual divided difference by residues; at repeated nodes it is the corresponding sum of finitely many derivative jets by the repeated-pole residue formula. The same holds in C(I) by uniformity in t. For continuous parameter variation including collisions, (10) is uniform-norm continuous since the contour stays a positive distance from every node. For real analytic real values on the bracket these functionals have real coefficients on their real jets. Each D_j annihilates monomials of degree below j−1 and maps the monic monomial s^{j−1} to 1; this follows also from the coefficient of z^{-1} at infinity for the rational scalar integrand of a polynomial of degree ≤j−1. Hence the r functionals are independent throughout the compact multiset domain, including coalescences, by their triangular matrix on monomials through degree r−1.

For any nonzero coefficient vector a∈R^r, the spectral jet T=Σ a_j D_j is nonzero, so §§1–2 imply Σ a_j D_j F does not vanish in C(I). The continuous function
\[
 (\mathbf s,a)\longmapsto\left\|\sum_{j=1}^r a_j D_j^{\mathbf s}F\right\|_{C(I)}
\]
on the compact sorted multiset domain times the Euclidean unit sphere has a strictly positive minimum γ_r. This minimum depends on the known model and r but not on node separation. No exponent or usable numerical size of γ_r is asserted.

Let σ=ν−ν̃, merge all coincident locations, remove zero masses, and let its r≤2N distinct support nodes be sorted. If r=0 or 1 then σ=0 by equal total mass. Otherwise evaluation at the r distinct nodes spans the same r-dimensional functional space as the D_j (independence just proved and residues supported on these nodes). Write σ acting on analytic tests uniquely as Σ a_j D_j. Let δ=||Jν−Jν̃||_{C(I)}. The compact norm reserve gives ||a||₂≤δ/γ_r. For any monomial s^k with 0≤k≤2N−1, each D_j s^k is uniformly bounded on the same compact multiset domain by (10). There are finitely many r,j,k. Hence
\[
        \max_{0\le k\le2N-1}\left|\int s^k dσ(s)\right|\le C_0 δ.\tag{11}
\]
All constants here are fixed as N and the optical model are fixed. This is a deterministic comparison of finite moment differences with actual line means, not extraction of noisy moments or separately observed polynomial scores.

## 4. Elementary sharp moment-to-W1 comparison

For completeness a smoothing-and-interpolation argument suffices; no moment-comparison black box is required. Put ε=max_{0≤k≤r−1}|∫s^k dσ| for r≥2. If ε=0 then σ=0 by the ordinary Vandermonde interpolation at its distinct nodes. If ε≥1 the bound below is trivial after enlarging a fixed constant because W1≤S−L. For 0<ε≤1 choose h=ε^{1/(r−1)}. Every real 1-Lipschitz test f on [L,S] can be shifted to f(L)=0 and extended by constants outside [L,S], staying 1-Lipschitz and bounded by S−L. Convolve with a fixed smooth nonnegative unit-mass mollifier supported in [−h,h], obtaining f_h with ||f_h−f||_∞≤h and ||f_h||_∞≤S−L. For j≥1 differentiating the mollifier with zero integral gives
\[
 ||f_h^{(j)}||_∞\le C_j h^{1-j}
\]
by subtracting the value f at the center and using Lipschitzness. Interpolate f_h at the r actual distinct nodes by the Newton polynomial P of degree ≤r−1. Its order j divided difference for j≥1 is bounded by ||f_h^{(j)}||_∞/j! (repeated Rolle's theorem on the interpolation remainder gives this ordinary real-node mean-value bound). The order zero coefficient is bounded by S−L. The Newton basis polynomial ∏_{i=1}^j(s−s_i) has monomial coefficient l1 norm ≤(1+S)^j, and h≤1. Thus the monomial coefficient l1 norm of P is ≤C h^{-(r−2)}, uniformly over all node separations. Because P=f_h at every σ node and both positive probabilities have mass one,
\[
 \left|\int f\,dσ\right|
   \le 2h+\left|\int P\,dσ\right|
   \le2h+C\epsilon h^{-(r-2)}
   \le C'\epsilon^{1/(r-1)}.\tag{12}
\]
The 1D Lipschitz-test dual characterization of W1 (equivalently integrating absolute cumulative mass difference) yields the same upper bound on W1. Combine with (11), use finite r≤2N and δ≤1 for actual scalar probability means, absorb the trivial large-ε range into the fixed constant, and obtain (1). For N=1 we have r≤2 and this is Lipschitz W1. A different fixed ground coordinate scaling only changes the constant.

## 5. Exact exponent ceiling, fixed finite grid existence, and scope

The separately sealed shrinking binomial pair theorem, `SCIENCE_FINITE_SPECTRAL_ATOMS_COMMON_POINT_WASSERSTEIN1_HOLDER_EXPONENT_CEILING.md`, uses 2N nodes s_*+jh with j=0,...,2N−1 in a fixed interior subbracket, even/odd binomial probabilities normalized by 2^{2N−2}, N atoms each. It gives exactly W1=h and actual line mean discrepancy ≤C h^{2N−1} by the uniform fixed-order s derivatives of the real capture, for every bounded line pose interval or fixed finite sample. Hence no global exponent >1/(2N−1) is possible. On the fixed known point and entire I in this theorem, (1) attains that exponent. Collision/fewer-atom limits are admitted, not a uniformly separated prior.

There is also an existence-only deterministic discretization: for each r≤2N the normalized family Σ a_j D_jF over the above compact multiset and unit sphere is compact in C(I), and consequently uniformly equicontinuous. Since its sup norm is ≥γ_r, a sufficiently fine fixed grid on I has max absolute sampled value ≥γ_r/2 for that entire family (approach each maximizing pose by a grid point using the uniform continuity modulus). A grid fine enough for finitely many r has this property simultaneously. Replace the norm reserve in §3 by the grid reserve and obtain (1) with max grid norm, again with the sharp ceiling. This does not prove that an arbitrary exact-identifying finite grid, including a generic size bound from a separate theorem, has the same confluent reserve, nor provide a useful grid size.

No use of unknown common position, movable spatial atoms, arbitrary continuous spectral probabilities, unknown operator, changing aperture/ρ, broad diffuse competitor, TV inverse, finite incident count, noisy or hardware theory is intended. This proof concerns solely fixed deterministic actual axial square means and finite spectral probabilities, and distinguishes actual line analyticity from the distributional Fourier argument near DC. Constants and grid may be poorly conditioned, not evaluated. Independent mathematical and physical reviews PASS; no execution.
