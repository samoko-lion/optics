**Stage v132 verification: independent mathematical and physical-scope static reviews PASS; see paired review documents. No execution or external validation.**

# Actual central Taylor bank: controlled complete polynomial graph limit with zero leading spectral restriction and nonconstant leakage

**New genuine full-graph convergence result, not target membership or a source alias.** The earlier first-leakage nonclosability example can be strengthened to simultaneous convergence of the **entire spatial polynomial bank** in the actual mixed \(L^1(q;C(K_R))\) norm for every fixed finite R. A fixed Gevrey-2 polynomial-extension test supported strictly below the admitted reciprocal-cutoff bracket admits Bernstein approximants whose derivative bounds control every weighted lowering iterate. The Bessel factorial coefficients then give uniformly summable graph series, including on compact complex radial variable sets. The resulting limit is an actual element of the closed optical test span, with identically zero leading spectral restriction on the selected bands yet nonzero jointly color/radial dependence, not removable by independent spatial radial/color-only rows. This establishes a precise additional closed-span direction and nonclosability of the **full graph from its leading spectral input norm**. It does not approximate the requested group indicator, prove fixed-R covariance identifiability/nonidentifiability, imply arbitrary extra directions, or yield a positive source counterpair. No computation, numerical optimization or runs.

## 1. Genuine central coefficient bank and lowering operator

Same fixed exceptional known hard annulus \(\rho=\sqrt2-1,\ c=1/\rho\), disjoint selected bands \(U=[1,c]\cup[c^2,c^3]\), \(S=c^3\), fixed known positive continuous q and compact spatial disk \(K_R\) of arbitrary fixed \(R>0\) in the dimensionless calibrated coordinates. Actual registered centered square/full union field on open patch, actual true raw observations and color-only mass test functions. Use the reviewed dual span
\(\mathcal V\subset \mathcal B=L^1(U,q\,ds;C(K_R;\mathbb R))\), closure of actual capture rows and color-only rows. Prior exact actual central OTF Fourier/Taylor proof supplies for trace \(\psi_0=|x|^2\) and spin \(\psi_c=x_1^2-x_2^2,\psi_s=2x_1x_2\) the true test rows
\[
W_{a,N}(s,x)=\psi_a(x)\sum_{j=0}^N
 \frac{b_{N-j}}{b_N}k_{a,j}s^{2(N-j)+1}|x|^{2j}\in\mathcal V,
\tag{1}
\]
where known actual clear central coefficients
\[
p_n=-\frac4\pi\frac{(-1)^n\binom{1/2}{n}}{2n+1},\quad
b_n=p_n(1+\rho^{1-2n})\ne0,\quad
k_{2,j}=(-1)^j\frac{2^{1-2j}}{j!(j+2)!},\quad
k_{0,j}=(-1)^j\frac{1}{4^j((j+1)!)^2}.
\]
Here use k2 for either spin coordinate and k0 for trace; \(k_{a,0}=1\), \(k_{2,1}=-1/12,\ k_{0,1}=-1/16\). Independent raw radial polynomial layers \(\psi_a |x|^{2j}\) also belong to \(\mathcal V\). No extra optical observation is introduced.

For an odd polynomial \(L(s)=sP(s^2)\), put \(y=s^2,\ v=|x|^2,\ Y=S^2\). Define weighted lowering \(\mathscr B(s)=0\), \(\mathscr B(s^{2N+1})=(b_{N-1}/b_N)s^{2N-1}\) for N≥1. Telescoping the b ratios in (1) gives the full finite graph
\[
\mathcal L_a[L](s,v)=\sum_{j\ge0}k_{a,j} v^j\mathscr B^j L(s)
\tag{2}
\]
(finite for polynomial L), with **actual test** \(\psi_a(x)\mathcal L_a[L](s,|x|^2)\in\mathcal V\). The preceding independently reviewed first-leakage graph proof identified exact lowering nonclosability in leading spectral \(L^1(q)\) / sup norm. The earlier argument only controlled \(j=0,1\); it did not assert convergence of the full graph. Here we add uniform tail controls in j to settle that conditional convergence question constructively.

## 2. Uniform iterate control by ordinary Taylor shifts and Euler/dilation multipliers

