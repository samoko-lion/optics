# Unknown affine two-component color fractions: identifiable actual conditional law, nonunique component gauge

**Archival status:** independent mathematical and physical-scope PASS within known-q actual affine compact conditional measure class. Actual conditional law is identified; named factorization need not be.

**Author analytical candidate, independent review required.** This is one physically meaningful restricted unknown-spectra source model. It distinguishes named emission components from the actual color-conditioned morphology and its known selected target covariance. There is no identification claim for arbitrary unknown spectral fractions, extra observations or finite-dose stability. No numerical work.

## 1. Fixed known optical experiment, unknown affine fractions

Use a fixed known normalized hard-annular pupil, \(D_1-D_\rho,\ 0<\rho<1\), reciprocal outer cutoff \(s\in[L,U]\subset(0,\infty)\), known normalized continuous positive incident density \(q(s)\) on the nontrivial closed band, unit efficiency, zero chromatic displacement. The physical OTF is
\[
 H_\rho(rs)=[H_c(rs)+\rho^2 H_c(rs/\rho)-2C(rs)]/(1-\rho^2),
\]
the single actual optical field, not separate measured components. Observe the complete ordinary registered square HIT and true complement MISS law on a nonempty open 2D patch.

Assume the actual conditional source probability has **unknown affine spectral fractions**
\[
 \mu_s=(1-h(s))\mu_A+h(s)\mu_B,\qquad h(s)=a_0+b_0s\in[0,1]\quad(s\in[L,U]).
\tag{1}
\]
Both \(a_0,b_0\) and the component laws \(\mu_A,\mu_B\) are unknown. The latter are actual unit nonnegative probabilities with common compact spatial support, otherwise arbitrary; they need not be distinct, radial or have equal centroids. Strictly interior fractions are allowed but not required for the theorem. This is the known **affine mixture class**, not a known pair of spectral functions and not arbitrary independent per-color morphology. No labels indicating components or colors are observed.

**Claim.** For this calibrated optical model and affine conditional class, the exact ordinary physical field identifies the entire true conditional family \(\mu_s\) on the band (or its natural a.e. interpretation), hence every known integrable true selected target first/second moment and normalized positive central covariance. Named component laws and the unknown affine fraction parameters are in general not identifiable: there is an exact legal affine remixing gauge. This is not a contradiction because different component decompositions may produce exactly the same conditional source probabilities before optics. Neither true component-specific covariance nor a target whose weights are defined by the unknown decomposition has to be identifiable.

## 2. The gauge-invariant affine measure representation

Define two real finite signed spatial measures
\[
 \nu_0=(1-a_0)\mu_A+a_0\mu_B,\qquad
 \nu_1=b_0(\mu_B-\mu_A).
\]
Then
\[
 \mu_s=\nu_0+s\nu_1,\qquad \nu_0(\mathbb R^2)=1,\quad
 \nu_1(\mathbb R^2)=0.
\tag{2}
\]
The measures \(\nu_0,\nu_1\) have compact support, need not both be nonnegative (for example \(\nu_0\) represents extrapolation to \(s=0\), outside an admitted positive band), but every actual \(\mu_s\) is a legal unit probability. They are uniquely determined by any nontrivial affine conditional family. Only these two signed measures, not its decomposition parameters, enter the physical optical field.

## 3. Full exact affine conditional law identified by actual signed germs

By compact optical Fourier support the actual complete square mean is real analytic. Exact equality on the open 2D patch gives global equality; dividing its known square Fourier multiplier off the zero lines then continuity gives equality of the full physical intensity Fourier transform. This is exact determination, not stable noisy deconvolution.

For a fixed real ray direction \(e\), let \(\Psi_j(t)=\int e^{-it e\cdot x}\nu_j(dx)\), \(j=0,1\). These are entire by compact finite signed support (their finite total variation suffices). Substitute the common entire conditional source factor \(\phi_s(t)=\Psi_0(t)+s\Psi_1(t)\). Near zero the hard-annular cross term is saturated and both clear branches active, so the normalized actual optical signed germs use analytic branches \(\mathcal H_\pm(ts)\) with
\[
 (\mathcal H_+(z)+\mathcal H_-(z))/2=1,\qquad
 (\mathcal H_+(z)-\mathcal H_-(z))/2=c_1 z+c_3 z^3+O(z^5),
\quad c_1=-4/[\pi(1-\rho)]\ne0 .
\]
This identity follows from the actual clear primitive's \(h(-z)=2-h(z)\) and subtracting the known saturated cross component. The two signed germs are determined from actual positive/negative real ray neighborhoods, continued in the same signed variable, with **the same** entire source factor; no assumption of conjugation/even source, or separately observed clear or signed channels.

