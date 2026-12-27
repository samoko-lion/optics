**New recovery-stage document, independently statically audited; not an original historical byte stream.** Main standalone full proof appendix candidate independently static scope PASS: true clipped normalized Airy weak distributional cutoff, exact −2 spectral transpose, legal support/positivity, whole unnormalized field equality and actual all-pose HIT/MISS. Distinct physical effective shear only under selected effective isotropy; incident covariance equality only. Human proof review still outstanding; executed symbolic fixture separate.

# Author-only appendix candidate: an exact positive incident/effective counterpair

This is a standalone derivation of the worked example, not an extension of the theorem or a replacement for independent human review. We exhibit two families of compact nonnegative conditional source densities with identical complete untagged laws, identical incident-weighted covariance, and different throughput-weighted **pre-window** covariance.

## A. Observation contract and the two targets

Use the Fourier convention \(\widehat f(k)=\int_{\mathbb R^2}e^{-ik\cdot x}f(x)\,dx\), and measure position in units of the fixed square-pixel side. The true incident cutoff \(\kappa\) is uniformly distributed on \([1,2]\), in radians per pixel pitch; the distribution is known but the cutoff of an individual incident is not recorded. Put \(s=1/\kappa\). The clear circular pupil gives the normalized Airy point-spread intensity \(P_\kappa\). Let the known efficiency and phase displacement be
\[
 \eta(\kappa)=\frac{\kappa}{1+\kappa},\qquad
 d(\kappa)=\frac{e_1}{1+\kappa}.
\]
An unblurred pre-phase position \(X\) at fixed cutoff is drawn from a unit-mass conditional density \(f_\kappa\). The unconditional registered image intensity per true incident is
\[
 I_f(y)=\int_1^2 \eta(\kappa)\,(P_\kappa*f_\kappa)(y-d(\kappa))\,d\kappa .
\]
For the unit square \(Q_z\) centered at pose \(z\), the categorical law is \(\Pr(\mathrm{HIT}\mid z)=\int_{Q_z} I_f(y)\,dy\) and \(\Pr(\mathrm{MISS}\mid z)=1-\Pr(\mathrm{HIT}\mid z)\). MISS includes throughput loss as well as the optical image outside \(Q_z\). The record retains no wavelength mark and is not normalized by successful capture.

We compare two normalized spectral weights on the **unblurred** position \(X\): \(\tau_I=1\), and \(\tau_E=\eta/Z\), where
\[
 Z=\int_1^2\eta(\kappa)\,d\kappa=1-\log(3/2)>0.
\]
The second target describes weighting by throughput before the square, not conditioning on actual HIT. For any such weight define \(a=\tau/\eta\). The incident rows satisfy \(a_I=1+s,\ a_Id_1=s,\ a_Id_2=0\). For the effective rows, \(Za_E=1,\ Za_Ed_1=s/(1+s),\ Za_Ed_2=0\). The latter nonconstant row is not affine in \(s\): at \(1/2,3/4,1\) its successive sample values are \(1/3,3/7,1/2\), with second difference \(-1/42\). The actual equality and inequality of the two target covariances will be computed explicitly below; these weight identities by themselves are not the two-world proof.

## B. Airy transfer on the two signed branches and at the true cutoff

For \(r=|k|\) the clear-pupil normalized OTF is
\[
 H_\kappa(r)=
 \begin{cases}
 \dfrac2\pi\!\left[\arccos(r/\kappa)-(r/\kappa)\sqrt{1-(r/\kappa)^2}\right],&0\le r<\kappa,\\
 0,&r\ge\kappa.
 \end{cases}
\]
This is the normalized pupil autocorrelation: two unit disks at separation \(2r/\kappa\) have overlap area \(2\arccos(r/\kappa)-2(r/\kappa)\sqrt{1-(r/\kappa)^2}\). It gives \(H_\kappa(0)=1\). On the actual central signed ray \(k=te\), \(e\) a unit vector, with \(V_z(s)=\int_0^s\sqrt{1-zv^2}\,dv\), the true transfer is \(1-(4/\pi)|t|V_{t^2}(s)\). The analytic expression on the positive half is \(1-(4/\pi)tV_{t^2}(s)\), and on the negative half it is \(1+(4/\pi)tV_{t^2}(s)\). These are the two central branch expressions; neither replaces the clipped physical transfer beyond its cutoff.

