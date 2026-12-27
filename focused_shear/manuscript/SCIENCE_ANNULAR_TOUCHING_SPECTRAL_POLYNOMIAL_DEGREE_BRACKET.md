**New recovery-stage exact restricted-prior analytic author proof, independent static PASS.** Known uniform q, touching fixed annular operator, conditional spatial Fourier profile polynomial in reciprocal cutoff. D≤5 exact full source injection; D≤67 explicit positive polynomial alias for cubic covariance. Minimum alias degree bracket [6,67], not optimal or noisy rank, not broad threshold modification.

# Touching annular clear supports under fixed spectral polynomial morphology: degree 5 recovery, degree 67 alias cap

Status: new analytic bracket for independent audit. No minimum is claimed; subordinate to the broad-source exact touching cubic threshold. No numerical optics, finite noisy interpolation, spectral hardware or actual dose.

## 1. Exact same model and additional structural prior

Fix \(0<\rho<1\), \(0<L<U\), \(\rho U=L\). Use known normalized clear annular transfer with this obstruction, true unit efficiency, zero chromatic displacement, uniform \(q=1/(U-L)\) on the fixed reciprocal-cutoff interval \([L,U]\), the exact complete untagged true HIT/MISS law for one registered translated square on a nonempty open 2D pose set, and common compact conditional spatial support. The true target is \(\tau(s)=A s^3\), \(A=(\int_L^U q s^3ds)^{-1}\). In a structural source class of spectral polynomial degree at most \(D\), the conditional spatial laws/densities are TV-valued real polynomials in \(s\), of degree at most \(D\), normalized positive for all admitted colors. Their real signed coefficient measures have the common compact support (equivalently evaluate the polynomial at distinct admitted colors and invert the finite Vandermonde). This is a restriction on actual post-shear sky profiles. Upper recovery does not require strict baseline positivity; the lower alias requires the usual common positive support/tensor reserve. Read shear from the selected isotropic intrinsic aggregate as before.

For \(D\le1\), simply the known annular DC rows against \(1,s\) determine affine conditional first/second rows using a positive \(2\times2\) spectral Gram matrix. We now use actual full fields to go further.

## 2. Recover the **summed physical clear field**, even at touch

Fix any real unit direction \(e\). For two actual models with equal recorded law put
\[
 \Phi_s(t)=\widehat{\mu_s-\widetilde\mu_s}(te)
          =\sum_{j=0}^D A_j(t)s^j .
\]
The \(A_j\) are entire in complex \(t\), since the real signed spatial coefficients have common compact support, and \(A_j(-t)=\overline{A_j(t)}\) for real \(t\). The constant uniform \(q\) may be dropped from homogeneous differences. Exact mean equality on the open spatial patch extends everywhere by bandlimited analyticity, with the known square sinc factor divided away from its zeros and extended by continuity.

By the already audited signed-branch boundary-averaging argument in §1 of optics_annular_broad_summed_clear_boundary_split_s3_recovery_20261223.md, equality of the annular raw field first gives the entire row \(\int_L^U\Phi_s(t)\,ds=0\), and the physical summed clear field
\[
 \int_L^U [H(|t|s)+\rho^2 H(|t|s/\rho)]\Phi_s(t)\,ds=0
 \quad(t\in\mathbb R),
\tag{1}
\]
where \(H(u)\) is the normalized clear OTF, zero for \(u\ge1\). This specific §1 reduction only uses small-frequency signed germs and averaging the two true analytic boundary lips; it does **not** require a nonempty all-active isolated collar. We do not use §2's disjoint-support separation (which would fail at touch).

