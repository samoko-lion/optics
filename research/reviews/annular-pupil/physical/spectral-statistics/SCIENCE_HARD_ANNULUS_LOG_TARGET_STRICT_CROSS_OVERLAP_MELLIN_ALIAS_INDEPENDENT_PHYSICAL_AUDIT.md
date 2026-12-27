> Independent mathematical and physical static PASS, calibrated known hard annulus exact log-target ambiguity under strict cross-width overlap. Opposite strict recovery earlier PASS; equality explicitly unresolved. No run, general nonpolynomial or hardware claim.

# Independent physical scope audit: strict cross-overlap Mellin log alias

**PASS, physical/model scope.** Reviewed SCIENCE_HARD_ANNULUS_LOG_TARGET_STRICT_CROSS_OVERLAP_MELLIN_ALIAS.md (15,668 bytes at read). This strengthens the prior broad-band support construction by matching each of the two actual clear terms and the cross term separately. Mathematical cofactor and determinant review is separate. No optical computation, simulation, external data, hardware or finite-dose claim.

## Actual normalized pupil and support budget

The known uniform hard annulus \(D_1-D_\rho\) has one actual unit-mass incoherent image kernel. Its transfer is
\[
 H_\rho(y)=\{H_c(y)+\rho^2 H_c(y/\rho)-2C(y)\}/(1-\rho^2),\qquad y=rs .
\]
The two clear terms correctly have relative area weights \(1,\rho^2\) and respective physical cutoffs \(1,\rho\); the unequal-disk cross overlap \(C\) at displacement \(2y\), normalized by outer area \(\pi\), has contained value \(\rho^2\) for \(y\le l=(1-\rho)/2\), strictly partial value for \(l<y<u=(1+\rho)/2\), and zero beyond \(u\). This gives \(H_\rho(0)=1\). The derivative of the actual clipped cross function on its partial interval is \(-4(\pi y)^{-1}\sqrt{u^2-y^2}\sqrt{y^2-l^2}\); it has integrable magnitude and zero limiting value at both edges. Its total negative derivative mass is \(\rho^2\). These Mellin kernels describe *one* pupil, not three available recorded channels or a measured complex-frequency field. They are bounded at zero and physically compact in radius, with no continuation of a physical inactive branch required.

For \(j=0,\ldots,3\) the exact physical inner term contributes \(\rho^{p+2j+2}H^*(p+2j)\). The factor \(\rho^p\) multiplies the **entire** inner null row, so the two clear rows needed for the stronger sufficient cancellation can have ordinary polynomial-in-\(p\) transforms, supported at zero in log coordinate. This removes the earlier construction's additional clear-shift support width \(-\log\rho\). The cross transform is the pushforward of the actual finite measure \(y^{2j}[-C'(y)]dy\) under \(x=-\log y\), supported in \(J=[-\log u,-\log l]\); its Jacobian is already included in this pushforward. Each cofactor product uses only two zero-supported distribution factors and one cross-supported factor, so no additional spectral width is introduced.

The two common DC factor removals are both legitimate compact distribution primitives: the first has zero external tail because the original distribution mass vanishes, and the second has zero external tail because the first primitive mass vanishes. This retains the same hull \(J\). The eventual convolution with one smooth translated compact unit bump yields bounded ordinary signed smooth coefficient functions, with support strictly inside the actual \(\log s\) bracket when
\[
\log(U/L)>\log(u/l).
\]
Thus this construction does not perturb unadmitted wavelengths or create endpoint atoms. Equality of the two widths does not supply any strict smoothing reserve and is explicitly not handled by it.

## True spectral weights and exact same-law source lift

The actual Lebesgue coefficient for power \(r^{2j}\) is \(f_j(s)=s^{2j-1}g_j(\log s)\). Under the true spectral substitution \(s=e^x\), \(ds=s\,dx\), its Mellin pairing is \(\int s^{-p-2j}f_j(s)ds=\int e^{-p x}g_j(x)dx\). This is also why the inner physical row's common factor is extracted from its actual scaling, not removed by renormalizing actual conditional probabilities. All resulting \(f_j\) are bounded real smooth functions supported strictly within the original positive \(q\)-band.

