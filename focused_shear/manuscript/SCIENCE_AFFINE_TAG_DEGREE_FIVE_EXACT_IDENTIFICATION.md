# Exact identification through spectral degree five with a single affine Airy tag

**Reviewed scope:** Exact continuous clear Airy fixed h=s and d=(s²,s⁴), continuous positive density to endpoints and fixed compact actual profiles polynomial in s of degree ≤5. Six real-boundary rows and complex-angle analytic determinant show generic real directions invert; complex angle not a physical pose. No rate, general phase or finite-pose claim. Remaining 6–27 uniform κ, 6–25 uniform s gap.

Analytic donor subsequently independently reviewed. No simulations and no complex physical pose are required. This improves the previous exact degree-three uniqueness result; the explicit polynomial aliases at degree 26 for uniform reciprocal cutoff and 28 for uniform cutoff are unchanged.

## Actual observation and result

Use a positive reciprocal-cutoff band J=[l,u], l<u, the known chromatic translation d(s)=(s²,s⁴), clear Airy cutoff 1/s and one nonconstant affine Bernoulli tag in s with probabilities in [0,1]. Knowledge of ordinary and tagged HIT is equivalent by linear combinations to weights 1,s; both are obtained from the actual exclusive recorded hit categories and paid same incident photons. Known unit flux and a known spectral density q(s) continuous and strictly positive on J are enough; a known efficiency may be absorbed into this density if the effective weight has the same positivity/continuity. Uniform cutoff and uniform reciprocal-cutoff reference spectra meet the assumption. Each conditional preoptical, post-shear spatial source is polynomial in s of degree D≤5 with coefficient densities or signed coefficient measures in one fixed spatial compact set. Polynomial intrinsic conditionals retain the same degree under each constant common actual shear.

**If the two raw exact square HIT means agree over any open 2D pose patch, for ordinary and tagged hits, the entire conditional preoptical source functions agree.** Under the separately admitted positive aggregate intrinsic isotropic tensor, actual common shear is then identical. This concerns exact full continuum means rather than finite poses, rates, or stability.

## 1. Six equations from the two analytic Airy boundary branches

Equal square-convolved means on an open pose patch extend to the full plane by analyticity from the common compact OTF support. Division by the aperture Fourier factor off its sinc zero lines and continuity give equality of the two unwindowed Fourier fields at every real spatial frequency. To derive the directional equations, fix a real spatial unit vector e and write the conditional difference as \(F_s(z)=\sum_{j=0}^D s^jF_j(z)\). On the slit plane use the analytic Airy branch
\[
{\cal H}(z)=1-\frac{2}{\pi}\left(\arcsin z+z\sqrt{1-z^2}\right),\qquad {\cal H}(-z)=2-{\cal H}(z),
\]
equal to the true OTF at 0≤z<1. For a complex signed directional frequency t, the spectral integrals of \({\cal H}(ts)\) and \({\cal H}(-ts)\) against \(s^a q(s)e^{-it e\cdot d(s)}\widehat F_s(te)\), a=0,1, are analytic off the two slits starting at ±1/u. Compact spatial support makes the coefficient Fourier transforms entire, and compact s allows local dominated differentiation off the slits. The first integral vanishes on a small positive interval by the true data, and the second on a small negative interval. Both therefore vanish identically in their connected slit domain. Their sum gives the unblurred exact rows 1,s.

At any real r∈(1/u,1/l), put c=1/r. The upper and lower boundary values from the positive slit are
\[
{\cal H}(rs\pm i0)= H_r(s)\pm i\,C_r(s),\qquad
H_r(s)={\cal H}(rs)\mathbf 1_{s<c},\quad
C_r(s)=\frac{2}{\pi}\left[rs\sqrt{r^2s^2-1}-\operatorname{arcosh}(rs)\right]\mathbf 1_{s>c}.
\]
The sign convention is the continuation with square root below its negative real cut when the frequency approaches from above; reversing both signs would give the same column spaces. The limit is bounded and continuous across s=c, and convergence may be passed through the spectral integration by uniform boundedness for complex t near this real r. Sum and difference of these boundary equations yield four additional exact rows \(H_r,sH_r,C_r,sC_r\), beside the full rows 1,s. No assumption of real conditional Fourier coefficients is used: this is a sum and difference of analytic branch identities, not taking real and imaginary parts of products. Merely using the small-frequency DC span would miss these upper-only two equations.

## 2. Nonvanishing six-row determinant despite the chromatic phase

For fixed r and complex angle θ, set \(e_\theta=(\cos\theta,\sin\theta)\); for complex θ this is a parameterization in the mathematical continuation only. Each spectral equation is holomorphic in θ on the whole plane for fixed r: the bounded s-domain and entire spatial Fourier transform give compact domination. Since the equations hold on all real angles they therefore hold for every complex angle. Form the 6×6 matrix
\[
M_{ij}(\theta)=\int_J p_i(s)s^j\,q(s)\exp[-ir e_\theta\cdot d(s)]\,ds,\quad j=0,\ldots,5,
\quad(p_i)=(H_r,sH_r,1,s,C_r,sC_r).
\]
We prove its entire determinant is not identically zero. Set θ=iT with T→∞ and \(\Lambda=r\sinh T\), \(\Phi(s)=s^4-i s^2\). The phase factor is exactly
\[
\exp[\Lambda\Phi(s)]\,\exp[-ir e^{-T}s^2],
\]
with the last factor uniformly \(1+O(\Lambda^{-1})\). In particular Re Φ is strictly increasing, with positive derivative up to both localization endpoints.

