**Stage v134: independent mathematical and physical-scope static reviews PASS. No experiment or numerical execution.**

# Controlled central spin graph: closed compatibility of first and second radial coefficients

**New exact limited coefficient-space obstruction.** The previously independently reviewed two-step distribution equation for actual central spin graph limits imposes a concrete relation on the first *and* second radial coefficients when those coefficients genuinely exist in a controlled analytic graph limit with zero (or piecewise constant) leading factor. It yields a proper closed subspace containing their joint \(L^1\) projection; hence this joint projection is not dense in arbitrary independent two-layer color functions, even though the first coefficient alone has the earlier proved dense projection. The condition is necessary, not sufficient for realization, and compatible with both first and second coefficients zero. Therefore no selected target-row membership/exclusion, full observation span characterization, or covariance-changing source alias follows. No computation or experiment.

## 1. Same actual graph family and valid analytic coefficient setting

Fixed calibrated exceptional hard-annular \(\rho=\sqrt2-1,\ c=1/\rho,\ \theta=\rho^2\), selected windows \(B_1=[1,c]\), \(B_2=[c^2,c^3]\), actual positive continuous incident q, \(U=B_1\cup B_2\), compact common spatial disk \(K_R\) with any fixed R>0, known unit gain/zero phase and actual registered square. Exact actual closed observation span V in mixed norm \(L^1(q;C(K_R))\), including color-only normalization rows. The earlier actual central spin Taylor graph has test rows \(\psi(x)L(s,v)\), where \(v=|x|^2\), \(\psi=x_1^2-x_2^2\) or \(2x_1x_2\). For finite polynomial rows,
\[
L(s,v)=\sum_{j\ge0}k_j v^j d_j(s),\quad
k_j=\frac{(-1)^j2^{1-2j}}{j!(j+2)!},
\tag{1}
\]
\(d_j=\mathscr B^j L_0\) under the actual weighted lowering operator (finite sequence), and independent unweighted radial polynomial additions allowed. In particular \(k_0=1,\ k_1=-1/12,\ k_2=1/384\). The **weighted coefficient convention** in this note is \(d_j=k_j^{-1}[v^j]L\), not the direct Taylor coefficient nor a spatial source moment.

Consider limits of these actual finite mixed-norm graph rows for which the divided radial factor \(L(\cdot,v)\) genuinely admits a holomorphic \(L^1(U,q\,ds)\)-valued expansion on some complex disk about \(v=0\), with the coefficients in (1). For example the prior Gevrey–Bernstein complete graph limits converge uniformly on U times every fixed complex v disk, so meet this condition. General mixed-norm convergence of \(\psi L\) on real \(K_R\) alone does **not** guarantee this analyticity or continuity of Taylor coefficient extraction at v=0 (nor even a regular divided factor near v=0 if no additional premise). This theorem imposes the analytic limit premise explicitly. In addition assume its leading \(d_0=L(\cdot,0)\) is constant on each band a.e. (possibly different constants); zero-leading limits are the main example, and independent radial additions do not invalidate this condition if leading constant). Then \(E d_0=0\) distributionally on each open band, with \(E=s\partial_s\).

Dependencies independently reviewed: Redteam's closed two-step distribution relation
\(\texttt{optics\_hard\_annulus\_exceptional\_contact\_full\_central\_spin\_graph\_two\_step\_closed\_distribution\_relation\_and\_first\_leakage\_omitted\_gap\_counterdirection\_20261224.md}\)
and my first-coefficient projection density donor
\(\texttt{optics\_hard\_annulus\_actual\_full\_jet\_graph\_omitted\_tile\_first\_radial\_coefficient\_pair\_range\_and\_density\_20261224.md}\).
The following new proof extracts the exact joint coefficient condition; it does not posit a new physical optical row or independently measured Fourier derivatives.

## 2. Exact two-step distribution relation and controlled coefficient extraction

