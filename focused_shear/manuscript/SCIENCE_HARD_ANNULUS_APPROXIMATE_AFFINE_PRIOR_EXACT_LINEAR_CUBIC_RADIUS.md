# Exact-law robust-prior cubic covariance ambiguity is of order source TV error

**Archival status:** independent mathematical and physical-scope PASS in the stated fixed actual source/operator class. Exact-law error floor and statistical bounds are distinct; no matched joint minimax, practical dose, or universal source statement.

**New fixed-model analytical candidate, independent mathematical and physical review required.** Match the deterministic ambiguity radius above and below, for one calibrated hard-annular geometry and normalized positive cubic target. The nearby polynomial family need not be known to the estimator. The lower uses an actual positive compact centered full optical alias scaled inside the source-prior neighborhood, not a finite-aperture signal approximation. No optical computation, finite-photon dose claim or general all-pupil lower.

## 1. Fixed optical model, actual approximate prior and target

Fix the known normalized real hard annulus \(D_1-D_\rho,\ \rho=1/2\), reciprocal outer cutoff \(s\in[1,3]\), known normalized incident density \(q(s)=1/2\), unit efficiency, zero chromatic displacement. Its true physical normalized OTF is
\[
 H_\rho(rs)=[H_c(rs)+\rho^2H_c(rs/\rho)-2C(rs)]/(1-\rho^2)
\]
with actual clipped clear and cross transfers. Observe the exact complete ordinary registered square HIT/true complement MISS field on any nonempty open 2D pose patch, denoted \(\mathcal Y(\mu)\) for an actual conditional sky family \(\mu_s\). Work in one common fixed radius-\(R>0\) spatial disk in the registered coordinates.

Define the class \(\mathcal P_1\) of measurable actual nonnegative unit conditional laws supported in that disk with affine-in-color measure representation \(\mu_s=\nu_0+s\nu_1\), unknown compact **signed** coefficient measures but actual positive probabilities at every color (or a.e. with natural continuous representative). Let
\[
 \mathcal C_\varepsilon
 =\left\{\mu:\ \exists\tilde\mu\in\mathcal P_1,\quad
     \int_1^3 q(s)D_{\rm TV}(\mu_s,\tilde\mu_s)ds\le\varepsilon\right\},
 \quad
 D_{\rm TV}(P,Q)=\tfrac12\|P-Q\|_{\rm TV,total}.
\tag{1}
\]
All actual \(\mu_s\) are unit nonnegative compact probabilities in the same R disk, with no actual affine restriction. This is a union of actual probability-TV neighborhoods of the positive affine class, not assumed that the approximating affine family itself is known to the estimator. A fixed known tied source baseline neighborhood is a valid subclass and suffices for the lower. The true target is the fixed normalized positive cubic weight
\[
 a(s)=s^3/10,\qquad \int_1^3 q a=1.
\]
Write \(\Sigma_a(\mu)\) for the true central covariance of the selected actual spatial probability \(\int q(s)a(s)\mu_s ds\). In this optical geometry the scaled clear supports overlap and cross supports touch, so the broad independently varying source inverse model does not identify the cubic target, whereas the exact affine prior (\(\varepsilon=0\)) does via its two known \(1,s\) rows. All constraints concern the actual registered pre-optics conditional sky law, not an intrinsic-coordinate morphology neighborhood after unknown shear.

Define the deterministic exact-law minimax radius for the actual approximate prior:
\[
 \mathfrak R(\varepsilon)
  =\inf_\mathcal E\ \sup_{\mu\in\mathcal C_\varepsilon}
         \|\mathcal E(\mathcal Y(\mu))-\Sigma_a(\mu)\|_{\rm op}.
\tag{2}
\]
Here \(\mathcal E\) is a map of the **exact** optical law to a symmetric covariance estimate; the error is matrix operator norm. There is no requirement of finite samples or a numerically feasible inversion.

