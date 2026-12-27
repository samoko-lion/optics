# Compact radial parabolic apodizer: exact differential even row, singular-variation uniqueness, and one-singular-world method barrier
**New mathematical candidate for independent review.** Fixed known normalized radial amplitude A(ξ)=(1−|ξ|²)_+ on unit disk, known positive reciprocal outer cutoff chart s∈[L,S], fixed wavelength-invariant dilation, unit gain/zero chromatic displacement and registered square. True arbitrary positive joint probability laws on [L,S]×K_R, unknown spectra allowed. Exact ordinary actual same HIT/MISS mean on nonempty open 2D pose patch. Unlike fixed finite disk-step pupil, native signed parity gives a **differential combination**, not directly the unweighted spatial marginal. We prove exact joint uniqueness whenever the spatial total-variation marginal of the joint signed difference is singular (in particular both compared positive worlds on planar null sets). This does **not** prove the stronger single singular positive truth against broad diffuse competitor. A positive probability example satisfies the actual even differential row and both leading weighted AC necessities yet has distinct unweighted spatial marginals; it fails an additional necessary exterior relation, so explicitly **not** an optical equal-law counterexample. No arbitrary apodizer extension, statistics or simulations.

## 1. Actual normalized physical OTF
Let half-shift y∈[0,1] along coordinate u. The actual autocorrelation numerator is overlap integral of (1−|(u+y,v)|²)(1−|(u−y,v)|²) on both disks. Energy E=∫_{|x|≤1}(1−|x|²)²dx=π/3 by polar integral. Use symmetry u→−u, for u≥0 the vertical interval is |v|≤√a, a=1−(u+y)², 0≤u≤1−y. Product (a−v²)(a+4uy−v²). Integrals ∫_{−√a}^{√a}(a−v²)²dv=16 a^(5/2)/15 and ∫(a−v²)dv=4 a^(3/2)/3. Multiply by two for u signs, change z=u+y, integrate z(1−z²)^(3/2) explicitly. Thus exact physical H(y) normalized by E:
\[
 H(y)=\frac{32}{5π}\left[I_2(y)+y(1-y^2)^{5/2}-5y^2 I_1(y)\right],\quad
 I_j(y)=\int_y^1 (1-z^2)^{j+1/2}dz,\ j=1,2,\qquad0≤y≤1.\tag{1}
\]
Actual H=0 beyond y=1. H≥0 since pupil amplitude nonnegative, bounded≤1 by Cauchy–Schwarz, actual normalized intensity nonnegative and compact optical support, literal scale law. Equation (1) uses actual full autocorrelation, not uniform disk approximation or Gaussian. Check y=0: I_2(0)=∫_0^{π/2}cos^6θ dθ=5π/32, I_1(0)=3π/16; H(0)=1. (Elementary cos recursion integration by parts gives both constants.)

Let H_nat be the local analytic extension of (1) near0, roots anchored positive at zero, I_j(t)=I_j(0)−∫_0^t etc. All x→−x odd primitives and y-root term odd. The exact even part is
\[
 \frac{H_{\rm nat}(y)+H_{\rm nat}(-y)}2=1-6y^2 .\tag{2}
\]
In particular the finite-step central constant average is false here.

## 2. Actual signed parity and first weighted regularity
Let Δ=P^+−P^- finite signed compact joint measure, μ_f(A)=∫_{[L,S]×A}f(s)dΔ, write μ_β for s^β and log subscript for weights involving log s. Fourier convention exp(−ik·x); Δ_x denotes spatial distributional Laplacian (not the joint signed measure Δ). Actual pre-square Fourier near0 is ∫H(s|k|)e^{−ik·x}dΔ. Exact ordinary square law equality on open 2D real pose patch extends to plane by actual compact-bandwidth real analyticity; nonzero square factor near0 gives this pre-square difference zero there. No global aperture division or extra measured transforms. For every real unit e, physical signed near-zero radial intervals force both analytic germs ∫H_nat(±sz)e^{−iz e·x}dΔ=0, uniform native radius and finite joint TV. Averaging using (2) gives
\[
 \widehat μ_0(te)-6t^2\widehat μ_2(te)=0\quad\text{all real }t,e,
 \qquad μ_0+6\Delta_x μ_2=0.\tag{3}
\]
Here entire source Fourier factors make the polynomial identity global; Fourier of Δ_x is −|k|². This is an exact actual row, not a recovered independent μ_0. Since μ_0 finite, equation (3) gives uniform all-angle |μ_2hat(k)|=O(|k|^−2) at infinity. A finite signed planar measure with this Fourier bound and bounded low frequencies has H^q density 0≤q<1 by weighted Plancherel in polar coordinates. Thus μ_2 AC. In particular if spatial total-variation marginal λ(A)=|Δ|([L,S]×A) singular, every bounded spectral weighted marginal singular, so μ_2=0 and then μ_0=0. But if only P^+ singular, this implication is not immediate; equal masses of the actual μ_2 weighted positive worlds are not known under unknown spectra.

