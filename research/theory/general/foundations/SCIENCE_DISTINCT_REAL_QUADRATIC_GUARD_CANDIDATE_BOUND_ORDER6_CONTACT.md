**New recovery-stage document, independently statically audited; not an original historical byte stream.** Specified real distinct quadratic guard locus: exact polynomial degree≤5/≤7 and Bezout bound at most35 normalized candidates for joint order-four/five zero; exact order-six test and finite order≤676 contact/gcd decision using frequency degree≤26. Candidates not evaluated, no actual alias or universal shear classification.

# Distinct-real guard exceptions: at most 35 exact polynomial candidates and a finite contact test

Analytic follow-on pending independent audit. Keep the same ideal registered Airy square, positive compact reciprocal band \([l,u]\), known \(d(s)=(s^2,s^4)\), affine physical HIT tag, actual true pooled MISS, compact normalized polynomial source and **effective optical-q aggregate** shear. The known q here is a positive quadratic on the band with distinct real exterior roots \(\alpha<\beta\). Exact incident shear failure at D24 for real roots is a separate result. Prior two-arc proof gave possible isolated order-five zeros but did not exclude all or prove any same-law effective shear alias at them. This donor gives an explicit uniform bound on the number of possible candidates (up to immaterial q scale), an exact order-six test, and a finite deterministic symbolic stop at each. No solver, polynomial root evaluator, or numerical optics was used.

## 1. Equations for isolated spectral candidates and degree count

