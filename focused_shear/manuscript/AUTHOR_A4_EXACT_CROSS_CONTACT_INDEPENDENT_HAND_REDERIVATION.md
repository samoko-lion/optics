# v223 proof hardening: independent hand rederivation of the exact cross-contact log scalar null — PASS

**Reviewer priority.** The most vulnerable actual raw-scalar block in A1–A8 is A4 at exact cross contact, not the finite-step coloring algebra. Strict overlap admits smoothing slack, but the sharp binary/joint count at equality needs an ordinary bounded spectral density on a closed hull of exactly the cross width. A formal Mellin cofactor with an extra convolution hull, derivative of a jump, atom, or only nonzero spin covariance would not prove this. Re-read exact accepted coefficient donor `SCIENCE_HARD_ANNULUS_LOG_CROSS_TOUCHING_EXACT_POSITIVE_ALIAS.md` (17,805 B) and actual unspun raw-log transfer `SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS.md` (9,675 B). Below independently rederive the algebra, nonzero contrast, support and physical restoration. No numerical root/integration/optical execution. PASS, no defect found.

## 1. Actual positive-domain Mellin ratios

Fix 0<ρ<1, ell=(1−ρ)/2, u=(1+ρ)/2, θ=ρ², a=ell²,b=u²,Q(v)=(v−a)(b−v). These a,b are squared overlap thresholds, NOT log width or source subband endpoints. Known actual normalized annular transfer is [P_clip(y)+ρ²P_clip(y/ρ)−2C(y)]/(1−ρ²), literal clipped clear and mixed actual overlap. Define H*(p)=∫y^{p−1}P_clip(y)dy, C*(p) likewise, for Re p>0. Integrate the true clear derivative −4√(1−y²)/π on [0,1]:
H*(p)=4/(π p)∫_0^1 y^p√(1−y²)dy.
Beta recurrence under y² substitution gives H*(p+2)/H*(p)=p(p+1)/[(p+2)(p+4)]. Iterating telescopes
H*(p+2j)=H*(p) [p/(p+2j)] r_j(p), r_j=∏_{h<j}(p+2h+1)/(p+2h+4), r0=1.
For actual cross derivative on ell<y<u, −C′(y)=4√Q(y²)/(π y), define entire D_j(p)=∫_ell^u y^{p+2j}(−C′(y))dy. On positive Mellin half-plane integration by parts of actual bounded C (constant saturation at0, zero above u) gives D_j=(p+2j)C*(p+2j). This uses no nonphysical branch or negative-order actual Mellin value.

## 2. Polynomial two-clear syzygy (check by one monomial)

Use Euler D_v=v∂v and for polynomial B(v) let
A_B(p,v)=θ(p+2D_v+1)(p+2D_v+3)B
 −(1+θ)v(p+2D_v+4)(p+2D_v+3)B
 +v²(p+2D_v+4)(p+2D_v+6)B.
Write coefficients A_{B,j}(p) in v (degree≤2 in p). On B=v^n only j=n,n+1,n+2 appear. Multiplying them by respective r_j produces common factor r_n(p)(p+2n+1)(p+2n+3) times θ,−(1+θ),1. Their sum vanishes; after weights θ^{n+1},θ^{n+2},θ^{n+3}, the sum is θ^{n+1}[θ−θ(1+θ)+θ²]=0. Hence for every B both ∑r_j A_{B,j}=0 and ∑θ^{j+1}r_j A_{B,j}=0 exactly rationally. This proves outer and scaled-inner cancellation independently after restoring p+2j factor, not assumed simultaneous physical component observations.

## 3. Fixed polynomials and positive cross pairing (no evaluation of integral)

