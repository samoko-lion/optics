# Shrinking true incident band: a necessary effective-count condition even with its exact HIT label

**Archival status:** independent math and physical-scope PASS; matching consistency conditions in actual same fixed calibrated broad source class only, not minimax rate or practical count recommendation.

**Compact analytic candidate for independent review.** Fixed known calibrated normalized hard-annulus or quadrature-core pupil, perfect ideal band-indication mask, true fresh incident count and broad independent color-source class. An actual constant-contrast physical pair supported in the selected colors yields an exact coupling lower. Comparison with the separate actual iid upper supplies an asymptotic necessary/sufficient consistency condition under the compatible fixed guards, not a numerical dose, sharp risk rate, hardware statement or arbitrary-source-prior theorem. No execution.

## 1. Same admitted photon law, possibly changing known selected band

Fix a compact reciprocal outer-cutoff band [L,U], 0<L<U<∞, known normalized positive continuous **incident photon** density q(s), known normalized hard-annular or quadrature-core pupil as in the accepted energy/band target proof, declared unit gain, known zero chromatic displacement, and the same actual registered square. For each experiment let B_n⊂[L,U] be a known true selected spectral band (a measurable set is sufficient), with known deterministic prewindow mass m_n=∫_{B_n}q(s)ds∈(0,1). B_n may depend on the fixed true design count n, not on hidden morphology or realized captures. The selected target weight is tau_n(s)=1_{B_n}(s)/m_n, with conditional unit source normalization. Target covariance is computed from this true selected source mixture, then centered once. It is not a conditional covariance of those photons retained by the actual square.

Perfect ideal spectral indication means h_n(s)=1_{B_n}(s) **conditional on a true HIT**. The real categorical law for each incident at a registered pose p is

T_n(p)=∫_{B_n} q(s)J_s(p)ds,
O_n(p)=∫_{B_n^c} q(s)J_s(p)ds,
M_n(p)=1−T_n(p)−O_n(p).

Here J_s is the same actual normalized color-dependent square-capture kernel for both groups. There is exactly one actual outcome T/O/M per true admitted incident; MISS is pooled and has no observed color or group tag. All true n opportunities (possibly a deterministic upper cap on fresh incidents) are charged, not just tagged or captured draws. No additional source/point stream, spectral pre-filtering of the incidence distribution or data-dependent color selection is assumed. The conditional latent color of each fresh true incident has density q independently of the earlier recorded history and current predictable pose. This last fresh model condition is important: the proof is not about a physically resampled/reweighted entrance spectrum or frame-shared hidden state. Independent matched point records, if also charged, must have identical actual conditional kernels in the two worlds for the lower argument; none are needed in this known-pupil experiment.

Use the broad fixed source prior admitting independent measurable variation with color on a common compact spatial support and a strict positive smooth radial baseline's interior perturbation reserve at every s. No required spectral continuity or all-order derivative constraint is imposed; in particular it contains the bandwise step variations below. The exact selected covariance is a bounded tensor under this prior. If normalized physical shear is to be interpreted, impose a corresponding selected intrinsic-isotropy and positive-tensor/inverse-pullback support reserve. The witness can be taken inside such a fixed reserve by sufficiently small fixed spin amplitude. Otherwise the result is about the normalized pre-optical selected covariance tensor.

## 2. One fixed positive compact spatial pair realized only in the selected colors

Choose a fixed centered smooth radial unit spatial density f_0 with strictly positive values on a smaller compact reserve inside its fixed compact support; its covariance is μ I with μ>0. Let χ be a fixed centered radial nonnegative smooth compact unit bump supported strictly inside that reserve. Define W(x)=(∂_1²−∂_2²)χ(x). Compact integration by parts gives

∫ W=0,   ∫ x W(x)dx=0,   ∫ xx^T W(x)dx=2 diag(1,−1).

Choose one fixed sufficiently small ε>0 so f_0±ε W are nonnegative unit densities with the same support, strict positive baseline margin and positive covariance bracket. For example it suffices to bound ε|W| uniformly by half the baseline density on its compact support, and decrease ε further to fit the positive target-tensor and any physical intrinsic pullback reserve. Neither χ nor ε nor the spatial covariance margins depend on n, m_n or mask shape.

For each known B_n construct the two admissible source worlds

f_{s,n}^±(x)=f_0(x)±ε 1_{B_n}(s) W(x).

