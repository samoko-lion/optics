**New author-only scope or prose note based on audited theory; not original historical stream, human signoff, priority, or submission claim.**

# Three code protocols | notation and exact proof roadmap

Author-only reconstruction aid. The results concern one specified calibrated ten-HIT-cell chart, not general encoders or a physical readout.

## Shared experiment and notation

| Notation | Meaning and common condition |
|---|---|
| n, ν(ds)=q(s)ds, s=1/κ | n counts **all actual pre-window incidents**, including those recorded as MISS. The known normalized **total incident spectrum** has a compact positive reciprocal-cutoff band and density bounded below on an active interior interval for the converses. There are no supplied per-helicity spectra or captured-count normalization. |
| F_σ(dz∣s), σ∈{+,−} | Subprobability of position z and helicity σ conditional on s, with the two masses summing to one. z is after the common physical shear but before chromatic displacement/diffraction. Conditional profiles may vary jointly with s and σ within a common compact support and strict local positive/tensor reserve. |
| Q, x, d(s), K_x(s,z) | Actual fixed registered square Q; its pose x ranges over an open real 2D patch for exact fields. Known d(s)=(s²,s⁴) and normalized clear-Airy P_{1/s}. The common unit-gain capture kernel is K_x(s,z)=∫_Q P_{1/s}(x+u−z−d(s))du, unchanged by port, helicity, routing or setting. |
| c=(j,σ)∈𝒞₀, D(s)=(1+s²)² | Ten conceptual fine HIT cells. Four numbered ports j=0,1,2,3 carry h_j^σ(s)=1/12+σ^{j mod 2}s^j/(24D); the fifth is their complement at each sign. No fine event is supplied to the estimator. |
| p_c(x), J_H(x), p_M(x) | p_(j,σ)(x)=∫h_j^σ(s)[∫K_x(s,z) F_σ(dz∣s)]ν(ds); J_H=Σ_c p_c and p_M=1−J_H. These are **one-incident** probabilities. A pooled MISS is a separate reported outcome; its fine cause is not known. |
| Σ, A | Incident aggregate centered covariance before d; positive intrinsic aggregate isotropy and det A=1 give A=Σ^{1/2}/(det Σ)^{1/4}. All three protocols target the same A. |

Knowledge of ν, Q, d and the fixed chart is the shared calibration, not an auxiliary source record. There is no independent signed total, unknown-field-resolving point reference, extra source measurement or hidden fine cell available to any of the three reports. The fine receiver appears as a hypothetical comparator in lower proofs, not as a shared recorded side channel.

## What changes in the recorded law

| Protocol | Conditional outcome law at known x | Exact result and what is logged |
|---|---|---|
| **Fixed deterministic pooling** | Fixed partition π of 𝒞₀. P(g∣x)=Σ_{π(c)=g}p_c(x); MISS has p_M. | **9 visible HIT groups** (plus MISS) attain; all ≤8 alias. No coin or setting. |
| **Fixed private stochastic routing** | Known nonnegative C_(g,c) with Σ_g C_(g,c)=1, fixed across poses/history. P(g∣x)=Σ_c C_(g,c)p_c(x). Conditional on fine cell c, a fresh coin has no further dependence on the latent incident. | **4 visible HIT outputs** (plus MISS) attain; all ≤3 alias. Neither fine cell nor coin is logged; there is no setting. |
| **Announced binary partitions** | Fixed list of binary π_ℓ. Known selector e_ℓ(x) is chosen before the mark, independent of latent event given x. P(L=ℓ,g∣x)=e_ℓ(x)Σ_{π_ℓ(c)=g}p_c(x); require positive overlap on a common open patch for sufficiency. | **5 distinct settings** attain; all fixed lists ≤4 alias. The assignment is known on reported HITs. With setting on MISS the joint MISS probabilities are e_ℓ p_M (15 total statuses); with unannotated MISS there is one p_M symbol (11 total statuses). The selector design is not a hidden fine event and does not duplicate a photon. |

## Proof roadmap

1. **Common optical step.** Exact open-patch square fields determine the physical signed spatial Airy branches; remove the square multiplier on a protected nonzero neighborhood. In common denominator D units the two branches give rows in a polynomial space ℛ and its companion U_ωℛ, with U_ω(s)=∫₀ˢ(1−ωv²)^{1/2}dv and ω=t² for signed spatial frequency t. Saturate analytic row combinations at ω=0 before testing which limiting weights are obtainable. Ordinary HIT supplies shifted first and second moments; the target weights Dd₁,Dd₂ supply the missing mixed first moments. Undo both phase cross terms, add the known pure phase second moment, then center and recover A.
2. **Static.** Splitting any four original ports by helicity supplies the sufficient weighted rows. For ≤8 groups, a same-helicity merge inherits a one-merge alias; otherwise two disjoint cross-sign merges already remove a required target from the saturated vector row space. Check the crossed cases, not merely one selected grouping.
3. **Private.** A positive fixed probability code realizes scalar aggregate rows spanning D, 1+s, s+s² and s³−5601/4507. The two removable Airy combinations supply s⁶ and s⁸, together with the lower-degree rows. For every ≤3-output channel, restrict the converse to the admissible fixed equal independent helicity submodel: the scalar row space contains D and has rank at most three. Both the ordinary and delayed confluence cases rule out Ds⁴; equality of helicity fractions is for the hard pair, not needed for the upper.
4. **Announced.** Use all-plus, its single-port sign swap at each of two odd ports, and both signs at each of two even ports. Conditional setting fields yield the aggregate low rows; then recover the same Airy companion targets. For any ≤4 fixed binary masks, the dimension cap alone does not finish the proof: the 0/1 mask constraints also rule out the final rank-one polarization exception in the saturated target comparison.
5. **Actual converse, not selected-jet loss.** In each lower argument the cutoff adjoint annihilates the complete transmitted rows, distributionally through the Airy edge. A phase-conjugated compact dipole perturbation of a positive baseline preserves flux and the aggregate center, gives different determinant-normalized shears in the same prior, and preserves all actual reported fields and the true MISS law. The hard pair can depend on the selected channel/list. For the announced lower it agrees for every mask on that list and every pose, hence also under common causal choices within the list.

The exact theorem is separate from the audited finite-dose iid uppers and true-n adaptive lower transfers for particular fixed calibrated designs. Neither statement gives a general channel bound, an efficiency ranking or a physical read saving. No external search, data, execution, or venue claim.
