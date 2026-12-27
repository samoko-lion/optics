# Actual central quadratic jet graph: exact weighted lowering, nonclosable leading-spectral leakage and the omitted-interval dilation relation

**Archive v131 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**New rigorous approximation-method obstruction, not a characterization of the full mixed-norm closure or a fixed-R ambiguity.** For the genuine closed-span central Taylor rows of the actual hard-annular optical field, the first radial leakage coefficient is a concrete weighted backward shift on odd spectral polynomials. Its exact representation as a dilation sum plus an integral Euler resolvent yields an explicit nonclosability example in the leading spectral \(L^1(q)\) norm, even after allowing color-independent first-leakage constants. Thus uniformly excellent leading spectral polynomial approximation on the actual disjoint bands does not itself control the first radial leakage. A related exact Bessel/dilation functional relation holds for the finite polynomial graph, but its one-step dilation probes spectral points outside the admitted selected bands. Neither this relation nor the nonclosability example determines the full mixed \(L^1(q;C(K_R))\) graph closure or selected group row membership. No artificial source alias, finite-row optimization, computation or noisy inference.

## 1. Exact actual jet family and first-leakage operator

Use the same known exceptional hard annulus \(\rho=\sqrt2-1,\ c=1/\rho\), selected spectral bands \(U=[1,c]\cup[c^2,c^3]\), \(S=c^3\), \(\nu=q(s)ds\) with fixed known positive continuous q. Source disk \(K_R\) at fixed \(R>0\), normalized calibrated s and spatial coordinates as in prior theory; actual registered square and complete raw field on open pose patch. In the independently reviewed actual mixed-norm dual construction, \(\mathcal V\) is the closed span of actual raw pose kernels plus all color-only tests in \(L^1(\nu;C(K_R))\). The previous true central full OTF jet derivation gives actual closed-span raw quadratic rows (spin coordinate or trace):
\[
W_{a,N}(s,x)=\psi_a(x)\sum_{j=0}^{N}
\frac{b_{N-j}}{b_N}\,k_{a,j}\,s^{2(N-j)+1}|x|^{2j},\qquad N\ge0,\quad k_{a,0}=1.
\tag{1}
\]
Here \(\psi_c=x_1^2-x_2^2,\ \psi_s=2x_1x_2,\ \psi_0=|x|^2\); spin \(k_{2,j}=(-1)^j 2^{1-2j}/[j!(j+2)!]\), trace \(k_{0,j}=(-1)^j/[4^j((j+1)!)^2]\). In particular first leakage \(k_{2,1}=-1/12,\ k_{0,1}=-1/16\) nonzero. Unweighted \(\psi_a(x)|x|^{2j}\) also belong to the span. The actual OTF central odd coefficients, up to the common constant normalization that cancels in ratios, are
\[
p_n=-\frac4\pi\frac{(-1)^n\binom{1/2}{n}}{2n+1},\qquad b_n=p_n(1+\rho^{1-2n})\ne0.
\tag{2}
\]
No arbitrary independent branch polynomials are introduced; (1) is exactly previous true shared-source physical coefficient bank. References: dual criterion and \(\texttt{optics\_hard\_annulus\_actual\_mixed\_L1\_fixed\_radius\_raw\_quadratic\_target\_dual\_constructive\_central\_jet\_polynomial\_distance\_upper\_20261224.md}\).

For an odd spectral polynomial \(L(s)=\sum_{N\ge0}\beta_N s^{2N+1}\) (finite), define the weighted lowering operator on these polynomials by
\[
\mathscr B(s)=0,\qquad \mathscr B(s^{2N+1})=\frac{b_{N-1}}{b_N}s^{2N-1}\quad(N\ge1).
\tag{3}
\]
A finite polynomial is determined by its restriction to U, so this is well-defined as operator on its restriction, despite subsequently using polynomial evaluations outside U. Odd polynomials are dense in \(C(U)\), hence \(L^1(\nu)\), as follows by positive s and polynomial approximation of \(f(\sqrt y)/\sqrt y\) on the disjoint compact \(y=s^2\) intervals. Put \(v=|x|^2\). Telescoping the b ratios, the exact coupled spectral/radial factor in the actual linear combination of (1) with coefficients \(\beta_N\) is
\[
\mathcal L_a(s,v)=\sum_{j\ge0}k_{a,j}\,v^j(\mathscr B^j L)(s)
\tag{4}
\]
(finite for each polynomial). In particular the first coefficient in v is \(k_{a,1}\mathscr B L\). Color-independent radial polynomial additions add constants in s to each coefficient of \(v^j\). We investigate whether leading approximation L on U controls even \(\mathscr B L\). This is a question about the actual coefficient bank, not about arbitrary source functions or membership of a final optical target.

