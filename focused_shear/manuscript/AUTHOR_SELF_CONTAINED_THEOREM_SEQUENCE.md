**New dated author-only notes, not original historical streams, human verification, priority or submission readiness.** The uniform theorem sequence is supplemented by later exact known nonuniform-weight and rank7 data-testable audits. No new noisy rate inferred.

# Author-only mathematical theorem sequence | exact targets, observations and calibration

**Notation.** Let s=κ⁻¹ have a known incident probability law ν on a compact interval I⊂(0,∞). Use the unit-mass clear circular Airy intensity PSF P_s with OTF H(s|k|), where H(u)=(2/π)(arccos u−u√(1−u²)) for 0≤u≤1, and H=0 for u>1. For a fixed registered square W, pose x, pre-optical position z and known bounded continuous displacement d(s), define
\[
K_x(s,z)=\int_W P_s(x+u-z-d(s))\,du .
\]
A conditional source law F_s is normalized to one and has one common compact spatial support. The broad classes used for converses admit local smooth positive-baseline perturbations, an active spectral-density floor and support/tensor reserves. A prescribed continuous target weight τ≥0 is normalized by ∫τdν=1; the target is the centered covariance Σ_τ of z under τν. If the selected intrinsic aggregate covariance is an unknown positive scalar times the identity, then the corresponding symmetric positive-definite det-one shear is
\[
A=\Sigma_\tau^{1/2}/(\det\Sigma_\tau)^{1/4}.
\]
Throughout, exact identification means equality of complete per-incident category probabilities on a nonempty open real pose patch implies equality of the claimed target. Every finite n is a count of true incidents, including MISS. Optical calibration is part of the declared mathematical model, not measured evidence.

## 1. Exact untagged covariance classifier

Let η(s)∈(0,1] be known continuous efficiency before aperture capture, let d be known, and let the incident spectrum have positive interior density. Observe only HIT of mean \(\int_I\int\eta(s)K_x(s,z)\,F_s(dz)\nu(ds)\) and its true MISS complement. For the broad class above, the selected pre-optical covariance is identifiable **iff**
\[
a=\tau/\eta\in\operatorname{span}\{1,s\},\qquad a\,d_i\in\operatorname{span}\{1,s\}\quad(i=1,2).
\]
A failed condition admits actual positive compact alternatives with equal full HIT/MISS laws and different selected covariance; under the corresponding positive isotropic-intrinsic prior they can have different true shear. The scope distinguishes τ=1, throughput weighting τ=η/∫ηdν before the square, and conditioning on recorded HIT, which is not this target.

## 2. Sharp source and shear boundaries under one affine tag, with a target-only upper

Now fix known unit or common constant gain, \(d(s)=(s^2,s^4)\), and one known nonconstant affine probability tag in s that splits HIT into two exclusive marks; MISS stays separate. Let the normalized F_s be measure-valued polynomial in s of maximum degree D_src. Use the incident aggregate target τ=1 and its positive isotropic-intrinsic prior. The fixed known spectral law is precisely one of the two rows below.

| Incident law in s | Last degree of exact full-source identification | First full-source alias | Last degree of exact shear identification | First different-shear alias |
|---|---:|---:|---:|---:|
| Uniform reciprocal cutoff, q(s)=C | 23 | 24 | 24 | 25 |
| Uniform cutoff κ, q(s)=C/s² | 25 | 26 | 26 | 27 |

At D_src=24/26 respectively, **every** full-law alias preserves the true aggregate centroid and covariance; some such aliases change the conditional source, understood up to ν-almost-everywhere equality. The positive changing-shear witnesses at the next degree do not impose equality of intrinsic scalar size. For D_src≤24/26 in the corresponding fixed laws, one admitted fixed real iid two-dimensional pose design and actual categorical records give a sufficient worst-case shear RMSE
\[
C\exp[-c\log n/(\log\log n)^2],\quad n\ \text{sufficiently large}.
\]
This is target-only: no stable conditional-source recovery at the alias boundary, matching lower or algebraic rate there. The earlier algebraic upper on D≤7/9 remains a distinct stronger bound on the smaller classes. Order eleven is sharp only for the specified normalized single-index cross-jet detector, not for actual measurements.

## 3. Exact coding minima in a different ten-HIT-cell chart

Return to the broad arbitrary compact color morphology class, now with conditional helicity sublaws \(F_{s,\sigma}\), \(\sigma=\pm1\), of total mass one across both signs; no separate sign spectrum, signed total or source side record is supplied. Take known unit gain and \(d=(s^2,s^4)\). Set \(D_0(s)=(1+s^2)^2\). The fine HIT cell (j,σ) has mean
\[
p_{j\sigma}(x)=\int_I h_j^\sigma(s)\!\int K_x(s,z)F_{s,\sigma}(dz)\nu(ds),\qquad
h_j^\sigma=1/12+\sigma^{j\bmod2}s^j/(24D_0)
\]
for j=0,…,3; the fifth port is the complement of these four at each sign. Pooled true MISS has mass \(1-\sum p_{j\sigma}(x)\). All codes change only reporting of the ten fine HIT cells, not optics or incidence.