For fixed \(r>0\), differentiate with respect to \(\kappa\) on the transmitting side \(\kappa>r\), writing \(G=\sqrt{\kappa^2-r^2}\):
\[
 \partial_\kappa H_\kappa=\frac{4r}{\pi}\frac{G}{\kappa^3},\qquad
 \partial_\kappa^2H_\kappa=\frac{4r}{\pi}
 \frac{3r^2-2\kappa^2}{\kappa^4G}.
\]
The operator, with its signs fixed, is
\[
 L_r=\kappa(\kappa^2-r^2)\partial_\kappa^2+(2\kappa^2-3r^2)\partial_\kappa.
\]
After substitution the two coefficients \(3r^2-2\kappa^2\) and \(2\kappa^2-3r^2\) cancel against the shared factor \((4r/\pi)G/\kappa^3\). On the nontransmitting side \(H_\kappa=0\). As \(\kappa\downarrow r\) from the transmitting side, \(H_\kappa=O((\kappa-r)^{3/2})\) by integration of the first derivative, the first derivative is \(O((\kappa-r)^{1/2})\), and the second derivative has at most a locally integrable inverse-root singularity. Both \(H_\kappa\) and its first derivative join their zero-side values. Thus the distributional second derivative has no Dirac boundary term, and \(L_rH_\kappa=0\) distributionally in \(\kappa\), including at the physical moving cutoff. At \(r=0\), \(H_\kappa=1\) and \(L_0H_\kappa=0\) directly on \(\kappa>0\). The later test is supported strictly inside \([1,2]\), so no spectral band-endpoint term is needed.

## C. Interior spectral test and its three exact pairings

Let \(w\) be a nonnegative smooth unit-integral function proportional to \(\exp[-1/(1-16(\kappa-3/2)^2)]\) for \(|\kappa-3/2|<1/4\) and zero outside. The word “unit” defines its normalization; none of the steps require numerical integration of this bump. Set \(b=(1+\kappa)^3w/\kappa^2\). The distributional transpose against smooth spectral tests, with derivatives in \(\kappa\), is
\[
 L_r^{\mathsf t}b=A+r^2 B,\qquad
 A=(\kappa^3 b)''-(2\kappa^2 b)',\qquad
 B=-(\kappa b)''+(3b)' .
\]
For any smooth \(g\) on the interval, \(\int_1^2 A g=\int_1^2 b L_0g\). Integration by parts leaves only the boundary expression
\([g(\kappa^3b)'-g'\kappa^3b-2g\kappa^2b]_1^2\), which is zero by compact support. Direct differentiation gives
\[
 L_0\,1=0,\qquad L_0(1/\kappa)=0,\qquad
 L_0\!\left(\frac1{1+\kappa}\right)=-\frac{2\kappa^2}{(1+\kappa)^3}.
\]
Multiplication by \(b\) in the final case gives \(-2w\) pointwise. Consequently, with all integrals here taken over \([1,2]\),
\[
 \int A=0,\qquad \int sA=0,\qquad \int A\,d_1(\kappa)=-2.
\]
The last number does not depend on a computed bump integral or on a numerical value for \(Z\).

## D. Explicit positive family and exact equality of all raw outcomes

Let \(\chi\) be a radial nonnegative smooth unit-integral bump proportional to \(\exp[-1/(1-16|x|^2)]\) for \(|x|<1/4\) and zero outside. Write \(T=\partial_{x_2}\), \(x_0=(2/5)e_1\), and \(c_\kappa=x_0-d(\kappa)\). Start with the centered unit disk density \(f_0(x)=\pi^{-1}\mathbf 1_{\{|x|<1\}}\); the prior requires compact measurable nonnegative densities, not that this disk baseline be everywhere smooth. Define
\[
 v_\kappa(x)=\eta(\kappa)^{-1}
   \big[A(\kappa)T\chi(x-c_\kappa)
         +B(\kappa)(-\Delta_x)T\chi(x-c_\kappa)\big],\qquad
 f_\kappa^\pm=f_0\pm\epsilon v_\kappa .
\]
Each derivative term has spatial integral zero, so \(f_\kappa^\pm\) has unit mass for every cutoff. Where \(A\) or \(B\) can be nonzero, \(5/4\le\kappa\le7/4\), so \(4/11\le d_1\le4/9\). The larger absolute difference of these displacement endpoints from \(2/5\) is \(2/45\); hence the support of each perturbation lies in \(|x|\le 1/4+2/45=53/180<1\). Smooth compact spectral and spatial functions, and \(\eta\ge1/2\), give \(M=\sup_{\kappa,x}|v_\kappa(x)|<\infty\). Choose
\[
 \epsilon=\min\!\left\{\frac1{4\pi(1+M)},\,\frac Z{16}\right\}>0.
\]
On the perturbation support the baseline is \(1/\pi\), and \(\epsilon M\le1/(4\pi)\), so both conditional densities are at least \(3/(4\pi)\) there. Outside that support the perturbation vanishes. This establishes physical nonnegativity and conditional normalization without sampling either density.

