> Author-only independent static PASS. No experimental/device claim.

> Only literal fixed reduced Hermite prescription at ρ=.5, [1,2], q=1 with stated compact-support/positive-bump/floor assumptions. Smooth top cancellation not a certified larger contrast or new execution.

# Reduced touching annulus: exact top-coefficient obstruction for the literal polynomial Hermite recipe, and one smooth cancellation

**Analytic candidate for independent review, no computation or optimization.** Use the independently accepted reduced-edge multiplier construction at the hard annulus touching benchmark \(\rho=1/2,L=1,U=2,q=1\), true unit incidence, zero phase, selected cubic target \(\tau=4s^3/15\). Choose exactly the literal endpoint denominator products and unique degree-seven polynomial Hermite auxiliary of that revised mathematical recipe. This determines a particular new polynomial witness, not the old executed fifth-edge-multiplier illustration. No generated coefficients have been read, numerical evaluations performed, or existing frozen test altered. We derive an actual highest-degree coefficient bound analytically, then show why it is recipe-specific by one explicit non-polynomial spectral auxiliary freedom.

## 1. Exact top order of the reduced scalar annihilator

Write \(x=zs^2,\ z=r^2\), the four literal edge ratios \(e=(1,1/2,1/4,3/4)\), \(b_e(x)=1-x/e^2\), and
\[
 P_*=\prod_e e^2=9/1024 .
\]
Use the accepted normalized branch Wronskian, clearing \(K=s^3\prod_e b_e^3\), removing common \(z\), multiplying by \(\prod_e(x-e^2)\) (first-power edge multiplier), and composing with \(D_s\). This is the reduced-edge operator \(\mathcal L_z=\sum_{j=1}^4 c_j(s,z)D_s^j\). Its actual weak-edge proof was independently audited; none of the following asymptotics is used for physical values through edges.

For fixed nonzero \(z\), normalized branch functions at large \(s\), equivalently large \(x\), have expansions \(g=C_z s(1+d_1/x+d_2/x^2+\cdots)\). For the outer clear, inner clear, and mixed branches, respectively, the exact coefficient columns for \(1,d_1,d_2\) are
\[
 (1,-1/2,-1/8),\qquad (1,-1/8,-1/128),\qquad
 (1,-5/16,-1/32).
\]
These follow directly from the binomial expansion of \(g_o,g_i\); the mixed product \(\sqrt{(1-\ell^2/x)(1-u^2/x)}\) gives \(d_1=-(\ell^2+u^2)/2,\ d_2=-(\ell^2-u^2)^2/8\). Their three-column determinant is \(27/2048\) (subtract the outer column from each of the other columns). Dimensionless derivative rows satisfy
\[
 s^a g^{(a)}/g=
 \frac{\sum_{n\ge0}d_n(1-2n)_{\underline a}x^{-n}}
      {\sum_{n\ge0}d_n x^{-n}},\qquad d_0=1 .
\]
Thus in a three-column determinant the first possible leading term uses the distinct exponents \(1,-1,-3\), contributing order \(x^{-3}\). For the four minors obtained by omitting derivative row \(m=0,1,2,3\) from orders \(0,1,2,3\), the determinants of the selected falling-factorial rows on these exponents are, in order, \(-48,-48,96,-16\). They follow by direct subtraction of the column for exponent 1. Their signed cofactor factors \((-1)^{m+1}\) are \(48,-48,-96,-16\).

The \(s\)-factor before clearing is \(s^{m-6}\); \(K\) supplies \(s^3\), \(1/z=s^2/x\) supplies \(s^2\), so \(c_j=s^{j-2}P_j(x)\) with \(j=m+1\). The polynomial in \(x\) has exact degree 12: the branch determinant order \(-3\), clearing product \(\prod b_e^3\) degree 12, division by \(x\) order \(-1\), and edge factor degree 4. Since each displayed leading determinant is nonzero, all four degrees are actually 12, not just the earlier ceiling 15. The leading coefficient operator at \(z^{12}\) is
\[
 \mathcal L_\infty=C_\infty s^{22}\mathfrak p(E),\qquad
 E=sD_s,\quad \mathfrak p(E)=E^2(E^2-4),\quad
 C_\infty=\frac{-27/128}{P_*^3}=-2^{23}/3^3.
\tag{1}
\]
Indeed the ordinary derivative coefficients relative to the leading fourth are \((-3,3,6,1)\), times the corresponding powers \(s^{j+22}\). Expanding \(E^4-4E^2\) gives these four coefficients. At DC the normalized highest Wronskian coefficient behaves \(-9x\): the two clear logarithmic normalized first and second rows start \((-x,-x)\), \((-4x,-4x)\), and the cross limit is \((-1,2)\). Hence
\[
 c_4(s,0)=C_0s^2,\qquad C_0=-9P_*=-3^4/2^{10}.
\tag{2}
\]
These statements are leading-coefficient identities in exact rational polynomial algebra, not approximations at any tested optical value.

