# Pair-specific actual-count divergence and risk bound after adding the matching affine HIT tag

**Archive v114 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below is retained as the original proof record.**

**New symbolic analytical corollary, independent math/physical review requested.** Use the dual-PASS prescribed-amplitude ordinary clear-Airy positive covariance pair at fixed known efficiency η=1/κ. Add one actual affine spectral HIT tag \(h(\kappa)=\kappa-1\) (κ minus one, NOT reciprocal κ). True complete categorical observations retain complement HIT and true pooled MISS, all n opportunities paid. We bound two-world KL/Hellinger by a symbolic compact-pose capture floor and the existing perturbation envelope, yielding a finite true-count two-point risk lower. No practical n threshold, estimated magnitude, general minimax sharpness, new simulation or execution.

## 1. Fixed physical pair and actual matching tag experiment

Retain the accepted symbolic pair from \`optics_airy_known_inverse_cutoff_efficiency_positive_adjoint_spin_pair_symbolic_trace_normalized_covariance_gap_certificate_20261223.md\`: known clear circular normalized Airy, κ∈[1,2], uniform true incident q=1, known η(κ)=1/κ, known displacement d=0, actual registered square Q of positive area, common compact spatial support inside radius R. True desired incident covariance normalized spin \(e_1(\Sigma)=(\Sigma_{11}-\Sigma_{22})/\operatorname{tr}\Sigma\). The two actual positive centered unit conditional laws
\[
\mu_\kappa^\pm=p_R\pm\epsilon_R\psi_\kappa
\]
have zero mass difference at every color, signed perturbation supported radius r_s=R/4, uniform density bound \(\|\psi_\kappa\|_\infty\le J_R\), prescribed \(\epsilon_R=1/(2\pi R^2J_R)\). Existing proof gives exact equal ordinary raw HIT/MISS field for all real registered poses, but actual normalized incident covariance spin contrast gap
\[
\Delta_e=|e_1(\Sigma_+)-e_1(\Sigma_-)|\ge g_R:=8/(\pi R^4J_R)>0.
\tag{1}
\]
All constants symbolic positive as certified; no practical value or shear interpretation inferred.

Now use one actual conditional-on-HIT tag probability \(h(\kappa)=\kappa-1\in[0,1]\), known exactly, independent routing given true wavelength and HIT. Each true fresh incident at registered pose p yields exactly one mark T=tagged HIT, O=other HIT, M=true pooled MISS (including optical loss). Let \(J_\kappa^\pm(p)\) denote actual normalized monochromatic true square capture probability of source μ at that pose *before* known scalar throughput. Then actual probabilities
\[
T_\pm(p)=\int_1^2 \eta(\kappa)h(\kappa)J_\kappa^\pm(p)d\kappa,\quad
O_\pm(p)=\int_1^2\eta(\kappa)(1-h(\kappa))J_\kappa^\pm(p)d\kappa,\quad
M_\pm(p)=1-T_\pm(p)-O_\pm(p).
\tag{2}
\]
No wavelength observed on MISS, independent mark channels or free additional photon record. For given photon, adding a label refines its HIT only.

The tag is matching in the exact algebraic sense \(\eta(1+h)=1\). From actual T,O, incident-weighted prewindow optical field is \(2T+O\), because ordinary H=T+O and H+T=∫η(1+h)J=∫J. Thus exact tagged law identifies the incident true covariance in this example by the accepted *unit-gain* clear-Airy d=0 incident theorem (known spectrum, broad compact shapes; a=1). In particular this specific pair is distinguished by the full tagged pose law on nonempty open 2D patch: if tagged T equal along with ordinary H equality, their virtual linear combination ∫J would be equal, contradicting (1). This is exact matching, not a lower bound on the magnitude of a particular pose's difference.

## 2. Uniform actual capture/probability floors and pair discrepancy

Fix any allowed **bounded compact pose closure** \(\mathcal P\) (or restrict actual adaptive policies to a fixed bounded set and take its compact closure). Define actual point capture
\[
W(\kappa,p,x)=\int_{Q+p}P_\kappa(y-x)dy,
\]
where Pκ known normalized monochromatic Airy PSF intensity, Q actual square with nonempty interior, κ in compact positive [1,2], x in closed common spatial support disk \(\overline B_R\). This function continuous in κ,p,x by fixed aperture and Airy continuous scaling on compact arguments. It is strictly positive for each such triple: Airy intensity nonnegative real analytic nonzero function (origin positive and intensity zeros cannot contain open region), so integral over any positive-area translated square cannot vanish. Thus compactness gives one symbolic common lower floor
\[
j_*=\min_{\kappa\in[1,2],\,p\in\mathcal P,\,|x|\le R} W(\kappa,p,x)>0 .
\tag{3}
\]
Also W≤1 by normalized PSF. Hence actual capture J of any unit source supported disk, in particular both worlds, between j_* and1. No numerical lower bound claimed; floor depends on known geometry/units/R/allowed pose closure and can become small.

Known prewindow tagged and residual admitted masses are
\[
A_T=\int_1^2(\kappa-1)/\kappa\,d\kappa=1-\log2>0,\quad
A_O=\int_1^2(2-\kappa)/\kappa\,d\kappa=2\log2-1>0 .
\tag{4}
\]
Positivity follows directly integrands positive on interval interior; no per-color floor on h or 1−h required (both vanish at one endpoint). Both actual worlds have \(T_\pm\ge j_*A_T\), \(O_\pm\ge j_*A_O\); true M≥1−∫η=1−log2>0 even if square captured all transmitted photons. These are actual categorical probabilities with known prewindow normalization, not capture-conditioned frequencies.

Ordinary H=T+O is exactly same by accepted pair, so for every pose
\[
\delta(p):=T_+(p)-T_-(p)=-(O_+(p)-O_-(p)),\qquad M_+(p)-M_-(p)=0 .
\tag{5}
\]
For each κ, \(J_\kappa^+(p)-J_\kappa^-(p)=2\epsilon_R\int W(\kappa,p,x)\psi_\kappa(x)dx\). Because ψ has zero mass and 0≤W≤1, \(\big|\int W\psi\big|\le\frac12\|\psi\|_{L^1}\) (equal positive/negative total signed masses). Support radius r_s and uniform density envelope imply \(\|\psi_\kappa\|_1\le\pi r_s^2J_R\). Thus
\[
|\delta(p)|\le \epsilon_R \pi r_s^2 J_R A_T,\quad
|\delta(p)|\le \epsilon_R \pi r_s^2 J_R A_O
\]
using separately actual T and O and their opposite differences (5). Set
\[
D_{\rm pair}=\epsilon_R\pi r_s^2 J_R \min(A_T,A_O)
=\frac{r_s^2}{2R^2}\min(A_T,A_O)=\frac1{32}\min(A_T,A_O).
\tag{6}
\]
Last equality uses prescribed r_s/R=1/4 and symbolic ε; it is exact algebraic upper bound, not a measured tag discrepancy or practical precision. Could replace with any sharper certified actual discrepancy; no such evaluation here.

## 3. One-incident complete categorical divergence

For either ordering of the true categorical laws P_±(·|p) in (2), all denominators have positive floors. The standard \(\log x\le x-1\) bound gives KL≤Pearson χ², so by (5)–(6)
\[
D_{\rm KL}(P_+(\cdot|p)\Vert P_-(\cdot|p))
\le\delta(p)^2\big(T_-^{-1}+O_-^{-1}\big)
\le K_{\rm pair},
\quad
K_{\rm pair}:=\frac{D_{\rm pair}^2}{j_*}\left(\frac1{A_T}+\frac1{A_O}\right).
\tag{7}
\]
Reverse direction same bound. True MISS retained, difference zero; no need to condition on HIT. If one used a normalized label conditional only on captures, the bound would be a different observation model.

Use squared Hellinger convention \(H^2(P,Q)=\sum_c(\sqrt{P_c}-\sqrt{Q_c})^2=2[1-\mathcal A(P,Q)]\), \(\mathcal A=\sum_c\sqrt{P_cQ_c}\). Since \((\sqrt{P_c}+\sqrt{Q_c})^2\ge4 j_* A_c\) for T/O (both world floors), exact δ differences and same MISS yield
\[
H^2(P_+(\cdot|p),P_-(\cdot|p))\le K_{\rm pair}/4,\qquad
\mathcal A(P_+,P_-)\ge [1-K_{\rm pair}/8]_+ .
\tag{8}
\]
All p∈\(\mathcal P\) uniformly. This is an upper on observed mark-law divergence, not on latent κ/source oracle, whose data are not observed.

## 4. n true incidents, including common causal pose policy, and two-point covariance risk

Fix arbitrary common causal pose policy restricted to \(\mathcal P\), each true fresh incident independent conditional on chosen pose and world, may adapt pose/stop to its actual past recorded T/O/M and poses, and may use common internal randomization. At same history its next-pose/decision kernel is identical in the two possible worlds; actual next-mark KL conditional on any pose ≤K_pair by (7). Chain rule for full recorded transcript length at most n true incidents (pad after stop with common deterministic null records) gives
\[
D_{\rm KL}(\mathbb P_+^{(n)}\Vert\mathbb P_-^{(n)})\le n K_{\rm pair}.
\tag{9}
\]
Reverse same. Logged poses themselves add no conditional-policy divergence for common policy. Independent iid poses special case. No extra charge-free latent spectral observation. Optional independent matched point arm, if genuinely same law in both worlds and common policy, contributes zero additional divergence, but it is a distinct actual counted arm; no such arm needed for this stated result.

Likewise uniform one-step affinity bound \(a=[1-K_{\rm pair}/8]_+\) from (8) applies to conditional next recorded pose+mark since common pose kernel integrates mark affinity. Induction of square-root transcript densities (including common stopping) gives \(\mathcal A_n\ge a^n\): integrate last conditional affinity at each common possible history, then iterate; deterministic padded step affinity1≥a. Simpler unconditional consequence from KL (9) and Jensen is
\[
\mathcal A_n=\mathbb E_{\mathbb P_+^{(n)}}\exp[-\tfrac12\log(d\mathbb P_+^{(n)}/d\mathbb P_-^{(n)})]
\ge\exp[-nK_{\rm pair}/2],
\tag{10}
\]
absolute continuity supplied by common policy/positive mark floors. Valid even if a=0; do not interpret negative Hellinger lower bound.

For any estimator of scalar normalized covariance spin e1 from actual transcript, let densities p_n,q_n of two worlds relative common dominating measure. Equal-prior squared-loss Bayes risk lower is \(\frac{\Delta_e^2}{2}\int \frac{p_nq_n}{p_n+q_n}\), obtained by pointwise posterior mean/variance. Since \((\int\sqrt{p_nq_n})^2\le(\int p_nq_n/(p_n+q_n))(\int(p_n+q_n))=2\int p_nq_n/(p_n+q_n)\), worst two-world RMSE is at least \(\Delta_e\mathcal A_n/2\). Combining (1),(10) gives the promised pair-specific symbolic finite true-count lower:
\[
\boxed{\ \max_{\pm}\big(\mathbb E_\pm|\widehat e_1-e_1(\Sigma_\pm)|^2\big)^{1/2}
\ \ge\ \frac{g_R}{2}\exp[-n K_{\rm pair}/2]\ } .
\tag{11}
\]
One may use maximum of (10) and the product affinity lower if desired. This is a deterministic analytical two-point lower for every n and each common allowed bounded-pose causal design, not an asserted minimax rate or tight discrimination exponent. All quantities symbolic known-model bounds; j_* and actual amplitude/target constants not numerically evaluated. It does **not** imply a scientifically useful count threshold, detectability, optimality of the particular tag or a broad class lower beyond inclusion of this exact pair. Actual matching label restores exact identifiability in the known model, and yet any fixed finite n has this nonzero pair-based lower (possibly conservative). No real instrument, data, numerical or optical execution.

**Review request:** effective known matching probability h=κ−1 sign/convention, true categorical normalization and prewindow floors, square capture floor using normalized Airy, perturbation L1/zero-flux half bound, chain KL/affinity with actual n adaptive opportunities, Bayes squared risk coefficient. No new optical evaluation.
