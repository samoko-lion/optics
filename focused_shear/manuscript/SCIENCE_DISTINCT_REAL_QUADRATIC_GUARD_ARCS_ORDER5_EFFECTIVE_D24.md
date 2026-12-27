**New recovery-stage document, independently statically audited; not an original historical byte stream.** Fixed known positive quadratic q with distinct real roots outside the physical band: order-four guard-zero consists of two analytic arcs; order-five pivot nonzero near every end, hence at most finitely many isolated unresolved root pairs up to scale. Effective target through D24 elsewhere and first failure D25. No claim unresolved pairs exist or alias; incident D24 still fails; compact separated excluding unresolved sufficient modulus only.

# Distinct real roots: effective D24 survives on both guard-zero arcs outside finitely many possible exceptions

Analytic donor pending independent audit. Fixed known clear Airy \(1/s\), \(I=[l,u]\subset(0,\infty)\), actual registered square and open translation patch, \(d(s)=(s^2,s^4)\), one affine physical HIT tag and true pooled MISS, same positive compact normalized polynomial conditionals, and effective **optical-q aggregate** shear with intrinsic positive scalar covariance. Here q is a known positive real quadratic on I with **distinct real roots** \(\alpha<\beta\), both strictly outside \(I\). Its overall known positive physical throughput is bounded/nonzero as appropriate; changing the polynomial by a nonzero factor to make it positive on the band does not affect the exact constraint. The fixed uniform-incident target already fails at degree 24 for every real-root q and is not the target here.

The prior order-four graph guard identifies effective shear through degree 24 away from guard zero; effective failure at degree 25 is already explicit for every q. We show that the distinct-real **guard-zero** locus has exactly two analytic arcs (up to positive normalization), and the order-five graph pivot is nonzero except possibly at a finite set of isolated members of these arcs. This leaves those isolated members unresolved (a higher-order pivot or exact gcd could still identify); it does not assert existence or absence of such members or a true effective alias at any of them. We prove compact stability on the remaining closed subsets. No runs or numerical values.

## 1. The repeated-root order-five calculation extends to values at distinct roots

Use the same \(B_8=[(s-l)(s-u)]^4,\ L_j=(s^jB_8)^{(4)}\), clear Airy polynomial module \(P_0,P_V,P_2\), and local graph notation from the repeated-root proof. Now \(E(p)=(p(\alpha),p(\beta))\), and \(\Delta_j=\det(E(L_0),E(L_j))\). The independent \(\Delta_1\ne0\) proof holds for distinct roots. The guard is zero exactly when \(\Delta_2+c\,\Delta_1=0,\ c=4(l+u)\). This gives one scalar \(b\) for which
\[
U(s)=B_8(s)(s^2+c s+b),\qquad
U''''(\alpha)=U''''(\beta)=0 .
\]
In fact \(b=-(L_2(\beta)+cL_1(\beta))/L_0(\beta)\), and the value at \(\alpha\) then vanishes by the guard and \(L_0(\beta)\ne0\).

