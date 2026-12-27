# An improved iid upper: local polynomial regression and single-band moment projection

*Internal analytic research record, independently cross-checked; human verification unrecorded. The single-band rate below is \(n^{-1/4+o(1)}\), not an exact quarter-power endpoint or an optimality assertion.*

## The actual pose experiment and a better patch estimator

Retain one registered square \(Q\), the same fixed bounded open two-dimensional pose patch \(U\), and exactly \(n\) independent uniform commanded poses with their true raw HIT/MISS outcomes. All incidents are charged. Optical cutoffs and shifts are exact. The shifted pre-Airy source is uniformly compact; the admitted intrinsic aggregate central tensor is \(\tau I\) with a positive floor and the determinant-one SPD class is compact. No individual radial-profile prior is imposed. Fix, before sampling, an interior fitting square \(V\subset U\) of side \(2a>0\) and design mass \(p_0>0\); translate its center to zero as a coordinate convention. Changing coordinates does not change the aggregate central tensor.

Let \(\nu\) be uniform probability on \(V\). For \(0\le i,j\le m_s\), let
\[
  \phi_{ij}(x)=\sqrt{(2i+1)(2j+1)}\,L_i(x_1/a)L_j(x_2/a),
\]
the tensor orthonormal Legendre basis for \(\nu\). Use the coefficient estimates
\[
 \widehat y_{ij}=\frac1{np_0}\sum_{\ell=1}^n
       \mathbf1_{\{X_\ell\in V\}}H_\ell\,\phi_{ij}(X_\ell),
 \qquad \widehat Y_{\rm pol}=\sum_{i,j\le m_s}\widehat y_{ij}\phi_{ij}.
\]
These coefficients are unbiased for the \(L^2(\nu)\) projection of the raw capture mean \(Y\). A miss scores zero; no denominator is estimated from the number of captures. The known uniform-pose design gives single-trial second moment at most \(1/p_0\), and \(|L_j|\le1\) on \([-1,1]\) gives an absolute single-trial bound \((2m_s+1)/p_0\). For the latter classical elementary bound one can use the integral of \((t+i\sqrt{1-t^2}\cos u)^j\) over \(u\in[0,\pi]\), divided by \(\pi\), which equals \(L_j(t)\) and has integrand modulus at most one.

Bernstein and union over \((m_s+1)^2\) coefficients at failure probability \(\gamma\), followed by \(\sum_{i,j\le m_s}\|\phi_{ij}\|_\infty=O((m_s+1)^3)\), give the uniform stochastic error
\[
 C(m_s+1)^3\left[
 \sqrt{\frac{x}{np_0}}+\frac{(m_s+1)x}{np_0}\right],
 \qquad x=\log\bigl(2(m_s+1)^2/\gamma\bigr).
\]
Every admitted raw spatial mean has common compact Fourier support and a uniform Fourier \(L^1\) bound. On \(V\), its total-degree \(m_s\) Taylor approximation has error at most \(C_0 C_1^{m_s+1}/(m_s+1)!\) by integrating the real exponential remainder. The tensor-degree projection contains that Taylor polynomial and has \(L^2\)-to-sup norm at most \((m_s+1)^2\), by the diagonal of its orthonormal kernel. Thus the sup bias of the projection is at most \(1+(m_s+1)^2\) times that Taylor error.

With \(m_s=\lceil 2\log n/\log\log n\rceil\) for sufficiently large \(n\), and \(\gamma=n^{-2}\), these bounds give a uniform patch-error event of radius
\[
 r_n=O\!\left(n^{-1/2}(\log n)^{7/2}\right).
\]
This uses the actual iid design without scheduling extra controlled poses. Compare the true admitted field with a measurable admitted approximate best fit to \(\widehat Y_{\rm pol}\) on \(V\), to within additive tolerance \(r_n\). A fixed countable dense family and first qualifying index give such a choice. The two admissible fields differ by at most \(3r_n\) on the event. No analytical continuation of an arbitrary noisy polynomial is presumed. This empirical improvement also applies to the fixed finite-band setup: an existing deterministic \(\delta^\beta\) comparison then yields \(O(n^{-\beta/2}(\log n)^{7\beta/2})\) up to the bounded-error exceptional event.

## Single-band comparison via a positive spectral projection

Now take one known positive Airy cutoff \(\kappa\). For two admitted fields write \(\delta=\|Y_1-Y_2\|_{\infty,V}\), \(B=\log(1/\delta)\), \(D=(Y_1-Y_2)/|Q|\), and
\[
 F(k)=\widehat D(k)=H_\kappa(|k|) A(k),\qquad
 A(k)=W(k)\bigl(G_1(k)-G_2(k)\bigr),\qquad
 W(k)=\widehat{\mathbf1_Q}(k)/|Q|.
\]
Here \(G_i\) is the transform of the shifted pre-Airy source in the common coordinates. The fixed recentering and known optical shift are absorbed in these bounded source locations, and cancel on centralizing. Thus \(A\) is the transform of a signed measure of mass variation at most two and fixed compact support, convolved with the aperture probability. Its ordinary Taylor polynomials approximate it superfactorially on the fixed real disk \(\mathcal D=\{|k|\le\kappa\}\). The nonnegative weight used below is \(H_\kappa\) alone; no sign restriction on \(W\) is needed.

