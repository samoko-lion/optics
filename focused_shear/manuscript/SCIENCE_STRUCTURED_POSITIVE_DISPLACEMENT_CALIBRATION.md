# A linear calibration modulus for structured nonmatching single-band pupils

**Reviewed scope:** exact structured positive compact displacement convolution, reference optical class and separately charged arms retained. Auxiliary convolved source is compared at central tensor level before original shear/isotropy normalization. A scalar point test is valid only at the actual calibrated center or with a uniform center certificate, not supplied by point counts alone. Linear mismatch radius lower holds for a class containing the explicit pure-pupil ambiguity; no arbitrary aberration claim.

*New analytic supplement subsequently independently reviewed. This is a sufficient exact optical-family assumption and a matching mismatch-radius obstruction inside that family, not a generic error bound or a sensor result.*

## Structured transfer and physical observation

In each admitted world, a true independently paid point uses a normalized stationary intensity \(P_i^r\) in a fixed registered coordinate system. Its OTF is \(e^{-ik\cdot d_i}H_i(k)\) in angular \(e^{-ik\cdot x}\) units, with \(H_i\) real even, supported on a common compact disk and bounded below on a fixed central square. Take \(H_i\) nonnegative, or suppose one fixed known real even polynomial sign correction works for every allowed centered transfer as in the matched-point theorem. The science pupil need not be the reference pupil. Assume their **intensities** instead satisfy the known structural relation
\[
 P_i^s=P_i^r*\lambda_i,\qquad
 \lambda_i \text{ a probability supported in } |u|\le R
\]
for a fixed finite \(R\); neither the actual displacement law \(\lambda_i\) nor the actual reference transfer is supplied. This is an exact stationary forward relation. A deterministic coherent pupil can induce this intensity relation; it does not assert an unobserved state held across a frame. Per-opportunity marks remain actual raw registered independent conditional HIT/MISS, with one true paid incident denominator and actual fixed translated square \(Q\) in each arm. Each true pre-optical science law \(\nu_i\) is a unit compact probability with uniformly bounded locations and covariance \(T_i=\tau_i S_i^2\), with positive intrinsic isotropic covariance floor, determinant-one SPD \(S_i\) in a fixed compact prior, and the usual local strict support/shear reserves where needed for the lower. No per-object radiality is imposed. The matched case is \(\lambda_i=\delta_0\).

