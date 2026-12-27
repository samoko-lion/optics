# Unknown common point and finite-N spectral atoms: a guarded sharp W1 and location theorem from an actual axial line
**Guarded analytic theorem, independent mathematics and physical reviews PASS.** Fixed known normalized clear disk or fixed known hard annulus with 0<ρ<1, actual same calibrated native square of side w>0, positive reciprocal-cutoff bracket [L,S], L<S, unit gain and zero chromatic displacement. Each world is a true unit incident law ν(ds)δ_a(dx), with arbitrary at most N spectral probability atoms (collisions and zero weights allowed) and one unknown common point a in a fixed compact set on the known side of the fixed actual axial line. Assume the optical outer-edge aperture guard
\[
 A(u)=\int_{-w/2}^{w/2}e^{iuy}dy,\qquad \min_{s\in[L,S]}|A(1/s)|>0 .\tag{G}
\]
For example w<2πL suffices. Let I be a fixed compact real side-aligned axial interval of positive length. Write a_1 for the longitudinal point coordinate and d≥0 for its transverse distance (known side resolves sign); for a horizontal line at b, d=|b−a_2|. For two worlds denote δ=||J_+−J_-||_{C(I)}, their actual HIT mean discrepancy (ordinary pooled MISS opposite). Under (G), a finite fixed constant gives
\[
 |a_{+,1}−a_{-,1}|+|d_+^2−d_-^2|\le C_N δ,\qquad
 W_1(ν_+,ν_-)\le C_N δ^{1/(2N-1)}.\tag{1}
\]
Here W1 spectral cost is |s−s'|. In particular when the known-side point set has d≥d0>0, both point coordinates have uniform Lipschitz stability, and the joint W1 (Euclidean ground cost in (s,x)) satisfies the sharp exponent 1/(2N−1) since fixed point shrinking spectral binomial pairs give its ceiling. If the known side includes d=0, the proof instead gives joint exponent min(1/(2N−1),1/2) and spectral exponent unchanged; for N=1 the transverse half-power is forced only if the admitted point set actually contains a normal one-sided approach to a point on the line. No assertion without (G), no optimal constants or grid sizes, no arbitrary diffuse competitors or variable wavelength map, no finite counts, noise, covariance or operation.

## 1. Native line pair and local physical outer-rim expression
For e=d² and t relative to the point's longitudinal coordinate, define
\[
 W_e(v)=A(v)\cos(\sqrt e\, v),\quad K(s,t,e)=(2π)^{-2}\int e^{iut} A(u)W_e(v)H(s\sqrt{u^2+v^2})\,du\,dv .\tag{2}
\]
Use the power series in ev² to define this function even at e=0 and holomorphically in e. The physical literal normalized square capture on the line is (2), by radial and square symmetry; not a stripe or additional observation. Actual J(p_1)=∫K(s,p_1−a_1,e)dν. The scaled compact-frequency integral (change k to k/s) shows K holomorphic for complex s away from zero and entire in t,e, locally uniformly; each fixed real s derivative has polynomial growth in real t on compact other parameters, so finite s-jet derivatives are tempered distributions and commute with actual longitudinal Fourier transform, as in the already audited fixed-point confluent theorem. The centered K and its s,e derivatives are even in t; translation derivative −∂_t is odd. For physical s,e, 1D Fourier transform in t equals (2π)^−1 A(u) times
\[
 F(s,x,e)=\int_x^\infty (y-x)^{-1/2} W_e(\sqrt{y-x}) H(s\sqrt y)dy,\qquad x=u^2 .\tag{3}
\]
The two transverse signs and Jacobian give exactly (3).

