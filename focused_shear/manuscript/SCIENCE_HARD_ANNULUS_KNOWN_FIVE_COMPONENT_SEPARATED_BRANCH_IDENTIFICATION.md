# Fixed five-component calibrated spectral mixture: a fifth exact row from the cross lip difference

**Archival status:** mathematical and physical scope independent PASS within the stated fixed model; no arbitrary rank, finite-dose upper extension, or instrument performance claim.

**New fixed-model analytical candidate, independent mathematical and physical review required.** This is a concrete rank-five sufficient example when both clear separation and a genuine all-partial cross collar exist. The five scalar rows are derived from one exact actual ordinary optical field using known analytic branch germs and boundary values, not acquired as additional channels. No arbitrary-rank classification, max-observable theorem, stable inverse, finite-dose or instrument claim. No computation.

## 1. Specific calibrated mixture

Fix a known normalized uniformly illuminated hard annulus \(D_1-D_\rho\), \(\rho=1/2\), known reciprocal cutoff \(s\in[L,U]=[1,4/3]\), incident density \(q=3\) normalized, unit efficiency and zero chromatic displacement. Write \(l=(1-\rho)/2=1/4,\ u=(1+\rho)/2=3/4\), actual normalized physical clear \(H_c\) and actual mixed overlap \(C\) (saturated below \(l\), partial between \(l,u\), zero above \(u\)). Actual single-annular field has OTF
\[
 H_\rho(rs)=\{H_c(rs)+\rho^2 H_c(rs/\rho)-2C(rs)\}/(1-\rho^2).
\]
Its ordinary true square HIT and true complement MISS law is known exactly on a nonempty open registered 2D patch. The clear supports are strictly separated since \(\rho U=2/3<L\). The cross partial collar is nonempty since \(l/L=1/4<u/U=9/16\). Each actual source law is a known mixture of five unknown compact unit nonnegative spatial components:
\[
 \mu_s=\sum_{j=0}^4 w_j(s)\mu_j,\quad
 w_j(s)=\tfrac18(s/U)^j,\ j=1,2,3,4,\qquad w_0=1-\sum_{j=1}^4w_j .
\tag{1}
\]
All fractions are known positive polynomials on the band, with \(w_0\ge1/2\), sum one and span \(P_4\). The unknown \(\mu_j\) are arbitrary probabilities supported in one fixed compact disk, need not be radial, have the same center, or be distinct. This is a known spectrum-fractions source restriction, not an unknown matrix factorization.

**Claim.** The exact one actual ordinary optical field identifies all five full spatial components of (1), hence every integrable incident target first/second moment and normalized selected covariance. Prove by an invertible five-row matrix on a common real interval slightly above the first **upper cross extinction** onset. No claim of identification by a finite DC moment list; the fifth row relies on exact branch continuation beyond that onset.

## 2. The separately determined analytic functions are consequences of actual laws

Equality on the open actual square patch extends to the global square mean by compact-frequency real analyticity, de-aperture on the dense complement of its known multiplier zeros then continuity. On a fixed real unit direction \(e\), write \(\Phi_j(t)=\int e^{-it e\cdot x}\mu_j(dx)\) (entire in signed t), and \(\phi_s(t)=\sum_j w_j(s)\Phi_j(t)\).

From the two actual central signed annular germs, the same accepted proof gives the entire row \(G_0(t)=\int q\phi_s(t)ds\) and the positive signed analytic clear-sum germ, by accounting for the known saturated cross term. Its upper/lower boundary arithmetic average yields the actual clear-sum field at all real \(t\); subtracting the actual total field yields the actual cross field \(Y_C(t)=\int q C(ts)\phi_s(t)ds\) for positive t. This is the actual hidden summed-clear recovery, not taking a real part when source factors may be complex. In the strict clear collar \(\rho/L<t<1/U\) the inner physically extinct, outer wholly active, so the exact optical clear-sum recovery determines the separate outer central signed germs from the real positive/negative collar by analytic uniqueness. Inner germs follow by subtraction and division by known \(\rho^2\). At every step the common signed \(t\) source factor is the same analytic function in both continuations, not assumed even or conjugate.

Consequently the separate known analytic outer and inner clear integrals
\[
 Y_o(t)=\int q h(ts)\phi_s(t)ds,\qquad
 Y_i(t)=\int q h(ts/\rho)\phi_s(t)ds
\]
are determined on connected upper and lower right quadrant domains, using the known clear holomorphic primitive \(h\) and its separate central germs. The positive \(h\) uses principal central root, each physical threshold at 1. These continued functions are uniquely determined from the **one** actual field; they are not additional direct measurements of a clear disk or transmission beyond its cutoff.

Similarly, in the all-partial cross collar \(l/L<t<u/U\), the known actual cross field is an integral of one common analytic physical partial primitive \(C\). It determines a holomorphic germ there. Continue it on the two right quadrants using the two roots of the cross derivative
\[
 C'(y)=-\frac4{\pi y}\sqrt{u^2-y^2}\sqrt{y^2-l^2}
\]
chosen real positive when \(l<y<u\). Call the two determined integrated analytic functions \(Y_{C,+},Y_{C,-}\). The domains avoid all branchpoints in their interiors for every positive \(s\), and the entire component factors and compact spectral band justify holomorphic integration and bounded continuous boundary limits on compact positive-real intervals away from zero. This actual all-partial collar is essential to identify the two analytic cross germs; we do not assume one for arbitrary geometry.

