**New recovery-stage analytic lower-certificate optimization, independent static math PASS.** Optimizes only proved lower-certificate expression over integer order with factorial amplitude, not actual pair or minimax risk. D=log(CN_s), G=log[1/(B0e)], G≤C_G logD fixed qualified regime. Leading certificate exponent and one-order approximate maximizer; no matching rate or practical count.

# Factorial-balanced order for the proved annular joint lower certificate

**Author analytic follow-up for independent audit.** This optimizes only the explicit lower-bound expression of the uniform moving-source family, not the actual two-point risk, the optical inverse problem, or minimax risk. The uniform-order ancestor has passed independent Redteam audit (optics_annular_contact_moving_source_uniform_order_amplitude_explicit_joint_count_lower_20261223.md and corresponding _independent_redteam_audit_20261223.md). No numerical optimization, optical values or actual acquisition.

## 1. Exact inherited family certificate

In the same known subcritical normalized annular model, fixed [1,3] uniform spectrum, η=1,d=0, cubic target, compact positive broad source prior and bounded true science HIT/MISS pose experiment, the audited uniform-order construction gives, simultaneously for every integer m≥1 and sufficiently small e=ρ_c−ρ>0,

R(N_s,e) ≥ c a_m exp[−C N_s a_m²(B_0e)^{2m}],
a_m=a_0 A^{-m}/[(2m+K)!]².

Here a_0∈(0,1], A≥1, K≥2 fixed integer, c,C,B_0 positive fixed constants; each actual moving-source pair has true gap ≥c_g a_m, true per-incidence KL ≤const·a_m²(B_0e)^{2m}, and uniform real optical/category bounds. All constants are independent of e,m,N_s. They come from the two fixed denominator banks, compact Gevrey-2 bump and uniform amplitude construction in that audited ancestor, not from a growing-order positivity assumption. Same-state point photons, if present, only add an identical conditional kernel and remain separately paid. Let G=log(1/(B_0e))≥1. We analyze the certificate itself,

f_m=a_m exp(−λ_m),   λ_m=C N_s a_m² e^{−2mG},
with R≥c sup_{m≥1} f_m.

The earlier convenient order m_0=max(1,ceil(log(N_s+1)/(2G))) is sufficient by ignoring a_m² in the KL term. It need not be close to the best certificate. We now account for that factor.

## 2. Exact near-optimal discrete balance

Put L_m=−log a_m and

d_m=L_{m+1}−L_m=log A+2log[(2m+K+1)(2m+K+2)].

The d_m are positive, increasing, and uniformly larger than one. The λ_m decrease to zero for each (N_s,e), with λ_{m+1}=λ_m exp[−2(d_m+G)]. The gain from incrementing the order is exactly

log f_{m+1}−log f_m = −d_m+λ_m[1−exp(−2(d_m+G))].

Thus it is positive iff λ_m>θ_m, where θ_m=d_m/[1−exp(−2(d_m+G))]. The function d↦d/[1−exp(−2(d+G))] is strictly increasing for d>0, since its derivative numerator is 1−(1+2d)exp(−2(d+G))>0. Therefore the sign changes at most once (ties allowed): the lower-certificate sequence is unimodal. No optical or risk-optimal policy conclusion is contained in this elementary comparison.

Define the exact mathematical selection

m_* = min{m≥1 : λ_m≤1}.

It always exists. If m_*=1, all successive gains are negative because θ_m>1 and λ_m≤1. If m_*>1, every m≥m_* has negative gain for the same reason. Every m≤m_*−2 has λ_{m+1}>1, so λ_m>exp(2(d_m+G))>θ_m (the last inequality follows from exp(2(d+G))−1>d). Its gain is positive. Hence a maximizing integer is either m_*−1 or m_*; the only decision is the sign at m_*−1. In particular m_* is **within one order** of a maximizer of the proved certificate.

Because f_{m_*}≥e^{-1}a_{m_*} and f_{m_*−1}≤a_{m_*−1}, even if the other integer maximizes, the two certificates differ by at most a polynomial factor:

f_{m_*} ≥ [e^{-1}/(A(2m_*+K)^4)] sup_m f_m.

Indeed a_{m_*}/a_{m_*−1}=1/[A((2m_*+K−1)(2m_*+K))²]. The polynomial comparison is for the lower-bound expression f, not a claim that either pair's actual testing error is known up to that factor.

Whenever m_*>1 and N_s>0, the strict predecessor inequality λ_{m_*−1}>1 implies

a_{m_*−1} > (C N_s)^{-1/2} exp[(m_*−1)G].

Together with the amplitude ratio and λ_{m_*}≤1, this gives the actual conservative lower

R(N_s,e) ≥ c' N_s^{-1/2}
          exp[(m_*−1)G]/(2m_*+K)^4.                    (1)

If m_*=1 the simpler constant lower c e^{-1}a_1 applies instead. This selection is entirely symbolic, not a fitted or numerically tuned value of m. All moving source pairs remain physical because the ancestor controlled all orders simultaneously.

## 3. Closed factorial balance in the meaningful slow-to-moderate closing regime

