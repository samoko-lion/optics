**Stage v135: independent mathematical and physical-scope static reviews PASS. No actual target exclusion or source alias.**

# First leakage modulo the common unweighted radial row: exact two-tile C¹ obstruction persists

**New limited guard for the earlier first-cancellation theorem.** The actual observation span contains independent color-invariant radial polynomial rows, so one need not demand a zero first leakage coefficient before adding such a row: a common constant on both admitted bands is sufficient. In the specified smooth zero-below-\(\theta\) extension class with two omitted-tile inputs, the boundary obstruction still holds even after allowing any such common constant. In fact even separate constants on the two bands cannot rescue a nonzero prescribed leading target within this matched smooth-input class. Unique L1 correction pair exists for any specified constant and can be approximated by the actual per-fixed Gevrey full graph construction in first coefficient only. No arbitrary full mixed-norm sequence exclusion, fixed-R membership/nonmembership, higher-layer cancellation, source alias, or experiment.

## 1. Actual graph setting and why a common constant is the correct nuisance

Same fixed calibrated hard-annular \(\rho=\sqrt2-1,\ c=1/\rho,\ \theta=\rho^2\), two actual selected bands \(B_1=[1,c],B_2=[c^2,c^3]\), positive continuous known q, actual raw square capture span \(\mathcal V\subset L^1(q\,ds;C(K_R))\) on any fixed R>0. Let \(S=c^3,\ y=s^2,\ Y=S^2=\theta^{-3}\), tiles \(I_0=[\theta,1]\), \(I_1=[1,\theta^{-1}]\), \(I_2=[\theta^{-1},\theta^{-2}]\), \(I_3=[\theta^{-2},\theta^{-3}]\). Actual selected y-bands are I1,I3; I0 and I2 are the two omitted mathematical extension tiles. No extra physical admitted colors. We keep the earlier prescribed leading constants \(a_1,a_2\) on B1,B2, including true normalized selected group indicator choices \(a_i=1/m_i\) and other zero. At least one nonzero is of interest. For polynomial-extension input \(P(y)=y h(y)\), leading factor \(s P(s^2)\) therefore imposes
\[
h(y)=a_1 y^{-3/2}\ \text{on }I_1,\qquad
h(y)=a_2 y^{-3/2}\ \text{on }I_3 .
\tag{1}
\]
Total h vanishes on \([0,\theta]\) and is arbitrary on the two omitted tiles in this family. The fixed initial Gevrey h_* smooth extension has these properties, as in previous first cancellation theorem. We modify it only by g0,g2 supported in I0,I2 respectively.

The accepted full graph convergence proves for each fixed Gevrey total h that
\(\psi(x)\mathcal L_h(s,v)\in\mathcal V,\ v=|x|^2\), and
\[
\mathcal L_h(s,0)=sP(s^2),\qquad [v^1]\mathcal L_h(s,v)=k_1 D_h(s^2)
\tag{2}
\]
for either spin \(k_1=-1/12\) or trace \(k_1=-1/16\). The same actual central Taylor span contains unweighted independent spatial rows \(\psi(x)v^j\), in particular the j=1 row. Hence, while retaining exactly the prescribed leading factor, a common constant \(D_h(y)=C\) on both selected y-bands can be removed by subtracting the already admitted real test \(k_1 C\,\psi(x)|x|^2\). This is a mathematical available row of the actual observation span, not additional measured photon category. Color-only tests by themselves do not affect this first radial coefficient; the relevant extra nuisance is the unweighted spatial radial term. No other row modification assumed in the present result.

The independently dual-reviewed zero-constant first-cancellation obstruction donor
\(\texttt{optics\_hard\_annulus\_actual\_full\_graph\_first\_leakage\_cancellation\_unique\_omitted\_tile\_L1\_inputs\_and\_C1\_compatibility\_obstruction\_20261224.md}\)
already addressed exact D_h=0. We now prove the more appropriate condition modulo the available common unweighted radial constant, without claiming other full-graph modifications impossible.

## 2. Unique L1 omitted corrections for any specified common constant

