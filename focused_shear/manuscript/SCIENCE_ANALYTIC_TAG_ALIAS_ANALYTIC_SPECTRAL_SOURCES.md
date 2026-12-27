# One analytic spectral tag fails even for analytic-in-wavelength compact sources

**Reviewed scope:** h and positive q globally analytic on a neighborhood of the closed reciprocal band, not merely locally C8; admitted compact positive conditional spatial profiles analytic in s with uniform support bound, not identical exact intrinsic supports or arbitrary preassigned narrow analytic envelope. Phase conjugation of cutoff transpose gives analytic coefficients multiplying fixed spatial derivatives of one compact bump. Nonzero physical true shear at exact equal total and tagged fields. Polynomial h and polynomial 1/q yield a finite polynomial spectral subclass. No rate or generic arbitrary analytic morphology result.

Analytic donor subsequently independently reviewed. No numerical work or hardware claim.

## Statement

Use reciprocal cutoff s on a connected compact interval J=[l,u] with 0<l<u. Fix an admitted known probability density q(s) positive and real analytic on a neighborhood of J, the clear Airy OTF with cutoff 1/s, and the known two-dimensional translation d(s)=(s²,s⁴). The ordinary model with a uniform positive density in cutoff κ has q(s)=C s⁻² and is included. Let h(s)∈[0,1] be any single calibrated Bernoulli response real analytic on a neighborhood of J. The trials are true unit incident photons; the labels are tagged HIT, complementary HIT, MISS, or the actual full optical intensities with either hit tag. Then two distinct true common shears have identical laws for every native translated square pose, even before square integration, with both intrinsic conditional profiles compactly supported and analytic in s into L¹, L∞ and every fixed finite spatial C^r norm. The sources are nonnegative, normalized in each band, collectively centered, and have a strictly positive isotropic intrinsic aggregate covariance. The same independent point law contributes no information. For polynomial h(s) and 1/q(s) polynomial (including uniform κ), the constructed spectral profiles can in fact be chosen polynomial in s, of some finite order depending on h and the construction. This is not a result for a prescribed very low spectral degree, fixed individual band centers, or entire functions with arbitrary prescribed complex radius.

The key is **not** to move a compact spatial bump with the chromatic phase: that would normally destroy analytic dependence on s. Instead conjugate the spectral annihilator by the phase, which yields only finitely many fixed spatial derivatives.

## 1. Polynomial-in-frequency common annihilator

Put w=|k|² and write H_s=H_{1/s}(|k|). On the transmitting side rs<1, r=|k|>0, the clear Airy formula gives H'_s=−(4/π)r√(1−ws²). The ordinary order-two operator is
\[
L_w=(1-ws^2)\partial_s^2+ws\partial_s .
\]
It kills H_s for all r; across rs=1, H and H' extend continuously by zero, H'' is locally integrable, and there is no delta. For r=0, H=1. Write G=1−ws².

We need a real coefficient differential operator M_w of order ≤4, polynomial in w with coefficients analytic in s, and an analytic scalar α(s) such that M_w(αH)=M_w(αhH)=0, M_0α=0, but at least one M_0(αd_j) is not identically zero. The three cases below provide it.