**Claim.** For all sufficiently small positive \(\varepsilon\), this radius is of order \(\varepsilon\) under the fixed baseline reserve used in the construction below: an explicit upper coefficient depending only on R and target row discrepancy, and a strictly positive lower coefficient depending on one fixed admissible broad optical null and its physical normalization. In particular a nonzero deterministic ambiguity persists for every positive prior radius, even with the exact complete optical field and perfect registration.

## 2. Uniform upper over the entire union prior, using the actual \(1,s\) rows

The accepted calibrated hard-annulus broad model determines the true raw first and raw second moments against spectral weights \(1,s\) from the two actual central signed analytic germs of its one physical field, with the known conditional unit-mass correction before taking second jets. This is valid for arbitrary independently varying compact unit source laws, not just \(\mathcal P_1\). Equality of square laws on an open patch extends to the full optical Fourier field by compact-frequency analyticity and de-aperture off the square zeros. No stable noisy continuation assumed.

Write \(R_\ell^{(j)}(\mu)=\int q(s)s^\ell\int x^{\otimes j}\mu_s(dx)ds\) for \(\ell=0,1\), \(j=1,2\). These are exactly known from the actual field. Choose numbers \(\lambda_0,\lambda_1\) so that the residual \(b(s)=a(s)-\lambda_0-\lambda_1s\) is orthogonal to \(1,s\) under the known q. On this uniform band
\[
 E_q s=2,\quad E_qs^2=13/3,\quad E_qs^3=10,\quad E_qs^4=121/5,\quad
 E_q[as]=121/50.
\]
Solving the regular two-row system gives
\[
 \lambda_0=13-6(121/50)=-38/25,\qquad
 \lambda_1=-6+3(121/50)=63/50,\qquad
 b(s)=(5s^3-63s+76)/50.
\]
These constants are estimator coefficients, not positive photon-routing probabilities. The exact sup norm is
\[
 \|b\|_{\infty,[1,3]}=11/25 .
\tag{4}
\]
Indeed \(b''(s)=30s/50>0\), the endpoint values are \(18/50,22/50\), the unique interior critical point \(\sqrt{21/5}\) is a minimum with value \((76-42\sqrt{21/5})/50\), strictly above \(-22/50\) because \(\sqrt{21/5}<7/3\). The upper endpoint reaches \(22/50=11/25\).

For *every* approximating affine \(\tilde\mu_s\in\mathcal P_1\), the residual moment pairing is zero by these two orthogonality equations, since its spatial raw tensors depend affinely on s. Thus for any actual \(\mu\) in (1) and any witness \(\tilde\mu\),
\[
 M_a^{(j)}(\mu)-[\lambda_0 R_0^{(j)}(\mu)+\lambda_1 R_1^{(j)}(\mu)]
 =\int q b(s)\,[M_j(\mu_s)-M_j(\tilde\mu_s)]ds.
\tag{5}
\]
Here \(M_a^{(j)}(\mu)\) denotes the target actual j-th raw tensor. The witness does not enter the estimator. A directional linear test on the R disk has range length \(2R\); a directional square test has range length \(R^2\). Their expectation differences are bounded by those range lengths times probability TV, and taking directional suprema gives
\[
 e_1\le 2R\,(11/25)\varepsilon,\qquad
 e_2\le R^2(11/25)\varepsilon
\tag{6}
\]
for the mean and raw second moment errors in (5). This is a direct residual identity using exact actual raw moment rows, not an analytic branch inversion under approximate data.

Let \(\widehat m\) be the Euclidean projection of the first row-based estimate onto the radius-R ball, and \(\widehat Q\) the raw second row-based estimate. Projection cannot increase mean error relative to the true selected mean inside that ball. Set \(\mathcal E=\widehat Q-\widehat m\widehat m^\top\). If \(m,Q\) are the true target raw rows,
\[
 \|\mathcal E-\Sigma_a(\mu)\|_{\rm op}
 \le e_2+(\|m\|+\|\widehat m\|)e_1
 \le \frac{11}{5}R^2\varepsilon .
\tag{7}
\]
This is a valid deterministic symmetric matrix estimator; it need not itself be represented by an exact compact candidate source. Thus \(\mathfrak R(\varepsilon)\le(11/5)R^2\varepsilon\). Every exact optical law fiber in the union prior has diameter at most \((22/5)R^2\varepsilon\), by comparing each target to the same estimate. For \(\varepsilon=0\) we recover exact target identifiability of the positive affine prior; indeed the separately audited affine signed-measure row theorem gives full conditional shape recovery then.

