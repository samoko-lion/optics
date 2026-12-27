**Archive status 2026-12-24: independent mathematical and physical-scope reviews PASS within the stated model.** Original historical candidate language below is retained with this updated review status. No physical validation, priority certification, or execution follows.

# A finite-count uncertainty certificate for the calibrated matching cubic/log HIT tag

**Direct corollary of the independently reviewed explicit raw-pose moment-score upper; no new optical rate or hardware claim.** The most usable finite-data statement separates a known case-specific population bias check from the actual mark shot term. It does not require a favorable numerical value of the analytic continuation constants. No simulation, checker execution, score evaluation or practical dose calculation.

## 1. Actual experiment and known score reserve

Use the audited normalized known hard-annulus/square model with fixed positive spectral bracket, known true incident spectrum q, known fixed ratio in a compact nondegenerate interval, fixed registered unit square, no chromatic shift and unit declared admitted gain. Conditional source units μ_s may vary measurably by color, supported in a known radius R>0 ball. Use one actual calibrated same-spatial-kernel color-only HIT tag, pooled true MISS, and n independent fresh true admitted incidences with logged iid uniform poses on a fixed genuine real fitting square D. The target is the selected normalized preoptical spatial law with known positive weight τ, ∫τ q=1, either matching cubic τ=s³/Z_3 or positive log-affine τ=a_0+a_1 log(s/L). No observed captured-count denominator, extra point arm, independent color record or measured Fourier sample.

Use the reviewed actual score Z on each incident, with Z=0 on actual MISS:
- Proportional matching tag h=c_hτ, c_h=1/(2 max τ), decode Z=I_T/c_h and O as zero. This covers the cubic and log-affine cases. Known V=1/c_h=2 max τ.
- For the reviewed log-affine endpoint tag h_e(s)=log(s/L)/log(U/L), decode τ(L) on O and τ(U) on T. This works for either sign of the known log slope. Known V=max τ.

These scores are nonnegative and satisfy exactly E[Z|p]=J_τ(p)=∫τ(s)q(s)∫K_s(p−x)dμ_s(x)ds, with K_s the calibrated actual native-square point capture. Since J_τ≤1 and 0≤Z≤V, the same actual per-incidence second moment satisfies E[Z²|p]≤V J_τ(p)≤V. No claim that one endpoint design optimizes finite shear risk; these are explicit safe shot reserves. A different physical port kernel, gain or calibration would need a separate model discrepancy certificate.

## 2. Known raw linear moment weights and a direct population bias certificate

Choose an integer total Legendre degree J and the probability-orthonormal tensor basis ψ(p) on D, in the known centered coordinate convention. The audited mathematical direct moment decoder uses real coefficient weights obtained by deterministic spatial projection, compact flat-top windowed Fourier adjoints, protected signed-germ interpolation and fixed Cauchy derivatives. Those known weights act on the **actual raw pose coefficient estimates**. Use the two axes and unit diagonal, combine the second-direction moments linearly into the full symmetric tensor. Let A_J be the resulting real 5-by-d_J matrix of all these weights in dimensionless units: its target vector is

      v = E_{τ}[m(X)],
      m(x)=(x/R, svec(xxᵀ/R²)),

where svec(S)=(S_11,S_22,√2 S_12), whose Euclidean norm equals the symmetric matrix Frobenius norm. For example the third second-direction quantity on (e_1+e_2)/√2 gives the off-diagonal entry after subtracting (R_11+R_22)/2. The scalar first/second moments are divided by R or R² in A_J, not by an observed score total. All five weights use the same n actual marks.

Write a_J(p)=A_J ψ(p). The actual estimator before clipping is simply

             v_hat = (1/n) Σ_{r=1}^n Z_r a_J(p_r).

The known row norm \(\mathcal A_J\)=||A_J||_F is a transparent noise-amplification quantity. The already reviewed population proof guarantees exponentially small bias with known-fixed-geometry-dependent constants and the symbolic weight-norm order exp[J log(J+1)+O(J)], not an evaluated finite accuracy.

For a usable **case-specific** bias certificate, define the known forward residual

 r_J(s,x)=∫_D a_J(p) K_s(p−x) dλ(p) − m(x),

where λ is uniform probability measure on the actual fitting square, including the registered physical origin. The row weights and K_s are the stipulated calibrated mathematical quantities, not unknown source properties. A deterministic bound B_J^cert may certify

 B_J := ∫ q(s)τ(s) sup_{|x|≤R} ||r_J(s,x)||₂ ds
                  ≤ B_J^cert.

The simpler common supremum over s,x is also sufficient, potentially more conservative. This residual integral lives on fixed compact known domains; a proof, rigorous interval bounds or independently validated analytic adjoint error may supply B_J^cert. **No such numerical residual is evaluated here.** The analytic small-bias theorem provides existence of decreasing error bounds under its guards, but not automatically a useful numeric B_J^cert at a proposed degree. Interchanging finite integrals gives exactly E[v_hat]−v=∫ qτ ∫ r_J(s,x)dμ_s(x)ds, so the displayed residual bound is uniform over the admitted unknown color-source laws. It is not an empirical training/validation estimate and needs no morphology model beyond support. It also verifies the actual finite-J estimator without having to present a huge hidden continuation constant as measured accuracy.

