**New author-only editorial draft based on separately audited mathematical results; not submission prose, human signoff, or original historical stream.**

# Companion theorem: minimum original-port helicity splits and matched finite-dose scale

Author verification sheet. This concerns **one fixed ideal five-port chart and one prescribed way of coarsening its labels**. It is not a minimum over alternative encoders or measured optical/electronic resources.

## Fixed physical law and disclosure rule

Let \(s=1/\kappa\) range over a fixed compact positive interval with known total incident law \(\nu\). For the physical lower witnesses, including exact three-split aliases and the matched rate, this law has continuous density with a positive floor on the active interior construction interval. The joint spatial/helicity prior admits the correlated positive pair. At each true incident, the pair \((s,Z)\) and latent helicity \(\Xi\in\{+1,-1\}\) may have arbitrary admitted spatial and spectral association. The unknown sign-specific spectral marginals are not input. Source positions \(Z\) have fixed uniformly compact support; the broad prior includes strictly positive interior subfamilies with source and target-tensor slack. The true incident target is the centered covariance of \(Z\), interpreted as determinant-one SPD shear under the stipulated positive aggregate intrinsic isotropy prior.

Use unit incident efficiency, supplied displacement \(d(s)=(s^2,s^4)\), known normalized clear Airy, and the same actual registered square capture kernel \(K_s(x,z)\), including phase, spatial and temporal acceptance, for all helicities and routes at pose \(x\). A stipulated doubled-real transfer has original HIT ports \(j=0,1,2,3,r\) with
\[
 D(s)=(1+s^2)^2,\qquad
 h_j^\sigma(s)=\frac1{12}+\frac{\sigma^{\,j\bmod2}s^j}{24D(s)}
 \quad(j=0,1,2,3),\qquad
 h_r^\sigma(s)=1-\sum_{j=0}^3 h_j^\sigma(s).
\]
The hypothetical fully joint HIT probability is \(J_{\sigma,j}(x)=E[1_{\{\Xi=\sigma\}}h_j^\sigma(s)K_s(x,Z)]\). The true pooled MISS is the complement of all HITs. All probabilities are normalized by **true total incidents**, not by per-helicity or captured counts.

For a fixed, predeclared set \(S\) of original HIT ports, keep the pair (port, helicity) only when the port belongs to \(S\); otherwise keep its original port label alone. Every incident pays once, and MISS remains pooled. A split replaces one original HIT outcome with two, hence the disclosed record has \(5+|S|\) distinct HIT outcomes and one MISS outcome. There is **no independently supplied signed ordinary HIT field** \(E[\Xi 1_{\mathrm{HIT}}\mid x]\), separately observed helicity on MISS, or other informative side row. The disclosure menu does not change across poses or histories.

## Theorem 1: exact minimum within this disclosure experiment

Given only the exact means of the disclosed outcomes on an open real two-dimensional pose patch:

- **Every fixed four-port split** (\(|S|=4\)) identifies the true aggregate incident covariance and thus shear under the stated isotropy and positive reserve. This record has **nine HIT outcomes plus pooled MISS**.
- **Every fixed three-port split** (\(|S|=3\)) admits two positive compact source/polarization families in the admitted broad prior with distinct actual shears and identical disclosed categorical laws for **every** pose. In the constructed pairs, the true per-color incident helicity fractions can be identical in both worlds even if independently known. This record has **eight HIT outcomes plus pooled MISS**. Smaller fixed subsets inherit an alias by further deleting signs from a containing triple.

Thus four original ports is the exact minimum *for this chart, this fixed-port splitting rule, and no signed-side record*. The theorem identifies the aggregate shear, not the two full latent helicity populations or a hardware detector minimum. Exact equal laws for a fixed triple imply a positive risk floor on that experiment under any number of independently paid incidents and any common causal pose policy; this is separate from the declining rate in Theorem 2.

**Proof pointers.** Let \(H=1_{\mathrm{HIT}}\), \(G_j=1_{\mathrm{port}\ j}\) and, only for genuinely split ports, \(C_j=\Xi G_j\). These are functions of the same categorical observation (zero on MISS). The bounded scores \(H,24G_j-2H\) for the four named ports, and \(24C_j\) for the four selected ports expose the grouped parity rows and the four actual sign contrasts; the residual is the true complement. For a numerator pair \((A,B)\) the associated spectrum is weighted by \((A(s)+\Xi B(s))/D(s)\). The two signed spatial Airy germs on each ray recover that weight's ordinary and Airy-weighted analytic rows, without a per-sign normalization. In all five four-split choices one fixed invertible four-by-four coefficient system cancels nuisance parity rows. Its removable even powers of spatial frequency isolate pure aggregate centroid rows with weights \(s^6/D\) and \(s^8/D\). With the grouped rows these supply \(E[Yd^\top]\) for \(Y=Z+d(s)\). The ordinary row gives \(E[Y]\) and \(E[YY^\top]\); known total \(\nu\) gives \(E[d]\) and \(E[dd^\top]\). The pre-optical target is
\[
 \Sigma_Z
 =E[YY^\top]-E[Yd^\top]-E[dY^\top]+E[dd^\top]
    -(E[Y]-E[d])(E[Y]-E[d])^\top .
\]
Use the positive determinant-normalized shear map; no helicity-specific tensor is required.

