**New recovery-stage corrected integrated author annular working manuscript.** Exact core and statistical mathematical constituents separately independently audited; final corrected integrated statistical readback PASS, reader proof map required for complete proof set. Not an original historical byte stream, human sign-off, finished submission, full actual instrument validation or priority verdict.

# When does an annular pupil identify a cubic spectral-weighted source covariance?

**Author-only integrated proof packet, copy-corrected review candidate.** The exact threshold, moving-source lower for every separately fixed order, uniform order-cost lower, improved complex-collar iid upper, and the restricted extensions below have separate independent static mathematical reviews. Use the [complete proof-sheet map](ANNULAR_CUBIC_THRESHOLD_COMPLETE_PROOF_SHEET_MAP.md) with this narrative for human author review. The full proof is at the linked file-set level; it does not replace the earlier two manuscripts or v55 proof sources. No optical run, human sign-off, venue or priority claim.

## Abstract

Spectrally dependent source morphology can make the recoverability of a selected spatial moment depend on the geometry of the optical transfer. We consider a known normalized annular pupil, true unit incidence, zero chromatic displacement and compact independently varying conditional sources. With uniform reciprocal outer cutoff \(s\in[L,U]\), exact untagged native-square HIT/MISS probabilities on an open two-dimensional pose patch identify the normalized cubic-weighted source covariance precisely when the pupil radius ratio satisfies \(\rho U<L\). Recovery separates two hidden clear-pupil contributions; actual positive same-law pairs arise from overlapping interior intervals and, at equality, from cancelling endpoint flux. Statistical recovery is not uniform near the boundary. For \([L,U]=[1,3]\), let \(e=1/3-\rho>0\). Moving positive source pairs yield a necessary count condition \(N_s e^{2m}\to\infty\) for every fixed integer \(m\) for uniform shear estimation in a bounded causal experiment. An explicit joint count-gap lower controls the cost of raising cancellation order while letting its target contrast decrease. A separate actual iid upper ensures consistency if \(e^{3/2}\log n/\log\log n\to\infty\). These nonmatching conditions distinguish exact recoverability from statistical conditioning, not practical observation time.

## 1. Motivation and relation to earlier optics

Broadband observation mixes source morphology and wavelength-dependent optics before a statistic is computed. We ask whether a chosen pre-optical covariance is identifiable, followed by the statistical conditioning of that question.

Annular forward transfer is classical pupil autocorrelation: O'Neill, JOSA 46, 285–288 (1956), [DOI 10.1364/JOSA.46.000285](https://doi.org/10.1364/JOSA.46.000285) and [erratum](https://doi.org/10.1364/JOSA.46.1096_1). Semboloni et al., MNRAS 432, 2385–2401 (2013), [DOI 10.1093/mnras/stt602](https://doi.org/10.1093/mnras/stt602), address wavelength-specific source–PSF products (Eq. 2), intrinsic broadband quadrupoles (Eqs. 4, 7), finite known PSF quadrupole subtraction (Eq. 11), broadband-matched galaxies with different responses to the same applied shear (Eq. 16), and two-filter unmixing under an affine local spectrum (Eq. 25). Mandal, Optik 124, 2627–2629 (2013), [DOI 10.1016/j.ijleo.2012.07.038](https://doi.org/10.1016/j.ijleo.2012.07.038), assumes uniform spectral composition and wavelength-independent magnification in the polychromatic forward method. Watson, J. Vis. 15(2):26 (2015), [DOI 10.1167/15.2.26](https://doi.org/10.1167/15.2.26), Eqs. 3–4 and multispectral/polychromatic sections pp. 9–11, distinguishes supplied monochromatic source images from homogeneous-spectrum PSF mixtures.

These antecedents establish forward diffraction, chromatic moment effects and broadband ambiguity, not necessarily the target-specific support threshold reviewed here. Unlike homogeneous-spectrum modeling, our unknown conditional profiles vary independently. The bounded primary review found no equivalent threshold in accessible checked passages; it is not exhaustive and does not establish priority.

We separate (i) exact recoverability, including positive overlap and contact aliases; (ii) true-incidence necessary count bounds, with explicit order costs; and (iii) a sufficient iid count condition. Restricted endpoint information and known common achromatic blur are subsidiary exact results.

## 2. Calibrated forward model and estimand

Let \(s\) be reciprocal **outer** radial OTF cutoff, in a fixed reciprocal-frequency unit. The dimensionless pupil inner/outer radius ratio is \(0<\rho<1\). Fix \(0<L<U\), with known incident spectral measure \(d\nu=q\,ds\), \(q=1/(U-L)\) on \([L,U]\). Throughput is stipulated to be unity at the declared normalized optical incidence plane, not equal physical passage through differently obscured entrance pupils. Assume no chromatic displacement. The known uniformly illuminated normalized annular transfer is
\[
 H_\rho(y)=\frac{H_c(y)+\rho^2H_c(y/\rho)-2C_\rho(y)}{1-\rho^2},\qquad
 H_c(y)=\frac{2}{\pi}(\arccos y-y\sqrt{1-y^2})\quad (0\le y<1),
\]
with \(H_c=0\) for \(y\ge1\). Here \(C_\rho(y)\) is the actual mixed disk overlap, normalized by the outer disk area. It equals \(\rho^2\) for \(0\le y\le\ell=(1-\rho)/2\), and zero for \(y\ge u=(1+\rho)/2\). Between these thresholds it is the unequal-disc overlap, not an independently adjustable kernel.

For each admitted \(s\), an unknown probability density or compact probability law \(f_s\) specifies the **post-shear, pre-optical** sky. Write \(\widehat f_s(k)=\int e^{-ik\cdot x}df_s(x)\). All supports lie in one known compact spatial set. The broad class allows independent measurable variation in \(s\); in particular it contains a common smooth radial baseline with a uniform positive density floor on the compact support of the derivative-bump perturbations used below, throughout the entire closed band. It allows those perturbations subject to fixed support and positive selected covariance reserves; it does not require spectral endpoint extinction or an infinite-order derivative bound. The true normalized pre-square spectrum is
\[
 F_{\rho,f}(k)=\int_L^U H_\rho(s|k|)\widehat f_s(k)\,d\nu(s).
\]
If \(Q\) is one fixed registered centered square, its translated capture probability \(Y_{\rho,f}(p)\) has Fourier transform \(\widehat{\mathbf1_Q}(k)F_{\rho,f}(k)\). One ideal independent true incident at pose \(p\) returns one exhaustive outcome, HIT of that actual square or complementary MISS. No wavelength label, observed counterpart of a continued complex Fourier value, separate science observation or capture-normalized sample is supplied.

