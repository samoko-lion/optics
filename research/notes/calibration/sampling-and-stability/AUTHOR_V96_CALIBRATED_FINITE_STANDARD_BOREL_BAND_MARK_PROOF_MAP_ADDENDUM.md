# Proof-map addendum: calibrated finite and standard-Borel band-conditioned HIT marks

**Dated v96 author-only supplement.** Both theorems have independent mathematical and physical-scope PASS records. This extends the two-level proof map, not the main two-pupil target-space theorem. It is not a claim of general optical code optimality, hardware realization, finite-risk optimality or novelty.

## Common experiment

Work separately with each of the two named fixed known normalized pupils (hard annulus, fixed quadrature core); known positive continuous incident photon density $q$ on a fixed compact reciprocal-cutoff band, unit gain, zero chromatic displacement, registered physical square, bounded allowed poses including a genuine iid fitting square. The broad fixed prior permits independently measurable conditional unit source profiles with common compact spatial support and strict positive perturbation reserve. For known measurable $B_n$, let $m=m_n=\int_{B_n}q\in(0,1)$, $m_n\to0$. The target is the true pre-optical covariance of the normalized selected source with spectral weight $1_{B_n}/m$, centered once, not prevalence or retained-photon covariance. Physical shear additionally requires the stipulated selected intrinsic isotropy and positive tensor/support reserve.

At actual pose $p$ the captured band and complement submeasures have probabilities $J_B(p),J_C(p)$; the ordinary HIT probability is $H=J_B+J_C$. Conditional on true HIT the known exclusive mark law is $V$ on $B_n$ and $U$ outside, independent of everything else given membership. It may vary with the known experiment, including finite alphabet size. For a standard-Borel mark space $U,V$ can be arbitrary probability measures, including singular ones. Each true incidence produces one actual mark or a separate pooled true MISS, along with actual pose. There is no reported mark on MISS, no realized latent color and no per-category spatial kernel change.

Define the incident-routing reference probability and contrast density
$$
 A=(1-m)U+mV,\qquad \Delta=V-U,\qquad d=\frac{d\Delta}{dA},\qquad
 D=\int d^2\,dA.
$$
For finite categories, $a_i=(1-m)u_i+mv_i$, $d_i=v_i-u_i$, and $D=\sum_{a_i>0}d_i^2/a_i$. Impossible slots may be omitted. The **actual** mark subprobability at pose $p$ is $J_C(p)U+J_B(p)V$, generally not $A$. The mixture dominates both laws; no common Lebesgue density or point masses are required.

## Direct score and classical credit

For $D>0$, record the score $w=1+d/(mD)$ on the one observed mark, zero on true MISS. The exact direct row constraints are
$$
 \int w\,dU=0,\qquad \int w\,dV=1/m.
$$
They make its actual conditional mean $J_B(p)/m$. The unique minimum reference-weighted squared norm among such direct scores in $L^2(A)$ is
$$
 Q=\int w^2\,dA=1+1/(m^2D).
$$
This follows from Cauchy–Schwarz on $w-1$ with $\int d\,dA=0$, and gives actual conditional second moment $\le Q$ because $J_C\le1-m$, $J_B\le m$. It is neither pointwise variance minimization for every source/pose nor an all-estimator minimax theorem.

