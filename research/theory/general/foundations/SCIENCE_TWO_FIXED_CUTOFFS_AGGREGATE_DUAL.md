# An exact aggregate-dual obstruction at two explicit fixed cutoffs

**Reviewed scope (controls the proof):** Formal exact aggregate spin row at the explicit two-cutoff model only. No asymptotic lower magnitude or physical-source approximate-dual obstruction.


**Result.** For the formal spin-2 Taylor block at the fixed pair \(\kappa_1=1,\ \kappa_2=\sqrt{\mathrm e}\), exact reconstruction of the summed low spin jet by ordinary spectral moments requires total test degree \(N\ge2d\), where \(d=2m+2\) is the even truncation degree of each band. It is possible at \(N=2d\) in that formal model. Thus an exact aggregate-only dual at \(d+o(d)\) is ruled out for this pair. A finite factorial-weighted residual obstruction is given below, but its asymptotic size is not controlled; it does not rule out an approximate dual at the desired Taylor scale.

## Scaled spin moments

Use the same known square, phases and raw intensity model, with the square factor included in the shifted compact characteristic. Restrict the polynomial differences to \((k_1^2-k_2^2)p_b(|k|^2)\), \(\deg p_b\le m\). Both constant and first jets vanish in this block, so the desired aggregate second-spin row remains proportional to \(p_1(0)+p_2(0)\) after the common known square correction, the respective exact inverse phases, and centralization. Only the matching angular harmonic of an ordinary test contributes. Write \(r=\kappa_2^2/\kappa_1^2>1\) and set \(\kappa_1^2=1\) by a fixed radial-coordinate scale. For integer \(s\ge0\), define
\[
 I_s=\int_0^1 u^{s+2}H_1(\sqrt u)\,du>0.
\]
These are rational by the normalized Airy overlap beta integral. For a test \(q(u)=\sum_{\ell}c_\ell u^\ell\), the exact aggregate equations have rows \(j=0,\ldots,m\) in each band, coefficients
\[
 A_{1,j,\ell}=I_{j+\ell},\qquad
 A_{2,j,\ell}=r^{j+\ell+3}I_{j+\ell},
 \qquad b_{b,j}=\mathbf1_{\{j=0\}}.
\]
The factor \(r^{j+\ell+3}\) is the scaled radial spin measure, including its \(u^2\) weight; a common angular constant is absorbed in the testing normalization.

## Exact degree threshold by a leading minor

Allow the radial test degree \(2m\), i.e. columns \(\ell=0,\ldots,2m\), and augment \(A\) by \(b\) as its final column. The resulting square determinant is a rational-coefficient polynomial in \(r\). A nonzero determinant term must assign the \(b\)-column either to band 1 row \(j=0\) or band 2 row \(j=0\).

- Assign it to band 1. The unique maximum-degree partition of moment columns puts \(\ell=m,\ldots,2m\) in band 2, since the sum of the assigned column indices enters the power of \(r\). Its degree is \(\sum_{j=0}^m(j+3)+\sum_{\ell=m}^{2m}\ell\). The coefficient is, up to sign, the product of the shifted Hankel determinants on rows \(j=1,\ldots,m\), columns \(0,\ldots,m-1\), and on rows \(j=0,\ldots,m\), columns \(m,\ldots,2m\). These are positive Gram determinants for the weights \(u\,d\mu_1\) and \(u^m\,d\mu_1\), respectively, where \(d\mu_1=u^2H_1(\sqrt u)du\); an empty determinant is one.
- Assign it to band 2. Even its maximum-degree partition loses row exponent \(3\) and the column exponent \(m\) relative to the first case. Its degree is strictly smaller.

Thus this determinant is not the zero polynomial. Taking the explicit fixed ratio \(r=\mathrm e\), transcendence ensures it is nonzero for every \(m\). Consequently no \(q\) of radial degree \(\le2m\) attains the aggregate row. This also excludes all smaller test degrees by padding with zero coefficients. With radial degree \(2m+1\), the unaugmented matrix with columns \(0,\ldots,2m+1\) is square. Its unique highest-power partition uses the largest \(m+1\) columns for band 2, and the coefficient is again the signed product of two positive shifted Hankel determinants. The matrix is invertible at \(r=\mathrm e\). Since total test degree \(N\) permits radial spin-test degree at most \(\lfloor(N-2)/2\rfloor\), the exact aggregate threshold is \(2(2m+1)+2=2d\). No uniform claim for rational cutoff ratios with a possible exceptional algebraic root is made. Exact nonlinear postprocessing of those moments cannot recover the row either on the full formal polynomial block, since an exactly recovered linear functional must annihilate the observation kernel.

## Factorial weighting and the unresolved approximation question

For \(r=\mathrm e\), choose any strictly positive coefficient bounds \(\omega_j\), for example \(C_0^{2j+2}/(2j+2)!\) with a fixed prefactor. Such factorial envelopes cover the spin projection of compact-characteristic Taylor coefficients: the homogeneous component of degree \(2j+2\) is pointwise bounded on the unit circle by the compact-support exponential coefficient bound, and taking its cosine spin Fourier coefficient costs only a fixed constant. This gives an outer **coefficient box**, not a claim that every vector in the box is realized by a compact positive source.

Let \(\Lambda\) be the diagonal matrix with weights \(\omega_j\) in both blocks. The worst aggregate error of a radial test on this formal coefficient box is exactly \(\|\Lambda(b-Ac)\|_1\). Replacing \(b\) by \(b-Ac\) does not change the augmented determinant. Hadamard therefore gives, for every test of radial degree at most \(2m\),
\[
 \|\Lambda(b-Ac)\|_1
 \ \ge\
 \frac{|\det(\Lambda)|\,|\det[A,b]|}
      {\prod_{\ell=0}^{2m}\|\Lambda A_{:\ell}\|_2}
 \ >0 .
\]
It is a finite quantitative source-weighted residual bound, independent of the chosen test coefficients. If a test degree near \(d\) has radial order \(M=\lfloor(N-2)/2\rfloor\), the same obstruction applies on only the first \(j\le\lceil M/2\rceil\) coefficient rows of each band, by padding the test in the corresponding square-augmentation argument. Thus the exact failure is not confined to the very highest retained source degree.

The real-frequency Taylor replacement remains separately factorial: in testing the actual spectrum against a polynomial \(Q\), replacing the band characteristics by their degree-\(d\) Taylor polynomials costs at most \(C E_d\|Q\|_\infty\) with \(E_d\le C_1^d/d!\), without attaching the spatial derivative factorial to that error. The determinant lower above, however, has **no proved asymptotic magnitude relative to \(E_d\)**. Transcendence ensures nonvanishing only. It therefore does not preclude a well-conditioned approximate aggregate dual at \(d+o(d)\), especially on the smaller physical coefficient class, nor does it provide one. No minimax inference, optical computation, measurements, external lookup or repository work.