For \(j\ge0\) define
\[
 \Psi_j(x)=\int_x^1 y^j H(y)\,dy
 \quad(0<x<1),\qquad C_j=\Psi_j(0)>0 .
\]
Its analytic germ around \(x=0\) is obtained using the clear holomorphic germ, and is real on the real interval \((-1,1)\). It extends analytically along \(0<x<1\). The expansion is
\[
 \Psi_j(x)=C_j-\frac{x^{j+1}}{j+1}
                    + c\,\frac{x^{j+2}}{j+2}+O(x^{j+4}),
 \qquad c=4/\pi>0.
\tag{2}
\]
For fixed positive \(t\ne0\), put \(B_j(t)=A_j(t)t^{-j-1}\). Each \(B_j\) is meromorphic with possible pole only at \(0\), and real symmetry \(B_j(-t)=(-1)^{j+1}\overline{B_j(t)}\).

## 3. Three actual partial-support rows and their conjugate rows

In \(1/U<t<1/L\), the inner clear term in (1) is entirely inactive (since \(\rho/L=1/U\)); the outer clear term is active on \(L<s<1/t<U\). Changing variables \(y=ts\) in that physical active integral gives
\[
 \sum_j B_j(t)R_{1j}(t)=0,\quad R_{1j}(t)=\Psi_j(tL).
\]
This identity holds by analytic continuation into a punctured neighborhood of \(t=0\), without assigning a physical outer field at these fictitious continued limits. More explicitly its sum is analytic for \(0<t<1/L\) and meromorphic on a disk about 0, and vanishes on a nonempty subinterval.

In \(\rho/U<t<1/U\), the outer clear term is now fully active and the inner clear term partial on \(L<s<\rho/t<U\). Changing variables exactly (including the factor \(\rho^{j+3}\) from the \(\rho^2\) optical weight and the \(ds\,s^j\) scale), and using \(L/\rho=U\), the summed field row is \(R_1+R_2\), where
\[
 R_{2j}(t)=(\rho^{j+3}-1)\Psi_j(tU).
\]
The first row has already been determined zero by continuation, so the second is zero on this interval and hence as a germ near \(t=0\). In \(0<t<\rho/U\) both clear terms are fully active, with row \(R_1+R_2-R_3\), where
\[
 R_{3j}(t)=\rho^{j+3}\Psi_j(tU/\rho).
\]
Thus all three \(R_i\) are homogeneous null rows for \(B(t)\) in a sufficiently small punctured disk at zero; every interval used was a true physical partial- or full-support interval from (1).

For small real \(t>0\), evaluating these analytic null identities at \(-t\) and conjugating gives three further null rows \(R_{ij}^-(t)=(-1)^{j+1}R_{ij}(-t)\); all row coefficients are real there. This is the real-source Fourier symmetry of the same unknown coefficients, not independent hypothetical spectral measurements. We will use \(R_1,R_1^-,R_2,R_2^-\) and a combination of the positive rows.

## 4. Uniform local rank for the six-column test, hence exact full-source injection through degree 5

Let \(m_j=\int_L^U s^jds=(U^{j+1}-L^{j+1})/(j+1)\), and set \(M_j(t)=m_j t^{j+1}\). The entire unweighted row in §2 is \(\sum_j M_j B_j=0\). At positive small \(t\), form the further null row
\[
 S_j(t)=R_{3j}-R_{1j}-R_{2j}+(1+\rho^2)M_j(t).
\]
The constants in (2) cancel. Using \(L=\rho U\), the coefficient of \(t^{j+1}\) in \(R_3-R_1-R_2\) is \(-(1+\rho^2)m_j\), and the coefficient of \(t^{j+2}\) is \(c(1+\rho)m_{j+1}\). In detail the latter numerator divided by \(j+2\) is
\[
 \frac{c}{j+2}
 \left[\rho^{j+3}(U/\rho)^{j+2}
        -L^{j+2}-(\rho^{j+3}-1)U^{j+2}\right]
 =c(1+\rho)m_{j+1}.
\]
The first coefficient is the same calculation with exponent \(j+1\) and minus sign. Consequently
\[
 S_j(t)=c(1+\rho)m_{j+1}t^{j+2}+O(t^{j+4}).
\]
Use the scaled null rows \(M/t\) and
\[
 \widetilde S_j(t)=t^{-3}\left[S_j(t)-
                             S_0(t)\frac{M_j(t)}{M_0(t)}\right].
\tag{3}
\]
Here \(M_0=m_0t\ne0\). For column \(j=0\), \(\widetilde S_0(t)=0\) identically. As \(t\downarrow0\), \(M/t\) tends to a nonzero vector supported on column \(j=0\), and \(\widetilde S\) tends to a nonzero vector supported on column \(j=1\), with that entry
\[
 c(1+\rho)(m_2-m_1^2/m_0)>0
\]
by strict positive variance on the nondegenerate interval. Each higher column tends to zero by the displayed expansion. These are exact row operations on homogeneous nulls for every sufficiently small \(t>0\).