## 2. Literal endpoint denominator and top auxiliary data

As in the fixed literal recipe, \(Q_a(z)=\prod_e b_e(za^2)^2\), and \(Q_{a;i,x},Q_{a;o,x}\) are the corresponding products with the outer or inner clear factor omitted respectively. Then
\(\mathcal D_U=Q_LQ_{U;i,x}\) and \(\mathcal D_L=Q_UQ_{L;o,x}\). Each has degree 14, value one at DC, and highest coefficient \(2^{12}/P_*^4\) at \(L=1,U=2\): for \(Q_a\) the highest coefficient is \(a^{16}/P_*^2\), and for the two-part products it is \(a^{12}/P_*^2\) (omit outer) or \(a^{12}/(16P_*^2)\) (omit inner). This matches the exact literal prescribed clearing; no reduced rational representation is selected.

The common normalized denominator for the two endpoint jet solves is exactly
\[
 D(z)=\frac{\mathcal D_L\mathcal D_U\,c_4(L,z)^4c_4(U,z)^4}
       {\mathcal D_L(0)\mathcal D_U(0)c_4(L,0)^4c_4(U,0)^4}.
\]
Using (1),(2), its actual degree is \(28+8\cdot12=124\), with positive leading coefficient
\[
 D_\infty=2^{120} P_*^{-8}(C_\infty/C_0)^8
         =2^{464}/3^{72}.
\tag{3}
\]

