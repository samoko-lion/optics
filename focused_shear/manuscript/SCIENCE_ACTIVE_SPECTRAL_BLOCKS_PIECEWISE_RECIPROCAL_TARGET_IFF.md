**New recovery-stage document, independently statically audited; not an original historical byte stream.** Exact untagged known Airy true square HIT/MISS and arbitrary independent compact normalized variable conditionals on finitely many positive-separated active blocks, with full outside profiles fixed post-shear/prephase. Piecewise reciprocal-affine a and ad iff on each merged active block; analytic central-branch peeling and local positive all-law aliases, sum raw moments and center once. No finite-noise or only-known-moments transfer.

# Exact continuum Airy target recovery with only local spectral variability

Analytic donor pending independent audit. This is an active-support refinement of the connected-continuum exact classification, not a polynomial-source or tagged observation theorem. Fix normalized clear Airy cutoff \(\kappa\) on one compact positive interval, a known incident spectrum \(\nu(d\kappa)=q(\kappa)d\kappa\) with positive continuous density, known \(0<\eta(\kappa)\le1\) continuous scalar efficiency, known bounded continuous image shift \(d(\kappa)\), fixed registered square and exact **untagged** true-incident HIT/MISS means on a nonempty open real 2D pose patch. Each \(\kappa\)-conditional source has unit mass before optics and a common fixed compact support bound in post-shear/pre-optical sky coordinates. Conditional profiles are supplied and fixed **outside** a finite union of active intervals, and may vary independently inside. The fixed profiles are known in those same sky coordinates, not known intrinsic profiles subsequently transformed by an unknown shear.

Let the continuous nonnegative normalized target spectral weight be \(\tau\), \(\int \tau\,d\nu=1\), and put \(a=\tau/\eta\). Merge touching active intervals for the broad arbitrary measurable conditional model; values at isolated endpoints have no incident mass. Denote the resulting nondegenerate active blocks \(J_1,\ldots,J_m\) ordered by cutoff, with a **positive cutoff gap** between any consecutive blocks. On each \(J_j\) write \(V_j=\mathrm{span}\{1,\kappa^{-1}\}\) on that interval.

**Result.** Under the local positive-perturbation reserve described below, the target aggregate covariance (and hence its determinant-one SPD true shear when that aggregate is intrinsically isotropic with unknown positive scale) is identified iff
\[
\boxed{\quad a|_{J_j}\in V_j,\qquad (a d_1)|_{J_j},(a d_2)|_{J_j}\in V_j
 \quad\text{for every active block }j.\quad}
\]
Coefficients may differ across positive gaps. No condition on \(a,d\) over known-outside profiles is necessary. If there are no active blocks, the target tensor is known by convention. If one block has \(\tau=0\), its guard is vacuous even though that block still contributes to the optical law. For sufficiency only independent exterior subtraction and the stated spectral phase/throughput regularity are needed; for necessity the broad independent conditional class and actual baseline slack matter. No rates, aliased readout comparisons, or generic survey claim.

## 1. Why separate intervals give more than global DC, without full spectral unmixing

The actual square pose mean is analytic on the plane, since its Fourier transform is bounded and has common compact Airy support. Exact equality on any real open 2D pose patch therefore gives equality of the square mean globally, and then equality of the un-apertured fields off the square sinc zeros, extended to the zeros by continuity. From the known outside profiles subtract their actual complete optical contribution
\[
F_{\rm fix}(k)=\int_{\mathrm{outside}} \eta(\kappa)H_\kappa(|k|)e^{-ik\cdot d(\kappa)}
       \widehat f_\kappa(k)\,\nu(d\kappa).
\]
For exact comparisons one can equivalently note that this term is identical in the two candidate worlds. A scalar known exterior flux alone would not justify subtraction.