Consider \(D=5\). The other four rows \(R_1,R_1^-,R_2,R_2^-\) converge respectively to rows with entries
\[
 C_j,\quad (-1)^{j+1}C_j,\quad
 (\rho^{j+3}-1)C_j,\quad (-1)^{j+1}(\rho^{j+3}-1)C_j.
\]
Together with the two separately pivoted columns 0 and 1 above, the limit \(6\times6\) row matrix is nonsingular: restrict the four rows to columns \(2,3,4,5\); sum and difference each conjugate pair to obtain independent even- and odd-parity blocks, each of size two. In each block the two rows are \((C_j)\) and \(((\rho^{j+3}-1)C_j)\) at two distinct \(j\), hence independent since \(0<\rho<1\) and \(C_j>0\). Continuity gives a nonsingular exact row matrix for all sufficiently small positive real \(t\), with parameters fixed. Thus \(B_j(t)=0\) for every \(j\) there, so \(A_j(t)=0\) there, and each entire \(A_j\) is identically zero. This works identically for all directions \(e\), giving identically zero Fourier transform of each real spatial coefficient; their signed measures are therefore zero. For \(D<5\) append identically zero higher coefficients and use the same rank proof.

**Conclusion:** this fixed uniform-spectrum polynomial morphology class of degree at most five has exact *full conditional source injection* at touching, hence identifies the selected cubic covariance/shear. This proof uses the continuations of exact raw laws only; it establishes no noisy stability exponent, conditioned numerical constants, independent observations at analytic continuations, or claim outside touching.

## 5. Explicit finite spectral degree cap for a genuine touching cubic alias

The independently verified contact Green-flux alias applies after choosing any valid normalized local annihilator with nonzero leading DC coefficient and \(s^3\in\ker\mathcal L_0\). To make the spectral polynomial degree finite and explicit, choose a slightly smaller denominator multiplier than in the uniform-in-obstruction moving-source proof. Put \(z=r^2\), \(\ell=(1-\rho)/2,\ v=(1+\rho)/2\), \(b_e=1-zs^2/e^2\) for the list \(e=(1,\rho,\ell,v)\), retaining repeated factors if ratios coincide. The three branch columns are
\[
 g_o=b_1^{1/2},\quad g_i=b_\rho^{1/2},\quad
 g_c=s^{-1}(b_\ell b_v)^{1/2}.
\]
With the held normalized Wronskian \(D_z\psi=\det\mathrm{Wr}(g_o,g_i,g_c,\psi)/(z g_o g_i g_c)\), use
\[
 K(s,z)=s^3\prod_{e=(1,\rho,\ell,v)} b_e^3 .
\]
This clears the denominators of all four coefficient functions of the third-order normalized Wronskian *before* its common \(z\)-factor is divided out: for either clear branch, \(g^{(a)}/g\) has denominator dividing \(b_e^a\); for the cross branch it divides \(s^a b_\ell^a b_v^a\). Induction with logarithmic differentiation proves these statements for \(0\le a\le3\). Each determinant product uses one entry from each of the three branch columns, so the displayed \(K\) suffices, including coinciding edge factors. At \(z=0\) the two clear columns coincide; after clearing denominators the coefficient numerators are polynomials in \(s,z\) with common factor \(z\), removable algebraically. This yields the polynomial coefficient operator \(K D_z\). Multiplying by the held edge factor \(\prod_e(zs^2-e^2)^5\) and composing on the right with \(D_s\) gives the order-four \(\mathcal L_z=\sum_{j=1}^4 c_j(s,z)D_s^j\). It satisfies exactly the old physical weak cutoff proof (any residual supported on a transition, of order at most four, is killed by the fifth powers). Since \(K(s,0)=s^3>0\) and the DC normalized monomial Wronskian is nonzero, the held \(c_4(s,0)\ne0\) and \(\ker\mathcal L_0=\operatorname{span}(1,s,s^3,\log s)\) hold.

