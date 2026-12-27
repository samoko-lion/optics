> Archived author-only source with independent static review; candidate wording retained. No experimental or instrument validation.

> Audit guard: §3 reflected upper/lower examples are separate generic central germs, not generally one common germ or coherent physical outer field. Method ceiling only.

# Annular near-contact upper: exact geometry ceiling for the staged bounded-holomorphic transport method

**Analytic method-limit receipt for independent review.** No new optical calculation, no new observation-channel model, no actual minimax lower or upper improvement. It isolates why sharpening the already audited ordinary near-contact upper by replacing only its two independent generic analytic transport estimates cannot improve their gap powers. The examples below are analytic function counterexamples to stronger *interpolation lemmas*, not claimed physically realizable nonnegative annular source fields. The actual calibrated-source class, true raw-field estimator and upper remain unchanged.

## 1. Where the existing two powers enter

Keep the actual broad normalized hard annulus benchmark \([L,U]=[1,3]\), known \(\rho=1/3-e\), fixed compact source support and known zero phase, true untagged square HIT/MISS on a fixed bounded real pose patch. The guarded raw-field-to-central-germ argument supplies analytic summed-clear germ smallness \(\delta_0=M\exp[-cD]\), \(D=\log(1/\delta)/\log\log(1/\delta)\) in terms of actual admitted-mean sup discrepancy \(\delta\). Compact spectrum and known transfer bound both continued summed-clear branches on the relevant bounded regions. In a fixed common signed ray, the positive gap between the largest inner clear cutoff and smallest outer one is
\[
 (t_c-e,t_c),\qquad t_c=1/3,\quad x_e=t_c-e/2,\quad a=e/2.
\]
The actual upper proof (optics_author_annular_cubic_threshold_integrated_proof_packet_candidate_20261223.md §5, the associated independently audited both-lip complex collar and slit-conformal donors) transports each analytic lip from a fixed-height seed disk to a local disk centered at the collar. The generic analytic exponent of that first step is order \(e\). The arithmetic average of the two correctly continued branches is the true holomorphic outer field there. A second generic slit-conformal propagation from the local collar disk to a fixed central disk for that outer field costs exponent order \(\sqrt e\). The composition gives \(e^{3/2}\). Small constants and bounded-disk choices are fixed by the actual model; the issue here is the *powers of gap* in these two generic bounded-holomorphic propagation stages.

## 2. First-stage ceiling even on a two-sided slit collar domain

Use coordinate \(w=z-x_e\) centered at the collar. The two exterior real slits define
\[
 \Omega_a=\mathbb C\setminus((-\infty,-a]\cup[a,\infty)).
\]
It is the natural two-sided slit geometry for a lift that crosses only the small real gap; the examples may be bounded on its entirety, a stronger condition than boundedness on the compact subsets used by the actual proof. The elementary conformal bijection to the unit disk is
\[
 \phi_a(w)=w/(a+\sqrt{a^2-w^2}),\qquad
 w=2a\phi_a/(1+\phi_a^2),
\]
with square root positive at zero. In particular for a fixed seed height \(y_0>0\),
\[
 \phi_a(i y_0)=i v,\quad v=\frac{y_0}{a+\sqrt{a^2+y_0^2}}
                    =\exp[-\operatorname{arsinh}(a/y_0)].
\]
Let \(\mathcal B_{iv}(\zeta)=(\zeta-iv)/(1+iv\zeta)\), a disk automorphism. For every positive integer \(m\),
\[
 F_m(w)=[\mathcal B_{iv}(\phi_a(w))]^m
\]
is holomorphic and bounded by one on \(\Omega_a\). The composition before raising to the power vanishes at \(iy_0\). The disk of radius \(y_0/2\) centered at \(iy_0\) lies in the upper half-plane; by Schwarz's lemma after disk rescaling, the supremum of the composition on the seed disk of radius \(y_0/4\) is at most \(1/2\). Hence \(F_m\) has seed smallness at most \(2^{-m}\). But at the collar center
\[
 |F_m(0)|=v^m
          =\exp[-m\operatorname{arsinh}(a/y_0)]
          \ge \exp[-ma/y_0].
\tag{1}
\]
If an interpolation estimate using only boundedness on this domain and the fixed seed disk were to give \(|F(0)|\le C(a)\delta^{\theta(a)}\) for all such functions with seed bound \(\delta\) (constant \(C(a)\) allowed any dependence on fixed gap but not on \(\delta\)), applying it to these powers and letting \(m\to\infty\) forces \(\theta(a)\le\operatorname{arsinh}(a/y_0)/\log2=O(a)\). Thus the generic first stage cannot have a uniformly larger asymptotic gap power, such as \(\sqrt e\), simply by using the two-sided slit geometry instead of an upper tangent disk. The target here is just the center, so demanding smallness on an entire collar disk cannot evade this counterexample.