Expand the determinant under its six integrals and symmetrize the variables. Equivalently, use the ordered form of Andréief:
\[
\det M=\int_{l<s_1<\cdots<s_6<u}
\det[p_i(s_j)]\,\prod_{i<j}(s_j-s_i)\,
\prod_{j=1}^6 q(s_j)\exp[-ir e_\theta\cdot d(s_j)]\,ds_1\cdots ds_6.
\]
The two signs of the permutations multiply to one, so the factor 6! cancels by restricting to the ordered region. At least two nodes must lie below c, or the first two rows have rank at most one. Three or more below c give an exponential saving, relative to \(e^{\Lambda[2\Phi(c)+4\Phi(u)]}\), at least \(e^{-\Lambda(u^4-c^4)}\) in magnitude up to constants, since all lower nodes have s≤c and upper nodes s≤u. Determinants, phase correction, density and Vandermonde are bounded on the compact integration region. For exactly two lower nodes, configurations outside fixed small neighborhoods of c from below and of u from below also have a strict exponential saving. On the remaining region the row determinant factors exactly by its zero block:
\[
\det[p_i(s_j)]
=H_r(s_1)H_r(s_2)(s_2-s_1)\,
  \det[1,s,C_r,sC_r]_{s_3,\ldots,s_6}.
\]
At \(c-\), \(H_r(s)=K_r(c-s)^{3/2}(1+O(c-s))\), \(K_r>0\), by integrating the Airy square-root derivative at cutoff. At u the upper Airy continuation is analytic. Its derivatives are
\[
C_r'=(4/\pi)r\sqrt{r^2s^2-1},\quad
C_r''=(4/\pi)r^3s/\sqrt{r^2s^2-1},\quad
C_r'''=-(4/\pi)r^3/(r^2s^2-1)^{3/2}.
\]
Consequently the Wronskian of 1,s,C_r,sC_r is \(W=3(C_r'')^2-2C_r'C_r'''>0\) at u. The four-node determinant divided by its own four-node Vandermonde tends to \(W(u)/(0!1!2!3!)>0\) as all four nodes approach u. This quotient extends continuously with bounded values near repeated nodes: subtract columns successively to express the quotient as the determinant of the Newton divided differences and use their continuous derivative limits. Thus its asymptotics and local bounds are valid for all relative spacings.

Scale the two lower distances by \(\Lambda(c-s_j)\) and the four upper distances by \(\Lambda(u-s_j)\). Each cross Vandermonde factor tends to u−c, giving \((u-c)^8>0\). The lower pair contributes scaling \(\Lambda^{-7}\) from two measures, the squared lower two-node Vandermonde, and two H factors of order 3/2. The upper group contributes \(\Lambda^{-16}\) from four measures and the squared upper Vandermonde of degree 12. The weights q tend to q(c)²q(u)^4. Taylor expansion of Φ gives the limit of the centered exponential with parameters A=Φ'(c) and B=Φ'(u), both with strictly positive real parts. Dominated convergence applies: \(\Re\Phi' \ge 4 l^3>0\) on J supplies a decaying exponential in every scaled coordinate, while H distances and the divided-difference/Vandermonde bounds supply fixed polynomial factors. The previously discarded configurations are exponentially smaller than every power of \(\Lambda^{-1}\).

The resulting limit of \(\Lambda^{23}e^{-\Lambda[2\Phi(c)+4\Phi(u)]}\det M(iT)\) is a strictly positive real constant times
\[
I_{\rm low}(A) I_{\rm high}(B),
\]
where \(I_{\rm low}(A)\) integrates \((x_1x_2)^{3/2}(x_1-x_2)^2e^{-A(x_1+x_2)}\) over ordered positive x_1,x_2, and \(I_{\rm high}(B)\) integrates the squared four-node Vandermonde times \(e^{-B\sum y_j}\) over four ordered positive y_j. For positive real arguments scaling gives \(I_{\rm low}(A)=A^{-7}I_{\rm low}(1)\), \(I_{\rm high}(B)=B^{-16}I_{\rm high}(1)\). Both sides are holomorphic on the right half-plane, so these identities persist there by analytic identity. Both constants at 1 are finite and strictly positive. The product is therefore nonzero for the actual complex A,B, despite the rapidly oscillating known chromatic phase. This use of complex angles is only a certificate that the real-angle determinant is not identically zero.

## 3. Source and shear conclusion

For each r in the open annulus the determinant is nonzero at all but isolated real angles, since its angular entire extension is nontrivial. What the data imply at those real angles is \(M(\theta)(\widehat F_0(re_\theta),\ldots,\widehat F_5(re_\theta))^\top=0\), with zero padding if D<5. All coefficients vanish there, then on the whole real circle by continuity. The argument applies to every interior r; vanishing on the real open annulus identifies the entire Fourier coefficient functions globally and therefore each conditional density or measure. The true shear conclusion uses the common positive isotropic intrinsic aggregate tensor, not a decomposition from known post-shear images without a shape constraint.

This proof neither bounds the real-angle smallest singular value nor gives a continuation rate, and uses no uniform claim as the reciprocal band collapses. It does not say whether extra branches or another construction close the remaining degree gap (6–27 for the original uniform-cutoff alias, 6–25 for uniform reciprocal cutoff). It is not a finite pose or instrument result.