The science mean is exactly the reference-state transfer applied to the compact **auxiliary** source \(\widetilde\nu_i=\nu_i*\lambda_i\). Its support grows by at most \(R\), and its central covariance is
\[
 \widetilde T_i=T_i+V_i,\qquad V_i=\operatorname{Cov}(\lambda_i)\succeq0 .
\]
The established matched-pair comparison first bounds the covariance of arbitrary bounded-support sources, before imposing the prior's intrinsic isotropy to interpret shear. Hence it applies to \(\widetilde\nu_i\) without assuming that those auxiliary sources share the original prior or have isotropic intrinsic shape. For two admitted worlds with science and actual reference raw patch discrepancies at most \(\delta\), the measured pair is already exactly matched for the auxiliary laws, giving
\[
 \|\widetilde T_1-\widetilde T_2\|\le
 \Psi(\delta),\qquad
 \Psi(\delta)=C\delta^{1/2}\exp[C'\log(1/\delta)/\log\log(1/\delta)]
\]
for small \(\delta>0\), with zero at exact equality. This step uses the actual two point laws and does not add mismatch inside the patch error. The optical nuisance is debited afterwards, in raw covariance units.

## A linear bound on the covariance debit

**From a calibrated probability TV or OTF bound.** Let \(\epsilon\) bound \(d_{\rm TV}(P_i^s,P_i^r)\) in both worlds. For either coordinate direction \(e\), at a sufficiently small fixed \(t>0\) with \(tR\le1\) and \(|\widehat P_i^r(te)|\ge h_*>0\),
\[
 1-\Re\widehat{\lambda_i}(te)
 \le |\widehat{\lambda_i}(te)-1|
 \le 2\epsilon/h_* .
\]
This uses the complete registered intensity transforms, including any optical phase ramp. Since \(1-\cos v\ge v^2/4\) for \(|v|\le1\), it follows that \(\mathbb E_{\lambda_i}(e\cdot U)^2\le 8\epsilon/(h_*t^2)\). Sum the two coordinate estimates to obtain \(\|V_i\|_{\rm op}\le\mathbb E|U|^2\le C\epsilon\), even when the displacement has an unknown nonzero mean. A calibrated sup difference of the actual OTFs gives the same argument with its radius instead of \(2\epsilon\).

**From a local raw point-response mismatch, without full-plane reconstruction.** Let \(Y_i^r(x)=\int_{x+Q}P_i^r\) and \(Y_i^{s,pt}(x)=\int_{x+Q}P_i^s\); the latter is the actual science-state response to a hypothetical centered point. Assume an independently qualified bound \(\sup_{x\in V}|Y_i^{s,pt}(x)-Y_i^r(x)|\le b\) on a fixed calibration pose patch \(V\). It is not inferred from the observed reference counts alone. For this local route assume \(V\) contains a fixed-radius ball about each allowed reference center \(d_i\), or a translated calibration patch with that same certified center reserve. Put \(A=|Q|\), \(B=\widehat{\mathbf 1_Q}/A\). Choose a fixed real even polynomial \(C\), \(C(0)=1\), with \(C B H_i\ge0\) on the common disk, uniformly positive near zero. For a physical square and nonnegative \(H_i\), take the product of \(1-(pk_\ell/2\pi j)^2\) for all its fixed nonzero sinc roots within the containing disk, along the two directions. Include the common known optical sign correction if needed.

Take a real smooth nonnegative bump \(\xi\) of positive integral supported in a sufficiently small ball about zero. Its autocorrelation \(\varphi=\xi*\xi(-\,\cdot)\) is even, with transform \(|\widehat\xi|^2\), and its support fits in the centered calibration ball. Define the real compact test \(\psi_i(x)=[C(D/i)\varphi](x-d_i)\), using differentiation in the pose coordinate. Its support lies in \(V\) and its \(L^1\) norm is fixed. The actual square-aperture geometry is used through \(B\); no aperture inversion or center inferred from the blurred scene is used. Parseval yields the exact scalar
\[
 \int_V \psi_i(x)[Y_i^r(x)-Y_i^{s,pt}(x)]\,dx
 =\frac{A}{(2\pi)^2}\int C(k)B(k)H_i(k)|\widehat\xi(k)|^2
                     [1-\Re\widehat{\lambda_i}(k)]\,dk .
\]
The common phase cancels in the pairing. The right side is nonnegative everywhere. On a fixed sufficiently small frequency disk \(|k|\le\omega\), \(\omega R\le1\), the multiplier before the bracket has a uniform positive floor. There \(1-\Re\widehat{\lambda_i}(k)\ge \mathbb E(k\cdot U)^2/4\) and \(\int_{|k|\le\omega}(k\cdot U)^2\,dk=\pi\omega^4|U|^2/4\). Thus \(c\,\mathbb E|U|^2\le b\|\psi_i\|_1\) and \(\|V_i\|\le Cb\). Equivalently a calibrated upper bound directly on this nonnegative scalar mismatch is enough. The compact centered test and positive corrected OTF, not an arbitrary finite grid of phase probes, are what make this local check sufficient.

## Consequences and the matching mismatch lower

Subtract the displacement covariance through the triangle inequality:
\[
 \|T_1-T_2\|\le\Psi(\delta)+C\epsilon
 \quad\text{or}\quad
 \|T_1-T_2\|\le\Psi(\delta)+Cb
\]
under the respective mismatch certificate. The shear map is uniformly Lipschitz on the original positive tensor bracket, so the same form holds for \(\|g_1-g_2\|\). With comparable positive separately paid iid allocations of total \(N\), raw square means in both arms have compact Fourier support because multiplication by \(\widehat\lambda_i\) preserves the reference support. Their bounded-mark polynomial fits and a joint fit over the admitted structured family give a sufficient worst-case upper \(C[N^{-1/4}\exp(C'\log N/\log\log N)+\epsilon]\) (or the same with \(b\)), including bounded-prior failure risk. Thus a linear calibration term is **added after** the inverse comparison, instead of entering its square-root argument. No claim about sharp subpower factors, exact quarter endpoint, or a lower rate under more restrictive morphology is made.

The previous deterministic flat-phase pair lies inside this structured class. Take a fixed real nonnegative centrally even compact pupil \(a_0\), its normalized intensity \(P_0\), and \(a_d=a_0(\cos(d\xi_1)+\sin(d\xi_1))\) for small \(d\). Field quadrature gives exactly \(P_d=P_0*Q_d\) with \(Q_d=(\delta_{de_1}+\delta_{-de_1})/2\) and equal overall normalization. Both world references are \(P_0\); choose respectively \((P_0,\nu_A=Z*Q_d)\) and \((P_d,\nu_B=Z)\) for the science pupil/source. The complete observed science means and point records are identical, but a strict interior source baseline \(Z\) and determinant-normalized covariance pullback give a shear gap of order \(d^2\). This is admitted for \(d<R\) if the uncertainty class contains these fixed pupils and sources. The TV, OTF sup and raw point-patch mismatches are \(O(d^2)\), by the centered second derivative bound or \(1-\cos(dk_1)\); choose \(d^2=c\epsilon\), or \(cb\), to be within that radius. Thus for this structured family the exact mean ambiguity and irreducible minimax RMSE floor are at least linear in the corresponding calibration radius even with arbitrary additional paid observations. This matches the *linear mismatch dependence* of the upper, not the subpower sampling factor. A lower in this subclass is not a lower for a narrower class excluding the pair or for an exactly supplied science pupil.

The finite displacement support assumption matters twice: it keeps the auxiliary source compact for the patch comparison, and converts a low-frequency response deficit to the full displacement second moment. For example arbitrary rare far shifts can have probability TV at most their tiny mixture weight but enormous displacement covariance; this is a failure of the covariance debit without a support/tail contract, not a new shear-alias claim in the original compact source class. Unstructured aberration, complex transfer without a known sign correction, unknown throughput, unrestricted field mismatch, moving masks, and common frame-correlated random states are distinct. No new physical instrument, calibration data, computation or experiment is used.