Assume N_s→∞, write D=log(C N_s) (so D→∞), and fix any finite C_G≥1. Study 1≤G≤C_G log D; G may be fixed or may diverge, and all constants below may depend on C_G and the fixed model constants, but not on e,N_s. This includes subcritical closure as slow as desired and even G a fixed positive multiple of log log N_s.

Elementary integral bounds on ∑_{j=1}^n log j give log n! = n log n−n+O(log(n+1)). Since K is fixed, for all m≥1

L_m=−log a_0+m log A+2log((2m+K)!)
=4m log(m+1)+O(m+1).                                   (2)

In this regime m_*>1 for all sufficiently large D because λ_1=exp[D−2L_1−2G]→∞. The minimal-threshold property yields

D≤2L_{m_*}+2m_*G < D+2(d_{m_*−1}+G).                 (3)

First m_*=Θ(D/log D) with fixed positive comparison constants in this regime. To see the upper, take the integer ceil(D/log D); (2) makes 2L_m asymptotic to 8D, so it meets the threshold, giving m_*≤C_1D/log D. The crude bound L_m≤C_2 m log(m+2) and G≤C_G log D then use the left inequality in (3) to give m_*≥c_1 D/log D. Thus log m_*=log D−loglog D+O(1) and d_{m_*−1}=O(log D). Substituting into (2),(3) and dividing by the positive leading factor gives the uniform leading balance

m_* = D/[2(G+4log D)] · [1+O(loglog D/log D)].          (4)

More explicitly the error term in G+4log D is O(loglog D), and the right slack of (3) is O(log D). This justifies (4) without suppressing integer rounding or introducing an implicitly exact factorial asymptotic.

At this order, λ_{m_*}≤1, and (2),(4) imply for the logarithm of the selected certificate

log f_{m_*} = −2D log D/(G+4log D)
                  + O(D loglog D/log D).              (5)

The same logarithmic formula holds for the maximum certificate: its difference in log from f_{m_*} is at most 1+log A+4log(2m_*+K)=O(log D). As a **lower** on true uniform RMSE, (5) means

R(N_s,e) ≥ c exp[−2D log D/(G+4log D)
                       −C_3 D loglog D/log D]

for large D in the declared regime. This is an explicit joint lower on the same broad physical model, not an equality for minimax or a proof of sharpness. If G/log D→γ for finite γ≥0, the bound is equivalently R≥N_s^{-2/(γ+4)+o(1)} along that sequence; the o(1) in the lower exponent denotes the explicit bounded remainder just stated, not an upper on risk.

A simpler conservative form preserving a useful gain even at γ=0 follows directly from (1), using m_*≥c_1 D/log D, m_*>1 and (2m_*+K)^4≤C_4 D^4. For fixed C_G and large D,

R(N_s,e) ≥ c_5 N_s^{-1/2} D^{-4}
                         exp[c_6 G D/log D].           (6)

Here c_6>0 depends on C_G and the fixed amplitude constants. The constant is not asserted to be the optimal value. Since G≥1, the exponential gain over N_s^{-1/2} dominates the indicated polynomial factor at large D. This is a lower bound from the particular physical moving-source family even when e is fixed sufficiently small; it has no interpretation as an achievable error budget.

## 4. Genuine improvement over the previous sufficient order, and limiting scope

The naive order m_0 based on N_s(B_0 e)^{2m}≤1 grows like D/(2G) in the regime just analyzed. If G/log D→γ>0 finite, (2) gives log f_{m_0}/D→−2/γ, because its λ_{m_0} is bounded and its amplitude supplies the leading loss. The balanced choice instead has log f_{m_*}/D→−2/(γ+4). These distinct leading powers show a genuine improvement of the certificate, not merely a constant factor. If G/log D→0 with G≥1, log f_{m_0}/D→−∞ (superpolynomially small certificate), whereas log f_{m_*}/D→−1/2 and the more refined lower (6) retains a subpower gain. This is the most useful regime for correcting the earlier simple selection.

In the faster-closing regime G/log D→∞ but D/G→∞, there is no comparable leading-exponent advantage. Indeed m_*≤1+D/(2G), the factorial cost contributes O(m_* log(m_*+1))=o(m_* G), and (3) gives m_*~D/(2G) just like m_0. Since both orders tend to infinity, (2) shows their amplitude logarithms have the same leading term −4m_0 log m_0. In the remaining regime where D/G stays bounded, fixed integer-order arguments already yield a nonzero pairwise obstruction; no new asymptotic superiority is claimed. The exact certificate comparison of §2 remains valid in all regimes.

Thus the correct improved order for the uniform moving-source family is the amplitude-aware smallest-threshold integer m_*, within one of the best proved lower certificates, with the conservative explicit displays (5)–(6) when G=O(log log N_s). Nothing here asserts a uniform nonzero target separation as m grows: the amplitude (and separation) is explicitly shrunk by its factorial ledger. The result uses only the same actual known optical state comparison at each e, true counted unit-plane incidences, bounded pose kernels and the same positive compact source prior. Comparison with an unknown-P experiment, a wavelength-labelled experiment, physical pre-pupil throughput, a different aperture, or an upper statistical rate is not implied.