To compare the registered optical intensities before the square, the true \(\eta(\kappa)\) cancels its reciprocal in \(v_\kappa\). The Fourier phase factors from the known displacement and the source bump center are \(e^{-ik\cdot d(\kappa)}e^{-ik\cdot c_\kappa}=e^{-ik\cdot x_0}\), while \(T\) contributes \(ik_2\) and \(-\Delta_x\) contributes \(r^2\). All remaining optical contrast is therefore
\[
 \widehat I_{f^+}(k)-\widehat I_{f^-}(k)
  =2\epsilon e^{-ik\cdot x_0}(ik_2)\widehat\chi(k)
       \int_1^2 H_\kappa(r)\,[A(\kappa)+r^2B(\kappa)]\,d\kappa=0 .
\]
Indeed the last integral is \(\langle H_\kappa,L_r^{\mathsf t}b\rangle=\langle L_rH_\kappa,b\rangle=0\) by the distributional cutoff calculation, including frequencies whose cutoff lies within the active spectral support. The registered intensities are integrable, so Fourier uniqueness gives equality almost everywhere, which is enough to integrate over any translated square. Both HIT and the true complementary MISS laws thus agree at every pose. This is equality of the complete measured law, not just a few coincident Fourier samples, moments, or captured-normalized scores.

## E. Covariance and the conditional physical shear statement

The disk baseline has centroid zero and covariance \(I_2/4\): angular integration gives zero cross terms and \(\pi^{-1}\int_0^{2\pi}\cos^2\theta\,d\theta\int_0^1 r^3\,dr=1/4\). For the translated derivative bump, integration by parts and the centered radial \(\chi\) give
\[
 \int x\,T\chi(x-c_\kappa)\,dx=-e_2,\qquad
 \int xx^{\mathsf T}T\chi(x-c_\kappa)\,dx
   =-(c_\kappa e_2^{\mathsf T}+e_2c_\kappa^{\mathsf T}).
\]
The \((-\Delta_x)T\) term contributes zero to mass, first moment and raw second moment because its formal transpose annihilates every polynomial of degree at most two. Thus the aggregate first-moment perturbation for target \(\tau\) is \(\mp\epsilon e_2\int aA\). It vanishes for both targets by \(\int A=\int sA=0\), so in both cases the raw second tensor is also the central covariance.

With incident weighting, \((1+s)c_\kappa=(1+s)x_0-se_1\), whose pairing with \(A\) vanishes. With effective weighting, \(\int A c_\kappa=x_0\int A-e_1\int A d_1=2e_1\). Therefore
\[
 \Sigma_I^+=\Sigma_I^-=\frac14I_2,\qquad
 \Sigma_E^\pm=\frac14I_2\mp\frac{2\epsilon}{Z}
             (e_1e_2^{\mathsf T}+e_2e_1^{\mathsf T}).
\]
The sign is fixed by the displayed spatial integration by parts and the spectral pairing \(-2\). Since \(0<\epsilon/Z\le1/16\), the effective eigenvalues are \(1/4\pm2\epsilon/Z\) and lie in \([1/8,3/8]\). The effective covariances have common trace \(1/2\), different cross entries, and cannot be proportional.

For the **effective selected target**, one may express each physical world using one common, cutoff-independent, determinant-one positive symmetric stretch
\[
 S_\pm=\frac{(\Sigma_E^\pm)^{1/2}}{(\det\Sigma_E^\pm)^{1/4}},
 \qquad X_\kappa^\pm=S_\pm U_\kappa^\pm.
\]
The pullbacks \(U_\kappa^\pm=S_\pm^{-1}X_\kappa^\pm\) have effective aggregate covariance \(\sqrt{\det\Sigma_E^\pm}\,I_2\), so are admissible for the positive isotropic-target definition of physical shear. Since the effective covariances are nonproportional, the \(S_\pm\) are different. The common intrinsic disk of radius 2 is sufficient: \(\|S_\pm^{-1}\|_{\mathrm{op}}\le3^{1/4}<2\) because the positive eigenvalues of each effective covariance have ratio at most three. This physical conclusion is for **one selected weighting**, not simultaneous intrinsic isotropy for the incident and effective weights. The incident covariance equality holds as a pre-optical covariance statement; applying the same \(S_\pm^{-1}\) to it need not give an isotropic incident intrinsic tensor.

## F. Reproducibility boundary

The source comparison follows the tracked [worked proof](../theory/general/foundations/SCIENCE_EXPLICIT_INCIDENT_EFFECTIVE_POSITIVE_SAME_LAW_COUNTERPAIR.md). The [executed symbolic arithmetic receipt](../reproducibility/author_arithmetic_check/CORE_COUNTERPAIR_RUN_RECEIPT.md) is a separate check of the signed operator/transpose coefficients, the \(-2\) pairing under declared symbolic unit bump mass, the signed spatial tensor, and the support/positivity bounds, with four expected rejected mutations. It does not compute a bump integral or propagate, sample, or measure an optical field. The analytic clipping, full-law equality, and selected-isotropic physical interpretation are the arguments above and still require a human verification record. No new computation, experiment, novelty assertion or manuscript edit was made for this candidate.
