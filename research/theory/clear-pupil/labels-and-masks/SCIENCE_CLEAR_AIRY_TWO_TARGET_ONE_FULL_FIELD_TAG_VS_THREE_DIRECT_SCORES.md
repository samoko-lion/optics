# Two target covariances: one exact full-field tag versus three direct HIT scores

**Archive v116 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author mathematical candidate, 2026-12-24. Separate comparison for one fixed known clear-Airy model; no hardware, finite-dose rate, optical minimax statement, or run. It uses the already audited clear-Airy signed-germ and ordinary-null principles, but proves the explicit simultaneous construction below. Independent review is requested.

## 1. Actual shared experiment and normalized targets

Take true incident outer cutoff \(\kappa\) uniform on [1,2], known \(s=1/\kappa\in[1/2,1]\), no chromatic displacement, fixed positive native centered square aperture and known normalized clear-disk intensity kernel. In s coordinates the true incident density is \(q(s)=s^{-2}\), which integrates to one. Known efficiency is \(\eta(s)=s\), so \(0<\eta\le1\) and \(w=q\eta=s^{-1}\). The admitted source class consists of independently variable measurable unit nonnegative conditional spatial laws \(\mu_s\), supported in a fixed compact disk. Whenever a physical shear interpretation is made, include selected positive intrinsic-isotropy and strict support reserves; covariance recovery itself does not assume radial conditional profiles.

One opportunity at a known actual pose x gives true square HIT or pooled true MISS, including upstream efficiency rejection. With an added known spectral routing probability h, the possible outcomes are T, O, MISS: T and residual O are exclusive splits of the same true HIT conditional on color; their summed probability is ordinary HIT. The spatial kernel is the same for both HIT marks. There is one true incident opportunity, not two; no extra spatial or spectral measurement. Exact observation means the full raw conditional mean fields on a nonempty open two-dimensional pose patch, not a finite collection of samples.

Choose two normalized positive target densities relative to q,
\[
 \tau_1=(8/3)s^3,\qquad \tau_2=(24/7)s^4.
\]
Indeed \(\int_{1/2}^1 s\,ds=3/8\) and \(\int_{1/2}^1 s^2\,ds=7/24\). Their throughput ratios are
\[
 a_1=\tau_1/\eta=(8/3)s^2,\qquad
 a_2=\tau_2/\eta=(24/7)s^3.
\]
For each i the target is the central covariance of the true prewindow unit law \(\int q\tau_i\mu_s\,ds\). Each is an incident spectral selection, not a law conditioned on capture by the square. The same fixed source and same calibrated efficiency apply to both.

## 2. One actual added mask gives both exact covariances

Use \(h(s)=s/2\in[1/4,1/2]\), with positive residual probability \(1-h\). Then the actual raw fields for T and O determine their total (weight 1) and twice the T field (weight s). The calibrated h is a conditional HIT mark probability, not the emission fraction or a second opportunity. Both full fields are finite integrable spatial functions with compact Fourier support, so are real analytic in pose. Equality on the open patch gives equality everywhere. Fourier transform removes the known square aperture near zero, where its transfer is nonzero. These are exact identifiability steps, not finite noisy inversion.

