**Archive status 2026-12-24 06:00 SGT: independently reviewed mathematics and physical scope PASS.** Retained below is the original dated proof wording, including its historical candidate status. See the separate companion audits. No new experiment, hardware validation, or priority claim.

# Fixed finite strictly separated phase-core window chain: union HIT analytic-field induction and comparable-mass count corollary

**Short analytic corollary for independent review.** Generalize the independently verified three-window argument to one *fixed finite* chain of known strict reciprocal-cutoff windows for the calibrated normalized quadrature-core pupil. Prior full-field and linear-score arguments transfer by a finite induction with explicit common spectral guards. The number of groups, pupil and window geometry are fixed throughout the count sequence; constants may depend on all of them. No growing-band-count estimate, shrinking-gap result, arbitrary unequal-mass criterion, unknown calibration, hardware or practical dose. No execution.

## 1. Fixed geometry, strict collars and actual one-label law

Fix integer K≥2 once. Use the actual known normalized single complex pupil D_1+i beta D_rho with fixed beta>0 and rho∈(0,1),

H(r,s)=[H_c(rs)+beta²rho² H_c(rs/rho)]/(1+beta²rho²),

where H_c is the physical clear-disk clipped OTF, zero for argument ≥1. This is the actual coherent normalized intensity OTF, not separately observed clear branches. Keep the fixed positive compact reciprocal-cutoff band [L,U], known normalized positive continuous true admitted photon density q(s), declared unit gain, known zero chromatic displacement, fixed registered physical square, common compact spatial source support, fixed bounded actual allowed poses including a genuine fixed real iid fitting square. Same broad independently measurable color-source class with strict positive compact spatial reserve, and separately stipulated intrinsic-isotropy/support/tensor reserve only if interpreting normalized physical shear rather than selected covariance. This is exactly the fixed normalized same-pupil source model of the audited three-window theorem below.

Choose fixed ordered nonempty closed spectral windows [l_i,u_i]⊂[L,U], i=1,...,K, with l_i<u_i and

                          u_i < rho l_(i+1),    i=1,...,K−1.   (1)

This is a strong genuine strict physical spacing requirement; as rho<1 it in particular implies disjoint increasing windows. It is not a generic disjoint-band assumption, and may only allow a limited fixed K for the given [L,U],rho. Within each window choose known measurable selected set B_i of true known prewindow mass m_i=∫_(B_i)q>0. The sets may change with the known experiment count n and all masses shrink to zero, without additional spectral smoothness. Let m=Σ m_i, B_0 the complement. Use one actual union HIT indication h=1_(union B_i). The true per-admitted-incident mark law is

T(p)=Σ_(i=1)^K J_i(p),   O(p)=J_0(p),   M(p)=1−Σ_(i=0)^K J_i(p),

where J_i is the group unnormalized true square-capture mean. Every true fresh incidence yields one T, O or pooled actual MISS, with its registered pose; no individual group is observed on T or MISS. Predictable causal policies have fresh known q conditional on past recorded history and chosen pose, and true cap n. Fixed iid uniform registered poses are allowed. The K targets are their true selected normalized preoptical covariance tensors, computed from each raw group moment by division by its own known m_i and centering once. No observed accepted count is used to normalize any target.

Condition (1) gives the fixed nonempty actual real radial collars

I_j=(1/l_(j+1), rho/u_j),   j=1,...,K−1.                      (2)

At any r∈I_j, if i≤j then s≤u_i≤u_j for s∈B_i, so r s/rho<1 and both actual clear branches of every group i≤j are fully active. If i>j then s≥l_i≥l_(j+1), so r s>1 and both actual branches are extinct. Thus the true union transform on I_j equals the sum of exactly the first j active group transforms. These are strict intervals; choose fixed protected closed subintervals strictly inside each and their opposite signed rays. Moreover

sup I_(j+1)=rho/u_(j+1)<1/l_(j+1)=inf I_j,

so the successive collars move toward DC, and every I_j with j≥i lies inside the B_i central active analytic radius:

|t|<rho/u_j≤rho/u_i.

This last inequality is the crucial guard for subtracting earlier recovered analytic components on later actual collars without extrapolating anyone's clipped field outside its active analytic domain.

## 2. Exact recursive analytic-field subtraction