Let \(A_\pm(t)=\int q(s)\mathcal H_\pm(ts)[\Psi_0(t)+s\Psi_1(t)]ds\) be these inferred physical analytic germs. Put \(m_j=\int q(s)s^jds\), \(m_0=1\). Their average and their suitably divided half difference satisfy the exact analytic row system
\[
 \binom{(A_++A_-)/2}{(A_+-A_-)/(2c_1t)}
 =
 \begin{pmatrix}1&m_1\\ B_0(t)&B_1(t)\end{pmatrix}
 \binom{\Psi_0(t)}{\Psi_1(t)},
\tag{3}
\]
where \(B_j(t)=\int q s^j [\mathcal H_+(ts)-\mathcal H_-(ts)]/(2c_1t)\,ds\) for \(j=0,1\). The apparent central division is removable; \(B_0(0)=m_1,\ B_1(0)=m_2\). All coefficients holomorphic in a common small DC disk by compact spectrum/source. Their determinant at zero is
\[
 m_2-m_1^2=\operatorname{Var}_q(s)>0
\]
since the known q is positive on a nontrivial interval. No assumption that the actual unknown slope \(b_0\) is nonzero is required for this inversion; constant conditional family is simply the case \(\nu_1=0\).

The matrix is invertible holomorphically near zero. Thus equal actual fields imply identical \(\Psi_0,\Psi_1\) on that disk, then on their full signed ray by the identity theorem. Repeat on all real directions and apply uniqueness of the Fourier transforms of compact finite signed measures. It follows that both \(\nu_0,\nu_1\) agree, hence by (2) the **whole conditional source family** agrees for all \(s\) in the band, not merely its low moments. This holds even in the hard-annular clear/cross overlap or contact geometries where the broad independently varying source prior has genuine cubic/log ambiguities. Those broad aliases cannot respect (2). It is the restriction to actual affine-measure conditional profiles (not known fractions or extra data) that gives the two-rank factorization.

There is no need to recover the named components separately to use the true morphology or its known target. The full-law claim uses entire compactness; the low-moment claim below uses only the fixed two actual central moment rows.

## 4. Raw target moments already follow from a finite exact row matrix

The actual signed central germs also directly give the incident raw first and second rows \(R^{(j)}_0=M_j(1)\) and \(R^{(j)}_1=M_j(s)\), \(j=1,2\). Indeed the odd row divided by \(t\) has its known quadratic pure optical correction from \(\int q s^3\), because every actual conditional is unit mass. Subtract it and read the first/second ray derivatives; the signs for Fourier \(e^{-it e\cdot x}\) are \(-i\) and \(-1\) for linear and quadratic tests. Coordinate rays and diagonal polarization recover the tensors. The affine signed moments \(X^{(j)}_k=\int x^{\otimes j}\nu_k(dx)\), \(k=0,1\), obey
\[
 \binom{R^{(j)}_0}{R^{(j)}_1}
 =\begin{pmatrix}1&m_1\\m_1&m_2\end{pmatrix}
 \binom{X^{(j)}_0}{X^{(j)}_1}.
\]
The same determinant \(\operatorname{Var}_q(s)\ne0\) gives both signed tensors. They do not have to be second tensors of positive measures individually. For example with the previously fixed uniform \(q=1/2\) on \([1,3]\), \(m_1=2,m_2=13/3\), determinant \(1/3\), and \(X_0=13R_0-6R_1,\ X_1=3R_1-6R_0\).

For any **known** real integrable target weight \(a(s)\in L^1(q\,ds)\) the true selected raw moment row is then
\[
 M_j(a)=\left(\int q a\,ds\right)X_0^{(j)}
          +\left(\int q a s\,ds\right)X_1^{(j)},\qquad j=1,2.
\]
All integrals finite by known compact band and spatial support. For nonnegative \(a\) with known positive mass, normalize those rows by its mass and centralize once. This recovers the actual selected true central covariance, even when individual named component centers differ and without identifying the decomposition parameters. If physical true normalized shear is modeled by separately stipulated selected aggregate intrinsic covariance isotropy, its corresponding target covariance is thus identified. No arbitrary unknown target function (e.g. defined by an unknown component assignment) or per-component shear is supplied by this conclusion.

