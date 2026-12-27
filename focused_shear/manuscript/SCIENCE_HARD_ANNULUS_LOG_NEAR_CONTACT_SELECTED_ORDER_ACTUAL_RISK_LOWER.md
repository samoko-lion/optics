# Conditional scalar lower and gap sequences from the uniform order ledger

**Archival status:** independently reviewed mathematical and physical-scope PASS; any historical conditional language is superseded by the matching audit receipts, within their explicit source/prior conditions. Ratio comparison only for common uniform q and actual admitted count, no optimum.

**Conditional algebra only, not an accepted new minimax theorem.** The uniform-in-order norm, positive amplitude, true-law and target-gap ledger is under independent review. The following consequences are valid *if that entire ledger passes in the same fixed source prior*. This note makes no additional optical identity, coefficient estimate or fixed source class assumption. No claim of an optimized order, nonvanishing growing-order gap, optimal rate/threshold, numerical calculation or hardware relevance.

## 1. Input to be audited

Use exactly the true admitted H/M hard-annulus model of optics_hard_annulus_near_log_contact_uniform_order_Mellin_truncation_coefficient_and_positive_source_bounds_20261223.md: fixed reciprocal bracket [L,U], q fixed normalized positive density, unit efficiency at the normalized admitted plane, zero chromatic shift, known supplied ρ>ρ_*=(U−L)/(U+L), δ=ρ−ρ_* >0, and one compact broad source prior containing its actual bounded normalized positive perturbations. Fixed log-affine target τ>0 with nonzero log coefficient, fixed positive selected covariance/support reserve, genuine bounded-pose true incident counts, no additional source label. Physical shear additionally requires the stated selected intrinsic isotropy and inverse-stretch reserve. The physical entrance area changes with ρ, so the normalized admitted budget is not an upstream throughput/exposure comparison.

The unaccepted uniform ledger would give constants N_0≥7, δ_0>0, A>1, C_A,C_B,C_K,c_0,c_*>0 independent of N,δ, and for every integer N≥N_0, 0<δ≤δ_0, an actual admissible pair with target distance ≥c_0 e^(−C_B N log(N+1)), amplitude α_N=c_*e^(−C_A N log(N+1)), and actual causal n-incident transcript KL ≤C_K n α_N² A^(2N) δ^(2N−11). Therefore the order-indexed conditional lower is
\[
 R^*_{H,causal}(n,\rho)
 \ge c_1\exp[-C_B N\log(N+1)]
    \exp[-C_K n c_*^2 e^{-2C_A N\log(N+1)} A^{2N}\delta^{2N-11}/2].
 \tag{1}
\]
This is already conditional on independent acceptance of the actual uniform-in-N optical, positivity and count bounds. In particular the positive target distance decreases with N. We now derive only an algebraic consequence of (1). The fixed-order lower (separately audited when its review completes) remains a different statement with each N fixed and its positive target gap fixed.

## 2. One sufficient scalar choice of N, not an optimum

Shrink δ_0 if necessary so s=log(1/δ)≥max(1,2log A) and take n sufficiently large with L_n=log n and log L_n>0. This s is a scalar closeness variable in this section, not a particular reciprocal wavelength. Bound the KL term's logarithm in (1) by
\[
 \log(C_K c_*^2)+L_n+11s-2N\{s-\log A+C_A\log(N+1)\}.
\tag{2}
\]
The term +11s is important: it is the finite endpoint derivative loss δ^(−11) in the squared optical residual, not an N-dependent denominator. Set K_0=max(0,log(C_K c_*²)). Then any integer N≥N_0 satisfying
\[
 2N\{s-\log A+C_A\log(N+1)\}\ge L_n+11s+K_0
\tag{3}
\]
makes the causal KL at most one, uniformly over allowed common policies. A minimal scalar feasible integer could be used, but no optimization is required.

The following explicit conservative integer is enough, with one fixed D_0≥1 taken sufficiently large in terms of C_A and K_0:
\[
 X_n=\frac{L_n}{s+\log L_n},\qquad
 N^\sharp=\max\{N_0,\lceil D_0(1+X_n)\rceil\}.
\tag{4}
\]
Check (3) uniformly by two cases.

* If s≥log L_n then X_n≥L_n/(2s), and s−log A≥s/2. Thus the left side of (3) is at least N^\sharp s≥D_0s+D_0L_n/2. A fixed sufficiently large D_0 makes this at least L_n+11s+K_0 (s≥1). This includes s much larger than L_n, where the finite additive minimum order is essential.
* If s<log L_n then X_n≥L_n/(2log L_n). Since D_0≥1, for all sufficiently large n, log(N^\sharp+1)≥(1/2)log L_n. The α_N term alone therefore gives left side at least 2C_A N^\sharp log(N^\sharp+1)≥(C_A D_0/2)L_n. Take D_0≥4/C_A and n large so RHS≤L_n+11log L_n+K_0≤2L_n. No constant depends on s or n.