Fix s_0∈[L,S], B(s)=s^−2 and x near B(s_0)>0. For s in a neighborhood of s_0, only the literal outermost clear-overlap disk branch can contribute to (3): for the hard annulus the other (inner, unequal cross) outer endpoints in normalized radial argument are respectively ρ and (1+ρ)/2, both <1. Choose the neighborhood so all y≥x that contribute have s√y beyond these endpoints, hence all other actual clipped terms identically zero. Clear disk: directly same outer term. Write P(r)=(4/π)∫_r^1 √(1-v²)dv, for r≤1 near1. Then
\[
 P(r)=(1-r)^{3/2}\frac4π\int_0^1 l^{1/2}\sqrt{2-(1-r)l}\,dl,
\]
positive analytic factor at r=1. The normalized hard annulus outer term is P(r)/(1−ρ²). Above r=1 it vanishes identically. Using 1−s√y=s²(B(s)−y)/(1+s√y), we obtain locally the actual clipped expression
\[
 H(s\sqrt y)=(B(s)-y)_+^{3/2}c(s,y), \quad c \text{ real analytic},\quad c(s_0,B(s_0))>0.\tag{4}
\]
Choose u>0 near 1/s_0, so x=u² is a smooth invertible chart; set h=B(s)−x. For h>0 substitute y=x+hv, v∈[0,1] in (3); for h<0 integral zero. This gives exactly on the local chart
\[
 F(s,x,e)=h_+^2 Q(s,e,h),
\]
\[
 Q(s,e,h)=\int_0^1v^{-1/2}(1-v)^{3/2}
              W_e(\sqrt{hv})c(s,B(s)-h(1-v))dv .\tag{5}
\]
Here Q analytic in (s,e,h) for a local fixed neighborhood by compact integration with integrable beta weight, even entire W_e as function of its squared argument, and protected c. Its leading constant is
\[
 Q(s,e,0)=w c(s,B(s))\mathrm B(1/2,5/2)>0
\]
independent of e. Since
\[
 W_e(\sqrt z)=w+O(z),\qquad \partial_e W_e(\sqrt z)=-w z/2+O(z^2)
\]
uniformly on fixed compact e (including 0), (5) yields
\[
 \partial_e F=h_+^3 R(s,e,h),\quad R(s,e,0)=-\tfrac w2 c(s,B(s))\mathrm B(3/2,5/2)\ne0 .\tag{6}
\]
The displayed h_+ powers are literal physical clipping. Their distribution derivatives in s are valid for the local Fourier restriction: for all s close, actual F_s is (5) in a common x chart and its distribution pairing is differentiable via translation of h=B(s)−x and analytic smooth Q. For s derivatives beyond cutoff regularity, commute tempered t Fourier transform as explained and differentiate this local pairing, never assume global ordinary differentiated OTF values.

## 2. Joint confluent tangent independence under (G)
Fix a reference physical a_1,e, and any finite spectral probability ν supported on finitely many nodes. Let T be any finite spectral jet functional with positive real nodes in [L,S] (including arbitrarily high orders at any finite number; real coefficients sufficient). Consider actual whole-line tangent identity
\[
 T[K(\cdot,t,e)] + u_0\,\partial_{a_1}J(t+a_1)+v_0\,\partial_e J(t+a_1)=0\quad(t+a_1\in I).\tag{7}
\]
Here derivative ∂_{a_1} denotes translating the profile J in actual pose variable while holding ν,e fixed. Every term entire in t, so extends to all real t. Odd part in t is just u_0 times translation derivative. The physical J is strictly positive, nonzero and integrable on real line (square Fubini, normalized actual positive PSF). It cannot be a nonzero constant. Thus u_0=0.