Put \(J_j=[\ell_j,u_j]\) with \(u_{j-1}<\ell_j\) for adjacent unknown blocks. For each fixed real direction \(e\), the component
\[
F_j(te)=\int_{J_j}\eta(\kappa) H_\kappa(t)\,e^{-it e\cdot d(\kappa)}
       \widehat f_\kappa(te)\,\nu(d\kappa),\qquad t>0,
\]
has a holomorphic signed one-sided germ on \(|t|<\ell_j\). Indeed use the central signed branch \(H(t/\kappa)\) for \(|t/\kappa|<1\), compact bounded spatial supports and shift for the entire conditional transforms, and dominated integration on compact subdiscs. This does not require any analytic spectral dependence of \(f_\kappa\). On the **real gap** \(u_{m-1}<t<\ell_m\) all other unknown blocks are exactly out of optical support, and the highest block is wholly below its own cutoff (all its \(\kappa\)'s contribute on their central branch). Thus its entire central germ is known by honest one-variable analytic identity from this gap interval. Continue only to earlier real radii \(0<t<\ell_m\), not through its own cutoff. Subtract there to expose the next block in its corresponding gap, then recurse. The bottom component needs only a fixed positive subinterval below its own minimum cutoff once the others are removed. The same argument holds when there is just one active block.

This yields **each block's near-DC germ**, not its full morphologically untagged field beyond its first cutoff and not wavelength-by-wavelength shape recovery. It does not treat the partly transmitting outer region above a block's minimum as analytically accessible through its threshold for arbitrary measurable spectra. A true positive gap (or an equivalent guaranteed interval of known nonvariable colors) is the ingredient used here.

## 2. Blockwise moment recovery, known outside terms, and global centroid correction

Let \(\widetilde\mu_\kappa,\widetilde M_\kappa\) be the conditional first and raw second tensors after adding \(d(\kappa)\) but before Airy blur, and write \(\langle h\rangle_j=\int_{J_j}\eta h\,d\nu\). The exact one-sided Airy expansion at \(t=0^+\) has \(H_\kappa(t)=1-Ct/\kappa+D t^3/\kappa^3+O(t^5)\), \(C=4/\pi,\ D=2/(3\pi)\), uniformly on all blocks. For each isolated germ, the usual signed imaginary linear/quadratic and real quadratic/cubic coefficients give
\[
\langle \widetilde\mu\rangle_j,\qquad
\langle \kappa^{-1}\widetilde\mu\rangle_j,\qquad
\langle \widetilde M\rangle_j,\qquad
\langle \kappa^{-1}\widetilde M\rangle_j .
\]
In the real cubic coefficient first subtract the known pure optical \(D\langle\kappa^{-3}\rangle_j\); the remainder in direction \(e\) is \(\frac C2 e^\top\langle\kappa^{-1}\widetilde M\rangle_j e\). The pure term is known because conditional fluxes, efficiency and incident spectrum are supplied. These are Fourier jets of the observed pose law, not spatial moments of a heavy-tailed Airy intensity.

Let \(m_{\rm fix},S_{\rm fix}\) be the first and raw second pre-shift **target-weighted** moments contributed by outside colors, explicitly known under \(\tau\,d\nu\). If the local guards hold, the target rows are available:
\[
\begin{split}
m_\tau&=m_{\rm fix}+\sum_j[\langle a\widetilde\mu\rangle_j-\langle a d\rangle_j],\\
S_\tau&=S_{\rm fix}+\sum_j[\langle a\widetilde M\rangle_j
 -\langle\widetilde\mu(ad)^\top+(ad)\widetilde\mu^\top\rangle_j
 +\langle a dd^\top\rangle_j],\\
\Sigma_\tau&=S_\tau-m_\tau m_\tau^\top .
\end{split}
\]
Every active term uses its own coefficients from \(V_j\); outside terms do not need the guard. **Center only once after summing**. A weighted sum of separately centered block covariances would miss the known/unknown between-block centroid terms represented by \(m_\tau m_\tau^\top\). If all true conditional centroids are externally known on an active block as an additional assumption, its displacement cross-term is already known and only \(a|_{J_j}\in V_j\) is needed there; the second-order local obstruction below preserves all individual centroids. A known aggregate center, even the aggregate center on each block, does not by itself remove the \(ad\) guard.

For \(\tau=1\) (incident target) require \(\eta^{-1}\) and \(d/\eta\) reciprocal-affine blockwise. For \(\tau=\eta/\int\eta\,d\nu\) (throughput-weighted **before** spatial capture), \(a\) is constant; the guard reduces to reciprocal-affine \(d\) blockwise. Incident aggregate isotropy does not imply isotropy of this latter target. With the appropriate strictly positive intrinsic isotropic tensor the common physical shear is the determinant-normalized positive square root of \(\Sigma_\tau\) in the chosen convention.

## 3. Local necessity and physical nonnegativity

Use the established cutoff ODE annihilator distributionally,
\[
L_r H_\kappa(r)=0,\quad
L_r=\kappa(\kappa^2-r^2)\partial_\kappa^2+(2\kappa^2-3r^2)\partial_\kappa,\quad
L_r^*b=A_0+r^2B_0,
\]
\[
A_0=(\kappa^3b)''-(2\kappa^2b)',\qquad
B_0=-(\kappa b)''+(3b)'.
\]
For a real interior spectral test \(b\) the signed \(A_0\) annihilates an arbitrary continuous h on an open connected interval iff \(L_0 h=0\) there distributionally, iff \(h\) is reciprocal-affine there. Thus any local violation has a witness \(b\) with compact support strictly interior to the offending block, and one can take support in an arbitrarily small neighborhood of a point of distributional failure. Use \(s_\kappa=x_0-d(\kappa)\) on this neighborhood and perturb by
\[
[q(\kappa)\eta(\kappa)]^{-1}
\{A_0(\kappa)T\chi(z-s_\kappa)+B_0(\kappa)(-\Delta)T\chi(z-s_\kappa)\}.
\]
Here \(\chi\) is a fixed real centered even compact unit bump, and \(T\) is a first or second spatial derivative. The true physical phase becomes the common \(e^{-ik\cdot x_0}\), and \(q\eta\) cancels; the actual optical difference equals a known multiplier times \(\int H_\kappa(r)L_r^*b\,d\kappa=0\) at every k. This preserves every conditional flux and every fixed outside profile. No cross-block alias construction or balancing is needed.

If \(a|_{J_j}\notin V_j\), choose \(b\) with \(\int a A_0\ne0\) and \(T=\partial_1^2-\partial_2^2\). It changes no centroid and gives a nonzero trace-free target covariance contrast \(2\operatorname{diag}(1,-1)\int a A_0\). If all a rows pass and some component of \(ad\) on a block fails, take \(b\) with \(v_*=\int a d A_0\ne0\), and \(T=\partial_u\) with nonzero \(u\perp v_*\). The aggregate target centroid change is zero **within that block** by \(\int a A_0=0\), while the covariance changes by \(u v_*^\top+v_*u^\top\), nonzero and trace-free. Both constructors preserve the global target center irrespective of the other block moments or outside contributions. A nonzero trace-free perturbation cannot be proportional to the positive baseline tensor, so the two corresponding determinant-normalized SPD shears differ.

These are physical pairs provided a strict positive baseline support reservation is available near the witnessed active colors and the baseline admits the target tensor/shear prior with slack. Choose \(x_0=d(\kappa_0)\), a small enough compact spectral neighborhood and a sufficiently small \(\chi\) support so all differential bumps remain in a common interior region with uniform positive density; \(q\eta\) is bounded below there. A small fixed nonzero amplitude keeps both sources nonnegative, exactly normalized, uniformly compact, and strictly allowed. One can keep each outside post-shear profile exactly fixed when lifting each world to its intrinsic conditionals using its own constant shear inverse. This lift is not asserted to preserve a fixed **intrinsic** outside template: such an independent template is a different experiment that might constrain shear directly. Nor do we infer an alias if the prescribed outside component and other restrictions leave no such interior admissible baseline.

## 4. Touching intervals, cross-interval access, and exact coverage boundaries

If two active intervals touch at \(\kappa_0\), an isolated prescribed profile at that point has zero mass under \(\nu\). For arbitrary measurable conditionals it cannot split the exact criterion: a perturbation across the joined block can be set to zero at that single point without changing optical or target integrals. Thus a continuous piecewise reciprocal-affine shift with different slopes across a sole fixed point can still fail when interpreted on the joined block. If a continuous-in-color class is imposed, the same point value can also be preserved in this particular kink case, under continuous positive local reserve: set \(b'(\kappa_0)=-2b(\kappa_0)/(5\kappa_0)\) and \(b''(\kappa_0)=-2b(\kappa_0)/(5\kappa_0^2)\) with \(b(\kappa_0)\ne0\), giving \(A_0=B_0=0\) at that point. A weak failure of a continuous locally reciprocal-affine h across the knot is a nonzero delta from its derivative jump, paired with the allowed \(b(\kappa_0)\). This optional argument imposes no equality of derivatives of the externally fixed profile at that node. If arbitrary extra cross-band smoothness or prescribed derivatives/latent tying are imposed, do not silently use the independent local perturbation class.

A real open gap in active frequencies can fundamentally change the criterion. For instance at unit efficiency take two active bands with a positive gap, d equal to distinct constants on the two active bands and continuously interpolated across the known-profile gap. The global shift is not reciprocal-affine, but local constants pass and the target is identified. If instead two active intervals meet and d joins continuously with a reciprocal-affine slope change at their common endpoint, the joined-block guard fails and the local adjoint can witness it as above. Positive-gap peeling makes each block's central germ available despite one pooled optical HIT category; the central germs can be combined in the target formulas but cannot be replaced by unweighted sums of locally centered tensors. A local failure cannot be rescued by compensating weights or centroids in another block when the classes are independent, since its own exact same-law perturbation leaves those other blocks fixed.

Finite many intervals, positive spectral density, bounded known shift, and fixed-outside **profiles**, not just flux or point calibrations, are the scoped model. Arbitrary Cantor-type active sets, infinitely accumulating bands without top-gap peeling, atoms, unknown outside profiles, effect on practical phase/shot-noise conditioning as gaps shrink, and bandwise tied or known intrinsic shapes are not claimed. The same optical equality survives a same independent matched-reference law or identical conditional reference kernel, not additional external measurements of the variable source conditionals. No data, numerical run, optics evaluation, search or repository change.
