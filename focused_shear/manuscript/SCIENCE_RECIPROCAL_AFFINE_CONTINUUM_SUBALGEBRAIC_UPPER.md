# Reciprocal-affine chromatic shifts: a quantitative fixed-patch upper

**Reviewed scope:** Fixed known unit-gain spectrum, reciprocal-affine known shift, uniform physical compact support/positive tensor reserve, true iid bounded patch HIT/MISS. Fixed positive ray protects every cutoff; continue signed analytic Airy germ only. Sufficient exp(-c log n/loglog n)+Dg/n, not sharp algebraic power or arbitrary phase.

**Positive branch only; conditional on the stated optical law.** Use the known normalized incident cutoff spectrum on a fixed compact interval \([\kappa_-,\kappa_+]\subset(0,\infty)\), known unit gain, normalized clear circular Airy, one exactly registered physical square \(Q\), and known shifts \(d(\kappa)=d_0+d_1/\kappa\). All pre-Airy conditional positions lie in a common compact bound; their profiles can vary arbitrarily with cutoff at that support bound. The intrinsic aggregate central tensor is isotropic with a positive floor and the determinant-one SPD shear class is compact. Below gives a sufficient deterministic modulus \(C\exp[-cD/\log D]\), \(D=\log(1/\delta)\), not an algebraic rate. It does not assume that the original donor's non-affine alias has been proved.

## Fixed real patch to guarded low frequencies

Take \(\delta\) as an upper bound on the raw continuous aperture-mean discrepancy on the actual fixed fitting square. Record the one common coordinate shift used to center an inscribed ball; one can translate both candidates' pre-optical coordinates with it, so covariance and the reciprocal-affine shift convention remain valid. Let \(W=\widehat{\mathbf1_Q}/|Q|\). Choose \(0<\rho<\kappa_-\) small enough that \(W\) has a fixed nonzero floor for real \(|k|\le\rho\), and put \(b=\rho/8\). Use the three unit directions given by the physical coordinate axes and their unit diagonal, and the real ray segment \(t\in[b/2,b]\) on each.

The normalized raw square-mean Fourier discrepancy \(\widehat{\Delta Y}/|Q|\) has uniform compact real Fourier support and is bounded on the real plane. It also has a common bounded complex neighborhood of all these guarded segments. Indeed the shifted-source transforms and \(W\) are entire with compact-support bounds, and one uses the local branch of \(\sqrt{z\cdot z}\) positive at the real wavevector, away from zero and all cutoff edges. The Airy OTF is holomorphic there for **every** \(\kappa\in[\kappa_-,\kappa_+]\), with the same neighborhood and bound. The normalized spectral integral preserves that holomorphy by dominated integration. No analyticity in the spectral density or in the family of conditional shapes is needed.