Let \(\mathcal T f(s)=f(s/\rho)\), so \(\mathcal T^2\) maps B1 interior to B2 interior, and \(\mathcal D_v=v\partial_v^2+3\partial_v\). Using reviewed notation
\[
J=E L,\quad A=4s^2(E-2)\mathcal D_v,\quad B=E-1,\quad
O_\lambda=A+\lambda B,\quad O_\lambda^{[-2]}=A+\lambda(B-2I).
\]
The accepted exact two-step equation for the actual central spin graph closure, distributionally on \(s\in(1,c),\ v\in(0,R^2)\), is
\[
O_{\theta}^{[-2]}O_1 J -
 O_{\theta^2}^{[-2]}O_{\theta^3}\mathcal T^2J=0 .
\tag{2}
\]
This was derived by eliminating the intervening omitted one-step dilation, so (2) involves only the two actual selected bands. In particular its passage to a general graph limit requires only local real mixed convergence away radial zero, **not** analytic coefficient extraction.

Verify the relevant expanded form, keeping operator order: \(BA-AB=2A\) because \(E s^2-s^2E=2s^2\), E commutes with radial derivatives. Hence
\[
O_\mu^{[-2]} O_\lambda
=A^2+(\lambda+\mu)AB+\lambda\mu(B^2-2B).
\]
Thus (2) is
\[
[A^2+(1+\theta)AB+\theta B(B-2)]J
-[A^2+(1+\theta)\theta^2 AB+\theta^5 B(B-2)]\mathcal T^2J=0 .
\tag{3}
\]
Also
\[
A^2=16s^4 E(E-2)\mathcal D_v^2,\qquad
AB=4s^2(E-2)(E-1)\mathcal D_v.
\tag{4}
\]
The shift of E through the intermediate \(s^2\) in A² is included: \((E-2)s^2=s^2E\).

For the analytic-limit class stated in §1, passage from (3) to a coefficient equation at v=0 is legitimate. Indeed each side is analytic in v with values in distributions in s on the first open band (after \(\mathcal T^2\) one uses the corresponding second-band restriction). For a fixed compactly supported smooth s-test \(\varphi\) its distributional pairing is a holomorphic scalar function of v near zero by the \(L^1\)-valued holomorphic premise and continuity of s-differentiation into distributions; radial derivatives computed from that analytic series. Its equality to zero as a distribution in positive v in (3) implies that function is zero on a positive open interval and thus its Taylor coefficient at zero is zero. No unbounded derivative extraction from arbitrary continuous real radial functions invoked.

Use \(\mathcal D_v v^j=j(j+2)v^{j-1}\), so \(\mathcal D_v^2 v^2=(8)(3)=24\) and \(\mathcal D_v v^1=3\). In \(J=\sum k_j v^j E d_j\), the v^0 term of A²J is therefore \(384 k_2s^4 E(E-2)E d_2=s^4 E(E-2)E d_2\). The v^0 term of ABJ is \(12 k_1s^2(E-2)(E-1)E d_1=-s^2(E-2)(E-1)E d_1\). The B(B−2)J term has \(E d_0\), which vanishes on both strict band interiors by the piecewise constant premise. The same computations apply to \(\mathcal T^2J\), since E and \(\mathcal T^2\) commute. Define on B1 interior the aligned pair differences
\[
u(s)=d_{1,1}(s)-\theta^2 d_{1,2}(c^2s),\qquad
w(s)=d_{2,1}(s)-d_{2,2}(c^2s),
\tag{5}
\]
where \(d_{j,i}\) is restriction of the normalized j-th coefficient of (1) to band i. They belong to ordinary L1 on this finite positive s interval since q is continuous positive and \(\mathcal T^2\) is a bounded change of variable between bands. Inserting the coefficient values into (3), dividing by the nonzero smooth \(s^2\), yields the exact **joint first/second coefficient condition**
\[
\boxed{
s^2 E^2(E-2)w-(1+\theta)E(E-1)(E-2)u=0
\quad\text{in }\mathscr D'((1,c)).
}
\tag{6}
\]
No radial d3 or other higher coefficient enters this v^0 relation. It is not valid to omit d2 and constrain d1 by this equation alone. If \(E d_0\ne0\), an additional term from the last operator in (3) must be retained; (6) uses the stated zero/piecewise-constant leading premise. We neither derive nor claim an analogous relation for the trace graph, whose radial reindexing differs.