## 3. Exact native upper exterior of parabolic H
The zero positive analytic germ continues to native upper-half-plane expression (1) with both square root powers anchored at the active central branch. Every sz with real positive s maps upper half-plane to itself; I_j primitives anchored centrally, only real ±1 branchpoints. Finite Δ and compact s yield holomorphic integral uniformly on compact upper z sets. This is zero throughout upper half-plane by identity; it is continuation of actual central germ, **not** actual clipped OTF at extinct frequencies.

For |z|>1 in upper half-plane:
\[
 (1-z^2)^{5/2}=-i z^5\sum_{k≥0} b_k z^{-2k},\quad
 (1-z^2)^{3/2}=i z^3\sum_{k≥0} c_k z^{-2k},
\quad b_k=(-1)^k\binom{5/2}k,\ c_k=(-1)^k\binom{3/2}k .
\]
Signs use native upper sqrt(1−z²)=−iz(1−z^−2)^1/2. I_j' negative respective powers. Integrate the uniformly convergent Laurent powers, including log terms: I_2'(z)=i z^5∑b_k z^-2k, I_1'=-i z³∑c_k z^-2k. In (1) coefficient z^6 is 32/(5π)·i(1/6−1+5/4)=8i/(3π); z^4 is 32/(5π)·i(−5/8+5/2−15/4)=−12i/π. Logs from I_2 k=3 with b_3=−5/16, and −5z²I_1 k=2 with c_2=3/8, together exactly −(2i/π)(1−6z²)Log z. Remaining polynomial terms even of degree≤2 (fixed anchors p_2,p_0). For n≥1 inverse coefficient z^-2n arises at k=n+3 from I_2, z-root term, and −5z²I_1; their sum before normalization is
\[
 -i\big[(1+1/(2n))b_{n+3}+5c_{n+3}/(2(n+1))\big]
       =\frac{5i c_{n+3}}{2n(n+1)}
\]
because b_k/c_k=(5/2)/(5/2−k)=−5/(2n+1) at k=n+3. Therefore exact expansion
\[
 H_+(z)=a_6 z^6+a_4 z^4+p_2 z^2+p_0-\frac{2i}π(1-6z^2)\operatorname{Log}z
                      +\sum_{n≥1}p_{-2n}z^{-2n},\tag{4}
\]
\[
 a_6=\frac{8i}{3π},\quad a_4=-\frac{12i}π,\quad
 p_{-2n}=\frac{16i}{π n(n+1)}c_{n+3}\ne0.
\]
Indeed c_2=3/8 and for k≥2 c_{k+1}/c_k=(k−3/2)/(k+1)∈(0,1); all such c_k positive, |p_-2n|≤C/(n(n+1)). Log uses upper-plane determination; polynomial anchor constants need not be evaluated. Signs and coefficients explicit, no exterior physical H.

Take positive real upper boundary t≥max(2,2/L), so all native argument st≥2, uniform exterior convergence including boundary. Log(st)=log s+log t. In zero actual-source continued integral, log t term multiplies μ_0hat−6t²μ_2hat=0 by (3), leaving exact all-angle identity
\[
 0= a_6 t^6\widehat μ_6+a_4 t^4\widehat μ_4+p_2 t^2\widehat μ_2+p_0\widehat μ_0
   -\frac{2i}π(\widehat μ_{\log}-6t^2\widehat μ_{2\log})
   +\sum_{n≥1}p_{-2n}t^{-2n}\widehat μ_{-2n}\tag{5}
\]
where every Fourier argument te, μ_{2log} weight s²log s. Actual physical Fourier transforms of weighted source measures, not extra optical measurements. Bounded positive spectral bracket ensures finite TV of all fixed weights and tail convergence uniformly. Divide by t^6: μ_6hat=O(t^-2), hence μ_6 AC for every actual full-law null, without assuming singularity. Divide (5) by t^4: a_6 t² μ_6hat+a_4 μ_4hat=O(t^-2). By boundedness near0 from finite weights and polynomial multiplier, the compact spatial distribution
\[
    a_4 μ_4 - a_6 \Delta_x μ_6\tag{6}
\]
has H^q density for q<1 as well; no claim that μ_4 individually AC absent further conditions.

## 4. Exact singular-variation theorem
Assume λ singular. From (3) μ_2=μ_0=0. From (5) μ_6 AC forces μ_6=0. Then divide by t^4: μ_4hat=O(t^-2), so μ_4=0. With these eliminated, coefficient of t² μ_{2log} is 12i/π≠0; divide by t², μ_{2log} AC ⇒0. Remaining μ_log coefficient −2i/π nonzero and inverse series O(t^-2), so μ_log=0. Then sequentially for m≥1 after prior inverse moments gone, p_-2m nonzero yields
\[
 |\widehat μ_{-2m}(te)|≤ D L^{-2m}|p_{-2m}|^{-1}\sum_{j≥1}|p_{-2(m+j)}|(Lt)^{-2j}=O_m(t^{-2}),\quad D=||Δ||_{TV}.
\]
AC plus singular eliminates each. All weighted measures μ_-2m=0 including μ0; polynomials in s^-2 uniformly dense on fixed positive compact bracket by Stone–Weierstrass, times spatial continuous tests, product algebra dense on joint compact product. Therefore joint Δ=0. Applies to any finite signed difference of physical positive laws with singular variation marginal, including both spatial marginals concentrated on possibly different area-zero sets (take union). Does not require common q or known spectrum. This is a rigorous full actual ordinary law uniqueness theorem under signed-variation singular premise for this parabolic pupil; unlike finite disk-step theorem, cannot yet deduce that premise from *one* singular positive world via identified unweighted marginal.