The checked moving flat-top argument therefore applies here. In outline, real-ray interpolation of the compact-bandwidth pair from the inscribed ball gives exponentially small uniform discrepancy on a growing ball \(L\asymp D/\log D\); this is a comparison of admitted fields. The order-\(m\) flat-top window has compact support in that ball and a signed Fourier kernel of integral one and vanishing polynomial moments of orders \(1,\ldots,m-1\). The global Taylor remainder of the normalized raw transform about the guarded frequencies is bounded by \(C(2|q|/\rho_0)^m\) for a common local analytic radius \(\rho_0\): use the Cauchy tail at small \(q\), then the bounded real transform and bounded Taylor coefficients at larger \(q\). The \(m\)-th absolute Fourier-kernel moment of the standard \(m+3\) convolution flat top is bounded by \(C m^2(C'm/L)^m\), by the product sinc envelope and scaling. Choose \(m=\lfloor c_0 L\rfloor\) with fixed small \(c_0\). Its cancellation error is exponentially small in \(L\), as is the localized transform from the spatial comparison after the ball-area factor. Therefore the normalized Fourier discrepancy on the three guarded intervals is at most
\[
 E=C_1\exp[-c_1 D/\log D].
\]
Division by the known real square factor on these intervals changes a fixed constant only. The growing proof window is not an acquired larger field and is not applied to arbitrary empirical histograms.

## Recover the one-sided cusp jets using a fixed analytic disc

For each of the three unit directions \(e\) extend the **positive** real line profile, before aperture integration, by
\[
 \mathcal F_e(z)=\int H^{\mathrm{an}}(z/\kappa)\,
     e^{-iz\,e\cdot d(\kappa)}\,\widehat f_\kappa(ze)\,\nu(d\kappa).
\]
Here \(H^{\mathrm{an}}(s)=(2/\pi)[\arccos s-s\sqrt{1-s^2}]\) is the signed analytic branch on \(|s|<1\) real at zero. On \(t\in[b/2,b]\) it agrees with the physical positive-ray OTF, but at negative real arguments it is **not** the reflected physical radial OTF. Its pairwise difference is uniformly bounded on \(|z|\le\rho\), with interval values bounded by \(E\) after the aperture floor is absorbed.

Use \(q\ge2\) equally spaced interpolation nodes on \([b/2,b]\) and evaluate on \(|z|\le b/2\). Equispaced factorial denominators give Lagrange amplification at most \((6e)^{q-1}\); on the contour \(|\zeta|=\rho\) each remainder ratio is at most \((3b/2)/(\rho-b)=3/14\). Thus the disc norm is at most \(C[E(6e)^q+(3/14)^q]\). Balancing with \(q=\lfloor\log(1/E)/\log((6e)/(3/14))\rfloor\), for sufficiently small \(E\), gives \(CE^\gamma\) for the fixed positive \(\gamma=\log(14/3)/[\log(6e)+\log(14/3)]\). Cauchy bounds both of the needed derivatives at zero at this same error order, with explicit fixed radius costs. No cutoff edge or physical signed-line cusp is crossed by this continuation.

For \(C_A=4/\pi\), the positive-ray derivatives give
\[
 e^\mathsf T\widetilde m=-\Im\mathcal F_e'(0),\qquad
 e^\mathsf T\widetilde u=\frac{\Im\mathcal F_e''(0)}{2C_A},\qquad
 e^\mathsf T\widetilde S e=-\Re\mathcal F_e''(0),
\]
where \(\widetilde m=E_\nu\widetilde\mu_\kappa\), \(\widetilde u=E_\nu(\kappa^{-1}\widetilde\mu_\kappa)\), and \(\widetilde S=E_\nu\widetilde M_\kappa\) are the shifted pre-Airy rows. This follows by multiplying \(1-C_A z/\kappa+O(z^3)\) with the compact-source first two jets; the imaginary second coefficient is one-sided. The two axes and their unit diagonal recover the tensor. The true aggregate raw rows are
\[
 m=\widetilde m-E_\nu d,\qquad
 S=\widetilde S-\operatorname{sym}(\widetilde m d_0^\mathsf T+
                    \widetilde u d_1^\mathsf T)+E_\nu(dd^\mathsf T).
\]
The known-spectrum constants are common to the comparisons. Compact bounds give a fixed centralization cost for \(S-mm^\mathsf T\), and the positive tensor reserve gives a fixed Lipschitz conversion to shear. The deterministic error on the reciprocal-affine branch is thus \(C\exp[-c D/\log D]\). At exact equality use arbitrary positive comparison envelopes tending to zero.

## Fixed iid count consequence and open limitation

Use the same fixed bounded registered 2D experiment, \(n\) known true admitted iid uniform poses and each true HIT/MISS. On its fixed fitting square the direct empirical Legendre mean estimator gives \(r_n=n^{-1/2}\operatorname{polylog}(n)\) at failure \(n^{-2}\); a measurable admitted near-fit gives a pair of continuous admitted fields with discrepancy at most \(3r_n\). All proposals are paid and the estimator is bounded in the shear prior off the event. Since \(\log(1/(3r_n))\) is of order \(\log n\), unconditional worst-case RMSE is bounded above by
\[
 C\exp[-c\log n/\log\log n]+D_g/n
\]
for fixed admitted optical and support reserves and prior shear diameter \(D_g\). This is faster than every fixed inverse power of \(\log n\), not a fixed power of \(n\) and not a claim of sharpness. The proof uses exact supplied spectrum/phase/gain and no independent color or point information. The local analytic Airy branch has only finite-radius guarantees; this argument does not provide the globally compact-source factorial spectral target needed to import a finite-band polynomial projection upper. It does not rule out another aggregate-specific algebraic argument. No runs, acquisitions, data, hardware performance or practical dose.
