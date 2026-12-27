# Parabolic pupil: hole confinement and exact joint uniqueness for separated regular boundary supports, even inside a larger admitted disk

**New support-geometry extension of the one-singular-world theorem, with a compact Helmholtz approximation argument.** In the fixed known normalized compact parabolic radial pupil \(A(\xi)=(1-|\xi|^2)_+\), true full ordinary registered square HIT/MISS equality forces any broad positive competitor of a spatially singular true world on a **compact planar null set N** to have no spatial mass in the unbounded component of \(\mathbb R^2\setminus N\), regardless of the original larger admitted compact spatial support. This follows from the actual optical differential parity and AC weighted marginal via a nonnegative superharmonic confinement argument. Hence if complement connected (no bounded holes), full unknown joint law is exactly identified outright. If N consists of the boundaries of finitely many positively separated regular domains, with connected exterior of their filled union and the stated Dirichlet regularity, the confinement plus localized Helmholtz tests eliminate all bounded holes, so still exact joint uniqueness against a broad positive competitor, even if its original admitted region is much larger. In particular a closed interior circle inside a larger admitted disk, and finitely many pairwise separated interior circles, qualify. The localization step is justified by uniform compact Helmholtz Runge approximation proved below through a finite-measure annihilator and elementary outgoing-potential/Rellich argument, together with the previously verified primary single-domain Herglotz density. No arbitrary touching/shared boundary or pathological-hole theorem, no actual nonidentifiability construction, finite count/statistics or numerical work.

## 1. Held actual parabolic full ordinary law and source premise

Same fixed known normalized radial parabolic amplitude \(A(\xi)=(1-|\xi|^2)_+\), true normalized incoherent nonnegative PSF, calibrated positive finite reciprocal outer cutoff bracket \(s\in[L,S]\subset(0,\infty)\), unit admitted gain, zero chromatic offset, fixed known registered finite square, known common compact spatial admission \(K_{\rm adm}\) (e.g. larger disk). Unknown true joint positive probabilities \(P^\pm(ds,dx)\) on \([L,S]\times K_{\rm adm}\), with arbitrary unknown possibly different spectra including atoms and arbitrary conditional spatial morphology. Compare actual ordinary one HIT or pooled true MISS per incident, exact complete mean equality on nonempty open real 2D registered pose patch. In particular not a two-line record for broad sources. Assume true positive world's integrated spatial marginal \(Q^+\) supported on a compact planar area-zero set \(N\subset K_{\rm adm}\). Closedness of N is essential to the following complement-component argument; no taking closure of arbitrary null support (which could be area-full).

Use prior independently accepted parabolic full-law optical identities (author `the corresponding research theorem`, independently reviewed Redteam theorem `the corresponding research theorem`). Let \(\Delta=P^+-P^-\) finite signed joint, \(\mu_\beta(E)=\int_{[L,S]\times E}s^\beta d\Delta\) weighted signed spatial marginals, \(\mu_0=Q^+-Q^-\), spatial Laplacian \(\Delta_x\) distinct from signed joint Δ. Exact native signed parity of this literal apodizer (even part \(1-6y^2\)) and complete actual square field give
\[
 \mu_0+6\Delta_x\mu_2=0,\qquad
             \mu_2\ll \mathcal L^2.
\tag{1}
\]
The latter by all-angle O(|k|^-2) bound from parity. Also actual complete equality implies for **all real** k
\[
 F(k)=\int H(s|k|)e^{-ik\cdot x}d\Delta=0 .
\tag{2}
\]
Indeed actual square compact-bandwidth real analytic pose equality extends to plane; square factor nonzero on dense real subset and F continuous yields all real frequencies, including sinc-zero lines. H here the literal normalized parabolic physical clipped autocorrelation, \(H(y)>0\) on \(0\le y<1\) (positive pupil amplitudes on open overlap of interiors) and zero at/above1. No measured extra Fourier channels. Previous actual native exterior hierarchy proves the **entire joint Δ=0 if the spatial projection of \(|\Delta|\) is singular**. It uses compact source support and unknown spectra, not an original disk shape assumption. Here aim to derive that singular signed-support premise from one truth N under stated geometry.

## 2. General compact-null truth confinement to its filled hull (no Runge input yet)

