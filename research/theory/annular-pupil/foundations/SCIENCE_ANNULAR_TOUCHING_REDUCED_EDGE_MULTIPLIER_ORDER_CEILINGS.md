**New recovery-stage analytic proof, independently static mathematical PASS.** Fixed benchmark touching: true H'' integrable square root and exact weak product edge vanishing, first-power literal edge multiplier suffices, lowers conservative F degrees to (35,148), spatial derivative ceiling298. Same exact law and nonzero cubic contrast, polynomial structural bracket6–35 at stated benchmark, no optimum/proven larger amplitude or new run.

# Lower-order touching annular alias by retaining only one extra edge factor

**New static analytic candidate for independent audit.** This is a different algebraic witness recipe at the same hard-annulus touching benchmark, not an optimization or revision of the executed frozen illustration. No source generation, numerical fitting, rerun, new empirical margin, or practical contrast claim.

Fix \(\rho=1/2,L=1,U=2,\ \rho U=L\), known uniform \(q=1\), zero phase, unit efficiency, normalized hard annular OTF, actual square HIT/MISS, broad compact conditional profiles with compatible strict positive spatial/target reserve. The selected target is \(\tau=4s^3/15\). The previous exact contact Green alias used the scalar normalized derivative Wronskian and multiplied by the **fifth** powers of every edge factor to remove all potential point-supported distribution residues. That safe general multiplier is much stronger than necessary at these actual disk overlaps. The concrete degree-cap proof and illustrative rational generator used:
\[
 e=(1,\rho,\ell,u),\quad \ell=(1-\rho)/2,\quad u=(1+\rho)/2,\quad
 b_e=1-zs^2/e^2,\quad z=r^2,
\]
\[
 g_o=\sqrt{b_1},\quad g_i=\sqrt{b_\rho},\quad
 g_x=s^{-1}\sqrt{b_\ell b_u},\qquad
 K=s^3\prod_e b_e^3.
\]
Here \(e=(1,1/2,1/4,3/4)\) are distinct; no potentially coincident-edge generalization is needed for this candidate.

## 1. Existing denominator clearing already pays part of each actual edge order

Let \(D_z\psi=\det\mathrm{Wr}(g_o,g_i,g_x,\psi)/(z g_o g_i g_x)\), rows of derivative order 0 through 3. The cleared coefficients \(p_m(s,z)\) of \(K D_z\psi=\sum_{m=0}^3p_m(s,z)D_s^m\psi\) are polynomials in \(s,z\) by the previously verified normalized derivative denominator argument and the algebraic common \(z\) cancellation. At any fixed real \(z>0\), vanishing orders of these coefficients in \(s\) can be inspected before the harmless scalar division by \(z\).

In particular the coefficient \(p_3\) of the highest derivative is the normalized three-column minor using derivative rows 0,1,2. For each fixed clear branch, its normalized derivative of order \(a\le2\) has denominator dividing \(b_e^a\); the mixed normalized derivative has denominator dividing \(s^a b_\ell^a b_u^a\). Each determinant term uses one entry from each branch column. Thus after multiplication by \(K\), every term of the highest derivative coefficient already has at least **one factor of each literal \(b_e\)**. The coefficient of the next derivative, \(p_2\), may use normalized derivative order 3 and need not have this remaining edge zero; it is at least polynomial. This factor observation holds at the true physical edge roots at every fixed \(z>0\), and uses no division at an edge.

Define instead the lower-order scalar annihilator with only the first power of the literal edge factors:
\[
 \widetilde{\mathcal L}_z
  =\left[\prod_{e}(zs^2-e^2)\right]\,K D_z D_s
  =\sum_{j=1}^4\widetilde c_j(s,z)D_s^j.
\tag{1}
\]
At a positive real physical edge \(s_e=e/\sqrt z\) the corresponding factor has a simple zero. By the preceding minor structure \(\widetilde c_4\) has at least a second-order and \(\widetilde c_3\) at least a first-order zero there. All coefficients are polynomial and no rational singularity remains. The first two coefficients need no extra vanishing for the distribution argument below.

## 2. Exact weak annihilation of the actual clipped OTF with these lower zeros

Away from every physical containment/extinction transition, the actual spectral derivative of the normalized annular transfer \(H(s)=H_\rho(rs)\) is a linear combination of the active branch derivatives represented by \(g_o,g_i,g_x\), with coefficients independent of \(s\) on that interval. Inactive components are constant. Thus the cofactor operator (1) annihilates the actual function off edges, as before.