Equality of the exact actual union T pose mean on the nonempty open fixed registered square patch implies equality on the full real plane: the physically normalized union square field is integrable and compact-bandwidth real analytic. Its Fourier transform is the actual union optical transform multiplied by the known square aperture factor; division on the nonzero set and continuity over its zeros recover equality of the actual pre-square transform on real frequencies. Equivalently use protected subintervals on each needed ray because the square factor zeros there are isolated and W(0)≠0. This uses exact complete pose-law information, not that the actual acquisition measures Fourier samples.

Fix a ray e. Write Phi_s(t)=∫exp(−it e·x)f_s(dx), entire by compact support. Let H_an be the clear signed analytic germ on |z|<1 with H_an(z)+H_an(−z)=2. The B_i unnormalized analytic active germs

A_i^±(t)=∫_(B_i) q(s)
  [H_an(±ts)+beta²rho² H_an(±ts/rho)]/(1+beta²rho²) Phi_s(t)ds

are holomorphic on |t|<rho/u_i, uniformly bounded on fixed compact subdisks after normalizing the union spectral mass, and satisfy

(A_i^+(t)+A_i^−(t))/2=∫_(B_i)q(s)Phi_s(t)ds.                (3)

For positive t on I_j, the actual pre-square union transform equals Σ_(i≤j)A_i^+(t); for negative t on −I_j it equals Σ_(i≤j)A_i^−(t). The same signed source Phi_s(t) appears in the two optical branches. Average them at the same t, not by an unjustified real-part replacement.

Inductively recover A_i^± for i=1,...,K−1 as analytic functions on their own active disks. On I_1 and −I_1 the only actual component is A_1^±, so its analytic germ on the whole disk |t|<rho/u_1 is determined by the exact field and identity theorem. Suppose A_1^±,...,A_(j−1)^± have been identified on their respective disks. At the actual real nodes of I_j and −I_j all those earlier components are *still physically active* because |t|<rho/u_j≤rho/u_i for i<j. Evaluate their already known **same analytic field values** at those nodes, subtract from the actual union transform there, and obtain A_j^±. This identifies the analytic germ on |t|<rho/u_j by identity theorem. We do not subtract only previously recovered moments at these steps and do not reconstruct/evaluate a clipped inactive field beyond its true active analytic disk.

In the central signed region below rho/U all actual K groups are active; the arithmetic signed average of the union central branch yields the whole union preoptical characteristic. Equation (3) separately supplies every prior band's raw first/second moments by derivatives at zero. Obtain the final B_K raw moments by subtracting those K−1 unnormalized raw moment aggregates from the union's unnormalized raw moment aggregate. This last subtraction of moments is legitimate at DC and is **not** the earlier component field subtraction. Two axes and the unit diagonal recover the needed tensors, divide each by its own known m_i and center once. This proves exact identification of all K selected covariances for the fixed strict window chain, without individual group labels. It does not identify per-color source shapes.

## 3. Fixed protected real-node estimates and finite continuation induction

Use the actual fixed uniform iid registered poses on the genuine fitting square and one mark Z=1_T, zero on O or actual MISS. Since T≤m, its raw empirical probability-normalized total-degree-J Legendre coefficients hat c are unbiased with full coefficient covariance PSD≤(m/n)I. This follows from E[Z²|p]=T(p)≤m and orthonormality, over n independent true incidents. All target moments use the same observed record. Treat the normalized union field T/m for deterministic population analysis only; it corresponds to the positive probability mixture q1_union/m on the same compact band/source support. Its real Fourier bound/bandwidth and compact-source holomorphic bounds are uniform in the variable B_i,m_i. No density or continuity of the restricted color measure is required.

The independently reviewed real-pose direct Legendre projection/compact flat-top window node estimates give normalized pre-square real frequency node approximations from c/m with bias C exp(−c_0 J) and Euclidean norm C exp[J log(J+1)+C_0 J] wherever the actual normalized raw Fourier function has a fixed local holomorphic tube about the node interval and the square factor is protected. This is the reviewed first-stage result used in the audited two/three-window quantitative proofs. For each of the finitely many I_j, rays and signs choose fixed closed intervals strictly inside the real collar and away from actual square zeros. Condition (2) gives a local holomorphic tube about these actual real nodes: groups i≤j are uniformly fully active with a local analytic radial square root and strict clear-branch reserves; other groups are identically zero on a strict real neighborhood, extending there as zero analytic functions. Compact source and normalized union mass give the common holomorphic bound. Use the same guarded central intervals below rho/U. There are only finitely many nodes *intervals* and guards for these stages; their minimum tube width is positive and fixed. No quantitative analytic passage of the actual physical clipped union spectrum through a transition is assumed.

