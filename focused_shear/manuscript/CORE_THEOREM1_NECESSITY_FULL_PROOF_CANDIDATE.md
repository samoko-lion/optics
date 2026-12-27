**New recovery-stage standalone author proof, independently statically audited; not an original historical byte stream.** Known continuous positive-interior throughput; local offending interval strict reserve; selected positive intrinsic isotropy only for shear.

# Exact target covariance in untagged continuous-spectral Airy imaging

Stand-alone analytic proof for human review, reconstructing the held theorem without differentiability of the known spectrum, efficiency, displacement, or target weighting. No simulation, finite-noise extrapolation, or external calibration.

**Model.** Let \(s\in J=[l,u]\subset(0,\infty)\) be reciprocal optical cutoff, so the normalized clear circular Airy transfer is \(H(|k|s)\). The known pre-throughput incident law is \(\nu(ds)=q(s)\,ds\), the known efficiency is \(\eta(s)\in[0,1]\), and put \(\gamma(s)=q(s)\eta(s)\). The band is connected and nondegenerate; \(\gamma\) is continuous and strictly positive on its interior. The known displacement \(d(s)\in\mathbb R^2\) is continuous on J. Let the known selected pre-shift target have density-weight ratio \(a\ge0\) relative to \(d\mu=\gamma(s)\,ds\), \(\int a\,d\mu=1\); \(a\) and \(a d_j\) are continuous. For a selected spectral factor \(\tau\) relative to \(\nu\), this is \(a=\tau/\eta\) wherever \(\eta>0\). Unit conditional pre-shift post-shear spatial laws \(f_s\) may vary independently with s, measurably, within a uniform compact support bound. One true incident gives only HIT or MISS for a single known translated square, at one registered pose; wavelength and absorption history are not retained. The complete raw true-incidence mean is known on a nonempty open spatial 2D pose patch. The lower below is for the held broad class admitting local compact density perturbations in a uniform strictly positive interior disk with support and positive target tensor slack, not a class with fixed per-color morphology/centroid, tied spectral shapes or a fixed exact intrinsic size.

**Theorem.** On that class the selected pre-shift central covariance is exactly determined by the untagged mean field iff
\[
 a,\quad a d_1,\quad a d_2\ \in V:=\operatorname{span}\{1,s\}.
\]
Membership is equivalently everywhere on J or \(\mu\)-almost everywhere because the functions are continuous and \(\gamma>0\) on the connected interior. Under the held target-specific isotropic intrinsic covariance assumption, with positive unknown intrinsic size and permissible broad determinant-one SPD shear, the same criterion determines the true shear. A failure admits two positive normalized compact source families with different true target shear and the **entire same** raw field. This is an exact-model result, not noise conditioning or deblending.

## 1. What the exact patch supplies

Use \(\widehat f(k)=\int e^{-ik\cdot z}\,df(z)\). If \(I\) is the pre-square blurred intensity, its transform is
\[
 F(k)=\widehat I(k)=\int_J H(|k|s)e^{-ik\cdot d(s)}\widehat f_s(k)\,d\mu(s).
\]
For the known centered square \(Q_{\rm pix}\), the raw mean is \(I*\mathbf1_{Q_{\rm pix}}\). Both \(I\) and the resulting raw mean are integrable; the spectrum of the mean is the bounded compactly supported function \(F\,\widehat{\mathbf1_{Q_{\rm pix}}}\) on the bandwidth disk \(|k|\le 1/l\). Its inverse Fourier integral is real analytic in the pose (indeed entire in complex pose coordinates). Equality on an open real 2D patch implies equality on the connected plane. The square factor has nonzero value \(|Q_{\rm pix}|\) at zero, so those equal fields give equal \(F\) on a neighborhood of zero. Division occurs only near zero. This argument does not derive quantitative continuation or infer an ordinary PSF spatial second moment.