For triples, a missing pure aggregate direction in the saturated DC vector span is only the first step, **not** an argument that jets exhaust the observed law. Polynomial vector cofactor annihilation, removal of common vanishing powers, and regularization at the moving Airy cutoff make a true both-component full-field adjoint null. Its compact spatial dipole realization preserves the conditional flux of each helicity and gives a nonzero trace-free true target change at the same aggregate center. Strict support and positivity make both subdensities physical; a state-specific determinant-one pullback gives distinct actual shears. This uses the same actual optical rows and complement, not a surrogate with fewer Fourier coefficients.

## Theorem 2: functional minimax scale for each four-split choice

Use the **same** source class and disclosed categories, but now observe \(n\) true incident trials at recorded real poses in one fixed bounded allowed domain. It contains a fixed two-dimensional fitting square for an iid achievable design (uniform on that square, or known positive design mass with conditionally uniform poses there). The class contains the hard source pairs under either a fixed pure-plus submodel or a fixed positive independent two-sign mixture, alongside the general unknown association. No new fields or auxiliary labels are observed. For a fixed four-port set \(S\), let \(R_{n,S}^{\mathrm{ad}}\) be worst-case Euclidean shear RMSE minimized over estimators and all common causal pose policies for its actual partial labels. Let \(R_{n,S}^{\mathrm{iid}}\) refer to the feasible fitting-square design and estimators. For sufficiently large \(n\), with \(L_n=\log n/\log\log n\),
\[
 c_1 e^{-C_1 L_n}\ \le\ R_{n,S}^{\mathrm{ad}}
 \ \le\ R_{n,S}^{\mathrm{iid}}
 \ \le\ C_2 e^{-c_2 L_n}.
\]
The constants may be taken bounded across the **finite set of five** four-port choices. This matches a functional subpower scale, not sharp constants or identical risk for each choice.

**Achievability.** Use the bounded scores above on actual posed incidents to estimate their common patch means by the audited iid Legendre fit and one finite union bound. Score correlation within one observation is allowed. Compare two admitted optical/source/helicity models, rather than continuing noisy empirical values. Protected positive and negative spatial-frequency segments from the same actual square supply separate signed analytic germs; fixed branch comparison and Cauchy bounds give the same subpower accuracy for the finite coefficient list through order eight. The exact finite-dimensional confluence uses these coefficients, not division by a tiny empirically sampled frequency. An admitted measurable near-fit and bounded shear loss on the failure event give the displayed iid upper. No sign-resolved measurement is used on the unsplit port.

**Lower.** The independently audited fixed-amplitude full joint label experiment contains an actual hard pair with the ordinary field exactly equal and the corresponding weighted HIT perturbations factorially small, while true shear separation is exponentially small in the approximation order. A pure-plus submodel is sufficient; alternatively use the same fixed positive \(\pi_\pm\) in both states, independent of spatial location and cutoff. Each active joint HIT denominator has a floor proportional to its \(\pi_\sigma\), and the perturbation has the same factor; after summing the actual label KL the needed order remains uniform over allowed poses. This yields the full-record adaptive subpower lower with the true MISS and actual incident count. Deleting the helicity bit in the one unsplit port is an exact deterministic coarsening: a full-record policy can simulate **any** partial-history policy by discarding that bit at every step. The full lower therefore transfers to this partial experiment at the same \(n\), prior and allowed poses. No claim follows for a class excluding the hard submodels or with different port kernels, held side records or hidden denominators.

## Explicit boundary: optional signed total

A separately measured signed ordinary HIT field supplies information absent above. A proposal to obtain it with its own paid reference to the **same science scene and operator** is a different experiment, not an extra row in the above estimator. Its label count, dose, possible reduced split threshold and statistical trade are deliberately **not asserted here**; assess them only under their own independent audit and calibration/incident budget. An incident marginal helicity fraction by itself is not that captured signed field. No claim about arbitrary tag counts, polarization preparation, optical mode count, sensor channels, physical reads, practical photon dose or measured performance follows from either theorem.