Set \(A=4(U-L)/(U^4-L^4)\), so \(\tau(s)=A s^3\) is normalized under \(\nu\). Define
\[
 m_\tau=\int \tau(s)\!\int x\,df_s(x)\,d\nu(s),\quad
 R_\tau=\int \tau(s)\!\int xx^T\,df_s(x)\,d\nu(s),\quad
 \Sigma_\tau=R_\tau-m_\tau m_\tau^T.
\]
This is a selected pre-optical central covariance, not an observed image moment or the covariance conditional on HIT. Physical shear discussion uses the extra selected intrinsic-isotropy hypothesis: the selected intrinsic aggregate has covariance \(\sigma^2 I\), \(\sigma^2>0\), and the same determinant-one SPD stretch acts on every color in that world. Then \(\Sigma_\tau=\sigma^2 S^2\) determines that stretch \(S=(\Sigma_\tau/\sqrt{\det\Sigma_\tau})^{1/2}\); its reduced-shear coordinates are \((\Sigma_{11}-\Sigma_{22},2\Sigma_{12})/(\operatorname{tr}\Sigma+2\sqrt{\det\Sigma})\). The stipulated positive tensor/support and inverse-pullback reserves allow the physical shear interpretation for the hard pairs. No other chromatic target is assumed simultaneously isotropic.

## 3. Theorem 1: exact cubic support threshold

**Statement.** Under §2's common prior and fixed known operator, the complete actual pose-conditional HIT/MISS law on a nonempty open real two-dimensional patch identifies \(\Sigma_\tau\) if and only if \(\rho U<L\). Sufficiency holds for every admitted pair; nonidentification is existential, with two positive unit conditional sources having equal laws at every pose but different selected covariance. Under the selected intrinsic-isotropy interpretation the hard pairs have different true shears as well.

### 3.1 Recovery in strict separation

The compact optical support \(|k|\le1/L\) makes the raw square mean real analytic in the two-dimensional pose. Exact equality on an open patch extends everywhere. The known square Fourier factor is nonzero near zero, and, for exact data, can be divided off its other zero lines using the dense nonzero set and continuity. This is not a stable division at a noise-amplifying sinc zero. Only the central pre-square frequencies are needed for the recovery that follows.

Fix a unit ray direction \(v\), signed parameter \(t\), and \(\Phi_s(t)=\widehat f_s(tv)\), entire in \(t\) and uniformly bounded on compact complex sets by the common spatial support. Define
\[
 h(z)=1-\frac4\pi\int_0^z\sqrt{1-\zeta^2}\,d\zeta,\qquad h(-z)=2-h(z)
\]
on the two-slit domain with branch positive at zero. Let \(G_j(t)=\int s^j\Phi_s(t)d\nu(s)\). The two actual real signed-frequency intervals give analytic central germs
\[
 \widetilde F^\pm(t)=\int [h(\pm ts)+\rho^2h(\pm ts/\rho)-2\rho^2]\Phi_s(t)\,d\nu(s).
\]
Both use the **same** analytic source factor in the common signed variable; the overlap is saturated near DC. Their average divided by \(1-\rho^2\) is \(G_0\). Thus the positive analytic summed-clear germ
\[
 {\cal U}(z)=\widetilde F^+(z)+2\rho^2G_0(z)
             =\int [h(zs)+\rho^2h(zs/\rho)]\Phi_s(z)\,d\nu(s)
\]
is known. It continues into both open right quadrants. For \(a\ge0\),
\[
 [h(a+i0)+h(a-i0)]/2=H_c(a).
\]
For \(a<1\) this is the physical clear formula. At the threshold both limits vanish; thereafter the two primitive derivatives are opposite imaginary values, so their average is zero. The primitive is bounded on bounded slit-side regions. Compact source transforms and dominated convergence therefore give the physical summed clear field
\[
 [ {\cal U}(t+i0)+{\cal U}(t-i0)]/2=
 \int[H_c(ts)+\rho^2H_c(ts/\rho)]\Phi_s(t)d\nu(s),\quad t>0.
\]
The two limits are averaged, **not** one real part of the complex source field. Repeat with the reflected ray for negative frequencies.

Now \(\rho U<L\) makes \((\rho/L,1/U)\) nonempty. On this inferred physical clear field, every inner term is zero and every outer term active. Its restriction determines the positive outer analytic germ \(Y_o^+\) by continuation in \(|t|<1/U\), and the negative counterpart follows analogously. The original signed clear sums then supply both inner germs \(Y_i^\pm\) after subtracting outer and dividing by \(\rho^2\); the inner germs do not include that coefficient. The hidden collar is synthesized from exact data, not an additional measured spatial or spectral label.

Let \(J_o=(Y_o^+-Y_o^-)/2\), \(J_i=(Y_i^+-Y_i^-)/2\). The clear odd coefficients give
\[
 J_i-\rho^{-1}J_o=c_3t^3G_3(t)+c_5t^5G_5(t)+O(t^7),\quad
 c_3=\frac{2}{3\pi}(\rho^{-3}-\rho^{-1}),\quad
 c_5=\frac{1}{10\pi}(\rho^{-5}-\rho^{-1}).
\]
The remainder is analytic; \(c_3\ne0\). Divide by \(c_3t^3\) and subtract the known quadratic correction \((c_5/c_3)t^2G_5(0)\), with \(G_5(0)=\int s^5d\nu\) from conditional unit mass. The first two derivatives now give the selected weighted directional first and raw second moments (with factors \(-i,-1\)). Apply this to the axes and unit diagonal, multiply by \(A\), and centralize once. This proves strict-separation identification. It does not classify the logarithmic spectral row.

### 3.2 Strict overlap: a genuine compact positive null

For \(\rho U>L\), take disjoint compact interior intervals \(I\Subset(L,\rho U)\) and \(I/\rho\) in the admitted band. The high interval is parametrized by reciprocal cutoff \(s/\rho\) with Jacobian \(ds/\rho\). Put \(w=|k|^2,\ w_j=w/\rho^{2j}\); define \(H_j(s,w)=H_c(\sqrt w\,s/\rho^j)\) and \(C_j(s,w)=C_\rho(\sqrt w\,s/\rho^j)\). A two-component signed spectral perturbation must kill the five actual rows
\[
 (H_0,0),\quad(0,H_2),\quad(\rho^2 H_1,H_1),\quad(C_0,0),\quad(0,C_1).
\]
These suffice for annulled total annular response, jointly cancelling the shared middle clear component rather than separately assuming it observed.

Use the six derivative columns \(D_s,D_s^2,D_s^3\) in the two components. On active nonconstant branches, divide each row by its own first scalar derivative (retaining the shared component factors). Its derivative row is \((1,R,D_sR+R^2)\), where
\[
 R_{c,j}=-\frac{w_j s}{1-w_j s^2},\qquad
 R_{x,j}=-s^{-1}-\frac{w_js}{u^2-w_js^2}+\frac{w_js}{w_js^2-\ell^2}.
\]
Call the rational five-by-six table \(\mathcal R\). Let
\[
 E=s\prod_{j=0}^2(1-w_js^2)
       \prod_{j=0}^1(1-w_js^2/\ell^2)(1-w_js^2/u^2).
\]
Retain all literal factors even when edge positions coincide. Each table entry has denominator dividing \(E^2\). The signed column cofactors \(c_j=(-1)^{6+j}\det\mathcal R_{\widehat j}\), after multiplication by \(E^{10}\), are polynomials. At \(w=0\) the three clear rows span at most two slope rows, so every five-row minor vanishes; the common \(w\) factor is removable algebraically. Use coefficients \(P_j=E^3(E^{10}c_j/w)\) for a vector differential operator \(P_w\) with no zeroth derivative.

