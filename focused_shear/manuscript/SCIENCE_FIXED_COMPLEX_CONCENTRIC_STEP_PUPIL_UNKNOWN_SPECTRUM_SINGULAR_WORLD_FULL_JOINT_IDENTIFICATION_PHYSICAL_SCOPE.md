# Optical proof admission candidate: unknown-spectrum singular positive world for fixed finite concentric complex radial step pupil

**Exact optical inputs verified; extension candidate pending independent mathematical audit.** Generalizing the independently accepted ordinary unknown-incident-spectrum singular-world theorem for fixed known clear/hard annular pupils requires only the optical central signed parity and native clear exterior weighted coefficients below. The previously accepted finite concentric complex disk-sum pupil supplies both. No broad diffuse inference, arbitrary apodization, material phase guarantee or finite-dose claim.

## 1. Actual calibrated normalized pupil and source law

Use known complex radial pupil amplitude

    A(ξ)=sum_{j=1}^J c_j 1_{|ξ|≤r_j},
    0<r_1<...<r_J=1, c_j complex, c_J≠0,

with equal radii consolidated and zero coefficients removed; actual outer active radius normalized to1. Finite concentric piecewise-constant zones are represented by differences of zone amplitudes. Known fixed relative complex coefficients and radii in normalized pupil coordinate across wavelength, under known calibrated reciprocal outer cutoff s in pinched positive compact [L,S], L>0. This is a stipulated wavelength-invariant normalized shape under dilation, not speculation about physical OPD/material phase dispersion. Same known pupil/state, unit admitted gain/zero shift, actual registered native square of finite positive area.

True incident source arbitrary positive joint probability P(ds,dx) on [L,S]×K_R, finite fixed disk K_R. Unknown true spectral marginal may be atomic or vary between worlds; unknown measurable spatial law, not assumed point/common finite component. One actual ordinary HIT or pooled true MISS per admitted incident, exact complete real mean on a nonempty open 2D pose patch. Compare actual two positive probabilities. Assumed singularity is of one true world's **integrated spatial marginal**, not per-color atoms, not its signed zero mean, not an empirical sparsity measure. The corresponding actual normalization is one incident at the declared admitted plane, not normalized by survival or captured counts. Overall absolute entrance-pupil throughput is separate and not equated to a clear disk by this normalized pupil chart.

The accepted physical finite-step pupil identity (see SCIENCE_FIXED_FINITE_CONCENTRIC_COMPLEX_RADIAL_PUPIL_SINGLE_LINE_DC_ODD_EXTENSION.md and math PASS) is

    H_A(y)=Z^-1[sum_j w_j P_clip(y/r_j)
                       +2 sum_{j<l} Re(c_j conjugate(c_l)) C_jl(y)],
    w_j=|c_j|² r_j²>0 for active disk coefficients,
    Z=pi^-1 int |A|² dξ>0,

where C_jl(y)=pi^-1 area(D_{r_j} ∩ (D_{r_l}+2y e)) is the exact real unequal overlap. Normalize H_A(0)=1 by expansion of energy, not by ignoring complex cross terms. Ordered cross pairs combine to real coefficients because overlap symmetric. Fixed complex coefficients allow sign-changing **real radial** normalized OTF; magnitude≤1 by autocorrelation Cauchy–Schwarz, zero at/above actual outer cutoff y=1. Real physical spatial incoherent intensity is proportional to squared modulus of Fourier amplitude, hence radial, nonnegative, unit normalized. Known positive scale law pi_s(z)=s^-2 pi_1(z/s) (true OTF H_A(s|k|)); common bandwidth |k|≤1/L. Positivity of actual source and intensity not affected by sign changes of transfer.

## 2. Genuine central optical parity supplies actual total aggregate and native clear sum

Choose fixed 0<δ_c<min_j r_j and, if J≥2, all (r_l−r_j)/2. For true real 0≤y<δ_c, every same-radius clear disk overlap is active and every unequal overlap saturated at r_j² (j<l). Define exact signed cross constant

    C_sat=2 sum_{j<l} Re(c_j conjugate(c_l)) r_j² ,

so Z=sum_j w_j+C_sat by actual norm, even if C_sat negative. The native analytic central expression is

    H_A^nat(y)=Z^-1[sum_j w_j P(y/r_j)+C_sat],

where P(0)=1, P'(y)=−4 sqrt(1−y²)/pi and P(y)+P(−y)=2 on native disk. This signed identity is not physical negative-frequency clipping.

Let Δ be actual finite joint signed difference of two true positive worlds. Actual complete raw square field equality on real open 2D patch gives global equality by compact bandwidth/analyticity; integrable normalized square field, known square Fourier factor nonzero near DC yields F(k)=int H_A(s|k|)exp(−ik·x)dΔ=0 near zero. For each real unit e, define entire same-source G_e(z)=int exp(−iz e·x)dΔ(s,x). On the strict common central signed real intervals |t|<δ_c/S (and near-zero square-factor margin), actual optical native signed zero germs are

    A_±(z)=Z^-1 int [sum_j w_j P(±sz/r_j)+C_sat]
                               exp(−iz e·x)dΔ(s,x).