This example does not encode smallness of a branch that also crosses the central real-frequency germ at zero; the actual first stage starts from such a germ before the fixed-height seed. The following second example clarifies a stronger version of the method barrier when exploiting that initial smallness directly, as long as the retained global bounds are bounded upper/lower branches and a bounded local lift.

## 3. First-stage ceiling also with a genuinely small central analytic germ and bounded local lifts

In the unshifted frequency variable choose once a fixed real interval \([u_0,v_0]\) lying in the available central-germ region, with its interior containing zero and with positive fixed distance from the moving positive collar near \(t_c\). For the upper half-plane define
\[
 g(z)=i\int_{u_0}^{v_0}\frac{dx}{z-x}
     =i(\log(z-u_0)-\log(z-v_0))
\]
using the upper-half-plane logarithm branches. For \(z=\xi+i y,\ y>0\),
\(\operatorname{Re}g(z)=\int_{u_0}^{v_0} y[(\xi-x)^2+y^2]^{-1}dx\ge0\).
On the real interval interior its upper-limit real part is \(\pi\). It has an analytic continuation across a fixed small central disk centered at zero: its derivative there is the displayed analytic difference of simple rational functions, with the upper-limit branch value at the center. On a sufficiently small fixed disk the continued real part stays at least \(\pi/2\) by continuity. This disk meets both signs of the actual central real-frequency ray.

On the local collar disk \(\mathcal K_e=\{|z-x_e|<a\}\), the integral expression for \(g\) has no singularities and agrees with its upper continuation there. The disk remains a fixed positive distance from \([u_0,v_0]\) for small \(e\). Hence
\[
 |\operatorname{Re} g(z)|\le C_g a\quad(z\in\mathcal K_e),\qquad
 \operatorname{Re}g(x_e)=0
\]
for a fixed \(C_g>0\), directly from the real-part integrand bound (now allowing either sign of \(y\)). Thus the upper lift
\[
 U_m^+(z)=\exp[-m(g(z)+C_g a-i\,\operatorname{Im}g(x_e))]
\tag{2}
\]
is bounded by one in the upper half-plane and throughout the local collar disk after continuation. On the fixed central analytic disk it is at most \(\exp(-m\pi/2)\), while at the collar center it equals the positive real value \(\exp(-m C_g a)\). Its reflected lower partner \(U_m^-(z)=\overline{U_m^+(\bar z)}\) is likewise a bounded lower-half-plane holomorphic lift with small central germ and bounded local collar continuation. The arithmetic average of these two local analytic lifts has the same positive value at \(x_e\): no inadvertent cancellation helps the estimate.

If finitely many known zero central jets are desired in this **abstract lemma** example, multiply \(U_m^+\) by \((z/(z+iR_0))^k\) for a fixed integer \(k\) and fixed \(R_0>0\) large enough relative to both the central disk radius and the considered small collar radii. This factor has modulus at most one on the upper half-plane and on either the central or collar disk (the condition \(\operatorname{Im}z\ge-R_0/2\) suffices), vanishes to order \(k\) at zero, and has modulus uniformly bounded below at \(x_e\to t_c>0\). A unimodular constant can arrange that the resulting value at \(x_e\) is positive real; then use the reflected lower partner as before. Thus any fixed number of zero central coefficients alone does not remove the generic first-step exponent restriction.