## 3. Explicit joint uncertainty with no independent-moment assumption

The on-record coefficient estimator is c_hat=n⁻¹Σ Z_r ψ(p_r). It is unbiased for the known-design population coefficients c and satisfies Cov(c_hat)≤(V/n)I, by true iid incidence, conditional second moment and probability-basis orthonormality. Hence

 E||v_hat−E v_hat||₂² ≤ V ||A_J||_F²/n.

For every 0<δ<1, Chebyshev applied jointly gives, uniformly over the fixed admitted class, with probability ≥1−δ,

      ||v_hat−v||₂ ≤ B_J^cert + ||A_J||_F sqrt[V/(nδ)].        (1)

The unconditional RMS bound before clipping is also ≤√[(B_J^cert)²+V||A_J||_F²/n]. No independence across moments or scores from the same incidence is required. This is one conservative transparent finite-confidence construction, not optimized tails. Unknown or uncertified calibration, unknown physical score decoder or dependent/adaptive acquisitions would require a separate argument; this specific iid guarantee must not simply be reused there.

Project the dimensionless mean component onto its unit Euclidean ball and second tensor component onto its unit Frobenius ball, both containing the truth by |X|≤R. Product projection is nonexpansive relative to the true vector. Center once from these clipped estimates, with physical covariance Σ=R²(S−bbᵀ) where b=E X/R and S=E XXᵀ/R². Since both estimated and true b have norm≤1,

 ||Σ_hat−Σ||_F ≤ R²[||S_hat−S||_F+2||b_hat−b||₂]
              ≤ √5 R² ||v_hat−v||₂.

Thus the explicit conservative covariance uncertainty radius at confidence 1−δ is

          E_Σ(J,n,δ)=√5 R² [B_J^cert+||A_J||_F sqrt(V/(nδ))].    (2)

No positive eigenvalue assumption is required for this covariance statement. For physical reduced shear, first require the separately supplied target intrinsic-isotropy and known positive eigenvalue reserve λ_* for dimensionless true selected covariance (and physical support slack as in the audited theorem). Project the dimensionless estimate onto the known convex compact bracket {S_0 symmetric: λ_*I≤S_0≤I} containing the true centered tensor. This projection is nonexpansive. For completeness an explicit Lipschitz factor for the normalized planar reduced-shear vector

       g(S_0)=(S_11−S_22,2S_12)/(tr S_0+2√det S_0)

on this bracket is L_g=(2√2+√(2/λ_*))/(4λ_*): numerator is √2-Lipschitz in Frobenius, denominator ≥4λ_*, its derivative norm is ≤√2+√(2/λ_*) (compute sqrt-det gradient at eigenvalues in [λ_*,1]), and ||g||≤1. The quotient difference bound gives that factor by integrating along the convex bracket. The resulting conservative shear radius is L_g E_Σ/R². Without the physical premise only covariance/normalized tensor estimation is meant, not a claimed shear measurement.

## 4. Decision rule and limitations

For a desired physical covariance tolerance r>0 at confidence 1−δ, a single fixed-J **sufficient** known-budget check is

 B_J^cert < r/(√5 R²),   n ≥
   V ||A_J||_F² / {δ [r/(√5 R²)−B_J^cert]²}.

If the certified bias already exceeds the tolerance, more photons at this same degree do not establish the requested accuracy; reassess degree/adjoint/known guard or report unresolved. For shear substitute its separately guarded Lipschitz-converted covariance tolerance. No evaluated n or B_J^cert is supplied, no favorable constants are hidden in a practical exposure recommendation. The degree must be chosen deterministically from the fixed known calibration, support, desired tolerance or n; a data-dependent degree chosen using the same sample would need a simultaneous confidence argument or separate pilot.

This makes the useful claim concrete: a calibrated target-specific routing yields explicit raw moment linear scores with a certifiable deterministic bias and actual finite true-incidence noise budget, independent of any physical device construction. The asymptotic proof and a numerical case-specific certificate are different products. The reviewed central protected-germ construction avoids the untagged shrinking optical collar specifically because the target row is already realized by the true mark mean. It does not establish that any real instrument has those calibrated probabilities or kernels, that finite-n weights are modest, that a practical target tolerance is met, or that the chosen tag is rate-optimal. Relevant audited proof inputs: `optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md` and its independent Redteam audit; `optics_annular_actual_matching_log_affine_HIT_tag_endpoint_scores_uniform_subpower_20261223.md` and its independent Redteam audit; the reviewed normalized weighted endpoint-score transfer. This note adds only the explicit finite confidence/bias certification ledger and decision inequality, not a new optical theorem.