## 2. Exact dilation-plus-integral form of the lowering coefficient

Write \(y=s^2\) (unscaled positive reciprocal-cutoff square on \([0,S^2]\) as algebraic polynomial variable); zero and the intervals omitted from U are used only to represent approximating polynomials, not actual added colors. Express \(L(s)=sP(y)\), and \(h(y)=[P(y)-P(0)]/y\) a polynomial. Then coefficient of \(y^n\) in h is \(\beta_{n+1}\), and
\[
(\mathscr B L)(s)=s\sum_{n\ge0}(b_n/b_{n+1})\,\beta_{n+1}y^n.
\tag{5}
\]
For every integer \(n\ge0\), the binomial recurrence gives exactly
\[
\frac{p_n}{p_{n+1}}=\frac{(n+1)(2n+3)}{(n-1/2)(2n+1)}
=1+\frac{3}{n-1/2}-\frac{1}{2(n+1/2)} .
\tag{6}
\]
The case n=0 correctly gives -6 (the sign switch between p0 and p1), no exceptional integer pole. The actual two-circle factor ratio is
\[
\frac{1+\rho^{1-2n}}{1+\rho^{-1-2n}}
=\rho^2\frac{1+\rho^{2n-1}}{1+\rho^{2n+1}}
=\rho^2\left[1+(\rho^{-1}-\rho)\sum_{\ell=0}^{\infty}(-\rho)^\ell\rho^{2n(\ell+1)}\right].
\tag{7}
\]
This is an absolutely convergent geometric expansion for n≥0. Thus define a bounded dilation operator on functions on the full mathematical polynomial interval \([0,S^2]\):
\[
(\mathscr Q h)(y)=h(y)+(\rho^{-1}-\rho)
             \sum_{\ell=0}^\infty(-\rho)^\ell h(\rho^{2(\ell+1)} y).
\tag{8}
\]
For a power \(y^n\), its multiplier equals the bracket in (7). On \(C^1([0,S^2])\) both value and first derivative series converge uniformly absolutely by the geometric weights and derivative factor \(\rho^{2(\ell+1)}\); \(\mathscr Q\) is bounded \(C^1\to C^1\) and preserves the subspace h(0)=0.