## 3. Lower embed one fixed accepted broad spin alias around a tied positive baseline

Fix a smooth centered radial unit density \(p(x)\) in the radius-R disk, with positive floor \(\kappa>0\) on some strictly inner compact disk supporting a smooth centered radial nonnegative unit bump \(\chi\). This is one fixed tied positive source and lies in \(\mathcal P_1\). Its exact law is \(\mathcal Y(p)\). Make the usual admitted strict selected tensor/support reserve if one also wants physical selected isotropic inverse pullbacks; the covariance result only needs the fixed actual positive reserve here.

Use the independently accepted broad hard-annular strict-overlap cubic cofactor null optics_annular_strict_circle_cutoff_overlap_general_cubic_target_vector_alias_20261223.md at the present \(\rho=1/2,[1,3]\) (strict overlap \(\rho U=3/2>L\)). Fix **one** nonzero nonnegative smooth compact spectral auxiliary \(b_{\rm spec}\) in a paired low interval \(I\Subset(1,3/2)\) with disjoint \(I/\rho\) in the actual band, e.g. \(I=(9/8,11/8)\). Its accepted three-clear/two-cross physical vector cofactor yields a real finite-polynomial-in-\(z=r^2\) spectral amplitude \(F(s,z)=\sum_m z^m f_m(s)\) against actual Lebesgue \(ds\), paired high-coordinate Jacobian included, all coefficients smooth bounded compactly supported within the band. It has the exact full physical null
\[
 \int_1^3 H_\rho(rs)F(s,r^2)ds=0\quad\text{for every real }r\ge0 ,
\]
and its cubic normalized target DC pairing is the verified nonzero scalar
\[
 J=\int_1^3 a(s)f_0(s)ds
 =54(1/10)(1-\rho^2)(\rho^{-3}+\rho^{-4})\int_I s^{11} b_{\rm spec}(s)ds
 >0.
\tag{8}
\]
This is the actual five-row vector-cofactor proof with the two mixed optical overlap rows and physical weak cutoffs, not a formal color moment null or quadrature-core transfer. Fix the bump, coefficients and all this geometry once; no \(\varepsilon\)-dependent optical recomputation or change of class is needed.

Let \(T=\partial_1^2-\partial_2^2\) and define the real signed density perturbation
\[
 v_s(x)=q(s)^{-1}\sum_m f_m(s)(-\Delta_x)^m T\chi(x).
\]
It is uniformly bounded, compact on the common spatial signed support disk, every conditional mass and first moment zero. The \(q^{-1}\) is the actual conditional correction in the physical mixture, with a fixed positive floor to justify boundedness. Its full optical Fourier contribution is \(\widehat{T\chi}(k)\int H_\rho(|k|s)F(s,|k|^2)ds=0\). Thus adding any common scalar amplitude within positivity reserve leaves exactly the full actual optical intensity of p, hence the registered true HIT/MISS law everywhere.