For the remaining even identity take 1D Fourier transform in tempered distributions. Choose the **largest cutoff** κ=1/s_0 among the finitely many spectral nodes supporting a nonzero jet term of T or supporting ν (the latter only needed when v_0≠0). Work in a small two-sided positive u-neighborhood of κ excluding other cutoffs and strictly above all smaller cutoffs. Their actual transforms and s derivatives vanish there: they vanish on the same u-neighborhood for all sufficiently close real s. By (G) the common factor A(u) is nonzero in this neighborhood, so one may divide the local distribution by the smooth nonzero factor; chart x=u². Only the node s_0 remains, with scalar coefficients t_j on ∂_s^jF and ν mass m_0≥0 multiplying v_0∂_e F. Write j_* highest nonzero t_j if present. Use exact (5)–(6). B′(s_0)=−2 s_0^−3≠0.
* If j_*≥3, the highest point-supported distribution in ∂_s^{j_*}F is exactly 2 Q(s_0,e,0) (B′(s_0))^{j_*} δ^{(j_*-3)}(h), using distribution derivatives in the h coordinate (fixed x is opposite orientation; nonzero sign absorbed if writing δ^{(k)}(x−B)). This follows from differentiating h_+², whose third h derivative is 2δ(h), with every additional derivative increasing delta order by one. Derivatives hitting Q or lower derivatives of h produce lower-order point terms or regular locally integrable terms. More explicitly expand Q=Q_0+hQ_1 with analytic Q_1; h_+³Q_1 has point singularities of order at most j_*-4, and variation of Q_0,B′ in fewer than j_* h derivatives likewise lower. Hence lower-order spectral jets cannot cancel the highest point distribution; (6) itself is continuous. Therefore t_{j_*}=0; descend until only j≤2.
* Restrict to h>0. The j=2 derivative has nonzero constant term 2Q_0(B′)^2, while j=1 starts at h with coefficient 2Q_0 B′, j=0 starts at h² with coefficient Q_0, and ∂_e starts at h³ with nonzero R_0. Taking successive lowest powers forces t_2=t_1=t_0=0 and v_0m_0=0. This also applies if the node originally only supported ν or only T.
Remove eliminated T node and any zero v_0 terms, repeat finite descending cutoff induction. ν has positive total mass, so eventually a positive m_0 forces v_0=0 if not already zero; all T coefficients vanish. This proves joint independence of finite spectral jet functional plus longitudinal/transverse-square location tangents. Importantly, the proof uses only **local division at actual outer cutoffs** and need not divide by A at remote zeros elsewhere. If A(κ)=0, its simple zero could annihilate the j=3 delta and reduce higher ones; the above triangular argument cannot be used unmodified. This is an explicit guard, not an assumed extension of the earlier known-point near-DC independence nor proof of failure when the guard is absent.

## 3. Coalescence-uniform actual pair reserve, including unknown point
Use I compact with positive length and fixed admitted compact position set. Known-side exact one-line injectivity for a single common point and arbitrary spectral probability is independently established in previous actual line theorem (analytic equality, weighted Abel relative resolvent/DC parity, negative Laplace ratio); thus exact equal mean on I implies same ν,a_1,e. This holds under fixed unit-normalized chart, independent of (G); use here only for equal-state limit.

For any pair use σ=ν_+−ν_−, and choose the sorted union of **all** distinct support nodes of both probabilities, including nodes with exact mass cancellation. Size 1≤r≤2N. With fixed surrounding simple contour Γ enclosing [L,S] in s-holomorphy half-plane, define D_j f=(2πi)^−1∮_Γ f(z)/∏_{i≤j}(z−s_i) dz, j≤r. For actual distinct nodes, evaluations span these independent Newton functionals, so σ=∑ b_jD_j as a functional on analytic tests (all b real; b=0 if σ=0). The same divided differences extend continuously to sorted multisets with collisions via the contour, are finite jets there by repeated residues, and remain independent because D_j kills degree<j−1 and maps monic degree j−1 to1. For k=0,...,r−1 the moment triangular system m_k=∑_{j≤k+1} b_j D_j s^k has unit diagonal, coefficients uniformly bounded on compact multiset. Moment differences bounded uniformly by finite interval, so all b_j uniformly bounded (recursive finite triangular inverse). If spectra approach the same weak probability, all these moments tend to zero, hence b→0. This remains true for fixed r regardless of collisions of different nodes.

Set D=||b||_2+|a_{+,1}−a_{-,1}|+|e_+−e_-|. We prove uniform δ≥cD. If false, choose positive D pairs with δ/D→0. D uniformly bounded by previous argument and compact position chart, hence δ→0. Pass subsequence with fixed r, union multisets convergent in compact [L,S]^r, both spectra and position parameters convergent (space of at most N spectral probabilities compact by padded atomic weights/locations). Actual mean converges uniformly on I by jointly continuous kernel compactness. Exact equality in limit and accepted one-line injectivity imply both limits same ν,a_1,e, hence D→0 and b→0. Limiting ν is supported on limiting union, though the tangent independence above does not require that. Pass further subsequence with b/D→b*, location difference quotients Δa_1/D→u, Δe/D→v, satisfying ||b*||_2+|u|+|v|=1.