Cofactors kill all active rows; constant pieces are killed by derivative order. At every true transition the transfer and first derivative are continuous and bounded; second and third off-edge derivatives are \(O(\delta^{-1/2})\), \(O(\delta^{-3/2})\) at distance \(\delta\). Each \(P_j\) has at least a cubic edge zero, so all boundary products against a compact test vanish, and volume integrals are integrable up to the edge. Thus the annihilation holds weakly on the true physical clipped rows, including coincident edges.

Here an exact DC computation matters. Scale branch rows near zero to derivative jets of primitives \(s-w_js^3/6+O(w^2)\) and \(\log s+O(w)\). The product of scale factors at \(w=0\) is \(s^{-2}\). Subtract \(\rho^2\) times row one and row two from shared row three, then divide by the removable \(w\). The five limiting row primitives are
\[
 (s,0),\quad(0,s),\quad
 -\frac{1-\rho^2}{6}s^3(1,-\rho^{-4}),\quad
 (\log s,0),\quad(0,\log s).
\]
Append the target row \(h_*=A s^3(1,\rho^{-3})\), since the high Jacobian will be carried by the signed amplitudes. In each component the derivative-jet determinant of \(s,\log s,s^3\) is \(-18/s^2\). Restoring the stated cofactor signs, cleared powers and row scalars gives the exact contraction
\[
 P_0 h_*=54 A(1-\rho^2)(\rho^{-3}+\rho^{-4})s^{11}>0.
\]
Choose a nonzero nonnegative smooth compact spectral test \(b\) in \(I\), and take the two real formal adjoints \(f=P_{1,w}^{\,t}b,\ g=P_{2,w}^{\,t}b\). They are polynomial in \(w\), with smooth compact spectral coefficients. Both optical cancellation and nonzero cubic pairing follow by transpose.

Finally use a real even compact unit spatial bump \(\chi\) in the common strictly positive reserve; let \(T=\partial_1^2-\partial_2^2\). The actual conditional signed Fourier increments are \(\widehat{T\chi}(k) f(s,w)/q\) on \(I\), and \(\widehat{T\chi}(k)\rho\,g(\rho s,w)/q\) on \(I/\rho\), zero elsewhere. The factor \(\rho\) cancels the true second-interval Jacobian. Every polynomial power \(w^j\) is the finite real spatial derivative \((-\Delta_x)^j\). Thus this is a bounded compact signed spatial increment, not a separately assigned spectrum of unphysical perturbations. Each color's mass and first moment are unchanged. Opposite sufficiently small amplitudes added to the common positive baseline give unit nonnegative conditional densities. Only the zeroth \(w\) coefficient contributes to the raw second moment, and \(\int xx^T T\chi\,dx=2\operatorname{diag}(1,-1)\). The true target covariance changes trace-freely, at fixed centroid and trace. Complete actual optical and square fields agree. Two positive nonproportional tensors give distinct physical shear under the selected isotropic pullbacks. The proof needs strict overlap and does not infer equality-case behavior by a limit.

### 3.3 Contact: boundary flux without endpoint atoms

At \(\rho U=L\), the interior construction has no available interval \(I\). We instead use an independently verified fourth-order scalar weak spectral operator. For \(z=r^2\), \(r=|k|\), set
\[
 g_o=\sqrt{1-zs^2},\quad g_i=\sqrt{1-zs^2/\rho^2},\quad
 g_x=s^{-1}\sqrt{(1-zs^2/\ell^2)(1-zs^2/u^2)} .
\]
The actual active transfer derivative is a scalar combination of these branches; inactive pieces are constant. The known annihilator \(\mathcal L_{\rho,z}=\sum_{j=1}^4 c_j(s,z)D_s^j\) is obtained from their normalized Wronskian with a fourth test column and orders zero through three, after clearing the rational denominators, removing the common algebraic \(z\) factor of the two clear columns, multiplying by the fifth powers of all literal edge factors, and composing with \(D_s\). One common uniform denominator choice is \(s^{12}\prod_{e'\in(1,\rho,\ell,u)}(1-zs^2/e'^2)^{12}\). The literal fifth-order factors annihilate residual distributions supported at the actual transitions; none of these operations divides by a physical transition value in the final operator. At DC the reduced Wronskian columns span \(1,s^2,s^{-1}\). Hence \(\ker\mathcal L_{\rho,0}=\operatorname{span}(1,s,s^3,\log s)\), with \(c_4(s,0)\ne0\). See the separately reviewed detailed operator and endpoint proof.

For \(a=o,i\), let \(M_{a,x}\psi\) be the three-column Wronskian of \(g_a,g_x,\psi\), with derivative orders zero through two, divided by \(g_ag_x\). The resulting coefficients are rational in \(s,z\), regular at \(z=0\), and kill the indicated branches. At zero, \(M_0=-s^{-1}D_s^2-2s^{-2}D_s\). Write
\[
 zA_\rho(z)=(M_{i,x}g_o/g_o)|_U,\quad
 zB_\rho(z)=(M_{o,x}g_i/g_i)|_L.
\]
Both DC divisions are removable. With \(D_\rho=\rho^{-2}-1>0\), the values are \(A_\rho(0)=-3D_\rho/U,\ B_\rho(0)=3D_\rho/L\). Define endpoint rows
\[
 {\mathsf B}_U(f)=B_\rho(z)(M_{i,x}D_sf)|_U,\quad
 {\mathsf B}_L(f)=(A_\rho(z)/\rho)(M_{o,x}D_sf)|_L.
\]
For the actual transfer, away from a finite exceptional frequency set, they retain only the endpoint clear derivatives and satisfy
\[
 {\mathsf B}_U(H_\rho)=-C z A_\rho B_\rho\sqrt{[1-U^2z]_+},\quad
 {\mathsf B}_L(H_\rho)=-C z A_\rho B_\rho\sqrt{[1-(L/\rho)^2z]_+},
 \quad C=4r/[\pi(1-\rho^2)] .
\]
Since \(U=L/\rho\), both the **physical roots and clipping flags** coincide. But their smooth DC target values differ:
\[
 {\mathsf B}_U(s^3)|_0=-54D_\rho/(UL),\qquad
 {\mathsf B}_L(s^3)|_0=54D_\rho/(\rho UL).
\]

