**New recovery-stage standalone author proof, independently statically audited; not an original historical byte stream.** Copy guard: choose fixed odd p≥3 and p>k; any auxiliary point has identical conditional reference kernel. No all-orders or direct Fourier claim.

# Standalone proof: a fixed finite spectral C^k prior does not remove the closing-gap incident-count obstruction

**Manuscript proof donor, for independent re-audit.** This reproduces the existing fixed-width high-order shell result as one self-contained mathematical proof. The experiment is the actual bounded-pose square **HIT/MISS** law at fixed true incident count, not a directly observed Fourier collar or a fixed-retained-count experiment. No new rate, numerical example, optical run, data or instrument premise.

## Proposition

Fix any finite integer k≥0. There is a fixed ideal clear-Airy model with known registered phase, a fixed compact positive reciprocal-cutoff band, a fixed known smooth positive incident spectrum and continuous known efficiency, a strict compact source/shape prior, and constants g₀,c_*,Δ_*>0 with the following property. For every g∈(0,g₀) there are two actual normalized nonnegative conditional source families with one common spectral C^k envelope and common compact support. They agree with the same fixed supplied post-shear conditional profile throughout the known gap |s−s₀|<g and fixed exterior, have the same optical state, and have true selected scalar shears separated by Δ_* independent of g. Yet for n≤exp[c_* log(1/g)/g] true science incidents, every common bounded causal pose policy and estimator has worst squared-error RMSE at least Δ_*/4 on these two worlds (after reducing g₀ if needed). Any separately paid reference stream at their common actual point state contributes no likelihood separation. All constants may depend on the fixed finite k and prior; there is no claim of one envelope controlling all orders or an optimal count.

### 1. Fixed optical law and a local vanishing adjoint test

Let s=1/κ∈[l,u]⊂(0,∞), l<s₀<u. Choose fixed uniform probability density q>0 on the band and a(s)=1/η(s)=a₀+λ|s−s₀| with a₀≥1, λ>0. The selected target is the true incident aggregate, before η; chromatic displacement is zero. The normalized clear-Airy radial Fourier transfer is
H(z)=(4/π)∫_z^1 sqrt(1−r²) dr for 0≤z≤1, and H(z)=0 for z>1.
At fixed spatial frequency ξ and w=|ξ|², the physical transfer H(s√w) solves
L_w H=[(1−ws²)∂_s²+ws∂_s]H=0
distributionally on the band. For w>0 verify inside the active region from H′_s=−(4/π)√w sqrt(1−ws²); H″_ss is locally integrable up to its actual transmitting edge and H,H′ vanish continuously there, so no boundary delta remains. For w=0 the transfer is constant. Thus for every compact smooth spectral test b (which may depend polynomially on w)
∫ H(s√w) L_w^*b(s,w) ds=0,
L_w^*b=(1−ws²)b″−5ws b′−3wb.
This is a true physical cutoff identity and involves no inverse transfer.

Put x=s−s₀, G₀(w)=1−ws₀², and choose a **fixed odd** integer p>k (enlarge to at least three if convenient). We require a test b with both a p-fold local zero of L_w^*b and a nonzero target coefficient at w=0. Define polynomials B₀=G₀^p, B₁=0, and
G₀ B_{j+2}=w s₀(2j+5) B_{j+1}+w(j+1)(j+3) B_j,  j=0,…,p−1.
Indeed B₂ is divisible by G₀^(p−1), B₃ by G₀^(p−2), and the recurrence then makes B_m divisible by G₀^(p−m+1) for 2≤m≤p+1. Hence every displayed quotient is polynomial; no division takes place at a physical edge. Fix ω∈C_c^∞((l,u)) equal to 1 in a fixed neighborhood of s₀, and put
b(s,w)=ω(s) Σ_{m=0}^{p+1} B_m(w)x^m/m!.
By Leibniz differentiation, ∂_s^j L_w^*b(s₀,w)=G₀ B_{j+2}−ws₀(2j+5)B_{j+1}−w(j+1)(j+3)B_j, hence zero for j<p. On the fixed neighborhood where ω=1 this implies
C(s,w):=L_w^*b(s,w)=x^p Q(s,w)
for a polynomial Q in s,w. At w=0, B₀=1 and all other B_m vanish, so C(s,0)=ω″(s) globally and Q(s,0)=0 on the inner neighborhood. Fix L>0 with [s₀−L,s₀+L] and a fixed open enlargement strictly inside this neighborhood and inside [l,u]. Keep enough margin for the mollifier and for a complex disk in s centered at s₀ and of radius between L and s₀.

