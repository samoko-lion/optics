**Archive status 2026-12-24: independent mathematics and physical-scope review PASS for this restricted model.** Historical pending wording below retained. No actual device or numerical validation.

# Common quasianalytic derivative envelope: compact actual source class and qualitative iid consistency

**New bounded analytic corollary pending independent review.** The dual-audited exact Denjoy–Carleman effective-source theorem extends to qualitative uniform consistency on a fixed common derivative-envelope prior. Weak-star diagonal limits are shown to preserve genuine TV differentiability at every order, rather than assuming a bounded TV ball is norm compact. No numerical inverse modulus, rate, arbitrary smoothness, shrinking-set or apparatus claim. No execution.

## 1. Actual fixed model and common envelope

Use the exact theorem `SCIENCE_HARD_ANNULUS_QUASIANALYTIC_EFFECTIVE_SOURCE_ISOLATED_ENDPOINTS_EXACT_IDENTIFICATION.md`, independently dual PASS. Fixed known normalized hard annulus, fixed positive compact admitted [L,U], known positive continuous normalized q, zero known displacement, fixed registered physical square, common compact metric support K, known disjoint **full closed selected intervals** B_i=[l_i,u_i] of positive masses m_i with genuine gaps and isolated distinct clear activation/extinction endpoints as stated in that theorem. Actual one union HIT T, complement O, true pooled MISS, fresh true incidents and registered pose (including MISS). The previous fixed [1,4],[5,20], ρ=1/2 separated-stack rank-one example satisfies the isolated endpoint condition.

Fix ONE quasianalytic derivative sequence W_k=k!m_k, m_0=1, nondecreasing m_k≥1, W log-convex, Σ_{k≥1}W_(k−1)/W_k=∞, as in the exact theorem. Fix for each band a definite admitted reference conditional source law μ^0_s, and finite constants A_i,B_i'>0. Define an enclosing physical prior by requiring actual weighted effective reference differences

       F_i(s)=q(s)(μ_s−μ^0_s)