At p=0 expand A_B:
T B=P_2 D_v²B+P_1D_v B+P_0 B,
P_2=4(v−1)(v−θ), P_1=8θ−14(1+θ)v+20v², P_0=3θ−12(1+θ)v+24v².
These follow directly from 4D²+8D+3,4D²+14D+12,4D²+20D+24 in three product terms. Since D_v²=v²∂v²+v∂v, T=v²P_2∂v²+v(P_2+P_1)∂v+P_0. Positive physical cross weight in v=y² is ω=(2/π)√Q/v on [a,b]; D_j(0)=∫v^jω(v)dv. Put A=vP_2, E=P_2+P_1. Formal ordinary adjoint on interior satisfies
T*ω=(2/π){(A√Q)''−(E√Q)'+P_0√Q/v}.
Differentiate sqrt Q twice and multiply by v Q^{3/2}, obtaining polynomial
N=[v(A''−E')+P_0]Q²+v(A'−E/2)QQ'+(v A/2)QQ''−(v A/4)(Q')².
Thus T*ω=(2/π)N/(v Q^{3/2}). Degree N≤6 (A deg3, E deg2, Q deg2). At b=u², Q=0, N(b)=−b²P_2(b)(Q'(b))²/4>0 since ρ<u<1, θ<b<1, P_2(b)<0 and Q'(b)=a−b≠0. So N is nonzero polynomial on physical interval.

Choose B0=Q^7, B1=v Q^7 N. Two integrations by parts against ω and T B1 legitimate: B1 and derivative vanish at least order7/6; sqrtQ and derivative O(dist^{1/2}) and O(dist^{−1/2}); boundary terms zero, each remaining term integrable (adjoint singularity at worst dist^{−3/2} times B1). It follows
∫ω T B1=(2/π)∫_a^b Q^{11/2}N² dv>0
(strict positivity on an open set from N nonzero).
Let a_j=A_{B0,j}, b_j=A_{B1,j}; S_a=∑a_j D_j, S_b=∑b_j D_j. Thus S_b(0)>0. a_0(0)=3θ B0(0)=3θ(−ab)^7<0; polynomial constant coefficient only, NOT physical integration at v=0. B1 has factor v, and Euler derivative doesn't decrease monomial degree, so b_0(p)≡0. Degree B0=14,B1≤21, degree A_B≤degB+2 hence max j≤23.

## 4. Three true Mellin cancellations and the indispensable SAME closed hull

Set F_j=(p+2j)(a_j S_b−b_j S_a), zero-padding. Then on Re p>0,
∑H*(p+2j)F_j=pH*(p)∑r_j(a_j S_b−b_j S_a)=0;
∑ρ^{p+2j+2}H*(p+2j)F_j=ρ^p pH*(p)∑θ^{j+1}r_j(a_j S_b−b_j S_a)=0;
∑C*(p+2j)F_j=S_a S_b−S_b S_a=0.
Critical observation: each F_j is LINEAR combination of D_k with polynomial coefficients, not products of independent D transforms; the products in last displayed pairing are verification only. Hence source support is one cross hull, not sum of two.

Let w=−log y, J=[−log u,−log ell]. D_k=LT[η(w)e^{-2kw}], LT with e^{-pw}, η=(4/π)√Q(e^{-2w}) on exact closed J, zero outside (dy Jacobian removes 1/y). Because B0,B1 divisible by Q^7 and A_B has at most two v derivatives, EACH coefficient of p^h (h=0,1,2) in A_B(p,v) has factor Q^5. This is ordinary polynomial divisibility at two distinct roots a,b (Euler multipliers v cannot lose zeros, successive derivatives lose at most one each at each root). Thus S_a,S_b are sums of degree≤2 polynomial p multipliers of ordinary densities η Q^5 times real polynomial in e^{-2w}. At each endpoint Q(e^{-2w}) has simple zero (a,b>0), so these densities vanish as one-sided dist^{11/2} times smooth factor. Zero extension C^5, derivatives up through fifth continuous compact and boundary zero (fifth dist^{1/2}); no delta. Externally a_j,b_j degree≤2 and p+2j degree1; total derivative order≤5. By compact ordinary IBP p LT g=LT g′, each F_j inverse is finite linear combination of at most five such derivatives, bounded continuous real density on exactly J, zero endpoints. **This regularity accounting is the sharp contact proof's main human verification gate.** No convolution, smoothing increase, derivative-of-delta or unbounded endpoint density allowed.

## 5. Actual reciprocal spectral coefficients and physical zero-field restoration

At contact U/L=u/ell, translate all log densities from J by τ=log L+log u to actual [log L,log U] (same width), transforms multiplied common e^{-pτ}. Wider band same exact contact hull can embed interior. If g_j is shifted inverse, set f_j(s)=s^{2j−1}g_j(log s), so transformed source evaluation P_j(p)=∫ s^{−p−2j}f_j(s)ds by ds=s d log s. Bounded ordinary true coefficients on exactly admitted band, no derivatives after zero extension.

Each actual radial component Y_K(r)=∫ K(rs)Σ r^{2j} f_j(s)ds bounded continuous on r≥0, compact upper support from positive lower s. Its true Mellin on Re p>0 by y=rs is exactly row ∑K*(p+2j)P_j(p), zero. Fubini justified absolute weight since finite sum, compact spectral/upper r support and bounded near0. Fix σ>0; ordinary L¹ Fourier transform of e^{σ t}Y_K(e^t) equals the Mellin row on vertical line (sign convention irrelevant for zero), hence identically zero a.e. then physical continuity yields Y_K=0 ALL r≥0. Combining normalized annular components gives literal full radial null. No unphysical interpolation substituted as observation.

DC target sign: F0=p(a0 S_b−b0 S_a), F0(0)=0, F0′(0)=3θ(−ab)^7 S_b(0)<0. Common translation leaves derivative unchanged because F0(0)=0. Thus ∫ f0=0, ∫log(s/sref)f0=−P0′(0)>0. True outer actual zero linear cusp coefficient c1∫s f0=0. The two separate clear actual cubic coefficients (divide inner by ρ²) are
c3∫s³f0+c1∫s f1=0,
c3ρ^-3∫s³f0+c1ρ^-1∫s f1=0,
c1=−4/π,c3=2/(3π).
Subtract ρ^-1 times first ⇒ c3(ρ^-3−ρ^-1)∫s³f0=0, true cubic unchanged. This separation is important: A4 changes log while preserving 1,s,s³, regardless of clear guard.

## 6. RAW incident positive lift (not covariance)
Take real nonnegative smooth unit χ compact inside spatial int K (can choose translated small ball), and signed joint density v(s,x)=Σ f_j(s)(−Δ_x)^jχ(x). The true spectral marginal is f0(s)ds, higher compact Laplacians integrate0. Fourier perturbation χhat(k) times literal radial null above =0 at every real k; registered-square actual fields equal. Total signed mass0, true log contrast positive and 1,s,s³ unchanged. Common normalized uniform spectral baseline on actual entire band and smooth unit spatial baseline with positive floor on compact derivative support, fixed sufficiently small ±ε gives genuine unit positive worlds. No fixed supplied q, monochromatic sample condition or target covariance. If local contact subband in a finite-step label of constant color interiors, signed ordinary density a.e. that same color even when boundary assignment differs, so its actual marked field null, other marked fields unchanged, pooled MISS unchanged. This proves proper A4 lower at exact cross contact and wider edge-wing use in v213; not arbitrary mask lower.

**Decision PASS.** Main human reviewer should reproduce §§2–5 line-by-line (especially N endpoint sign, derivative budget, same-hull transform and actual Mellin restoration). The two independent contact equality witnesses, clear and cross, are distinct; this closes the most support-sensitive exact log one without relying on strict-overlap limit or old covariance lift. No submission/priority guarantee, finite-noise, hardware, or broader encoder inference. Original accepted dependency leaves and audits still accompany author draft.