The actual overlap admits sharper regularity than the bound used in the generic point-supported-residual proof. At fixed \(r>0\), \(H\) and its first derivative are continuous across every positive transition, since the active circular or unequal-disk chord derivative vanishes like a square root at its transition to a constant overlap. The second derivative is represented by a locally integrable function \(v=H''\), with near an edge, writing \(\delta=|s-s_e|\),
\[
 v=O(\delta^{-1/2}),\qquad
 v'=O(\delta^{-3/2}),\qquad v''=O(\delta^{-5/2})
\]
on each open smooth side. Indeed the first derivative is a smooth factor times a square-root factor, and differentiating at most three further times gives these bounds. No delta term appears in \(H''\), because \(H'\) is continuous and its piecewise integrable first derivative exhausts its weak derivative.

At a fixed edge let \(a=\widetilde c_3(s,z)\) and \(c=\widetilde c_4(s,z)\). Then \(a=O(\delta)\) and \(c=O(\delta^2)\), with ordinary polynomial derivatives. In distributions,
\[
 aH'''=aDv=D(av)-a'v,\qquad
 cH''''=cD^2v=D^2(cv)-2D(c'v)+c''v.
\]
These are ordinary distributional product rules for smooth coefficients. Near the edge, \(av,c'v=O(\delta^{1/2})\) have matched zero limits from both sides, and their piecewise first derivatives are \(O(\delta^{-1/2})\), hence integrable. Thus their weak derivatives are these actual piecewise derivatives with no edge atom. Likewise \(cv=O(\delta^{3/2})\) has matched zero limit and its piecewise first derivative \(O(\delta^{1/2})\) has matched zero limit; its piecewise second derivative \(O(\delta^{-1/2})\) is integrable. Therefore its weak second derivative is the actual piecewise second derivative and has neither delta nor derivative of delta. The displayed product identities now show \(aH'''\) and \(cH''''\) themselves are precisely the integrable off-edge products. The lower terms \(\widetilde c_2H''\) and \(\widetilde c_1H'\) are already locally integrable with their usual meanings. As the sum is zero off edges, it is zero almost everywhere as an integrable function, hence exactly zero as a distribution. This proves the actual clipped optical transfer is annihilated by (1). The argument never applies a physical formula through a cutoff where it is inactive, and needs no fifth-order edge zeros.

At \(z=0\), the new multiplier is the nonzero constant product \(\prod_e(-e^2)\). The same normalized branch confluence \(1,s^2,s^{-1}\) therefore gives \(\widetilde c_4(s,0)\ne0\) and the same kernel \(\operatorname{span}(1,s,s^3,\log s)\). This is also evident by comparing the old fifth-order multiplier and the new first-power multiplier at DC; their ratio is a nonzero constant.

## 3. Endpoint Green prescription and physical target pairing stay exact

Retain exactly the reviewed rational endpoint operators \(M_{i,x},M_{o,x}\), endpoint functions \(A_{\rm e}(z),B_{\rm e}(z)\), and boundary functionals \({\mathsf B}_U=B_{\rm e}M_{i,x}D_s|_U\), \({\mathsf B}_L=(A_{\rm e}/\rho)M_{o,x}D_s|_L\), of the held hard-annulus touching proof. They depend on the physical branch derivatives and fixed endpoint geometry, not on the order of the extra weak-edge multiplier. For the actual transfer their values coincide at touching since the desired clear roots at \(U\) and at \(L/\rho\) have identical true clipping flags. Their DC values on \(s^3\) remain \(-81,162\).

Realize these two functionals as Green boundary rows for the new (1). The eight endpoint-jet equations are triangular with diagonal \(\pm\widetilde c_4(a,z)\) at endpoint \(a\); the rational jets are regular at zero because the leading DC coefficient does not vanish. Use the same fixed literal per-endpoint row denominators \(\mathcal D_U,\mathcal D_L\) (as previously audited, degree at most 14 each). Choose the same-form common clearing
\[
 \widetilde D_0(z)=\mathcal D_U\mathcal D_L
                  \widetilde c_4(U,z)^4\widetilde c_4(L,z)^4,
 \qquad \widetilde D(z)=\widetilde D_0(z)/\widetilde D_0(0).
\]
A common normalized polynomial clearing and unique degree-seven two-endpoint Hermite interpolation still gives one actual bounded auxiliary \(b_{\rm aux}(s,z)\) polynomial in \(s,z\). Its formal adjoint output \(\widetilde F=\widetilde{\mathcal L}_z^* b_{\rm aux}\) is an ordinary bounded real spectral multiplier polynomial in \(s,z\). By §2's true weak annihilation and the matched endpoint rows, for all real \(r\) (using continuity at the finite endpoint/pole exceptions) one has
\[
 \int_1^2 H_\rho(rs)\widetilde F(s,r^2)ds=0 .
\]
At DC use \(\widetilde{\mathcal L}_0s^3=0\), the normalized clearing \(\widetilde D(0)=1\), and the same two Green row values to get the nonzero
\[
 \int_1^2 s^3\widetilde F(s,0)\,ds=-( -81-162)=243.
\tag{2}
\]
No new numerical coefficient or norm values are needed.

## 4. Explicit lowered degree and derivative-order ceiling

The fixed benchmark rational denominator choice \(K\) has \(z\)-degree 12 and \(s\)-degree 27. For fixed positive \(s\) and large \(z\), the normalized branch derivatives of orders at most three are bounded rational functions in \(z\). After removing the common \(z\) factor and using the **first** rather than fifth edge products (degree 4 in \(z\)), the polynomial coefficients satisfy
\[
 \deg_z \widetilde c_j\le12-1+4=15 .
\]
For fixed nonzero \(z\), the normalized branch derivative \(g^{(a)}/g=O(s^{-a})\) at large \(s\). In the coefficient of \(D_s^m\psi\), the branch derivative orders sum to \(6-m\). The first-power edge product has \(s\)-degree 8. The large-\(s\) bound of the cleared polynomial coefficient before composition with \(D_s\) is therefore degree at most \(27+8-(6-m)=29+m\), or
\[
 \deg_s \widetilde c_j\le28+j,\qquad j=m+1 .
\]
Since the coefficients are joint polynomials, proving this degree for every fixed nonzero \(z\) proves the joint degree bound. The older fifth multiplier had bounds 31 in \(z\) and \(60+j\) in \(s\).

The endpoint row denominators/numerators are unchanged with degrees at most 14. In the triangular solve the polynomial jet numerator for order \(j\) over \(\mathcal D_a\widetilde c_4(a,z)^{j+1}\) has degree at most \(14+15j\): each off-diagonal Green coefficient has degree at most 15. Multiplication by the stated shared denominator clears the jets into polynomials of \(z\)-degree at most
\[
 14+15j+14+4\cdot15+(3-j)15=133.
\]
Thus \(b_{\rm aux}\) has bidegree bounded by \((7,133)\) in \((s,z)\), and differentiating \(\widetilde F=\sum_j(-D_s)^j(\widetilde c_j b_{\rm aux})\) gives
\[
 \deg_s\widetilde F\le35,\qquad
 \deg_z\widetilde F\le148 .
\tag{3}
\]
These are conservative ceilings for one explicit algebraic construction. No claim that a specific leading coefficient is nonzero or that the bounds are optimal. In particular there is no lower bound on minimum feasible derivative order here.

For the physical lift, use any fixed centered even smooth compact unit bump \(\chi\) in the same small positive baseline reserve and the spin derivative \(T=\partial_1^2-\partial_2^2\). Lift \(\widetilde F=\sum_m z^m\widetilde f_m(s)\) as \(\sum_m\widetilde f_m(s)(-\Delta_x)^m T\chi\) (uniform \(q=1\)). Its highest required spatial derivative is now at most \(2\cdot148+2=298\), versus the old generator ceiling 554. A sufficiently small opposite amplitude again gives genuine positive unit centered compact conditional densities at the same fixed support, same known optical law, and nonzero trace-free cubic covariance contrast by (2). The smaller ceiling also gives a genuine polynomial-in-\(s\) alias of degree at most 35 rather than the previously audited conservative cap 67 for this benchmark. The existing degree-\(\le5\) full-source identification bound remains a separate unchanged lower endpoint on that degree question, not used in deriving (3).

## 5. What this does and does not resolve

The order reduction is substantive for the separate high-derivative positivity burden in a fixed support: a new properly prelocked certificate using this recipe could require many fewer high derivative orders. But no actual coefficient magnitudes, denominator growth, positivity amplitude, or achievable dimensionless shear gap at the original fixed compact support have been evaluated or certified. The factorial cost for separately charging derivative terms and possible cancellation of the full perturbation are distinct; the latter remains unresolved. This is not a post-hoc choice of a measured favorable degree, a new numerical witness, a claim that the old test should be repeated, or a universal minimum-order statement. Fixed known hard pupil and the stated touching bracket only; no generic pupil or finite-dose transfer. The original executed source and its conservative positivity amplitude are preserved exactly.


**Literal coincident-edge and zero-frequency clarification (proof guard, not a propagated new degree theorem):** Although the selected \(\rho=1/2\) benchmark has distinct ratios, the edge-zero argument uses a literal list. If \(k\) listed factors coincide at a positive root for some other fixed \(0<\rho<1\), retain all \(k\) denominator-clearing factors and all \(k\) first-power edge factors. The \(p_3\) determinant terms have at most derivative order two in every contributing normalized branch entry and hence leave at least one factor from each literal occurrence after \(K\); the cross column's denominator bound applies separately to both of its factors. Thus the extra product gives at least order \(2k\) in \(c_4\) and order \(k\) in \(c_3\) at the common root. The actual coincident-edge function is a finite sum of the same square-root branch pieces; its off-edge \(H''\), \(H'''\), \(H''''\) bounds and continuity of \(H,H'\) are unchanged. There is no division by a repeated physical root. At exactly \(z=0\) the true physical transfer is the constant \(H_\rho(0)=1\), so the positive derivative-order operator annihilates it directly; the separate algebraic DC confluence is used only for the nonzero Green target row. The target/positivity claims above are for the fixed stated bracket and uniform \(q\): any sufficiently small positive physical spin amplitude allowed by the actual bounded signed variation and the compatible baseline reserve suffices, no numerical amplitude is prescribed.
