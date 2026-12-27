**New analytic recovery-stage document, independently audited; not an original historical byte stream.** Known base, common-dilated incoherent tilts, known achromatic point phase, true registered square full-support sinc guard; qualified edge atom or positive C1 density yields matching point-only leading exponent −1/4, positive spectrum general fallback weaker. Separate science model and allocation.

# A point-jet near-quarter upper with a qualified spectral edge; arbitrary-spectrum fallback

**Analytic conditional upper.** Known normalized clear base Airy, unknown single compact tilt law \(Q\) in an admitted incoherent common-dilated mixture \(P_0*Q\), fixed true incidence and a fixed bounded registered mixed-point pose patch. The point phase is known and achromatic (remove it in the coordinate origin). The actual translated square is retained and no intensity field is directly observed. A positive edge atom or a positive \(C^1\) density at the smallest inverse cutoff gives the leading quarter exponent for the point covariance in this model. For arbitrary fixed positive spectrum, the result below is only a weaker explicit algebraic upper. A full-support fixed square-sinc reserve is used in both. No generic BV/coherent-pupil, known chromatic-phase, practical dose, or optimal allocation result.

## 1. Known Mellin diagonal and the actual aperture obstacle

Normalize intrinsic Fourier support to the unit disk, put \(a=s/s_0\in[1,A]\) with \(s_0>0\) the actual lower edge, and use measured Fourier variable \(k\) normalized by the largest point cutoff \(\kappa/s_0\). Let \(H(y)\) be the known unit-disk clear Airy OTF (rescaled), \(A_Q(y)=\widehat Q(\kappa y)\), and \(A=A_{Q_1}-A_{Q_2}\). Use \(W(k)\) for the known normalized square transform in this measured coordinate. For the raw point mean difference, divide the Fourier transform by the known area once, so the observable spectrum is
\[
 F(k)=W(k)G(k),\qquad G(k)=\int H(ak)A(ak)\,d\zeta(a).
\]
For ordinary spectral tests \(q\), the exact change of variables is
\[
 \int G(k)q(k)dk=\int H(y)A(y)(Tq)(y)dy,\quad
 (Tq)(y)=\int a^{-2}q(y/a)d\zeta(a).
\]
On each homogeneous degree j, \(T\) is the positive scalar \(\mu_j=\int a^{-2-j}d\zeta\). The Mellin diagonal applies *before* multiplication by W, not to the actually measured moments. This distinction is essential to the exponent.

Assume the known square satisfies a strict full-passband sinc guard, for example pitch \(p\kappa/s_0<2\pi\). Then \(1/W\) is analytic on a fixed larger complex coordinate polydisk about the entire real unit disk, and its total-degree-\(\ell\) reciprocal Taylor polynomial \(V_\ell\) has bounded ordinary coefficient sum and \(\|WV_\ell-1\|_{\infty,\mathrm{disk}}\le C e^{-c\ell}\). Work in the weighted polynomial space \(L^2(H\,dy)\) on the intrinsic disk. Ordinary coefficient sum for degree-m polynomials is bounded by \(C^{m+1}\) times their weighted norm (Legendre comparison on a central square). Their real disk sup is bounded by a fixed polynomial in m times that norm: take a maximum, move inward \(O(m^{-2})\) using radial Markov, then use one-dimensional derivative bounds on short chords to reserve a disk of radius \(c m^{-4}\) where the value is at least a fixed fraction of its maximum. The clear \(H\) has a positive interior value and lower edge order \((1-|y|)^{3/2}\); integrating there proves the stated polynomial norm control. This last property is why the theorem can use the known clear baseline and is not an arbitrary pupil-only implication.

## 2. Sup bounds for the inverse on polynomials