* **Constant h.** Take M_w=L_w, α=1. At zero frequency the kernel of M_0 is the affine span in s, and M_0d_1=2.
* **Nondegenerate analytic h.** For a solution f of L_w f=0 on G≠0, write f^{(j)}=R_j f', R_1=1, R_2=−ws/G, R_{j+1}=R'_j+R_2R_j. The denominator of R_j divides G^{j−1}. In the kth column, k=1,…,4, put the rows R_k, h^{(k)}, and T_k=Σ_{j=1}^k binom(k,j)h^{(k−j)}R_j. The signed column cofactors are a common differential annihilator of f and hf because (hf)^{(k)}=h^{(k)}f+T_k f'. Multiply by G^{10}, which first clears at most six denominator powers and then leaves at least four powers at G=0. Take M_w to be the resulting order-at-most-four operator and α=1. The coefficient formulas are valid globally on J after clearing. At w=0, 1 and s solve L_0, and the leading order-four cofactor is nonzero wherever the Wronskian of (1,s,h,sh) is nonzero: the three relevant derivative rows at DC reduce to those of s,h,sh by an elementary row addition. On such an interval ker M_0=span{1,s,h,sh}. Both s² and s⁴ cannot be in this span. Indeed if s²−A−Bs=(C+Ds)h and s⁴−E−Fs=(U+Vs)h, cross multiplication gives degree at most three on the first product and degree at least four on the second unless C=D=0, itself impossible. Hence M_0d_j is nonzero for some j.
* **Degenerate nonconstant analytic h.** If the Wronskian vanishes throughout, in the s coordinate it gives 3(h'')²−2h'h'''=0. On an open interval with h'≠0, |h'|^(-1/2) is affine; thus h=(A+Bs)/(C+Ds) there. By analytic identity (C+Ds)h=A+Bs throughout J, with no denominator zero on J for a nonconstant h (a zero would be shared by the numerator and force proportional affine functions). Put α(s)=C+Ds. To get M, perform the cofactor construction for the auxiliary h_0=s; each coefficient vanishes identically at w=0, so divide by w as polynomials. The result still kills H and sH for positive w. At DC it is of genuine order four with kernel span{1,s,s²,s³}: for small positive w the auxiliary solution U=(1−H)/((4/π)√w)=s−(w/6)s³+O(w²) has U'≠0. Convert the three derivative rows to those of U,s,sU by multiplication by U' and a row addition. Subtract the s-row from the U-row and divide by w. The limiting rows are the derivatives of −s³/6,s,s². Their first three derivative columns have nonzero determinant; by continuity and the same test of annihilated functions the order-four limit has the stated kernel. Consequently M_0α=0 and M_0(α d_2)≠0, since α s⁴ has degree four or five. Both αH and αhH are linear combinations of H and sH, so the required annihilation holds.

For the cofactor cases this annihilation holds distributionally at a positive cutoff. H on the transmitting side is distance-to-threshold to the 3/2 power times a smooth bounded factor. For coefficient of ∂_s^j, j≤4, the order-four vanishing at G=0 makes every integration-by-parts boundary product with H derivatives O(distance^(13/2−j)), hence zero; the final integrals are locally integrable. The same holds with αH and αhH. Dividing by w in the auxiliary case does not affect the threshold in positive w, and at w=0 use the verified kernel. This argument uses only fixed real r and uniform compact positive s support, not any exchange of singular limits.

## 2. A globally analytic test with exact endpoint cancellation

Choose a component j with F(s)=M_0(αd_j)(s) not identically zero, and set
\[
b(s)=[(s-l)(u-s)]^4 F(s),\qquad
v=\int_J b(s) M_0(\alpha d)(s)\,ds .
\]
Then v_j=∫_J [(s−l)(u−s)]^4 F(s)² ds>0. The analytic function b and its first three derivatives vanish at both interval endpoints, and b need not vanish on any interior open interval. Write M_w^t for the formal bilinear transpose in s, without complex conjugation.

For any fixed k define the spectral multiplier
\[
B_s(k)=\alpha(s)e^{ik\cdot d(s)}\,M_{|k|^2}^t\!\left[e^{-ik\cdot d(\cdot)}\,b(\cdot)\right](s).
\]
It is a finite polynomial in ik_1, ik_2 with **real analytic coefficients in s**: derivative of the phase only contributes derivatives of d times polynomials in ik, and |k|²=−(ik_1)²−(ik_2)². Thus there is no translated spatial support in this representation. For g(s)=1 or h(s),
\[
\int_J g(s)H_s(|k|)e^{-ik\cdot d(s)} B_s(k)\,ds
=\int_J M_{|k|^2}\!\left[\alpha(s)g(s)H_s(|k|)\right] e^{-ik\cdot d(s)}b(s)\,ds =0.
\]
Endpoint terms vanish by the order-four factor in b, including the phase product. If a moving Airy threshold coincides with an endpoint, carry out the transfer on the transmitting open part and take the limit, using the same threshold vanishing estimate; if the threshold lies elsewhere no special endpoint singularity occurs. For the order-two constant-h operator the leading coefficient G has only a simple zero at the threshold, already sufficient because H and H' are respectively O(distance^(3/2)) and O(distance^(1/2)); all associated endpoint products still vanish. This is integration on the admitted interval, not a requirement that the spectral probability density remain analytic after extension by zero outside J.

