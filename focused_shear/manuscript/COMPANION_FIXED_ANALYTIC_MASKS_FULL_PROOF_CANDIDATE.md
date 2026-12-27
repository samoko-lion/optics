**New recovery-stage standalone author proof, independently statically audited; not an original historical byte stream.** Fixed known connected analytic chart and analytic target rows; no redesigned minimum or finite noise claim.

# Fixed finite known analytic spectral masks: exact Airy full-law classification

This is a self-contained companion proof for the exact ideal optical experiment. It makes no claim about photon sample size, noise stability, readout hardware, or a minimum over redesigned mask families.

## 1. Experiment and theorem

Use the reciprocal-cutoff coordinate \(s\in J=[s_-,s_+]\subset(0,\infty)\), with \(s_-<s_+\). The known incident spectral density \(q(s)\) is normalized to integrate to one, and \(q,\eta\) are positive continuous on J, where \(0<\eta(s)\le1\) is the known scalar throughput. Put \(w=q\eta\). The known chromatic displacement \(d(s)\in\mathbb R^2\) is bounded continuous. Before displacement and blur, the conditional post-shear sky position \(X\) has unit conditional mass and uniformly compact support. Put \(Y=X+d(s)\). We allow independently variable conditional spatial densities. Use the Fourier convention \(\widehat f(k)=\int e^{-ik\cdot x} f(x)\,dx\).

At cutoff \(1/s\) the normalized circular Airy intensity \(P_s\) has radial optical transfer
\[
 H_s(k)=
 \begin{cases}
  H(s|k|),&s|k|\le1,\\
  0,&s|k|>1,
 \end{cases}
 \quad
 H(x)=1-C\int_0^x(1-v^2)^{1/2}\,dv,\quad C=4/\pi .
\]
Let \(Q\) be the known centered square footprint translated to pose x. A true incident photon yields exactly one category: \(j\)-label HIT for \(1\le j\le m\), residual HIT, or true pooled MISS. The known real analytic probabilities \(h_j\) on a neighborhood of J satisfy \(h_j\ge0\), \(\sum_{j=1}^m h_j\le1\). Conditional on s and a hit they label independently of the unknown position and blur, with the same optical transfer, efficiency, aperture and registered geometry in all labels. Write \(h_0=1\) for the **total** HIT weight (not the residual probability). If \(\tilde\mu_s\) is the conditional law of Y, define the raw mean for a spectral weight g by
\[
 J_g(x)=\int_J w(s)g(s)\,(\mathbf1_Q*P_s*\tilde\mu_s)(x)\,ds .
\]
The category vector is \((J_{h_1},\ldots,J_{h_m},\,J_1-\sum_jJ_{h_j},\,1-J_1)\). Only exact mean functions on a nonempty real open 2D pose patch are used; no renormalization by captured or label-specific counts occurs. A basis of \(\operatorname{span}_{\mathbb R}(1,h_1,\ldots,h_m)\) containing 1 determines the same exact categorical law by known linear combinations. After such a reduction write this basis as \(1,h_1,\ldots,h_{n-1}\). The basis is used algebraically; its signed linear combinations are not new physical probabilities.

For a specified nonnegative true target weighting \(\tau\), assume \(\int_J q\tau=1\) and put \(a=\tau/\eta\). Require the three functions \(a,ad_1,ad_2\) to be real analytic on a neighborhood of the connected interval J. There is no assumption that the conditional source profiles, \(q,\eta\) separately, or d separately are analytic in s. The target moments are for \(X\) under normalized spectral weight \(q\tau\), not for the throughput/capture-selected spatial intensity.

Define
\[
 V_z(s)=\int_0^s\sqrt{1-zv^2}\,dv,\qquad D=2n,
\]
using the analytic branch of the square root near \(z=0\). Start from the list of D functions
\[
 F_z=(1,V_z,h_1,h_1V_z,\ldots,h_{n-1},h_{n-1}V_z).
\tag{1}
\]
While the leading functions at \(z=0\) are linearly dependent, choose a real constant linear dependence, replace one nonconstant slot by this combination with nonzero coefficient on the chosen slot, and divide that slot by z. Keep the constant row fixed. The division is removable in the analytic germ. The process terminates with a list \(B_i(s,z)\), whose \(D\) leading functions \(u_i(s)=B_i(s,0)\) are linearly independent. Define
\[
 {\cal W}=\operatorname{span}_{\mathbb R}\{u_i:0\le i<D\}.
\tag{2}
\]
The leading span is independent of the choices in elimination.