Use \(\mu(du)\) for the positive pushforward of \(a^{-2}d\zeta(a)\) under \(u=\log a\). Thus \(Tq=\int q(e^{-u}y)d\mu\). On homogeneous polynomials the multipliers are all nonzero. A generic bound from the ordinary coefficients and compact bracket is
\[
 \sup_{\deg p\le m,\ \|p\|_{L^2(H)}\le1}\|T^{-1}p\|_\infty\le C e^{C_*m}.
\]
It uses \(\mu_j\ge \mu(\mathbb R)A^{-j}\). Simply noting positivity or even a subexponential reciprocal scalar sequence does not prove a subexponential **sup-norm** bound on polynomial inverses.

Here are two conditions which do give that stronger bound. Use the radial vanishing-order norm \(\|q\|_J=\sup_{0<r\le1,e}|q(re)|/r^J\) for a polynomial with only degrees at least J. Split low degrees \(<J\) from the rest; this is exact because T preserves degrees. Repeated univariate Markov on \(p(re)\) and Taylor remainder give \(\|p_{\rm high}\|_J\le e^{O(J\log(m+2))}\|p\|_\infty\); low components and their inverses have the same bound (using \(\mu_j^{-1}\le C A^j\)). For \(q(re)=r^J f_e(r)\), Markov on \([0,1]\) gives \(\|\mathcal D q\|_J\le (J+Cm^2)\|q\|_J\) with \(\mathcal D=y\cdot\nabla\).

