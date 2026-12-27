> Archived author-only research source; independently audited statically where paired audit is provided. Candidate wording retained as historical provenance. No new run or instrument validation.

# Actual mixed-overlap field adds a monodromy moment: touching spectral degree at most six is identifiable

**New exact analytical candidate for independent audit.** This strengthens the earlier degree-at-most-five full-source injection result within the same structural polynomial morphology class. It does not exhibit a first alias at any specific unknown intermediate degree, change the broad-source touching theorem, or supply noisy monodromy observations, rates, computations or real-instrument claims.

## 1. Fixed model, inherited actual clear-sum rows

Fix known normalized hard annulus with \(0<\rho<1\), \(0<L<U\), touching \(L=\rho U\), uniform positive reciprocal outer-cutoff spectrum \(q=1/(U-L)\), zero phase and unit efficiency. The conditional unit sky laws (post-shear, pre-optical) are TV-valued real polynomials in \(s\) of degree at most six and share bounded compact spatial support. The selected true target is the normalized cubic \(\tau=A s^3\); all exact-source identification statements use the actual complete untagged true square HIT/MISS law on a nonempty real open two-dimensional pose patch.

For equal-law worlds, write their conditional Fourier difference on a fixed real unit direction \(e\)
\[
 \Phi_s(t)=\sum_{j=0}^{6} A_j(t)s^j,\qquad
 B_j(t)=t^{-j-1} A_j(t).
\]
The real signed compact coefficient measures give entire \(A_j\), with \(A_j(-t)=\overline{A_j(t)}\) for real \(t\); \(B_j\) is meromorphic with possible pole only at zero. The known constant \(q\) can be dropped from homogeneous identities.

The independently verified degree-five proof (optics_annular_touching_cubic_polynomial_spectral_prior_degree5_identification_degree67_alias_bracket_20261223.md) gives the following exact null rows for this same \(B(t)\) for small \(t>0\), with no upper bound of five needed to derive the rows. Set \(\Psi_j(x)=\int_x^1 y^jH_c(y)dy\) from the true clear partial interval with its central analytic continuation, \(C_j=\Psi_j(0)>0\), \(m_j=\int_L^U s^jds\), and
\[
 R_{1j}=\Psi_j(tL),\quad
 R_{2j}=(\rho^{j+3}-1)\Psi_j(tU),\quad
 R_{3j}=\rho^{j+3}\Psi_j(tU/\rho),\quad
 M_j=m_jt^{j+1}.
\]
These three \(R_i\) come from the actual summed-clear field on its three physical intervals and analytic continuation, after elimination of the cross component as in the accepted hidden-clear proof. \(M\) is the zero entire unweighted source row. The real-source symmetry plus meromorphic identity gives corresponding null rows \(R_{ij}^-(t)=(-1)^{j+1}R_{ij}(-t)\) using the real central analytic \(\Psi_j\); no independent sign measurements are invented. Write \(c=4/\pi\). The known clear Taylor expansion and \(L=\rho U\) give the actual combination
\[
 S_j(t)=R_{3j}-R_{1j}-R_{2j}+(1+\rho^2)M_j
       = c(1+\rho)m_{j+1}t^{j+2}+O(t^{j+4})
\tag{1}
\]
as in the inherited proof. Thus \(M\), \(S/t\), and \(R_1,R_1^-,R_2,R_2^-\) are six exact null rows for positive small \(t\). The original argument used the first two to pivot columns 0,1; here the true mixed-overlap field supplies a third low-column moment.

## 2. Infer the actual mixed field, then use a genuine partial interval