Credit the established score projection and mixture-proportion metric: Kharazmi and Balakrishnan, *Entropy* **23**, 363 (2021), [DOI 10.3390/e23030363](https://doi.org/10.3390/e23030363), §3 Theorem 4 proof, the first two expressions in Eq. (7), give the exact Fisher information for finite component PMFs. Louis, *JRSS B* **44**, 226–233 (1982), [DOI 10.1111/j.2517-6161.1982.tb01203.x](https://doi.org/10.1111/j.2517-6161.1982.tb01203.x), §3.1 p. 227 and Eq. (3.3), gives the observed-score/missing-information decomposition. $D$ is Fisher information of the auxiliary class-mixture law parametrized by prevalence, **not** the actual Fisher information of the nonlinear covariance target with spatial capture. The optical question is a positive compact source witness and the transfer to actual pose-logged counts.

The auxiliary posterior $b=m\,dV/dA$ has mean $m$, lies in $[0,1]$, and satisfies $b-m=m(1-m)d$. Thus
$$
 D\le\frac{1}{m(1-m)},\qquad r=m^2D\le\frac{m}{1-m}.
$$
Equality holds exactly when $U,V$ are mutually singular (disjoint supports in the finite case), i.e. perfect band indication conditional on actual HIT. Known state-independent coarsening replaces the contrast score by its conditional expectation under the reference measure, so cannot increase $D$. Equality requires the score be measurable from the coarsened output on the joint reference law; the standard-Borel conditional reverse kernel then also recovers both $U,V$. This is a known-channel information statement, not a ranking of all optical or target estimators.

## Actual count theorem and proof dependencies

**Sufficient:** qualified fixed iid uniform true poses in the fitting square, $n$ independent fresh incidences including MISS, yield joint actual Legendre coefficient covariance $\preceq(Q/n)I$. The established normalized-selected-field moment-adjoint approximation supplies the sufficient raw-moment error envelope
$$
 C e^{-cJ}+C\exp[J\log(J+1)+C'J]/\sqrt{N_{\rm eff}},
 \qquad N_{\rm eff}=\frac{n}{Q}=\frac{nr}{1+r}.
$$
Choose $J=\lfloor\zeta \log N_{\rm eff}/\log\log N_{\rm eff}\rfloor$, with fixed $0<\zeta<1/2$ for sufficiently large $N_{\rm eff}$. Bounded moment clipping and one centering preserve uniform covariance consistency. No factor depending on finite $K_n$, separate latent class sample count, or bounded one-shot score assumption is hidden: only actual second moments are needed.

**Necessary:** separately in each named pupil, use the independently audited compact positive ordinary full-law alias for every sufficiently small measurable $B_n$, with a common true selected covariance gap $\Delta_*>0$ and identical ordinary HIT and MISS. Then actual HIT-mark submeasure difference is $\delta_B(V-U)$, where $|\delta_B|=|J_B^+-J_B^-|\le m$, and MISS agrees. The physical capture reserve supplies a uniform $j_*>0$; each actual HIT-mark submeasure has density relative to $A$ between $j_*$ and 1. No point-mass floor is assumed, even for singular or continuous laws. One true incidence contributes KL at most its Pearson divergence, bounded by $m^2D/j_*$. For any common fresh bounded causal policy with at most $n$ true incidences, conditional chain KL is bounded by $nr/j_*$. The actual positive-gap pair then gives worst RMSE at least $c\exp(-Cnr)$. No reference is needed for the known pupil; an optional paid reference contributes no discrimination only with an identical actual conditional law.

Thus, on the stipulated fixed broad prior, uniform consistency is possible **if and only if**
$$
 n m_n^2 D_n\longrightarrow\infty.
$$
The upper uses a qualified fixed iid policy, the lower applies to all admitted bounded fresh causal policies. As $r\to0$, divergence is equivalent to $N_{\rm eff}\to\infty$ and $N_{\rm eff}\le nm$. For $D=0$ the ordinary physical alias also matches the full marked record exactly, with a nonvanishing target gap; do not evaluate the undefined inverse score. In the two-level case $D=(v-u)^2/[a(1-a)]$, $a=u+m(v-u)$, recovering the prior audited boundary. No matched finite RMSE rate or practical dose is established.

**Portable proof-map links in the v96 manuscript directory**:
- [SCIENCE_KNOWN_ANNULAR_FINITE_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md](../../../theory/annular-pupil/foundations/SCIENCE_KNOWN_ANNULAR_FINITE_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md) with independent Redteam, Response and physical-scope audits.
- [SCIENCE_FINITE_BAND_MARK_WEIGHTED_SCORE_INDEPENDENT_RESPONSE_DERIVATION.md](../../../theory/general/foundations/SCIENCE_FINITE_BAND_MARK_WEIGHTED_SCORE_INDEPENDENT_RESPONSE_DERIVATION.md) and its math audit.
- [SCIENCE_KNOWN_ANNULAR_STANDARD_BOREL_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md](../../../theory/annular-pupil/foundations/SCIENCE_KNOWN_ANNULAR_STANDARD_BOREL_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md), measure-theoretic version, with independent mathematical and physical-scope audits.
- [SCIENCE_HARD_ANNULUS_SHRINKING_BAND_ARBITRARY_TWO_LEVEL_CONTRAST_THRESHOLD.md](../../../theory/annular-pupil/foundations/SCIENCE_HARD_ANNULUS_SHRINKING_BAND_ARBITRARY_TWO_LEVEL_CONTRAST_THRESHOLD.md) and [SCIENCE_QUADRATURE_CORE_SHRINKING_BAND_ARBITRARY_TWO_LEVEL_CONTRAST_THRESHOLD.md](../../../theory/polarization/foundations/SCIENCE_QUADRATURE_CORE_SHRINKING_BAND_ARBITRARY_TWO_LEVEL_CONTRAST_THRESHOLD.md), distinct weak optical transpose-null and uniform positive-gap source constructions inherited by the lower.

## Placement and exclusions

Keep this as a supplementary calibrated single-band target acquisition theorem. It strengthens the single-target label remedy, without displacing the complete integrable row spaces, same-true-count cubic comparison, or restricted known-mixture qualification in the core paper. It does not classify arbitrary within-band wavelength-dependent masks, unknown channels, multiple simultaneous band targets, altered per-category kernels/poses, real optical hardware or general decoder optimality. The proposed two-band rank-deficient case is excluded pending review. Independent static review is not independent human sign-off. No execution, new literature search or instrument validation.
