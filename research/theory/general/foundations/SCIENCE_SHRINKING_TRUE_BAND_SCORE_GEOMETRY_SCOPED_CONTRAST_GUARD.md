# Varying known two-level band tags: exact variance geometry and a scoped sufficient-and-necessary guard

**Archival status:** independent mathematical PASS for this weaker guarded score/ordinary-information proof. The new actual same-ordinary-law hard-annulus construction gives a stronger separate result; do not conflate proof templates.

**New analytic specialization for independent review.** The fixed strictly interior leakage consistency theorem and its actual score/KL caps are independently accepted. This note simplifies those exact caps for varying known levels, supplies one explicit guard under which they do match for consistency, and records why arbitrary vanishing contrast is unresolved by the band-only pair. It is not a universal varying-mask optimum or a practical count/rate claim. No execution.

## 1. Shared actual experiment and notation

Use a fixed known normalized hard-annulus or quadrature-core pupil with fixed positive parameters, known true incident normalized q on compact positive reciprocal cutoff bracket [L,U], unit admitted gain, zero chromatic displacement, fixed registered physical square and compact bounded allowed pose region containing the fixed iid fitting square. Broad actual source class: independently variable measurable-color unit conditional compact sources, strict positive compact baseline for the usual band-supported spin pair, and fixed selected covariance and support/pullback reserve if physical shear is used rather than covariance. No spectral continuity excluding a shrinking-band step. Every true fresh incident is logged with its real pose and one exhaustive T/O/M mark (tagged physical HIT, other physical HIT, true pooled MISS); no observed latent color, no captured-only normalization, independent prefiltered incidence or extra source stream.

For known each n's proper nonempty band B_n set m=∫_{B_n}q∈(0,1), target τ_B=1_{B_n}/m. Assume m→0 for the sequence statements. Let J_B,J_C be its actual unnormalized band/complement HIT fields; H=J_B+J_C. The known actual ideal same-kernel two-level tag uses h=v in band, h=u outside, 0≤u<v≤1, d=v−u>0 (decreasing code is label swap). The levels may vary with n and are supplied exactly. Then real probabilities are T=v J_B+u J_C, O=(1−v)J_B+(1−u)J_C, M=1−H.

Define the known **prewindow tag mass** and its Bernoulli variance factor
\[
 a=mv+(1-m)u=u+md\in(0,1),\qquad A=a(1-a)>0.
\]
These are calibrated incident spectral quantities, not the observed number of T or the conditioned-on-HIT tag fraction at a pose. All n true incidences remain charged.

## 2. Exact variance identity and range

The actual signed score Y=(I_T−u I_H)/(m d), with I_H=I_T+I_O, has mean F_B=J_B/m (the normalized true selected raw field). Its second moment is
\[
 E[Y²|p]
 =\frac{A_B J_B(p)+A_C J_C(p)}{m²d²},\quad
 A_B=v(1-v)+d²,\quad A_C=u(1-u).
\]
These are obtained directly from the probabilities of actual scores (1−u)/(md), −u/(md), 0. There is no estimated denominator or double count of HIT indicators. From the elementary weighted Bernoulli mixture identity
\[
 m v(1-v)+(1-m)u(1-u)=a(1-a)-m(1-m)d²,
\]
the exact known uniform second-moment cap simplifies to
\[
 \boxed{V=\frac{mA_B+(1-m)A_C}{m²d²}
        =1+\frac{A}{m²d²},\qquad
        N_{eff}=n/V=\frac{n m²d²}{A+m²d²}.}
 \tag{1}
\]
The safe cap uses J_B≤m,J_C≤1−m. Since A_B≥d², also V≥1/m. In particular if m≤1/2,
\[
 \frac{m²d²}{A}\le\frac{m}{1-m}\le1,\qquad
 \tfrac12\frac{n m²d²}{A}\le N_{eff}\le\frac{n m²d²}{A}.
 \tag{2}
\]
This is exact known deterministic variance-reserve algebra. N_eff is not an independent accepted-count sample.