A degree bound taking account of differentiated columns is useful. For fixed nonzero \(z\), as \(s\) tends to infinity off the finitely many poles, the rational normalized derivatives \(g^{(a)}/g\) are \(O(s^{-a})\) (logarithmic derivative \(O(1/s)\), differentiate the rational expansion inductively). The coefficient of \(D_s^m\psi,\ 0\le m\le3\), in the normalized Wronskian is a sum of products with branch derivative orders exactly \(\{0,1,2,3\}\setminus\{m\}\), hence is \(O(s^{-(6-m)})\) for fixed nonzero \(z\). The factor \(K\) has \(s\)-degree \(27\); the edge multiplier adds \(40\). Thus the polynomial \(D_s^m\) coefficient before right composition has \(s\)-degree at most \(61+m\). The argument bounds the degree for every fixed nonzero \(z\) and hence identically in the joint polynomial: a coefficient of any higher \(s\)-power, polynomial in \(z\), would vanish for all these \(z\). After composition the \(c_j\) have degree at most \(60+j\).

For the contact alias use exactly the accepted rational Green boundary rows and first four endpoint jets of \(b\) from optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md, with this valid \(\mathcal L_z\). Clearing the finitely many rational endpoint jet denominators by a common polynomial in \(z\) normalized to 1 at DC, Hermite interpolation gives \(b(s,z)\) polynomial in \(s\) of degree at most seven. Thus
\[
 F=\mathcal L_z^*b=\sum_{j=1}^4 (-D_s)^j(c_j b)
\]
has \(s\)-degree at most
\[
 \max_j\{(60+j)+7-j\}=67
\]
as well as finite \(z\)-degree. Its spectral coefficient functions are real polynomials in \(s\). The unchanged Green identity and endpoint-row construction gives the exact same optical null at touching and the nonzero cubic target row \(\int s^3F(s,0)ds=54(\rho^{-2}-1)(1+\rho^{-1})/(UL)>0\), with no spectral atoms. With uniform \(q\), the actual positive compact spin-lift profiles are therefore polynomials in \(s\) of degree at most 67. The small positive amplitude maintains per-color flux/positivity/selected covariance reserve; their complete raw law is identical and their selected true cubic covariance/shear differs. The upper degree bound is an explicit conservative cap for this one construction, not a lower bound on all possible aliases. For the optional finite endpoint derivative restriction of order \(M\), the same degree calculation with the higher Hermite interpolant would give at most \(69+2M\); no need for this restriction here.

## 6. Exact bracket, and what remains open

In the described uniform-spectrum structural model, with compatible reserve for the positive alias, degree \(\le5\) is sufficient for full source injection, while degree \(\le67\) already admits actual different-cubic-target equal laws. Thus if one defines the least degree for a genuine cubic alias in this class, it lies in the integer bracket \(6\le D_{\min}\le67\). This is not a proof that any intermediate degree is sufficient or insufficient, nor a claim of a minimum degree for full-source noninjectivity versus target ambiguity (the lower witness changes the target; the upper is stronger full-source injection). The proof does not require numerical rank tests or new optical evaluations and leaves the broad-source threshold intact.