* **Positive atom at the true edge u=0.** Let its mass be \(b_0>0\). Pick fixed J such that \(\int_{u>0}e^{-Ju}d\mu<b_0/2\). The tail of T on \(\|\cdot\|_J\) is then a contraction relative to the scalar \(b_0\). Hence \(T^{-1}\) has at most a fixed polynomial-in-m norm on the real disk, including low-degree splitting.
* **Positive \(C^1\) density edge.** If \(\mu\) has a \(C^1\) density \(w\) with \(w(0)>0\) on \([0,U]\), the rest may be any known nonnegative finite measure. In \(\mathcal D Tq\) integrate the near edge term by parts in u, using \(\mathcal D q(e^{-u}y)=-\partial_u q(e^{-u}y)\). The diagonal is \(w(0)q\), the boundary has norm at most \(|w(U)|e^{-JU}\|q\|_J\), the density derivative remainder at most \(\|w'\|_\infty\|q\|_J/J\), and the remote mass at most \(C(J+m^2)e^{-JU}\|q\|_J\). With \(J=\lceil C_J\log(m+2)\rceil\), sufficiently large fixed \(C_J\), all these remainders are eventually \(<w(0)\|q\|_J/2\). Hence solve \(Tq=p\) by the inequality \(\|q\|_J\le C\|\mathcal D p\|_J\). The low/high derivative and norm bounds give
\[
 \sup_{\deg p\le m,\ \|p\|_{L^2(H)}\le1}\|T^{-1}p\|_\infty
 \le \exp[O(\log^2(m+2))].
\]
No knowledge of the shape of the spectrum outside the qualified edge enters this improved bound. These are sufficient edge classes, not necessary ones.

## 3. One factorial data cost, with the reciprocal-aperture remainder absorbed

Let \(\delta\) be the point raw mean sup difference on the fixed fitting square, \(B=\log(1/\delta)\). The independently audited fixed complex spatial continuation and Cauchy comparison give actual Fourier moments through degree \(m+\ell\) bounded by \(C\delta e^{CB/\log B} C_0^{m+\ell}(m+\ell)!\) per unit monomial coefficient. The compact tilt law gives a degree-m Taylor approximation \(P_m\) to A on the intrinsic disk with remainder \(r_m\le C^{m+1}/(m+1)!\). This latter bound is in sup and also weighted \(L^2\) up to fixed factors. For any unit weighted degree-m test p, take \(q=T^{-1}p\). Test actual F against the polynomial \(qV_\ell\); its ordinary coefficient sum costs at most a fixed exponential in \(m+\ell\). The exact residual identity and a useful absorption bound are
\[
 \int H A p=\int F qV_\ell+\int G q(1-WV_\ell),\qquad
 \|G\|_1\le C(\|P_m\|_{L^2(H)}+r_m).
\]
The latter follows by the same positive dilation change of variables and weighted Cauchy–Schwarz. If \(b_m\) bounds the log of the inverse-polynomial sup above, choose \(\ell=O(1+b_m)\) with constant making \(C e^{b_m-c\ell}\le1/2\). Taking projection duality over p, \(\|\Pi_mA-P_m\|_H\le C r_m\), so the reciprocal remainder can be **absorbed**, not paid as a standalone \(\delta\)-size error:
\[
 \|P_m\|_H\le C[\delta\,e^{C B/\log B} C_1^{m+\ell}(m+\ell)!+r_m].
\]
The first and second tilt jets are *exact* jets of \(P_m\) when \(m\ge2\); fixed exponential coefficient control recovers them. Centralize the mean (if needed) and get the desired compact tilt covariance. No division through Fourier zeros and no multiplicative data factorial on the compact tilt Taylor tail.

In the two qualified edge cases \(\ell=O(\log^2 m)\), so \(\log((m+\ell)!)-\log(m!)=O(\log^3 m)=o(m)\). Choose m by \(\log(m!)\le B/2\) maximal. This gives covariance modulus \(C\delta^{1/2}\exp(CB/\log B)\). For arbitrary fixed positive spectrum and the same square guard one can take \(\ell=\lceil\lambda m\rceil+O(1)\) with a fixed known sufficient \(\lambda>0\) from the preceding \(C_*,c\) bounds. Balancing \(\log(m!)+\log((m+\ell)!)\) against B now gives \(C\delta^{1/(2+\lambda)}\exp(CB/\log B)\), a weaker but algebraic upper. No claim that all such spectra lose the exponent; the unqualified-edge quarter and a square that crosses sinc zeros are unresolved here.

## 4. Paid point rate and separate science requirement

Fixed iid registered point poses with raw true HIT/MISS at known \(n_p\) admit the prior bounded-patch Legendre/Bernstein radius \(n_p^{-1/2+o(1)}\) at polynomially small failure. A measurable countable near-fit among actual admissible compact Q models makes raw true-vs-fit mean discrepancy at most three radii. Output bounded covariance on failure. Thus the point covariance RMSE is \(n_p^{-1/4+o(1)}\) in the qualified edge cases (arbitrary-spectrum fallback \(n_p^{-1/[2(2+\lambda)]+o(1)}\)). On their overlapping admitted common-phase, square-guard, incoherent tilt-mixture submodels, the independently audited point lower has leading exponent −1/4 for **shear** regardless of science, so the point-calibration contribution has the matching leading exponent with subpower factors open. The lower alone does not make the full two-arm upper match on arbitrary science classes.

For the source, the science field with known baseline clear Airy is a field of the compact effective conditional source \(X+sU\) with \(U\sim Q\) independent of X given cutoff, followed by the known phase. Use the actually retained science labels/weights and the distinct baseline Airy effective-source moment theorem. If Q is known centered, the selected effective covariance equals the true source covariance plus \(E_\tau[s^2]\operatorname{Cov}Q\), so subtract it with the separately paid point estimate. If Q is not centered, also recover the selected s-weighted effective centroid and use the known estimated tilt mean in the exact cross and centralization algebra; additional weighted science rows must genuinely be available. For a broad continuum tagged prior the science term may retain only its previously proved subpower envelope; if a single known band or another legitimately stronger science comparison applies, use that separate bound. This theorem does not choose an optimal split, imply a point-rate bound for arbitrary coherent/BV pupils or unknown chromatic point phase, or claim any practical exposure. No runs.

Dependencies: optics_airy_single_band_legendre_projection_quarter_exponent_candidate_20261223.md; optics_common_dilated_pupil_bounded_patch_weak_stability_and_no_uniform_shear_20261223.md; optics_incoherent_tilt_mixture_common_dilated_pupil_paid_point_near_quarter_lower_20261223.md (independently audited core).
