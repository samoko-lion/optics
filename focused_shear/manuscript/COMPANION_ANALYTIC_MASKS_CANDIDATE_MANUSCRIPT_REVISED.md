**New recovery-stage document; not an original historical byte stream.** Integrated separate English companion candidate; independent revised scope readback PASS, human proof completion and external validation unrecorded; not submission-ready.

> **Author-only companion candidate.** Not for submission or external circulation. Separate from the clean v40 untagged continuum paper, which is unchanged.

# When Do Fixed Spectral Masks Identify Covariance in Airy Imaging?

## Abstract

Fixed spectral masks can reveal more about a pre-optical covariance than their usual low-order moment summaries suggest. We characterize this difference for calibrated clear-Airy imaging with a finite known menu of color-only labels on square hits. The observation is the exact joint law of tagged hits, the residual hit, and true misses on an open translation patch, with normalization per incident photon. For \(n\) independent spectral weights including the ordinary total, the two signed Airy branches yield \(2n\) analytic integral rows. Eliminating dependent leading terms by removable division produces a unique \(2n\)-dimensional leading space. In the broad compact-source class with strict local positivity reserves, the selected covariance is identifiable precisely when the analytic target-to-throughput ratio and its products with both displacement coordinates belong to this space. Otherwise positive sources can match the complete law and differ in covariance. A fixed power mask menu exhibits a strict gap between full-law and ordinary DC identification, without implying a difference between freely redesigned optima. A smooth mask with an isolated flat contact shows why a generic low-DC converse cannot simply be extended to smooth masks and smooth targets.

## 1. Introduction

Spectral coding does not always aim to recover a full spectral image. A downstream task may require only a single tensor of the light before blurring, such as a covariance under the incident rather than the admitted spectral weight. The question is then not how many independent coefficients a decoder can return, but which target quantities the *specified measured law* determines. We study what changes when fixed calibrated color masks mark some actual hits, without changing the position response at a given wavelength. The untagged theory supplies the reference experiment; mask-dependent identifiability is a separate problem.