The exact weighted-lowering first coefficient, for integrable total h supported away from zero as above, is
\[
Qh(y)=h(y)+(\rho^{-1}-\rho)\sum_{k\ge1}(-\rho)^{k-1}h(\theta^k y),
\]
\[
D_h(y)=\theta\left[\sqrt y\,Qh(y)
+3y\int_0^y z^{-3/2}Qh(z)dz-\frac12\int_0^y z^{-1/2}Qh(z)dz\right].
\tag{3}
\]
From the prior reviewed omitted-tile theorem, if input g is supported on \([a,b]\), \(b=a/\theta\), its first-coefficient action on first succeeding tile aligned \(t=\theta y\) is the bounded linear isomorphism on L1
\[
\mathcal F_{[a,b]}g(t)
=(1-\theta)\left[\sqrt t\,g(t)+3t\int_a^t z^{-3/2}g(z)dz
-\tfrac12\int_a^t z^{-1/2}g(z)dz\right]
+3t\int_a^b z^{-3/2}g(z)dz-\frac{\theta}{2}\int_a^b z^{-1/2}g(z)dz .
\tag{4}
\]
All statements use finite positive compact tiles; weighted actual spectral norms equivalent to ordinary L1 after fixed alignment since q positive continuous. The gap input affects B2 but not B1, the below input affects B1 and B2. Thus for every specified real C, the exact linear system \(D_{h_*+g_0+g_2}=C\) a.e. on I1,I3 has the unique L1 omitted corrections
\[
g_0=\mathcal F_{I_0}^{-1}\!\big[C-D_{h_*}(t/\theta)\big],\qquad
g_2=\mathcal F_{I_2}^{-1}\!\big[C-D_{h_*+g_0}(t/\theta)\big].
\tag{5}
\]
The right sides on their respective input tiles are integrable; this uses ordinary bounded triangular inverse, not a numerical solution. If C free, the solutions form an affine one-dimensional family in input L1 product (uniqueness for each C and distinct B1 first projections for distinct C). No exact complete graph limit for arbitrary L1 input inferred. Our question is whether any member of that family gives a C¹ matched total h on [0,Y], which would be a necessary boundary regularity for the earlier compact-flat Gevrey corrections.

## 3. Constant D_h gives the same two-power restriction

Put \(q_h(y)=Qh(y)\), \(A(y)=\int_0^y z^{-3/2}q_h(z)dz,\ B(y)=\int_0^y z^{-1/2}q_h(z)dz\). These are absolutely continuous on positive compact ranges (zero below θ). Set \(g(y)=\sqrt y\,q_h(y)\), \(W=yA(y)\), \(Z=B(y)\). If \(D_h(y)=C\) a.e. on either admitted strict interval, (3) gives
\[
g=C/\theta-3W+\tfrac12 Z.
\]
Since \(A'=g/y^2,\ B'=g/y\), in log coordinate on that admitted interval
\[
\frac d{d\log y}\binom WZ=
\begin{pmatrix}-2&1/2\\-3&1/2\end{pmatrix}\binom WZ
+\frac C\theta\binom11 .
\tag{6}
\]
The constant particular equilibrium is \(W_*=0,\ Z_*=-2C/\theta\). It contributes exactly zero to \(g=C/\theta-3W_*+\tfrac12 Z_*\). Subtract it from (6); the deviations satisfy the same homogeneous constant matrix ODE as the zero case. Its distinct eigenvalues -1 and -1/2 give only powers \(y^{-1},y^{-1/2}\) in g. Hence
\[
\boxed{Qh(y)\big|_{I_i^\circ}\in\operatorname{span}\{y^{-3/2},y^{-1}\}
\quad(i=1,3).}
\tag{7}
\]
This holds for **any** C, independent of its magnitude/sign. It actually holds separately if D_h were a different constant on each band (equilibrium adjusted separately); the physical spatial-only row granted in §1 requires a common one. The vanishing equilibrium contribution to g is the key point—one does not get an extra \(y^{-1/2}\) power merely by allowing the constant C.

Because total h zero below θ, on strict I1 there are only two relevant dilation terms, \(Qh(y)=h(y)+c_1 h(\theta y)\) with \(c_1=\rho^{-1}-\rho\ne0\). The admitted \(h(y)=a_1 y^{-3/2}\) lies in the power span (7). Thus \(h(\theta y)\), varying across I0, lies there as well after scaling. On strict I3 the four terms are \(Qh(y)=h(y)+c_1h(\theta y)+c_2h(\theta^2y)+c_3h(\theta^3y)\). The arguments respectively sample I3,I2,I1,I0; remove the admitted powers and already inferred I0 powers and divide c1 to conclude the I2 term also lies in the power span. Therefore
\[
h|_{I_0^\circ},\,h|_{I_2^\circ}\ \in\ \operatorname{span}\{y^{-3/2},y^{-1}\}
\quad\text{a.e., for any common C in (5).}
\tag{8}
\]
As before, this describes the total omitted values, not just the corrections after subtracting the chosen smooth base.

