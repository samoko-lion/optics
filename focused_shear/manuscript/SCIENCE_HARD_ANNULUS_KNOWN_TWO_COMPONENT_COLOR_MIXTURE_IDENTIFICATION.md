# Exact recovery with two known spectral mixture fractions and unknown compact spatial components

**Archival status:** independently reviewed mathematical and physical-scope PASS; any historical conditional language is superseded by the matching audit receipts, within their explicit source/prior conditions.

**New fixed-model analytical candidate, independent mathematical and physical review required.** This is a physically interpretable restricted color-gradient source model in the same calibrated hard-annular experiment as the broad optical aliases. It is not a consequence of arbitrary algebraic rank, unknown spectral templates, or an added measured spectral label. No numerical optics, noisy-rate or instrument claim.

## 1. Concrete model

Fix the known normalized uniformly illuminated hard annulus \(D_1-D_\rho\) with \(\rho=1/2\), reciprocal outer cutoff \(s\in[1,3]\), normalized incident spectral density \(q(s)=1/2\), unit efficiency, zero chromatic displacement. Its actual OTF at radial argument \(y\) is
\[
 H_\rho(y)=[H_c(y)+\rho^2H_c(y/\rho)-2C(y)]/(1-\rho^2),
\]
where \(H_c\) and \(C\) are the actual clipped clear and unequal disk overlaps. Observe only the ordinary exact registered fixed square HIT/true complement MISS on a nonempty open 2D patch. No separately observed components or photons' wavelength labels. For this actual geometry the two effective clear supports strictly overlap (\(\rho U=3/2>L=1\)), and the cross supports touch (\(U/L=3=u/l\)). The independently accepted broad independent-color source prior therefore has both cubic and log exact ambiguities. The following restriction alters that source prior, not the optical geometry.

Assume the source's actual pre-blur conditional spatial probability law is a known spectral mixture of two unknown spatial components:
\[
 \mu_s=(1-h(s))\mu_A+h(s)\mu_B,\qquad h(s)=s/4,\quad 1\le s\le3 .
\tag{1}
\]
The fractions \(h,1-h\) are known positive analytic functions, ranging from \(1/4\) to \(3/4\). \(\mu_A,\mu_B\) are unknown unit nonnegative probabilities in a common compact spatial disk, otherwise arbitrary (not necessarily radial or with equal centroids). This is a two-component color-gradient model: two spatial emission profiles, with their relative conditional flux spectra calibrated and fixed. The total spectral law \(q\) is known independently as specified. No conditional labels are observed. Components may even coincide; (1) doesn't require them to be linearly independent spatially. This is not the arbitrary independent per-color shape class, nor a generic unknown rank-two factorization.

**Claim.** The actual exact ordinary optical law identifies both entire spatial probability measures \(\mu_A,\mu_B\). In particular it identifies every real integrable color-weighted first and raw second moment of \(\mu_s\), and every normalized selected central covariance for a nonnegative target weight with known positive mass. The target moment result uses only the actual ordinary low-frequency signed-jet row rank, not the stronger full component reconstruction. If physical normalized shear is interpreted under separately stipulated selected intrinsic isotropic aggregate covariance, the corresponding target shear is then identified. No individually radial intrinsic source assumption.

## 2. Exact known moment mixing matrix from the actual central optical field

The true ordinary square mean is real analytic because the known largest OTF cutoff is finite. Equality on a nonempty open 2D registered patch implies equality everywhere. The square Fourier multiplier is known; divide its transform off the zero lines and use continuity to recover the full pre-aperture intensity Fourier field. Near DC this is ordinary exact deconvolution with nonzero square multiplier. No claim about noisy continuation or finite pose samples.

Fix any real unit ray direction \(e\); let \(\Phi_A(t)=\int e^{-it e\cdot x}\mu_A(dx)\), \(\Phi_B(t)=\int e^{-it e\cdot x}\mu_B(dx)\). They are entire with compact-support bounds. The common signed source factor at color \(s\) is \((1-h(s))\Phi_A(t)+h(s)\Phi_B(t)\).

For the hard annulus the two actual central signed analytic branches of its physical OTF, in the common signed frequency \(t\), satisfy
\[
 \mathcal H_\pm(ts)
 =1\pm c_1 ts\pm c_3 t^3s^3+O(t^5),\qquad
 \tfrac12(\mathcal H_+(ts)+\mathcal H_-(ts))=1
\]
exactly in a uniform small central disk. The equality follows directly from the known saturated cross term below \(l=(1-\rho)/2\), the clear germ \(h_c(-z)=2-h_c(z)\), and the normalized decomposition. The physical positive and negative real ray data determine the corresponding holomorphic germs at the same **signed** variable \(t\); the source factor is the same entire characteristic function in both identities, not a conjugate by assumption. Here \(c_1=-4/[\pi(1-\rho)]=-8/\pi\) and \(c_3=2/[3\pi\rho(1-\rho)]=8/(3\pi)\). These are actual optical DC coefficients, not an Airy spatial second-moment assumption.