On a real spatial direction e of unit norm, write \(\Phi_s(t)=\int e^{-it e^\top x}\mu_s(dx)\) and
\[
 M_g(t)=\int w(s)g(s)\Phi_s(t)\,ds .
\]
Compact spatial support ensures entire source characteristics with uniform bounds on compact complex t. The known clear Airy OTF is \(H(y)=(2/\pi)(\arccos y-y\sqrt{1-y^2})\) for \(0\le y\le1\), zero beyond one. At the signed near-DC scale its two analytic branches have H(st) and H(-st), respectively, for \(t>0\) and \(t<0\), with the same \(\Phi_s(t)\). In the common disk about zero of radius less than one, the branches \(F_g^\pm(t)=\int wg H(\pm st)\Phi_s(t)\) are uniquely continued from the corresponding real sides. These are determined for \(g=1,s\) by the actual T and O fields. The signed half-sum and divided half-difference obey
\[
 E_g=(F_g^++F_g^-)/2=M_g,\quad
 U_g=\frac{\pi}{8t}(F_g^--F_g^+)
   =M_{sg}-\frac{t^2}{6}M_{s^3g}-\frac{t^4}{40}M_{s^5g}+O(t^6).
\]
All remainder terms are analytic; the apparent denominator at zero is removable. The constants follow from \(H'(y)=-4\sqrt{1-y^2}/\pi\) and \(H(y)+H(-y)=2\) on these analytic central branches. For any needed weight g, \(M_g(0)=\int wg\) is known since \(\mu_s\) is unit mass at each color.

The following two explicitly known germ combinations have exactly the Taylor coefficients of the sought characteristic rows through degree two:
\[
 \begin{split}
 B_2(t)&=U_s(t)+\frac{t^2}{6}\int ws^4
           =M_{s^2}(t)+O(t^3),\\
 B_3(t)&=-\frac{6}{t^2}\,[U_1(t)-E_s(t)]
           -\frac{3t^2}{20}\int ws^5
           =M_{s^3}(t)+O(t^3).
 \end{split}
\]
In the second line, the removable difference prior to correction equals \(M_{s^3}(t)+(3/20)t^2 M_{s^5}(t)+O(t^4)\). The known correction removes the factor through order two; no unknown fourth or higher spatial moment is being supplied. The first derivative of \(M_{a_i}\) is \(-i\) times target mean along e and the second derivative is minus target raw second moment along e. Multiply \(B_2,B_3\) by \(8/3,24/7\), respectively. Using the two axes and their unit diagonal yields both target raw tensors and centroids; subtract each centroid outer product once. Thus a single added genuine same-kernel conditional-HIT tag identifies both target covariances.

This is the elementary affine-mask full leading space \(A=\operatorname{span}(1,s)\), \(W=\operatorname{span}(1,s,s^2,s^3)\). In contrast the usual DC-only summaries of this *same* mask provide only \(1,s,s^2\). One cannot take a noisy difference quotient of raw finite data and claim the exact germ argument gives a finite count estimate.

## 3. Zero added masks fail, even for a simultaneous same-shear admissible pair

The audited untagged criterion in a broad strict-reserve prior requires \(a_i\in\operatorname{span}(1,s)\) at zero phase. Neither is affine. To make the joint necessity self-contained, choose a smooth nonnegative compact cutoff \(\zeta\) in an interior spectral subinterval, positive on a smaller open interval. Let \(p\) be the finite-dimensional weighted L²(\(\zeta\,ds\)) projection of \(a_1\) onto \(\operatorname{span}(1,s,a_1-a_2)\), and put \(f=\zeta(a_1-p)\). Polynomial independence implies \(a_1\) is not in that span. Hence
\[
 \int f=\int sf=0,\quad
 \int a_1 f=\int a_2f=\int\zeta(a_1-p)^2=:I>0.
\]
The smooth compact twofold primitive \(b''=f\) with b and b' zero outside this subinterval exists by the first two zero moments; equivalently \(b(s)=\int_{-\infty}^s (s-u)f(u)du\). Define \(c=-(s^2b)''-(sb)'\). Then for real \(z\ge0\) the clear physical clipped transfer \(H(s\sqrt z)\) obeys weakly
\[
 L_z H(s\sqrt z)=0,\quad L_z=(1-zs^2)\partial_s^2+zs\partial_s .
\]
Indeed the transfer and its first derivative vanish at the outgoing edge and its second derivative has only an integrable square-root singularity. Thus there is no edge distribution from this second-order operator. The formal transpose applied to b is \(f+zc\), with vanishing endpoints, giving \(\int (f+zc)H(s\sqrt z)\,ds=0\) at every z.

Let \(\chi\) be any smooth compact even unit bump in a smaller disk on which a fixed baseline radial smooth source density \(\mu_0\) is bounded below, with support strictly inside the allowed disk. Take \(P=\partial_{x_1}^2-\partial_{x_2}^2\). Actual conditional sources
\[
 \mu_s^\pm=\mu_0\pm\epsilon\,w(s)^{-1}
       \left[f(s)P\chi+c(s)(-\Delta_x)P\chi\right]
\]
are nonnegative compact unit densities for a sufficiently small fixed \(\epsilon>0\). This uses bounded spectral coefficients, positive known w, bounded fixed spatial derivatives and the strict common baseline reserve. All additions have zero conditional mass. Under \(e^{-ik^\top x}\), the ordinary optical contrast is proportional to \(\widehat{P\chi}(k)\int(f+|k|^2c)H(s|k|)\,ds=0\). Therefore actual ordinary HIT probabilities agree at every pose after square integration; pooled MISS also agrees. No input spectrum, efficiency or optical-state change is involved.