The full normalized annular OTF obeys
\[
 (1-\rho^2)H_\rho(y)
  =H_c(y)+\rho^2H_c(y/\rho)-2C_\rho(y),
\]
where \(C_\rho(y)=A_{1,\rho}(2y)/\pi\) is the actual mixed disk overlap, saturated at \(\rho^2\) for \(y\le\ell=(1-\rho)/2\), extinct for \(y\ge u=(1+\rho)/2\). Exact full annular raw equality yields equality of the whole annular Fourier field by compact frequency support and exact square factor removal on its dense nonzero set. The same actual laws also give equality of the true physical summed clear field on every real radius by the already audited signed-germ clear reduction, independent of whether its two supports touch. Subtract these equal physical fields to obtain
\[
 \int_L^U C_\rho(rs)\Phi_s(r)\,ds=0\quad\hbox{for every real }r>0.
\tag{2}
\]
In particular the genuine real interval
\[
 \max(u/U,\ell/L)<r<u/L
\]
is nonempty (strictly \(u/U<u/L\) and \(\ell/L<u/L\)). Here \(r s\) starts strictly above the saturated region at \(L\), and ends above the extinct boundary at \(U\). Thus precisely the mixed partial overlap contributes on \(L<s<u/r\), and other colors contribute zero. Define its physical partial-overlap primitive
\[
 \Xi_j(x)=\int_x^u y^j C_\rho(y)\,dy,\qquad \ell<x<u .
\]
Changing variables \(y=rs\) in the *actual* integral (2) gives a zero analytic ray row on this interval:
\[
 \sum_{j=0}^{6}B_j(t)\Xi_j(Lt)=0 .
\tag{3}
\]
The \(\Xi_j\) are analytic germs at every interior point of \((\ell,u)\). We use (3) as an exact analytic identity, not as a measured continued mixed field at an inactive physical branch.

## 3. Local logarithmic monodromy of the actual mixed primitive

In the true partial region the geometric chord derivative is
\[
 C_\rho'(x)=-\frac4{\pi x}
       \sqrt{(u^2-x^2)(x^2-\ell^2)}.
\tag{4}
\]
The branch is positive inside the square root on \((\ell,u)\), with the indicated real negative derivative. Continue this analytic germ along one fixed complex path into a small punctured disk \(0<|x|<\ell\), avoiding the branch points \(\pm\ell,\pm u\) and zero; for example bypass the positive \(\ell\) threshold in the open upper half-plane. The polynomial inside the square root is nonzero throughout a disk about zero, so the continued square-root branch in that disk is holomorphic with nonzero value \(\pm i u\ell\) at zero. Thus (4) has a nonzero simple-pole residue \(\kappa=\mp 4i u\ell/\pi\). Integrating locally, the same continued primitive branch has
\[
 C_{\rm an}(x)=\kappa\log x+H_0(x),
\]
where \(H_0\) is holomorphic at zero (a branch-dependent additive constant is absorbed into \(H_0\)); use a chosen local logarithm. This is an analytic continuation of the partial branch only, **not** the constant saturated physical overlap at these real radii.