For the formal adjoint, the Green concomitant is
\[
 {\mathsf C}_{\rho,z}(f,b)
 =\sum_{j=1}^4\sum_{k=0}^{j-1}(-1)^kD_s^k(c_j b)D_s^{j-1-k}f,\quad
 \int b\mathcal L f-\int f\mathcal L^* b
 =[{\mathsf C}_{\rho,z}(f,b)]_L^U.
\]
Its endpoint coefficients on \(f''',f'',f',f\) are triangular functions of the corresponding \(b,b',b'',b'''\), with diagonals \(c_4,-c_4,c_4,-c_4\). Prescribing the rows \({\mathsf B}_U,{\mathsf B}_L\) yields eight rational endpoint jets regular at DC. Multiply by one common real polynomial clearing all denominators, normalized to one at DC, and use degree-at-most-seven two-endpoint Hermite interpolation in \(s\) coefficientwise in \(z\). The resulting adjoint \(F=\mathcal L^*b=\sum_jz^j f_j(s)\) is a regular bounded polynomial spectral multiplier on the closed band, not a distribution supported at endpoints.

The weak interior identity and matched optical boundary flux give \(\int_L^U H_\rho(rs)F(s,r^2)ds=0\) away from the finite exceptional set, and everywhere by continuity. At DC, \(\mathcal L_{\rho,0}s^3=0\), while the Green boundary difference gives
\[
 \int_L^U s^3 f_0(s)ds=54D_\rho(1+\rho^{-1})/(UL)>0 .
\]
Lift this adjoint as \(q^{-1}\sum_j f_j(s)(-\Delta_x)^jT\chi\) with the same compact positive baseline prescription. The sources remain unit mass and centered, their whole optical fields agree, and their selected covariances differ at fixed trace. This proves the contact alias **without** an endpoint atom and completes the exact iff. The full-band positive endpoint perturbation reserve is substantive; the restricted result in Appendix A addresses a different prior.

For the fixed example \([L,U]=[1,3]\), \(\tau=s^3/10\), the known operators \(\rho=1/4,1/3,1/2\) display strict separation, touching and overlap, respectively. These are three separate within-operator statements, not an assertion that different pupils produce identical data.

## 4. Theorem 2: moving-source lower near contact at every fixed finite order

**Statement.** Keep the fixed broad prior of §2 with \([L,U]=[1,3]\), known common \(\rho=1/3-e\) and \(e>0\) small. Assume positive selected covariance/isotropy pullback reserve, a fixed bounded registered pose set, and common fresh causal acquisition kernels with true science incidence cap \(N_s\), including MISS. For each integer \(m\ge1\) specified once independently of \(e\), there are physical admissible sources depending on \(\rho\), with true selected shear difference at least \(\Delta_m>0\) and a finite \(B_m\), both independent of small \(e\), such that
\[
 \mathcal R_{\rm causal}(N_s,e)
 \ \ge\ \frac{\Delta_m}{2\sqrt2}\exp[-B_m N_s e^{2m}/2].
\]
The notation denotes the worst-case norm-RMSE lower applicable to every estimator and every such common policy. Constants may depend on \(m\). A separately paid point record adds zero information only with identical conditional kernels in both worlds. Its true incidents count against a separate or total finite cap. If only the total cap is known, use it in place of the science cap \(N_s\).

**Proof.** Use the annular endpoint rows and the same one-sided uniformly rational operator construction from §3.3 with \(\rho\) in a compact neighborhood of \(L/U\). They retain their displayed clipped-root interpretation even off contact. Denominator clearing here includes the product \(A_\rho B_\rho\) and the endpoint jet denominators, all regular at zero, so a fixed normalized polynomial \(E_\rho(z)\) with bounded smooth coefficients is available for each fixed-order construction.

Define
\[
 X=1-U^2z,\quad D=z[(L/\rho)^2-U^2]\ge0,\quad
 a_j=\binom{2j}{j}/4^j,\quad
 P_U=X^m,\quad P_L=\sum_{j=0}^{m-1}a_jD^jX^{m-j}.
\]
Both multipliers equal one at \(z=0\). Prescribe \(P_U{\mathsf B}_U,P_L{\mathsf B}_L\) instead of the old Green rows. Their new endpoint residual is
\[
 R_{\rho,m}(z)=X^m\sqrt{[X]_+}-P_L\sqrt{[X-D]_+}.
\]
On the actual compact optical support \(0\le z\le L^{-2}\), \(0\le D\le C'e\) uniformly for small \(e=L/U-\rho\). For \(X\le0\) both roots vanish. For \(0<X\le2D\) the two polynomials are \(O_m(D^m)\) and roots \(O(\sqrt D)\), including the one-active gap. For \(X>2D\) put \(t=D/X<1/2\); the residual becomes \(X^{m+1/2}[1-\sqrt{1-t}\sum_{j<m}a_jt^j]\). The omitted binomial tail is bounded by \(2t^m\), giving at most \(2D^m\sqrt X\le2D^m\). Thus the physical residual is uniformly \(O_m(e^m)\), through the two moving cutoffs. This is not a Taylor bound that excludes the moving edge.

The cleared Green interpolation gives a polynomial \(b_{\rho,m}\) of \(s\)-degree at most seven and finite \(z\)-degree, with smooth bounded \(\rho\)-coefficients for this fixed \(m\). The adjoint \(F_{\rho,m}\) then satisfies the actual identity
\[
 \int H_\rho(rs)F_{\rho,m}(s,r^2)ds
 =\frac{4r}{\pi(1-\rho^2)}r^2(E_\rho A_\rho B_\rho)(r^2)R_{\rho,m}(r^2).
\]
The normalized polynomial product on the right is bounded on common compact support. The identity extends to exceptional frequencies by continuity. The cubic pairing remains \(54(\rho^{-2}-1)(1+\rho^{-1})/(UL)\), since each endpoint multiplier and the clearing have DC value one. The finite real compact derivative lift thus has uniformly bounded amplitude for each chosen \(m\), with fixed spatial support and zero conditional mass/centroid increments. Choose one sufficiently small positive amplitude, depending on \(m\) but not on \(e\), to retain positive normalized sources and the fixed support and selected tensor reserves. Their actual shear gap is bounded below by \(\Delta_m\) near contact. Their true whole pre-square Fourier difference is \(O_m(e^m)\) on fixed support and zero elsewhere. Actual square HIT difference has the same bound uniformly by absolute Fourier inversion with bounded square factor; MISS is its negative.

The actual annular intensity for each color is nonnegative, normalized and not identically zero, with analytic spatial response, so every finite positive-area square has strictly positive hit probability and strictly positive complement. Compact source positions, admitted band, compact near-contact pupil range and bounded pose closure give one common positive floor for both categories by continuity. Therefore conditional Bernoulli KL for this pair is \(O_m(e^{2m})\) per science incidence. The likelihood chain uses the same action kernel at a shared history and the actual two category probabilities; a stopped history can be padded by a deterministic terminal symbol under the cap. Total divergence is at most \(B_mN_s e^{2m}\); an identical conditional reference kernel contributes zero. Integrating the pointwise sum-of-squared-losses bound over the common submeasure gives worst RMSE at least \(\Delta_m/2\sqrt{1-\mathrm{TV}}\), hence the displayed exponential form: affinity \(a\ge\exp(-D_{\rm KL}/2)\) by Jensen, \(\mathrm{TV}\le\sqrt{1-a^2}\) by Cauchy–Schwarz, and \(1-\mathrm{TV}\ge\exp(-D_{\rm KL})/2\).

**Corollary (necessary closing-gap scale).** If \(e_n\to0\) and uniform worst-case selected-shear error tends to zero, then \(N_{s,n}e_n^{2m}\to\infty\) for every fixed \(m\). Otherwise one fixed-order bound rules out consistency on a subsequence. For \(N_{s,n}\to\infty\) this is equivalent to
\[
 \log(1/e_n)=o(\log N_{s,n}).
\]
Indeed a subsequence with positive lower ratio violates one fixed sufficiently large \(m\); the little-o condition gives \(\log N_s-2m\log(1/e)\to\infty\) for each separately fixed \(m\). All fixed polynomial count schedules in reciprocal gap are therefore insufficient for this uniform risk objective. This result makes no choice of \(m(e)\) and supplies no positive gap constant uniform over order. The following independently audited strengthening quantifies the cost of increasing the order, without assuming a fixed target separation.

### 4.1 Uniform order cost and an explicit joint count-gap lower

**Additional statement.** In precisely the same broad benchmark, there exist sufficiently small fixed \(0<\alpha_0\le1\), sufficiently large fixed \(A_*\ge1\), and fixed integer \(K_*\ge 2M_0+2\), where \(M_0\) is defined in the proof. Set \(\alpha_m=\alpha_0 A_*^{-m}/[(2m+K_*)!]^2\). The separately audited uniform-order construction yields actual positive sources in that one prior simultaneously for all \(m\ge1\) and small \(e\), with gap at least \(c\alpha_m\), raw difference at most \(C\alpha_m(B_0e)^m\) and
\[
 \mathcal R_{\rm causal}(N_s,e)\ge c\alpha_m\exp[-C N_s\alpha_m^2(B_0e)^{2m}].
\]
All constants are independent of \(m,N_s,e\) after fixed choices. For \(G=\log[1/(B_0e)]\ge1\), choosing the deterministic \(m=\max(1,\lceil\log(N_s+1)/(2G)\rceil)\) is now legitimate and gives
\[
 \mathcal R_{\rm causal}(N_s,e)\ge c'\exp\{-C'[1+\log(N_s+1)/G]\log[2+\log(N_s+1)/G]\}.
\]
This is a conservative explicit lower, not a common positive target contrast at increasing orders, a matching rate, or a practical count.