Several earlier results motivate this distinction. [Semboloni et al., Eqs. 11, 16 and 25](https://doi.org/10.1093/mnras/stt602) recover an unweighted pre-seeing quadrupole under finite PSF-moment assumptions, compare weighted responses under the same applied shear, and use two filters for an affine local-SED model. [Nakajima and Bernstein, §§5.2.2–5.2.3](https://doi.org/10.1086/511957) identify the classical Airy cusp and divergent radial second moment as a source of shape bias when a smooth finite expansion misrepresents the PSF. [Nussbaum-Hoffer and Michaeli, §2, Lemma 2.1](https://openaccess.thecvf.com/content_ICCVW_2019/papers/PBDL/Hoffer_Multispectral_Reconstruction_From_Reference_Objects_in_the_Scene_ICCVW_2019_paper.pdf#page=2) exhibit invisible spectral offsets in the full blur of a known edge, while [Chen, Gu and Liu, Eqs. 1–2 and 5–7](https://doi.org/10.1038/s41377-023-01355-4) estimate a scalar spectrum against wavelength-scaled diffraction templates. Here the incident spectrum and the optical masks are known, the wavelength-conditioned spatial profiles can vary independently, and the target is a specified spatial covariance rather than a set of spectral image coefficients.

The usual low-order, near-zero-frequency summaries expose each mask \(h_i\) and its product \(s h_i\) with reciprocal cutoff \(s\). If these rows are dependent, counting them gives too little information about the *full* law. The two signed physical Airy germs allow an exact row relation to be subtracted and its common vanishing factor to be divided out. The resulting leading weights read the first and raw second source moments after a known unit-mass correction. The converse constructs an adjoint null of every actual category field that preserves unit conditional mass and changes the selected tensor. Analyticity is required of the masks and target rows in this theorem, not of the conditional source profiles. A physical shear conclusion additionally uses positive intrinsic isotropy for the selected weighting.

For two fixed masks proportional to \(s\) and \(s^2\), the complete fields reach polynomial weights through degree five, although that menu's ordinary DC rows stop at degree three. Other masks can already reach degree five at ordinary DC, so the comparison is with the same fixed menu, not with an optimum over redesigned masks. Conversely, an exact smooth example with one isolated infinite-order Wronskian zero recovers a smooth nonanalytic target outside the naive four-row DC span. The mask supplies the flatness used in that example; it is not a smoothness assumption on the unknown source. These are exact-law distinctions. Below we also distinguish designing for one specified target from preserving every row a chart can supply, and show how known exterior profiles can change that comparison. None of these distinctions settles stability from finite counts or device realizability.


## 2. Fixed known analytic masks

### Theorem 1. Full-law spectral target space

Let \(J\subset(0,\infty)\) be a compact interval of reciprocal cutoff \(s\) with positive length; the normalized clear circular Airy cutoff is \(1/s\). The true incident spectrum \(\nu(ds)=q_s\,ds\) has known positive continuous density, and the scalar efficiency \(\eta\in(0,1]\) and registered displacement \(d\in\mathbb R^2\) are known and continuous. An actual fixed square is translated on a nonempty registered open 2D patch. Given a square HIT at cutoff \(s\), assign one extra label with a known probability \(h_i(s)\), \(1\le i\le m\), or the residual label with probability \(1-\sum_i h_i(s)\); \(h_i\ge0\) and the sum is at most one. Retain pooled true MISS. Given cutoff and a true square HIT, the label is independent of latent spatial position and of the blur draw. All labels share the same spatial transfer, aperture, registered phase and throughput at fixed \(s\). The complete data here are the exact raw per-incident category fields, not samples at finitely many poses. The ordinary HIT field is their HIT sum and is not a second observation.

Suppose \(h_0=1,h_1,\ldots,h_m\) are real analytic near \(J\) and independent there; a dependent menu can be reduced to a weight basis containing 1 by known linear combinations of its fields, without interpreting the signed basis as physical probabilities. Set \(n=m+1\), \(D=2n\). The unblurred pre-phase spatial conditionals have unit mass and a common compact support and can vary independently with \(s\). For the converse, admit the strict local phase-aligned positive support reserve and the positive tensor/pullback reserve on a detecting interval. For a known nonnegative normalized target weight \(\tau\), write \(a=\tau/\eta\). Require \(a,ad_1,ad_2\) to be analytic for this general theorem; neither the efficiency nor the conditional sources need be analytic. The physical shear interpretation requires positive intrinsic isotropy for this selected aggregate only.

For \(z\) near zero, set
\[
 V_z(s)=\int_0^s\sqrt{1-zv^2}\,dv,\qquad
 \mathcal F_z=(h_i,h_iV_z)_{i=0}^{m}.
\]
If the \(z=0\) values are linearly dependent as functions of \(s\), replace a nonconstant row by a real constant-coefficient dependency with nonzero coefficient in that row and divide the new row by \(z\). Keep the row 1. Iterate while such a dependency remains. The resulting rows \(B_j(s,z)\) are analytic at zero, the process terminates, and
\[
 \mathcal W=\operatorname{span}_{\mathbb R}\{B_j(s,0):0\le j<D\}
\]
is \(D\)-dimensional and independent of elimination choices. The exact whole-field law identifies the selected central covariance **iff** \(a,ad_1,ad_2\in\mathcal W\) in the admitted broad class. The usual DC span \(\operatorname{span}\{h_i,sh_i\}\) is contained in \(\mathcal W\), and equals it when its \(D\) rows are already independent.

#### Proof roadmap

* **Termination and uniqueness.** Choose two disjoint sets of \(n\) interior evaluation nodes with nonsingular mask matrices. The \(D\)-node determinant expands into products of \(n\) factors \(V_z(s_i)\), with at least one nonzero coefficient from the two mask matrices. Distinct factors have separate first branch points \(z=s_i^{-2}\) with nonzero \(3/2\)-power term. At the earliest remaining branch a putative zero relation splits as \(A+V_iB=0\) with \(A,B\) analytic there; an analytic \(B\) of finite vanishing order cannot remove the half-integer term. Repeating on the smaller subfamilies proves a nonzero determinant germ. Every row division spends one unit of its finite vanishing order. Evaluating at invertible terminal nodes shows that the change of terminal list and its inverse are analytic at zero; hence their leading spans coincide.
* **Reachable spatial moments.** Exact square means extend from the open patch by compact optical bandwidth. Divide by the known square factor near zero. For signed ray frequency \(t\) and \(z=t^2\), the two physical halves give the analytic germs with factors \(1\mp(4/\pi)tV_z(s)\). Their combinations give precisely the integral rows in \(\mathcal F_z\) against the shifted source transform and weight \(q_s\eta\). Perform the same removable row operations on those germs. For \(B_j=u_j+zv_j+\cdots\), the first derivative gives the \(u_j\)-weighted shifted first moment with its Fourier sign; the second gives the negative shifted directional raw second moment plus the known \(2\int q_s\eta v_j\,ds\), since each color mass is one. Extract the vector/tensor, undo both phase cross terms, add the known pure-phase terms, and center the normalized target once. These operations infer exact functionals of the same data, not extra frequency samples, spectral labels, or Airy spatial moments.
* **Whole-law converse.** Drop the constant row and form the common derivative cofactor of order \(D\), with the \(V_z\)-type rows expressed rationally in \(s,z\) after factoring their derivative. With \(G=1-zs^2\), clearing by \(G^{n(D-1)+D}\) leaves at least \(G^D\) on every coefficient. The determinant of the derivative-row transform from \(p\) eliminations is a nonzero constant times \(z^{-p}\); thus the cleared polynomial cofactor has an exact factor \(z^p\). Divide it in the polynomial ring. The \(G^D\) reserve at physical \(z>0\) makes the truncated Airy edge integrations by parts valid. At \(z=0\) the terminal cofactor has local kernel \(\mathcal W\) on a regular interval; analytic target rows continue the same-coefficient identity through isolated Wronskian zeros. A failed row has an actual local detecting test. The real spectral transpose, finite spatial Laplacians, and a compact phase-realigned dipole or quadrupole give opposite small perturbations of a strict positive baseline. They preserve every conditional unit mass and all exact HIT, residual and MISS fields. The zeroth Laplacian term alone changes the target’s first/raw-second moments. The quadrupole detects a failure of \(a\), or the perpendicular dipole detects \(ad\) with unchanged selected centroid when \(a\) passes; the resulting nonzero trace-free tensor contrast yields distinct physical shears under the prescribed isotropic pullbacks.

### Fixed-chart illustration: the one-mask Möbius exception

The ordinary law has \(\mathcal W=\operatorname{span}\{1,s\}\). For one nonconstant analytic mask \(h\), a non-identically-zero Wronskian of \(1,s,h,sh\) gives their four-row span as the full-law space. In the nonconstant Möbius case \(h=N/\alpha\), with affine numerator and positive affine denominator on the band, the full-law space is \(\mathcal P_3/\alpha\) while the usual DC space is \(\mathcal P_2/\alpha\). A further removable signed-ray division retrieves the additional weight; its known quadratic mass correction is still needed before reading the raw second tensor. For \(h=s/2\) on \(s\in[1/2,1]\), \(d=0\), incident \(\tau=1\), and \(1/\eta=1+\epsilon s^3\) with \(\epsilon>0\), full fields identify the target and this chart's usual DC transcript does not. This is a fixed-chart distinction, not a minimum over freely redesigned masks.

### Corollary 1.1. A fixed rational common denominator

Let \(Q>0\) on \(J\), with \(\deg Q\le m\). Take legal masks \(h_i=P_i/Q\) where \(\{Q,P_1,\ldots,P_m\}\) spans the polynomial space \(\mathcal P_m\) of degrees at most \(m\). For this **fixed** physical menu the full-law space is \(\mathcal P_{2m+1}/Q\); its usual low-DC space is only \(\mathcal P_{m+1}/Q\). The target criterion is
\[
 Qa,\quad Qa\,d_1,\quad Qa\,d_2\in\mathcal P_{2m+1}\quad(\nu\text{-a.e.}).
\]
Here a known nonnegative normalized \(\tau\), with integrable rows, suffices; target analyticity is not needed. Pointwise membership is appropriate for continuous rows. Necessity uses the same physically admitted detecting reserve.

The exact germs now supply \(p\) and \(pV_z\), \(p\in\mathcal P_m\), relative to the weight \(q_s\eta/Q\). Subtract polynomial terms already known, separate even and odd limiting powers, and use the invertible moment-Hankel blocks of the Airy expansion to get all leading monomials through \(2m+1\). The common cleared differential cofactor in derivative columns \(m+1,\ldots,2m+2\) has exactly removable parity-determined powers of \(z\). Its DC limit normalizes to \(\partial_s^{2m+2}\); its distributional kernel is precisely \(\mathcal P_{2m+1}\), including for locally integrable target rows. Thus the detecting test and positive all-frequency counterpair work for the stated a.e. criterion, not only for analytic targets.

For \(m\ge1\), take \(Q=1+s^m\), \(P_i=\epsilon s^{i-1}\), \(\eta=\gamma Q/s\) with fixed legal small positive scales, incident \(\tau=1\) and \(d=(0,s^{2m})\). The required numerators are \(s/\gamma,0,s^{2m+1}/\gamma\), so the full law identifies the target. The independently checked positive counterpair for the reduced record kills the low-DC rows and matches the **whole ordinary field** while changing true shear. Its compact spectral coefficient is \(Q\zeta^{(m+2)}\) for a suitable nonnegative smooth interior test \(\zeta\); its first two ordinary spectral moments vanish, so its twice-integrated compact test supplies the ordinary Airy adjoint null. The pairing with the \(s^{2m+1}/\gamma\) phase row is nonzero. This pair does not match all tagged fields.

### Proposition 1.2. An exact finite-jet certificate for a fixed rational submenu

Write a finite rational menu over a known common \(Q>0\) with no zero on \(J\). Let its numerator space, including \(Q\) for the ordinary row, be \(\mathcal E\subset\mathcal P_{D_{\mathrm{num}}}\) of dimension \(n\); the degree guard \(D_{\mathrm{num}}\) applies **after** putting all weights over that common denominator. It need not be the channel number or the dimension \(D=2n\) of Theorem 1. The complete leading weight space is \(\mathcal V/Q\) for a \(2n\)-dimensional \(\mathcal V\subset\mathcal P_{2D_{\mathrm{num}}+1}\). An exact normalization can be chosen with pole order at most \(D_{\mathrm{num}}\) in \(z=t^2\). The first and raw second shifted source moments for its entire leading space therefore need the two raw signed half-ray jets only through order \(2D_{\mathrm{num}}+3\), with known aperture division near DC and the unit conditional-mass correction. This is a bound for symbolic extraction of weights and moments from the exact fields, not a count of physical observations.

For the finite construction use the ambient even/odd Hankel normalization for the full polynomial space \(\mathcal P_{D_{\mathrm{num}}}\). Its analytic weight basis has independent monomial limits through degree \(2D_{\mathrm{num}}+1\). The original ambient rows have a polynomial coordinate matrix \(F(z)\) of degree at most \(D_{\mathrm{num}}\), and the explicit ambient inverse has pole at most \(D_{\mathrm{num}}\). The submenu matrix is \(A(z)=L F(z)\) with \(L\) constant of full row rank. Hence \(A\) has a right inverse \(R=F^{-1}L_{\rm right}\) with that pole bound. Select a nonzero maximal column minor \(I\) of minimal valuation. The matrix \(N=A_I^{-1}A\) is analytic at zero by the minor ratios and \(N_I\) is the identity; the identity \(A_I^{-1}=NR\) gives the pole bound without mistaking the pivot determinant's valuation for its inverse pole. Independence of the monomial limit makes \(N(0)\) exactly the attainable leading space. Equivalently, writing \(A(z)=\sum_j A_j z^j\), solve the finite cancellation equations and keep the indicated output:
\[
 \sum_{i+j=k}b_i A_j=0\quad(0\le k<D_{\mathrm{num}}),\qquad
 \text{output } \sum_{i+j=D_{\mathrm{num}}}b_i A_j,
 \qquad i=0,\ldots,D_{\mathrm{num}}.
\]
The extra one in the raw order bound comes from the signed divided difference by \(t\); after a possible \(t^{-2D_{\mathrm{num}}}\) normalization one still needs the normalized coefficients through \(t^2\). The pole order is sharp for this normalized-weight extraction on the full degree-\(D_{\mathrm{num}}\) polynomial menu; this is not minimality of the raw jet order across all optical inversions. Nor does a failed finite submenu membership alone extend the rational a.e. necessity of Corollary 1.1 beyond its hypotheses.

## 3. The exact DC transcript

### Theorem 2. Fixed DC spaces and target-specific label counts

Keep the calibrated square experiment with one true incident and one actual categorical mark. The known color-only probabilities \(h_1,\ldots,h_k\) are nonnegative and sum to at most one, **conditional on a square hit and cutoff**. The other marks are the residual HIT with weight \(1-\sum_i h_i\) and pooled true MISS. Given cutoff and HIT, the label is independent of the latent spatial position and blur draw; it must not change the square, spatial transfer, registered phase or throughput. There is one additional raw HIT label per \(h_i\), not one photon per extracted derivative. For the design below allow bounded measurable calibrated probability functions on the admitted band; no hardware realization or causality is inferred.

Let \(U\) be the admitted finite union of positive-width active spectral blocks. The observations in this theorem are: the *complete ordinary untagged field*; the stipulated per-cutoff exterior spatial moments through some fixed \(M\ge2\), in actual post-shear, pre-phase coordinates; and the exact low-DC coefficients of each extra category sufficient to give shifted first and raw second moment rows at \(h_i\) and \(sh_i\). There is no complete tagged category field among these extra inputs. Use the same positive incidence and efficiency floor and the broad compact source class with strict local and common phase-aligned positive bridge reserve throughout the actual active witness and its intervening gap, and a positive tensor/pullback reserve. The lower uses the calibrated common-bridge weighted-control assumptions (including positive weighted Hardy control and the two valid active anchors), not merely positivity somewhere. Targets are known normalized nonnegative \(\tau\), with bounded continuous \(a=\tau/\eta\) and \(ad_j\). The spectral variables and target rows are known for this design calculation.

Write \(E=\operatorname{span}\{1,s\}|_U\). A fixed mask list identifies the selected covariance from this transcript iff
\[
 a,\ ad_1,\ ad_2\ \in E+\sum_{i=1}^k\operatorname{span}\{h_i,sh_i\}\quad(\nu\text{-a.e. on }U).
\]
Form the products before restriction to \(U\). With bounded measurable masks this is an equality of incident-a.e. classes. Pointwise membership is equivalent only when the target rows and all relevant weight rows have continuous representatives on \(U\). The residual row is a known linear combination after the ordinary total. By the calibrated DC quotient proof, sufficiency uses the known exterior contributions to these low source-moment rows and centers the selected aggregate once. Necessity uses an actual positive compact pair matching the full ordinary field, every supplied DC row and the exterior moment table. A failing row does **not** imply equality of complete tagged fields. Physical shear for the pair needs the positive isotropic intrinsic aggregate of the selected target.

For the minimum number \(k\) of extra labels **in this transcript**, put
\[
 r=\dim\!\left[(E+\operatorname{span}\{a,ad_1,ad_2\})/E\right]\le3 .
\]
Let \(t(s)\in\mathbb R^r\) list basis representatives of these target rows modulo \(E\), and let \(\Pi_j\) be polynomial functions through degree \(j\) restricted to \(U\).

* **L:** There are linearly independent real \(u,v\in\mathbb R^r\) with \((u+sv)^\top t(s)\in\Pi_2\).
* **Q** (only \(r=3\)): There are linearly independent \(u,v,w\in\mathbb R^3\) with \((u+sv+s^2w)^\top t(s)\in\Pi_3\).

| \(r\) | Minimum additional HIT labels \(k\) for this DC transcript |
|---:|---|
| 0 | 0 |
| 1 | 1 |
| 2 | 1 if L holds; otherwise 2 |
| 3 | 2 if L or Q holds; otherwise 3 |

The tests are identities on the admitted spectral set, not numeric checks at a handful of sampled cutoffs. Ordinary-plus-extra counting uses \(k+1\) actual HIT labels including the residual, and one true MISS. Here Q denotes a polynomial-normal test, not a denominator of a rational mask.

#### Syzygy proof roadmap

Equivalently seek \(t=b+(A_0+sA_1)g\), with vector-affine \(b\), real constant matrices and \(k\) bounded scalar mask functions \(g\) before probability normalization. This gives \(\lceil r/2\rceil\le k\le r\). For \(r=2,k=1\), a nondegenerate affine column has a perpendicular affine normal with independent coefficients; otherwise a constant annihilator gives a forbidden affine dependency of \(t\). Its scalar pairing with \(t\) is in \(\Pi_2\), giving L. For \(r=3,k=2\), the columns must be independent over \(\mathbb R(s)\), since otherwise they lie in a fixed real plane and again give a forbidden constant annihilator. Take their cross product and divide out the real polynomial gcd. A linear primitive normal necessarily has coefficient rank two. A quadratic normal of coefficient rank two could be written \((p,q,0)\) in constant coordinates with coprime \(p,q\), at least one of degree two. Its two perpendicular affine columns would then both lie in the remaining constant direction by divisibility, a contradiction. Thus a quadratic normal has coefficient rank three, giving Q.

Conversely, use the independent normal coefficients as coordinates, and subtract a vector-affine \(b\) that supplies the allowed polynomial right-hand side. For L the remaining first two coordinates are \((-s,1)g_1\), with a third free coordinate if present. For Q the remaining vector is generated by \((-s,1,0)g_1+(0,-s,1)g_2\). These formulas use no division and give bounded mask functions. For \(G=\max(1,\max_i\|g_i\|_\infty)\), the lift
\[
 h_i=\frac{1}{2(k+1)}+\frac{g_i}{4(k+1)G}
\]
gives strictly positive label probabilities, residual weight greater than \(1/4\), and no change of the paired span modulo \(E\). The rank-three representatives \((s^4,s^6,s^{10})\) illustrate the strict case: their only permissible degree-two normal up to scale is \((s^2,-1,0)\), whose coefficient rank is two, so neither L nor Q holds. Three extra labels are necessary for this target in the stated **DC** experiment.

## 4. Redesign for a target, not for a whole space

### Theorem 3. Freely redesigned target-specific labels through two

Use the connected fully variable band of companion Theorem 1 with known incident spectrum, throughput, registered Airy square and displacement; no supplied exterior-profile or exterior-moment constraints. The conditional profiles have unit masses and common compact spatial support, with the strict detecting density, tensor and physical pullback reserves needed for the lower. Fix a known normalized nonnegative target \(\tau\) and analytic rows \(a=\tau/\eta,ad_1,ad_2\). Interpret covariance as physical shear only under selected-target positive intrinsic isotropy.

Compare two exact experiments. The **full-law** experiment retains all category fields on the open pose patch. The **DC** experiment retains the complete ordinary untagged field and the paired low-DC moment rows of its tagged categories. In each design problem the extra known masks may be chosen as any analytic color-only exclusive probabilities on the fixed compact band: they are nonnegative, sum to at most one conditional on a square HIT, and leave the same calibrated transfer, aperture, throughput and displacement for each label. Residual HIT and true pooled MISS are retained in the underlying experiment. A redesigned mask can depend on the specified target and the calibrated functions, not on the unknown conditional profiles.

For \(j=0,1,2\), the existence of a full-law design with at most \(j\) additional masks identifying the selected target is equivalent to the existence of a DC design with at most \(j\) identifying it. Consequently the freely redesigned exact target-specific minima coincide whenever the full-law minimum is in \(\{0,1,2\}\). This is not an equivalence for the **same** masks, and need not preserve every row of a fixed full-law leading space. Here the count is extra HIT labels, not photons, reads or optical components.

#### Proof roadmap

The DC-to-full direction holds for the same chart because the full category fields supply their DC rows. Zero masks gives the ordinary guard. For one fixed analytic mask, only the nonconstant Möbius case adds a row beyond its own DC experiment; a single analytic redesign already spans those four leading weights at ordinary DC. For two effective independent masks put \(A=\operatorname{span}\{1,h_1,h_2\}\) and \(K=\{p\in A:sp\in A\}\). The ordinary row space is \(A+sA\).

* If \(\dim K=0\), the six ordinary rows are already the complete leading space. If \(\dim K=2\), the intersection of \(K\) and \(sK\) gives \(p,sp,s^2p\in A\) for nonzero \(p\), so \(A=\Pi_2/P\) for a zero-free \(P\) of degree at most two; its complete leading space is \(\Pi_5/P\).
* If \(\dim K=1\), the first removable division gives \(s^3p\) for a generator \(p\). When this adds an independent weight, a two-mask DC redesign can reproduce the whole resulting space: in the independent \(1,p,sp\) case use \(p,s^2p\); in the affine-denominator case use the one-Möbius redesign and the remaining mask. When the first leading weight is dependent, the next removable division gives either \(\Pi_5/P\), with \(\deg P\le3\), or the sparse six-row space
  \[
      \mathcal W=(\Pi_4+\mathbb R R_6)/P,\qquad \deg R_6=6,\quad 1\le\deg P\le3 .
  \]
  These alternatives use the true signed Airy germs and the fixed two-mask leading-space theorem. The spaces \(\Pi_5/P\) admit two-mask whole-space redesigns by paired polynomial numerators; the sparse space is the case where target-specificity is essential.

All these spaces contain the ordinary pair \(E=\operatorname{span}\{1,s\}\). If the selected target quotient rank modulo \(E\) is at most two, assign each independent target residual its own mask. In the sparse case at rank three, a target wholly in \(\Pi_4/P\) is covered by the redesign of the larger \(\Pi_5/P\). Otherwise select representatives \(r_1/P,r_2/P,R/P\) with \(r_i\in\Pi_4\) and \(\deg R=6\). Apply Theorem 2's rank-two linear or rank-three quadratic syzygy test to these **three rows**, not to \(\mathcal W\). After multiplication by \(P\), construct the needed normal by canceling the top degrees and enforcing divisibility: for \(\deg P=1\) the remaining constraint is evaluation at one root; for \(\deg P=2\) solve the polynomial congruence, including the shared-root case; for \(\deg P=3\) use multiplication by \(s\) on \(\mathbb R[s]/(P)\). In the last case a low two-plane intersecting its inverse image gives a linear normal unless the intersection is one real eigenline. There the other low numerator is a unit modulo the quadratic factor and gives the quadratic normal by congruence and one root condition. Repeated roots are covered by polynomial divisibility, not an assumption of distinct roots. The pencil lift uses bounded analytic functions and preserves the paired span after small scaling and offset, while ensuring a positive residual probability.

### Example: fixed-chart failure and successful target redesign

On \(s\in[1/2,1]\) take the legal initial probabilities \(h_1=1/(6s)\) and \(h_2=s^2/[6(1+s)]\). Set \(P=s(1+s)\), \(R_6=s^6+(9/19)s^5\). The ordinary DC space of this chart is \(\Pi_4/P\), and its complete leading space is \((\Pi_4+\mathbb R R_6)/P\). No two redesigned DC masks can reproduce **all six** rows: if their DC span contained this space, dimension would force equality. The numerator of each mask and its product by \(s\) would then both lie in \(\Pi_4+\mathbb R R_6\), forcing each mask numerator to have degree at most three. None could supply the degree-six direction.

Nevertheless there is a legal incident target using that direction. For fixed small positive \(\epsilon,\delta\), set
\[
 a=1+\epsilon R_6/P,\qquad \eta=1/a,\qquad
 d=\left(\frac{\delta}{Pa},\,\frac{\delta s^2}{a}\right),\qquad \tau=1 .
\]
Its residual rows can be scaled to \(t=(1/P,s^2,R_6/P)\), independent modulo \(E\). The initial chart identifies it from full fields but not from its own DC transcript. The quadratic coefficient-rank-three normal \(((1-9/19)s,-s^2,1)\) gives dot product \((9/19-1)(s^5-s)/P\in\Pi_3\), so **two** redesigned DC masks suffice for this target. One analytic full-law mask can add at most two dimensions modulo \(E\), and so cannot suffice for this rank-three target. The example therefore separates a fixed chart, a whole-space redesign, and a target-specific redesign.

### Corollary 3.1. Exact redesigned counts on one connected analytic band

On the connected fully variable calibrated band of Theorem 3, keep the known normalized nonnegative target, the local positive witness and selected tensor reserves, and require the masks and all three target rows \(a,ad_1,ad_2\) analytic on a neighborhood of the **whole** band. Let \(k_{\rm full}\) and \(k_{\rm DC}\) minimize the extra analytic exclusive HIT labels over freely redesigned ideal masks, for complete category fields and the ordinary paired DC moment rows respectively. The ordinary full field may be retained on both sides or reduced to its own DC rows on the compressed side. Then
\[
 k_{\rm full}=k_{\rm DC}\in\{0,1,2,3\}.
\]
Complete fields supply the DC rows, so \(k_{\rm full}\le k_{\rm DC}\). The three known target rows, each offset and scaled into a legal small positive mask with positive residual, give \(k_{\rm DC}\le3\). For full-law minima zero, one and two, the ordinary guard, the one-mask redesign and the independently audited two-mask **target** redesign supply the matching DC upper. If the full-law minimum is three, the two inequalities already force equality. All constructions use only the usual ordinary DC rows; no higher ordinary coefficients are needed on the compressed side. This argument does not claim identical fixed charts, whole-leading-space redesign, or a new lower for general fixed higher-mask menus.

## 5. Limits of the analytic count comparison

### Known exterior, separated active blocks, and a piecewise target

If the full true **post-shear, pre-phase exterior profiles** are supplied but both masks and target rows still extend analytically across the connected enclosing band, the global optimal-count conclusion survives under a qualifying local positive active reserve. A failed global analytic span is detectable by a localized compact positive-source perturbation on an active interval; a local span identity there would extend globally. The local lower does not require a bright inactive gap. Exact knowledge of only finitely many exterior moments does not justify subtracting an exterior optical field or performing gap peeling.

If the target rows are analytic **only block by block**, the experiment can change. With the full ordinary field and the complete known exterior on both sides, the usual **global** extra-mask DC transcript has the reachable space
\[
 E_{\rm blk}+\operatorname{span}\{h_i,sh_i\}\big|_U,\qquad
 E_{\rm blk}=\bigoplus_b\operatorname{span}\{1,s\}\big|_{J_b}.
\]
The full ordinary field permits exact exterior subtraction and block peeling; the global tagged DC rows add only their global weights restricted to \(U\). Under the common phase-aligned positive reserve on the active witnesses, a failed row gives a genuine positive compressed-law counterpair. The detecting scalar is orthogonal to \(1,s\) on each block and to every supplied tag row; its twice-integrated compact primitive on each block gives an ordinary weak Airy null there. A phase-aligned dipole or quadrupole retains those low rows and the complete exterior while changing the selected covariance. This is not a lower for block-resolved tagged DC rows or complete extra category fields.

**Exact counterexample.** On \(s\in[1/2,1]\), take variable blocks \([1/2,5/8]\) and \([7/8,1]\), with complete profiles known in the exterior, and positive continuous incident density. Choose smooth nonnegative \(\chi_1,\chi_2\) equal to \(1,0\) near the first block and \(0,1\) near the second, with the transition in the known gap. For an incident target set
\[
 a=1+\epsilon\chi_1s^2,\qquad
 ad_1=\epsilon\chi_1s^3,\qquad ad_2=\epsilon\chi_2s^2,\qquad
 \eta=1/a,\quad d=(ad)/a
\]
with fixed small positive \(\epsilon\). Nonnegativity gives \(a\ge1\), hence \(0<\eta\le1\) throughout the enclosing band. These rows are not globally analytic. Zero extra full masks fails because \(a\) is nonaffine on the first block, with a physical local witness. One legal globally analytic mask \(h=s^2/4\), observed as a complete category field, supplies blockwise \(\Pi_3\) via peeling of each actual field, so the optimal full count is one. In contrast, for **any finite number of globally analytic masks** with only global DC rows, the representation of \(a\) would have to be one analytic function modulo blockwise affines. Its second derivative would equal \(2\epsilon\) on the first block and zero on the second, contradicting analytic identity. Thus no such finite global-DC menu identifies this target. If masks may instead be smooth globally and only blockwise analytic, two masks proportional to \(\chi_1s^2,\chi_2s^2\) suffice at global DC and the three independent target residuals rule out one. This is a different mask class.

The \(1\) full versus no finite globally analytic DC separation here relies on the complete known exterior, the **global** rather than block-resolved DC record, and the deliberately blockwise-only target. It does not contradict the connected globally analytic equality, and says nothing about infinite categories, practical hardware, finite-dose stability, or any particular survey.

### A smooth one-mask full law can exceed the common DC span

This is a separate fixed-mask example on one entirely variable connected band, with no supplied gap, \(\eta=1\) and \(d=0\). Fix an interior point \(s_0\), let \(b(s)=\exp[-1/(s-s_0)^2]\) away from \(s_0\) and zero there, and use one legal smooth probability \(h=h_*+c b\), \(0<h<1\), \(c>0\). Its ordinary Wronskian \(3(h'')^2-2h'h'''\) is strictly positive away from one isolated infinite-order zero at \(s_0\). The normalized target
\[
 \tau(s)=\frac{1+\varepsilon b(s)\mathbf1_{\{s<s_0\}}}{1+\varepsilon\int_{s<s_0}b\,d\nu},\qquad\varepsilon>0,
\]
is smooth and nonanalytic. It is not in \(\operatorname{span}\{1,s,h,sh\}\): on the regular right side it is constant, which fixes the four independent coefficients there, and the same constant would fail on the left.

Yet the complete ordinary and single-tag fields determine its selected covariance. For any equal-law pair, remove the known constant mask contribution algebraically to get equal \(b\)-weighted optical fields. The flat magnitude of \(b\) makes the spectral primitive increment at \(s_0\) smaller than every power, even for conditionals that are merely measurable in \(s\). On each signed physical ray the true transmitted field gives zero moving-cutoff integral. The known Airy branch boundary values then glue the zero-jump ratio across the slit, and the flat inner approach makes the holomorphic ratio vanish. The two signs separate the left moment germ. Its first and raw second DC rows identify the left \(b\)-weighted source contribution; the ordinary field supplies the constant-weight contribution. This is not a negative physical port, a smooth classification at all singularities, or a claim of distinct full-law shears for this **identified** target.

For one smooth mask, the generic span conclusion does extend under the scoped local-to-global conditions: isolated Wronskian zeros with analytic target rows, or finite-order isolated zeros with smooth target rows, given a physical detecting reserve. The example above has a smooth nonanalytic target and an **infinite-order** isolated zero; it neither contradicts those qualifications nor gives a classification of all smooth masks.

## 6. Discussion and evidence limits

A fixed known spectral chart is part of the observation, not a choice that can be changed during decoding. Its complete fields may supply target weights that the usual DC transcript of that same chart lacks. The equality of optimal exact counts on a connected analytic band instead allows different legal masks for the same chosen target, not necessarily all the weights of the original chart. The rational certificate shows when one can stop the exact signed-jet calculation; it is not a claim that a finite pose record yields those derivatives. Under a different evidence contract, supplying full exterior profiles and allowing a blockwise-only target gives a genuine separation even between freely designed full and global-DC records. Keeping these three comparisons separate is essential.

The model assumes independently specified throughput, cutoff assignment, relative registration, mask probabilities, and a common calibrated native square, with normalization per true incident photon. It says neither that any specified real optical instrument satisfies those premises nor that a design meeting them gives an advantage at a finite photon count. The counterpairs compare exact laws under fixed calibration. Physical shear additionally requires the selected intrinsic isotropy prior; an identified target covariance does not certify a true shear absent that model. No independent real-system calibration is part of this candidate.

## Appendix A. Analytic leading space and rational certificate: author verification pending

Reconstruct the real half-ray germ and the initial determinant’s distinct-branch argument; check evaluation at nonsingular terminal nodes and the common algebraic \(z\)-factor versus the physical \(G^D\) edge order. Check the compact positive dipole/quadrupole witnesses using actual probabilities including true MISS. For the rational case check both parity Hankel blocks, the leading derivative cofactor and the distributional \(L^1_{\mathrm{loc}}\) a.e. target criterion. For Proposition 1.2 verify the polynomial coordinate and inverse-pole bounds, minimum-valuation minor normalization, and that the finite output space has exactly \(2n\) independent rows. The signed raw jet order is a sufficient symbolic extraction specification, not a measurement count.

## Appendix B. DC transcripts, redesign, and boundary examples: author verification pending

Reconstruct the physical DC-transcript counterpair and the positive-bridge assumptions before using the pencil minima. Verify linear/quadratic normal ranks and the positive exclusive probability normalization. In the sparse two-mask redesign proof check denominators of degrees one through three, including repeated roots and the two actual directions of the claim: selected targets transfer, whole-space containment can fail. Verify the active-gap comparison uses the same entire exterior on both sides, with no block-resolved extra DC input. The smooth flat example uses magnitude flatness of the known mask, not differentiability of the unknown conditionals; reconstruct both signed slit branches and the known color-mass correction. These are human proof reconstruction and review tasks, not newly executed verification.

## Held references

1. E. Semboloni et al., “On the shear estimation bias induced by the spatial variation of colour across galaxy profiles,” *MNRAS* **432**, 2385–2401 (2013), Eqs. 11, 16, 25. [doi:10.1093/mnras/stt602](https://doi.org/10.1093/mnras/stt602).
2. R. Nakajima and G. Bernstein, “Shear Recovery Accuracy in Weak-Lensing Analysis with the Elliptical Gauss-Laguerre Method,” *Astronomical Journal* **133**, 1763–1779 (2007), §§5.2.2–5.2.3. [doi:10.1086/511957](https://doi.org/10.1086/511957).
3. N. Nussbaum-Hoffer and T. Michaeli, “[Multispectral Reconstruction From Reference Objects in the Scene](https://openaccess.thecvf.com/content_ICCVW_2019/papers/PBDL/Hoffer_Multispectral_Reconstruction_From_Reference_Objects_in_the_Scene_ICCVW_2019_paper.pdf#page=2),” *ICCV Workshops* (2019), §2, Lemma 2.1 and Eqs. 1, 7.
4. C. Chen, H. Gu and S. Liu, “Ultra-simplified diffraction-based computational spectrometer,” *Light: Science & Applications* **13**, article 9 (2024), Eqs. 1–2, 5–7. [doi:10.1038/s41377-023-01355-4](https://doi.org/10.1038/s41377-023-01355-4).

**Author status.** The main claims and selected exact examples are based on independently reviewed analytic notes. Detailed proof completion and original human submission prose are unrecorded. No priority conclusion, device or actual-dose claim, or validated external transfer follows.