The fixed compact physical kernel guard gives a common j_*∈(0,1/2) lower bound on both actual point-source HIT and genuine outside-square MISS over all allowed poses, colors and support positions: normalized nonzero nonnegative compact-bandwidth intensity real analytic, positive integrals on open square and complement, continuous on compact. Integration against any unit conditional source retains j_*≤J_s≤1−j_*. Thus
\[
 j_* V\le E[Y²|p]\le(1-j_*)V,\qquad
 j_*V-1\le \operatorname{Var}(Y|p)\le(1-j_*)V .
 \tag{3}
\]
The variance lower subtracts at most one since 0≤F_B≤1. For shrinking m, V≥1/m→∞, so both sides in (3) are comparable to V uniformly over the physical compact guard. These are raw score properties; the variance lower for this signed score is not a minimax lower for arbitrary selected covariance estimators.

Using the accepted weighted normalized-field Legendre/adjoint estimator, the empirical coefficient covariance on the actual iid fitting square is ≤V I/n, because E[Y|p]=F_B and E[Y²|p]≤V. The deterministic population bias and weight bounds are uniform for any positive normalized selected measure supported in the same fixed bracket (including shrinking/discontinuous B); no color regularity bound is used. Hence each needed moment RMSE ≤C e^(−cJ)+C exp[Jlog(J+1)+C'J]/√N_eff, followed by bounded raw-moment clipping, one centering and optional uniform selected SPD reserve. Therefore
\[
 N_{eff}\to\infty
 \quad\Longleftrightarrow\quad n m² d²/A\to\infty\quad(m\to0)
 \tag{4}
\]
is a sufficient actual iid consistency condition, by (2). This upper is valid for all known varying lawful levels with d>0, not necessarily optimal.

## 3. Exact simplification of the actual band-supported pair KL

The held positive fixed-spin pair in the independently accepted leakage theorem uses f_s^±=f_0±ε_0 1_{B_n}(s)W, with common fixed small amplitude positive compact units and center, W trace-free second derivative of fixed compact unit bump. Its two selected normalized covariances have fixed target distance Δ>0; the actual conditional source perturbation has no 1/m scaling. Complement field J_C is exactly equal in both worlds, band difference Δ_B has magnitude≤m. True mark differences are vΔ_B,(1−v)Δ_B,−Δ_B, so even ordinary HIT differs by Δ_B. The point-source floor above gives actual category floors in each world T≥j_* a, O≥j_* (1−a), M≥j_* . (These tag/countermark floors may shrink as a→0 or 1; do not assume a uniform positive T/O floor for varying levels.) Therefore the correct per-pose actual KL cap using log x≤x−1 is
\[
 D_{KL}(P_+||P_-)≤\frac{m²}{j_*}
       \left[\frac{v²}{a}+\frac{(1-v)²}{1-a}+1\right]
   =\frac{m²}{j_*}
       \left[2+\frac{(1-m)^2 d²}{A}\right].
 \tag{5}
\]
Equality of the bracket follows from v−a=(1−m)d and v²/a+(1−v)²/(1−a)=1+(v−a)²/A. This is an upper bound; the actual per-pose pair KL may be smaller. It is crucial that the ordinary HIT/MISS difference is not multiplied by d. At d→0 the code near-constant cannot remove the ordinary signal of this pair.

Under every common bounded causal fresh predictable pose/stop policy of true cap n, next pose/action kernel conditional on common recorded history agrees between the two worlds. Chain KL increments are bounded by (5), including actual MISS, with no extra reference except one with identical same-history law. Padding stopped histories yields
\[
 D_{KL}(\mathbb P_{+,n}||\mathbb P_{-,n})
   ≤C n m²\left[2+(1-m)^2d²/A\right]
   ≤C'\{n m²+N_{eff}\}\qquad(m≤1/2),
 \tag{6}
\]
using (2). The fixed target-gap pair Bayes/affinity argument gives broad minimax RMSE ≥Δ/(2√2)·exp[−C'(nm²+N_eff)/2]. Consequently whenever the combined quantity nm²+N_eff has a bounded subsequence, broad uniform consistency is impossible there for all such causal policies. This does not prove necessity N_eff→∞ in regimes where the ordinary contribution already grows without bound.

## 4. A precise matched consistency guard, covering some vanishing contrasts

Suppose additionally the calibrated sequence has the bounded relative variance/contrast guard
\[
 \boxed{A/d²≤C_0<\infty\quad\text{uniformly for the supplied sequence}.}\tag{7}
\]
This holds automatically for a fixed positive contrast margin d≥d_0>0 (even if u varies all the way to zero or v to one), because A≤1/4. It also covers certain *vanishing* contrasts with sufficiently rare relevant mark levels; no assertion of necessity of (7). From (1)
\[
 n m²=(A/d²+m²)N_{eff}≤(C_0+m²) N_{eff}.
\]
Thus (6) is at most C'' N_eff, and a bounded subsequence of N_eff gives a fixed positive minimax lower because the same selected spin gap is retained. Coupling this with the independently accepted actual iid upper (4), the scoped conclusion under same broad prior and fixed geometry is
\[
 \boxed{\displaystyle N_{eff}\to\infty\
    \text{is necessary for all allowed causal policies and sufficient for the
          fixed iid design, under (7).}}
 \tag{8}
\]
This is a consistency criterion and no matching finite-n RMSE rate.

Examples inside this guard:
- Fixed positive v and u bounded below v by a fixed positive margin, including known varying false-positive leakage u→0. For m→0, a=mv+(1−m)u comparable to m+u and 1−a uniformly positive (u≤v−d_0≤1−d_0). Thus A comparable to m+u, d bounded away zero, and (8) is n m²/(m+u)→∞. This is the same-category leakage crossover under the stated nonvanishing contrast guard; Acquisition's separately reviewed exact crossover donor is the more directly specified theorem for that case.
- Perfect u=0,v=1: V=1/m. Separate no-band coupling lower is stronger, but (8) recovers the consistency threshold nm→∞. Fixed positive thinning u=0,v>0 has N_eff=nmv.
- Variable pure thinning u=0,v=d→0 with d≳m (fixed lower bound on d/m), then a=m d, A/d²=m(1−md)/d bounded and V=1/(m d) exactly. Thus nm d→∞ is a scoped matched consistency criterion for these known sequences. The score itself is still I_T/(m d), on all true n opportunities. There is no such converse for arbitrary smaller v without new proof. Near-unit label swapping has analogous algebra when actually recoded within the supplied direct family.

## 5. Precise obstacle when contrast goes to zero outside the guard

When A/d² becomes unbounded, the term nm² may dominate N_eff. For example m_n=n^(−1/4), fixed interior u∈(0,1), d_n=n^(−1/4) and v_n=u+d_n<1 eventually, have a≈u, A bounded away zero, N_eff of order n m² d²=1 (so this direct score upper does not give consistency), but n m²=n^(1/2)→∞. Then (6) cannot supply a positive count lower for that sequence. It would be invalid to infer nonconsistency merely from the raw-score variance growth or to omit the ordinary HIT information. Similarly under u=0 and v much smaller than m, prior cap O[n(mv+m²)] retains the ordinary m² term even when tagged effective count nmv does not grow.

A stronger necessary statement there requires constructing a fixed-gap **actual** source pair with matched or sufficiently canceled ordinary whole-pose law (or another controlled physical family) and verifying true category likelihood floors appropriately. The present band-supported perturbation changes the actual ordinary raw mean, and the broad exact untagged band-target ambiguity alone does not automatically give a gap uniform in shrinking bands under the desired physical support/positivity reserve. No such additional pair is asserted here. This is the exact obstruction to promoting the known varying-code direct-score variance into a necessary arbitrary-contrast count scale.

**Status and scope.** The new algebra uses the dual-reviewed score/floor/normalized field and actual band-supported causal pair of optics_shrinking_incident_band_two_level_calibrated_leaky_HIT_tag_actual_effective_variance_and_causal_consistency_boundary_20261223.md. Independent math review of the simplifications, guard (7) and scoped (8) is required. The prior fixed-interior result and perfect label theorem remain distinct. Known weighted target, fixed geometry/normalized admission, broad actual step-in-color source prior and true compact pose guards are essential. No claim for unknown calibrated levels, changed per-port optics, spectral prefiltering outside paid incidence, arbitrary mask variation or hardware optimum. No execution.