## 5. Exact legal non-permutation component gauge

There is an explicit counterexample to named component identification even with strictly positive affine fractions and smooth compact nonnegative components. Fix \([L,U]=[1,3]\) and the earlier known incident uniform q as one included case. Choose a smooth radial nonnegative unit bump on the radius-one disk, with nonzero radial covariance, and use its two scaled centered unit probability profiles \(\mu_A,\mu_B\) of support radii \(1/2,1\). Their individual per-axis variances are respectively \(\sigma^2/4,\sigma^2>0\). Set \(h(s)=s/4\in[1/4,3/4]\). Define distinct new named components and fraction
\[
 \widetilde\mu_A=(7/8)\mu_A+(1/8)\mu_B,\quad
 \widetilde\mu_B=(1/8)\mu_A+(7/8)\mu_B,\qquad
 \widetilde h(s)=(h(s)-1/8)/(3/4)=(2s-1)/6 .
\]
Both transformed component laws remain unit nonnegative compact centered smooth and distinct. The new fraction is affine strictly interior, \([1/6,5/6]\) on the admitted band. Direct expansion yields
\[
 (1-\widetilde h(s))\widetilde\mu_A+\widetilde h(s)\widetilde\mu_B
 =(1-h(s))\mu_A+h(s)\mu_B
\]
exactly for every s. The two parameter choices are not a simple exchange of labels; their named components' per-axis covariances change to \(11\sigma^2/32\) and \(29\sigma^2/32\), from \(8\sigma^2/32\) and \(32\sigma^2/32\) respectively. Their true actual conditional family itself is exactly identical before optics. Thus all physical measurements that depend only on that family (in particular the actual square HIT/MISS law under the known optics) remain identical, not just these low moments. Their true selected covariance for every fixed known spectral weight agrees, despite different named components and fraction parameters. No statement about unobserved component label assignment, component-specific target weight, or arbitrary spectral decomposition follows.

## 6. Characterization and limits of the affine remixing freedom

If the identified affine family is nonconstant (\(\nu_1\ne0\)), any other legal representation (1) must have \(b_0\ne0\), and its component laws must be
\[
 \mu_A=\nu_0+s_A\nu_1,\quad \mu_B=\nu_0+s_B\nu_1,\quad
 s_A=-a_0/b_0,\quad s_B=(1-a_0)/b_0,\quad
 h(s)=\frac{s-s_A}{s_B-s_A}.
\]
Conversely any two distinct real points \(s_A,s_B\) such that their ordered segment spans \([L,U]\) and the two displayed signed measures are nonnegative units gives a legal decomposition of the same family, necessarily with that affine fraction (including label swap). This follows by direct insertion in (2); \(h\in[0,1]\) exactly on their spanning segment. If strict interior fractions are required, take the admitted closed band strictly inside that segment. The set \(I_{\rm prob}=\{v\in\mathbb R:\nu_0+v\nu_1\text{ is a nonnegative probability}\}\) is a closed convex interval containing \([L,U]\); it is bounded for \(\nu_1\ne0\) since some Borel set has \(\nu_1(E)\ne0\) and the unit probability of that set must stay between zero and one. Thus the gauge amounts precisely to choosing the two possible endpoints along the identified probability line under the actual fraction constraints. Some special fibers (e.g. \(I_{\rm prob}=[L,U]\) with allowed pure endpoint fractions) may fix endpoints up to exchange; it is **not** asserted that every possible source has multiple inequivalent legal decompositions. The explicit strictly interior example proves nonidentifiability for the stated broad unknown-affine-component class.

If \(\nu_1=0\), the conditional family is constant; any representation with nonzero slope must have equal component profiles, while constant affine fractions can give other convex decompositions of the same common profile. The target observability statements are unchanged.

This gauge is not ambiguity of the physically actual source law or its known spectral target. No bound for uncertain nonlinear fractions, unknown optical states, a latent external decomposition target, finite count stability, experimental calibration or practical detector follows.