Consequently a proof that estimates the two lifts independently from bounded half-plane functions, central germ smallness and bounded local through-collar continuations **cannot** guarantee a local arithmetic average bound with exponent larger in order than \(a\asymp e\). As in §2 let \(m\) grow at each fixed gap. This is a separate, stronger-in-initial-data example, not a claim that (2) respects the entire far-side continuation of one lift into the opposite half-plane, or that its local average is an actual outer-clear field with a compatible global bound. The latter are extra cross-lift/physical-structure constraints not used by these black-box estimates.

## 4. Second-stage ceiling for the outer slit, including a nonzero central derivative instead of an unknown constant

For the true outer analytic geometry keep \(b=t_c>0\) fixed and its two-slit domain
\[
 \Omega_b=\mathbb C\setminus((-\infty,-b]\cup[b,\infty)),\qquad
 \phi_b(z)=z/(b+\sqrt{b^2-z^2}).
\]
At \(x_e=b-a\), let \(v_e=\phi_b(x_e)\in(0,1)\). From \(x_e=2b v_e/(1+v_e^2)\) one gets exactly
\[
 (1-v_e)^2=(a/b)(1+v_e^2),\qquad
 \sqrt{a/b}\le1-v_e\le\sqrt{2a/b}.
\]
For small gap \(v_e\ge1/2\) and \(-\log v_e\le2(1-v_e)\le C\sqrt a\).

Let \(\mathcal B_{v_e}(\zeta)=(\zeta-v_e)/(1-v_e\zeta)\), and fix any nonnegative integer \(k\). Consider the bounded analytic examples
\[
 V_m(z)=\phi_b(z)^k\,[\mathcal B_{v_e}(\phi_b(z))]^m .
\]
As the disk of radius \(a/2\) centered at \(x_e\) lies inside \(\Omega_b\), Schwarz's lemma on that disk gives \(|\mathcal B_{v_e}(\phi_b(z))|\le1/2\) on the collar seed disk of radius \(a/4=e/8\). Thus \(V_m\) is bounded by one on the full domain and by \(2^{-m}\) on that small disk. The other factor enforces \(V_m^{(j)}(0)=0\) for \(j<k\); since \(\phi_b(z)=z/(2b)+O(z^3)\),
\[
 |V_m^{(k)}(0)|=\frac{k!}{(2b)^k}v_e^m
 \ge\frac{k!}{(2b)^k}\exp[-C m\sqrt a].
\tag{3}
\]
The example could even be required to be real under reflection. In particular a generic propagation estimate for a fixed nontrivial central jet, not just for its constant term, has exponent at most \(O(\sqrt e)\) when using only bounded holomorphy on the outer slit and smallness in that \(e/8\) disk. Lower known zero Taylor coefficients do not change this order. This confirms the square-root power as an exact geometric method ceiling for the second stage.

## 5. Implication and remaining meaningful upper question

Each of the two generic propagation steps employed in the actual upper proof has its respective necessary gap-order loss (order \(e\), order \(\sqrt e\)). Thus if improving that proof simply means replacing its two separate black-box interpolation estimates by stronger universal inequalities with the same information, **neither can yield a better gap order**; their guaranteed product remains order \(e^{3/2}\). The explicit functions above establish this method limitation at fixed gap while the seed smallness tends to zero.

It would be incorrect to multiply the two families of counterexamples to assert that the **actual** near-contact upper exponent is optimal or that its joint statistical counterpart is a matching lower. The physical upper/lower summed-clear lips and their analytic outer arithmetic average are not independent arbitrary bounded holomorphic functions: they share the same entire compact-support conditional source Fourier factors, known per-color unit mass, actual positive profiles, and the outer average continues coherently to the full outer slit domain. The examples in §§2–4 impose only the separate information retained by the interpolation stages, not this entire coupled structure. In particular §3's example is not an asserted source-realizable global outer field.

The remaining precise question is whether a *joint* quantitative estimate using this coupled physical relation, rather than independent upper/lower propagation followed by generic outer propagation, bypasses one of the geometric losses. Potential approaches would need new structure (for example, a direct contour projection onto the outer clear-branch moment rows that exploits the common color-dependent Fourier factors and bounded spatial source support). No such estimate has been established here; no claim is made that this question is impossible. The independently audited actual raw-field-to-central-germ step, which supplies \(D=\log(1/\delta)/\log\log(1/\delta)\), is separate and was not reoptimized. No finite-count upper or practical condition is changed.