**Theorem.** The selected true central covariance is determined by the exact categorical law if
\[
 a,\ ad_1,\ ad_2\in{\cal W}.
\tag{3}
\]
For the converse use the broad variable-profile prior and a strict interior reserve: there is a permitted baseline, an open interior spectral subinterval and a common point \(x_0\) such that baseline conditional densities are uniformly bounded below on a small disk around \(x_0-d(s)\) throughout that subinterval. This disk is strictly inside the allowed support; the baseline also has strict slack for the target tensor and for the intrinsic pullbacks used to define the model. Then failure of (3) yields two nonnegative, normalized compact sources with identical **complete** categorical laws and different selected central covariances. If the selected aggregate is required to have isotropic intrinsic covariance with unknown positive scale, these worlds can be realized as two distinct true determinant-one SPD shears with locally admissible intrinsic profiles. No converse is asserted for a narrowed morphology prior without these actual positive perturbations.

## 2. Termination and uniqueness of the leading span

All functions in (1) are jointly analytic near \(z=0\) on the compact spectral interval. Choose two disjoint groups of n distinct interior points \(s_i\) in J, each having a nonsingular evaluation matrix for \(1,h_1,\ldots,h_{n-1}\). To see existence, choose any two disjoint open subintervals. On each, the real evaluation row vectors must span \(\mathbb R^n\); if not, a nonzero constant linear combination would vanish on that open subinterval and hence on J by analytic identity. An independent set of n rows can thus be chosen in each.

Evaluate (1) at these D points. In the determinant every row assigned to a \(V_z\)-column contributes its factor \(V_z(s_i)\). Expansion according to which n points are used in those columns gives a finite real linear combination of products
\[
 \prod_{i\in S} V_z(s_i),\qquad |S|=n.
\]
The coefficient for one of the two chosen groups, up to sign, is the product of the two nonsingular mask determinants, hence nonzero.

Here is why all these subset products are independent as real analytic germs of z near zero. It is enough to prove independence for **all** squarefree subsets of any fixed finite set of distinct positive \(s_i\). Sort their first positive branch locations \(z_i=s_i^{-2}\). At the earliest branch, group a putative zero identity as
\[
 A(z)+V_z(s_i)B(z)=0 ,
\]
where A and B are real linear combinations of products of the later-branch factors and hence analytic across \(z_i\). On the real interval approaching \(z_i\) from below,
\[
 V_z(s_i)=\frac{\pi}{4\sqrt z}-(1-z/z_i)^{3/2} C_i(z),\qquad C_i(z_i)>0 ,
\tag{4}
\]
with \(C_i\) analytic near \(z_i\). Indeed scale the integral to \(z^{-1/2}\int_0^{s_i\sqrt z}\sqrt{1-u^2}\,du\). The missing terminal integral is \((1-s_i\sqrt z)^{3/2}\) times an analytic positive factor by expanding \(\sqrt{1-u^2}=\sqrt{1-u}\sqrt{1+u}\) near 1; \(1-s_i\sqrt z=(1-z/z_i)/(1+s_i\sqrt z)\). If B were not identically zero, its leading factor at \(z_i\) would have finite integer order; its product with the nonzero fractional term of (4) would still have half-integer order and could not agree with the remaining real analytic terms. Thus B vanishes identically near \(z_i\), then A does as well, and both vanish as zero-neighborhood germs by real analytic identity. Repeat this argument on each of the two resulting subfamilies, now containing no copy of that earliest factor. Induction leaves all original scalar coefficients zero. This proof uses continuation only up to the next branch of factors still present in the relation.

The evaluation determinant is therefore a nonzero analytic germ and has finite vanishing order at \(z=0\). Each elimination step is an invertible constant row replacement followed by division of that row by z. It lowers the determinant's vanishing order by exactly one and keeps every row analytic: the removed zeroth coefficient vanishes identically in s. Eventually the leading functions are independent, since a nonzero determinant at zero suffices. The stopping number need not be the order of an arbitrarily chosen evaluation determinant if the rows become independent earlier. No uniform step bound is needed here.