have representatives TV-C^∞ on the real open interval (l_i,u_i) with the common derivative-norm bounds

       sup_{l_i<s<u_i} ||F_i^(k)(s)||_TV ≤ M_{i,k}:=A_i (B_i')^k W_k
       for all k≥0.

The real conditional μ_s must still be genuine nonnegative compact unit probabilities on K. Equality of representatives is a.e. in ds. No complex extension or Taylor convergence is required: this includes the strictly nonanalytic quasianalytic example's weight sequence when admitted constants are chosen appropriately. This is an explicit stronger uniform envelope than local pair-dependent constants in the exact theorem. A nonempty prior given a common pairwise weighted-difference envelope embeds by choosing one fixed reference member. For any two members of the enclosing prior, their weighted difference is TV-C∞ with bounds 2M_{i,k}, hence satisfies the exact theorem's local quasianalytic premise.

The reference is a mathematical definition of a restricted source class, not a separately observed point reference. It permits merely continuous q and a fixed arbitrary measurable reference. A condition on unweighted μ_s alone with merely continuous q would not guarantee the exact theorem's weighted derivative condition; the prior here imposes that condition directly. The fixed full bands, K, q, reference and all derivative bounds remain unchanged with n.

## 2. Weak-star Arzelà–Ascoli and genuine norm derivatives in the limit

Fix one band [l,u] and suppress its subscript. Let M_k be the fixed bounds in §1. For a sequence of admitted difference representatives F_n, each derivative F_n^(k) is TV-Lipschitz on the interior with constant M_(k+1), by the Banach-space fundamental theorem on any closed interior subinterval. It extends uniquely in TV norm continuously to the two endpoints with the same bound and Lipschitz constant (the exact theorem did not need derivatives there, but the uniform envelope permits these extensions).

Choose a countable dense family of complex continuous test functions φ on compact metric K. For each k≥0 and each dense-family test, the scalar pairing s↦<F_n^(k)(s),φ> on [l,u] is uniformly bounded by M_k||φ||∞ and equi-Lipschitz with constant M_(k+1)||φ||∞. Scalar Arzelà–Ascoli and diagonal extraction over the countable family and all k give one subsequence on which each of these scalar functions converges uniformly on the closed band. Uniform TV bounds extend the pairing convergence uniformly to every φ∈C(K), by dense approximation. The limit at each s is a bounded linear functional of φ of norm ≤M_k, hence defines by complex Riesz representation a finite measure G_k(s) on K. All derivative pairings thus converge weak-star to G_k(s) uniformly in s for each fixed φ. The TV bounds pass directly and the Lipschitz inequalities pass by taking sup over unit C(K) tests:

       ||G_k(s)||_TV≤M_k,
       ||G_k(t)−G_k(s)||_TV≤M_(k+1)|t−s|.

In particular the limit paths G_k are norm-continuous, not just weak-star continuous. We now prove that G_k are the actual norm derivatives of G_0; this cannot be assumed from scalar convergence alone.

For each n the Banach-space fundamental theorem applied to the endpoint-extended derivative paths gives the identity on [l,u]

    F_n^(k)(t)−F_n^(k)(s)=∫_s^t F_n^(k+1)(v)dv

(the interior identity extends to endpoints by continuous limits). Take any scalar test pairing and use uniform convergence of both derivative indices along the subsequence to pass to the integral. Since G_(k+1) is TV-Lipschitz, its TV-valued Riemann integral exists on the compact integration interval; scalar pairings commute with it. Equality of all pairings implies the actual measure identity

             G_k(t)−G_k(s)=∫_s^t G_(k+1)(v)dv.

It follows on the open interval that G_k is genuinely differentiable in TV norm with derivative G_(k+1). Explicitly, by the latter's Lipschitz bound, ||[G_k(t+h)−G_k(t)]/h−G_(k+1)(t)||_TV≤M_(k+2)|h|/2. Iterate for every k. Thus G_0 is TV-C∞ with the same common derivative envelope, not merely a scalar weakly differentiable limit. No arbitrary TV norm compactness or analytic-series convergence was assumed. This argument uses all fixed finite derivative-order bounds and their respective next-order bounds, not a finite C^k prior.

On a common full ds-measure set for the countably many actual representatives, the sequence of weighted actual source measures q(s)μ^0_s+F_n(s) is real positive with total mass q(s). Weak-star convergence to q(s)μ^0_s+G_0(s) preserves nonnegativity against all nonnegative continuous tests, reality, and total mass. Since q>0, division gives a genuine unit conditional probability μ_s a.e.; fill any null exceptions arbitrarily. Its weak measurability follows from the fixed measurable reference and the norm-continuous G_0. The effective difference G_0 has exactly the admitted envelope. This step does not require q itself to be quasianalytic.

For any continuous test h(s,x) on the compact band×K, the pairings of the actual weighted measures against h(s,·) converge at each such s (weak-star convergence against every continuous x-function), bounded in absolute value by ||h||∞ q(s). Dominated integration therefore gives weak convergence of the actual positive joint band measures q(s)μ_s(dx)ds with their exact fixed spectral marginal q1_B(s)ds. Repeating over finitely many bands yields a compact actual joint-law prior: each sequence has a subsequence converging weakly to another admitted tuple, and the topology of finite measures on these compact metric products with fixed masses is metrizable. No TV compactness of the original sequence is claimed. If a more restrictive actual source subclass is not weakly closed, the enclosing envelope class gives a compact fit domain on which the exact recovery still holds, rather than assuming that subclass is closed.

## 3. Exact fiber constancy gives uniform inverse continuity

The true union raw square-capture map on the genuine fixed compact fitting square D is

    T(p)=Σ_i ∫_(B_i)q(s) ∫_K K_s(p−x)dμ_s(x) ds,

where K_s is the actual known normalized hard-annular native-square point capture. Its kernel is jointly bounded continuous on fixed compact color, source-position and pose domains; the actual clipped transfer is continuous and compact-bandwidth. Hence this map from the compact joint-law prior into C(D) with sup norm is continuous: weak convergence gives convergence on a finite pose net, common kernel uniform continuity extends it uniformly. The target θ comprising the finitely many normalized selected covariance tensors is continuous on the compact prior because bounded source coordinate/quadratic rows, known fixed positive prewindow masses and separate centering are continuous.

The accepted exact quasianalytic endpoint theorem applies to every such pair (their effective weighted difference has twice the fixed derivative bound), so θ is constant on every exact actual union field fiber. The earlier proof indeed concerns the actual complete pose mean on an open patch, not individual components or measured Fourier samples. Therefore the pairwise inverse modulus

 ω(δ)=sup{||θ(ν)−θ(ν')||: ν,ν' in this common-envelope prior,
                              ||T_ν−T_ν'||_(C(D))≤δ}

satisfies ω(δ)→0 as δ↓0. Otherwise compactness supplies convergent subsequences of violating pairs with equal limiting T but different limiting target, contradicting exact fiber constancy and continuity. This is uniform qualitative inverse continuity conditional on the fixed envelope, not a computable rate for ω. It is not obtained from mere C∞, nonquasianalytic weights, arbitrary individual analytic/derivative constants or from pairwise exact identifiability on a noncompact class alone.

## 4. Actual fixed-iid uniform covariance consistency

At n true independent fresh incidences use actual uniform iid registered poses on D and raw score I_T, zero on O/M. The same reviewed uniformly consistent raw mean estimation works without quasianalytic assumptions: bounded actual mark, fixed compact optical bandwidth/continuity giving common Lipschitz, and uniform real pose bins with occupancy and bounded mark concentration. It gives a deterministic sup-error allowance r_n→0 and common vanishing failure probability, using all true n. No latent color is observed.

Choose a deterministic finite admitted mean net with mesh tending to zero in sup norm (possible by compactness), each representative associated with its actual admissible group target. Select the nearest net representative to the raw mean estimate with fixed tie handling. This is measurable finite selection using actual recorded data. Truth's mean has an approximant in the net, hence fitted and true actual T-fields differ by at most 2r_n plus net mesh on the good event. Their covariance gap ≤ω(2r_n+mesh); uniform bounded target diameter controls exceptional squared loss. Thus the joint actual iid selected covariance RMSE tends uniformly to zero for this **fixed common-envelope geometry**. No target-specific physical shear interpretation without the separate positive tensor/isotropy premise.

In particular this gives genuine qualitative statistical recoverability for the earlier fixed rank-one geometry in the common quasianalytic effective-source envelope, which may contain nonanalytic functions. It does not give any quantitative inverse modulus, finite sample count, root-n/subpower rate, uniformity under varying DC envelope, arbitrary full-band shrinking mass sequence or application to generic smooth profiles. The fixed DC derivative envelope and exact quasianalytic theorem are the substantive conditions; the compactness step alone says nothing about the broad measurable optical problem. No simulation, numerical or optical execution.
