**Stage v135: independent mathematical and physical-scope static reviews PASS. Exact zero first leakage in the specified extension class only.**

# Exact first-cancellation input coefficients for normalized group constants, including a boundary jump

**Separate algebraic refinement** of sealed
\(\texttt{SCIENCE\_HARD\_ANNULUS\_FIRST\_LEAKAGE\_L1\_CANCELLATION\_C1\_ENDPOINT\_BARRIER.md}\).
Explicit linear dependence of the two total omitted-tile functions on arbitrary true leading constants \((a_1,a_2)\), including normalized choices \(a_i=1/m_i\), other zero. It even gives a jump at one lower omitted boundary for every nonzero target pair, under the same zero-below-\(\theta\), two-tile extension family. This strengthens the first-coefficient extension regularity limitation only; no general closed-span separation or optical ambiguity, no computation.

Let \(\theta=\rho^2,\ 0<\rho=\sqrt2-1<1\). As before \(y=s^2,\ I_k=[\theta^{1-k},\theta^{-k}],k=0..3\), actual I1,I3. Total h zero below θ; admitted \(h(y)=a_1y^{-3/2}\) and \(a_2y^{-3/2}\) on I1,I3. Align every tile to common \(t\in[\theta,1]\), write \(g_k(t)=h(\theta^{-k}t)\). Thus
\[
g_1(t)=a_1\theta^{3/2}t^{-3/2},\qquad
g_3(t)=a_2\theta^{9/2}t^{-3/2},
\tag{1}
\]
and from previous proof \(g_0,g_2\) exact first-cancellation inputs' **total** two-power forms. For any g on reference interval define
\[
A_g=\int_\theta^1 u^{-3/2}g(u)du,\quad
B_g=\int_\theta^1 u^{-1/2}g(u)du,\quad
H g(t)=\sqrt t\,g(t)+3t\int_\theta^t u^{-3/2}g
-\tfrac12\int_\theta^t u^{-1/2}g .
\]
\(\mathcal F g=(1-\theta)Hg+3tA_g-\theta B_g/2\) is the already reviewed bounded L1 tile isomorphism.

On reference interval the basis \(v_1=t^{-3/2},v_2=t^{-1}\) satisfies
\[
H v_1=\tfrac32\theta^{-2}t-\tfrac12\theta^{-1},
\quad H v_2=2\theta^{-3/2}t-\theta^{-1/2}.
\]
This follows from the elementary cumulative powers (e.g. \(\int_\theta^t u^{-3}du=(\theta^{-2}-t^{-2})/2\)); the own negative powers cancel in H. Consequently \(\mathcal F\) maps this basis onto affine \((t,1)\) with matrix
\[
\mathsf M=
\begin{pmatrix}
\tfrac32[(2-\theta)\theta^{-2}-1]& 2[(2-\theta)\theta^{-3/2}-1]\\
-\tfrac12(\theta^{-1}-\theta)&-\theta^{-1/2}+\theta
\end{pmatrix}.
\tag{2}
\]
The matrix is invertible because the reviewed full \(\mathcal F\) is injective and its restricted two-dimensional range here lies in the two-dimensional affine span. No numerical inverse used.

On admitted tile I1 the exact zero first-leakage condition is \(\mathcal F g_0+\rho H g_1=0\): the total Q there equals \(g_1+c_1g_0,\ c_1=\rho^{-1}-\rho\), integrals from original tile0 and partial current tile give exactly these factors. Since \(\rho H g_1=a_1(3t-\theta)/2\), the **explicit total below-tile coefficients** of \(g_0=A_0v_1+B_0v_2\) are
\[
\binom{A_0}{B_0}=-a_1\,\mathsf M^{-1}\binom{3/2}{-\theta/2}.
\tag{3}
\]
For I3, define reference transform \(J_2g=-(1-\theta)H g+3\theta^{-1}(2-\theta)t A_g-\tfrac12 B_g\), and \(K=6(1-\theta)\theta^{-2}\). The total first leakage on I3, after \(t=\theta^3 y\), is
\[
 \mathcal F g_0+K t A_{g_0}
   +\theta^{-1/2}J_2g_1
   +\theta^{-1}\mathcal F g_2
   +\theta^{-1/2}H g_3 .
\tag{4}
\]
To verify factors: single input on tile0 contributes at tile3 the earlier rank-one two-step difference from tile1, namely \(\mathcal Fg_0+K t A_{g_0}\). A tile1 input contributes at distance2 with scale factor \(\theta^{-1/2}\) from \(\sqrt y RQ\); for an input on reference tile0 at distance2, \(c_2=-(1-\theta)\), complete weighted A sum \(1+c_1\sqrt\theta=2-\theta\), complete B sum \(1+c_1/\sqrt\theta=1/\theta\), giving exactly \(J_2\). Tile2 input contributes at distance1 with scaling \(\theta^{-1}\); tile3 input at distance0 has \(\theta^{-3/2}\theta H=\theta^{-1/2}H\). All additions linear in the same total extension h, not separate optical spectra.