For uniqueness, any two terminal lists are related away from zero by an invertible matrix with meromorphic scalar entries in z (products of constant transformations and powers of z). Evaluate at D points where the first list is nonsingular at zero; invert its analytic evaluation matrix to conclude that the transition matrix is analytic at zero. Reversing the roles gives its inverse analytic at zero as well. Its value at zero is therefore invertible, proving equality of the two leading spans.

## 3. Sufficiency: exact spectral moments from the signed rays

Each \(J_g\) is integrable in the pose variable and its Fourier transform is compactly supported in \(|k|\le 1/s_-\); the spectral measure is finite and all spatial components are normalized before square integration. The Fourier inversion integral therefore gives a real analytic mean on all real poses. Equality on the given open patch determines it everywhere. Its Fourier transform is
\[
 \widehat{J_g}(k)=\widehat{\mathbf1_Q}(k)\int_J wg H_s(k)\,\widehat{\tilde\mu_s}(k)\,ds .
\]
Divide the known square transform **only near DC**, where it is nonzero, with its area handled by the same raw law normalization. Fix a real unit e and use signed frequency \(t\) along e. Write
\(\Phi(t,s)=\mathbb E(e^{-it e^\top Y}\mid s)\); compact shifted support makes this entire in t with a uniform compact-disk bound. For small nonzero t the un-apertured field on that ray is
\[
 \int_J wg\,\big(1-C|t|V_{t^2}(s)\big)\Phi(t,s)\,ds .
\]
The positive and negative real half-rays therefore determine, as analytic germs near zero,
\[
 F_g^+(t)=\int_J wg(1-CtV_{t^2})\Phi\,ds,\qquad
 F_g^-(t)=\int_J wg(1+CtV_{t^2})\Phi\,ds .
\]
Their half-sum and divided difference give the actual known germs
\[
 E_g=(F_g^++F_g^-)/2=\int_J wg\Phi\,ds,\qquad
 U_g=(F_g^--F_g^+)/(2Ct)=\int_J wgV_{t^2}\Phi\,ds .
\tag{5}
\]
The division at zero is removable. Thus the input list (1) corresponds to the exact known ray measurements for the ordinary and labeled optical fields; the terminal row operations can be performed on these germs, with \(z=t^2\).

If \(B_i(s,z)=u_i(s)+z v_i(s)+O(z^2)\), the terminal observed germ is
\(\int_J w B_i(s,t^2)\Phi(t,s)\,ds\). Its first derivative at zero is \(-i\) times the shifted directional first moment weighted by \(u_i\). Its second derivative is minus the shifted directional raw second moment with that weight, **plus** \(2\int_J wv_i\). This correction is known because every conditional mass is one. Axes and a diagonal suffice for the vector and tensor components. These are Fourier coefficients of exact means, not integrals of unbounded spatial moments of the blurred Airy image.

Let \(\widetilde m_s,\widetilde N_s\) be the conditional shifted mean and raw second tensor of Y and set \(\langle u\rangle=\int_J w u\,ds\). If (3) holds, the below operations use only the recovered weighted shifted rows and known calibration:
\[
 \begin{aligned}
 m_\tau&=\langle a\widetilde m\rangle-\langle ad\rangle,\\
 S_\tau&=\langle a\widetilde N\rangle
 -\langle\widetilde m(ad)^\top+(ad)\widetilde m^\top\rangle
 +\langle a dd^\top\rangle,\\
 \Sigma_\tau&=S_\tau-m_\tau m_\tau^\top .
 \end{aligned}
\tag{6}
\]
The final centering is global and at the selected true normalization. This proves sufficiency.

## 4. A polynomial-in-frequency common differential null