Since the true positive \(s^2\)-weighted spatial marginal is supported on N and the actual \(\mu_2\) is AC, its signed restriction to null N vanishes. Off N the positive reference contribution is zero. Thus globally
\[
 \mu_2=-U(x)dx,\quad U\in L^1(\mathbb R^2),\ U\ge0,\
          \operatorname{supp}U\subset K_{\rm adm}\ \text{up to null sets},
 \qquad \Delta_x U=\mu_0/6
\tag{3}
\]
as distributions. No assumed equal weighted scalar incident masses (unknown spectra). On every open subset of \(\mathbb R^2\setminus N\) one has \(\mu_0=-Q^-\le0\), hence \(\Delta_xU\le0\) there in distributional measure sense.

Let \(O_\infty\) be the unbounded connected component of \(\mathbb R^2\setminus N\), unique since N compact (outside a sufficiently large disk connected). Define its **filled hull**
\[
 K_N=\mathbb R^2\setminus O_\infty ,
\]
compact, equal to N plus all bounded open complementary components. We claim \(U=0\) a.e. throughout \(O_\infty\). A direct distribution-safe superharmonic proof avoids any assumed smoothness or traces across N: choose any x∈\(O_\infty\). This open connected subset of Euclidean space path-connected. Join x by a compact continuous path inside \(O_\infty\) to a point in an open ball disjoint from the compact \(K_{\rm adm}\) and its small neighborhood. The path stays a positive distance from N since compact and disjoint from closed N. Thicken a finite chain of small overlapping balls covering the path to a bounded open connected set V with \(\overline V\subset O_\infty\), containing a neighborhood of x and a smaller exterior-of-\(K_{\rm adm}\) ball. Let \(U_\epsilon=U*\rho_\epsilon\) for a nonnegative smooth compact mass-one mollifier supported in radius ε. For small ε below the positive distance of \(\overline V\) to N and the exterior ball margin, \(U_\epsilon\ge0\) smooth, \(\Delta U_\epsilon=(\Delta U)*\rho_\epsilon\le0\) on V (all testing actual finite measure restricted to the region off N), and \(U_\epsilon=0\) on the exterior ball because U compact supported. Classical strong minimum principle for smooth nonnegative superharmonic functions on connected V forces \(U_\epsilon=0\) throughout V (also follows from mean-value superharmonic inequality at any zero point, zero set locally open). Pass ε→0 in L¹loc gives U=0 a.e. on V, in particular a neighborhood of x. Countable subcover of \(O_\infty\) gives the claim. No zero trace on N, regularity of N, capacity assumption, or distribution point evaluation needed.

Now on \(O_\infty\) truth contributes no true s²-weighted measure, so actual \(\mu_2|_{O_\infty}=-T_2^-|_{O_\infty}\) where \(T_2^-(E)=\int_{[L,S]\times E}s^2dP^-\) positive. Claim U=0 implies this positive measure zero. Since \(s^2\ge L^2>0\), \(Q^-(O_\infty)=0\). Thus **the broad positive competitor is confined to the filled hull \(K_N\)**, regardless of the larger original \(K_{\rm adm}\). Same true law; we are proving support, not imposing a new prior.

In particular if \(\mathbb R^2\setminus N\) connected (no bounded complementary holes), \(K_N=N\) and both worlds forced onto the same compact null N. Signed spatial variation singular because \(|\Delta|\le P^++P^-\). The established full parabolic singular-variation theorem now gives \(\Delta=0\). This includes some spatial supports of positive Sobolev capacity (e.g. a fixed compact straight segment whose complement connected), no need arbitrary polar assumption or independently supplied spectral moments. It is a theorem for compact no-hole N, not for all area-null Borel sets with possibly noncompact null closure.

## 3. A uniform compact Helmholtz Runge lemma for separated support sets

We require localized positivity tests on a possibly disconnected filled hull. To avoid overinterpreting the previously verified primary Herglotz density theorem's “domain” (connected regular D), use the following elementary compact-solution approximation fact. This is a standard Helmholtz Runge / Rellich mechanism, not claimed new PDE theory.

