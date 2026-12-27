# One locally smooth spectral tag still has an exact Airy alias for \(d=(s^2,s^4)\)

**Reviewed scope:** Known unit-gain fixed broad connected spectral class, d=(s²,s⁴), any one h that is C8 on some interior interval admitting local positive source perturbation has actual exact full tagged/untagged law ambiguity of true shear. Two independent smooth probability rows suffice in three HIT categories incl residual plus MISS; no two-tag necessity for arbitrary measurable h, no stability or physical implementation.

New analytic donor subsequently independently reviewed. In the unit-gain connected known-spectrum continuum model, let \(s=1/\kappa\) and \(d(\kappa)=(s^2,s^4)\), or fixed nonzero rescalings of its two coordinates. If the Bernoulli probability \(h(\kappa)\) is \(C^8\) on any nonempty interior interval (agreement a.e. is enough), the broad compact conditional source class with a strict local support/positivity/tensor reserve admits **distinct actual shears but identical full untagged and tagged fields**. This uses a common cutoff adjoint annihilator and is stronger than the low-DC-jet obstruction. In this locally smooth one-tag class, two smooth binary-categorical rows are sufficient by the previously proved reachability construction; the lower concerns one row, not arbitrary rough calibrated probabilities. No finite-dose or real optical-device claim.

## 1. Common cutoff differential operator