Let the shifted first and raw second conditional moments be \(m_s^+,T_s^+\), after adding \(d(s)\) but before Airy blur. Put \([g]=\int g\,d\mu\). For any real unit direction e and one-sided \(r>0\) near zero, with \(C=4/\pi\), the normalized transfer has uniform band expansion
\[
 H(rs)=1-Crs+\tfrac C6r^3s^3+O(r^5).
\]
It follows from \(H(x)=1-C\int_0^x\sqrt{1-v^2}\,dv\) inside cutoff. Compact shifted spatial support gives the ordinary cosine and sine characteristic expansions uniformly in s. Their product with H yields
\[
 \begin{split}
 \operatorname{Re}F(re)
  &=[1]-Cr[s]-\tfrac12 r^2[e^T T_s^+e]
       +r^3\{\tfrac C6[s^3]+\tfrac C2[s\,e^T T_s^+e]\}+O(r^4),\\
 \operatorname{Im}F(re)
  &=-r[e^Tm_s^+]+Cr^2[s\,e^Tm_s^+]+O(r^3).
 \end{split}
\]
All pure optical coefficients shown are known from \(\gamma\) and per-color unit flux. In particular the real cubic subtraction is necessary to identify the \(s\)-weighted raw second moment. The coefficients are one-sided Fourier coefficients at the radial cusp, not spatial derivatives of an assumed reconstructed full image. These yield mean and raw second moments weighted by both \(1,s\) (for tensors use the two axes and one diagonal).

If the three weights lie in V, the true selected pre-shift mean and raw second moment are
\[
 m_a=[a m_s^+]-[a d],\qquad
 M_a=[a T_s^+]-[m_s^+(ad)^T+(ad)(m_s^+)^T]+[a dd^T].
\]
Every unknown expression on the right is a known linear combination of the four shifted moment rows. Center \(\Sigma_a=M_a-m_am_a^T\) only once, after summation. This proves sufficiency. If the selected intrinsic tensor is a positive scalar times the identity, the corresponding determinant-one SPD shear is \(S=\Sigma_a^{1/2}/(\det\Sigma_a)^{1/4}\).

## 2. A local witness for a continuous non-affine weight

A continuous real \(g\notin V\) is not affine in every neighborhood of at least one interior point \(s_0\); if it were locally affine everywhere, affine formulas would agree on open overlaps and hence on the connected interval, then at endpoints by continuity. In any arbitrarily small interval \(I_0\ni s_0\) inside the interior choose \(s_1<s_2<s_3\) whose graph values are not collinear. Let \(c_1=s_3-s_2,\ c_2=-(s_3-s_1),\ c_3=s_2-s_1\). Then \(\sum c_j=\sum c_js_j=0\) and \(\sum c_jg(s_j)\ne0\). Use the same real even smooth unit-integral spectral bump of sufficiently small support centered at the three sites, and let A be their signed combination with coefficients \(c_j\). Thus \(A\in C_c^\infty(I_0)\), \(\int A=\int sA=0\) exactly, and \(\int gA\ne0\) by continuity and sufficiently small bump width. The twice-integrated function
\[
 b(s)=\int_{-\infty}^s(s-t)A(t)\,dt
\]
is real \(C_c^\infty(I_0)\) with \(b''=A\): on the right of the support it vanishes by both moment cancellations and on the left by definition. This proves the required local test using only continuity, without taking classical derivatives of g.

## 3. Exact Airy null through the true cutoff, with a phase-aligned local physical perturbation

For \(w=r^2\) and fixed \(r=|k|\) define \(L_w=(1-ws^2)\partial_s^2+ws\partial_s\). On the transmitting side \(rs<1\),
\[
 \partial_s H(rs)=-Cr\sqrt{1-ws^2},\qquad
 \partial_s^2 H(rs)=Cr^3s/\sqrt{1-ws^2},
\]
so \(L_w H(rs)=0\). On the other side H is truly zero. At an interior true cutoff \(s=1/r\), H and its first derivative tend to zero and the second derivative has only an integrable inverse-square-root singularity. Consequently integration by parts against the compact b has no boundary term there (or elsewhere in J), and the same equation is valid weakly for the zero continuation. The case r=0 is constant. With
\[
 A=b'',\qquad B=-(s^2 b)''-(s b)',\qquad
 L_w^*b=A+w B,
\]
we obtain \(\int_J H(rs)(A+r^2 B)\,ds=0\) for **every** r. This uses spectral derivatives only of the known Airy branch and of the smooth chosen b.