**Proof.** Solve the two endpoint rows separately, \(({\mathsf B}_U,0),(0,{\mathsf B}_L)\), with one fixed literal denominator clearing \(E_\rho\), including both endpoint jet sets and the product \(A_\rho B_\rho\). Their Hermite and adjoint outputs are two fixed polynomials \(F^U_\rho,F^L_\rho\) of \(z\)-degree at most \(M_0\), smooth bounded coefficients for the compact pupil/reciprocal-support domain. Since \(P_{U,m},P_{L,m}\) are independent of \(s\), the Green solve, interpolation and adjoint are linear over their polynomial ring:
\[
 F_{\rho,m}=P_{U,m}F^U_\rho+P_{L,m}F^L_\rho .
\]
Degree in \(z\) is at most \(M_0+m\). The sum of sup norms of polynomial coefficients is submultiplicative; the two \(P\) norms are bounded by \(K_0^m,mK_0^m\) for one fixed \(K_0\). Thus the coefficient norm of \(F_{\rho,m}\) is at most \(C_FK_F^m\), with no growing interpolation inverse or denominator.

Choose one fixed product of normalized scaled bumps \(b(t)=\exp[-1/(1-t^2)]\) for \(|t|<1\), zero outside, inside the spatial positive reserve. For \(d_t=1-t^2\), the disk \(|w-t|\le d_t/8\) gives \(\Re[(1-w^2)^{-1}]\ge3/(8d_t)\); Cauchy then gives \(k!(8/d_t)^k e^{-3/(8d_t)}\). Maximization in \(d_t\) and \(k!\ge(k/\mathrm e)^k\) give the Gevrey-2 bound \(\|\partial^\nu\chi\|_\infty\le C_x^0 C_x^{|\nu|}(|\nu|!)^2\), including smooth zero extension. The real derivative lift of order \(2j+2\) has sum of absolute monomial coefficients at most \(2^{j+1}\). Therefore its unscaled sup norm is at most \(C_* A_*^m[(2m+K_*)!]^2\) (increase fixed constants if needed). One sufficiently small fixed \(\alpha_0\) makes the specified amplitudes \(\alpha_m\) actually feasible simultaneously in the same positive compact baseline and tensor/pullback reserve. The DC cubic pairing is independent of \(m\) and bounded above and below near contact, so the two tensors are \(\sigma_0 I\pm \lambda_{\rho,m}\operatorname{diag}(1,-1)\) with \(\lambda_{\rho,m}=2\alpha_m I_\rho/10,\ I_\rho=54(\rho^{-2}-1)(1+\rho^{-1})/(UL)\). Their selected shear gap is at least \(c\alpha_m\).

The clipped-root estimate of §4 has explicit uniform constants: for \(0<X\le2D\) the polynomial sum is at most \(3\cdot2^mD^m\); for \(X>2D\) the binomial bound is \(2D^m\sqrt X\). With \(D\le C_D e\le1\), \(|R|\le C_R(B_0 e)^m\) simultaneously, including the actual moving gap. The unchanged fixed Green and Fourier factors thus give actual raw difference \(O(\alpha_m(B_0e)^m)\) and the same positive category floors, so the causal KL and two-world RMSE bound are uniform. Selecting the displayed order gives \(N_s(B_0 e)^{2m}\le1\); the elementary upper estimate on the factorial gives \(\alpha_m\ge c_1\exp[-C_1(m+1)\log(m+2)]\). This yields the explicit joint bound. The target gap shrinks with order; the fixed-order consistency corollary remains the appropriate qualitative necessity. A separately fixed finite spectral derivative cap affects only the fixed banks; a finite spatial derivative cap increases the factorial offset by its derivative order. With strict baseline room reduce \(\alpha_0\) once. No general infinite-order envelope is covered.

**Contrast with the earlier stationary-pair theorem.** Holding one touching hard pair fixed while moving only the known operator produces a raw \(O(e)\) contrast by normalized pupil overlap continuity and true-count KL \(O(N_s e^2)\). The fixed contact-null derivative obstruction shows that a fixed differing-target contact-null pair cannot also have vanishing first derivative of the full pose law. The moving-source pairs above alter admissible conditional profiles with the known operator, preserving the same prior and target while cancelling that discrepancy; no contradiction or transfer from a simple fixed-pair testing scale to uniform estimation follows.

## 5. Theorem 3: a separate conservative sufficient iid upper