### 2. A fixed-width, smooth correction clearing the exact gap

We construct a real odd correction R_g, supported within the fixed inner neighborhood, such that R_g(x)=x^p for |x|≤g, its moments through degree 2M+1 are exactly zero for M≍log(1/g)/g, and its derivatives through order k tend uniformly to zero.

Set h=g/10, g₁=g+h and D_g=[−L,−g₁]∪[g₁,L]. For real odd test polynomials xP(x²) with deg P≤M, prescribe the exterior moment functional
ℓ_P=−∫_{−g₁}^{g₁} x^p · xP(x²) dx.
Its interior magnitude is at most C_p g₁^(p+2) sup_{[0,g₁²]}|P|, and the exterior L¹ norm of the test is exactly ∫_{g₁²}^{L²}|P(u)|du (including both symmetric halves). Real Markov on [g₁²,L²] gives
sup |P|≤C_L(M+1)²∫_{g₁²}^{L²}|P|.
To check this form, take a maximizer and an inward interval of length proportional to (L²−g₁²)/(M+1)² on which the derivative bound preserves half the maximum. Real Chebyshev exterior extrapolation from [g₁²,L²] onto [0,g₁²] then amplifies by at most
T_M((L²+g₁²)/(L²−g₁²))
=cosh(2M artanh(g₁/L))≤exp(C M g/L).
The ordinary exterior bound follows from alternating Chebyshev extrema; a violating scaled polynomial would create an extra outside root as well as all intervening roots. Hence ℓ is a bounded functional on this polynomial subspace of L¹(D_g), of norm at most
C_{L,p} g₁^(p+2)(M+1)² exp(C M g/L).
Real Hahn–Banach extends it without norm increase, and the L¹ dual supplies a bounded real representative on D_g. Its odd part preserves every odd moment functional and the sup norm. Define R_raw as that odd representative on D_g, x^p on [−g₁,g₁], and zero off [−L,L]. Oddness removes all even moments, and construction gives the odd cancellations through 2M+1.

Fix ε∈(0,p−k) and set M=floor[c(L/g)log(L/g)] with c>0 sufficiently small once and for all, so the extrapolation exponential is at most a fixed multiple of g^−ε. The resulting full sup bound, including the prescribed interior part, is
‖R_raw‖∞≤C g^(p−ε) log²(1/g).
The correction must not be smoothed with an arbitrary positive kernel. Instead choose a fixed real even **signed** C_c^∞ kernel ψ, supported on [−1,1], of unit integral and zero moments from 1 through p. For existence take (p+1)/2 distinct dilations of a fixed even smooth unit bump: its even moments scale by the corresponding even powers of the dilation; the constraints on its mass and even orders through p form an invertible Vandermonde system. Odd moments vanish automatically. Define R_g=ψ_h*R_raw with ψ_h(x)=h^−1ψ(x/h). Its sample points when |x|≤g stay in [−g₁,g₁]; the exact polynomial reproduction gives R_g=x^p throughout the actual gap. The binomial expansion of each convolved monomial preserves all the canceled global moments through degree 2M+1. The support expands only by h, inside the reserved margin. Derivatives obey
‖R_g^{(j)}‖∞ ≤ ‖R_raw‖∞ h^−j ‖ψ^{(j)}‖₁
                 ≤ C g^(p−j−ε) log²(1/g),  0≤j≤k.
The kernel has been used to construct a signed **difference of profiles**, never as a physical photon probability or spectral filter.

