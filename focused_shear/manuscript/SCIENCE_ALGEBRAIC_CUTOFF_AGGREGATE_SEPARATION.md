# Algebraic cutoff pair: exact threshold and quantitative aggregate-dual separation

**Reviewed scope:** Formal real spin-block model; weighted ℓ1 corresponds to real box/real test, Euclidean lower also valid for complex tests via real part. No actual source pair, approximate-dual exclusion, or minimax conclusion.

Take the fixed cutoff pair \(\kappa_1=1,\ \kappa_2=2^{1/4}\), so the squared-cutoff ratio is \(r=\sqrt2\). The formal spin-2 ordinary-moment block of radial degree \(m\) (total degree \(d=2m+2\)) has an exact aggregate-row threshold \(N=2d\) for this algebraic pair. A conjugate argument gives a quantitative lower on every approximate factorial-box dual of total test degree \(N<2d\). The lower is of order at least \(\exp[-O(m^2)]\), too small to rule out a Taylor-scale approximation. No physical minimax bound or approximate dual construction is claimed.

## A nonzero conjugate with controlled sign

Use \(I_s=\int_0^1u^{s+2}H_1(\sqrt u)\,du=\operatorname{Cat}_{s+3}/[4^{s+3}(s+3)]\). The ordinary dual equations are \(A(r)c=b\), with rows \((b,j)\), \(j=0,\ldots,m\) in each band, and moment columns \(\ell=0,\ldots,2m\):
\[
 A_{1,j,\ell}=I_{j+\ell},\qquad A_{2,j,\ell}=r^{j+\ell+3}I_{j+\ell},
 \qquad b_{b,j}=\mathbf1_{\{j=0\}}.
\]
These are exactly the weighted spin equations from radial integration; \(b\) is the summed evaluation at zero. Define \(\mathcal D_m(r)=\det[A(r),b]\in\mathbb Q[r]\).

Every Hankel minor needed below (consecutive nonnegative row powers, any increasing nonnegative column powers) is strictly positive. By expanding the two determinants and integrating, its value is the multiple integral of their product against the positive measure \(u^2H_1(\sqrt u)\,du\), divided by the permutation count. For ordered distinct positive nodes each generalized Vandermonde is positive: it is nonzero by the sign-change bound for a polynomial with the given number of nonzero monomials; the sign is fixed by taking the nodes as decreasing powers of a small positive parameter, where the identity permutation uniquely dominates by rearrangement. The empty minor equals one.

Now evaluate at any negative real \(r\), as a **formal conjugate**, not as a negative optical cutoff. Expand along \(b\), and then separate the band-2 subset \(S\) of moment columns. The Laplace sign factor \((-1)^{\sum S}\) cancels the sign of \(r^{\sum S}\) in that band. Write \(R=\sum_{i=m}^{2m}i\) and \(J=\sum_{j=0}^m(j+3)\). If \(b\) is used in the first row of band 1, the remaining band-2 row indices are \(m,\ldots,2m\) and the total parity is \(1+R+J\). If \(b\) is used in the first row of band 2, its cofactor contributes parity \(m\), the remaining band-2 row sum is \(R-m\), and the band-2 exponent sum is \(J-3\); the total parity \(m+(R-m)+(J-3)\) is the same. Thus all nonzero Laplace contributions have one sign, and \(\mathcal D_m(-r_0)\ne0\) for every \(r_0>0\). For \(r_0=\sqrt2\), algebraic conjugation gives \(\mathcal D_m(r_0)\ne0\). The moment columns of radial degree at most \(2m\) cannot represent \(b\).

With radial degree \(2m+1\), use the unaugmented square matrix. The same negative-ratio sign argument now has just one band-row pattern, so its determinant is also nonzero at \(-\sqrt2\) and hence at \(+\sqrt2\). This proves the exact formal threshold \(2(2m+1)+2=2d\), since a total-degree-\(N\) spin test permits radial degree at most \(\lfloor(N-2)/2\rfloor\). It excludes exact aggregate reconstruction at \(d+o(d)\) for this explicit pair; it is not an exact equal-law construction in the physical problem. The same conjugate argument applies to any positive algebraic ratio with a negative real conjugate.