Hence (4) always supplies a feasible large-enough integer for (3). It is an algebraic candidate selection, not a statement that any actual pair has been verified for that growing order. Since N^\sharp≤C(1+X_n) and log(N^\sharp+1)≤C'log(2+X_n), (1) would imply
\[
 \boxed{\displaystyle
 R^*_{H,causal}(n,\rho)
 \ge c\exp\big\{-C(1+X_n)\log(2+X_n)\big\},
 \qquad X_n=\frac{\log n}{\log(1/\delta)+\log\log n}.}
 \tag{5}
\]
All constants are fixed model constants, if the ledger is accepted. The candidate applies equally as a lower to the fixed iid ordinary-law experiment; a more restricted policy cannot improve a causal minimax lower. It is not asserted sharp. In particular, (5) is not a bound with Δ fixed independent of growing order: the decreasing exponent in (5) is exactly the spatial positivity/target-gap cost already present in (1). The α_N factor used to shrink likelihood costs is not canceled in the target-gap factor.

## 3. What the closeness schedules would and would not imply

Let δ_n>0 tend to zero within the stated known strict cross-collar guarantee. Its actual cross width is a fixed positive constant times δ_n, so either coordinate gives the same asymptotic categories.

**Uniform consistency obstruction (already given by separate fixed orders).** If limsup s_n/L_n>0, then there is a subsequence s_n≥ε L_n for some ε>0. Along that subsequence X_n≤1/ε, so (5) would give a constant positive lower. This includes fixed algebraic schedules δ_n=n^(−γ), γ>0, faster schedules, and irregular sequences with infinitely many algebraically close states. It is not a new obstruction beyond the accepted form of separate fixed-order necessary nδ_n^(2m)→∞ for every m: choose sufficiently large fixed m on the subsequence. Exact equality itself has a fixed actual alias, not the moving-pair estimate here.

**True subpolynomial approaches: quantitative lower only.** If s_n=o(L_n), then X_n→∞; (5)'s right side tends to zero. In fact every fixed order N eventually fails (3) in this regime: its left side is O_N(s_n+1)=o(L_n), while RHS≥L_n. Thus no choice from this likelihood-control proof with a uniformly bounded order can yield a fixed gap; growing order is needed for the candidate small-KL pair and its certified target distance decays. Formula (5) does **not** rule out ordinary consistency for such schedules. It does not fill the gap to the separate conservative sufficient recovery condition d_n loglog n→∞.

Examples as conditional quantitative orders, not numerical estimates:

* If s_n=(log n)^α for one fixed 0<α<1 (so δ_n=exp[−(log n)^α]), then X_n≤(log n)^(1−α) and the candidate lower is at least c exp[−C(log n)^(1−α) loglog n]. It tends to zero; no nonconsistency follows.
* If s_n=L_n/ω_n with ω_n→∞ but s_n≫log L_n, then X_n≤ω_n and the candidate lower is at least c exp[−C(1+ω_n)log(2+ω_n)]. This may vanish extremely slowly for slowly increasing ω_n, but remains a *vanishing lower*, not a fixed-gap pair.
* If s_n remains fixed or grows only weakly, (5) may be weaker than the separately held general actual log-target adaptive subpower lower. Use the maximum of individually valid lower bounds if all source subfamilies fit the same prior; do not replace that separate bound by (5) unconditionally.

A specific useful conditional equal-budget comparison beyond algebraic schedules: throughout any fixed calibrated compact ρ range the separately accepted actual matching endpoint log tag iid upper has form C_t exp(−c_t L_n/log L_n)+D/n on the same broad prior. If in addition s_n≫(log L_n)^2, then
\[
 (1+X_n)\log(2+X_n) = o(L_n/\log L_n).
\]
For example bound X_n≤L_n/s_n and log(2+X_n)≤C log L_n, then divide by L_n/log L_n. Thus (5), *if approved*, would make the tagged upper to untagged causal lower ratio tend to zero on these sufficiently close schedules, even for subpolynomial s_n=o(L_n). This is only a conditional asymptotic **risk separation**, not untagged inconsistency or a proof that this schedule is operationally optimal. Neither leading constants nor a dose threshold are supplied. The matched comparison remains normalized true admitted n, not equivalence of entrance power, hardware cost or physical exposure area.

## 4. Stop condition

Do not promote any order-growing conclusion, including (5) or its sequence implications, before the independent mathematical/physical acceptance of the actual uniform norm ledger and verification that one fixed admitted source class contains the pair families for all needed N and known states. Equation (5) follows solely by the scalar algebra above if those hypotheses are true. The explicit order choice is not leading-constant optimal and no stronger uniform nonzero target gap is inferred. The fixed-source/each-fixed-order necessary lower statements and the separately conservative actual iid upper remain distinct. No new optical procedure, source regularity theorem, external data or execution.