Every color outside B_n has exactly the same true conditional source f_0 in both worlds. Every color within B_n has the fixed actual positive source f_0±εW, regardless of s or the mass of B_n. Conditional masses remain 1 and centers 0. The true q spectrum, pupil, mask, pose policy and normalization are identical. These densities are bounded uniformly in s and n, spatially smooth compact and positive on the common reserve; the discontinuity at a band seam is permitted by the stated broad measurable-color prior. We have not multiplied any actual source conditional density amplitude by 1/m_n. The normalization is in the **selected target** only.

Indeed ∫ q tau_n f_{s,n}^± ds=f_0±εW for every n. Hence the actual selected normalized covariances are

Σ_n^±=μ I±2ε diag(1,−1),

independent of m_n and n. Their gap Δ=||Σ_n^+−Σ_n^-||_F is fixed positive (or take the scalar first diagonal entry gap 4ε, or the fixed nonzero aligned reduced-shear gap under its stipulated physical interpretation). Their selected centers coincide and trace agrees. No covariance of a signed distribution or unknown mass is being used. Small fixed ε keeps the two actual targets in any prescribed positive SPD bracket with the baseline strict interior and support slack.

Thus there is a constant selected target difference even as the prewindow selected spectral probability tends to zero. The **unselected** source mixture and actual raw band-weighted differences need not have constant gaps. In the observed T/O/M law the other-HIT probabilities are exactly equal across this pair, because the ordinary source variation is wholly within B_n. Tagged and pooled MISS probabilities can differ, with opposite probability increments.

## 3. Exact coupling lower for any same-budget predictable bounded-pose policy

Let an arbitrary common causal acquisition policy use a deterministic cap n of fresh true incidents at allowed registered poses, deciding the next pose from the previously recorded actual history and its own common randomization. With exactly n trials as a special case, couple the two worlds as follows:

- Use common independent latent incident colors S_1,...,S_n~q, independent of the already recorded history. These colors are internal to the genuine probabilistic forward model, NOT extra observed data. For a stopped policy, supplement the construction by unused independent latent colors until the deterministic cap, just for the probability argument.
- Use common policy random numbers so that while recorded histories agree the chosen poses agree. At any common history and actual s outside B_n, the two conditional sources and common pupil are identical. The actual square outcome conditional on s and that pose therefore has exactly the same law (always O on a physical HIT and M on MISS, with no T from that color); use the same fresh randomization to realize that mark in both worlds.
- Within B_n no identical mark coupling is assumed. On the event E_n that **all** n latent colors lie outside B_n, it is never needed. By induction the full actual recorded T/O/M histories and poses agree, and a stop decision on a common history also agrees. Any separately charged identical conditional reference channel can be coupled at its actual common history too.

This is a coupling of the actual complete recorded transcripts, not a proof that the observer sees S_i or knows the event E_n. Its success probability is at least Pr(E_n)=(1−m_n)^n by the known independent true spectra. Thus for the two real transcript laws P_n^+,P_n^- under that policy,

1−TV(P_n^+,P_n^-) ≥ (1−m_n)^n.                                  (1)

The bound holds even though the selected true color can be missed, never labeled on M, or indistinguishable in those trials. It is conservative in that the observer could fail to distinguish in additional coupled histories even if an incident color enters B_n. It does not require a positive probability floor or analytic PSF assumption beyond the actual two-world optical laws agreeing outside B_n. It holds for any allowed bounded-pose policy, and in fact the coupling itself does not require a bound on pose extent if the actual law and independent fresh color condition stay valid.

For any estimator of the selected scalar/tensor target in its chosen metric, average the two squared losses on the common submeasure of the transcript laws. The identity for Euclidean/Frobenius squared loss (or triangle inequality followed by the sum of squares for a metric) gives at each output at least Δ²/4 for the average of its two losses. Thus max MSE ≥ Δ²(1−TV)/4. For randomized decision use the common independent estimator randomization as part of its transcript. Combining with (1) yields the exact lower certificate over this admitted pair, hence over the broad prior:

R_ordtag^*(n,B_n) ≥ (Δ/2)(1−m_n)^(n/2).                         (2)

Here the risk is worst-case RMSE for the tagged T/O/M acquisition, with true n cap, optimized over allowed causal policies. Δ is the fixed target gap from §2; dependence on spatial prior/tensor scale only, not band mass. We use the shared broad prior in which these source pairs for all n are admitted. They are allowed to differ with the *known* selected B_n, as appropriate for a uniform minimax statement over a fixed prior of measurable color conditionals. No assumption of high-order uniform spectral regularity is hidden.

