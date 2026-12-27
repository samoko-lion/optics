**Stage v135: independent mathematical and physical-scope static reviews PASS. Exact zero first leakage in the specified extension class only.**

# Exact first-leakage cancellation for a prescribed leading group target: unique omitted-tile L1 inputs and a C¹ compatibility obstruction

**New precise approximation-space result using the accepted first-coefficient tile inverse.** For a specified smooth Gevrey extension of a nonzero piecewise constant leading group target, supported away from the mathematical origin, the two omitted-tile first-leakage correction inputs exist uniquely in \(L^1\). Exact first cancellation forces the **total** extension on each omitted tile to be a two-power function; when the extension is identically zero below the smaller omitted tile, a nonzero admitted piecewise constant leading target cannot have such a cancellation with a globally C¹ extension. Thus the unique L1 corrections are not simultaneously compact Gevrey-flat on their tiles. Nevertheless genuine full-series closed-span tests can approximate the first cancellation arbitrarily well in the correct coefficient L1 norm while retaining the exact prescribed leading coefficient on both selected bands. This sequence has no guaranteed common radial-tail control or mixed-norm graph limit. No target membership/nonmembership, full radial cancellation, optical source alias, fixed-R recovery, noisy estimator, or experiment.

## 1. Exact setting and specified extension

Same actual reviewed central spin/trace graph of the known exceptional hard annulus \(\rho=\sqrt2-1,\ c=1/\rho,\theta=\rho^2\), selected groups \(B_1=[1,c],B_2=[c^2,c^3]\), \(S=c^3\), actual known positive continuous incident q, fixed calibrated pupil/square/unit admitted gain and compact spatial disk \(K_R\) at any fixed R>0. As in the reviewed central jet proofs, use \(y=s^2,\ Y=S^2=\theta^{-3}\), actual selected intervals \(I_1=[1,\theta^{-1}]\) and \(I_3=[\theta^{-2},\theta^{-3}]\); the algebraic omitted tiles are \(I_0=[\theta,1]\) below admitted and \(I_2=[\theta^{-1},\theta^{-2}]\) in the actual excluded gap. These omitted values occur only in test-polynomial extensions; they are not observed colors or modified sources. V denotes the actual closed mixed \(L^1(q;C(K_R))\) observation span.

Fix real constants \(a_1,a_2\), not both zero. For the intended group-indicator leading factor take e.g. \((1,0)\) or \((0,1)\) (a known mass normalization can be included). Choose a fixed Gevrey-2 \(f_*(y)\) on \([0,Y]\), identically zero on \([0,\theta]\), equal \(a_1\) throughout \(I_1\), equal \(a_2\) throughout \(I_3\), smoothly varying only within the two omitted tiles (one may make transitions on compact subintervals there, with flat plateaus adjacent to boundaries). Such a test is obtained by integrating/scaling previously verified compact Gevrey-2 plateau-transition bumps; no numerical optimization. Then put \(P_*(y)=f_*(y)/\sqrt y\), defined zero near0, a fixed Gevrey-2 extension on \([0,Y]\) (smooth analytic positive factor away zero), and \(h_*(y)=P_*(y)/y=f_*(y)y^{-3/2}\) also zero near0. The leading spectral test is \(L_0(s)=sP_*(s^2)\), exactly \(a_1,a_2\) on actual selected bands. In particular the corresponding h on admitted y tiles is
\[
h(y)=a_1 y^{-3/2}\quad(y\in I_1),\qquad
h(y)=a_2 y^{-3/2}\quad(y\in I_3).
\tag{1}
\]
The checked Gevrey–Bernstein graph theorem supplies an actual complete closed-span row \(\psi(x)\mathcal L_h(s,|x|^2)\in V\) from each fixed such Gevrey h. Its leading coefficient is \(sP_*(s^2)=f_*(s^2)\), and normalized first radial coefficient is \(d_1(s)=D_h(s^2)\), where actual first Taylor coefficient is \(k_{a,1}d_1(s)\) (spin \(k_{2,1}=-1/12\), trace \(k_{0,1}=-1/16\)). This complete graph convergence proof of each fixed extension uses uniform Gevrey derivative bounds of that extension and factorial Bessel coefficients, not noisy Taylor observations.

