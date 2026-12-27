# Known continuous phase at closing Airy cutoffs: a shrinking pair and a uniform two-band modulus

**Internal analytic research record; independently cross-checked, human verification unrecorded. Two analytical statements under exact optical metadata.** The cutoffs lie in one fixed positive compact interval, the physical square and its registered poses are fixed, and the signed shift law \(d(\kappa)\) is known, with uniform absolute bounds and a continuous modulus in the dimensionless cutoff spacing. Within each comparison, both fields have the same supplied exact cutoff list and signed phase map; the uniform bounds range over those specified calibrations. The incident normalization is not capture normalization. The intrinsic aggregate has a positive isotropic central covariance floor; shears are det-one SPD in a compact class, and shifted pre-Airy source locations are uniformly bounded. Nonradial conditional profiles and conditional centroids are allowed. This does not extend the earlier fixed-shear-gap alias to a continuous phase law.

## A realized Hölder phase law gives a shear gap of its own scale

Let \(\kappa_\pm=\kappa_\star(1\pm h/2)\), \(h>0\) small. For fixed \(A>0\) and \(0<\alpha\le1\), the fixed known function
\[
 d(\kappa)=A\,\operatorname{sgn}(\kappa-\kappa_\star)
 \left|\frac{\kappa-\kappa_\star}{\kappa_\star}\right|^\alpha e_1
\]
has a Hölder-\(\alpha\) modulus (constant at most \(2^{1-\alpha}A\) in the normalized argument) and takes the signed values \(\pm d_h e_1\), \(d_h=A(h/2)^\alpha\). Thus phase is not retuned between candidate worlds or at each gap. Choose fixed \(r>0\) and centered smooth compact radial \(Z\) of covariance \(\sigma^2I\). With equal weights, use the known-shift swap whose ordered optically shifted, pre-Airy band laws are \((\tau_{+re_1}Z,\tau_{-re_1}Z)\) in one world and the reverse in the other. Their pre-optical covariances are
\[
 C_\pm=\sigma^2 I+(r\pm d_h)^2e_1e_1^\mathsf T .
\]
Pulling back by \(S_\pm=(C_\pm/\sqrt{\det C_\pm})^{1/2}\) gives normalized compact intrinsic profiles with centered isotropic aggregate tensors. Choose fixed \(r,\sigma,Z\) in an admissible strict interior so that the source and shear margins persist for small \(h\). This is a tensor-isotropic submodel, not a claim that the two intrinsic aggregates are radial.

The aligned stretches are \(a_\pm=(1+(r\pm d_h)^2/\sigma^2)^{1/4}\). For \(d_h<r/2\), the exact log-stretch gap is bounded by
\[
 \frac{r d_h}{\sigma^2+(r+d_h)^2}
 \le \log a_+-\log a_-
 \le \frac{r d_h}{\sigma^2+(r-d_h)^2}.
\]
This follows by comparing the logarithms at squared radii differing by \(4rd_h\). The aligned reduced shear \(g=\tanh(\log a)\) has derivative bounded above and below on the compact interior bracket, so its pair gap is \(\asymp d_h\asymp h^\alpha\), not fixed. A Hölder upper envelope alone does not force this rate for an arbitrary flatter phase map; the displayed map attains it.

### Same incident-count implications for this pair

The untagged science difference before square integration is exactly \((P_+-P_-)*(\tau_{+re_1}Z-\tau_{-re_1}Z)/2\). The normalized Airy OTF monotonicity bound gives a raw hit-probability difference \(O(h)\) uniformly in pose. On a fixed bounded pose region with true HIT and MISS floors, a common adaptive untagged policy using \(n\) independent incident opportunities has transcript KL at most \(Cnh^2\); an independent same-law point record contributes zero. Thus when \(nh^2\to0\) the **shrinking** pair gap is unresolved at its own relative scale, and \(h=c/\sqrt n\) for small fixed \(c>0\) gives a worst-case RMSE lower of order \(n^{-\alpha/2}\) over lists admitting this map and gap sequence. This is not a lower at a fixed positive gap; for \(\alpha=1\) this pair yields only the root-\(n\) scale.

The order of the untagged difference is not only upper for this pair on a genuine open 2D iid pose patch: divide by \(h\) and the Fourier difference tends to the square factor times \(\partial_{\log\kappa}H_{\kappa_\star}\widehat Z\sin(k_1r)\), up to a nonzero constant. Compact Fourier derivative continuity justifies this limit uniformly in position. It is nonzero on an open interior-frequency set, so its real-analytic spatial response cannot vanish on the open pose patch. Together with the binary denominator floors this gives the one-trial \(H^2=\Theta(h^2)\) in that fixed iid design, only for this pair.