| Allowed code family | Exact result on the common broad prior |
|---|---|
| One fixed deterministic partition of the fine HITs | Minimum **9 HIT groups**, plus MISS: every ≤8 partition aliases; splitting any four original ports by helicity attains. |
| One fixed known column-stochastic map Q from fine HITs to visible HITs, with fresh coin independent of latent state conditional on the fine HIT cell, and no fine label, coin or setting recorded | Tuned existence minimum **4 visible HIT outputs**, plus MISS. For strictly positive channels, the minimum for an open neighborhood of exact identification with the **actual code known** is **9 outputs**: an open dense subset succeeds at nine, and below nine generic maps alias. Tuned exceptions do not create an open success neighborhood. |
| Fixed list of known binary partitions, selector announced before the mark independently of the event conditional on pose, with common positive setting overlap | Minimum **5 distinct settings**. Five settings have ten joint HIT statuses plus either five setting-marked MISS statuses or one unannotated MISS. Nine singleton settings suffice to reconstruct all fine conditional probabilities, not individual hidden marks or an optical minimum for that richer task. |

For the explicit attaining static four-splits, tuned private-four, fixed positive-allocation announced-five and certified compact known-code private-nine neighborhood, known calibrated actual-law iid uppers and adaptive lowers on the shared strict witness class match **functional** \(\exp[-\Theta(\log n/\log\log n)]\) shear RMSE scale. The upper and lower designs and constants need not coincide. These are not rankings across receivers, output-read counts or guarantees for arbitrary exact-attaining codes.

## 4. Unknown fixed routing and independently paid reference

**Unknown-code experiment.** In the same chart let the actual positive constant Q be unknown within a sufficiently small maximum-column-TV ball of radius δ about the certified nominal nine-output code. With no informative side record, the **worst exact feasible-law shear diameter** over jointly varying source and Q is Θ(δ), even if each witness code would identify shear if supplied. This is not temporal optical drift, not a claim for every field, and not a same-Q alias. The floor survives unlimited science incidents. A corresponding iid upper continues only the actual raw science discrepancy by the chart's subpower modulus, then adds the directly holomorphic calibration residual linearly in the finite nominal germ comparison.

**Separate calibration experiment.** Let source-independent reference control a have a known original ten-cell HIT vector p(a) per true incident, and observe routed mean Qp(a) through the very same actual fixed Q. The whole unrestricted positive-interior column-stochastic Q is identified exactly iff the p(a) span ℝ¹⁰. In a genuinely paid fixed finite full-row-rank table \(P\) with least singular value \(\sigma_{\rm cal}>0\), reference counts \(N_l\) give a sufficient RMS column-TV uncertainty proportional to \(\sigma_{\rm cal}^{-1}\sqrt{\sum_l1/N_l}\), capped using the nominal δ uncertainty. This contributes a term separate from the science fit, not a new science count. The distinct calibration and known-code science lower floors combine by **maximum**; calibration count scale \(\min\{\delta,N_r^{-1/2}\}\) is proved on the admitted ambient gauge experiment, with \(N_r=\sum_lN_l\), not as optimal dependence on \(\sigma_{\rm cal}\). Truly paired reference labels require actual same-incident original and routed marks; a conditional-count multinomial argument assumes a fixed/nonreactive design or a valid adaptive replacement.

**Target-only deficient reference.** One specified rank-eight table attains exact shear on its prescribed exact center-response fiber \(QP=Q_0P\), with two missing pure aggregate directions, invertible known-marginal DC moments and a reserved tuned row inverse. This does not recover all of Q. Within that fiber the audited iid science upper and fixed-\(Q_0\) adaptive lower match the functional chart scale in true science count. Rank≤4 cannot guarantee target success over the admitted perturbable interior; some rank-nine designs fail, ranks five through seven remain open. A fixed known nonpure mixture with only routed reference labels is a particular exact obstruction, not a universal rank-deficiency theorem. Finite noisy reference counts do not certify exact fiber membership: the separate leakage bound uses a small ambient **Frobenius** neighborhood in which the anchored shadow Q♭=Q−(Q−Q₀)PP⁺ remains positive and conditioned. For exact P and reference error certificate r_cal, the sufficient leakage term (||R̂−Q₀P||_F+r_cal)/s_min⁺(P) enters after science continuation.

Each theorem uses its declared record and reserves. No detector implementation, real-system transfer, practical dose, unrestricted encoder bound, priority or submission claim. Author reconstruction only; no new searches, data or runs.