We allow first-leakage corrections through inputs \(g_0,g_2\) supported respectively in the two omitted algebraic tiles, extended zero elsewhere on [0,Y], and form the total \(h=h_*+g_0+g_2\), \(P=yh\). This leaves exactly (1) on actual admitted bands and h zero below θ. Initially seek inputs in L1 of their own tiles, not assuming smoothness; the question is whether the exact L1 correction automatically lifts with endpoint regularity sufficient for the actual full graph construction. A different family that also changes test values below θ is **not** considered in this obstruction.

## 2. Exact first radial coefficient and the reviewed omitted-tile inverses

From the earlier accepted lowering recurrence the first coefficient of \(sP(s^2)\) for \(P(0)=0,h=P/y\) and \(h(0)=0\) is
\[
D_h(y)=\theta\left[\sqrt y\,Qh(y)
        +3y\int_0^y z^{-3/2}Qh(z)dz
        -\frac12\int_0^y z^{-1/2}Qh(z)dz\right],
\tag{2}
\]
\[
Qh(y)=h(y)+(\rho^{-1}-\rho)\sum_{k\ge1}(-\rho)^{k-1}h(\theta^ky).
\]
Here (2) extends as an ordinary \(L^1\) function on the two actual y bands for any total h integrable and supported away from0 as above: finitely many copies appear on [0,Y], their weights finite, and singular integral weights are bounded on their common positive support. It is linear and bounded on this input norm. For a fixed Gevrey total h the same D is the actual normalized first coefficient of the controlled full graph test. For L1 inputs without the Gevrey guard we use (2) only as the first-coefficient **linear extension**, not as a proved full-graph construction.

From the independently reviewed first-projection theorem
\(\texttt{optics\_hard\_annulus\_actual\_full\_jet\_graph\_omitted\_tile\_first\_radial\_coefficient\_pair\_range\_and\_density\_20261224.md}\),
define on a tile \([a,b]\), \(b=a/\theta\), the bounded linear isomorphism
\[
(\mathcal F_{[a,b]}g)(t)=
(1-\theta)\left[\sqrt t\,g(t)+3t\int_a^t z^{-3/2}g(z)dz-\frac12\int_a^t z^{-1/2}g(z)dz\right]
+3t A_g-\frac{\theta}{2}B_g ,
\tag{3}
\]
with \(A_g=\int_a^b z^{-3/2}g,\ B_g=\int_a^b z^{-1/2}g\). It is the normalized first coefficient of g supported in the omitted tile, evaluated on the first dilated adjacent tile \(y=t/\theta\). The exact bounded inverse via a two-dimensional log-time ODE and invertible endpoint matrix was proved and independently audited there. For g0 supported in I0, its first coefficient on I1 aligned \(t=\theta y\) is \(\mathcal F_{I_0}g_0\), and on I3 it has the additional known rank-one linked correction; for g2 supported in I2 first coefficient is identically zero on I1, and on I3 aligned \(t=\theta y\) it is \(\mathcal F_{I_2}g_2\). All these L1 maps bounded with actual positive q and fixed alignment; nothing about full graph convergence for arbitrary L1 inputs is invoked.

Consequently exact first cancellation \(D_{h_*+g_0+g_2}=0\) a.e. on both actual admitted bands has a unique L1 pair of omitted inputs. First solve explicitly by the genuine inverse for g0 using B1, where g2 contributes zero:
\[
g_0=-\mathcal F_{I_0}^{-1}\!\left[D_{h_*}(t/\theta)\right].
\tag{4}
\]
Then solve B2 by the second inverse:
\[
g_2=-\mathcal F_{I_2}^{-1}\!\left[D_{h_*+g_0}(t/\theta)\right].
\tag{5}
\]
The right sides are integrable on the respective tile and existence/uniqueness follow; fixed q positive makes aligned weighted L1 equivalent to ordinary finite-tile L1. These are linear analytic descriptions of the first coefficient input, not numerical inverse calculations. The exact pair may depend on the chosen smooth h_* through adjustment, but its total h below θ and on I1,I3 fixed as above; in fact the resulting total omitted functions are uniquely determined by these prescribed values, by subtracting any two such cancellation extensions and applying the same two inverse maps.

## 3. Exact necessary two-power form on both omitted tiles