Hence the **explicit total gap coefficients** of \(g_2=A_2v_1+B_2v_2\) are
\[
\binom{A_2}{B_2}
=-\theta\,\mathsf M^{-1}
  \operatorname{coeff}_{(t,1)}
 \left[\mathcal F g_0+Kt A_{g_0}+\theta^{-1/2}J_2g_1
       +\theta^{-1/2}H g_3\right].
\tag{5}
\]
Every bracket term affine by the known power basis and finite moments; (1),(3),(5) give the exact linear dependence on \(a_1,a_2\). Actual omitted functions are \(h_0(y)=g_0(y)\) on I0 and \(h_2(y)=g_2(\theta^2 y)\) on I2; the corrections to any specified initial smooth h_* are these minus its existing omitted-tile values. Formula (5) just uses the unique L1 inverse and exact tile algebra; it is not a numerical optimizer. The preceding \(C^1\) incompatibility follows immediately from nonzero powers and endpoint derivatives.

In fact a value jump is unavoidable in this specified extension family. If \(a_1\ne0\) and \(g_0(\theta)=0\), then in the two-power space \(g_0=b(v_2-\rho v_1)\) for some scalar b. To satisfy the affine forcing in (3), the constant coefficient plus θ/3 times the linear coefficient of \(\mathcal F g_0\) must vanish. But for the basis combination \(v_2-\rho v_1\), using (2) that scalar expression is exactly
\[
\frac{2\rho^3-\rho^2-1}{6\rho}\ne0 ;
\]
it is negative for \(0<\rho<1\) since \(2\rho^3<2\rho^2\) gives numerator \(<\rho^2-1<0\). Thus b would have to be zero, contradicting \(a_1\ne0\). Therefore \(g_0(\theta)\ne0\), an actual mathematical extension jump from its prescribed zero below θ.

If \(a_1=0\) and \(a_2\ne0\), (3) gives g0=0, g1=0, and (4) reduces
\[
\mathcal F g_2=-\theta^{1/2}H g_3
=-a_2\theta^3(3t-\theta)/2 .
\]
The same nonzero affine coefficient ratio and argument imply \(g_2(\theta)\ne0\). The actual total h then jumps at \(y=\theta^{-1}\), the lower boundary of the omitted gap, from zero B1 value to that nonzero gap trace. Thus no globally continuous exact first-cancellation extension in this two-tile family with zero below θ exists for any nonzero admitted constant target pair. A fortiori exact compact Gevrey omitted inputs fail. The initial smooth extension has matching endpoint values, so the discontinuity is genuinely in at least one exact correction when zero-extended from its tile. Any sequence of such smooth corrections attaining exact first leakage in the L1 limit cannot have uniform equicontinuity (in particular uniform C¹ bounds), because uniform compactness would produce a continuous representative of the unique discontinuous L1 total extension. This is stronger than the separately sealed C¹-obstruction and no common C² envelope statement; independent review requested.

**Scope remains restricted.** The two fixed omitted input tiles and zero extension below θ, same nonzero true group leading constants, exact first coefficient in L1 only. Individually fixed Gevrey approximants still give actual full closed-span rows and permit arbitrarily close first coefficient cancellation. Their varying full graph norms/tails need not be controlled by this coefficient result. Neither the jump nor loss of equicontinuity excludes other test extensions or mixed-norm approximating sequences. No target membership/nonmembership, no actual spectral source jump requirement for equal law, no physical alias, noisy statement or execution.