**Statement.** With the same benchmark \([1,3]\), known \(\rho\in[1/4,1/3)\), gap \(e=1/3-\rho\), pitch-one square, common bounded spatial supports and positive selected tensor reserve, use a fixed bounded open fitting square and qualified iid uniform real pose design. Let \(\delta\) be the sup difference of two admitted actual mean fields on that square, \(B=\log(1/\delta)\). There are prior-dependent \(C,c>0\), uniform in the gap range for sufficiently small \(\delta\), with deterministic target comparison
\[
 \|\Delta g_\tau\|\le C\exp[-c e^{3/2} B/\log B].
\]
The same form bounds covariance difference up to fixed constants; physical shear requires its selected intrinsic-isotropy premise. For actual iid science count \(n\), all true incidents charged, a measurable admitted fit gives for sufficiently large \(n\)
\[
 \mathcal R_{\rm iid}(n,e)\le C\exp[-c e^{3/2}\log n/\log\log n]+D_g/n .
\]
Here \(D_g\) bounds admitted shear diameter. Thus \(e_n^{3/2}\log n/\log\log n\to\infty\) is sufficient. No optimality, matching scale, unknown-operator or practical exposure claim is made.

**Proof dependency and improved steps.** The already audited guarded raw-field estimate uses compact optical support and uniform local spectral holomorphy on fixed nonzero guarded central signed intervals, away from all moving edges. With the actual square factor nonzero there, it bounds the central Fourier difference by \(C\exp[-cD]\), \(D=B/\log B\). These moving-flat-top analysis windows are not acquired observations. Scale-invariant segment interpolation and the summed-clear algebra of §3.1 give both central signed summed-clear germs with this bound. A fixed-length horizontal chain gives the same form on radius-\(y_0/4\) disks centered at \(x_e\pm i y_0\), for fixed \(y_0>0\) and \(x_e=t_c-e/2,t_c=1/3\). Both branches have a common uniform bound \(M\) on bounded portions of their half-planes. The new complex local collar avoids the old approximation to the real lips.

Use a tangent disk of radius \(y_0\) around \(x_e+i y_0\), wholly in the upper half-plane in its open interior. Set \(h=c_h e\) with fixed \(c_h=\min(1/16, y_0/(2(1/12)))>0\). The radius-\(h/4\) disk centered at \(x_e+i h\) is contained in the concentric disk of radius \(y_0-3h/4\). Three-circle to an outer radius tending to \(y_0\) has exponent at least \(3h/(4y_0\log4)\), and hence transfers \(M\exp[-cD]\) to \(M\exp[-c_1eD]\). Reflect the construction for the lower branch.

All positive outer branch points are at or above \(t_c\) and all positive inner points at or below \(\rho=t_c-e\). Thus the open local disk \(\mathcal K_e=\{|z-x_e|<e/2\}\) contains no branch point of any color. Each upper and lower primitive extends into this disk by choosing the zero-free analytic square-root derivative that matches its branch at \(x_e\pm i h\), then integrating. Its magnitude stays bounded uniformly: the matching value has the fixed compact half-plane bound and the derivative is bounded by the compact-region bound on \((4/\pi)\gamma\sqrt{1-\gamma^2 z^2}\) with \(\gamma=s\) or \(s/\rho\le12\). The choices are measurable in color and integration preserves holomorphy by compact domination. On the real diameter of \(\mathcal K_e\), the two physical lips average to the outer field, with the inactive inner terms opposite imaginary values multiplying the same complex source factor. By uniqueness the **arithmetic average of the two local analytic lifts** equals the holomorphic outer branch throughout this disk. Three-circle for each lift with center \(x_e\pm ih\), radii \(h/4,3e/16,e/4\), all within \(\mathcal K_e\), gives exponent \(\log(4/3)/\log(1/c_h)>0\) and transfers the bound to \(|z-x_e|\le e/8\). Their average has discrepancy \(M\exp[-c_2 eD]\). Repeat with reflected signed ray and source factor. Neither one real part nor a continuation across a branch point is being treated as measured data.

