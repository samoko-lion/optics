# Angular-mode selective smoothness at exceptional hard-annular contact identifies the corresponding aggregate modes

**Archive v120 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**New exact structural sufficiency/necessary restriction for the same fixed exceptional two-band problem.** A finite angular-harmonic nonsmooth endpoint component, modulo a one-sided TV-smooth compact signed remainder, forces the complete selected group aggregate difference to have only those angular modes. No finite spectral rank or nonsingular radial evaluation matrix is required. Excluding dipole and spin-2 modes from the nonsmooth part preserves aggregate centroid and trace-free central covariance; a genuine common selected trace then identifies covariance. This follows by applying bounded measure-valued angular projections to the actual mixed-cross equation. No extra observed polarization/rotation channels or new full-law alias, no finite-noise claim, no execution.

## 1. Same actual optical law and mixed-cross contact identity

Fix the known normalized hard annulus \(\rho=\sqrt2-1,\ c=1/\rho,\ \ell=(1-\rho)/2,\ u=(1+\rho)/2\), \(u/\ell=c\). Known positive continuous true incident density q, unit admitted gain, calibrated zero phase shift, actual registered square, compact spatial support and genuine independently measurable nonnegative unit conditional spatial probabilities. Two disjoint windows \(B_1=[1,c]\) and \(B_2=[c^2,c^3]\). For equality of the complete actual union label field on an open nonempty two-dimensional pose patch, the previously audited exact clipped clear-sum and mixed-cross separation gives equality of both mathematical fields on every ray. These are derived mathematical quantities from that one physical recorded law, not additional independently measured channels.

Let \(M_i(s)=q(s)(\mu_s^{(1)}-\mu_s^{(2)})\) be the signed effective conditional difference, and \(\Gamma_i=\int_{B_i}M_i(s)\,ds\) the compact signed group aggregate, \(G_i(k)=\widehat{\Gamma_i}(k)\). All integrals of signed measure curves here are the ordinary probability-kernel/weak integrals defining finite measures; TV integrability from the model suffices. In particular this does not assume TV-strong measurability of every original probability curve (moving point masses are permitted). Fixed distinct normalized worlds have per-color difference mass zero, hence \(\Gamma_i(\mathbb R^2)=0\). All Fourier transforms of compact finite measures are entire in k. Central cross saturation gives \(\Gamma_1+\Gamma_2=0\) by Fourier uniqueness. The shared cross contact is \(t_*=\ell/c=u/c^2>0\).