Let \(A_\pm(t)\) be the two resulting integrated actual optical germs. Their average is
\[
 G_0(t)=\int_1^3 q(s)[(1-h(s))\Phi_A(t)+h(s)\Phi_B(t)]ds
       =w_A\Phi_A(t)+w_B\Phi_B(t).
\]
Their half difference \(J(t)=(A_+(t)-A_-(t))/2\) satisfies
\[
 J(t)/(c_1t)= G_1(t)+(c_3/c_1)t^2 G_3(t)+O(t^4),\qquad
 G_j(t)=\int_1^3 q(s)s^j[(1-h)\Phi_A+h\Phi_B]ds.
\]
The source components are unit, so \(G_3(0)=\int qs^3=10\) is known. Removing the known \(t^2(c_3/c_1)G_3(0)\) term identifies first and second directional jets of \(G_1\). All source factors entire give the stated holomorphic expansions. The sign conventions are \(G'_j(0)=-i\) times a directional first moment and \(G''_j(0)\) equal to minus the directional raw second moment, not optical-plane second moments of the Airy PSF. Coordinate and diagonal rays suffice for full vectors/tensors.

For either first or second moment rows, write \(R_0,R_1\) for the recovered true incident-weighted moments against \(1,s\), and \(M_A,M_B\) for the corresponding component moment vectors/tensors. By (1) their exact mixing matrix is
\[
 \binom{R_0}{R_1}=
 \begin{pmatrix}
 \int q(1-h)&\int qh\\
 \int qs(1-h)&\int qsh
 \end{pmatrix}
 \binom{M_A}{M_B}
 =
 \begin{pmatrix}1/2&1/2\\11/12&13/12\end{pmatrix}
 \binom{M_A}{M_B}.
\tag{2}
\]
The rational constants use \(\int q s=2\), \(\int q s^2=13/3\). The determinant is \(1/12\ne0\), and the exact inverse is
\[
 M_A=13 R_0-6 R_1,\qquad
 M_B=-11 R_0+6 R_1.
\tag{3}
\]
The signs in (3) are a recovery formula, not a claim that the coefficients are positive photon-routing probabilities. Both component moments are determined from the untagged actual optical law.

For any real \(a\in L^1([1,3],qds)\), all raw moments at its selected weight are now determined:
\[
 M_j(a)=\left(\int q a(1-h)\,ds\right)M_j(\mu_A)
             +\left(\int q a h\,ds\right)M_j(\mu_B),\qquad j=1,2 .
\]
If \(a\ge0\) with known positive total mass \(\int qa\), divide both rows by that mass and centralize once. This includes normalized positive cubic/log-affine targets that are not identified in the broad independent-profile model at this actual geometry. It does not assume equal component centroids or ignore the mixture centroid correction.

## 3. Stronger full component law identification in the same fixed two-component model

For clarity the same two signed germs also determine more than the first/second jets in this restricted model. For real \(t\) near zero and by holomorphic continuation define the known analytic rows of the matrix
\[
 \binom{G_0(t)}{J(t)/(c_1t)}
 =
 \begin{pmatrix}
 w_A&w_B\\
 B_A(t)&B_B(t)
 \end{pmatrix}
 \binom{\Phi_A(t)}{\Phi_B(t)}
\]
where, for \(i=A,B\) and known weights \(w_A(s)=1-h,w_B(s)=h\),
\[
 B_i(t)=\int q(s)w_i(s)
      \frac{\mathcal H_+(ts)-\mathcal H_-(ts)}{2c_1t}\,ds .
\]
The \(t=0\) singularity is removable by the optical germ, and both \(B_i\) are holomorphic near zero. At \(t=0\) the matrix is exactly (2) and has nonzero determinant. Therefore it is invertible holomorphically on a sufficiently small complex disk. This inverse uses only two germs recovered from the single actual ordinary field. No separate measurement of clear components or unknown spatial modes is assumed: the finite known spectral basis is precisely what makes the two rows have only two common analytic unknown factors.

For two possible component pairs producing the same full actual square field, both recovered left-side germs coincide, so the analytic inverse implies their \(\Phi_A,\Phi_B\) coincide in that disk on this ray. Each factor is entire by compact support, hence equal along the full complex signed ray by analytic identity. Repeat for every real direction. The full spatial Fourier transforms of the individual compact component probabilities then coincide on \(\mathbb R^2\), and Fourier uniqueness gives \(\mu_A,\mu_B\) identical. This full component result is exact and not a statement about stable reconstruction, finite photons, or a known count threshold.

## 4. Why the restriction, not a new optical channel, changes the result

With one known separable spatial component, the ordinary effective normalized transfer is nonzero near DC and division determines the common component's local Fourier moments. With arbitrary independent per-color profiles, the accepted mixed DC operator and cubic/log aliases can preserve the full broad optical law while changing selected weighted moments; there need not be only two unknown source factors at any signed frequency. Model (1) permits a genuine spatial gradient of color (different nonnegative spatial components), but constrains its spectral dependence to known emission fractions and two common profiles. The existing broad aliases are excluded by this extra information, as the full injectivity result proves.

For intuition, replacing \(h\) by a known normalized conditional fraction in the same two-component setup, the determinant of (2) is \(\int q\,s h-(\int q s)(\int q h)=\operatorname{Cov}_q(s,h)\). This explains why the explicit affine fractions have robust nonzero exact row rank. It is a sufficient low-jet criterion, not a proof of nonidentifiability if that covariance vanishes, nor a classification of all rank-two bases, unknown spectral fractions, complex phase maps, other pupils or higher ranks. The proved fixed known model is (1) with specified q, cutoff bracket and annular pupil above. No physical detector, frequency sampling or finite statistical calibration result follows.