Likewise the spectral rational multiplier (6) has an integral expression on polynomials (and bounded extension \(C^1\to C\) with the appropriate subtraction):
\[
(\mathscr R h)(y)
=h(y)+3\left[\int_0^1 t^{-3/2}(h(ty)-h(0))\,dt-2h(0)\right]
   -\frac12\int_0^1 t^{-1/2}h(ty)\,dt .
\tag{9}
\]
For n≥1 this multiplies \(y^n\) by (6), because the integrals are \(1/(n-1/2)\) and \(1/(n+1/2)\); for n=0 the subtraction gives -2 and the second integral 2, making coefficient -6. The integrals converge uniformly for C¹ h since \(|h(ty)-h(0)|\le S^2 t\|h'\|_\infty\). In the zero-at-zero subspace that will suffice below,
\[
(\mathscr R h)(y)=h(y)+\int_0^1(3t^{-3/2}-\tfrac12t^{-1/2})h(ty)\,dt .
\tag{10}
\]
This is bounded from that \(C^1\) subspace to \(C([0,S^2])\). Both formulas are exact representation of the diagonal recurrence, not asymptotic p_N estimates. Combining (5)–(9),
\[
\boxed{(\mathscr B L)(s)=s\,\rho^2(\mathscr R\mathscr Q h)(s^2),
\qquad h(y)=(P(y)-P(0))/y.}
\tag{11}
\]
In particular, the first radial leakage from a spectral approximation uses evaluations of its determining polynomial on omitted spectral ranges, even before considering higher radial powers.

## 3. Explicit nonclosability in the leading spectral norm, including modulo color-independent leakage

**Claim.** The operator on polynomial restrictions (3), regarded as an operator from the ordinary leading spectral \(L^1(U,\nu)\) norm into that space, is not closable. This remains true if its output is considered modulo constants in s (which can be adjusted by unweighted radial polynomial rows in (4)). There is even a sequence \(L_n\) with uniform convergence to zero on U whose lowered polynomials converge uniformly to a nonconstant function on U. This is a genuine norm-topology obstruction, not a numerical ill-conditioning assertion.

Choose any fixed real numbers \(\rho^2<\alpha<\omega<1\), and a nonnegative nonzero smooth real function \(h_*\) compactly supported inside \((\alpha,\omega)\) in the algebraic interval \([0,S^2]\). It is identically zero near 0 and on all actual selected y intervals (which lie in \([1,S^2]\)). Obtain polynomials \(h_n\) with \(h_n(0)=0\), converging to \(h_*\) in \(C^1([0,S^2])\): uniformly approximate the continuous derivative \(h_*'\) by real polynomials and integrate from0, using the actual h_*(0)=0 to get the stated uniform value and derivative convergence. Put \(P_n(y)=y h_n(y)\), so \(P_n(0)=0\) and the h polynomial in (5),(11) is exactly \(h_n\). Set
\[
 L_n(s)=sP_n(s^2)=s^3h_n(s^2).
\tag{12}
\]
These are real odd polynomials, hence actual finite leading coefficient choices of the bank. On the selected U, \(s^2\ge1\) so \(h_*(s^2)=0\) and \(L_n\to0\) uniformly. By boundedness of \(\mathscr Q:C^1\to C^1\) and \(\mathscr R:C^1_0\to C\), the exact formula (11) gives
\[
\mathscr B L_n(s)\ \longrightarrow\
D_*(s):=\rho^2s(\mathscr R\mathscr Q h_*)(s^2)
\quad\text{uniformly on }U .
\tag{13}
\]

To show the limit is not merely a constant removable by the unweighted radial rows, choose small δ>0 with \(1+\delta<c^2\) and \(\rho^2(1+\delta)<\alpha\). For \(y\in[1,1+\delta]\), and every \(0\le t\le1\), all additional dilation arguments in (8) at ty satisfy \(\rho^{2(\ell+1)}ty\le\rho^2y<\alpha\), outside support of \(h_*\). Thus \((\mathscr Q h_*)(ty)=h_*(ty)\), and at y itself value zero. Using (10), \(h_*\) supported below1, change variable \(z=ty\):
\[
(\mathscr R\mathscr Q h_*)(y)
=3y^{1/2}\int_\alpha^\omega z^{-3/2}h_*(z)\,dz
-\frac12 y^{-1/2}\int_\alpha^\omega z^{-1/2}h_*(z)\,dz .
\]
Writing \(A_*=\int z^{-3/2}h_*>0\), \(B_*=\int z^{-1/2}h_*>0\), this gives explicitly
\[
D_*(s)=\rho^2\left(3A_*s^2-\tfrac12 B_*\right)
 \quad\text{for }1\le s\le\sqrt{1+\delta}.
\tag{14}
\]
The interval lies within B1 and has positive measure for the actual positive continuous q; \(A_*>0\) makes the limit strictly increasing there. Thus \(D_*\) is nonzero and nonconstant modulo \(\nu\)-a.e. constants. In particular (12),(13) yield \(L_n\to0\) in \(L^1(\nu)\), \(\mathscr B L_n\to D_*\ne0\) in \(L^1(\nu)\). If closable, the closure of this graph would have to be single-valued at zero, contradiction. In the quotient by constants the same two convergences give zero input and a nonzero output class by (14). This proves the claim. One may equivalently use the sup norm on the actual disconnected spectral set U.

**Optical meaning and precise scope.** For the actual spin/trace polynomial bank (4), the leading spectral coefficient can be made uniformly tiny on all admitted selected colors while its first radial leakage converges to a nonzero, nonconstant color function. Because \(k_{a,1}\ne0\), color-independent radial additions cannot cancel that limiting coefficient everywhere. This explicitly rules out controlling the first leakage from *leading spectral approximation norm alone*, even if one is free to remove constants in that leakage coefficient. It strengthens the earlier observation that a coarse coefficient triangle bound grows with degree. The sequence uses actual finite polynomial span rows; its algebraic extension outside U is not a new physical spectrum or source perturbation.

It does **not** assert that the complete mixed-norm functions \(\psi_a\mathcal L_a[L_n](s,v)\) converge (their higher \(\mathscr B^j L_n\) are uncontrolled), or that the full graph in \(\mathcal B=L^1(q;C(K_R))\) is nonclosable. Taylor coefficient extraction in v is not a bounded map on arbitrary continuous spatial functions in that norm. The example proves only nonclosability of the leading-spectral-to-first-leakage operator, including modulo constants. It does not establish positive distance of the target, failure of every controlled infinite sequence, or an actual source null. A successful full-graph approximation might use such extra degrees of freedom to cancel leakage, but would have to control *all* radial contributions on the fixed positive compact spatial disk simultaneously. No such convergence follows from (13).

## 4. Exact functional-differential relation on the polynomial extension, not a closed equation on observed U

For the spin modes the finite graph also obeys a simple algebraic functional-differential equation, showing a second aspect of the missing closed-range structure. Let \(E_s=s\partial_s\) be the Euler operator, \(\mathcal T f(s)=f(s/\rho)\) the one-step spectral dilation, and \(\mathcal D_v=v\partial_v^2+3\partial_v\) the Bessel radial operator for the spin-2 factor. For any odd polynomial L the exact lowering recurrence is equivalent to
\[
E_s(E_s-2)(I+\mathcal T)\,\mathscr BL
=s^{-2}E_s(E_s-1)(I+\rho^4\mathcal T)L .
\tag{15}
\]
To verify on \(s^{2N+1}\) (N≥1), the left coefficient is
\((2N-1)(2N-3)(1+\rho^{1-2N})\,b_{N-1}/b_N\)
at power \(s^{2N-1}\). The right coefficient is
\((2N+1)(2N)(1+\rho^{3-2N})\).
These coincide directly from (6),(7) or (2); N=0 gives zero on both sides. Thus (15) is an exact identity of finite polynomials after the indicated division, which is legitimate for s>0 (the N=0 zero causes no negative-power term).

For spin \(k_{2,j}\) satisfies \(j(j+2)k_{2,j}=-k_{2,j-1}/4\) for j≥1. Differentiating the finite series (4) therefore gives
\(4\mathcal D_v\mathcal L_2=-\mathscr B\mathcal L_2\)
(coefficientwise in v; top B iteration zero). Applying (15) coefficientwise gives
\[
\boxed{
4E_s(E_s-2)(I+\mathcal T)\mathcal D_v\mathcal L_2
+s^{-2}E_s(E_s-1)(I+\rho^4\mathcal T)\mathcal L_2=0 .
}
\tag{16}
\]
Unweighted radial polynomial additions to \(\mathcal L_2\), independent of s, also satisfy (16), since E_s factors kill them. Thus (16) holds on the real positive-s polynomial extensions for the spin spectral/radial graph family including the free unweighted layers. It follows from the actual clear coefficients, not a separate assumed differential equation for the physical unknown source. It is not claimed elliptic or equivalent to the entire kernel span.

Crucially \(\mathcal T\) samples \(s/\rho=cs\). The interior of B1 maps into the omitted actual interval \((c,c^2)\), and the interior of B2 maps into \((c^3,c^4)\), outside the known spectral bracket. No actual selected-band interior point has its one-step dilated value in U. Hence (16) is not a closed functional equation on \(\mathcal B\) with only the observed spectral support; convergence in its mixed norm does not constrain these omitted values. For example the leading obstruction above already shows one cannot recover lowered coefficients merely from values on U. Although \(\mathcal T^2\) maps B1 to B2, eliminating intervening dilation terms while preserving all radial operator compatibility is an additional unproved issue. Any local differential consequence alone on each disconnected band would also have to account for the target leading constant on that band; such constants are locally solutions of the zero-derivative parts and are not ruled out merely by global polynomial uniqueness. No elliptic Runge approximation/density or graph characterization follows without a separate theorem.

## 5. Remaining exact closure problem

The previous finite row distance bounds use exact joint spectral/spatial residuals and remain valid. This note proves a stronger method obstruction: even first radial coefficient has no closed graph in the leading spectral L¹/sup norm, including modulo available unweighted first radial constants; and the exact polynomial functional relation involves an omitted one-step dilation, not a closed local operator constraint on the observed bands. These facts explain why polynomial spectral approximation alone, or invoking a formal differential relation and ordinary uniform convergence on U, cannot decide the actual fixed-R target membership.

What remains is a genuinely **simultaneous** approximation or obstruction in the actual mixed norm on U×\(K_R\): control the full \(v\)-dependent \(\psi_a\mathcal L_a\) (possibly using other true optical kernel rows as well as color/independent radial layers), or prove its broader closed span excludes the true selected group test. The norm growth construction provides no physical covariance-changing pair and no positive distance. Conversely nonclosability of the truncated leading graph is not itself enough to assert that extra directions of the full graph closure are available. The original actual clear/cross same-source nullspace and fixed-R covariance problem remain unresolved.

Independent review requested for the exact ratio/series, Euler integral and \(C^1\)-approximation argument, nonconstant limit modulo unweighted layers, equation (16) signs/dilation, and the deliberate leading-versus-full-graph distinction. No numerical execution, search, arbitrary analytic source branch, or apparatus/noisy claims.