## 3. Five exact known rows on the same positive real interval

Set \(t_0=u/U=9/16\). At \(t=t_0\) every outer clear term is active (\(t_0 U=3/4<1\)); every inner clear term is physically extinct (\(t_0 L=9/16>\rho=1/2\)); and every cross term is partial (except final endpoint at \(y=u\)). Continue slightly to the right of \(t_0\), retaining these first two facts and passing only the upper cross extinction of a thin high-color strip \(u/t<s\le U\).

For physical clear upper/lower lips define the known nonnegative function
\[
 K_o(y)=
 \begin{cases}0,&y\le1,\\(4/\pi)\int_1^y\sqrt{v^2-1}\,dv,&y>1.\end{cases}
\]
Above cutoff the upper clear derivative is positive imaginary, the lower opposite, starting at their common 0 at 1. Thus their half-difference divided by \(i\) is \(K_o(y)\), but their physical arithmetic average is zero, correctly representing extinction. This distinction prevents treating the analytic jump as physical transmission.

For the cross upper extension, above \(u\) the factor \(\sqrt{u^2-y^2}\) has the negative imaginary value on the upper lip and the positive imaginary on the lower. The second root is real positive. From the common zero at \(u\), the continued upper/lower primitives are \(\pm i K_C(y)\), where
\[
 K_C(y)=(4/\pi)\int_u^y
       \frac{\sqrt{(v^2-u^2)(v^2-l^2)}}{v}\,dv>0\qquad(y>u).
\]
For \(l<y\le u\) their difference is zero because both physical partial values coincide. On the real interval just above \(t_0\) all \(ts>l\), so the cross lip difference only involves the just-clipped high-color strip, regardless of its behavior below \(l\).

On this common interval, the following five known scalar functions of \(t\) have the indicated kernel rows:
\[
\begin{array}{c|c}
\text{inferred field value}&\text{kernel in }\int q K(t,s)\phi_s(t)ds\\\hline
G_0&1\\
Y_o\ \text{active real value}&H_c(ts)\\
(Y_{i,+}-Y_{i,-})/(2i)&K_o(ts/\rho)\\
Y_C\ \text{actual cross recovery}&C(ts)\\
(Y_{C,+}-Y_{C,-})/(2i)&K_C(ts)\mathbf 1_{ts>u}.
\end{array}
\tag{3}
\]
The first, second and fourth are from the actual reconstructed component fields; the third and fifth are exact analytic differences of determined boundary branches of those fields. No extra spectral photons or channel observations. In particular the last two do not both report the same physical response in the clipped region.

Normalize the coefficient vector of the last row by the known scalar mass \(m(t)=\int_{u/t}^U q(s)K_C(ts)ds>0\). For \(t\downarrow t_0\) from above the normalized component row tends to \(w_j(U)\) for each continuous \(w_j\), as the positive kernel support shrinks to \(U\). This is only exact algebra on known coefficients and exact field values; it is not detected-count normalization or a claim that the small edge mass carries high finite-photon information. The other four rows have continuous limits as \(t\downarrow t_0\). It remains to prove that the limiting five functionals on \(P_4\) are independent:
\[
  P\mapsto\int qP,\quad
 \int qP f(t_0s),\quad\int qP g(t_0s),\quad\int qP c(t_0s),\quad P(U),
\tag{4}
\]
where \(f(y)=H_c(y),\ g(y)=K_o(y/\rho),\ c(y)=C(y)\) on the real interval \(t_0L=9/16<y<u=3/4\).

## 4. Exact Chebyshev property on that actual interval