## Explicit finite separation, including factorial coordinate weights

For the augmented matrix set \(t=2m+1\) and
\[
 D_m=4^{3m+3}\operatorname{lcm}(1,\ldots,3m+3),\qquad
 L_m=\sqrt{2m+2}\,r^{3m+3}.
\]
The former clears every moment column, so \(P_m(r)=D_m^t\mathcal D_m(r)\) is an integer-coefficient polynomial. At \(r=\sqrt2\), \(P_m(r)P_m(-r)\) is a nonzero integer. At either sign, each unscaled moment column has Euclidean norm at most \(L_m\) since \(I_s\le1\), while \(b\) has norm \(\sqrt2\). Hadamard on the conjugate gives \(|P_m(-r)|\le\sqrt2(D_m L_m)^t\). For every real or complex \(c\), column subtraction and Hadamard give \(|\mathcal D_m(r)|\le L_m^t\|b-Ac\|_2\). Combining yields the explicit lower
\[
 \|b-Ac\|_2\ \ge\ \frac{1}{\sqrt2(D_m L_m)^{2t}} .
\]
There is no numerical determinant evaluation here. To see the scale, \(\operatorname{lcm}(1,\ldots,2a)\) divides \(\operatorname{lcm}(1,\ldots,a)\binom{2a}{a}\): each new prime power in \((a,2a]\) needs one additional prime factor and its floor term occurs in the binomial valuation. Iterating on powers of two gives \(\log\operatorname{lcm}(1,\ldots,a)=O(a)\). Thus \(\log(D_m L_m)=O(m)\).

For a formal coefficient box \(|p_{b,j}|\le\omega_j=A_0^{2j+2}/(2j+2)!\) with fixed \(A_0>0\), the maximum absolute row residual is \(\sum_{b,j}\omega_j|(b-Ac)_{b,j}|\). It is at least \(\min_j\omega_j/[\sqrt2(D_m L_m)^{4m+2}]\), an explicit \(\exp[-O(m^2)]\) lower. For tests of radial degree \(M\) near \(m\), apply this estimate to only the first \(j\le\lceil M/2\rceil\) rows and pad the testing polynomial; it still gives only this quadratic-exponential scale. The physical compact-source coefficient bounds are factorial, but their joint realizability is more restrictive than this independent box. Even for the box the derived lower is **smaller** than \(\exp[-c m\log m]\), and does not exclude an approximate aggregate dual at that Taylor scale. No sharper singular-value or determinant asymptotic is inferred.

## Exact compact-source alternative to a formal box

For a directly physical criterion, use unshifted band measures \(\nu_b\) on a fixed compact set \(K_b\), with their known shifts accounted for in the kernels. An ordinary test \(Q\) induces real source functions
\[
 G_{Q,b}(u)=\operatorname{Re}\int_{|k|\le\kappa_b}
 H_b(|k|)W(k)Q(k)e^{-ik\cdot(u+d_b)}\,dk .
\]
For a chosen linear raw moment row \(\psi_b\) (e.g. the spin quadratic before centralization), the dual residual is exactly \(\sum_b\int(\psi_b-G_{Q,b})\,d(\nu_b-\nu'_b)\). Over all normalized nonnegative joint laws on the union of the compact band supports, its worst absolute value is the oscillation of \(\psi_b-G_{Q,b}\) across \((b,u)\). If the band masses \(w_b\) are fixed, it is the sum of within-band oscillations weighted by \(w_b\). This is attained as a supremum by concentrating each allowed mass on extrema in the relaxed class. For the actual narrower shape class use the difference of the supremum and infimum of the same residual functional over that class; the relaxed oscillation is an upper, not a demonstrated lower. Centroid rows for centralization must be controlled as well unless they are already common.

This gives the aggregate-only certificate target: bound that physical residual oscillation while controlling the ordinary polynomial test's sup norm and degree. The fixed-patch moment comparison then charges the ordinary observational derivative budget; a compact-source Taylor replacement, if made, costs the separate factorial tail times the ordinary test sup, not the derivative factorial. Neither the exact obstruction nor the arithmetic separation settles this physical optimization or its asymptotic conditioning. No optics run, search, data, or repository work.