### 3. Actual nonnegative normalized sources and the unchanged true shear separation

Choose χ∈C_c^∞(ℝ²) nonnegative, even and centered, with ∫χ>0, supported in a fixed inner region. Write T=∂₁²−∂₂². Choose a fixed smooth normalized centered f₀ of compact support, bounded below on a neighborhood of supp χ, with diagonal positive covariance strictly within the chosen aligned shape/size prior. In spatial Fourier one may write the signed conditional perturbation u_{g,s} as
û_{g,s}(ξ)= [a(s)/q(s)] [C(s,|ξ|²)−R_g(s−s₀)Q(s,|ξ|²)] (Tχ)̂(ξ).
The R_g term only uses the polynomial Q in its supported inner region. At every fixed s this is a finite **real** linear combination of compact spatial derivatives (−Δ)^jTχ on the fixed inner support. Hence the mass and each first moment vanish by integration by parts. Both worlds f_{±,s}=f₀±b_*u_{g,s} are pointwise nonnegative normalized densities, with f₀/2 reserve on the perturbation support if the positive b_* is small enough **once**, independent of g. Indeed p is fixed, the untrimmed coefficients have bounded sup and the correction sup is uniformly small. Their spatial support is uniformly fixed. Exactly on the known gap the bracket vanishes, since C=x^p Q and R_g=x^p. On all fixed exterior colors outside the spectral perturbation support both worlds equal f₀ as well. Those are given effective **post-shear** conditional profiles; an assumption of equality of known exterior intrinsic profiles would be a different model.

The actual conditional spectral derivative bound includes multiplication by a/q, not merely smoothness of the nominal adjoint. On each side of s₀ that multiplier has fixed C^k bounds; in the genuine gap the bracket is exactly zero and all endpoint jets of the smoothly extended bracket match its zero continuation. Thus the efficiency kink is masked on the actual comparison, and the above derivative estimate gives one fixed C^k bound on each normalized conditional density, uniformly in s and spatial position and hence also in spatial TV norm. A fixed compact band away from zero makes the same finite-order assertion in κ=1/s by the chain rule. Constants and b_* can depend on the prescribed k and derivative reserve; no all-orders-uniform limit is inferred.

Only the w⁰ term of the Fourier bracket contributes to second spatial moments, since Tχ is already a quadrupole and subsequent Laplacians annihilate moments of order ≤2. That term is exactly ω″, since Q(s,0)=0 wherever R_g is supported. Accordingly the true incident aggregate covariance difference is independent of g: its scalar spectral coefficient per signed perturbation is
∫ q(s)[a(s)/q(s)] ω″(s) ds = ∫ a(s)ω″(s) ds = 2λ ω(s₀)=2λ
by a″=2λδ_{s₀}. The spatial covariance coefficient of Tχ is diag(2,−2)∫χ. Thus the two aggregate true covariances are T₀±4 b_* λ(∫χ) diag(1,−1), with exact unchanged center and trace. For small b_*, both are strictly positive and inside the fixed reserve. Write them as T_±. Each can be realized as an aligned determinant-one shear S_±=T_±^{1/2}/(det T_±)^{1/4} of an intrinsic aggregate with covariance sqrt(det T_±) I: simply apply S_±^−1 to all the corresponding conditional effective profiles. The fixed compact support and C^k spectral bounds survive each fixed pullback, and the intrinsic size reserve is strict. The positive aligned shear factors are distinct (their diagonal covariance ratios differ), so any fixed standard monotone scalar shear convention has separation Δ_*>0 independent of g. This imposes aggregate tensor isotropy, not per-color radial symmetry.

### 4. The actual bounded square residual and the incident likelihood bound

