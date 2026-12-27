**New recovery-stage document, independently statically audited; not an original historical byte stream.** Fixed uniform s and uniform κ spectra: explicit positive compact alias by degree25/27 (intrinsic scalar size need not be same); open gaps D8–24/10–26; anchored monodromy does not rule out other constructions.

# One affine tag: a smaller explicit polynomial alias and a fixed-anchor monodromy boundary

Analytic donor pending independent audit. Progress is modest on the alias side: degree 25 at uniform reciprocal cutoff and degree 27 at uniform cutoff, improving the old 26/28 sufficient examples. Neither the first unresolved degree nor an optimal alias threshold is settled. The separate fixed-anchor monodromy statement below is not a classification of all consequences of the full field law.

## 1. What the ordinary endpoint monodromies do and do not add

Use \(s\in[l,u]\subset(0,\infty)\), \(d(s)=(s^2,s^4)\), same square and clear Airy, one nonconstant affine physical tag, and fixed unit gain. In a signed directional frequency t, put \(z=ts\) and absorb all non-OTF factors into \(W(z,t)\). In the uniform-s model the dependence on z is entire: normalized spectrum is constant on its analytic extension, source coefficients are polynomial in z/t, and \(e^{-it e\cdot d(z/t)}\) is entire in z for fixed t≠0. Hold t in a nonsingular neighborhood when describing the z-contour paths. Define the two fixed-anchor primitive germs
\[
I_+(z,t)=\int_z^1 {\cal H}(w) W(w,t)\,dw,\qquad
I_-(z,t)=\int_z^{-1}(2-{\cal H}(w)) W(w,t)\,dw,
\]
where \({\cal H}(w)=1-(2/\pi)(\arcsin w+w\sqrt{1-w^2})\) is the central signed Airy branch. Around w=+1 it transforms to \(-{\cal H}\); around w=−1 it transforms to \(4-{\cal H}\). The endpoint normalization in each primitive matters. The resulting transformations around the two punctures, with central paths fixed, are:
\[
+1:\quad (I_+,I_-)\mapsto(-I_+, I_-+2I_+),\qquad
-1:\quad (I_+,I_-)\mapsto(I_++2I_-, -I_-).
\]
For example at +1 the new \(I_-'\) is \(-(2+{\cal H}) W\), the derivative of \(I_-+2I_+\), and these branches have the same value at +1 because \(I_+(1)=0\) and the edge is integrable. The other identities are identical derivative/endpoint checks. Thus within this fixed-anchor primitive family the two Airy endpoint loops generate no additional independent unblurred **partial** primitive relation: they preserve the two-dimensional span already supplied per hit row. Moving an endpoint \(z=tl\) (or \(tu\)) around these punctures has the same continuation locally, since the remaining polynomial/phase factors are holomorphic in t there. This does not mean one may wind an indefinite primitive and then evaluate on a branchpoint sheet that no longer obeys the original anchor normalization.

For the uniform-cutoff density \(q(s)=C/s^2\), the pole at z=0 contributes the independent residue/log relation verified in the degree-nine result. In the two hit rows it forces the first two spectral coefficients of the signed difference to vanish; division by \(s^2\) removes this pole and restores the uniform-s family. No other finite pole comes from the spectrum in these two models. This analysis covers the ordinary threshold-anchor continuations and this residue mechanism; it does **not** exclude additional constraints from global growth at t=0 or infinity, analytic compact-source factorization, or nonlocal period relations. Likewise eight independent real rows with D=8 give a pointwise kernel line, not automatically an admissible compact spatial polynomial source: the line's dependence on spatial frequency must satisfy entire exponential-type and reality constraints.

## 2. Rational test at apparent poles of the primitive order-four annihilator

Take \(w=|k|^2\), \(y=ws^2\), \(G=1-y\), and \(\phi_k(s)=k\cdot d(s)\). Use the established exact operator
\[
M_w=w(4-9y)\partial_s^2-10wsG\partial_s^3+(2+3y)G^2\partial_s^4
\]
annihilating \(H_s(|k|)\) and \(sH_s(|k|)\) including the true Airy threshold. Write \(g=2+3ws^2\) for its apparent factor, not the physical threshold factor G. In the transpose, a carefully selected double pole at a root of g can be canceled exactly. Such roots are at nonreal s for real k with w>0; the actual compact real s integral never goes through them.

To see the cancellation explicitly, abbreviate the original coefficients by \(a_j\). At either root \(s_0\) of g, put \(x=s-s_0\) and \(A=a'_4(s_0)=(50/3)w s_0\ne0\). Then \(a_3(s_0)=-A,\ a'_3(s_0)=-30w,\ a_2(s_0)=10w,\ a'_2(s_0)=-18w^2s_0\). If \(V=c x^{-2}+d x^{-1}+O(1)\), the leading order-five poles of \(M_w^t V=(a_4 V)''''-(a_3 V)'''+(a_2V)''\) cancel. The remaining order-four and order-three coefficients are \(6[-A d+(-30w+10w)c]\) and \(2[10w\,d-18w^2s_0 c]\). Both vanish for \(d/c=-6/(5s_0)\), using \(ws_0^2=-2/3\). Derivatives of analytic remainder terms produce no poles. Thus for \(V=e^{-i\phi_k}B_{\rm num}/g^2\), it suffices to impose at either root
\[
B_{\rm num}'(s_0)=\left(i\phi_k'(s_0)-\frac1{5s_0}\right) B_{\rm num}(s_0);
\]
indeed \(g''/g'=1/s_0\). This calculation concerns the apparent factor g only. At an actual G root, the corresponding adjoint indicial factor is proportional to \(n(n-1)(2n+1)(2n+3)\) for a trial principal power \(x^n\) (from coefficient orders 0,1,2 in the orders 2,3,4 derivatives). There is no negative integer root there; an integer-order true Airy pole cannot be used by this same regular-polynomial-transpose device.

## 3. An explicit whole-band endpoint numerator

Let \(B_8(s)=[(s-l)(u-s)]^4\), \(D_0(w)=(2+3wl^2)(2+3wu^2)\), and define
\[
\begin{split}
R(s,k)=D_0(w)\left[
i\left(\frac{w k_1}{3}-\frac{4 k_2}{9}\right)+\frac{w^2}{20}
+\sum_{\xi\in\{l,u\}}\frac{2w^2-3w^3\xi s}{2+3w\xi^2}\right],\\
Q(k)=w^2 D_0(w),\qquad
B_{\rm num}(s,k)=B_8(s)[g(s,w)R(s,k)+Q(k)].
\end{split}
\]
The canceled factor \(D_0\) makes R a polynomial, of degree at most one in s. Put \(b(s,k)=B_{\rm num}(s,k)/g(s,w)^2\). To verify the root condition, at any \(s_0\) with \(s_0^2=-2/(3w)\) note \(B_{\rm num}(s_0)=B_8(s_0)Q\) and \(g'(s_0)=6w s_0\). The written R is exactly
\[
R(s_0,k)=\frac{w D_0(w)}{6s_0}
 \left(i\phi_k'(s_0)-\frac1{5s_0}-\frac{B_8'(s_0)}{B_8(s_0)}\right).
\]
This follows from \(\phi_k'=2k_1s+4k_2s^3\), \(B_8'/B_8=4/(s-l)+4/(s-u)\), and
\[
\frac{1}{s_0(s_0-\xi)}
=\frac{-3w+(9/2)w^2 \xi s_0}{2+3w\xi^2}.
\]
Hence \((\log B_{\rm num})'(s_0)=B_8'/B_8+g'(s_0)R(s_0,k)/Q=i\phi_k'(s_0)-1/(5s_0)\) as required.

The multiplier
\[
P_s(k)=e^{i\phi_k(s)}\,M_w^t[e^{-i\phi_k(\cdot)}b(\cdot,k)](s)
\]
is polynomial in s and in k. In detail, the conjugated transpose is a rational expression with only a power of g in the denominator and polynomial coefficients in k; phase derivatives merely introduce polynomial k factors. The apparent-pole check removes all s poles for a dense real set of nonzero k. Algebraically the numerator is then divisible over the rational function field in k by the denominator power; since g has unit constant coefficient in s, expanding at s=0 shows the finite quotient coefficients are themselves polynomials in k (equivalently use the primitive polynomial lemma). Thus no singularity in k at w=0 or elsewhere is left. At s=∞ the rational b has growth degree at most \(8+3-4=7\). A conjugated derivative increases s-growth by at most three, and the highest \(a_4\) coefficient has degree six; hence \(P_s\) has spectral degree at most \(7+12+6=25\). There is finite spatial differential order; a conservative bound is 16: before clearing a common \(g^6\) denominator the k-degree of the numerator is at most 28 (B-num degree ≤10, coefficient \(a_j\) and j conjugated derivatives with common-denominator completion), and homogeneous leading degrees in k subtract the 12 of \(g^6\). Qualitative finite order is enough for physical support.

For all real k the rational b is smooth on the physical real interval and vanishes at l,u through order three. The actual Airy threshold is handled by the previously proved primitive M distributional identity. Thus integration by parts gives exact cancellation of the H and sH weighted optical fields with the true phase factor. No residues at the nonreal apparent poles are taken in this real integral.

## 4. Positive physical source and nonzero shear

For q uniform s or q proportional to \(s^{-2}\) (uniform cutoff), take a fixed compact centered real even normalized spatial bump χ strictly inside a fixed positive baseline. Define the signed conditional-source Fourier perturbation
\[
\widehat\psi_s(k)=q(s)^{-1}\widehat\chi(k)P_s(k).
\]
The polynomial Hermitian symmetry \(P_s(-k)=\overline{P_s(k)}\) follows from the formulas, so these are real compact fixed-spatial-support derivatives of χ. The factor \(1/q\) is respectively constant or a constant times \(s^2\), hence spectral degree ≤25 or ≤27. The actual raw optical means and true hit labels match for the two signs after adding a sufficiently small perturbation to the baseline. Flux preservation and true spin require checking the new low terms, since no external first derivative is used here.

At k=0, R has leading \(-(16/9)i k_2\), Q has no terms below order four, and g is 2 at zero up to quadratic order. Hence
\[
b(s,k)=-(8/9)i k_2\, B_8(s)+O(|k|^3)
\]
on the real spectral interval; there is no quadratic term in b. Since \(M_w=M_0+O(|k|^2)\), \(M_0=2\partial_s^4\), the linear term of \(P_s\) is \(-(8/9)i k_2 M_0^t B_8\). Therefore every band's flux is unchanged and the aggregate signed centroid is zero, by \(\int M_0^t B_8=0\). The aggregate quadratic term comes from phase conjugation and is proportional to \((ik_2)(ik\cdot v)\), with \(v=\int B_8 M_0 d=(0,48\int B_8)\ne0\). In the negative-exponent Fourier convention the aggregate second tensor perturbation is \(-(8/9)(e_2v^\top+ve_2^\top)\), a nonzero rank-one second-tensor change. The two nearby tensors about a scalar positive baseline are not proportional; normalizing each by its determinant and pulling through the constant-in-s SPD square root gives distinct actual shears and admitted centered intrinsic isotropic tensors. This modified alias does **not** preserve identical intrinsic second size between the worlds; that was an optional favorable symmetry of the earlier higher-degree example, not needed here. Compactness/positivity persist under the fixed small-amplitude construction.

## Scope

This gives a new explicit degree-25/27 upper fence on an alias in the stated two uniform spectra, but is not an alias at the very next degrees eight/ten after the exact D7/D9 result. The actual gaps remain 8–24 (uniform reciprocal cutoff) and 10–26 (uniform cutoff). The fixed-anchor monodromy calculation explains why simply winding the two Airy threshold branchpoints again supplies no new independent row in that family; it is not a proof that no further global constraints exist. The pole cancellation is a particular algebraic construction, not a sharp obstruction for all compact-source coefficients. No noisy-rate, minimum-degree, hardware or finite-dose claim.