Recall the exact rational endpoint functions \(zA_{\rm e}=(M_{i,x}g_o/g_o)|_U\), \(zB_{\rm e}=(M_{o,x}g_i/g_i)|_L\), and Green prescriptions \(B_{\rm e}M_{i,x}D_s f|_U\), \(2A_{\rm e}M_{o,x}D_s f|_L\). The normalized three-column Wronskian has large-\(x\) coefficient \(-27/128\) times \(s^{-3}x^{-3}\) above. Permuting columns as indicated gives the leading rational rows
\[
 A_{\rm e}(z)\sim-27/(2^{16}z^4),\qquad
 B_{\rm e}(z)\sim 27/(2^7 z^4).
\]
For the mixed and a clear branch, the first normalized dimensionless derivative is \(1-2d_1/x+O(x^{-2})\), and second is \(2d_1/x+O(x^{-2})\) (continued rational derivative expressions, not optical data). Subtract the first branch column from the second in the normalized \(M\) determinant. Thus to leading order \(M_{i,x}D_sf\) has factor \(3/(8sx)\) times \(f'''+f''/s-f'/s^2\), while \(M_{o,x}D_sf\) has the opposite factor. Evaluating at the stated endpoints, the leading Green row coefficients at order \(z^{-5}\) are
\[
 K_U\,[f'''+f''/U-f'/U^2]\big|_U,\quad
 K_L\,[f'''+f''/L-f'/L^2]\big|_L,
 \qquad K_U=81/2^{13},\quad K_L=81/2^{18}.
\tag{4}
\]
In particular \(K_U/K_L=32=2^5\). All these quantities follow from the explicit large-\(x\) branch expansions.

At each endpoint the triangular unscaled Green solve uses diagonal \(\pm c_4(a,z)=\Theta(z^{12})\), off-diagonal coefficients \(O(z^{12})\), and right-hand row entries \(O(z^{-5})\). Induction through the four jets gives \(O(z^{-17})\) for all unscaled jet functions. Multiplying by the common polynomial (3) yields polynomial cleared jets of degree at most \(124-17=107\). In particular the value of the cleared auxiliary at \(U=2\) has nonzero exact leading coefficient because the top Green row is \(c_4(U,z)b(U,z)\):
\[
 b_{\infty}(2)=\frac{D_\infty K_U}{C_\infty 2^{26}},\qquad
 |b_\infty(2)|=2^{402}/3^{65}.
\tag{5}
\]
Here \(b_\infty(s)\) is the coefficient of \(z^{107}\) in the actual degree-seven polynomial Hermite auxiliary \(b(s,z)\), so \(\deg_s b_\infty\le7\) and (5) makes it nonzero.

## 3. Exact actual highest degree and explicit coefficient/DC ratio lower

The adjoint output \(F(s,z)=\mathcal L_z^*b(s,z)\) has actual top degree
\[
 J=12+107=119,\qquad
 f_{119}(s)=\mathcal L_\infty^*b_\infty(s).
\]
To verify it is nonzero, the ordinary formal adjoint of the Euler operator is \(E^*=-E-1\); from (1), for \(s^n\) with \(n\ge0\),
\[
 \mathcal L_\infty^*s^n=C_\infty\mathfrak p(-n-23)s^{n+22}.
\]
The polynomial \(\mathfrak p\) has roots only \(0,\pm2\), so none of these multipliers vanish. Therefore the adjoint is injective on ordinary polynomials, and \(b_\infty\ne0\) proves the stated actual degree. This refines the previous safe degree ceiling 148 for this one recipe.

Write \(b_\infty(s)=\sum_{n=0}^7\gamma_n s^n\), and let \(W(s)=s^{-22}f_{119}(s)/C_\infty=\sum_{n=0}^7\gamma_n \mathfrak p(-n-23)s^n\). The positive multipliers \(\mathfrak p(-n-23)\) exceed one. For any polynomial \(W(s)=\sum W_n s^n\) of degree at most seven, Lagrange interpolation at the fixed analytic reference nodes \(1+i/7,\ i=0,\ldots,7\), gives the coefficient norm bound
\[
 \sum_n |W_n|2^n\le
 4^7 7^7\!\left(\sum_{i=0}^7\frac1{i!(7-i)!}\right)\|W\|_{L^\infty[1,2]}
 =\frac{56^7}{7!}\|W\|_\infty<2^{42}\|W\|_\infty.
\]
Indeed each numerator linear factor \(s-s_j\) has this weighted coefficient norm \(2+s_j\le4\), and the absolute denominator at node \(i\) is \(7^{-7}i!(7-i)!\). This is a symbolic interpolation inequality, not sampling a candidate optical coefficient. Since \(s^{-22}\le1\) on the band,
\[
 |b_\infty(2)|\le\sum_n|\gamma_n|2^n\le
      2^{42}\|f_{119}\|_\infty/|C_\infty|.
\]
Combining (1),(5) yields the coarse explicit rational lower
\[
 \boxed{\displaystyle
 \|f_{119}\|_{L^\infty[1,2]}>
 \frac{2^{383}}{3^{68}}>2^{247}.}
\tag{6}
\]
The exact DC cubic pairing of this same literal normalized recipe remains 243. Thus the top-coefficient/DC absolute ratio is \(>2^{239}\); this conclusion did not read any emitted coefficient or change the underlying choice of denominator/Hermite interpolant.

## 4. Consequence at finite small size for this literal recipe only

Apply the separate cancellation-aware necessary positivity inequality of optics_annular_fixed_support_coupled_polynomial_spin_positivity_top_coefficient_necessary_bound_20261223.md to the actual polynomial spin lift, with any common centered positive compact unit spatial bump and actual physical source support radius \(R\). Nonnegative unit conditional profiles using opposite amplitude \(\epsilon\) must obey
\(\epsilon\,\sup_s|f_J(s)|\le Q_J(R)=4\exp(2J+2)(8\mathrm e/3)^J[R/(2J+2)]^{2J+2}\).
For this exact polynomial recipe \(J=119\). Even allowing radius \(R\le10\) in the fixed optical/pitch units (much larger than the frozen radius-one illustrative support), use \(\mathrm e<3<4\) and \(R/240\le1/24<1/16\). The explicit bound is
\[
 Q_{119}(R)<2^{2+480+357-960}=2^{-121}.
\]
With (6), this forces \(\epsilon<2^{-368}\), **including all possible cancellations among the lower powers of this same multiplier**. For the true normalized selected cubic target, the opposite covariance spin magnitude is \(d=2\epsilon(4/15)243<2^8\epsilon\). In a radial baseline class with selected covariance size \(\mu\ge1/16\) (the original illustrative smooth baseline has \(\mu\ge81/1024>1/16\)), the selected isotropic aggregate reduced-shear difference is \(2|d|/(\mu+\sqrt{\mu^2-d^2})\le2|d|/\mu\), in particular \(<2^{-355}\). The per-axis normalized covariance spin contrast is likewise far below \(10^{-6}\) in this size bracket.

This is an analytic **impossibility of making this particular literal polynomial Hermite recipe's gap sizeable** by merely choosing a better positive compact spin bump or cancellation-aware norm at fixed moderate support. It is not a universal upper on other ambiguities, not a statement about the optimal denominator clearing, not a bound derived from the executed illustration's measured coefficients, and not a claim about attainable dimensionless error in an actual instrument. A baseline with arbitrarily vanishing size, signed spatial factors, non-polynomial auxiliary, or a different optical-null recipe is not covered by this consequence.

## 5. One exact smooth auxiliary freedom removes this particular top degree

The preceding obstruction depends on the **polynomial-in-\(s\) Hermite** interior choice. It can be removed at the highest \(z\) order by a smooth spectral modification, illustrating why the degree/ratio is not invariant for the whole broad physical prior.

The leading prescribed Green row at endpoint \(a\) is \(D_\infty K_a (f'''+f''/a-f'/a^2)\). Equation (4) has \(K_U/K_L=2^5\). Consider the fixed smooth function
\[
 \widetilde b_\infty(s)=\frac{D_\infty K_L}{C_\infty}s^{-21}
 \quad(1\le s\le2).
\]
It satisfies \(\mathcal L_\infty^*\widetilde b_\infty=0\), since \(s^{22}\widetilde b_\infty\) is a constant times \(s\) and \(\mathfrak p(-E-1)\) annihilates \(s\) (value \(\mathfrak p(-2)=0\)). Its actual limiting Green concomitant coefficient vector is
\[
 D_\infty K_L\,(s^5,\ s^4,\ -s^3,\ 0)
\]
on \(f''',f'',f',f\): substitute \(c_4\widetilde b_\infty\propto s^5\), \(c_3\widetilde b_\infty\propto6s^4\), \(c_2\widetilde b_\infty\propto3s^3\), \(c_1\widetilde b_\infty\propto-3s^2\) into the ordinary Green formula (the proportionality is at the leading \(z\)-coefficient). This exactly realizes the prescribed leading row at \(L=1\) and at \(U=2\) because \(K_U/K_L=2^5\). The leading triangular boundary solve has nonzero diagonal \(\pm C_\infty a^{26}\), so these value and first three derivative jets coincide with those of \(b_\infty\) at both endpoints.

Replace the polynomial auxiliary by
\[
 \widetilde b(s,z)=b(s,z)+z^{107}(\widetilde b_\infty(s)-b_\infty(s)).
\]
The added term has zero actual **auxiliary** endpoint derivatives through order three at all \(z\), so all exact Green boundary prescriptions for the full original finite-\(z\) operator are unchanged. The correction vanishes at \(z=0\), preserving the exact cubic target pairing 243. All spectral coefficients remain smooth bounded ordinary functions on the closed band (the new \(s^{-21}\) factor has no pole there). The optical null is thus unchanged by the same true weak-edge/Green argument, and the top \(\mathcal L_\infty^*\widetilde b_\infty\) contribution is identically zero, reducing the actual \(z\)-degree to at most 118. Small opposite amplitude yields physical positive compact profiles as usual. This does **not** claim that the next leading coefficient is suitably small, that this cancellation can repeat to a practically low order, or that the revised witness is polynomial in \(s\). Its purpose is to delimit (6): high top coefficient cost is real for the literal polynomial recipe, but smooth interior freedom can make that top coefficient exactly zero.

No additional degree sweeping or numerical testing is proposed. The feasibility of a genuinely useful contrast of order \(10^{-6}\) within a reasonable fixed source radius and target size bracket remains open for other physical constructions. The result is a rigorous obstruction to one apparently natural route and a concrete, exact direction in which that obstruction can be avoided, not a claim of overall impossibility or a new frozen reproduction result.