A stronger structural conclusion follows directly from the zero first coefficient on each admitted tile, independent of any particular inverse computation. Let \(q_h(y)=Qh(y)\), with h the total L1 extension solving (4),(5), and define actual cumulative functions
\[
A(y)=\int_0^y z^{-3/2}q_h(z)dz,\qquad
B(y)=\int_0^y z^{-1/2}q_h(z)dz .
\]
These are absolutely continuous on compact positive y ranges; h zero below θ, so q_h zero below θ and no origin divergence. On either strict admitted interval, (2) and \(D_h=0\) give
\[
g(y):=\sqrt y\,q_h(y)=-3yA(y)+\tfrac12 B(y)\quad\text{a.e.}
\tag{6}
\]
Put \(W(y)=yA(y), Z(y)=B(y)\). The integral derivatives satisfy \(A'=g/y^2,\ B'=g/y\) a.e.; consequently on each admitted interval
\[
\frac{d}{d\log y}\binom{W}{Z}
=\begin{pmatrix}-2&1/2\\-3&1/2\end{pmatrix}\binom{W}{Z}.
\tag{7}
\]
This is the same constant matrix arising in the reviewed tile inverse, but now for the actual cumulative q_h including all earlier tiles. Its distinct eigenvalues are \(-1,-1/2\). Since W,Z absolutely continuous in log coordinate on each interval, elementary linear ODE uniqueness yields linear combinations of \(y^{-1},y^{-1/2}\) there. By (6), \(g\) the same power span and thus
\[
\boxed{q_h(y)\big|_{I_i^\circ}\in\operatorname{span}\{y^{-3/2},y^{-1}\}
\quad\text{a.e. for }i=1,3.}
\tag{8}
\]
The constants in each band may differ, determined by prior cumulative boundary data. No spectral smoothness of h assumed.

Now use the actual geometric dilation in (2), with
\(c_0=1,\ c_1=\rho^{-1}-\rho>0,\ c_k=c_1(-\rho)^{k-1}\) for k≥1. Because total h=0 below θ, on \(I_1^\circ\) only two terms survive:
\(q_h(y)=h(y)+c_1 h(\theta y)\).
Here \(h(y)=a_1 y^{-3/2}\) by (1). Equation (8) and scaling \(\theta y\) across the full I0 force
\[
h(t)|_{I_0^\circ}\in\operatorname{span}\{t^{-3/2},t^{-1}\}
\quad\text{a.e.}
\tag{9}
\]
For \(y\in I_3^\circ\), the only terms in (2) are
\[
q_h(y)=h(y)+c_1h(\theta y)+c_2h(\theta^2 y)+c_3h(\theta^3 y).
\]
The four arguments are respectively on I3,I2,I1,I0. The first and third functions are prescribed powers by (1), the fourth in the two-power span by (9); the left is in that span by (8), so since \(c_1\ne0\) the second must be also. Thus
\[
\boxed{
h(t)|_{I_2^\circ}\in\operatorname{span}\{t^{-3/2},t^{-1}\}
\quad\text{a.e.}
}
\tag{10}
\]
These are statements about the **total** omitted-tile input after exact correction, not the correction itself if initial h_* varied smoothly on that tile. Consequently the two unique L1 corrections consist of these power-form functions minus the corresponding smooth initial h_*; they have analytic-plus-Gevrey representatives on the closed interiors, but the actual issue is matching across tile endpoints. No singular color atoms are introduced; these powers bounded on the fixed positive tile intervals. This exact two-power conclusion is stronger than mere existence of an L1 inverse.

## 4. Actual endpoint compatibility obstruction for compact Gevrey corrections

**Claim.** For nonzero prescribed pair \((a_1,a_2)\), the uniquely corrected total h cannot have a \(C^1\) representative on \([0,Y]\) that is identically zero below θ and has the specified leading values (1). Hence the two exact first-cancellation inputs cannot both be compact Gevrey in their respective omitted tile interiors (or even C¹ zero-extensions with smooth total matching).

Proof: suppose such a total C¹ representative existed. By (9) and continuity it coincides with \(A_0 t^{-3/2}+B_0t^{-1}\) up to boundaries of I0. Because h vanishes on [0,θ], both value and first derivative at θ are zero. A combination of these two distinct powers cannot have both value and first derivative zero at a positive point unless both coefficients zero: from \(A_0=-B_0\sqrt\theta\), derivative at θ becomes \(\tfrac12 B_0\theta^{-2}\). Thus h identically zero on I0. Matching the value at boundary y=1 with actual prescribed \(a_1 y^{-3/2}\) on I1 forces \(a_1=0\). Now h zero throughout [0,\(\theta^{-1}\)] including I1. By (10) the same value+first derivative argument at lower I2 endpoint \(\theta^{-1}>0\) forces the two coefficients there zero. Matching y=\(\theta^{-2}\) to I3 prescribed value forces \(a_2=0\). Contradiction. This uses only C¹ matching at actual omitted-tile boundaries and the zero-below-θ extension, not stronger global analyticity.