For bounded registered poses z let H_±(z) be the actual probability that the incident photon is transmitted and lands in the translated physical square. Its true complement, including loss and every landing outside the square, is MISS. The spectral weight is qη, without conditional renormalization. The untrimmed C part has identically zero difference on the entire real Fourier plane by the true-cutoff adjoint calculation. Therefore the actual hit-probability difference is minus 2b_* times
∫ R_g(s−s₀) K_Q(s,z) ds,
where K_Q is the actual square-integrated clear-Airy kernel applied to Q(s,−Δ)Tχ. To bound it, for real s>0 make the spatial frequency change ξ=ζ/s in its Fourier representation:
K_Q(s,z)=(2π)^−2 s^−2∫_{|ζ|≤1}
 H(|ζ|) × Q(s,|ζ|²/s²) × (Tχ)̂(ζ/s) × 1̂_square(−ζ/s) × exp(iζ·z/s) dζ.
Signs of the bounded Fourier phase follow the common convention and do not affect the estimate. This formula extends analytically in s to a fixed disk centered at s₀ of radius R>L+h with R<s₀, for all sufficiently small g. There is no complex norm ambiguity: |ζ|² is fixed real and 1/s² is an analytic scalar. The compact spatial and square Fourier factors are entire in their vector arguments; pose boundedness and the fixed disk away from zero bound them uniformly. The Airy factor is integrated only on the fixed real unit disk and is never differentiated through a moving edge. Thus K_Q has a fixed uniform complex bound independent of g and of the bounded pose.

The Taylor polynomial of degree 2M+1 at s₀ integrates to zero against R_g. Cauchy's remainder on its fixed support gives
sup_z |H_+(z)−H_−(z)| ≤ C ‖R_g‖₁ ρ^(2M+2) ≤ C exp[−c log(1/g)/g]
for some fixed ρ<1 and c>0. The constants depend on the fixed shell and derivative order, not on g. This is a raw bounded square mean estimate, not a full-real Fourier discrepancy of that exponential size.

For the actual Bernoulli denominator, for every s, compact source position x and bounded pose z, the integral of the normalized Airy intensity over the translated square is strictly between zero and one. The intensity is nonnegative and nonzero on both some open subset inside that square and some open subset outside; it cannot vanish identically on any open region. Continuity and compactness in s,x,z give fixed uniform lower and upper reserves. The known efficiency has a fixed positive lower bound and is ≤1. It follows that H_± and 1−H_± have fixed positive lower bounds in the actual incident law. Hence either one-shot directed KL is at most its Bernoulli χ² bound,
(H_+−H_−)²/[H_−(1−H_−)] ≤ C exp[−2c log(1/g)/g],
or symmetrically with the worlds swapped.

A common bounded causal policy chooses each next pose by the same conditional kernel given the realized prior transcript, including any policy randomness or separately paid actual point record. In the KL chain rule these pose kernels contribute zero when conditioning on the same transcript. Given the current pose, the current true incident's raw categorical law is exactly the Bernoulli just bounded, so a deterministic cap of n true science incidents contributes at most C n exp[−2c log(1/g)/g]. At a same-state point exposure the conditional reference kernel is identical in the two worlds and contributes zero, even when its registered pose is chosen from the common history; nothing conditions on equal realized reference draws. This is not a statement about unknown flux, a postselected sample of hits, or a point whose actual optical state differs between worlds.

Taking c_*<2c and g₀ sufficiently small makes the joint total variation at most 1/2 for n≤exp[c_*log(1/g)/g] by Pinsker. Convert any real shear estimator to a nearest-world classifier. On the wrong classifier output, squared estimation error is at least Δ_*²/4; the average of the two classification errors is at least (1−TV)/2. Thus the worst of the two RMSEs is at least Δ_* sqrt[(1−TV)/8]≥Δ_*/4, as claimed.

### Scope of the necessity

The known gap and exterior remain exact, the layer test and moment cancellations preserve the fixed true selected covariance pair, and all hidden differentiability requirements concerned with the source priors are on the actual physical conditional profiles, not on the untrimmed signed test alone. The upper limit on n is a conservative existence lower in this declared compact fixed-C^k model. It neither estimates a necessary count for all optical systems nor is it a claim about direct Fourier observations, all-orders Gevrey spectra, Poisson mean budgets, measured readout, practice or optimality.