## 4. Necessary and sufficient smooth-extension statement

**Claim.** In the class of real globally \(C^1([0,Y])\) total h identically zero on \([0,\theta]\) and satisfying (1), a common constant first coefficient \(D_h=C\) on both actual admitted intervals is possible **if and only if** \(a_1=a_2=0\); in that case it forces \(h\equiv0\) and \(C=0\). In particular for every nonzero normalized selected indicator-leading target, (5)'s exact L1 correction family contains no globally C¹ matched extension, for any chosen common radial constant. Hence no pair of smooth compact Gevrey corrections in the two omitted tile interiors can achieve that cancellation modulo the unweighted radial row.

Proof: Let h be such C¹. By (8) it equals \(A_0 y^{-3/2}+B_0 y^{-1}\) on I0 interior, hence by continuity and differentiability has these traces at θ. Its value and first derivative at θ vanish since zero to left. From value \(A_0=-B_0\sqrt{\theta}\); derivative then \(\tfrac12B_0\theta^{-2}=0\), so \(A_0=B_0=0\). Thus h zero on I0, and continuity at y=1 in (1) forces \(a_1=0\), hence h zero on I1. Same argument at lower I2 boundary \(\theta^{-1}\) gives h zero on I2; continuity at y=\(\theta^{-2}\) forces \(a_2=0\). Thus total h zero throughout [0,Y], and (3) forces C=0. Converse admits h=0 for a1=a2=0. If initial base h_* with zero leading constants had nonzero values only on omitted tiles, the required total zero input corresponds to corrections -h_* on those tiles; whether those particular corrections have strict compact support in the tile interiors depends on that base choice, not the total-input claim. The nonzero group target cases are the result of interest.

In fact this proof used only that D_h was constant on each admitted tile, not that the two constants agreed; the common-constant condition is merely what an actual single independent radial spatial row can remove. It does not imply a global continuity jump for all choices of C; the previous exact-zero addendum proved a stronger jump for that narrower C=0, and here the sufficient obstruction is failure of C¹ matching. Equal nonzero prescribed leading constants on both bands can of course be realized by the actual independent spatial leading row outside this prescribed h-extension family (with constant leading and vanishing leakage). The statement does not contradict that trivial physical row.

## 5. Approximate cancellation, quantifiers and limitation

For any fixed chosen C, dense compact Gevrey approximants \(g_{0,n},g_{2,n}\) to (5) in their respective L1 tiles yield total smooth Gevrey \(h_n=h_*+g_{0,n}+g_{2,n}\) with identical prescribed leading (1) and zero below θ. Each fixed test admits the accepted complete Gevrey–Bernstein closed-span row; by bounded linear continuity of (3) on these tile inputs its first coefficient converges in actual spectral L1 to the common C. Subtract the available common spatial \(k_1 C\,\psi v\) from each actual limit, and the first coefficient converges to zero while leading remains prescribed. This is an exact test-space **first coefficient projection** approximation, no full graph convergence of the sequence indexed by n.

For any fixed C, a uniform C² bound on these smooth total extensions would yield a C¹ subsequence by Arzelà–Ascoli and a C¹ exact L1-limit input, contradicting §4 for nonzero target; so no common Gevrey envelope can be assumed. If allowing C_n to vary in a sequence, a uniform C² bound on total h_n additionally makes D_h_n uniformly bounded by (3) on the actual selected intervals; if their first coefficients approach common constants C_n in L1, the C_n are bounded by that uniform bound plus residual, so a convergent subsequence reduces to the same contradiction. Thus the obstruction is not bypassed by an arbitrary choice of common constant while retaining a uniform smooth-extension envelope. This is a regularity limitation of the prescribed input family/known sufficient full-tail controls; it does not prove actual full mixed-norm sequences cannot converge by some different mechanism, nor does it address adding arbitrary other true kernel rows.

**Scope:** Same fixed actual hard-annular geometry and specified smooth zero-below-\theta polynomial-extension leading family, two omitted-tile correction inputs only, common unweighted first radial constant explicitly allowed. Exact L1 inverse inputs, but no C¹ matched nonzero total extension for constant first coefficient; approximable first projection still. No assertion of target row membership or exclusion in \(\mathcal V\), full radial cancellation, physical covariance-changing alias, fixed-R identifiability, or finite noisy inference. Independent audit requested of the inhomogeneous equilibrium, two-power boundary argument and first-projection-only nuisance interpretation. No tests.