Since the continued \(\Xi_j'(x)=-x^j C_{\rm an}(x)\) and \(j\) is a nonnegative integer, its local expression is
\[
 \Xi_{j,\rm an}(x)=K_j
 -\kappa x^{j+1}\left(\frac{\log x}{j+1}-\frac1{(j+1)^2}\right)
 -\int_0^x y^j H_0(y)\,dy ,
\]
with a branch-fixed constant \(K_j\). This explicitly integrates the logarithmic part; the remaining terms are holomorphic at zero. One positive turn around zero in this punctured disk therefore changes the continuation by exactly
\[
 \Delta\Xi_j(x)=-\frac{2\pi i\kappa}{j+1}x^{j+1}.
\tag{5}
\]
There is no additional constant monodromy: the local expression is a holomorphic function plus the displayed single logarithm coefficient, and its holomorphic part is single-valued on the disk.

Continue (3) along the corresponding path in the \(t\)-plane with argument \(x=Lt\). The functions \(B_j(t)\) are single-valued meromorphic; no poles are crossed except avoided \(t=0\). Identity (3) is zero on the entire continued germ by analytic uniqueness, and remains zero after a single local loop around zero. Subtract the two zero branches and use (5), dividing by the known common nonzero factor \(-2\pi i\kappa\). This gives the **additional exact null row**
\[
 \sum_{j=0}^6 U_j(t) B_j(t)=0,\qquad
 U_j(t)=u_j t^{j+1},\quad u_j=\frac{L^{j+1}}{j+1}=\int_0^L s^j\,ds.
\tag{6}
\]
The integral over \([0,L]\) in the row coefficient is an algebraic moment arising from a local monodromy, not a claim about light or profiles below the physically admitted band. All original observations are actual real-frequency fields obtained from the raw square law; the analytic uniqueness step has no proposed stability under noise.

## 4. Three low-column pivots plus the four known parity rows

The three known null rows \(M,U,S/t\) have entries \(t^{j+1}\) times a continuous coefficient matrix, with limiting entries on columns \(j=0,1,2\)
\[
 \begin{pmatrix}
 m_j\\ u_j\\ c(1+\rho)m_{j+1}
 \end{pmatrix}_{j=0,1,2}.
\tag{7}
\]
This matrix is nonsingular. To prove it without any numerical determinant, suppose a real polynomial \(p\) of degree at most two is annihilated by the three corresponding row functionals. Then \(\int_L^U p=\int_L^U sp=0\) and \(\int_0^L p=0\). A nonzero real polynomial with the first two zero conditions must have at least two sign changes strictly inside \((L,U)\): if no sign change, the first integral cannot vanish; if one sign change at \(v\), the sign of \((s-v)p(s)\) is constant and not identically zero, contradicting the two first integrals. Since its degree is at most two, it has exactly two distinct roots in this interval, and no root in \([0,L]\). Its integral over \([0,L]\) then cannot vanish, contradiction. Thus the only real null vector of (7) is zero, and since its entries are real it is nonsingular over the complex numbers too.

For each small positive \(t\), let \(Q(t)\) be the three-row coefficient matrix on columns \(0,1,2\) obtained by dividing those column entries of \(M,U,S/t\) by their corresponding \(t^{j+1}\). By (1) and (7), \(Q(t)\to Q(0)\) invertible, so its inverse exists and is uniformly bounded for sufficiently small \(t\) with fixed parameters. Multiply the three null rows by \(Q(t)^{-1}\), then divide their rows respectively by \(t,t^2,t^3\). The first three columns become the identity exactly; all higher columns tend to zero, because their original entries are \(O(t^{j+1})\) and the largest subsequent division is \(t^{-3}\). This gives three exact null rows whose limits pivot columns 0,1,2.

Retain the other four null rows \(R_1,R_1^-,R_2,R_2^-\) from the audited clear proof. Their limits have entries
\[
 C_j,\quad (-1)^{j+1}C_j,\quad
 (\rho^{j+3}-1)C_j,\quad
 (-1)^{j+1}(\rho^{j+3}-1)C_j.
\]
Restricted to columns \(j=3,4,5,6\), they are linearly independent: sum and difference the pairs to split into the two odd columns \(3,5\) and two even columns \(4,6\), and the two coefficients \(\rho^{j+3}-1\) are distinct in each block with \(C_j>0\). Together with the three exact low-column pivots the limiting seven-column row matrix is nonsingular. Thus the actual row matrix is nonsingular for all sufficiently small positive \(t\).

Since all seven rows are exact homogeneous null identities, \(B_j(t)=0\) for every \(j\) on this small positive interval; analyticity gives \(A_j\equiv0\) on the ray. Apply for every real unit direction \(e\); every spatial coefficient measure has zero Fourier transform and is therefore zero. Lower spectral degrees are included by appending identically zero higher coefficients. This proves **full conditional-source injection through degree six**, and in particular cubic covariance identification, at the fixed known touching annular model with uniform spectrum and genuine actual full annular fields.

## 5. Scope and remaining degree question

The new row genuinely uses the actual mixed-overlap information: equality of the physical summed-clear field alone supplied the preceding six rows but not the logarithmic row (6). The proof does not rely on subjective minimum-rank arguments from those six rows. For the fixed benchmark \(\rho=1/2,[L,U]=[1,2]\) the independently verified degree-35 positive cubic alias cap from the reduced-edge-multiplier recipe is a separate upper ceiling; together, if there is a least polynomial degree of a physical different-cubic-target alias under compatible support/positivity reserves, the bracket is now \(7\le D_{\min}\le35\) subject to audit of this new lower endpoint. No assertion of an actual alias at degree seven, of the minimum degree or complete target classification, or of a corresponding stable finite-count continuation through logarithmic cuts. The broad unrestricted touching alias and the frozen executed illustration remain unchanged. No computation or search was performed.