The independently audited slit-conformal step of the previous square-root-gap upper transports any relative smallness \(u\) on this \(e/8\) disk to a fixed central disk with exponent \(c\sqrt e\). For completeness:
Let \(Z(w)=2t_c w/(1+w^2)\) and \(\mathcal D=\{|w-1/4|<3/4\}\). Its closure avoids \(\pm i\), and it lies in the unit disk. In its interior \(Z\) maps into a bounded part of the two-slit outer-branch domain because
\[
 \operatorname{Im}Z(w)=2t_c(1-|w|^2)\operatorname{Im}w/|1+w^2|^2,
\]
and real \(w\in(-1,1)\) maps to \((-t_c,t_c)\). Thus \(f(w)=\Delta Y_o^+(Z(w))\) is uniformly bounded and holomorphic throughout \(\mathcal D\). Let \(w_e\in(0,1)\) solve \(Z(w_e)=x_e\), \(b_e=1-w_e\). Exactly,
\[
 b_e^2=\frac{e}{2t_c}(1+w_e^2),\qquad \sqrt{e/(2t_c)}\le b_e\le\sqrt{e/t_c}\le1/2 .
\]
The disk \(|w-w_e|\le b_e/100\) lies inside \(\mathcal D\), and there \(|Z'(w)|\le6t_c b_e\), so its image lies inside \(|t-x_e|<e/8\). Normalize \(\xi=(w-1/4)/(3/4)\), \(v_e=1-4b_e/3\), then apply the disk automorphism \(\zeta=(\xi-v_e)/(1-v_e\xi)\). The inverse image of \(|\zeta|\le1/256\) lies inside that small \(w\)-disk, since \(|\xi-v_e|\le 2(1-v_e)/255<(1-v_e)/100\). Thus it has the same \(M'\exp[-c_1eD]\) bound, and the whole unit disk has bound \(M'\).

Points \(|t|\le t_c/16\) map back by \(w=t/(t_c+\sqrt{t_c^2-t^2})\) with \(|w|\le1/16\), so \(|\xi|\le1/2\). Then the identity
\[
 1-|\zeta|^2=\frac{(1-v_e^2)(1-|\xi|^2)}{|1-v_e\xi|^2}
             \ge 4b_e/9
\]
gives \(1-|\zeta|\ge2b_e/9\). Hadamard three-circle from the fixed inner radius \(1/256\) to an outer radius tending to one yields exponent at least \(2b_e/(9\log256)\), or the stronger inner bound when already inside the inner disk. Consequently the fixed central outer disk has discrepancy at most \(M'\exp[-c_2e^{3/2}D]\). No analyticity through the slit tip or extra complex-frequency measurement is assumed. Repeat in the negative signed direction.

Intersect with the fixed central signed-germ disk. The bounded known inner extraction and cubic contrast of §3.1, with fixed unit-mass correction, fixed Cauchy order, axes and diagonal and one centralization, preserve this exponent. The positive tensor reserve gives a uniform Lipschitz selected shear map. This proves the deterministic comparison.

In the actual iid experiment, the held raw-square histogram has a uniform sup radius \(r_n=C(\log n/n)^{1/4}\) on its fitting square with failure at most \(n^{-2}\), using the uniform spatial Lipschitz bound from compact optical bandwidth. For each finite bin-count vector choose a measurable admitted approximate fit at the same supplied \(\rho\); the truth is feasible, so its actual mean difference is at most \(3r_n\) on the good event after allowing fit tolerance. Apply the deterministic comparison to actual admitted means, not directly to analytic continuation of a noisy histogram. Then \(B_n/\log B_n\ge c_3\log n/\log\log n\) for large \(n\), \(B_n=\log(1/(3r_n))\); exceptional RMSE is at most \(D_g/n\). This yields the stated true-count bound. Both theorem and proof require the fixed qualified real pose design and exact common calibration.

**Interpretation.** This strictly improves the earlier conservative \(e^7\log\log n\) and \(\sqrt e\,\log\log n\) sufficient conditions while using exactly their actual iid experiment. At each fixed positive gap the new upper is subpower in count (faster than every fixed logarithmic inverse power); it remains far from the necessary scale and the explicit joint lower of Theorem 2. The lower permits bounded fresh causal policies; this upper exhibits one fixed iid policy. Neither proves minimax sharpness, ranks causal versus iid acquisition, or suggests a numerical dose.

## Appendix A. Touching support and restricted actual endpoint information

The broad source prior is essential. With \(\rho U=L\), known positive normalized \(q\) smooth on one-sided endpoint neighborhoods, take the narrower prior in which for **every compared pair** the actual post-shear/pre-phase conditional difference is \(C^\infty\) in spatial signed-measure total-variation norm near both endpoints, with all one-sided spectral derivatives (including order zero) equal to zero there. It may be merely measurable away from those neighborhoods. This is supplied prior information, not a finite number of measured color samples. The selected \(\tau=A s^3\) uses the known \(A=(\int q s^3)^{-1}\).

Equal actual square law gives both central annular difference germs. Their sum eliminates the mixed constant through the unweighted-source row, leaving zero signed clear-sum germs. On changing variable \(v=s/\rho\) in the inner term their common effective integrand is
\[
 E(v,t)=
 \begin{cases}
   q(v)\,[\widehat f_v(tv_0)-\widehat f'_v(tv_0)],& L\le v<U,\\
   \rho^3 q(\rho v)\,[\widehat f_{\rho v}(tv_0)-\widehat f'_{\rho v}(tv_0)],&U<v\le U/\rho,
 \end{cases}
\]
where \(v_0\) is a fixed spatial unit ray direction. The \(\rho^3\) incorporates the actual optical coefficient and Jacobian. The two signed central nulls are \(\int h(\pm tv)E(v,t)dv=0\). The pairwise endpoint TV equality to all orders makes the effective difference flat at \(v=U\) from both sides. The inherited [signed-cut separation lemma, standalone §2](../../../manuscripts/CORE_ALL_ORDER_FLAT_CONTACT_FULL_PROOF_CANDIDATE.md) ([audit](../../../reviews/general/editorial/foundations/CORE_ALL_ORDER_FLAT_CONTACT_FULL_PROOF_CANDIDATE_INDEPENDENT_AUDIT.md)) applies: bounded integrable entire ray dependence, two actual signed nulls and flat local contact give separate central nulls of the two halves. Its proof uses the spectral primitive, two physical boundary lips, a removable threshold quotient and the opposite signed cut normalization; no positive effective profile or real-valued ray assumption is needed. After returning to the separate inner/outer coordinates, the corrected cubic jet from §3.1 gives equality of selected first and raw second tensors and covariance. This is qualitative pairwise exact identification, not a uniform rate.

By contrast, for every prescribed **finite** \(M\ge0\), with smooth positive \(q\) and a strict smooth centered baseline, the broad touching proof can be made to agree with that baseline in all actual endpoint TV jets through order \(M\). Reserve the Green jets \(b^{(j)}\), \(j\le3\), which fix the flux. Write \(F=\mathcal L^*b=\sum_{j=0}^4 d_j(s,z)b^{(j)}\), \(d_4=c_4\). At each endpoint \(a\), impose \(D_s^kF(a,z)=0\), \(0\le k\le M\). The recursion for \(b^{(k+4)}\) is triangular with leading \(c_4(a,z)\); its rational endpoint jets are regular at zero. Multiply all jets by one normalized polynomial clearing, and interpolate \(b\) to endpoint order \(M+4\), degree at most \(2M+9\) in \(s\). The prescribed boundaries preserve cancellation of the physical fields and the nonzero cubic DC pairing, while the **actual adjoint output** has zero jets through \(M\). Compact spatial lifting and multiplying by \(1/q\) preserve those zero jets; a sufficiently small opposite amplitude makes a positive same-law pair, even under additional fixed finite derivative bounds with strict baseline slack. Amplitude and gap may depend on \(M\). This is not a claim for arbitrary endpoint tables, a fixed infinite-order norm, or simultaneous all-order equality. It explains why merely having smooth profiles or finitely many matching actual endpoint jets is not the all-order prior.

Sources: the independently reviewed [flat endpoint restriction](SCIENCE_ANNULAR_TOUCHING_FLAT_ENDPOINT_RESTRICTED_CUBIC_RECOVERY.md) and [finite actual endpoint jet alias](SCIENCE_ANNULAR_TOUCHING_FIXED_FINITE_ENDPOINT_JET_CUBIC_ALIAS.md). The two results concern a finer exact prior, not noisy thresholds; neither changes the broad touching statement.

## Appendix B. Known common achromatic convolution

Let \(K\) be a fixed known normalized nonnegative achromatic spatial convolution probability measure, independent of spectral label and source, common to both worlds. Its characteristic multiplier \(B_K(k)\) is continuous and nonzero on some neighborhood of DC because \(B_K(0)=1\), although it may vanish elsewhere. Keep actual registered square, stipulated incidence plane and unit flux:
\[
 \widehat Y^{K}_{\rho,f}(k)=\widehat{\mathbf1_Q}(k)B_K(k)F_{\rho,f}(k).
\]
The bandlimited actual mean remains analytic in pose. Equality on the open pose patch therefore gives equality everywhere and, by division of the known nonzero near-DC factors, the original central annular germs. Those germs suffice for the hidden clear-sum proof even if the extra blur removes the real optical collar. In the opposite direction, the positive same-law contact and overlap sources already have equal entire original intensity, and a common convolution preserves that equality. Thus the **same exact cubic threshold** holds under this known extra common blur, with all original prior and target-isotropy qualifications.

A fixed probability convolution contracts an already certified uniform all-pose raw HIT difference. To reuse a causal near-contact count lower, independently ensure both actual blurred HIT and MISS floors on the same bounded pose closure: each shifted normalized intensity has positive capture and complement; averaging over the same known \(K\) preserves positivity; compact continuity then gives a floor. Only with those guards and common fresh conditional acquisition laws can the earlier type of count lower transfer, not its original numerical constants. There is no finite-count upper transfer here, because its guarded analytic input would require a separate quantitative check. In particular no unknown blur, source-dependent color variation, shared frame noise, general whole-field equivalence or instrument effect follows. See [known common achromatic blur invariance](SCIENCE_ANNULAR_CUBIC_THRESHOLD_KNOWN_ACHROMATIC_BLUR_INVARIANCE.md).

## 6. Discussion, proof record and remaining validation requirements

Strict separation makes one target exactly observable; the two positive alias mechanisms at and beyond contact instead defeat all decoders. The growing-order construction quantifies how changing admissible sources can conceal target differences as the same known operator approaches contact. The lower and sufficient iid scales remain far apart.

No complete annular target classifier, log-weight converse, unknown-gain/phase/cutoff inference, fixed-pupil shrinking-band transfer, or real performance follows. Real admission needs independently justified wavelength/cutoff mapping, normalized pupil, phase, incidence, native masks and registration, and source/target prior. The external projected calibration gate remains unresolved. The restricted endpoint information is not measured data.

**Reader proof packet (relative manuscript filenames).** These are the fixed reviewed proof sources; detailed symbolic expansions and analytic continuation inputs should be reviewed in place, not replaced by this integrated narrative. Adjacent audit files record independent static checks, not human verification or a numerical experiment.

| Claim | Main proof / supporting verification |
|---|---|
| Exact common model and iff | [Integrated exact theorem](SCIENCE_ANNULAR_CUBIC_COVARIANCE_EXACT_SUPPORT_THRESHOLD.md) and [independent whole readback](../../../reviews/annular-pupil/editorial/spectral-statistics/SCIENCE_ANNULAR_CUBIC_COVARIANCE_EXACT_SUPPORT_THRESHOLD_INDEPENDENT_READBACK.md) |
| Strict separation | [Hidden clear-sum recovery](SCIENCE_ANNULAR_HIDDEN_CLEAR_SUM_DISJOINT_CUBIC_RECOVERY.md), [audit](../../../reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_ANNULAR_HIDDEN_CLEAR_SUM_DISJOINT_CUBIC_RECOVERY_INDEPENDENT_REDTEAM_AUDIT.md) |
| Strict overlap | [Five-row vector alias](SCIENCE_ANNULAR_STRICT_OVERLAP_GENERAL_CUBIC_ALIAS.md), [audit](../../../reviews/annular-pupil/editorial/spectral-statistics/SCIENCE_ANNULAR_STRICT_OVERLAP_GENERAL_CUBIC_ALIAS_INDEPENDENT_AUDIT.md) |
| Contact | [Endpoint flux and compact lift](SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS.md), [audit](../../../reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS_INDEPENDENT_REDTEAM_AUDIT.md); preceding weak operator in [annular polynomial alias](../mathematical-structure/SCIENCE_ANNULAR_PUPIL_DC_ROWS_POLYNOMIAL_ALIAS.md) |
| Stationary and moving actual-count lowers | [stationary lower](../foundations/SCIENCE_ANNULAR_NEAR_CONTACT_ACTUAL_INCIDENT_LOWER.md), [audit](../../../reviews/annular-pupil/mathematical/foundations/SCIENCE_ANNULAR_NEAR_CONTACT_ACTUAL_INCIDENT_LOWER_INDEPENDENT_REDTEAM_AUDIT.md); [every fixed moving order](../foundations/SCIENCE_ANNULAR_MOVING_SOURCE_ARBITRARY_FIXED_ORDER_COMPENSATION.md), [audit](../../../reviews/annular-pupil/mathematical/foundations/SCIENCE_ANNULAR_MOVING_SOURCE_ARBITRARY_FIXED_ORDER_COMPENSATION_INDEPENDENT_REDTEAM_AUDIT.md). The latter inherits [quadratic endpoint realization](../foundations/SCIENCE_ANNULAR_CONTACT_MOVING_SOURCE_QUADRATIC_COMPENSATION.md) and its adjacent audits. [Uniform order costs and joint count lower](../foundations/SCIENCE_ANNULAR_MOVING_SOURCE_UNIFORM_ORDER_EXPLICIT_JOINT_COUNT_LOWER.md), [math audit](../../../reviews/annular-pupil/mathematical/foundations/SCIENCE_ANNULAR_MOVING_SOURCE_UNIFORM_ORDER_EXPLICIT_JOINT_COUNT_LOWER_INDEPENDENT_REDTEAM_AUDIT.md), [physical audit](../../../reviews/annular-pupil/physical/foundations/SCIENCE_ANNULAR_MOVING_SOURCE_UNIFORM_ORDER_EXPLICIT_JOINT_COUNT_LOWER_INDEPENDENT_PHYSICAL_AUDIT.md). |
| Sufficient actual iid upper | [Standalone full proof](../foundations/SCIENCE_ANNULAR_NEAR_CONTACT_STRONGEST_ACTUAL_IID_UPPER_FULL_PROOF.md) (audit linked in proof-sheet map); [raw-field and actual-count proof](../foundations/SCIENCE_ANNULAR_NEAR_CONTACT_HIDDEN_COLLAR_ACTUAL_COUNT_UPPER.md), then [only the improved slit step](../foundations/SCIENCE_ANNULAR_NEAR_CONTACT_SLIT_CONFORMAL_SQRT_GAP_UPPER.md), [audit](../../../reviews/annular-pupil/mathematical/foundations/SCIENCE_ANNULAR_NEAR_CONTACT_SLIT_CONFORMAL_SQRT_GAP_UPPER_INDEPENDENT_REDTEAM_AUDIT.md), then [stronger both-lip complex collar](../foundations/SCIENCE_ANNULAR_NEAR_CONTACT_COMPLEX_COLLAR_THREE_HALVES_GAP_UPPER.md), [math audit](../../../reviews/annular-pupil/mathematical/foundations/SCIENCE_ANNULAR_NEAR_CONTACT_COMPLEX_COLLAR_THREE_HALVES_GAP_UPPER_INDEPENDENT_REDTEAM_AUDIT.md), [physical audit](../../../reviews/annular-pupil/physical/foundations/SCIENCE_ANNULAR_NEAR_CONTACT_COMPLEX_COLLAR_THREE_HALVES_GAP_UPPER_INDEPENDENT_PHYSICAL_AUDIT.md) |
| Restricted prior, additional known blur | Appendix A/B links above, with adjacent independent Redteam audit files |

**Human review checklist.** Verify the common signed source factor and physical lip average; exact vector-cofactor signs, DC contraction, edge factors and high-interval Jacobian; weak scalar operator and true endpoint clipping/Green conditions; normalized clearing and regular polynomial output; unit conditional mass, positivity and nonzero selected tensor contrast. For count bounds verify actual category floors, common-history KL, fixed-order prior admission, common coefficient banks, Gevrey bump envelope and specified decreasing feasible amplitudes. For the upper verify guarded flat-top, zero-free complex collar of both actual lifts, conformal margin and actual iid concentration. Review the selected intrinsic-isotropy premise, primary source scope and priority independently before any publication decision.

The prior clear-Airy and fixed-mask arithmetic fixtures do not execute or certify this annular theory. No annular optical replay is asserted. Further extensions require separately audited revision.