**Lemma.** Fix \(\kappa>0\), compact \(K_0\subset\mathbb R^2\) whose exterior \(\mathbb R^2\setminus K_0\) is connected. If a real-valued \(\psi\) is smooth and solves \((\Delta_x+\kappa^2)\psi=0\) in an open neighborhood V of \(K_0\) (V may be disconnected), then its restriction to \(K_0\) can be uniformly approximated by finite real linear combinations of \(\cos(\kappa e\cdot x),\sin(\kappa e\cdot x)\) with real unit vectors e. No regularity of the compact boundary or non-eigenfrequency condition needed for this particular neighborhood-solution statement.

Proof by Hahn–Banach/finite measure dual. Suppose \(\psi|_{K_0}\) not in the closed real span of such restrictions in \(C(K_0;\mathbb R)\). Then a bounded real linear annihilator separates it, represented by a finite real signed Radon measure m on \(K_0\); \(\widehat m(\kappa e)=0\) for every real e because both cos and sin rows vanish. Use the standard outgoing planar Helmholtz fundamental solution \(\Phi_\kappa(z)=\frac i4 H_0^{(1)}(\kappa |z|)\), with \((\Delta_x+\kappa^2)\Phi_\kappa=-\delta_0\). Its sign can be seen from its logarithmic singularity \(-(2\pi)^{-1}\log|z|\) and \(\Delta\log|z|=2\pi\delta_0\); it solves Helmholtz away from 0. It is locally integrable. The potential
\[
 u=\Phi_\kappa*m
\]
is thus locally L¹ by compact measure Fubini, smooth Helmholtz solution outside \(K_0\), and satisfies \((\Delta_x+\kappa^2)u=-m\) as distributions globally. Standard fixed-order outgoing Hankel asymptotic \(H_0^{(1)}(r)=\sqrt{2/(\pi r)}e^{i(r-\pi/4)}(1+O(1/r))\), together with \(|r\theta-y|=r-\theta\cdot y+O(1/r)\) uniformly in \(y\in K_0,\theta\in S^1\), gives for r large:
\[
 u(r\theta)=c_\kappa r^{-1/2} e^{i\kappa r}
                           \widehat m(\kappa\theta)+O(r^{-3/2})
            =O(r^{-3/2})
\]
uniformly in angle. Only compact support and finite m TV used; fixed \(\kappa>0\). This is the usual zero far-field Rellich situation.

For explicit exterior-zero justification, outside a ball containing \(K_0\) take each angular Fourier coefficient \(u_n(r)=(2\pi)^{-1}\int u(r,\theta)e^{-in\theta}d\theta\). It satisfies the radial fixed-n Bessel ODE of order |n| from the smooth Helmholtz equation. Its general exterior solution is \(a_n J_{|n|}(\kappa r)+b_n Y_{|n|}(\kappa r)\) with complex constants. Standard fixed-order Bessel large-real-argument expansions have leading \(r^{-1/2}\) cosine and sine quadratures respectively, with \(O(r^{-3/2})\) errors (the same standard asymptotic as the Hankel formula). Since each \(u_n(r)=O(r^{-3/2})\), multiplying by \(\sqrt r\) and taking sequences of r with fixed quadrature phase 0 and \(\pi/2\) forces both constants zero. Angular Fourier uniqueness yields \(u=0\) outside that ball. Since exterior of \(K_0\) connected and u smooth Helmholtz, hence real analytic there (real/imaginary parts), analytic unique continuation gives u=0 everywhere outside \(K_0\). Equivalently distributional support u⊂\(K_0\).

Choose \(\chi\in C_c^\infty(V)\) equal1 in a neighborhood of \(K_0\), possible since \(K_0\) compact in V. Then
\[
 \int_{K_0}\psi\,dm
  =-\langle u,(\Delta_x+\kappa^2)(\chi\psi)\rangle=0
\]
because the latter smooth test identically zero near support u (χ constant and ψ Helmholtz). Contradiction. This proves uniform C(K_0) closure statement. It is only a mathematical approximation by finite plane-wave solutions, no optical field observations, and requires ψ solving in a neighborhood; we do not simply assert a discontinuous or boundary-only extension lies in that closure.

## 4. Separated regular domains: construct localized tests on the entire filled hull