Define its fixed actual source-TV amplitude constant
\[
 C_v=\frac12\int_1^3q(s)\|v_s\|_{L^1}ds\in(0,\infty).
\tag{9}
\]
Finiteness follows from bounded coefficients and compact finite spatial derivatives. It is strictly positive because the nonzero cubic second-moment pairing (8) rules out a vanishing signed density almost everywhere. Let \(t_{\max}>0\) be a fixed permitted positivity amplitude, e.g. \(\kappa/(2\sup_{s,x}|v_s(x)|)\) or its minimum with any desired strict selected tensor/support reserve bound. For \(0<\varepsilon\le\varepsilon_0=C_v t_{\max}\), set \(t=\varepsilon/C_v\), and take
\[
 \mu^{(\pm)}_s(x)=p(x)\pm t v_s(x).
\]
Both are genuine nonnegative unit source densities with conditional center zero and common R support. They are each at exactly probability-TV distance \(\varepsilon\) from the same fixed tied p family:
\(\int qD_{\rm TV}(\mu^{(\pm)}_s,p)=\frac{t}{2}\int q\|v_s\|_1=t C_v=\varepsilon\).
Thus both are in the actual prior (1), and indeed in a single common baseline neighborhood; no need to compare different nearest affine models to obtain this lower.

Their exact complete actual optical laws coincide with each other and with that of p, not merely on a finite native mask or up to numerical precision. Their true selected centers are zero. Since \(\int xx^\top T\chi=2\operatorname{diag}(1,-1)\) and higher spatial derivatives vanish against quadratic tests, the normalized selected covariances differ by
\[
 \Sigma_a(\mu^{(+)})-\Sigma_a(\mu^{(-)})
 =4tJ\,\operatorname{diag}(1,-1)
 =\frac{4J}{C_v}\varepsilon\operatorname{diag}(1,-1).
\tag{10}
\]
This is an exact positive contrast along the actual centered population tensor with equal trace. Any covariance estimate based only on the exact law takes the same value for both, so the triangle inequality forces max operator-norm error at least half of (10). The same conclusion holds for estimation of the single axis variance \((\Sigma_a)_{11}\). Hence from (7),(10)
\[
 \boxed{\quad (2J/C_v)\varepsilon
       \ \le\ \mathfrak R(\varepsilon)
       \ \le\ (11/5)R^2\varepsilon,\qquad
       0<\varepsilon\le\varepsilon_0.\quad}
\tag{11}
\]
The diameter of the particular exact optical law fiber of p is at least \(4J\varepsilon/C_v\); the universal fiber-diameter upper over the union prior above is \(22R^2\varepsilon/5\). Coefficients and positive allowable radius depend on the fixed compact spatial reserve and the one fixed exact null, so no universal lower constant, practical contrast magnitude or uniform result as support shrinks is asserted. This matches only the deterministic order in probability-TV prior approximation error for this actual target and calibrated optical model.

## 4. Scope: identifiability versus sample noise and other target weights

The lower is a physical **exact-equality** alias of actual source laws, not a statement that two raw images are merely \(\varepsilon\)-close, not a finite-field-of-view tail loss, and not a finite-noise inference from the earlier approximation covariance debit. All photo-count likelihoods generated by this same ordinary optical law and common permitted observation protocol remain equal; (11) is already an exact-law deterministic radius, not a newly claimed finite-sample rate or dose requirement. Additional genuine source-dependent labels may distinguish the pair, and are not covered.

The underlying full optical law in this geometry does identify the \(1,s\) target rows throughout the broad compact class (and the accepted broad hard-annular classifier shows cubic is outside its row space here). Hence if a normalized positive target lies inside the broad actual identifiable row space, the exact-law target error is already zero everywhere, and scaling broad nulls cannot supply this positive ambiguity floor. For other fixed bounded weights outside that row space, a similar lower requires an actual admissible null with nonzero chosen target pairing; a matching approximate-prior upper additionally requires a recovered moment-row representation on the approximating class with a bounded target residual. No general lower/upper for arbitrary unbounded targets, unsupported polynomial classes, noncentral branch-noise inversion, other pupils or arbitrary color fractions is claimed here.

The elementary intrinsic-isotropy shear interpretation, if separately required, would need actual positive selected tensor and support slack under each inverse pullback. This theorem directly controls the true selected **covariance** on the stated actual sky-profile TV neighborhood, not an implicit neighborhood of intrinsic morphologies. No numerical work or instrument claim.