## 3. Solve the distribution condition exactly up to three spectral functions

A useful form of (6) replaces derivatives of coefficient distributions by a bounded integral operator and explicit finite-dimensional remainder. Use \(s^2p(E)=p(E-2)s^2\) for polynomial p(E). Then
\[
(E-2)\left[(E-2)(E-4)(s^2 w)-(1+\theta)E(E-1)u\right]=0 .
\tag{7}
\]
The bracket is a distribution. On the connected open band, solutions of \((E-2)D=0\) are \(D=C s^2\), since in logarithmic coordinate \(x=\log s\) the equation \((\partial_x-2)D=0\) becomes zero derivative after multiplication by \(e^{-2x}\). Coordinate pushforward of distributions is meant in the usual scalar change-of-variable convention; for L1 functions it is exactly substitution in the distributional ODE. Thus (7) equivalent to
\[
(E-2)(E-4)(s^2 w)=(1+\theta)E(E-1)u+C s^2
\tag{8}
\]
with a real scalar C for real graph rows.

In logarithmic coordinate \(x\in(0,d), d=\log c\), denote \(\widetilde u(x)=u(e^x)\), \(Z(x)=e^{2x}w(e^x)\), so (8) becomes
\[
(\partial_x-2)(\partial_x-4)Z
=(1+\theta)(\partial_x^2-\partial_x)\widetilde u+C e^{2x}.
\tag{9}
\]
Since \(\partial^2-\partial=(\partial-2)(\partial-4)+(5\partial-8)\), set \(Y=Z-(1+\theta)\widetilde u\). It solves
\[
(\partial-2)(\partial-4)Y=(1+\theta)(5\partial-8)\widetilde u+C e^{2x}.
\tag{10}
\]
We now give a bounded actual L1 integral particular solution, valid even for distributional derivatives of \(\widetilde u\). Extend \(\widetilde u\) by zero outside (0,d) as an integrable function and use the causal fundamental solution
\[
K_0(x)=\mathbf1_{x\ge0}(e^{4x}-e^{2x})/2,
\quad (\partial-2)(\partial-4)K_0=\delta_0 .
\]
This holds distributionally since K0 is zero and continuous at0, derivative jumps from0 to1, and homogeneous away0. Then \(K_1=5\partial K_0-8K_0=\mathbf1_{x\ge0}(6e^{4x}-e^{2x})\); no delta in \(\partial K_0\) since K0 continuous. Convolution \(K_1*\widetilde u\) is locally integrable (bounded integration kernel on the finite log interval) and gives a particular solution of the first term in (10). For the second term, \( -\tfrac C2 x e^{2x}\) satisfies \((\partial-2)(\partial-4)(-\tfrac C2 x e^{2x})=C e^{2x}\). The remaining homogeneous distributions on the open interval lie in span of \(e^{2x},e^{4x}\) by factorization/regular constant-coefficient ODE; hence all solutions take the form
\[
Z(x)=(1+\theta)\left[\widetilde u(x)+\int_0^x(6e^{4(x-z)}-e^{2(x-z)})\widetilde u(z)dz\right]
+A e^{2x}+B e^{4x}+C' x e^{2x}
\tag{11}
\]
for constants A,B,C' (where \(C'=-C/2\)). The definite-integral lower endpoint 0 is a choice of particular solution; homogeneous coefficients account for all distribution solutions on open band. No endpoint trace condition on u or w has been silently imposed.

Returning to s yields an exact equivalent of **the coefficient condition (6)**:
\[
\boxed{
w-\mathcal K_\theta u\ \in\ \mathrm{span}_{\mathbb R}\{1,\log s,s^2\},\qquad
(\mathcal K_\theta u)(s)=\frac{1+\theta}{s^2}
\left[u(s)+\int_1^s\big(6(s/\xi)^4-(s/\xi)^2\big)u(\xi)\frac{d\xi}{\xi}\right].
}
\tag{12}
\]
The integral operator is bounded on ordinary \(L^1([1,c])\) by finite positive compact limits, bounded smooth kernel and Fubini; local multiplication also bounded. Since q positive continuous on the fixed band, weighted \(L^1(q)\) and usual L1 norms equivalent, so \(\mathcal K_\theta\) bounded in the actual coefficient topology. Conversely any w of the form (12) solves (6) by the same distribution calculation; this is an algebraic characterization of the constraint, not sufficiency for realization by actual graph rows.