## 3. Positive analytic profiles and a nonzero actual shear gap

Take a centered even compact smooth unit-mass spatial bump χ and a fixed centered radial compact smooth unit-density φ strictly positive on a compact neighborhood of the support of χ. Choose a spatial unit vector e perpendicular to v. Define the signed fixed-support perturbation by its Fourier transform (negative sign in the Fourier exponent)
\[
\widehat{\psi_s}(k)=q(s)^{-1}(ik\cdot e)\,\widehat\chi(k)B_s(k).
\]
Because B is polynomial in ik, this is just a finite real linear combination of derivatives of the **same fixed χ(z)**, including a derivative ∂_e, with analytic s coefficients divided by positive analytic q. Uniform compact support and uniform boundedness allow the two pre-phase post-shear conditionals φ±εψ_s, with a fixed sufficiently small ε>0, to be positive on their interior reserve and nonnegative elsewhere. Each band has flux one because the signed perturbation has a derivative factor. This construction gives analytic dependence into each stated norm by a finite tensor decomposition. If h(s) and 1/q(s) are polynomials, the orders, clearing factors, transpose, b, and conjugation all have polynomial coefficients in s (the only rational denominators G and w were cleared); hence the spectral coefficient functions are polynomials in this case. In particular a nonconstant affine or polynomial probability h is an explicit subclass.

The complete tagged and ordinary Fourier field differences vanish by §2 at every k, before any aperture truncation; hence both actual exclusive hit categories and the true pooled MISS agree at every pose, and so does any same-law point stream. Even if tag on MISS were retained, its marginal is known from the common q,h, so that category is recovered by subtraction from HIT and also equal.

To verify this null changes the target rather than merely shape, expand around k=0:
\[
B_s(k)=A(s)+ i k\cdot C(s)+O(|k|^2),\quad
A=\alpha M_0^t b,\quad
C=dA-\alpha M_0^t(db).
\]
No term linear in k arises from the w coefficients, and the expansion of e^{±ik·d} gives the two displayed terms. By the same endpoint integration and M_0α=0, ∫_J A=0 and ∫_J C=v. The mean of χ is zero, so the aggregate preoptical covariance perturbation is exactly \(\int_J q(s)\int zz^\top \psi_s(z)\,dz\,ds=e v^\top+v e^\top\), by the quadratic Fourier coefficient, and its aggregate centroid vanishes by ∫A=0. Its trace is zero, and the perturbation is nonzero. Thus the two tensors are Σ_±=σ_0 I±ε(ev^\top+ve^\top), strictly SPD but not proportional. With S_±=(Σ_±/√det Σ_±)^(1/2), pulling each conditional density back through its constant determinant-one S_± gives the actual intrinsic centered aggregate-isotropic models of distinct physical shears. Compactness, positivity and analyticity in s survive this fixed spatial linear change. For this symmetric scalar baseline the two determinants, and hence the scalar intrinsic size, are even equal between the worlds; this does not assert feasibility for any externally imposed intrinsic size value or prescribed shear box. A strictly positive reserve gives an interval of usable ε values, not a uniform gap over all tags or compactness classes.

## Scope

The admission foil is analytic in wavelength on one whole neighborhood of the admitted compact band and has support fixed in physical position within each world. It does not rely on localized spectral bumps, translating a compact spatial bump, or nonanalytic cutoff densities. It establishes nonidentification, not just bad conditioning, for one analytic tag in this model. The irregular-tag positive theorem remains logically distinct. This does not extend the arbitrarily slow result for rough h to analytic source priors: that diagonal lower used local plateaus and shrinking supported spectral changes. A tag merely locally C⁸, or analytic only on part of J, is not covered for analytic sources. Even analyticity on the open interval with endpoint singularities, or a demanded analytic source norm extending beyond the complex neighborhood of the inputs, requires separate endpoint/extension control.
