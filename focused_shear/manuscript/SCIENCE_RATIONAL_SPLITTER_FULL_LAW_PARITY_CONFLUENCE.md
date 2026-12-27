# Full-law boundary for finite rational spectral splitters: a parity obstruction and a complex-response counterexample

**Reviewed scope:** Even real impulse same fixed real input/output at signed absolute frequency and finite globally bounded rational probabilities: actual full-row Fourier-law shear alias under fixed broad clear-Airy class. Non-even complex causal inner cascade abstract positive simplex chart can instead recover additional full-germ rows to identify d=(s²,s⁴) despite low named jets failure. No blanket Maxwell equivalence, equality is for each spectrally mixed row at all spatial Fourier frequencies, not every wavelength. No device or noisy rate.

**Proposed analytic result, subsequently independently reviewed.** In the broad registered clear-Airy continuum with supplied shift \(d(s)=(s^2,s^4)\) (reciprocal cutoff \(s>0\)), no finite bank of globally bounded even rational probabilities identifies actual shear in general: there is a positive compact exact full-law alias. In contrast, if the physical transfer convention admits non-even real-frequency probabilities of a complex rational inner matrix, a four-tag lossless cascade gives exact shear by the *full* Airy fields, despite failing the usual low-jet span. Real-response parity is substantive; the two conclusions use different transfer classes. This is exact identifiability, not a noise rate or empirical receiver design.

## Actual physical/observation assumptions

The supplied spectral law \(q(s)\,ds\) has positive continuous density on an interior connected interval of a fixed compact positive band. Source profiles may vary independently by cutoff and have uniform compact spatial support and strict positive-bump reserves; baseline target covariance has a positive floor and the usual isotropic intrinsic target tensor with unknown scalar. True unit incident photons route at most one HIT to a declared branch, or yield pooled MISS. Branch probabilities \(h_i(s)\ge0\) are fixed known and sum, with the residual branch, to one. The conditional registered clear-Airy and square kernel is the same across all branches, and \(d(s)\) is supplied. All exact field claims apply before any aperture and hence to native translated squares; conversely exact open-patch square equality determines raw fields by bandlimited real analyticity and known nonzero aperture factor near DC. No division at a sinc zero is used for identification. No extra true spectral marks, poses or independent point source oracle are included.

## I. Any finite real-response rational bank: common annihilator and an actual alias

For a real-response rational scattering matrix in physical real frequency \(\omega\), \(U(-\omega)=\overline{U(\omega)}\), so each power probability \(|U_i(\omega)|^2\) is even. In a fixed positive-scale Airy cutoff convention \(s\) is proportional to \(1/\omega\); the probabilities therefore extend to even rational functions of the signed \(s\) variable. Real-frequency global boundedness, including \(\omega=0\) via removable limits if necessary, gives boundedness at \(s=\infty\). The argument below needs only these even rational probability restrictions, not a converse physical realization theorem. Assume no poles on the real admitted interval after reduction.