At either inward contacting endpoint, use \(s_i^*=c,\sigma_i=-1,a_i=\ell,\epsilon_i=+1\) for i=1 or \(s_i^*=c^2,\sigma_i=+1,a_i=u,\epsilon_i=-1\) for i=2. Inward local coordinate \(s=s_i^*+\sigma_i x\), \(x\ge0\); cap width \(h>0\) small; \(t_i(h)=a_i/(s_i^*+\sigma_i h)\) analytic with \(t_i(0)=t_*,t_i'(0)=-\sigma_i t_*/s_i^*\ne0\). The accepted actual cross cap identity for every real unit vector e is
\[
\int_0^h(h-x)^{3/2}A_i(t_i(h)(h-x))\,
 \widehat M_i(s_i^*+\sigma_i x)(t_i(h)e)\,dx
=\epsilon_i\rho^2t_i(h)^{-3/2}G_1(t_i(h)e).
\tag{1}
\]
Here \(A_1,A_2\) are the known edge factors of \(\rho^2-C(\ell+y)=y^{3/2}A_1(y)\) and \(C(u-y)=y^{3/2}A_2(y)\) for small positive y, real analytic through zero with positive constants. The sign is positive for B1's loss from saturation when B2 extinct, and negative for B2's last active cap when B1 saturated. This is precisely the clipped physical overlap identity from the accepted direct half-power theorem, independent of any local basis. Bounded conditional differences already give \(G_1(te)\) zero order at least 3 at \(t=t_*\) for each e if not zero identically.

## 2. Bounded angular projectors on arbitrary compact finite measures

Enclose all actual supports in one fixed centered compact disk \(K_R\). Let \(R_\theta\) be the spatial rotation by \(\theta\). For an integer m define the (possibly complex signed) measure
\[
\mathcal P_m\mu=\frac1{2\pi}\int_0^{2\pi}e^{im\theta}\,(R_\theta)_\#\mu\,d\theta .
\tag{2}
\]
This integral is a finite measure defined by integrating bounded Borel tests, equivalently pushforward of the finite product complex measure \(e^{im\theta}d\theta/(2\pi)\otimes d\mu(X)\) by \((\theta,X)\mapsto R_\theta X\). Consequently \(\|\mathcal P_m\mu\|_{\mathrm{TV}}\le\|\mu\|_{\mathrm{TV}}\), and it stays supported in \(K_R\). **There is no assertion of TV-Bochner continuity of \(\theta\mapsto(R_\theta)_\#\mu\)**; that can fail for atoms. The product measure definition avoids it. For weakly measurable finite probability kernels, integration of this bounded joint test also gives a weakly measurable projected kernel. The projectors are bounded linear maps on the complex Banach space of compact finite measures with the TV norm. When a measure curve actually has one-sided TV derivatives, these bounded linear maps commute with all those derivatives. Their integrated action on spectral mixtures holds by finite-mass Fubini.

With \(e_\phi=(\cos\phi,\sin\phi)\) and Fourier convention \(e^{-ik\cdot X}\), direct substitution gives
\[
\widehat{\mathcal P_m\mu}(t e_\phi)
=\frac1{2\pi}\int e^{im\theta}\widehat\mu(t e_{\phi-\theta})d\theta
=e^{im\phi}\frac1{2\pi}\int_0^{2\pi}e^{-im\psi}\widehat\mu(t e_\psi)d\psi .
\tag{3}
\]
Thus \(\mathcal P_m\) selects the angular Fourier harmonic m of the transform. In particular \(\mathcal P_m\mathcal P_j=\mathbf1_{\{m=j\}}\mathcal P_j\) by elementary integration and Fourier-transform uniqueness. For a real signed \(\mu\), \(\mathcal P_{-m}\mu=\overline{\mathcal P_m\mu}\) as measures. For a given finite symmetric set \(S\subset\mathbb Z\) (symmetry \(S=-S\) ensures real projection of real measures), put
\[
\mathcal P_S=\sum_{m\in S}\mathcal P_m,\qquad
\mathcal Q_S=I-\mathcal P_S .
\tag{4}
\]
These are bounded projection/complement with norms at most |S| and 1+|S|. The finite harmonic subspace of measures is precisely the range of \(\mathcal P_S\). Equivalently the Fourier transforms on every real radius have only the modes in S; if all modes outside S vanish, continuous Fourier angular functions equal their finite trigonometric polynomial by uniqueness. For the common example “only modes 0 and 4” of real profiles, take \(S=\{0,-4,4\}\), not just positive 4. Closed spatial support of projections need not coincide with a nonsymmetric original source support, but the common enclosing disk suffices. These mathematical projections need not be positive normalized laws and are not proposed as physical transformations or measurements.

## 3. One excluded smooth mode forces that entire aggregate mode zero

The core localized statement is stronger and simpler than a finite-rank theorem: if at either actual contacting endpoint for a fixed m
\[
x\mapsto\mathcal P_m M_i(s_i^*+\sigma_i x)
\quad\text{has a one-sided TV-}C^\infty\text{ representative on }[0,h_0],
\tag{5}
\]
then \(\mathcal P_m\Gamma_1=\mathcal P_m\Gamma_2=0\). The same argument holds for \(\mathcal Q_S\) or any finite sum of such projectors.

Indeed apply the angular integral (3) to both sides of the actual cross identity (1), with its fixed radius \(t_i(h)\). All scalar kernel factors and \(t_i(h)\) are independent of \(\phi\), so boundedness of the projected measures and ordinary finite-mass Fubini commute this angular averaging with the cap integral and global spectral integration. The resulting exact identity is
\[
\int_0^h(h-x)^{3/2}A_i(t_i(h)(h-x))\,
 \widehat{\mathcal P_m M_i}(s_i^*+\sigma_i x)(t_i(h)e)\,dx
=\epsilon_i\rho^2t_i(h)^{-3/2}
 \widehat{\mathcal P_m\Gamma_1}(t_i(h)e).
\tag{6}
\]
No physical extra channels are assumed. For the left side, substitute \(x=hv\). Its ratio to \(h^{5/2}\) is
\[
D_e(h)=\int_0^1(1-v)^{3/2}A_i(t_i(h)h(1-v))\,
 \widehat{\mathcal P_m M_i}(s_i^*+\sigma_i hv)(t_i(h)e)\,dv .
\]
For every fixed order, TV smoothness representative on a short closed real interval, analytic known kernel, and uniform bounds on every relevant derivative of the Fourier test on \(K_R\) justify differentiation under the integral. The fixed factor \((1-v)^{3/2}\) is integrable and all remaining derivatives are bounded by per-order constants. Thus \(D_e\) belongs to one-sided \(C^\infty([0,h_0])\), even with complex measures. The right side of (6) is analytic through h=0 by compactness of the projected aggregate and \(t_i(0)>0\).

If an analytic germ T equals \(h^{5/2}D_e(h)\) for h>0 with \(D_e\) one-sided smooth, then T is identically zero. Otherwise the first nonzero Taylor power has finite integer order n, necessarily \(n\ge3\) by boundedness of D; division by \(h^{5/2}\) forces the first nonzero half-integer-power term \(h^{n-5/2}d(h)\), \(d(0)\ne0\). Its derivative of order \(n-2\) is unbounded at zero, contradicting one-sided \(C^\infty\). This also holds for complex coefficients (nonzero leading coefficient). The analytic prefactor on the right of (6) is nonzero; \(t_i'(0)\ne0\) implies that \(\widehat{\mathcal P_m\Gamma_1}(te)=0\) on a nonempty real interval, hence identically as an entire t function. For all e, Fourier uniqueness yields the stated zero projected aggregate. The other group follows from \(\Gamma_1+\Gamma_2=0\). Exactly the same proof applies to the bounded projection \(\mathcal Q_S\), since it is identity minus a finite sum of commuting angular integrals.

Importantly (5) need not hold for the full effective source difference, just the single projected mode. Different modes may obtain their regularity at different contacting endpoints. If q is smooth and conditional differences are TV-smooth after projection, (5) holds; more generally the requirement is directly on the **effective q-weighted difference**. Mere continuous q cannot convert unweighted all-order smoothness to (5) without a further condition.

## 4. Finite-harmonic nonsmooth component and entire row-space restriction

Suppose at one actual contacting endpoint
\[
M_i(s_i^*+\sigma_i x)=M_{\rm reg}(x)+N(x),
\tag{7}
\]
a.e. near zero, where \(M_{\rm reg}\) is one-sided TV-\(C^\infty\) on common compact support and N is any bounded weakly measurable signed measure family with \(\mathcal P_S N(x)=N(x)\) a.e., for a fixed finite symmetric S. This includes an arbitrary number of fixed compact morphology directions with angular support in S and arbitrary bounded measurable spectral coefficients; no finite coefficient rank, radial matrix, analytic color structure or tied shapes are needed. Then \(\mathcal Q_S M_i=\mathcal Q_S M_{\rm reg}\) has a one-sided TV-smooth representative, so §3 implies
\[
\mathcal Q_S\Gamma_1=0,\qquad
\Gamma_1=\mathcal P_S\Gamma_1,\qquad
\Gamma_2=\mathcal P_S\Gamma_2 .
\tag{8}
\]
Thus the entire aggregate characteristic has angular support in S. An individual mode's absence at all real radii means absence of the corresponding rotation weights in its full entire Taylor series, not merely at the contact circle.

To make the complex extension explicit, set \(z_+=k_1+ik_2,\ z_-=k_1-ik_2,\ w=z_+z_-=k_1^2+k_2^2\) for complex k. In these nonsingular linear coordinates the entire \(G_1\) possesses an absolutely locally uniformly convergent power series in \(z_+,z_-\). On real \(k=t e_\phi\), each monomial \(z_+^p z_-^q\) becomes \(t^{p+q}e^{i(p-q)\phi}\). Angular integration at fixed t, followed by uniqueness of the power series in t, shows every Taylor coefficient with \(p-q\notin S\) is zero. Group each permitted weight to write
\[
G_1(k)=\sum_{m\in S}Z_m(k) F_m(w),\qquad
Z_m(k)=
\begin{cases}
z_+^m,&m>0,\\
1,&m=0,\\
z_-^{-m},&m<0,
\end{cases}
\tag{9}
\]
with one-variable entire \(F_m\). Their entire convergence follows, for example, by grouping the coefficients \(p-q=m\) and applying Cauchy estimates on any sufficiently large polydisk in \(z_+,z_-\): for fixed compact w choose disk radius r with \(r^2>\sup|w|\). The resulting geometric series converges absolutely (and finite S). The representation agrees on all real k and hence also as entire functions, or follows directly from the original series.

The already known three contact zeros through order two in t pass to each angular coefficient by bounded angular integration of these finite Taylor derivatives. For each m, that coefficient is \(t^{|m|}F_m(t^2)\); since \(t_*>0\), its contact zero order≥3 is equivalent to \(F_m\) having zero order≥3 at \(w_*=t_*^2\). Hence
\[
F_m(w)=(w-w_*)^3H_m(w),\qquad H_m\ \text{entire}.
\tag{10}
\]
Each nonzero \(F_m\) may have extra zeros. If \(0\in S\), per-color unit flux adds \(F_0(0)=0\); if \(0\notin S\), zero total group difference mass is automatic from angular projection. For S={0}, this reduces exactly to the radial aggregate conclusion of the preceding two-endpoint rank-three refinement, and is independent of that newer proof.

## 5. Actual selected group covariance consequences and true trace guard

Restrict now to the actual true normalized group spatial distribution
\[
P_i^{(r)}=\frac1{m_i}\int_{B_i}q(s)\mu_s^{(r)}\,ds,\qquad
m_i=\int_{B_i}q(s)ds>0,\quad r=1,2.
\]
The signed difference is \(\Gamma_i/m_i\), and its mean and raw second tensor differences are precisely its first and second spatial moments. Since the support is compact these moments are finite. They can be extracted from the homogeneous degrees one and two of (9), or directly by rotation characters in (2):

- Dipole mean differences lie only in angular modes \(m=\pm1\). Thus absence of both \(\pm1\) implies equality of the true group means across worlds.
- Trace-free raw second tensor components lie only in \(m=\pm2\): the two real components are real and imaginary parts of the integral of \((X_1+iX_2)^2\). Thus absence of both \(\pm2\) implies equality of trace-free **raw** second moments.
- Raw second trace lies only in m=0, since \(|X|^2\) is rotation invariant. Thus absent mode 0 implies equality of raw second traces.

For these assertions one can alternatively integrate the respective polynomial test against (2): a polynomial character of rotation weight j encounters \(\int e^{im\theta}e^{ij\theta}d\theta\), zero unless \(m=-j\). Symmetry of S removes the sign ambiguity. All claims apply separately to each true group since both aggregate projected differences vanish for excluded modes.

Central covariance requires subtracting the group mean outer product. **Excluding \(\pm2\) alone does not generally identify the central spin** if dipole differences remain possible. If \(\pm1\) are also excluded, or if the two actual group means are known equal by an independent prior, then the trace-free raw equality equals trace-free central covariance equality. Under that mean guard the covariance difference is scalar I. If actual selected covariance traces are additionally known equal (a genuine fixed common selected trace or equivalent exact trace information, not simply positivity or a floor), full true covariance matrices agree. If \(0\notin S\) as well, this common trace equality follows directly from the raw trace equality and common mean. Under the respective accepted target-specific intrinsic isotropy and positive trace/pullback premise, full covariance equality yields the same shear; normalized spin generally can still vary when true trace differs. No claim for a further varying within-band target weighting.

In particular, for the finite nonsmooth harmonic set \(S=\{0,-4,4\}\), the actual true group means and trace-free central covariance tensors agree; with common true covariance trace the groups' whole covariance is identified. For \(S=\{-4,4\}\), mean, spin and trace agree without additional same-trace information. More generally the single-mode lemma §3 means one need not restrict all nonsmooth angular modes: it is enough that both dipole projected differences and both spin-2 projected differences are one-sided TV-smooth at a contacting endpoint (potentially different endpoints for different modes), with mode 0 similarly smooth or common trace supplied to obtain full covariance equality. Uncontrolled other angular modes and arbitrarily complex spectral variation may remain. This is an exact structural row-specific sufficiency, not an assertion that any physical scene automatically satisfies this hypothesis.

**Scope.** Fixed known exceptional hard-annular geometry, actual equal union field and its already proved exact clipped-field split, one local effective signed difference regularity condition. Angular projectors are legitimate bounded signed-measure operations used only in the proof, their rotated support contained in a common ball, and no TV-continuity assumption on rotations of atoms. The result neither establishes a general nonsmooth identifiability theorem nor constructs an alias with nonsmooth excluded modes. No practical calibration, new apparatus, finite noisy continuation, numerical work or reruns. Independent audit requested of angular projection measure definition/commutation, complex half-integer separation and entire harmonics, and raw vs central trace guards.
