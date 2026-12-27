**New recovery-stage document, independently statically audited; not an original historical byte stream.** Uniform s D≤23 and uniform κ D≤25 exact full source injection, decay I0..3 plus growth endpoint double roots. Explicit true-shear alias cap25/27 remains; gap only D24 uniform s / D26 uniform κ. No global shear threshold or noisy upgrade.

# Exact degree 23/25 with one affine tag: combine decay sparsity and growth endpoint jets

New analytic donor pending independent audit, conditional on the just-sealed four-moment decay lemma. This is separate from the D15/17 and D19/21 donors. It is not yet a minimum or a noisy rate.

## Exact statement and prior

In the fixed clear-Airy compact spatial source model, with exact known \(d(s)=(s^2,s^4)\), one affine physical Bernoulli tag, and the true registered square HIT/MISS law on an open pose patch, uniform reciprocal-cutoff spectrum identifies through spectral polynomial degree **23**. Uniform cutoff identifies through **25** by the already audited exact logarithmic residue removal of the two lowest spectral powers. Positive aggregate intrinsic isotropic covariance then identifies true shear. Unit/constant efficiency, actual phase and uniform admitted spectra are kept fixed; no assertion for arbitrary spectral weights or finite poses.

Fix a real direction e with \(e_2>0\), and let the signed compact-coefficient Fourier contrast in this direction be \(p(s,t)=\sum_{j=0}^D s^j f_j(t)\), with entire f_j. If not identically zero, write \(v_j=\operatorname{ord}_{t=0} f_j\) and set
\[
p_d=\min_j(4v_j-j).
\]
As in the previous donor, the four full optical/unsigned-branch DC equations give the order comparison with the first four coefficients. The decay ray charges a nonzero leading polynomial Q on a single residue class mod four, all indices \(j\ge4\), namely the nonzero terms with \(4v_j-j=p_d\). The four exact vanishing moments \(I_0,I_1,I_2,I_3\) against \(e^{-x^4}\) imply Q must have at least five monomials, by the four-positive-moment sign-change argument. Thus its largest active spectral index \(J\) satisfies \(J\ge 4+4\cdot4=20\). This step uses the fourth moment proved by the signed connector cancellation in the separate next-Airy-term donor; it does not rederive or assume any stronger decay constraints.

## Growth ray: both endpoint values and first derivatives vanish

Take \(t=\rho e^{-i\pi/6}\), \(\Lambda=e_2\rho^{-3}\), \(\rho\downarrow0\), and let
\[
p_g=\min_j(v_j-j),\qquad R_\rho(z)=\rho^{-p_g}p(z/t,t).
\]
The polynomials \(R_\rho\) have uniformly bounded coefficients and tend coefficientwise to a nonzero \(R_*(z)\) of degree ≤D with support at the indices \(v_j-j=p_g\). Recall the actual lower Airy threshold identities for a=0,1 and both orientations:
\[
\int_l^{\sigma/t}s^a H(\sigma ts)e^{-it(e_1s^2+e_2s^4)}p(s,t)\,ds=0,\qquad \sigma=\pm1.
\]
These are already established single-valued punctured-disc continuations for uniform s of the physical signed annulus integrals. Changing variable \(z=\sigma ts\) and dividing by the nonzero orientation factor gives exact integrals of \(z^a H(z)R_\rho(\sigma z)\exp[\Lambda z^4-i e_1z^2/t]\) along the short connector \([\sigma tl,0]\) and the fixed real [0,1]. The two orientations use the same known even phase.

Fix \(z_*\in(0,1)\). On [0,\(z_*\)] and the small connector, the integral divided by \(e^{\Lambda-ie_1/t}\) is exponentially small in Λ, up to algebraic factors; the fixed \(z_*^4<1\) and the subleading \(O(1/\rho)\) phase bound give this, and on the connector z=O(\rho) even the original exponent is bounded. On the remaining interval scale \(y=\Lambda(1-z)\) and multiply by \(\Lambda^{5/2}\). The complex scalar test measure becomes
\[
d\mu_\rho(y)=
    \Lambda^{3/2} H(1-y/\Lambda)
       \exp\{\Lambda[(1-y/\Lambda)^4-1]
                  -i(e_1/t)[(1-y/\Lambda)^2-1]\}\,dy ,
\]
for \(0\le y\le\Lambda(1-z_*)\). Its fixed-order moments converge to those of \(c_H y^{3/2}e^{-4y}dy\), using the Airy 3/2 edge and the dominated bound \(C y^{3/2} e^{-c y}\). The subleading endpoint-adjusted phase is bounded by \(e^{C\rho^2 y}\) and tends pointwise to one. Write \(M_j(\rho)=\int y^j d\mu_\rho\), so \(M_0 M_2-M_1^2\) tends to a strictly positive variance determinant.

The exact anchor conditions a=0 and a=1 also give their linear combination with test \(y=\Lambda(1-z)\); this adds only an algebraic factor to the negligible contour residual. Expanding the uniformly bounded polynomials at either endpoint,
\[
R_\rho(\sigma(1-y/\Lambda))
 =R_\rho(\sigma)-\sigma(y/\Lambda)R_\rho'(\sigma)+O(y^2/\Lambda^2).
\]
Testing with 1 and y gives the two equations
\[
\begin{split}
M_0 R_\rho(\sigma) - (M_1/\Lambda)\sigma R_\rho'(\sigma)&=O(\Lambda^{-2}),\\
M_1 R_\rho(\sigma) - (M_2/\Lambda)\sigma R_\rho'(\sigma)&=O(\Lambda^{-2}).
\end{split}
\]
Here uniform higher moments justify both remainder bounds; all discarded contour contributions are smaller still. Invert the bounded limiting moment matrix in unknowns \(R_\rho(\sigma)\) and \(\sigma R_\rho'(\sigma)/\Lambda\). It follows that \(R_\rho(\sigma)=O(\Lambda^{-2})\) and \(R_\rho'(\sigma)=O(\Lambda^{-1})\). Therefore
\[
R_*(1)=R_*'(1)=R_*(-1)=R_*'(-1)=0.
\]
This uses both weighted Airy anchor rows; leading-order value cancellation alone would not give the two derivative zeros.

## Combining valuations, not assuming one fixed leading polynomial on both rays

The choice J is from the *decay* leading residue class. Since \(4v_J-J=p_d\), for every \(j<J\)
\[
v_j-j = (4v_j-j)/4-3j/4
          \ge p_d/4-3j/4
          > p_d/4-3J/4=v_J-J .
\]
Thus no index below J occurs in the *growth* leading polynomial \(R_*\). This does not require J itself to occur there. Consequently \(R_*(z)=z^J V(z)\), with nonzero V of degree at most D−J. Its two double roots at \(\pm1\) require \(D\ge J+4\ge24\). This contradicts D≤23, proving vanishing for every real direction with e₂>0; compact entire coefficients and continuity give full source injection. Uniform-cutoff spectra remove the first two spectral powers by the earlier exact residue argument and reduce to uniform-s degree D−2, giving D≤25.

At degree 24 the argument permits the boundary pattern \(J=20,\ R_*(z)=c z^{20}(z^2-1)^2\) and a decay-leading five-monomial class \(j=4,8,12,16,20\). It does not prove that pattern feasible. The explicit known alias at degree 25 (uniform s) remains separately scoped. No statement on the unresolved degree 24/26, rate, or minimum labels follows from this donor.