If a qualified physical categorical spatial tag selects one band with fixed efficiency \(\eta>0\), the tag's weighted hit difference has a nonzero open-patch limit even at coalescence: its Fourier factor is instead proportional to \(H_{\kappa_\star}\widehat Z\sin(k_1r)\) times the square factor, with no cutoff derivative or gap factor. The tagged outcome alone yields a pair Hellinger lower uniform in small \(h\), of order \(\eta\) for fixed \(r,Z,U\). Thus the same \(n\) paid iid opportunities distinguish this pair with error bounded by \(\exp(-c_0\eta n)\) for sufficiently small positive gaps. This compares incident photon counts conditional on the added mark, not hardware or read resources. Absolute risks can vanish in both experiments as the shear pair itself closes; the difference is relative to the pair scale. A physical spectral tag retaining fixed efficiency/isolation through the gap limit is an assumption, not asserted feasibility.

## A gap-uniform deterministic upper for two bands and a known common modulus

Let \(E\) bound the difference of the two admissible raw Fourier means divided by square area, on the guarded real annular windows **and** a fixed near-DC ball. Such an input can come separately from the admissible patch-to-Fourier bound, not by continuing an arbitrary noise field. Consider two known cutoffs in the compact interval, with dimensionless spacing \(h\), and known \(d\) satisfying \(\|d(\kappa_+)-d(\kappa_-)\|\le\omega(h)\) for a fixed modulus \(\omega\) tending to zero. No lower on the spacing or on an individual weight is imposed. Constants below are uniform over a bounded absolute phase/shift class.

For small \(h\), do not separate the two bands. Divide the physical square factor only near DC. The real second difference of the pure Airy transform cancels its linear cusp and estimates the raw second moments of the latent **shifted** positions; imaginary first slopes give their centroid. On each fixed direction their comparison error is \(O(E/t^2+t)\) after using the uniformly compact shifted-support Taylor remainder. Taking \(t\asymp E^{1/3}\) and centralizing gives a comparison error \(O(E^{1/3})\) for their shifted central tensors. There is no optical real quadratic term; arbitrary per-band centroid correlations do not alter this shifted-tensor statement.

Write the aggregate centered pre-optical position as \(X\), and the centered phase shift as \(D_\kappa=d(\kappa)-\mathbb E d(\kappa)\). The shifted tensor differs from \(T=\mathbb E XX^\mathsf T\) by \(\mathbb E[XD_\kappa^\mathsf T+D_\kappa X^\mathsf T+D_\kappa D_\kappa^\mathsf T]\). Since \(\mathbb E|D_\kappa|^2\le\omega(h)^2\), its norm is at most \(2\sqrt{\lambda_{\max}(T)}\,\omega(h)+\omega(h)^2\). This Cauchy–Schwarz reserve does not presume spatial–spectral factorization. The exact signed common translation cancels on centralizing. Thus the no-peeling comparison pays \(O(E^{1/3}+\omega(h))\) for small \(h\).

For larger gaps use the two-band complex-disc estimate with the real guarded square/OTF intervals, with endpoint-inclusive nodes. Write \(D=\log(1/E)\), choose any fixed \(0<s<1\), and use the peeling branch when \(h\ge D^{-s}\). The lower annulus (from zero to the lowest positive cutoff) has fixed reserves. Only the upper factor can shrink. The square-zero clipping bound gives for it \(Q=O(h^{-1})\), \(C_{\rm div}=O(h^{-7/2})\) (or \(O(h^{-3/2})\) for division with a fixed square reserve). Known exact dephasing is applied in the continued compact-source factors, not inside a complex OTF division. Choosing \(n_{\rm int}=\lceil D/\log D\rceil\) real interpolation nodes per interval gives amplification at most \(\exp(sD+o(D))\) in this branch and a contour remainder at most \(\exp(-D+o(D))\). Its covariance/shear error is \(O(E^\gamma)\) for any \(\gamma<1-s\). All constants use the fixed positive cutoff and pitch bounds; the \(o(D)\) terms are uniform over \(h\ge D^{-s}\).

Combine this branch with \(h<D^{-s}\) and use the fixed positive intrinsic tensor floor and compact SPD range to convert tensor error to shear error. For any \(0<\gamma<\min(1/3,1-s)\) the resulting sufficient modulus is
\[
     O\!\left(E^\gamma+\omega(D^{-s})\right).
\]
For a Hölder-\(\alpha\) law this contains \(D^{-s\alpha}\). Composing a separately certified patch bridge \(E\lesssim \log B/B\), \(B=\log(1/\delta_{\rm patch})\), is allowed on the two admitted continuous fields; it does not continue arbitrary noisy input. This two-band upper is not a sharp modulus, not a proof for several simultaneously collapsing clusters, and not an estimated phase or finite-dose guarantee. Analytic proof only, no numerical optical computation, actual calibration or deployment.