Assume N is the union of boundaries \(\partial D_1,\ldots,\partial D_J\) of finitely many bounded connected Lipschitz Jordan-type domains \(D_j\) (each exterior connected), whose compact closures are pairwise positively separated:
\[
 \operatorname{dist}(\overline D_j,\overline D_l)>0
                            \quad(j\ne l).
\]
Assume the exterior of their compact filled union \(K_{\rm fill}=\bigcup_{j=1}^J\overline D_j\) is connected (explicit geometric condition). For true unknown boundary distributions, require for each domain its positive real first Dirichlet eigenfunction \(\phi_j\) with eigenvalue \(\lambda_j=\kappa_j^2>0\) belong to \(H^{1,p_j}(D_j)\) for some \(p_j>2\) with continuous zero boundary values. Regular smooth bounded Jordan domains meet the stated eigenfunction regularity; e.g. disks, regular circles as boundaries. The domains/guards stipulated geometric, not inferred from the data; neither φ_j extension across original boundary nor common eigenfrequency across domains assumed.

The boundaries are compact planar null sets; their complement decomposes into the D_j and the connected exterior of the filled union, so the filled hull in §2 is exactly \(K_N=K_{\rm fill}\). Thus actual competitor already confined to this compact union, even though original admitted \(K_{\rm adm}\) may have been a much larger disk. Truth of course in N.

Define localized nonnegative continuous profile \(v_j\) on the **whole filled union** by \(v_j=\phi_j\) on \(\overline D_j\), and \(v_j=0\) on all other \(\overline D_l\). It is positive precisely in open D_j (φ_j positive interior), zero on all boundaries and all other components. Need uniform approximation on this entire comparison support at the *single* κ_j circle, not just within one hole while allowing arbitrary unknown contributions elsewhere.