Split actual difference as spectral difference at plus point parameters plus position difference for ν_-:
\[
 J_+(p)-J_-(p)=\sum b_j D_j[K(\cdot,p-a_{+,1},e_+)]+
 \int [K(s,p-a_{+,1},e_+)-K(s,p-a_{-,1},e_-)]dν_-(s).
\]
Divide by D. First part converges uniformly on I by common contour and compact holomorphic uniformity to T[K] with T=∑b_j^*D_j at limit multiset. Second part is exact straight-line mean-value integral in real parameters (a_1,e), natural analytic extension in e at 0, compact domain of derivative bounds and uniform jointly continuous derivative fields; weak convergence of ν_- gives uniform limiting u∂_{a_1}J+v∂_eJ. No tangent realizability assumed, merely limit of actual normalized differences. This gives (7), since δ/D→0. Independence from §2 gives u=v=0, T=0; D_j independent even with collisions forces b*=0, contradiction. Uniform δ≥cD follows. This is a reserve at the actual physical data norm, not direct separate measured spectral/position rows.

## 4. W1 and location exponents, exact scope
By compact contour bounds each ∫s^k dσ=∑ b_jD_j s^k for k≤2N−1 is ≤C||b||≤Cδ. The previously dual-audited elementary moment-to-W1 inequality for r≤2N distinct support points gives W1≤C(max_{k≤r−1}|m_k|)^(1/(r−1)) for r≥2 (Lipschitz test mollify at h, interpolate on actual nodes, Newton coefficient norm≤C h^−(r−2), optimize h). Include r=1 as mass-zero trivial. Thus spectral W1≤Cδ^(1/(2N−1)), with compactly bounded constants and δ≤1. The reserve itself gives |Δa_1|+|Δe|≤Cδ. If d≥d0>0, |Δd|=|Δe|/(d_++d_-)≤Cδ/(2d0); on closed known side d≥0, |Δd|≤√|Δe|≤Cδ^1/2. Actual joint laws at one common point per world satisfy
\[
 \max\{|a_+-a_-|,W_1(ν_+,ν_-)\}\le W_1(ν_+δ_{a_+},ν_-δ_{a_-})\le |a_+-a_-|+W_1(ν_+,ν_-)
\]
by projection lower and any optimal spectral coupling with fixed spatial coordinates for upper. Hence on strictly separated known side joint uniform exponent1/(2N−1), sharp for any nonempty admissible point set via same fixed-point shrinking even/odd spectral binomial collision pair in positive interior of [L,S] (prior audited ceiling). On a closed half-plane the proven upper joint exponent is min(1/(2N−1),1/2); N≥2 same sharp exponent as fixed-point ceiling. N=1 possible half-power ceiling if admitted compact point set includes a point on line and inward normal displacements arbitrarily small: keep one known spectral atom and same longitudinal center, move d=0 to d=h, literal even holomorphic kernel in e gives uniform ΔJ≤Ch² on I, joint W1=h. No such ceiling from this example without admitted inward points; on strictly separated side N=1 Lipschitz.

Distinct scopes: unknown single common point in both candidate worlds, fixed calibrated normalized real clear disk or hard annulus, actual known square/line and cutoff-sinc guard (G), arbitrary finite spectral probabilities of same max N. No unknown point proof from known-point jet theorem alone; this separate rim/tangent proof supplies missing location independence. Do not claim for general pupil or arbitrary s bracket with A(1/s)=0, uncalibrated optical state, arbitrary spectrum, generic sparse joint atoms of different spatial positions, finite measurement counts, noisy stability/risk, covariance/shear, or experiments. Exact δ=whole fixed bounded real line segment sup; optical Fourier formulas are mathematical functionals of actual trace and not independently observed.

**Proof dependencies:** dual-audited exact single common point one actual axial line identifies longitudinal center, transverse magnitude and arbitrary positive spectrum `SCIENCE_KNOWN_PUPIL_ONE_COMMON_POINT_SINGLE_NATIVE_SQUARE_LINE_OFFSET_MAGNITUDE_AND_ARBITRARY_SPECTRUM_INDEPENDENT_DERIVATION.md`; dual-audited fixed-known-point sharp finite-N W1 and moment comparison `SCIENCE_FIXED_KNOWN_POINT_FINITE_SPECTRAL_ATOMS_ACTUAL_BOUNDED_LINE_SHARP_W1_HOLDER_EXPONENT.md`; prior shrinking binomial ceiling `SCIENCE_FINITE_SPECTRAL_ATOMS_COMMON_POINT_WASSERSTEIN1_HOLDER_EXPONENT_CEILING.md`. Independent mathematical and physical guard reviews PASS; no computations executed.