All \(y\) in this interval satisfy \(\rho<y<u<1\) and \(y>l\). There \(f,g,c\) are ordinary smooth functions (endpoints excluded where necessary), with
\[
 f'=-\frac4\pi\sqrt{1-y^2},\quad
 g'=\frac4{\pi\rho^2}\sqrt{y^2-\rho^2},\quad
 c'=-\frac4{\pi y}\sqrt{(u^2-y^2)(y^2-l^2)}.
\]
Divide these derivatives by the strictly positive common factor \(o(y)=\sqrt{1-y^2}\), absorb nonzero constants into linear coefficients, and define
\[
 R(y)=\sqrt{\frac{y^2-\rho^2}{1-y^2}},\quad
 S(y)=\sqrt{\frac{(u^2-y^2)(y^2-l^2)}{y^2(1-y^2)}} .
\]
Then any derivative linear combination after division is of the form \(A+B R+C S\). The coordinate \(R(y)\) is strictly increasing, by \((R^2)'=2y(1-\rho^2)/(1-y^2)^2>0\). For the fixed \(\rho=1/2,l=1/4,u=3/4\), eliminate \(y^2=(R^2+1/4)/(1+R^2)\) to get the exact expression
\[
 S^2=T(R)=\frac{(5-7R^2)(3+15R^2)}{48(1+4R^2)}
 =-\tfrac{35}{64}R^2+\tfrac{107}{256}
       -\frac{27}{256(1+4R^2)}.
\]
On the specified open interval \(T>0\). Its second derivative satisfies the exact bound
\[
 T''(R)=-\tfrac{70}{64}+\frac{216}{256}
                 \frac{1-12R^2}{(1+4R^2)^3}
           \le-\tfrac14<0 .
\]
Consequently \(S=\sqrt{T}\) as a function of \(R\) is strictly concave there, since \(S''=T''/(2\sqrt T)-(T')^2/(4T^{3/2})<0\).

This proves \(\{1,f,g,c\}\) is a strict Chebyshev family on the open interval: if a nontrivial combination \(A_0+B_0 f+C_0 g+D_0 c\) vanished at four distinct ordered \(y\) points, Rolle would give at least three distinct zeros of its derivative. After division by \(o>0\), either \(D_0=0\) and the derivative is affine in strictly increasing \(R\) (at most one zero unless identically zero), or \(D_0\ne0\) and the derivative is strict concave/convex in \(R\) up to an affine function (at most two distinct zeros). A nonzero strictly convex or concave function of one variable cannot have three distinct zeros because the middle value would strictly differ from the chord of the two extreme zeros. In the identically zero derivative case the original is constant, incompatible with four zeros unless the entire linear combination is trivial (the nonzero derivative basis independence just proved excludes a hidden nontrivial derivative zero). Thus the evaluation determinant of these four functions is nonzero for every ordered distinct four-point tuple in the open interval. Continuity makes its sign constant over the connected ordered tuple space. There is no need for bounded endpoint third derivatives of \(c\); interior four distinct points suffice.

## 5. Moment matrix independence and full five-component law

Suppose \(P\in P_4\) is in the kernel of the five limiting functionals (4). By \(P(U)=0\) write \(P(s)=(U-s)Q(s)\), \(Q\in P_3\). Then \(Q\) is orthogonal to the four functions \(1,f(t_0s),g(t_0s),c(t_0s)\) under the positive measure \(\nu(ds)=q(s)(U-s)ds\), which has positive density throughout \((L,U)\). The \(4\times4\) matrix pairing the polynomial monomials \(1,s,s^2,s^3\) with these four functions under \(\nu\) is nonsingular by the elementary determinant integral identity
\[
 \det\left[\int s^i\varphi_j(t_0s)\nu(ds)\right]_{i,j=0}^3
 =\frac1{4!}\int\det[s_k^i]_{i,k=0}^3
                 \det[\varphi_j(t_0s_k)]_{k,j=0}^3
                      \prod_{k=0}^3\nu(ds_k).
\]
This identity follows by expanding both determinants and symmetrizing the independent integrations. On ordered distinct interior points, the monomial determinant is the nonzero constant-sign Vandermonde and the other has nonzero fixed sign by §4. Their product retains the same sign for all permutations. Both are bounded on the integration interval and strictly nonzero on the ordered interior tuple region of positive measure. Hence the integral is nonzero. Therefore \(Q=0\) and \(P=0\). Since the known fractions span \(P_4\), the limiting matrix of (3) (normalized last row) has nonzero determinant.

The first four coefficient rows are continuous in positive \(t\) near \(t_0\) (actual kernels continuous, continued \(K_o\) smooth on the relevant compact range), and the fifth normalized row converges to the evaluation row. There is thus a nonempty open real interval \((t_0,t_0+\varepsilon)\subset(9/16,3/4)\) on which the five known row matrix is invertible. For any two actual component quintuplets giving the same exact ordinary law, all inferred field values (3), including the normalized fifth, agree there for every fixed ray \(e\). Invert the coefficient matrix pointwise on this real interval to deduce equality of all five \(\Phi_i(t)\). By compact source support each is entire in \(t\), so identity uniqueness then gives equality for all real signed ray values. Repeating for every e and using spatial Fourier uniqueness identifies each complete unknown compact unit component.

For any integrable target weight \(a(s)\), its raw first/second tensors are \(\sum_i(\int qa w_i)M_j(\mu_i)\), all known. For nonnegative target of known positive mass, normalize and centralize once. Physical normalized shear requires the separately stipulated selected intrinsic aggregate isotropy, as before. It is the calibrated five-component spectral restriction and the true branch geometry that give this exact rank, not five direct measurements at each spatial frequency or a proof for generic unknown spectral ranks.

## 6. Boundaries

This example uses strict clear separation and a common actual all-partial cross collar; it does not infer the same five rows for other widths, especially the earlier overlap-only four-component geometry where individual clear germs or the partial cross collar may be unavailable. The previous general sufficient rank test applies once independent recovered rows are actually supplied; this fixed list alone has rank at most five, which is not a universal upper bound on all possible analytic information in arbitrary known component models. No claim of practical inverse conditioning: the exact cross correction normalization uses a shrinking positive mass, and analytic continuation of exact physical data is not a finite-photon observation. No new spectral label, independent clear/cross detector, numerical data, or instrument transfer asserted.