Use the previously verified primary Herglotz density theorem of Kow–Salo–Shahgholian, *On Positivity Sets for Helmholtz Solutions*, Vietnam Journal of Mathematics **51** (2023), 985–994, [DOI 10.1007/s10013-023-00646-y](https://doi.org/10.1007/s10013-023-00646-y), Proposition 2.2 ([author PDF p.4](https://users.jyu.fi/~salomi/pub/KowSaloShahgholian2022.pdf#page=4)). On each individual bounded Lipschitz connected domain D_j with connected exterior, for fixed \(\kappa_j>0,\ p_j>2\) it gives real global Herglotz solutions \(\psi_{j,n}\) converging to the actual φ_j in \(H^{1,p_j}(D_j)\), hence uniformly on \(\overline D_j\) by Sobolev embedding. No eigenvalue exclusion (κ_j is deliberately a first Dirichlet frequency). We use this primary theorem on **one domain at a time**, not assume its "domain" version extends automatically to a disconnected set.

For each n choose pairwise disjoint open neighborhoods \(V_l\) of the positively separated closures. Define an auxiliary real local Helmholtz solution in \(\bigcup_l V_l\) by \(\psi_{j,n}\) on V_j and 0 on every V_l (l≠j). Both solve \((\Delta_x+\kappa_j^2)v=0\) there (Herglotz global, or zero), disjointness removes boundary matching. This function is a genuine neighborhood solution of one frequency on a neighborhood of the whole compact union \(K_{\rm fill}\). Apply the compact Runge lemma §3 to this solution, producing finite real wave sums \(\Phi_{j,n}\) at that frequency uniformly within e.g. 1/n on \(K_{\rm fill}\). Since \(\psi_{j,n}\to\phi_j\) uniformly on \(\overline D_j\) and exactly zero on other components by construction, diagonal sequence yields
\[
 \|\Phi_{j,n}-v_j\|_{C(K_{\rm fill})}\longrightarrow0.
\tag{4}
\]
No derivative approximation across any actual hole boundary needed. For disks the first stage could simply use the explicit whole-plane Bessel J0 profile near its own disk and local zero elsewhere; general regular separated domains handled by this two-stage argument even without analytic eigenfunction extension.

An optional compact polar/null residual set N0 known **separated by positive distance** from all closures may be included if \(\mathbb R^2\setminus(K_{\rm fill}\cup N_0)\) remains connected (explicit condition, e.g. finite isolated outside points). Then filled hull becomes \(K_{\rm fill}\cup N_0\), add an open neighborhood of N0 disjoint from all V_j and assign zero there in each local construction; compact Runge lemma still applies on that connected-exterior filled union. We do not assert any automatic such separation or complement topology for arbitrary polar sets; the main separated-domain result takes N0 absent. Either way the true support N is the boundaries (plus that separated null residual), so \(v_j=0\) on N.

## 5. Localized actual two optical rows eliminate each entire hole

For fixed j, each global finite real plane-wave sum \(\Phi_{j,n}\) solves \(\Delta_x\Phi_{j,n}=-\kappa_j^2\Phi_{j,n}\) on the plane, at one genuine frequency radius \(\kappa_j\). Linearly combine actual Fourier identities (2) at its finite frequencies:
\[
 \int H(s\kappa_j)\Phi_{j,n}(x)d\Delta=0.
\]
This is consequence of true complete actual law, no extra frequency observations even at square-factor zeros (continuity already used). For the distributional parity row (1) test with \(\chi\Phi_{j,n}\), cutoff χ smooth compact equal1 on a neighborhood of the confined compact support; then Δ_x on support equals \(-\kappa_j^2\Phi_{j,n}\). Thus additionally
\[
 \int (1-6\kappa_j^2s^2)\Phi_{j,n}(x)d\Delta=0.
\]
Only after these tests on global smooth functions pass through the uniform value limit (4). All spectral factors bounded on admitted [L,S], Δ finite and already confined, so
\[
 \int H(s\kappa_j)v_j(x)d\Delta
  =\int (1-6\kappa_j^2s^2)v_j(x)d\Delta=0 .
\]
No approximation of derivatives at hole boundaries needed. Actual true P^+ supported on N where v_j=0, so both rows for P^- integral alone equal zero. Positivity \(P^-\ge0,\ v_j\ge0\) on **entire** confined union and physical \(H(s\kappa_j)>0\) for sκ_j<1 imply P^- has no mass in \(D_j\) at colors sκ_j<1. For remaining possible interior mass in D_j at sκ_j≥1, the parity weight \(1-6\kappa_j^2s^2\le-5\) while \(v_j>0\); all other spatial components give v_j=0. Therefore second row impossible unless P^- assigns zero total mass to D_j. This argument requires neither common eigenfrequency nor each κ_j below all optical cutoffs. It is separate exact weighted test at each hole's eigenfrequency, not new optical observations.

Do this for every j (finite); all interior holes eliminated. Outside filled hull already removed by §2. Competitor thus supported on N (plus permitted separated compact null residual if any, already in truth N). Signed variation projection singular, so previous full parabolic singular-variation theorem yields
\[
 \boxed{P^+=P^-}
\]
as entire true joint positive probabilities, including unknown spectra and conditional spatial laws a.e. under recovered spectral measure. No spectral weight moment externally known or equal by assumption, no count.

## 6. Direct consequences and strict boundary

- Any compact planar null truth support **without bounded complementary holes**: §2 alone forces same support, hence full unknown joint equality via singular variation. Includes a compact line segment or other positive-capacity compact arc with connected complement, not only Sobolev-polar sets. Requires closed compact null N and actual one true world supported there; no automatic closure of any Borel null set.
- One regular closed interior circle (any radius>0) inside larger admitted disk: confinement shrinks comparison to its true closed inner disk; the previous explicit positive J0 boundary Helmholtz test (or J=1 theorem here) eliminates its interior. Does not matter competitor originally permitted in much larger domain. Similarly finitely many separated interior circles whose disk closures disjoint satisfy all stated guards, hence full unknown joint equality even against broader positive compact admission.
- Finitely many separated regular Jordan domains as specified: localization on actual confined union through compact Runge and separate Dirichlet approximation, then same optical two-row positivity. No analytic boundary extension of each true eigenfunction required given its H^{1,p}, p>2 regularity and individual connected exterior. This is not an approximation of arbitrary nonsmooth boundary data.
- No claim for touching closures, internal curves with adjacent/shared holes, arbitrary infinitely many components, disconnected exterior of target compact union, or arbitrary compact area-zero sets with pathological regularity beyond the proved no-hole case. In particular does not infer an actual alias in such cases. All localized approximation guards explicit; not a new generic Runge novelty or proof of arbitrary one-singular-world uniqueness for parabolic pupil.

Actual fixed calibrated normalized parabolic operator, full real open 2D square ordinary law, unit true incidence, unknown positive joint compact spectra/positions with one structured singular true spatial support. No arbitrary radial apodizer, unknown pupil/phase/efficiency, covariance bridge, finite samples/statistical counts, practical device or numerical work. Independent mathematics and physical review requested.