For this section \(z=|k|^2\) and \(G=1-zs^2\). On transmission \(G>0\), \(V_z'=\sqrt G\), and its derivative ratios satisfy
\[
 R_j=\frac{V_z^{(j)}}{V_z'},\quad R_1=1,\quad
 R_{j+1}=\partial_s R_j-\frac{zs}{G}R_j .
\]
\(R_j\) has denominator dividing \(G^{j-1}\). For \(1\le i\le n-1\) define
\[
 T_{ij}=\sum_{\ell=1}^j {j\choose\ell} h_i^{(j-\ell)}R_\ell .
\]
It has the same denominator bound, and
\((h_iV_z)^{(j)}=h_i^{(j)}V_z+V_z'T_{ij}\).

Form a \((D-1)\times D\) array, derivative columns \(j=1,\ldots,D\), with the row \(R_j\) of the ordinary V mode and the pairs \(h_i^{(j)},T_{ij}\) for all nonconstant basis weights. The signed column cofactors produce coefficients of an operator with derivative orders 1 through D. Multiply all coefficients by
\[
 G^L,\qquad L=n(D-1)+D.
\tag{7}
\]
There are n rows with denominators each dividing \(G^{D-1}\), so after clearing, all coefficients are polynomial in z with analytic s coefficients and each retains a factor \(G^D\). The raw derivative rows of (1) except the constant are produced from the array by multiplying the n V-type rows by \(V_z'\) and adding \(V_z\) times the appropriate ordinary derivative row to each nonconstant product row. Thus the operator annihilates \(h_i\) and \(h_iV_z\) on the transmitting side, including the constant and its V mode. It annihilates \(h_iH_s=h_i(1-C\sqrt z\,V_z)\) there at fixed real z.

Let p be the number of divisions in Section 2. With the unchanged constant row removed, the matrix taking actual derivative rows to terminal derivative rows has determinant a nonzero constant times \(z^{-p}\): each operation changes the respective row determinant by a nonzero constant and one factor \(z^{-1}\). Its scalar coefficients depend only on z, not on s. Near zero, (7)'s cleared cofactor is the actual derivative cofactor times \(G^L(V_z')^{-n}\); that factor is analytic with value one at zero. Hence all polynomial coefficients of the cleared operator are divisible by \(z^p\), identically in s. Divide this common polynomial factor and call the result \(M_z\). It is still polynomial in z, and \(M_0\) is a fixed nonzero constant multiple of the cofactor of the terminal leading derivative rows. No division by z is being applied to a measured optical zero; this is an exact cancellation in the operator polynomial.

The top derivative coefficient of \(M_0\) is, up to sign/constant, the Wronskian of the D analytic independent functions in (2), including the row 1. It is not identically zero. For completeness, at an interior point choose invertible constant combinations of the independent Taylor germs with distinct leading orders; the leading derivative determinant is the product of nonzero leading coefficients times the Vandermonde of these distinct orders (using falling factorial monic polynomials for derivative columns), times the corresponding nonnegative power of the local coordinate. On any regular open subinterval the order-D linear ODE \(M_0u=0\) therefore has exactly \({\cal W}\) restricted to that interval as its solution space by ordinary ODE initial-value uniqueness. An analytic u on J for which \(M_0u=0\) identically must lie in \({\cal W}\) globally: the fixed coefficients of its representation on a regular interval extend by real analytic identity, even across Wronskian zeros.

**Distributional cutoff.** At every positive z any transmitting edge has the form \(s_*=z^{-1/2}\) and
\(h_iH_s=(s_*-s)^{3/2}\) times a smooth factor below it, extended by zero above it. Dividing by the fixed positive \(z^p\) does not diminish the \(G^D\) vanishing of each operator coefficient at that edge. To test a term of order j≤D, transpose it against a compact smooth test and integrate by parts on the transmitting interval truncated at \(s_*-\varepsilon\). A boundary product with r derivatives on the Airy factor and \(j-1-r\) on the coefficient times the test has magnitude
\(O(\varepsilon^{\,D+5/2-j})\), which tends to zero. After transfer the product of coefficient and classical j-th derivative is \(O((s_*-s)^{D+3/2-j})\), hence integrable. Thus the stated pointwise cancellation below the edge extends as \(M_z(h_iH_s)=0\) in distributions, with no unaccounted edge atom. If the edge lies outside the support of the tested function there is nothing to transfer there. At z=0 the polynomial limit gives the same annihilation for \(H_s=1\) (the original leading mask rows belong to the terminal span, or just take the regular small-z limit). No spatial intensity derivative at a measured optical edge is required.

## 5. Positive physical null pairs when the guard fails

Let u be a failed analytic row in (3). Then \(M_0u\) is not the zero analytic function. In the baseline reserve subinterval select a small regular spectral interval where it is nonzero at a point, and real \(b\in C_c^\infty\) there so that \(\int b M_0u\,ds\ne0\). This is possible even if the chosen reserve does not contain a particular previously selected regular point: a nonzero analytic function and the nonzero leading Wronskian cannot vanish throughout an open subinterval. Write the formal real transpose in s as
\[
 M_z^{\rm t}b=\sum_{\ell=0}^K c_\ell(s) z^\ell .
\]
The \(c_\ell\) are smooth and compactly supported in the same reserve, since the operator is polynomial in z. Let \(\chi\) be an even smooth compact unit bump of sufficiently small support, centered at zero. Choose a real spatial dipole \(P_x=\partial_e\) or quadrupole \(P_x=\partial_1^2-\partial_2^2\), and perturb the true conditional spatial density by
\[
 \psi_s(x)=\frac1{w(s)}
      \sum_{\ell=0}^K c_\ell(s)(-\Delta_x)^\ell
          P_x\chi\big(x-(x_0-d(s))\big).
\tag{8}
\]
The bump lies in the fixed strict local reserve. The function (8) is uniformly bounded and compactly supported and has zero signed mass separately at every s. No source analyticity in s is required, so the explicit real phase-dependent translation in (8) is admissible. The known physical displacement with Fourier factor \(e^{-ik\cdot d(s)}\) aligns each perturbation to the common \(e^{-ik\cdot x_0}\). Since \(w^{-1}\) cancels the true optical weight w, the full Fourier increment for \(g=h_i\) is, up to this common phase and the fixed spatial Fourier multiplier, proportional to
\[
 \int_J g H_s (M_{|k|^2}^{\rm t}b)\,ds
       =\int_J M_{|k|^2}(gH_s)b\,ds=0.
\]
The same holds for the ordinary weight and therefore for all original category fields, even before any aperture truncation. True pooled MISS follows from equality of ordinary total HIT. Exterior to the local spectral test the conditional profiles are unchanged. This is equality at every pose of the actual recorded law, not just a numerical collision or equality of DC jets.

Only \(c_0=M_0^{\rm t}b\) affects conditional moments of order at most two in (8); all higher Laplacian terms have derivative order at least three. Its pairing against a target weight u is \(\int u c_0=\int b M_0u\). If a fails (3), use the quadrupole: each conditional signed centroid is zero, and the resulting selected covariance difference is a nonzero multiple of \(\operatorname{diag}(1,-1)\int a c_0\), with unchanged trace. If a passes but a coordinate of ad fails, choose b so \(v=\int ad\,c_0\ne0\). Since \(\int a c_0=0\), the dipole in a unit direction \(e\perp v\) changes no aggregate pre-phase target centroid. Its raw second change is proportional to \(ev^\top+ve^\top\): the dipole moment of a bump centered at \(x_0-d(s)\) is minus the symmetrized direction times that center, and the \(x_0\) terms cancel by \(\int a c_0=0\). The true central contrast is therefore also nonzero and trace-free. These statements use the selected pre-phase target weighting; simply centering each blurred band would not give this computation.

Take the two worlds as the baseline plus and minus a fixed sufficiently small real multiple of (8). The reserve ensures actual nonnegative unit densities, exact common incident spectrum, compact support and a positive tensor bracket. The resulting distinct same-trace covariance tensors are not proportional. For a determinant-one SPD shear the map \(S=\Sigma_\tau^{1/2}/(\det\Sigma_\tau)^{1/4}\) differs for them, and applying each world's own \(S^{-1}\) to the post-shear pre-phase densities gives a positive intrinsically isotropic target covariance \(\sqrt{\det\Sigma_\tau}\,I\). The prescribed strict support/pullback slack makes both physical worlds admissible. An identical independently sampled point-reference law, if supplied, does not distinguish this pair. This concludes necessity and the theorem.

**Boundary.** All arguments are for the known category calibration, connected band and independently variable conditional profile prior with analytic target rows as stipulated. The exact signed-germ operations do not give a numerical differentiation rate or a claim about arbitrary rough target functions, unknown efficiencies, finite pose menus, or actual optical instruments. No optical or software runs.