The source perturbation changes neither mean; its weighted raw second tensor is \(\pm2\epsilon I\operatorname{diag}(1,-1)\) at **both** targets by integration by parts (the fourth-order c term has zero raw moments of order at most two). With the radial baseline covariance \(\sigma^2 I_2\), each world's two target covariances coincide:
\[
 \Sigma_1^\pm=\Sigma_2^\pm
     =\sigma^2 I_2\pm2\epsilon I\operatorname{diag}(1,-1).
\]
For small \(\epsilon\) these are positive definite and nonproportional across worlds. If desired, both targets within one world have isotropic intrinsic covariances under the same determinant-one SPD shear pullback \(S_\pm=(\Sigma_1^\pm/\sqrt{\det\Sigma_1^\pm})^{1/2}\). It is arbitrarily close to identity, hence preserves a strict interior support/shear reserve when chosen sufficiently small. No condition that every color profile be intrinsically radial is used. Thus even simultaneous target covariance necessity survives the optional common selected-intrinsic-isotropy interpretation in any prior admitting this construction. This is exact ordinary-law failure, not a large-noise simulation.

Consequently for this fixed two-target fixture one added label suffices and zero does not. It is the minimum under freely designed ideal calibrated color-only probabilities in the exact full-field experiment and the declared broad reserve prior.

## 4. Direct score representations require three HIT categories instead

For a *different* restricted task, require a fixed finite vector decoder \(v_j\in\mathbb R^2\) on each actual HIT label, with zero on pooled MISS, whose conditional color-only score reproduces both ratio weights:
\[
 \sum_j p_j(s)v_j=(a_1(s),a_2(s)),\quad p_j\ge0,\quad \sum_j p_j=1.
\]
Actual spatial HIT probability and known efficiency then multiply the same conditional mean at each color. This is the pointwise direct representation requirement, not the criterion for general nonlinear full-field inference. Two HIT scores could only realize values in their line segment. The pair \(((8/3)s^2,(24/7)s^3)\) has noncollinear essential range: a constant affine equation would be a polynomial relation among 1,s²,s³ on an interval, forcing all coefficients zero. This excludes even negative real scores with two labels.

Three HIT labels suffice with nonnegative score vectors
\[
 v_0=(0,0),\quad v_1=(8,0),\quad v_2=(0,72/7)
\]
and probabilities \(p_1=s^2/3,p_2=s^3/3,p_0=1-p_1-p_2\). The two positive probabilities and residual are legal, \(p_0\ge1/3\), and the conditional score means are exactly \(a_1,a_2\). All categories partition the same true HIT. A zero vector on residual HIT does not make that category a true MISS; retaining the actual exhaustive records makes their distinction explicit.

So this example has **three minimum HIT categories (two added labels)** for fixed direct vector score reproduction, but **two HIT categories (one added label)** for exact full-field covariance recovery. The full-field one-tag construction exploits the optical response jointly, not a pointwise deterministic vector weight. The two observations are separate designs at the same true-incidence normalization; neither generates extra photons or independent target readings. The result is not a finite-n performance ordering, minimum hardware-port count, arbitrary target theorem, or novelty claim about convex hull representations. It does not state that any analytic conditional probability has an exactly calibrated realizable optical splitter. No execution.

## Proof lineage

The audited ordinary clear criterion is in \`optics_airy_continuum_efficiency_incident_detected_exact_classification_20261223.md\`, with its independent mathematical and physical audits. The affine-mask \(W=\Pi_3\) special case is included in §4 of \`optics_companion_connected_analytic_target_DC_full_minimum_self_contained_20261223.md\`, whose corrected independent readback is \`optics_companion_connected_analytic_target_DC_full_minimum_self_contained_revised_independent_readback_20261223.md\`. That companion counts one selected target's rows under its own assumptions, whereas this note explicitly treats two target covariances and compares to fixed direct vector scores, not to a redesigned DC-only summary. The present construction is complete above, subject to independent review.