Use x for \(\kappa\) and \(w=r^2\ge0\). The clear Airy OTF \(H_x(r)\) is zero below x=r and satisfies
\[
 D_w H''+(2x^2-3w)H'=0,\qquad D_w=x(x^2-w)
\]
off the threshold, with H and its first derivative continuous there (and H=1 if r=0). For an arbitrary local solution u of this equation away from the threshold, let \(R_1=1\), \(R_{j+1}=\partial_x R_j+R_2R_j\), where \(R_2=-(2x^2-3w)/D_w\). Then \(u^{(j)}=R_j u'\) for j≥1, with denominator of \(R_j\) dividing \(D_w^{j-1}\). In particular
\[
 (hu)^{(k)}=h^{(k)}u+S_k u',\qquad
 S_k=\sum_{j=1}^k\binom{k}{j}h^{(k-j)}R_j .
\]
Build a 3×4 matrix with the kth column \((R_k,h^{(k)},S_k)^\top\), \(k=1,\ldots,4\). Take its signed column cofactors \(v_k=(-1)^{k+1}\det(\text{matrix with column }k\text{ removed})\). The cofactor vector is in the right kernel even if rank drops. Thus \(\sum v_k\partial_x^k\) kills every u and hu away from the threshold. Multiply each \(v_k\) by \(D_w^{10}\), yielding
\[
 {\cal M}_w=\sum_{k=1}^4 a_k(x,w)\partial_x^k .
\]
The coefficients are polynomials in w with smooth-enough x coefficients on the chosen interior interval: six factors of \(D_w\) suffice to clear all three-row determinants, and four extra factors ensure every \(a_k\) vanishes to order at least four at x=r for r>0. No division by h is used.

Hence \({\cal M}_w H_x(r)={\cal M}_w[h(x)H_x(r)]=0\) **distributionally**, also across x=r. To verify the boundary, \(H_x(r)=(x-r)^{3/2}\) times a smooth bounded factor on the positive side (r>0), and h is \(C^8\). When transferring the kth derivative over a cutoff at x=r+ε, a boundary term with j derivatives of H (or hH) has order at least \(\epsilon^{3/2-j}\epsilon^{4-(k-1-j)}=\epsilon^{13/2-k}\to0\) for k≤4. The remaining weighted derivative is locally integrable. Below the threshold it is zero. At r=0 the coefficient formulas are nonsingular on positive cutoff intervals and the ordinary solution argument applies.

At w=0 a basis of the Airy equation is \(1,s\). If the Wronskian of \(1,s,h,sh\) is nonzero at an interior point, choose a subinterval where it stays nonzero. The leading coefficient \(a_4(x,0)\ne0\): the first three columns of the matrix in §1 equal the derivative rows of \(s,h,sh\), after multiplying the first and third rows by \(s'\ne0\) and adding s times the h-row to the third. Thus the local kernel of \({\cal M}_0\) is exactly the linear span of \(1,s,h,sh\). Both \(s^2\) and \(s^4\) cannot lie in that span on any interval. Otherwise \(s^2-a-bs=(c+es)h\), \(s^4-f-gs=(u+vs)h\); multiplying to eliminate h equates a polynomial of degree ≤3 to one of degree 4 or 5 unless \(e=c=0\), which is impossible in the first identity. In this nondegenerate case \({\cal M}_0 d\) is therefore nonzero somewhere on the selected interval.

## 2. Degenerate Wronskian: constant or Möbius h

On a \(C^8\) interval where no nondegenerate point occurs, write derivatives in the monotone s coordinate. The Wronskian, up to the nonzero coordinate factor, is
\[
 W(1,s,h,sh)=3(h'')^2-2h'h'''.
\]
If h is constant there, the existing untagged local Airy alias is already a joint alias. Otherwise \(h'\ne0\) on a smaller interval. Vanishing of the displayed expression gives \((|h'|^{-1/2})''=0\) there. Integrating \(h'=\pm(\text{affine})^{-2}\) gives a locally Möbius function \(h=(\alpha+\beta s)/(\gamma+\delta s)\), including the nonconstant affine case. Its denominator \(g=\gamma+\delta s\) is nonzero on the smaller interval.

Construct the cofactor operator of §1 for the auxiliary tag \(h_0=s\), and call it \({\cal M}^{s}_w\) before the next normalization. At w=0 its cofactors vanish identically because \(R_k=s^{(k)}/s'\) is proportional to the h-row. Divide its polynomial coefficients by w to obtain a polynomial operator \(\widetilde{\cal M}_w\); at r>0 this retains the threshold vanishing and joint annihilation of H and sH. The apparent degeneration at w=0 is removable **with a genuine fourth-order limit**. To see it, for sufficiently small positive w use the Airy solution
\[
 U(x,w)=\frac{1-H_x(\sqrt w)}{(4/\pi)\sqrt w}
       =s-\frac{w}{6}s^3+O(w^2)
\]
with all indicated x derivatives convergent locally. It has \(U'\ne0\) near w=0. Multiply the first and third cofactor rows by \(U'\), and add U times the h-row to the third; the resulting rows are the derivatives of \(U,s,sU\). Subtract the s-row from the U-row and divide it by w. Their limits are the derivatives of \(-s^3/6,s,s^2\). The first three derivative columns have nonzero determinant, since \(1,s,s^2,s^3\) have nonzero Wronskian at every positive cutoff. Thus \(\widetilde{\cal M}_0\) has true order four and kernel precisely \(\mathrm{span}\{1,s,s^2,s^3\}\); its annihilation of these functions also follows by passing to the limit in \(1,s,sU,(U-s)/w\). At r=0 this kills H=1 and sH=s.

For the actual Möbius tag, use the kernel constructed from \(\widetilde{\cal M}_w^*\) and multiply it by g. Its untagged and tagged integrals vanish because \(gH\) and \(g h H\) are fixed linear combinations of H and sH. At w=0, g lies in the kernel, whereas \(g s^4=\gamma s^4+\delta s^5\) does not; thus the target covariance moment is nonzero in at least its second phase coordinate.

## 3. Positive compact optical alternatives and complete tagged law

In the nondegenerate case choose a smooth real cutoff bump b supported in a small interval where a fixed component of \({\cal M}_0d\) has a strict sign. Expand \({\cal M}_w^* b=\sum_{j=0}^J w^j A_j(x)\). In the nonconstant Möbius case use \(g\,\widetilde{\cal M}_w^* b=\sum_j w^j A_j(x)\), now choosing b where a fixed component of \(\widetilde{\cal M}_0(gd)\) has a strict sign. The adjoint is solely in x before any spatial substitution. These are bounded compactly supported coefficient functions: \(C^8\) suffices after at most four coefficient derivatives on top of the initial four h derivatives. Both cases give
\[
 \int H_x(r)\sum_j r^{2j}A_j(x)\,dx=0,\qquad
 \int h(x) H_x(r)\sum_j r^{2j}A_j(x)\,dx=0
\]
for every r≥0, and \(\int A_0=0\), \(m_*:=\int d(x) A_0(x)\,dx\ne0\). The constant h case uses the audited zeroth-tag operator with the same local bump choice, since d is not reciprocal-affine on any interval.

Take a centered even compact smooth unit bump χ and one spatial vector u. For x in the cutoff interval supporting b, set \(s_x=x_0-d(x)\) and perturb the conditional pre-phase source density by
\[
 \delta f_x(z)=\frac{1}{q(x)}\sum_{j=0}^J A_j(x)(-\Delta)^j\partial_u\chi(z-s_x).
\]
Extend by zero elsewhere. The known incident density q is bounded below on the compact support of b. Choose the interval small and \(x_0=d(x_*)\) so every fixed shifted bump lies in a strict positive disk of a common baseline. This finite derivative perturbation is uniformly bounded and supported strictly inside that disk, so a sufficiently small scalar addition gives nonnegative normalized compact conditional profiles. Every band flux is exactly retained. The physical shift aligns their Fourier phases; their common factor \(i(k\cdot u)\widehat\chi(k)\) times the two annihilation identities therefore gives exact equality of both the untagged and h-tagged optical fields, even before integrating the actual square. This also fixes the tag-0 hit and pooled MISS, and any retained tag on misses since the marginal tag probability is known from the unchanged \(\nu\). All actual categorical laws at any poses coincide. A same-law matched point record contributes no distinction.

Only \(j=0\) affects moments of degree ≤2. Its conditional centroid is \(-u A_0/q\), giving no aggregate centroid change by \(\int A_0=0\). Translation of its conditional second moment yields the aggregate covariance update \(u m_*^\top+m_*u^\top\). Choose \(u=m_*\) for a nonzero rank-one update, or \(u\perp m_*\) for a trace-free nonzero update in the general SPD class. Strict covariance and support slack and sufficiently small perturbation preserve positivity; the two SPD tensors are not proportional and their determinant-normalized square roots differ. Using those actual shears to pull every post-shear conditional source back gives the admitted aggregate-isotropic intrinsic tensors with freely varying positive scalar size. This is not a fixed exact intrinsic-size or tied radial-profile result.

Consequently no one \(h\) with a local \(C^8\) representative rescues the d=(s²,s⁴) full-field target in this broad class. Two ideal calibrated smooth rows suffice by bounded-coordinate scaling and the DC construction, making this an exact two-row minimum **within the locally smooth response class**. Arbitrary measurable or sufficiently rough continuous probabilities are not covered by this alias and are treated in the separate Volterra uniqueness donor. No stability, real hardware or finite-dose inference. No runs/data/search/repo changes.