We recall the concrete fixed-chain interpolation transfer from the independently audited comparable two/three-window score theorem. Given approximated values at equally spaced degree-k nodes in a real radius-h interval about a center, a step to any next center at displacement at most h and evaluation on its radius-2h disk has Lagrange basis absolute sum ≤(4e)^k. If the true analytic germ is uniformly bounded on the fixed contour radius 8h about the previous center, its exact interpolation remainder on the new disk is ≤C(4/7)^(k+1). Approximate node errors ε thus give new errors ≤(4e)^k ε+C(4/7)^(k+1). Along a fixed finite chain inside the active analytic disk, choose each k=floor(theta J), with successively small fixed positive theta such that theta log(4e) is less than half the previous exponential error exponent. Every step then preserves some positive exp(−c J) bias exponent. Norm growth at each step at most (4e)^k, and the finite product is exp[O(J)]. A final fixed Cauchy circle for first/second derivatives changes only a fixed factor. This exact interpolation proof (contour denominator ≥7h versus numerator ≤4h), its norm bound and raw union mass scaling were independently accepted in optics_quadrature_core_union_HIT_tag_fixed_separated_two_shrinking_bands_linear_collar_moment_scores_and_comparable_mass_count_boundary_20261223.md and its independent math/Redteam audits, and composed explicitly for three groups in the complete author/audit below.

For each ray and sign prechoose centers c_j in the protected I_j intervals, decreasing strictly toward 0 for positive rays (mirror for negative). Prechoose small initial node halfwidths h_j decreasing weakly, such that each [c_j−h_j,c_j+h_j] lies within its protected interval and c_j+8h_j<rho/u_j. For every i<K, prepare finite chain paths with shifts at most h_i from its initial I_i center to zero and to every later I_j center j>i; all intermediate centers lie between zero and c_i, hence all radius-8h_i contour disks stay in the correct active analytic disk |t|<rho/u_i. Each chain ends in a radius-2h_i disk, so every later initial node interval (with h_j≤h_i) is contained in it. All these finite choices depend only on the fixed window geometry and optics, not on n, masses or source. If necessary use a shorter final step to hit the chosen center exactly.