The three genuine real radial field responses are continuous, zero beyond finite outer limits and bounded at zero. Their Mellin transforms on a common right vertical line are ordinary Fourier transforms of integrable log-radius-weighted real responses. Each is identically zero by the respective algebraic null, hence each original real radius response is zero, also at zero by continuity. The combined normalized hard-annular field consequently agrees without observing any component separately.

The explicit overlap moments used in the DC contraction correspond to normalized disks, not spatial intensity moments: the unnormalized disk-overlap product mass is \(\pi^2\rho^2\); the radial second and fourth moment factors relative to that mass are \((1+\rho^2)/2\) and \((1+\rho^4)/3+\rho^2\). Independence and centered rotational symmetry give the fourth cross factor \(\rho^2\). Under \(R=2y\), polar factors for Mellin arguments 2,4,6 are \(8\pi^2,32\pi^2,128\pi^2\). These are exactly the donor's real overlap moments; no finite Airy PSF image-plane second/fourth moments are implied. The nonzero signed log contraction after smoothing is a true \(\int\log(s/s_{\rm ref})f_0(s)ds\), with \(\int f_0=0\) removing reference-unit and smoothing-translation dependence. Because the two actual clear terms were separately nulled, their central linear/cubic identities also give zero \(s\) and \(s^3\) pairings.

Choose a smooth real radial unit bump strictly inside the fixed positive radial source reserve. For \(j\le3\), the actual spatial operators \((-\Delta)^j(\partial_1^2-\partial_2^2)\) have order at most eight and preserve compact support. Bounded spectral coefficient functions and positive \(q\)-floor on their interior support permit a sufficiently small fixed positive amplitude in
\[
 p_*(x)\ \pm\ \epsilon q(s)^{-1}\sum_j f_j(s)(-\Delta)^j
       (\partial_1^2-\partial_2^2)\chi(x).
\]
This normalization pertains to the actual conditional source, not a signed physical spectral measure. Each color retains unit probability mass and zero center, the common known incident spectrum remains exactly \(q(s)ds\), and both densities are nonnegative with the same fixed spatial support. In Fourier space their intensity contrast is \(2\epsilon\widehat{T\chi}(k)\) times the combined normalized physical null with \(z=|k|^2\). Thus every registered square HIT probability agrees, and so does its actual true MISS complement, under the same known pupil/state and all common pose policies. There is no independently labeled science source measurement in this necessity.

Only the \(j=0\) term survives quadratic spatial testing. Its nonzero log-weighted trace-free second difference persists after known positive mass normalization and centering a nonnegative log-affine target weight. The physical spin pair is centered at each color, so this is not a center-induced difference. Strict positive tensor and inverse-support reserve permits the customary selected aggregate intrinsically isotropic determinant-one pullback if physical shear is intended. Per-color radiality is not assumed. The dipole variant preserves every conditional mass and the unweighted aggregate center (zero integrated \(f_0\)) while allowing individual centers to move; its raw first-row necessity does not apply to independently fixed color centers.

## Scope verdict

The stronger actual log ambiguity guard is strictly \(U/L>u/l=(1+\rho)/(1-\rho)\) in the broad fixed source/pupil, known q, unit incident efficiency and zero displacement model. Together with the separately audited hidden-cross collar sufficiency \(U/L<u/l\), this closes the two open regimes only; **equality \(U/L=u/l\) remains unresolved** by these arguments. At \(\rho=1/2\), the threshold ratio is 3 and only the equality case is still open. Within the specific \(V_4\) span, the log and cubic guard inequalities are independently governed by cross and clear support geometry, respectively, away from cross equality, with the stated moment and positive-target qualifications. This is not arbitrary nonpolynomial identification, an unknown-state result, a finite-dose or detectability statement, or a device-realization claim.