These agree with true signed (positive/negative t) physical field on their respective real intervals; same source factor, not conjugated. Their arithmetic average is exactly G_e because Z=sum_j w_j+C_sat. Hence G_e=0 entire and all-real-direction Fourier uniqueness gives actual unweighted **total** spatial marginal equality Q^+=Q^− even with unknown/unequal spectra. No per-color flux info used, no extra channel.

Adding/subtracting C_sat G_e=0 from the scaled positive central expression gives genuine all-color active native clear-sum zero:

    sum_j w_j int P(sz/r_j) exp(−iz e·x)dΔ = 0 near0.

This is the mathematically identified central clear sum of the actual pupil, not independently observed clear arms or an actual partial-cross sheet. Continue it to the common upper half plane by already verified native P_+ branch: all scales s/r_j>0 fixed bounded positive, roots ±1 real boundary, compact x and s give uniform holomorphic integration. No need to infer all actual noncentral separate cross/clear fields or assign continued optical values as measured.

## 3. Exterior coefficient check and singular-support proof mechanism

Use accepted exact native normalized clear primitive exterior

    P_+(z)=(2i/pi) z² − (2i/pi) Log z + b_P
                           + sum_{n≥1} p_n z^-2n ,
    p_n=(i/pi) int_0^1 v^(n−1) P_clip(sqrt v)dv ,
    0<|p_n|≤1/(pi n).

For each scale P_+(s z/r_j), insert in same genuine zero native clear sum; take upper real boundary for t≥max(2,2/L) (all s t/r_j≥2 as r_j≤1). Here literal physical OTF is extinct; analytic exterior values are proof consequences only. Define μ_f(A)=int f(s)1_A(x)dΔ. Constant, Log t and log r_j terms multiply actual G_e=0. Remaining exact all-direction Fourier weighted identity is

    a t² muhat_2(te)+b muhat_log(te)
                 + sum_{n≥1} c_n t^-2n muhat_(-2n)(te)=0,

    a=(2i/pi) sum_j |c_j|²,
    b=−(2i/pi) sum_j |c_j|² r_j²,
    c_n=p_n sum_j |c_j|² r_j^(2+2n),

where subscript 2 or -2n denotes weight s² or s^-2n and log denotes log s. These coefficients are for the unnormalized inferred clear sum (division by Z would multiply all by same nonzero known scalar). Every one nonzero; all w_j self weights nonnegative, at least one positive, cross terms no longer present since truly saturated constant at central anchor. Inner radius factor in leading exterior z² exactly cancels its r_j² self area weighting; odd cross sign not relevant. Bound |c_n|≤sum_j w_j/(pi n) since r_j≤1. Spectral finite variation D=||Δ||TV≤2 and s≥L give negative-power weights ≤D L^-2n, log weight bounded. Geometric tail uniform all directions, no unknown spectral marginal density or phase branch selection.

Thus identical all-angle exterior mechanism as the audited clear/hard theorem: μhat_2(k)=O((1+|k|²)^-1) uniformly in direction, implying true total weighted signed 2D spatial μ_2 AC with H^r density r<1 by Plancherel. Positivity and **common actual unweighted spatial marginal** Q force the broad positive competitor onto the singular true world's area-zero spatial N; projected joint total variation singular. Every weighted μ_f bounded by a fixed scalar times this singular variation. Therefore μ_2=0, then μ_log=0, then each fixed negative even weighted μ_-2n=0 in order using nonzero c_n and same tail argument. No known common s² mass premise (unknown spectra), no uniform n/phase margin rate. Together with μ_0=0, density of continuous spectral polynomials in s^-2 on positive compact bracket and continuous spatial product tests would force Δ=0, including originally unknown spectral marginal. This is the direct candidate inheritance of the accepted fixed clear/hard proof, with all optical-specific coefficients verified above; independent math review requested before promoting it.

## 4. Strict scope

Fixed finite concentric complex disk-sum normalized ideal pupil, wavelength-invariant known relative amplitude/phase under calibrated dilation, ordinary full-band true unit-gain exact open 2D square HIT/MISS law, one genuinely singular **integrated** spatial positive world against broad positive compact competitor. No arbitrary radial apodizer or infinitely many radii with missing uniform strict saturation gap. No arbitrary wavelength-dependent phase/morphology tying, unknown throughput, uncertain cutoff map/registration, actual material realization, selected-union extension, finite sampling/noisy stability, practical detector count or hardware claim. Sign-changing H permitted since positivity is of actual normalized PSF and true joint source. No optical execution or new measurement.