Take a common even polynomial denominator \(D(s)\), nonzero on the admitted interval, and let \(p_1,\ldots,p_R\) be an independent basis of the real polynomial span of \(D\) and \(D h_i\). These are even with degrees at most \(\deg D\): one may form an even denominator by multiplying reduced denominators at \(s\) and \(-s\), and the degree conclusion follows from boundedness at infinity. The residual branch introduces no additional span. Put \(w=|k|^2\), \(G=1-ws^2\), and on the transmitting side define
\[
 U_w(s)=\int_0^s\sqrt{1-wv^2}\,dv,\qquad H_s(|k|)=1-(4/\pi)\sqrt w\,U_w(s).
\]
For \(U'_w=\sqrt G\), its derivative ratios \(R_\ell=U_w^{(\ell)}/U'_w\) obey \(R_1=1,\ R_2=-ws/G\), \(R_{\ell+1}=R'_\ell+R_2 R_\ell\); their denominators divide \(G^{\ell-1}\). To make a common annihilator, form \(2R\) rows with columns indexed \(k=0,\ldots,2R\). The first \(R\) rows are \(p_j^{(k)}\); the next \(R\) are
\[
 \sum_{\ell=1}^k {k\choose\ell}p_j^{(k-\ell)}R_\ell
     =((p_jU_w)^{(k)}-U_w p_j^{(k)})/U'_w .
\]
Signed column cofactors give a kernel vector. Multiply by \(G^{R(2R-1)+2R}\), which clears all possible denominators and leaves at least \(2R\) powers at the transmitting edge, and use the coefficients on \(\partial_s^k\) to define \(M_w\). It is a differential operator polynomial in \(s,w\) and kills \(p_j,p_jU_w\) off the threshold, hence \(p_j H_s\) on its transmitting side and zero on the other side. The killed fields extend distributionally through the threshold: with \(\Delta\) the distance to that edge, \(H_s\) has local form \(\Delta_+^{3/2}\) times a smooth factor. A derivative of order \(\ell\) is \(O(\Delta^{3/2-\ell})\) on the transmitting side; integration by parts for a term of order \(k\le2R\) gives boundary products of order at least \(\Delta^{\,2R-k+5/2}\) because the coefficients vanish to order at least \(2R\). The interior regularized terms are integrable and the boundary terms vanish. At \(w=0\) there is no threshold.

At \(w=0\), adding \(s\) times each first row to its matching second row turns the matrix into the derivative rows of \(p_j,s p_j\). These \(2R\) polynomials are independent by even/odd parity and independence within each block. Their Wronskian is not the zero polynomial (row reduce to distinct leading degrees; the leading coefficient contains the Vandermonde in these degrees). Therefore \(M_0\) has exact order \(2R\) on a nonempty open subinterval, with local kernel \(\operatorname{span}\{p_j,s p_j\}\). In particular \(M_0D=0\), but \(M_0(Ds^2)\) is not identically zero there: an even polynomial of degree \(\deg D+2\) cannot coincide with the even sector \(\operatorname{span}\{p_j\}\) whose degrees are at most \(\deg D\), nor combine with a nonzero odd sector on a real interval. The identical argument applies to \(Ds^4\). This is an order/kernel check for the constructed operator, not a claim of minimal order.

**Physical compact alias by phase conjugation.** Choose a real smooth compactly supported spectral test \(b\) in such a nonsingular interval with \(v=\int b\,M_0(Dd)\,ds\ne0\) (use a nonnegative bump times one nonzero component). Form, with bilinear formal transpose in \(s\),
\[
 B_s(k)=D(s)e^{ik\cdot d(s)}
                M_w^{\,t}[\,e^{-ik\cdot d(\cdot)}b(\cdot)\,](s).
\]
The phase factors cancel on expansion of the derivatives, so this is a finite polynomial in \(ik_1,ik_2\) with real spectral coefficients; \(w=-\sum (ik_j)^2\). For any row \(g\) in the span of \(1,h_i\), integration by parts gives \(\int g\,H_s e^{-ik\cdot d(s)}B_s(k)\,ds=\int M_w(DgH_s)e^{-ik\cdot d(s)}b(s)\,ds=0\). Spectral endpoint terms vanish because \(b\) is supported inside; the Airy-edge transfer was checked above. No spectral band data are conditioned on a detected photon.

Let \(\chi\) be a fixed centered compact smooth unit bump and choose a real unit vector \(e\perp v\). Use a signed spatial perturbation with Fourier transform \(q(s)^{-1}(ik\cdot e)\widehat\chi(k)B_s(k)\). This is a fixed finite combination of spatial derivatives of \(\chi\) with uniformly bounded real spectral coefficients, supported on the same spatial compact set for every cutoff; no shifting compact profile as a function of cutoff is needed. Adding and subtracting a sufficiently small constant multiple to a strict positive baseline gives unit-flux physically nonnegative conditional profiles. The ordinary and all tag HIT raw intensities are *identical at each frequency* between the two worlds; therefore the true pooled MISS and all full categorical pose laws agree, including under any common causal policy. An identical matched point of the supplied common optical operator does not distinguish these source worlds.

For clarity, at small \(k\),
\(B_s(k)=A(s)+ik\cdot C(s)+O(|k|^2)\), where \(A=D M_0^t b\), \(C=dA-D M_0^t(db)\).
From \(M_0D=0\) and the same boundary rule, \(\int A=0\) and \(\int C=v\). The real signed spatial perturbation therefore changes the aggregate centroid by zero and its raw/central second tensor by \(ev^\top+ve^\top\), by the exact Fourier quadratic coefficient. This tensor is nonzero and trace free. The two positive baseline tensors are not proportional; the determinant-normalized positive square roots give distinct actual shears. Pull back all conditional profiles by each world's own common shear to obtain exact aggregate intrinsic isotropy while respecting the strict compact/support reserves. No per-cutoff fixed center or spatial profile tying is imposed. If analytic spectral profiles are desired and \(q\) is positive analytic near the closed band, one can replace the compact spectral test by the same nonzero component of \(M_0(Dd)\) multiplied by the endpoint polynomial \([(s-l)(u-s)]^{2R}\). The endpoint jets then vanish through order \(2R-1\) and the same construction uses analytic coefficients; the stated continuous-density case does not require that strengthening.

## II. A non-even globally rational lossless counterexample by confluent full branches

Suppose instead that the stipulated optical transfer class allows a complex rational bounded analytic inner matrix on its frequency half-plane, **without** the real-response symmetry. Let \(D=(1+s^2)^2\) and \(w_j=s^j/D\), \(j=0,\dots,4\). Four extra probabilities are
\[
 h_j(s)=1/12+w_j(s)/24,\qquad j=0,1,2,3 .
\]
Each \(w_j\) has modulus at most one on the entire real line, so \(1/24\le h_j\le1/8\), and the residual probability \(1-\sum_{j=0}^3h_j\ge1/2\). The exact row span contains \(w_0,w_1,w_2,w_3\) by the ordinary coarsening, and \(w_4=1-w_0-2w_2\). The odd \(w_1,w_3\) are essential; the hardware would violate real-response parity. All probabilities are globally bounded rational in \(s\) with no real poles. On the physical frequency line they are evaluated at \(s=c/\omega\); the value at \(\omega=0\) is removable, and their rational amplitudes can be realized as follows.

**Actual complex causal lossless realization.** Cascade four two-output lossless elements on the successive retained residual paths. The conditional splitting probability at stage \(j\) is \(\pi_j=h_j/(1-\sum_{\ell<j}h_\ell)\), a strictly interior rational function on the whole real physical frequency line including infinity. For each stage write \(\pi_j=P/R_0,\ 1-\pi_j=Q/R_0\), where \(P,Q,R_0\) are positive real polynomials on the real \(\omega\) line and \(P+Q=R_0\). A reduced real denominator has no real zeros and may be assigned positive sign; strict positivity at infinity ensures the numerators and denominator here have equal degree. Factor conjugate root pairs as \(P=p p^\sharp,\ Q=q_0 q_0^\sharp,\ R_0=r r^\sharp\), with all roots of \(p,q_0,r\) in the lower half-plane, positive leading normalization, and \(u^\sharp(z)=\overline{u(\bar z)}\). The complex transfer
\[
 \frac{1}{r(z)}
 \begin{pmatrix}
 p(z)&-q_0^\sharp(z)\\
 q_0(z)&p^\sharp(z)
 \end{pmatrix}
\]
is rational proper and analytic in the upper half-plane; it is unitary on the real line by the orthogonal columns of squared length \(R_0\). Each scalar unit-vector matrix element is bounded there by one and stays bounded at infinity, so the maximum principle gives contractive \(H^\infty\) response. This is a genuine complex lossless causal element (under the transform convention analytic in the upper half-plane), not just assigning nonnegative algebraic probabilities. Interconnect by identity/permutation blocks, without recombining the retained outputs. The terminal powers are exactly \(h_j\) and the residual by the conditional-probability product. This models a complex-envelope scatterer and common downstream spatial kernel; it is not a real-response network or a measured implementation.

**Exact full-law reconstruction.** Along any fixed unit frequency direction, let \(t\) be signed real radial frequency and \(Y=Z+d(s)\) the shifted position. Compact supports give jointly analytic germs from the known model. For each \(w_j\) write \(X_j(t)=E[w_j e^{-it e^\top Y}]\) and \(Y_j(t)=E[w_j U(s,t)e^{-it e^\top Y}]\), with
\[
 U(s,t)=\int_0^s\sqrt{1-t^2v^2}\,dv
  =s+\alpha_1 t^2 s^3+\alpha_2 t^4s^5+\alpha_3 t^6 s^7+O(t^8),
 \quad
 (\alpha_1,\alpha_2,\alpha_3)=(-1/6,-1/40,-1/112).
\]
Use the same \(X_j\) notation for any higher \(w_j\) when stating identities, without presuming it is directly observed. The positive and negative physical frequency values of the actual de-apertured row are the two separate analytic germs \(X_j-C t Y_j\) and \(X_j+C t Y_j\), where \(C=4/\pi\). Exact fields on their two real half-intervals determine both germs, hence \(X_j,Y_j\) for \(j=0,\ldots,4\), without identifying arbitrary conditional profiles. Equivalently, if the actual fields of two worlds coincide, the differences of both germs vanish. The expansions are uniform on the fixed compact \(s\)-band, and every division below is by a removable analytic zero, not a noisy estimate.

Set \(x=t^2\). The two confluent combinations
\[
 R_6=(Y_3-X_4)/x,\qquad
 R_8=\big[Y_1-X_2-\alpha_1 x X_4-(\alpha_2/\alpha_1)x^2 R_6\big]/x^3
\]
are observed analytic germs. Expanding gives \(R_6=\alpha_1 X_6+\alpha_2 x X_8+O(x^2)\) and \(R_8=(\alpha_3-\alpha_2^2/\alpha_1)X_8+O(x)\), where the last coefficient is \(-29/5600\ne0\). In particular their first derivatives at zero exactly recover the weighted shifted centroids for \(w_6,w_8\). The ordinary untagged germ \(X_0+2X_2+X_4\) gives both the ordinary shifted first and second moments by its first two derivatives. Because
\[
 s^2=w_2+2w_4+w_6,\qquad s^4=w_4+2w_6+w_8 ,
\]
the full-law centroid rows recover \(E[Yd^\top]\). Known \(E d,E dd^\top\) then restore and centralize the actual pre-phase covariance, giving true shear on its positive intrinsic-isotropic bracket. These high confluent germ rows escape the declared low-jet span: with denominator \(D\), \(\operatorname{span}\{1,s,h_j,s h_j\}\) has numerator degree at most five, whereas \(Ds^2\) and \(Ds^4\) have degrees six and eight. Thus failing the low-jet criterion is not full-law failure outside the even-real-response class.

**Boundaries.** The first theorem is nonidentification on the stated broad morphology class even with the full calibrated real-response tag laws, not a lower for fixed finite spectra or a strictly tied/low-degree source prior. The second is exact holomorphic continuation and removable confluent extraction, not a finite-dose, conditioning, phase-mismatch or hardware claim. Neither conclusion changes photon counts. No simulations, optical runs, data or repository work.