First get ordinary spectral moments from the spatial field. As in the fixed-complex-neighborhood interpolation lemma, use \(q=\lceil2B/\log B\rceil\) equally spaced real nodes per coordinate of a fixed inner spatial square. For each coordinate the amplification on its fixed complex disc is at most \(C_2^q\), and the Cauchy interpolation remainder is \(C_3(C_4/q)^q\). The Fourier support bounds these remainders uniformly when the other coordinate is already on its complex disc. Two successive coordinates therefore give
\[
 \sup_{\text{fixed complex polydisc}} |D|
       \le C\delta\exp(C'B/\log B).
\]
In fact the amplified remainders have log scale \(-2B+o(B)\), while the data term has log scale \(-B+O(B/\log B)\). Hence Cauchy's estimate and Fourier inversion bound each ordinary spectral moment of total degree at most \(m\) by \(C\delta\exp(C'B/\log B)\,C_5^m m!\), using \(\alpha!\le m!\) for \(|\alpha|\le m\).

In the weighted space \(L^2(\mathcal D,H_\kappa\,dk)\) let \(\Pi_m\) be the orthogonal projection onto polynomials of total degree at most \(m\). The weight has a fixed positive reserve on one fixed interior square. Expanding any such polynomial in tensor Legendre polynomials on that square bounds its ordinary coefficient sum by \(C_6^{m+1}\) times its weighted \(L^2\) norm, using the binomial coefficient formula and the fixed affine scaling. Thus duality and the ordinary spectral moment bound imply
\[
 \|\Pi_m A\|_{L^2(H_\kappa)}
 \le C\delta\exp(C'B/\log B)\,C_7^m m! .
\]
Indeed, the projection pairs with any polynomial \(p\) through \(\int F\overline p\); no analytic or spectral inversion of the pupil factor is needed.

Let \(P_m\) be the total-degree \(m\) Taylor polynomial of \(A\) at zero. Its weighted \(L^2\) remainder is at most \(C_8^{m+1}/(m+1)!\), by the compact-source exponential remainder on \(\mathcal D\). Since \(\Pi_mP_m=P_m\), contractivity gives
\[
 \|P_m\|_{L^2(H_\kappa)}
 \le C\delta\exp(C'B/\log B)\,C_7^m m!
      + C_8^{m+1}/(m+1)! .
\]
Crucially, the approximation remainder is charged **after** the projection and is not multiplied by the spatial derivative cost \(m!\). The first and second jets of \(P_m\) are the exact jets of \(A\), and the same ordinary coefficient bound controls them by an additional factor exponential in \(m\). Choose the largest integer \(m\) with \(\log(m!)\le B/2\). Then \(m=O(B/\log B)\), the term with \(m!\) is at most \(e^{-B/2}\) times its exponential losses, and the term with \((m+1)!^{-1}\) is at most \(e^{-B/2}\) times its exponential losses. Thus
\[
 \|\Delta g\|_2\le C\delta^{1/2}
                    \exp(C'\log(1/\delta)/\log\log(1/\delta)).
\]
Here \(W(0)=1\) permits recovering the first and second source jets using only the known square jets, and compact centroids and the positive tensor reserve justify centralization and the square-root tensor-to-shear map. These moments are of the compact pre-Airy source, not spatial moments of the blurred intensity.

## Unconditional single-band implication and remaining endpoint gap

At \(\delta\le3r_n\) use the certified upper radius as the comparison input. With output in the compact shear class and failure probability \(n^{-2}\), the worst-case RMSE is bounded for large \(n\) by
\[
 C n^{-1/4}\exp(C'\log n/\log\log n)+W_g/n
     =n^{-1/4+o(1)}\quad\text{as an upper rate},
\]
where \(W_g\) is the admitted shear diameter. The earlier qualitative adaptive obstruction alone would not imply a quarter-power lower. The separately independently checked [near-quarter lower](SCIENCE_TOP_TWO_DEGREE_NEAR_QUARTER_LOWER.md) specializes to one band of weight one in this shared broad aggregate-isotropic class provided the strict aligned interior baseline and compact perturbations are admitted. It is uniform over adaptive policies on the same bounded allowed pose set, which also admits this iid policy. Thus the upper and lower match in the leading logarithmic exponent: the minimax RMSE exponent is −1/4 on this single-band class, up to subpower factors. Explicitly c n^(-1/4) exp(−C log n/loglog n) ≤ R_ad ≤ R_iid ≤ C' n^(-1/4) exp(C'' log n/loglog n)+W_g/n. No matching result for multiple bands. In particular the exponential-in-order continuation and coefficient losses, and the empirical logarithms, have not been removed. This derivation does not give an exact \(O(n^{-1/4})\) endpoint, nor prove such an endpoint impossible. Analytic proof; no optical numerical computation or instrument observation is used.