The refined graph expansion in the repeated-root proof uses only that \(E\) is a fixed two-row value/remainder map analytic in frequency and \(\Delta_1\ne0\), so it applies unchanged with E now the two values. Explicitly \(k_2=h(x)=O(x^3)\), \(x=k_1\), and \(J=-(9/2)w^2+O(x^6)\) because the constant input in the first extra is parallel to the plain test up to \(O(w)\), not just \(O(x)\). On that graph the other remainder determinant is
\[
\alpha_Y(h(x),x)=\frac{3i}{4}\,\Theta\,x^5+O(x^6),\qquad
\Theta=\det[E(L_0),E(8sU'''+12U'')].
\]
For the notation \(\alpha_Y(h(x),x)\) the pair means \(k_1=x,k_2=h(x)\). The linear phase term is \(-ix(8s p'''+12p'')\) in the conjugated transpose of an input p; combined with the guard-zero determinant this is exactly the same order-five output as before. In particular
\[
\Theta=L_0(\alpha)L_0(\beta)\,[H(\beta)-H(\alpha)],
\qquad
H(s)=\frac{8sU'''(s)+12U''(s)}{L_0(s)}.
\tag{1}
\]
Both external values of the monic-sign quartic \(L_0\) are positive. Nonzero \(\Theta\) proves no shared factor of the simple graph, and hence the effective tensor theorem at D24 by the previous gcd test.

Let \(P_4^q\) be monic q-orthogonal degree four with its simple interior roots \(\xi_i\). Since \(U''''\) is divisible by \((s-\alpha)(s-\beta)\) and is orthogonal to degree \(\le3\) under the unweighted measure, it is
\[
U''''(s)=(10)_{\underline4}(s-\alpha)(s-\beta)P_4^q(s).
\]
This holds also when the two-linear-factor product is negative on \(I\), since its negative is the positive q weight and the quotient is monic. The \(s^9\) term of \(U\) is zero, so the guard condition is equivalently
\[
\alpha+\beta+\Sigma(\alpha,\beta)=0,\qquad
\Sigma=\xi_1+\xi_2+\xi_3+\xi_4\in(4l,4u).
\tag{2}
\]
Conversely, under (2) the polynomial product on the right has leading and next \(s\) coefficients equal to those of \(L_2+cL_1\); their difference is degree at most 4 and unweighted-orthogonal to degree \(\le3\), hence a multiple of \(L_0\). It is then exactly \(U''''\) for a b and the guard vanishes. This establishes both directions, including the fact that there is no guard zero with both roots to the right.

## 2. The only possible guard-zero arcs

The orthogonal coefficients are analytic rational functions of \(\alpha,\beta\) in each exterior sign region (positive Gram). The root sum is analytic there, and locally remains analytic if q has only an endpoint zero and is positive on the open band. For \(\alpha<l\), the derivative in \(\alpha\) of \(\log q\) is \(-1/(s-\alpha)\), strictly increasing in s, regardless of which side \(\beta\) is on. Thus each orthogonal root increases strictly with \(\alpha\). This is the elementary differentiation of orthogonality proved for the repeated-root note: for \(p\) monic, root \(\xi\), \(g=p/(s-\xi)\), its derivative is the positive quotient of \(\int (s-\xi)g^2[\partial_\alpha\log q(s)-\partial_\alpha\log q(\xi)]q\,ds\) by \(\int g^2q\,ds\). The derivative in \(\alpha\) of the left side of (2) is consequently \(>1\), including at the relevant \(\beta=l,u\) endpoints by the same positive-interior proof.

**Both roots left.** The diagonal guard function \(2\beta+\Sigma(\beta,\beta)\) is strictly increasing, with limits negative at \(-\infty\) and positive at \(l\), so has one root \(\alpha_0<0\), the previously analyzed repeated-root guard zero. For any fixed \(\beta<l\), the left side of (2) tends negative as \(\alpha\to-\infty\), and increases with \(\alpha\) up to its diagonal value. Hence distinct ordered solutions occur exactly for \(\beta\in(\alpha_0,l)\) and are a unique analytic graph \(\alpha(\beta)<\alpha_0\). It extends analytically across the two parameter endpoints as a local algebraic Gram solution: at the diagonal weight it is positive, and at \(\beta=l\) the endpoint-zero q still has positive Gram. The nonzero derivative in \(\alpha\) gives the analytic implicit extension there. For the latter endpoint, boundedness and uniqueness of \(\alpha=-\beta-\Sigma\) give a finite limiting root \(<0\).

**Roots straddling the band.** For each \(\beta>u\), as \(\alpha\) increases from \(-\infty\) to \(l\), the left side of (2) goes from negative to positive and is strictly increasing. Exactly one analytic guard curve \(\alpha(\beta)<0\) results. It extends analytically through \(\beta=u\) by the same positive-interior endpoint Gram argument. Thus, up to the immaterial known positive q normalization, there are exactly two guard-zero arcs. This already excludes an arbitrary two-dimensional exceptional family.

## 3. Nonzero order-five pivot near all arc ends

At the **both-left diagonal limit** \((\alpha_0,\alpha_0)\), use the divided difference \([H(\beta)-H(\alpha)]/(\beta-\alpha)\), which tends \(H'(\alpha_0)>0\) by the positive repeated-root certificate and smooth parameter dependence of \(U\). Therefore the distinct cases sufficiently near this end pass.

At the **endpoint limits \(\beta=l\) and \(\beta=u\)** for the respective arcs, \(H(\beta)=0\), because \(U\) has order-four endpoint zeros. For \(s\in(\alpha,l)\), the displayed \(U''''\) is strictly negative: its two exterior-root factors have opposite signs and \(P_4^q(s)>0\) since all four of its roots lie inside the interval. Integrating back from the order-four zero at \(l\) gives \(U'''(\alpha)>0\), \(U''(\alpha)<0\). With \(\alpha<0\) this makes \(H(\alpha)<0\). Thus (1) is strictly positive at both endpoint limits and remains nonzero nearby.

At the **far straddling end**, put \(\beta=R\) and \(c_0=(l+u)/2\). Write \(B_R=-\alpha-R=\Sigma\in(4l,4u)\). The actual positive q on the band is proportional to
\[
(s+R+B_R)(R-s)=R(R+B_R)-B_Rs-s^2 .
\]
After its harmless constant normalization it converges uniformly to 1 with error \(O(R^{-2})\), uniformly on this bounded range of B. Fixed Gram inversion and simple-root continuity give \(B_R=4c_0+O(R^{-2})\). Using the value at \(R\) in the formula for \(b\), the leading ratio \(L_2/L_0=3s^2+O(s)\) gives \(b=-3R^2+O(R)\).

Here is the leading arithmetic without substituting any optical value. Put \(\mathfrak t_n=4n(n-1)(2n-1)\), the highest coefficient of \(8s(s^n)'''+12(s^n)''\). With \((8)_{\underline4}=1680\) and \(B_8=s^8-8c_0s^7+\cdots\),
\[
\frac{8s(s^j B_8)'''+12(s^jB_8)''}{L_0(s)}
 =\frac{\mathfrak t_{8+j}}{1680}s^{j+2}
  +\frac{c_0(4\mathfrak t_{8+j}-8\mathfrak t_{7+j})}{1680}s^{j+1}
  +O(s^j).
\]
Combine \(j=2\) plus \(8c_0\) times \(j=1\) plus b times \(j=0\), evaluating at \(R\) and \(-R-B_R\). The first two terms have degree-4 part with next coefficient \(4c_0\mathfrak t_{10}/1680\), so their difference at the two roots is \(-8c_0\mathfrak t_{10}R^3/1680+O(R^2)\). The b-term gives \(48c_0\mathfrak t_7 R^3/1680+O(R^2)\) since the squared-argument difference is \(-2 B_R R+O(1)\). Therefore
\[
H(R)-H(-R-B_R)
   =\frac{c_0(48\mathfrak t_7-8\mathfrak t_{10})}{1680}\,R^3+O(R^2)
   =\frac{1044}{35}c_0R^3+O(R^2)>0
\]
for sufficiently large R. This controls the unbounded end of the straddling curve and uses only fixed-band polynomial asymptotics, not a measurement at those complex or exterior spectral roots.

## 4. Precisely what is left and a closed-subset margin

Along each connected guard arc, (1) is a real analytic function of \(\beta\) and is strictly nonzero in neighborhoods of both ends as proved above. Hence it has at most finitely many zeros, confined to a compact interior part of each arc; an infinite sequence would accumulate there and force analytic identity, impossible. The possible unresolved family is thus the **finite set** of solutions of (2) and \(H(\alpha)=H(\beta)\) on the two explicitly given arcs. It can alternatively be described by eliminating the finite Gram coefficients; no such elimination or numerical roots have been evaluated here. We do not claim that the set is nonempty, that all its members are same-law effective shear aliases, or that order six cannot settle them. For any member the existing exact polynomial gcd criterion remains applicable.

On any compact set of positive distinct-real-root quadratics with known normalization and efficiency/leading coefficient floors, a fixed separation from coincident roots and from roots on the physical band, and excluding these possible finite exceptional members, either the previous order-four coefficient is nonzero (off guard zero) or this order-five coefficient is nonzero. The two fixed graph coefficients vary continuously and the maximum of their absolute values has a strict uniform lower bound. If desired, the earlier fixed-jet comparison handles this two-order guard: use the order-four residual when its coefficient is at least \(\sqrt{\epsilon}\) and the order-five residual otherwise, using the bounded coordinate first jet to absorb the \(c_4 W_1\) term. The prior finite-count subpower type is retained up to constants; no new rate exponent, tolerance, or claim about unresolved isolated members. No computation, optical run, data, or repository action.