Set \(p=\alpha+\beta,\ r=\alpha\beta\) (neither denotes a pixel pitch here), and let \(E\) return the two monomial coefficients of remainder modulo \(v(s)=s^2-ps+r\). In the distinct-root region this is equivalent up to an invertible linear map to evaluating at \(\alpha,\beta\). Put
\[
B_8=[(s-l)(s-u)]^4,\quad L_j=(s^jB_8)^{(4)},\quad
T_j=8s(s^jB_8)'''+12(s^jB_8)'',\quad c=4(l+u).
\]
Define the following two real polynomials in \(p,r\) with fixed band parameters:
\[
F(p,r)=\det[E(L_0),E(L_2+cL_1)],
\]
\[
\Gamma(p,r)=\det[E(T_0),E(L_2+cL_1)]+\det[E(L_0),E(T_2+cT_1)] .
\]
All known positive distinct-real guard-zero weights solve \(F=0\); the order-five graph fails exactly when also \(\Gamma=0\). In the root-value basis scaling both determinants by a common nonzero factor gives the same zero conditions as in the order-five proof.

For \(0\le a<b\),
\[
\det[E(s^a),E(s^b)]
  =r^a A_{b-a}(p,r),\qquad
A_n=(\beta^n-\alpha^n)/(\beta-\alpha),\quad
A_0=0,\ A_1=1,\ A_n=pA_{n-1}-rA_{n-2}.
\]
Thus the determinant of the remainders of two fixed polynomials of respective degrees i,j has ordinary total degree at most \(\max(i,j)-1\) in \(p,r\): each monomial wedge has degree at most \(a+(b-a-1)=b-1\). Therefore \(\deg F\le5\) and \(\deg\Gamma\le7\). These bounds do not rely on floating expansion or abstract high-degree elimination.

At any physical guard-zero point, \(F\) is smooth. Indeed the positive-weight two-column pivot \(\Delta_1=\det[E(L_0),E(L_1)]\) is nonzero. If \(\Sigma\) is the root sum of the monic orthogonal \(P_4^q\), comparing the next spectral coefficient after the leading one gives
\[
F=\Delta_1\,\frac{(10)_{\underline4}}{(9)_{\underline4}}\,[p+\Sigma].
\]
This follows by writing \(L_2-(\Delta_2/\Delta_1)L_1-\lambda L_0\) as a known monic multiple of \(vP_4^q\) and comparing its \(s^5\) term. The derivative of \(p+\Sigma\) in \(\alpha\), holding \(\beta\) fixed, is strictly positive by the proved orthogonal-root monotonicity; the root-to-\((p,r)\) coordinate change has nonzero Jacobian for distinct roots. Thus each physical point lies on a unique simple local factor of \(F\). If that factor also divided \(\Gamma\), \(\Gamma\) would vanish identically along a local physical guard arc and hence the whole connected analytic arc. The independent endpoint/far-end sign proof rules this out on both arcs. Therefore no physical candidate lies on a shared global polynomial factor of \(F,\Gamma\).

Remove their polynomial gcd over \(\mathbb C[p,r]\). The possible physical pairs still lie among the common zeros of the resulting relatively prime degree-\(\le5,\le7\) polynomials, so ordinary plane Bézout bounds their number by **35 distinct candidate (p,r) weights**, over both real arcs combined. A candidate set may be empty. If desired the physical sign filter consists of \(p^2>4r\), two real exterior roots \(<l\) or straddling \(I\), and \(p+\Sigma=0\); roots to the right cannot satisfy it. The interval \(p\in(-4u,-4l)\) at a guard zero follows directly from the four interior orthogonal roots. This is a finite, explicit restriction on the possible order-five failures, not a claim that all 35 occur.

## 2. Exact order-six test on any surviving candidate

For this subsection use the value remainder \(E=(\mathrm{ev}_\alpha,\mathrm{ev}_\beta)\) and the notation of the previous graph expansions. Determinants of two such columns are denoted \(W(A,B)\). Let \(w=k_1^2+k_2^2\), \(g=2+3ws^2\), \(\phi=k\cdot d(s)\), \(x=k_1\), and \(k_2=h(x)=O(x^3)\) the simple graph of the first remainder determinant \(\alpha_X\). Keep the known \(Z(w)\) and \(J(k)\). Define
\[
D_j(k)=\det[E(P_0),E(\mathcal T_k[B_8s^j/g^2])],\quad D_j(0)=\Delta_j,\quad
D_j(x,h(x))=\Delta_j-i x\Theta_j+x^2\Upsilon_j+O(x^3),
\]
using \(\Delta_j=W(L_0,L_j)\), \(\Theta_j=W(T_0,L_j)+W(L_0,T_j)\). For \(b_j=B_8s^j\) set
\[
S_j=22b_j''+2s b_j'''-s^2 b_j''''-48s^2 b_j''-96s b_j'-24b_j .
\]
An explicit useful coefficient is
\[
\Upsilon_j=\tfrac12 W(S_0,L_j)+W(L_0,S_j/2-3L_{j+2})-W(T_0,T_j).
\]
To verify this, along the graph \(w=x^2+O(x^6),\ \phi=xs^2+O(x^3)\). The order-\(w\) primitive adjoint adds \(22b''+2s b'''-s^2b''''\). The order-\(x^2\) term of \(2 e^{ixs^2}\partial_s^4[e^{-ixs^2}b]\) is \(-48s^2 b''-96s b'-24b\); expand the conjugated derivative \(\partial_s-2ixs\). Finally \(g^{-2}=1/4-(3/4)ws^2+O(w^2)\). These give \(P_0=2(L_0-ixT_0+x^2 S_0/2)+O(x^3)\) and the second column \(\tfrac12[L_j-ixT_j+x^2(S_j/2-3L_{j+2})]+O(x^3)\), proving the formula without any threshold differentiation in actual observed coordinates.

For the exact graph refinement put \(J=-9w^2/2+\lambda\), \(\lambda=O(w^3)\) along the graph. The spectral basis identity \(P_0=4\mathcal T_k(B_8/g^2)+12w\mathcal T_k(B_8s^2/g^2)+9w^2\mathcal T_k(B_8s^4/g^2)\) gives \(D_0=-3wD_2-(9/4)w^2D_4\) for these local determinants. The first graph equation from \(X=P_V/D_0^{\rm clear}\) then reads
\[
\lambda (D_1/3+wD_3/2)
  =w^3[(Z/2)D_2+(3/2)D_3+(3/4)w ZD_4].
\]
In particular \(\lambda/w^3\to\lambda_6=(3 Z_0\Delta_2+9\Delta_3)/(2\Delta_1)\), \(Z_0=6(l+u)\). The second column's determinant after subtracting \(wP_0/4\) obeys
\[
\alpha_Y=-\tfrac34w^2[D_2+(2Z/3)D_1]
  -\lambda D_2/2-\tfrac34 w^3 ZD_3+\tfrac98 w^3 D_4-\tfrac34 w\lambda D_4 .
\]
On a candidate both \(F=0,\Gamma=0\) have killed orders four and five. With \(Z_1=Z'(0)=-9(l^3+u^3)\), the next exact coefficient is
\[
[x^6]\alpha_Y(x,h(x))
 =-\tfrac34\big[\Upsilon_2+c\Upsilon_1+(2/3)Z_1\Delta_1\big]
  -\tfrac12\lambda_6\Delta_2-\tfrac34 Z_0\Delta_3+\tfrac98\Delta_4 .
\]
If it is nonzero, that weight identifies effective shear at D24. The formula deliberately does **not** assert a sign, nor say that zero yields an alias. It is a low-order symbolic decision available before a full gcd. Known normalization factors removed from the graph columns are units near zero and cannot alter this first nonzero order.

## 3. Fixed finite contact fallback; no guessed universal exclusion

Use the **polynomial** graph determinants \(\alpha_X^{\rm poly}=\det[E(P_0),E(P_V)]\) and \(\alpha_Y^{\rm poly}=\det[E(P_0),E(P_2)]\). Multiplication by or removal of the earlier \(D_0^{\rm clear}\) is a unit at zero; subtracting a multiple of \(P_0\) does not affect the determinant. Their \(k\)-degrees are at most 26. Indeed \(P_0=\mathcal T_k B_8\) has degree \(\le10\): primitive coefficients have \(k\)-degree at most 6 and at most four phase derivatives add degree one each. The cleared numerators of the rational tests for \(P_T,P_V\) have \(k\)-degree \(\le10\), denominator \(g^2\) has degree 4, so along generic \(k\)-scaling their test degrees are \(\le6\) (s-differentiation does not raise that scaling degree); after transpose their polynomial degrees are \(\le16\). Finally \(P_2=(P_T-D_0^{\rm clear}JP_0/12)/w\) with \(D_0^{\rm clear}J\) degree \(\le8\) and the denominator homogeneous degree 2 gives \(\deg_kP_2\le16\). These are scaling/degree bounds for polynomials after known cancellation, not estimates of physical magnitude.

The simple graph of \(\alpha_X^{\rm poly}\) is the local branch of one irreducible factor \(f\) of degree \(\le26\). If \(f\nmid\alpha_Y^{\rm poly}\), plane Bézout bounds their local intersection multiplicity by \(26^2=676\), and smoothness gives that this multiplicity is exactly the finite order of \(\alpha_Y^{\rm poly}\) restricted to the graph. Thus if all Taylor coefficients through order 676 vanish, the shared factor condition holds (also immediate if \(\alpha_Y^{\rm poly}\equiv0\)); otherwise a nonzero coefficient up to that order disproves it. The earlier exact module/gcd lemma supplies the precise implications: nonshared factor implies effective D24 target identification; shared factor gives an exact normalized compact D24 effective shear alias via divided cofactor and a positive-baseline perturbation. No actual contact coefficients of a surviving q were evaluated in this donor.

For a compact known q set excluding determined shared-factor weights and equipped with stable nonzero graph coefficient margins, the previous quantitative Taylor comparison may use the appropriate fixed order, including order six where certified. This note gives no quantitative margin on unevaluated candidates and no optical consequence for a finite or broadened matching phase experiment. The main contribution is the bounded exceptional set and finite exact decision mechanics, not a universal distinct-root result.

No runs, data, searches, or repository edits.