## 5. Precise positive parity/leading-AC method counterexample, NOT full-law alias
For one-world singular P^+, μ2 AC implies its positive s²-weighted marginal equals competitor's on any planar null support N; outside N μ2=−μ2^- ≤0 and AC. Likewise μ6 AC gives shared s⁶-weighted restriction to N. These facts do not alone force competitor's diffuse mass zero even retaining exact parity (3) and unit total incident laws, as the following explicit example shows. Fix any [L,S] with L<S, nonconstant two-point probability ξ on interior positive s, arbitrary fixed s0 within bracket. Set
\[
 b=(\mathbb E_ξ s^6/\mathbb E_ξ s^2)^{1/4}\in[L,S],\qquad
 θ=\mathbb E_ξ s^2/b^2=(\mathbb E_ξ s^2)^{3/2}/(\mathbb E_ξ s^6)^{1/2}\in(0,1)
\]
by strict Jensen for Y=s², x³. Then ξ and subprobability θδ_b have equal s² and s⁶ moments. This does not imply equal mass. Let spatial square B centered side length a=π√12 s0, contained in a sufficiently large fixed disk K_R (this is an example for such R, not arbitrary small disk). On B put
\[
 U(x)=C\sin(π(x_1+a/2)/a)\sin(π(x_2+a/2)/a),\quad U=0 \text{ outside }B.
\]
Nonnegative, positive interior. Smooth Dirichlet interior eigenfunction −ΔU=λU, λ=2π²/a²=1/(6s0²). Distributional extension satisfies Δ_x U=−λ U dx+σ, σ=−∂_n U dS≥0 on boundary, nonzero, by integration by parts with U boundary zero. Corner singular point terms absent: piecewise smooth square boundary Green identity for Dirichlet smooth U; normal derivative integrable continuous along each side, values vanish at corners. σ mass λ∫U by testing with constant1 on support. Choose C>0 so 6σ total=1−θ. Then Q=6σ/(1−θ) is positive boundary-supported probability, ∫U/s0² dx=6σmass=1−θ. Define actual positive normalized joint laws
\[
 P^+=ξ\otimes Q,\quad
 P^-=θ\,δ_b\otimes Q+δ_{s0}\otimes(U/s0^2)dx .
\]
Both true mass1, P^+ spatial singular, P^- has diffuse component mass1−θ>0. Their weighted differences μ2=−U dx, μ6=−s0^4 U dx both AC (matching boundary weights), μ0=(1−θ)Q−U/s0² dx=6Δ_x U. Thus μ0+6Δμ2=0 exactly, same actual even signed row (3), AND leading AC consequences μ2,μ6, but μ0≠0. This only separates these necessary constraints from desired one-world conclusion, not entire actual optical law. Indeed this very example violates additional actual full-law necessary condition (6). On N=∂B, singular part μ4=m4 Q, m4=Eξ s⁴−θ b⁴=E Y²−sqrt(E Y·E Y³)<0 by strict Cauchy–Schwarz on Y^{1/2},Y^{3/2}. Δμ6 singular part −s0⁴(1−θ)Q/6. Thus singular part of a4 μ4−a6 Δμ6 equals [a4 m4+a6 s0⁴(1−θ)/6]Q, nonzero since a4=−12i/π times negative m4 and a6 positive imaginary. Therefore these two physical source worlds cannot have identical actual complete ordinary means. No counterexample to one-singular-world full-law uniqueness asserted. Additional exterior relations (already (6)) go beyond the parity and separate AC necessities. One-world singular to broad comparator remains unresolved under this parabolic apodizer.

## Scope
This proof uses **literal** parabolic amplitude, finite known fixed shape, real normalization E=π/3 and same actual square full ordinary line-of-sight plane mean over open 2D patch. Not an arbitrary radial apodizer/no unknown optical shape or efficiency/calibration. Positive singular versus broad competitor stronger theorem remains established for finite concentric disk-step by constant central parity, but cannot transfer to this polynomial pupil by that step. Here exact full joint uniqueness proved only for singular spatial total-variation marginal of the signed difference. Example is deliberately a lower-order necessary row counterexample and is proven not to be a full-law alias. No finite pose list, statistical counts or practical precision, hardware or computation. Independent math/physical audit requested.