Let \(P(y)=\sum_{n\ge0}p'_n y^n\) be any finite polynomial in positive squared spectral coordinate y (the \(p'_n\) here are arbitrary polynomial coefficients, not known OTF Taylor coefficients \(p_n\)). Define ordinary Taylor backward shift
\[
h_j(y)=\mathscr S^j P(y)=\sum_{n\ge0}p'_{n+j}y^n
=\frac{P(y)-\sum_{\ell=0}^{j-1}P^{(\ell)}(0)y^\ell/\ell!}{y^j}
\quad(j\ge1)
\tag{3}
\]
with continuous value at zero and \(h_0=P\). Define a diagonal operator on polynomials in y:
\[
\mathscr M_j(y^n)=(b_n/b_{n+j})y^n.
\]
Then exactly by (3) and repeated weighted lowering,
\[
\mathscr B^j(sP(s^2))=s\,(\mathscr M_j h_j)(s^2).
\tag{4}
\]
No estimate involving actual physical frequencies above bandwidth is used; y is a mathematical polynomial extension on \([0,Y]\) for constructing finite rows.

We need a bound on \(\mathscr M_j\) in function norm, not just coefficient norm. For n,k≥0 use the exact binomial recurrence and inner-factor ratio from prior graph proof:
\[
\frac{b_{n+k}}{b_{n+k+1}}
=\rho^2\left(1+\frac{3}{n+k-1/2}
        -\frac{1}{2(n+k+1/2)}\right)
 \frac{1+\rho^{2(n+k)-1}}{1+\rho^{2(n+k)+1}} .
\tag{5}
\]
No integer pole; k=n=0 gives the correct negative sign of \(p_0/p_1\). Write the second factor as
\(1+(\rho^{-1}-\rho)\rho^{2k}\sum_{\ell\ge0}(-\rho^{2k+1})^\ell \rho^{2n(\ell+1)}\),
uniform geometric expansion for n,k≥0. Thus let
\[
(\mathscr Q_k h)(y)=h(y)+(\rho^{-1}-\rho)\rho^{2k}
 \sum_{\ell\ge0}(-\rho^{2k+1})^\ell h(\rho^{2(\ell+1)}y).
\tag{6}
\]
On \(C^1([0,Y])\), use the maximum of value and derivative sup norms. Dilation by \(\rho^{2(\ell+1)}\le1\) does not increase either part. The series converges in \(C^1\) and
\[
\|\mathscr Q_k\|_{C^1\to C^1}\le
1+\frac{(\rho^{-1}-\rho)\rho^{2k}}{1-\rho^{2k+1}}
\le C_Q<\infty
\]
with \(C_Q=1+(\rho^{-1}-\rho)/(1-\rho)\), uniform k. On polynomials \(\mathscr Q_k\) multiplies \(y^n\) by exactly the last factor of (5).