## 4. Proper closed joint-projection restriction; what it does and does not obstruct

Let \(\mathcal H=L^1(B_1,qds)\times L^1(B_2,qds)\) be the coefficient pair space. First and second weighted coefficients of controlled analytic central spin graph limits with piecewise-constant leading factor give a tuple \((d_1,d_2)\in\mathcal H\times\mathcal H\). The map
\[
(d_1,d_2)\longmapsto w-\mathcal K_\theta u
\]
with (5) is bounded linear into \(L^1(B_1,qds)\) because alignment \(f(s)\mapsto f(c^2s)\) is bounded by the smooth fixed dilation and the positive continuous actual weights. The finite-dimensional subspace \(\mathcal F=\mathrm{span}\{1,\log s,s^2\}\) is closed. Hence the necessary relation (12) places **all joint first/second coefficient pairs and their L1-product closure** in the closed linear subspace \(\{(d_1,d_2): w-\mathcal K_\theta u\in\mathcal F\}\). This is proper: take the proposed coefficient tuple \(d_1=0\) on both bands, \(d_{2,2}=0\) on B2 and any nonzero smooth compactly supported interior bump \(d_{2,1}\) on B1. Then u=0, w=bump not in \(\mathcal F\): all elements of \(\mathcal F\) are analytic on the strict band, so vanishing on a nonempty subinterval forces them zero. Thus this proposed pair cannot even be a product-L1 limit of the two coefficients of the stipulated analytic graph limits with leading zero/piecewise constant. This is an exact **joint coefficient projection non-density theorem**; no actual source perturbation or full graph counterpair is being constructed.

By contrast the prior full-series omitted-tile construction proved that the first coefficient projection alone is dense in \(\mathcal H\) among actual full graph rows with leading zero. This is consistent with (12), because for every proposed u the resolvent \(\mathcal K_\theta u\) is a valid L1 function and the relation restricts the difference of the *second* pair rather than excluding that u. It does not assert those compatible second layers are realizable. Thus an attempted procedure that treats first and second coefficients as independently prescribed arbitrary functions is already invalid for these controlled graph limits. At fixed first tuple, the second-band aligned difference is determined by (12) up to three homogeneous functions; one individual second-band function is not determined by this necessary relation. Further higher-order constraints may persist.

Independent unweighted radial additions do not remove the relation: their coefficients d_j are common constants in s, so \(E d_j=0\); equivalently a common d1 constant changes u by a constant, whose \(\mathcal K_\theta\) image lies in \(\mathcal F\) (integrating (12) for constant u gives a linear combination of 1 and s²), while common d2 constant leaves w unchanged. Likewise color-only terms disappear from the spin projection before this graph analysis. Modulo these available terms the proper relation survives.

**Important limitation for target membership:** the desired band-indicator spin test has piecewise constant leading factor and all higher coefficients zero, which **satisfies** (12). Nor does (12) imply that cancelling a particular known graph row's first and second leakage is impossible: a proposed cancelling pair may itself satisfy this linear compatibility condition. It only disproves arbitrary independent first/second prescription. Full actual V additionally includes noncentral test rows not asserted to satisfy the two-step graph relation, and even general central mixed-norm limits need not permit Taylor extraction at zero. Hence this is not a separation of the actual target from V or even the whole central graph closure. No fixed-R exact optical identifiability/nonidentifiability, physical source alias, noisy method or experiment.

Independent review requested: exact k-normalization and operator order in (3)–(6), log-coordinate distribution solution and bounded K, analytic coefficient extraction guard plus closed joint-projection non-density, and separation from target membership. No computation.