Choose a strict positive interior disk of a common baseline spatial density \(f^0\), centered at zero for convenience, with compact support and tensor/support slack in the held prior. It can have zero target center; a centered baseline at an allowed interior shear can be chosen with positive aggregate target covariance. For the witness interval choose \(x_0=d(s_0)\). By continuity of d shrink \(I_0\) before selecting b, so the displacements \(c(s)=x_0-d(s)\), for participating wavelengths only, lie well inside that disk. Pick a real even centered smooth compact unit-integral spatial bump \(\chi\) so all its translates by \(c(s)\) fit strictly inside the same disk. No common overlap over the entire spectral band is required. For a fixed constant-coefficient spatial derivative \(\mathcal D\) of order one or two define
\[
 \psi_s(z)=\gamma(s)^{-1}\!\left[
    A(s)\mathcal D\chi(z-c(s))+
    B(s)(-\Delta_z)\mathcal D\chi(z-c(s))\right],
\]
zero outside the compact active spectral interval. Local positivity and continuity of \(\gamma\) bound its reciprocal on this support. This is a bounded compact perturbation family; all conditional signed integrals are exactly zero. Small fixed opposite amplitudes in \(f_{\pm,s}=f^0\pm\varepsilon\psi_s\) preserve physical pointwise nonnegativity and all conditional unit masses. Where a perturbation is nonzero the baseline has a uniform positive margin, and elsewhere it is untouched; support can remain unchanged. No derivative of \(\gamma\), d or unknown source profiles in the wavelength variable is used.

Its physical phase factor multiplied by the perturbation's spatial translation is \(e^{-ik\cdot(d(s)+c(s))}=e^{-ik\cdot x_0}\) for all active colors. Fourier transforming in the spatial variable and multiplying by the actual \(\gamma\) cancels the reciprocal and gives the signed optical output
\[
 e^{-ik\cdot x_0}\,\widehat{\mathcal D\chi}(k)
         \int_J H(|k|s)(A+|k|^2 B)\,ds=0 .
\]
In particular the two full optical intensities agree by Fourier uniqueness, not merely their low coefficients. Their actual square HIT probabilities agree at every pose; MISS agrees by true incident complement. If the experiment also records a known matched point whose independent law or conditional kernel is identically stipulated in the worlds, it adds no distinguishing information. Marginal point equality alone under a different coupling is not used.

## 4. Choose the non-affine row and obtain different true shear

**When \(a\notin V\):** use §2 with \(g=a\) and put \(\mathcal D=\partial_1^2-\partial_2^2\). Conditional first moments do not change. In integration against a quadratic coordinate product, the second derivative bump has raw second tensor \(2\,\mathrm{diag}(1,-1)\), independently of its translation, while the order-four bump vanishes. Thus the signed selected covariance perturbation is \(2\,\mathrm{diag}(1,-1)\int a A\), trace-free and nonzero. This does not require a non-affine phase.

**When \(a\in V\) but \(ad\) fails coordinatewise:** use §2 for an offending component of \(ad\) and put \(v=\int a(s)d(s)A(s)\,ds\ne0\). Select a real nonzero spatial vector \(u\perp v\) and \(\mathcal D=\partial_u\). Integration by parts gives the translated dipole signed first moment \(-u\) and signed raw second tensor \(-u c(s)^T-c(s)u^T\); the third-order term contributes no moment through order two. The selected true centroid increment is \(-u\int aA=0\) because \(a\) is affine and A has zero zeroth and first moments. In the second moment, the common \(x_0\) terms cancel by the same identity and the actual increment is \(uv^T+vu^T\). It is trace-free and nonzero: its action on u equals \(\|u\|^2v\). No supplied centroid or phase derivative was assumed.

In both cases the plus and minus positive covariance matrices stay positive, have the same trace and are distinct. Therefore they cannot be proportional, and their determinant-normalized positive square roots (the true SPD shears) differ. Pulling back each world's entire conditional family by its own constant shear inverse gives an intrinsic family whose **selected aggregate** covariance is \((\det\Sigma_a)^{1/2}I\); the broad held support/slack assumptions permit these nearby pullbacks. That is the physical isotropic-target realization. It neither fixes the intrinsic size exactly nor imposes per-color intrinsic isotropy or matched color centroids. These two true same-law worlds finish necessity.

The proof uses the exact ideal untagged observation model and its connected, known, positive active band. It does not address band gaps, efficiency zeros on an interval, spectral tags, unbounded support, fixed tied color shapes, unknown throughput/phase, lower-dimensional pose data, population selection, or finite recorded counts.