For \(\alpha>0\) put \(I_\alpha h(y)=\int_0^1 t^{\alpha-1}h(ty)\,dt\). This multiplies \(y^n\) by \(1/(n+\alpha)\) and has \(C^1\to C^1\) norm≤\(1/\alpha\) (derivative factor t). For k≥1 the first rational factor of (5) is realized by
\[
\mathscr R_k=I+3 I_{k-1/2}-\tfrac12 I_{k+1/2},\qquad
\|\mathscr R_k\|_{C^1\to C^1}\le
1+\frac{3}{k-1/2}+\frac{1}{2(k+1/2)}<8 .
\tag{7}
\]
Here I is identity. For k=0 the correct singular-denominator version, retaining the constant coefficient, is
\[
(\mathscr R_0 h)(y)=h(y)+3\left[\int_0^1t^{-3/2}(h(ty)-h(0))dt-2h(0)\right]
-\frac12\int_0^1t^{-1/2}h(ty)dt .
\tag{8}
\]
This matches \(1+3/(n-1/2)-1/[2(n+1/2)]\) also at n=0; and \(\|\mathscr R_0\|_{C^1\to C}\le8+6Y\) by \(|h(ty)-h(0)|\le Y t\|h'\|_\infty\). We do not claim its output is uniformly controlled in C¹.

On polynomials all the operators are diagonal in powers y^n, hence commute there. Since \(\mathscr M_j\) multiplies by the product of (5) for k=0,...,j−1, a bounded extension **from C¹ to C** is obtained by placing \(\mathscr R_0\) last:
\[
\mathscr M_j h=
\rho^{2j}\mathscr R_0\mathscr Q_0
     (\mathscr R_1\mathscr Q_1)\cdots
     (\mathscr R_{j-1}\mathscr Q_{j-1})h\qquad(j\ge1).
\]
The composition acts right to left; all except the last \(\mathscr R_0\) are uniformly C¹-bounded, so there are fixed finite constants \(C_0,C_1>0\), depending only on \(\rho,Y\), with
\[
\|\mathscr M_j h\|_{\infty,[0,Y]}
 \le C_0 C_1^j\|h\|_{C^1([0,Y])}.
\tag{9}
\]
One may bound \(\rho^{2j}\le1\) and choose \(C_1=8C_Q\), \(C_0=8+6Y\); no optimization needed. Crucial: only **one** singular Euler factor \(\mathscr R_0\) occurs regardless of j. This provides actual norm control of the full iterates, not a product of uncontrolled coefficient norms.

For ordinary backward Taylor shifts, Taylor integral remainder gives for j≥1
\[
h_j(y)=\frac1{(j-1)!}\int_0^1(1-t)^{j-1}P^{(j)}(ty)\,dt.
\tag{10}
\]
For \(P\in C^{j+1}\) (polynomial or smooth extended function) this is C¹ through zero and
\[
\|h_j\|_\infty\le\|P^{(j)}\|_\infty/j!,\qquad
\|h_j'\|_\infty\le\|P^{(j+1)}\|_\infty/(j+1)!,
\tag{11}
\]
using \(\int_0^1t(1-t)^{j-1}dt=1/[j(j+1)]\). Therefore if a sequence of polynomials obeys uniform Gevrey-2 bounds
\[
\|P_N^{(j)}\|_\infty\le C A^j(j!)^2
\quad\text{for every }j,N\quad(A\ge1),
\tag{12}
\]
then (4),(9),(11) yield
\[
\|\mathscr B^j(sP_N(s^2))\|_{\infty,0\le s\le S}
 \le C_2 A_2^j (j+1)! \quad(j\ge1)
\tag{13}
\]
for fixed constants independent of N,j. This also covers j above polynomial degree (output zero). Moreover for each fixed j, if \(P_N\to P_*\) in \(C^{j+1}\), the ordinary h_{j,N} converges in C¹ by (10),(11), and \(\mathscr M_j h_{j,N}\) converges uniformly to the bounded extension in (9) applied to \(h_{j,*}\). Thus for j fixed the limiting weighted coefficient is well defined without requiring P_* analytic or extending it by an invalid power series outside its support.

## 3. A single fixed Gevrey-2 extension test and true Bernstein control

Take fixed \(\rho^2<\alpha<\omega<1\), in the **omitted mathematical y interval below actual admitted \(s^2\ge1\)**. Explicit nonnegative nonzero bump:
\[
h_*(y)=
\begin{cases}
\exp[-1/(y-\alpha)-1/(\omega-y)],&\alpha<y<\omega,\\
0,&\text{otherwise}.
\end{cases}
\tag{14}
\]
Let \(P_*(y)=y h_*(y)\) on [0,Y]. It is Gevrey-2 with fixed constants, as verified directly. For interior y let \(d=\min(y-\alpha,\omega-y)>0\); on complex disk \(|z-y|\le d/2\), each distance to endpoint has positive real part at least half its real value and modulus at most 3/2 of that value. Thus \(\Re(1/(z-\alpha))\ge 2/[9(y-\alpha)]\) and similarly for \(1/(\omega-z)\). The analytic interior expression obeys \(|h_*(z)|\le e^{-2/(9d)}\) on the disk. Cauchy derivative estimate
\[
|h_*^{(n)}(y)|\le n! (2/d)^n e^{-2/(9d)}
\le 9^n(n!)^2
\tag{15}
\]
for n≥1, since the supremum of \(d^{-n}e^{-2/(9d)}\) over d>0 is \((9n/(2e))^n\) and \(n!\ge(n/e)^n\). For each fixed n the first bound tends to zero at either endpoint, verifying smooth flat zero extension. n=0 bounded by1. Multiplying by y gives \(\|P_*^{(n)}\|_\infty\le C A^n(n!)^2\) on the full interval with constants depending only on Y (product rule \(P_*^{(n)}=y h_*^{(n)}+n h_*^{(n-1)}\), n≥1). No external Gevrey result or numerical fitting needed.

Now use the concrete Bernstein approximating polynomials on [0,Y]:
\[
P_N(y)=\sum_{k=0}^N P_*(Yk/N)\binom Nk (y/Y)^k(1-y/Y)^{N-k}\qquad(N\ge1).
\tag{16}
\]
They obey the exact derivative formula for integer \(0\le j\le N\),
\[
P_N^{(j)}(y)=\frac{(N)_j}{Y^j}\sum_{k=0}^{N-j}
 \Delta_{Y/N}^j P_*(Yk/N)\binom{N-j}{k}(y/Y)^k(1-y/Y)^{N-j-k},
\tag{17}
\]
with falling factorial \((N)_j\) and ordinary forward differences (iterate the elementary derivative of Bernstein basis). The j-fold difference is the integral of \(P_*^{(j)}\) over a j-dimensional increment cube of side Y/N, so its norm≤\((Y/N)^j\|P_*^{(j)}\|_\infty\). Binomial weights sum1; \((N)_j/N^j\le1\). For j>N derivative zero. Consequently
\[
\|P_N^{(j)}\|_\infty\le \|P_*^{(j)}\|_\infty\le C A^j(j!)^2
\tag{18}
\]
simultaneously all j,N as required in (12). For every fixed j, \(P_N^{(j)}\to P_*^{(j)}\) uniformly. Indeed the scaled forward difference in (17) differs uniformly from \(P_*^{(j)}(Yk/N)\) by its modulus of continuity at jY/N. The prefactor \((N)_j/N^j\to1\); binomial averaging of the continuous \(P_*^{(j)}(Yk/N)\) converges uniformly to its value at y (k has mean \((N-j)y/Y\), variance ≤N/4, so spatial expected sample location differs from y by ≤jY/N and variance ≤Y²/(4N)). Uniform continuity plus the elementary variance tail estimate gives uniform convergence. This also covers j=0. Thus \(P_N\to P_*\) in every fixed \(C^j\) topology, with simultaneous Gevrey bounds. \(P_N(0)=P_*(0)=0\). This is stronger and more suitable for complete-graph convergence than an arbitrary polynomial C¹ approximation.

The use of \(P_*\) on unadmitted mathematical y values in (16) is only a way to choose finite spectral polynomial test coefficients; no source color is changed or added to the actual optical law.

## 4. Uniform complete graph convergence at every fixed R

Set \(L_N(s)=sP_N(s^2)\). These are allowable odd polynomials, degree finite, and \(L_N\to0\) uniformly on U since \(P_*=0\) on actual selected \(s^2\ge1\). For each N, (2) gives an actual finite bank combination. For each fixed j, the coefficients \(\mathscr B^j L_N\) converge uniformly on the full polynomial interval \(0\le s\le S\) to
\[
d_0(s)=sP_*(s^2),\qquad d_j(s)=s(\mathscr M_j h_{j,*})(s^2)\quad(j\ge1)
\tag{19}
\]
by (4),(9)–(11), and fixed \(C^{j+1}\) convergence from §3; \(h_{j,*}\) is its Taylor remainder quotient (10). Importantly do not assume \(P_*\) equals its Taylor series; the integral/tail formula gives each coefficient as a norm-continuous limit. In addition (13),(18) give uniform j-bound \(\|\mathscr B^j L_N\|_\infty\le C_2 A_2^j(j+1)!\) and same for limits. The actual coefficients in (1) satisfy
\[
|k_{2,j}|\le \frac{2}{4^j(j!)^2},\qquad
|k_{0,j}|\le \frac{1}{4^j(j!)^2}.
\tag{20}
\]
Hence on any fixed compact (even complex) \(|v|\le V_0<\infty\),
\[
|k_{a,j}v^j\mathscr B^jL_N(s)|\le
  C_3 (A_2 V_0/4)^j\,\frac{j+1}{j!},
\tag{21}
\]
uniform s,N, summable in j. The majorant plus fixed-j convergence yields **full uniform graph convergence** on \([0,S]\times\{|v|\le V_0\}\):
\[
\mathcal L_a[L_N](s,v)
\longrightarrow \mathcal L_{a,*}(s,v):=\sum_{j=0}^\infty k_{a,j}v^j d_j(s).
\tag{22}
\]
The limit is continuous in real s on that interval and entire in v, as compact-uniform limit of polynomials or direct uniformly convergent series. It is not an arbitrary prescribed analytic branch. With \(V_0=R^2\), multiplication by the known bounded \(\psi_a(x)\) and substitution \(v=|x|^2\) give uniform convergence on actual compact U×K_R, hence convergence in actual mixed norm \(\mathcal B\). Every approximant is an element of the true \(\mathcal V\) via (1),(2); its closure contains the genuine limit row
\[
F_{a,*}(s,x)=\psi_a(x)\mathcal L_{a,*}(s,|x|^2)\in\mathcal V .
\tag{23}
\]
This controls every radial contribution at every fixed finite R simultaneously, not merely fixed finite jets or a small-R truncation. The same sequence works for all finite R with convergence on each compact radius; no convergence requirement at infinite spatial radius and no source physical radius variation needed for (23).

## 5. Genuine extra directions despite leading spectral restriction zero

The zeroth radial coefficient of the limit in (22) is \(d_0(s)=sP_*(s^2)\), identically zero on both actual selected bands. The first is nonzero and not color-independent. Since \(P_*(0)=0\) and \(P_*=y h_*\), \(h_{1,*}=h_*\). The previously established exact first-lowering formula is the case j=1 of (4),(6),(8):
\(d_1(s)=\rho^2s(\mathscr R_0\mathscr Q_0 h_*)(s^2)\).
Choose δ>0 fixed with \(1+\delta<c^2\), \(\rho^2(1+\delta)<\alpha\). For \(1\le y\le1+\delta,\ 0\le t\le1\) all nonidentity dilated arguments \(\rho^{2(\ell+1)}t y\) lie below α. Therefore \(\mathscr Q_0h_*(ty)=h_*(ty)\); \(h_*(0)=0\) and \(h_*(y)=0\). Substituting \(z=ty\) in (8),
\[
d_1(s)=\rho^2(3A_*s^2-\tfrac12B_*),
\qquad 1\le s\le\sqrt{1+\delta},\quad
A_*=\int_\alpha^\omega z^{-3/2}h_*(z)dz>0,\
B_*=\int_\alpha^\omega z^{-1/2}h_*(z)dz>0 .
\tag{24}
\]
Thus \(d_1\) is strictly nonconstant on a positive-\(\nu\)-measure subinterval of the first actual band. \(k_{a,1}\ne0\) so \(\partial_v\mathcal L_{a,*}(s,0)=k_{a,1}d_1(s)\) nonconstant there. The whole limit test (23) is nonzero in the actual mixed norm for every fixed R>0: its radial analytic function cannot vanish identically over any positive radius interval whenever that derivative nonzero, and there is a nonzero angular factor (or trace) at positive radius. It also cannot be made zero by independent spatial-only and color-only additions. Indeed \(F_{a,*}(s,0)=0\). The bounded operation \(F\mapsto F(s,x)-F(s,0)\) on \(\mathcal B\) annihilates color-only. If F were in the sum/closure of color-only plus independent-of-s spatial functions, the difference would be independent of s a.e., because spatial-only functions form a closed subspace under the mixed norm (norm is \(\nu(U)\) times spatial sup). But (24) shows s dependence of \(\mathcal L_{a,*}\) on every nonempty small radial interval: if two analytic radial functions agreed there, their derivatives at zero would agree. For either spin choose an angle with nonzero factor, trace automatic; continuity in s and positive q on subinterval excludes equality a.e. Thus (23) is a **genuinely joint spectral/spatial** closed-span addition, not an unweighted radial row or color offset in disguise.

We have proved the graph of \(L|_U \mapsto \psi_a\mathcal L_a[L](s,|x|^2)\) on odd polynomial leading inputs, with leading topology \(L^1(U,\nu)\) (even sup) and full output topology \(\mathcal B\), is nonclosable: \(L_N|_U\to0\) yet its full output converges to the nonzero row (23). The conclusion remains after quotienting the output by color-only and independent spatial-only rows. This is stronger than the earlier first-coefficient obstruction; all higher radial terms now included with genuine uniform tail control. It also exhibits such a direction actually **in** V, rather than a formal coefficient limit whose full function might diverge.

**Scope / remaining fixed-radius problem.** We have not produced a true selected group target row \(1_{B_i}(s)\psi_a(x)\) from these directions, nor proved ability to cancel an arbitrary prescribed radial leakage of another leading approximant. The test extension in an omitted mathematical spectral interval is not a real extra incident band, a physical profile comparison or an optical positive null. Nonclosability of this full graph **as a map from leading spectral input norm** does not make the already closed observation span V itself nonclosed, or imply every conceivable zero-leading function is in it. The construction supplies a family of joint test directions and an exact convergence mechanism; determining whether their span plus other actual kernel rows contains the selected quadratic group tests remains the substantive fixed-R membership problem. No membership/positive-distance theorem, physical alias, finite noisy interpolation, simulation or apparatus conclusion. Independent review requested for ratio/multiplier order, uniform Taylor-shift bounds, explicit Gevrey-2 bump/true Bernstein derivative control, complete summability, and nonconstant joint-row limit scope.