Because the chosen h_* is itself smooth across all these boundaries, adding two compact Gevrey corrections in the strict omitted tile interiors would preserve a globally smooth (hence C¹) total extension, impossible by the claim. Even permitting corrections that touch boundaries but whose zero extensions are globally C¹ cannot solve it. In particular the exact L1 inverse inputs are **not automatically endpoint-flat**, despite their interior representatives being finite power functions minus a smooth base. At least one boundary joint regularity condition fails, regardless of the chosen Gevrey transition of the initial extension with this specified zero-below-θ premise. This is an obstruction to *exact first-coefficient cancellation within this smoothly matching two-tile family*, not a closed-space separation theorem: endpoint matches are not controlled by the selected L1 coefficient norm. Allowing additional arbitrary extension inputs elsewhere below θ or above the bracket, or a wholly different actual test family, is outside the claim.

## 5. What finite coefficient approximation does achieve

Compact Gevrey-2 functions on either omitted tile's interior are dense in L1 of that tile (previous approved proof by truncation and Gevrey mollifier). Let \(g_{0,n},g_{2,n}\) be such inputs approximating the unique exact L1 corrections (4),(5). Each fixed total \(h_n=h_*+g_{0,n}+g_{2,n}\) is Gevrey on the full polynomial extension interval, zero below θ, and agrees exactly with (1) on the admitted bands. Thus \(P_n(y)=y h_n(y)\) is a Gevrey extension of the **same fixed leading target**. By the previously reviewed full Gevrey–Bernstein graph construction, each separate fixed P_n generates a genuine closed-span test row \(F_{a,n}(s,x)=\psi_a(x)\mathcal L_n(s,|x|^2)\in V\) with complete uniform all-layer convergence of its own Bernstein approximants (not a convergence assertion across n). The leading factor \(\mathcal L_n(s,0)=a_i\) on each actual band remains exact. By boundedness of the linear maps (2)–(5),
\[
\|D_{h_n}\|_{L^1(U,q\,ds;\ y=s^2)}\ \longrightarrow\ 0.
\tag{11}
\]
Here the notation means pullback \(s\mapsto D_{h_n}(s^2)\) in the actual weighted spectral norm, equivalent to the aligned y-tile integrals. Thus the actual first radial coefficient \(k_{a,1}D_{h_n}(s^2)\) tends to zero in L1 while the leading target stays prescribed. This conclusion is genuinely achieved even though there is no smooth exact extension solving both first cancellation equations in the restricted family.

There is **no common Gevrey derivative envelope guaranteed for this sequence**, and in fact the proved obstruction forces any such first-canceling sequence of smooth zero-extended tile corrections to lose uniform C² control. If their \(C^2\) norms on [0,Y] were bounded uniformly, Arzelà–Ascoli (functions and first derivatives uniformly bounded/equicontinuous) would give a C¹ convergent subsequence for both corrections and total h. The first coefficient maps are L1 continuous, so its limit would obey exact first cancellation with the prescribed leading and zero below θ, contradicting §4. Hence no common C² bound, in particular no common Gevrey-2 constants across n, can accompany this exact-limit approximation within the chosen two omitted tile family. This identifies why one cannot directly reuse the earlier per-fixed-test factorial tail majorant as a single n-uniform bound for all higher radial coefficients. Loss of that sufficient envelope does not by itself prove the actual full mixed-norm row sequence fails to converge; other cancellations could occur, but none established.

**Scope.** Exact first coefficient cancellation exists uniquely in the extended L1 tile input problem, but cannot be exactly lifted by smooth endpoint-matching corrections in this specified leading-extension family. Approximate first-coefficient cancellation is genuine in the actual closed span via each fixed Gevrey test and correct L1 projection. It is not full mixed-norm cancellation, not any fixed-R target row membership/nonmembership, not a higher-layer obstruction theorem for arbitrary test sequences, and not an actual conditional-source alias. No physical extra colors, data, computation, instrument or finite noisy implications. Independent review requested for invertible tile application with nonzero leading h, homogeneous cumulative ODE, exact two-power reasoning on both tiles, C¹ boundary incompatibility, and uniform-envelope consequence.