Run the linear mathematical reconstruction inductively. Let G_i^±=A_i^±/m. At first protected I_1 nodes, actual normalized union field node functionals approximate G_1^±. Each of the prechosen finite chains yields approximations of its DC derivatives and its analytic values at all future initial node intervals, with error C exp(−cJ) and coefficient norm C exp[J log(J+1)+C'J]. At stage j<K the actual normalized union node functionals on I_j approximate the true sum G_1^±+...+G_j^±. Subtract the already computed earlier active analytic branch approximations at the very same nodes, valid within their active radii by (2). The new input errors are the sum of finitely many exponential errors, hence C exp(−c'_j J) for a fixed positive minimum exponent, and coefficient norm at most a finite sum of vectors bounded exp[J log(J+1)+C'_jJ]. Now run the prechosen finite chains in band j's active disk to DC and every later collar disk, with degrees chosen from this new positive exponent. This completes the induction. No new actual real poses are requested at any mathematical frequency/chain stage; all are fixed linear functionals of the same original actual pose coefficients.

Because K and every path's fixed step count are finite, all accumulated exponential loss constants remain finite and all positive bias exponents retain some fixed positive minimum by taking the degree fractions small enough successively. Uniformity is over sources and selected masses within the fixed windows only. We do **not** bound these constants favorably in K or assert uniformity for growing K or degenerating gaps.

For the last group use the known union central signed derivatives on the guarded central intervals and subtract the K−1 previous raw moment aggregates, all normalized-under-m at this stage. Thus for every needed group i, direction e and raw moment order k=1,2, a known real linear coefficient vector ell_i on the normalized union c/m has approximate target (1/m)∫_(B_i)q E_s[(e·X)^k], with

bias ≤C exp(−c J),    ||ell_i||≤C exp[J log(J+1)+C'J],        (4)

same fixed finite-window constants. Only the earlier active analytic **field values** are subtracted on the real collars. The final subtraction is raw moments at DC, not a physical field beyond its cutoff. This is exactly the audited three-window construction with a finite induction.

## 4. Actual true-count upper/lower and comparable mass criterion

Use ell_i on the actual unnormalized empirical Legendre coefficients hat c. Equation (4) shows bias for the true unnormalized B_i raw moment ≤C m exp(−cJ) and actual variance ≤(m/n)||ell_i||². Divide by known true m_i. Each normalized raw moment RMSE is bounded by

C (m/m_i)[exp(−cJ)+exp[J log(J+1)+C'J]/sqrt(nm)].

The finite number of selected mean/second tensors comes from the same true incident record, not K independent labels. Bounded moment clipping and one aggregate centering per group give joint selected covariance convergence by finite polarization and finite sums of squared errors. Under a fixed comparability guard m_i/m≥gamma>0 for all i (which of course imposes K gamma≤1), the ratios are bounded by fixed constant. Thus with N=nm→∞ choose J=floor[zeta log N/loglog N], fixed 0<zeta<1/2, for the actual iid policy. The right side vanishes uniformly over the shrinking selected sets and common broad prior. Inherited sufficient subpower error envelope is not claimed sharp.

For necessity, for any selected j use one fixed smooth centered positive radial baseline and a fixed centered compact spin perturbation W=(partial_1²−partial_2²)chi supported in its strict reserve. Choose one sufficiently small amplitude epsilon>0 independent of j,n and masses. The actual two source worlds f_s^±=f_0±epsilon 1_(B_j) W are normalized unit profiles, positive compact, centers unchanged. The true selected B_j covariance differs by a fixed positive gap while every other selected group is unchanged; no 1/m_j scaling of an actual source perturbation. Under the common causal policy and iid latent colors, couple actual observations and actions on the event that no one of the n latent true incidences falls in B_j, of probability (1−m_j)^n. Outside B_j the actual conditional union T/O/M kernels coincide, even if colors are in other selected bands. Thus complete actually recorded histories can be identical on that event, including stop; any unused latent trials to the true cap are only a probability-proof device. Membership is not added to the data. The two-point squared midpoint risk lower with the fixed selected gap gives worst joint RMSE at least Delta_* (1−m_j)^(n/2)/2 for every bounded causal actual policy. For the smallest m_j this retains a positive floor on any bounded subsequence of n min_i m_i, so n min_i m_i→∞ is necessary. Comparable masses make it equivalent to nm→∞.

Consequently for this **fixed finite strict window chain and comparable shrinking masses**, exact calibrated one-union-label actual covariance consistency holds iff

                           n Σ_(i=1)^K m_i → ∞.

The sufficiency is one explicit actual fixed-iid pose policy, necessity every allowed fresh causal policy. Group routing rows are identical for all selected groups, so the simultaneous direct membership Gram has rank one even here; the optical induction supplies extra field information, not extra observed labels. This is not a matching finite RMSE rate, an arbitrary many-group/minimax claim or a practical number of photons.

## 5. Precise antecedent and review boundary

Nearest quantitative author proof SCIENCE_QUADRATURE_CORE_THREE_WINDOWS_UNION_ACTUAL_COMPARABLE_COUNT_BOUNDARY.md; its formal independent math PASS SCIENCE_QUADRATURE_CORE_THREE_WINDOWS_UNION_ACTUAL_COMPARABLE_COUNT_BOUNDARY_INDEPENDENT_REDTEAM_AUDIT.md verifies both actual collars, active field not moment subtraction, chain norm/error, final raw moments and true-count comparable criterion. The present corollary repeats that recursion a fixed number of times under the explicit adjacent physical guard (1) and needs independent induction/physical scope review. No quantitative clipped-field continuation outside active domains is asserted.

No arbitrary sequence of growing K, weakening/closing or nonadjacent optical guards, general unequal-mass matching, arbitrary intersecting windows or spectral masks, unknown mark calibration or pupil/gain, different source prior, actual physical device construction, practical exposure or optical simulation. No numerical computation or execution.