If n→∞ but n m_n≤C along a subsequence, then on that subsequence m_n→0 and for m_n≤1/2, log(1−m_n)≥−2m_n. Equation (2) gives R_ordtag^* ≥ (Δ/2)exp(−n m_n) ≥ (Δ/2)e^(−C)>0. Hence a necessary condition for uniform consistency of the true selected band target is

n m_n → ∞.                                                     (3)

When n m_n→0 the ordinary constant midpoint of the two fixed target values attains Δ/2 for this known pair, and (2) tends to that same value; optimal pair-only risk tends to Δ/2. No exact full-prior minimax value or stronger rate for n m_n→∞ is asserted. This is not just a captured-band-count statement. A zero observed T count can arise even when some incident colors fell in B_n, while the proof's no-band event has a true latent incident meaning. It charges all n in both worlds and demonstrates why preselecting a source sample with a different actual spectral law is not the same experiment.

## 4. Optional direct actual categorical KL check on the same compact guarded model

For comparison in the fixed compact parameter/source/pose ranges of the separate actual iid upper, the physical normalized point intensity is nonnegative, unit mass and real analytic. Its integral over a nonempty open square and open complement is strictly positive. Compact continuity in real pose, color, supplied known ratio and compact source position gives a common j_*>0 for actual HIT and MISS probabilities, before the ideal label. Integrating the actual conditional unit sources keeps this floor. Thus for our pair, p_T^-≥j_* m_n, p_M^-≥j_*, and p_O^->0 for each proper band (no uniformly positive bound on p_O as m_n→1 is required). Actual ΔO=0, ΔM=−ΔT and |ΔT|≤m_n, hence

D_KL(p^+(p)||p^-(p)) ≤ Σ_{c=T,O,M} (Δp_c)^2/p_c^-
                        ≤ m_n/j_*+m_n²/j_* ≤ 2m_n/j_*.

Any common causal action kernel at a shared history adds zero conditional KL and true n fresh steps give chain KL ≤2 n m_n/j_* (or a stopped cap via common padding). Ancillary identical reference adds zero. This gives the usual exponential two-point risk lower as well. Equation (2) is already sufficient, exact and does not need the floor; this KL calculation simply verifies that no band-mass factor is double-charged or spuriously omitted in the actual three-category record. In particular a fixed positive **tagged category floor independent of m_n** would be false for shrinking selected true mass; here its lower bound is proportional to m_n, just as the raw tagged mark probability is O(m_n). No claim of matching finite-count lower rate.

## 5. Compatibility with the separate finite-iid sufficiency and true model scope

The prior actual direct-score upper donor optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_20261223.md treats perfect h_B with actual mark score Y=1_T/m_B, zero on other HIT and true MISS, known true prewindow mass. Its conditional expectation is the target raw optical field and bounded score B_tau=1/m_B. The reviewed deterministic Legendre/guarded signed-optical reconstruction uses the normalized spectral probability q tau_n on fixed compact band [L,U], not a lower bound on its density or on m_n, and requires no smoothness in wavelength. Its constants are uniform over the fixed common compact source spatial support, supplied known compact nondegenerate pupil and real fixed iid fitting square with guarded signed DC neighborhoods. For scalar shear a uniform positive selected covariance floor is needed; for central covariance bounded support plus the same exact normalized moment construction suffices. The fixed source prior above may impose any such covariance reserve so long as it includes the chosen strict-interior spin pair.

That upper gives coefficient covariance PSD I/(n m_B), raw-moment bias ≤C exp(−cJ) with empirical score norm ≤C exp[J log(J+1)+C′J], so at effective variance scale N=n m_B→∞, choosing J of order log N/loglog N yields vanishing uniform reported target RMSE under the exact known band mask. All n true shots are recorded and paid. This is a sufficient fixed-iid estimator for the very same normalized coupled source law, not a conditional-on-retained experiment. Its current independent review status must be established before incorporating its quantitative statement into a manuscript; the lower here is independent of that review.

With that exact upper accepted on the common fixed source/pose/pupil class, (3) is therefore also sufficient for uniform consistency of the selected covariance for these known shrinking proper bands. A fixed iid design is permitted among the allowed causal policies, while the lower holds for every one. The necessity/sufficiency is an asymptotic condition on known prewindow selected incident mass and true n, not a matching RMSE rate, an optimal finite-band estimator, a practical numerical count threshold or a detector-read design. Additional spectral priors coupling the in-band and out-of-band source profiles, band-specific externally supplied source moments, a changed physical incidence sampling law, uncertain calibration/label leak, or narrower source templates could exclude this witness or change the upper and lower. No such conditions are assumed. No hardware, external data, optical simulation or numerical execution.
