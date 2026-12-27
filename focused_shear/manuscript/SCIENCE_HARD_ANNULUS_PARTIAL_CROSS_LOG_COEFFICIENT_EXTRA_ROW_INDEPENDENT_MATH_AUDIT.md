# Independent mathematical audit — hard-annular partial-gap logarithmic coefficient and extra rows

**PASS (exact-law sufficiency only).** Audited the frozen 72-line donor \`SCIENCE_HARD_ANNULUS_PARTIAL_CROSS_LOG_COEFFICIENT_EXTRA_ROW.md\` (10,275 B at initial read). This is a genuine addition to the prior lip-average row test, not a rank converse or a finite noisy bound. Static proof review only; no execution, data, or optical evaluation.

## 1. Physical gap and lip convention

Retain the same normalized known hard annulus, Z=1−ρ², ℓ=(1−ρ)/2>0, u=(1+ρ)/2, unit known admitted gain, q positive on compact [L,U]⊂(0,∞), common compact spatial support, zero chromatic displacement, fixed registered square/open 2D pose mean and known selected groups with uniform statuses on a fixed genuine real gap. The square-convolved field is spatial real analytic by bounded optical bandwidth, so actual exact patch equality implies equality of the real field and its Fourier transform everywhere. Nonzero square transform allows division on the gap except isolated ray zeros; continuity supplies the real missing points. For each ray e, Φ_s(t)=∫exp(−it e·x)dμ_s(x) is entire with uniform exponential-type bound, and complex continuation of the actual gap sum is not a separately observed branch.

For originally partial C at y∈(ℓ,u), native square roots positive and C'(y)=−4/(π y) sqrt(u²−y²)sqrt(y²−ℓ²). Toward 0<y<ℓ in the upper quadrant the second root is +i sqrt(ℓ²−y²); lower is −i. The first root returns positive. Integrating the physical primitive through the lower-edge arc gives the same anchor C(ℓ)=ρ², since derivative O(sqrt distance), hence the difference D=[C_up−C_down]/(2i) has real derivative
\[
D'(y)=-\frac{4}{\pi y}\sqrt{u^2-y^2}\sqrt{\ell^2-y^2}.
\]
Signs, factor 2i and common anchor verified. No conjugation of Φ_s is used: the two analytic continuations have the same entire source factor on the same positive real lip. The continuation domains and bounded contour routes are those checked in the earlier mixed-gap exact audit. Compact s-support keeps limits uniform for each fixed small positive t; no termwise t=0 limit of D is needed.

Write a=4uℓ/π. The even analytic function B(y)=sqrt(1−y²/u²)sqrt(1−y²/ℓ²) has B(0)=1 on |y|<ℓ. Integration of D'=−aB/y gives D(y)=−a log y+c_ρ+Σ_{j≥1}d_j y^{2j}. Its constant is uniquely fixed by the physical real anchor, and d_1=a(u^−2+ℓ^−2)/4. In particular a>0 for every fixed 0<ρ<1. The whole normalized gap sum F has cross coefficient −2/Z; all originally clear-active, cross-saturated and extinct contributions agree on the two lips. Thus
\[
-\frac Z2 \frac{F_{\rm up}(t)-F_{\rm down}(t)}{2i}
=\sum_{i\in P_I}\int_{B_i}q(s)D(ts)\Phi_s(t)\,ds
\]
contains precisely the originally partial-membership group sum, no residual optical term. This uses actual common known pupil and same exact gap expression, not independent measurements of lips.

## 2. Exact log/holomorphic decomposition, equality and moments

Since log(ts)=log t+log s at positive s,t, the preceding difference is −a(log t)G_P(t)+H_I(t), where G_P is the unnormalized preoptical aggregate characteristic on partial groups, and
\[
H_I=c_\rho G_P-aG_{P,\log}+\sum_{j\ge1}d_jt^{2j}G_{P,2j}.
\]
All G's are entire, including the log-weighted one because s≥L>0. For the series, on each closed disk |t|≤r<ℓ/U the analytic D remainder converges absolutely and uniformly in s; multiplying by Φ_s(t), bounded by exp(R|Im t|), and integrating finite q yields local normal convergence. H_I is holomorphic near 0 while the complete unaveraged gap difference need not be. This is the required separation.

Uniqueness verified for complex-valued holomorphic coefficients: if A log t + B=0 on positive t near 0 and A nonzero, let k=ord_0 A. If ord_0 B<k, divide by the lower power and use t^δ log t→0, a contradiction. Otherwise dividing by t^k leaves B/t^k bounded and A/t^k tending to a nonzero complex number, so the product with log t is unbounded. Thus A=B=0. Applied to the difference of two equal actual laws, exact equality forces G_P equality as entire functions and H_I equality near 0. No constructive stability conclusion from this division/analytic separation is assumed.

Differentiating H_I once at 0 gives H_I'=c_ρ G_P'−aG_{P,log}'. Twice gives H_I''=c_ρ G_P''−aG_{P,log}''+2d_1∑∫_{B_i}qs². The final correction known from unit conditional mass and fixed incident q; no latent source moment enters it. The donor's solved signs correct. With transform exp(−it e·x), multiply first derivative by i and second by −1. Evaluate axes and one diagonal to recover real raw tensor. Log weight is a signed row in general; raw moment identification applies without sign. A physical selected covariance requires a specified nonnegative weight (e.g. shifted log with known constant offset), known strictly positive mass, divide raw moments then subtract outer product of mean. Do not call arbitrary signed log-weight normalization a physical probability. Donor expressly has this guard.

Each average row R and new partial indicator row is a known linear combination of entire group characteristics G_i. Full column rank of any finite augmented matrix identifies each near 0 on every real ray by linear inversion. Entire identity extends each ray to all frequencies; Fourier uniqueness for finite compact measures then gives whole selected aggregate law. It is not individual per-color recovery, nor an exhaustion of full-law information.

## 3. Exact example checked using all four physical thresholds

ρ=1/2, ℓ=1/4,u=3/4,Z=3/4. W1=[1,2], W2=[21/10,3], contained in [1,4]. Reciprocal x=1/r copies for factors (1,u,ρ,ℓ):
W1=[1,2], (4/3)W1=[4/3,8/3], 2W1=[2,4], 4W1=[4,8];
W2=[21/10,3], (4/3)W2=[14/5,4], 2W2=[21/5,6], 4W2=[42/5,12].
First four W1 intervals connect continuously and cover [1,8], every W2 interval except its 4-copy lies inside that union, and 42/5>8. Exactly the two claimed components. Reciprocal reversal gives one intermediate open gap (5/42,1/8), central (0,1/12), and outer (1,∞). For r in the intermediate gap, every rs<3/8<ρ so both clear branches active for both windows. W1 rs<1/4 so cross saturated. W2 rs>(5/42)(21/10)=1/4 and <3/8<u, so cross partial strictly. Hence lip-average normalized coefficients (1+ρ²−2ρ²)/Z=1 for each band, same as central; outer row zero. Rank exactly one. Partial indicator on intermediate gap (0,1), independent of (1,1). Both group laws identified by the augmented rows. No missing real uniform-status gap or hidden extra physical spectral channel.

## Verdict and scope

PASS. Exact optical law on a nonempty open 2D pose patch, fixed known hard annulus and q, physical square, fixed two-window geometry/finite group generalization. Need all four radial transition intervals to define uniform-status gaps (including cross lower even when average increment there is zero). Added partial-membership indicators from exact log-coefficient uniqueness can rescue rank failure of the earlier average criterion; also exact raw log-weighted first and second moment rows. No full-law rank converse, no noisy log-coefficient estimator, no stability rate, no moving/growing gap or unknown-optics transfer, no instrument claim. No executions performed.
