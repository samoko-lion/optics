# Known-phase chromatic shear: exact observability, finite-menu aliases, and bounded-pose statistical limits

**Analytic reconstruction, not a recovered historical file.** This note derives the older exact observation and non-root-n statements from scratch and compares them with the subsequent power lower and fixed-gap Hölder upper. All quantities are for ideal raw per-incident observations. No instrument calibration or empirical performance is inferred.

## 1. One optical model, three distinct observations

Fix a centered physical square Q of area A, positive distinct known angular-frequency cutoffs \(0<\kappa_1<\cdots<\kappa_B\), and exact signed band shifts \(d_j\) in the same registered coordinates. A unit-incident source is given by compact nonnegative measures \(\mu_j\) in post-shear, pre-phase coordinates, with masses \(w_j\) summing to one. Let \(P_j\) be the unit-flux clear Airy intensity, whose transfer \(H_j\) is strictly positive for \(|k|<\kappa_j\), zero for \(|k|\ge\kappa_j\) and no greater than one. Write \(K_j=\mathbf1_Q*P_j\). The hit probability with Q translated to pose x is
\[
 Y(x)=\sum_j (K_j*\mu_j)(x-d_j).
\]
Each shot's MISS has probability \(1-Y(x)\). This is not normalized by the recorded hits. In the angular-frequency convention \(\widehat f(k)=\int e^{-ik\cdot x}f(x)\,dx\),
\[
 \widehat Y(k)=\widehat{\mathbf1_Q}(k)
     \sum_j H_j(k)e^{-ik\cdot d_j}\widehat\mu_j(k).
\]

Separate (i) exact knowledge of the continuous function Y on an open two-dimensional patch, (ii) a finite menu of allowed poses, and (iii) actual Bernoulli shots at poses chosen causally from a fixed bounded compact set X. In the statistical experiment the incident count n is known; each allowed procedure may randomize its next pose using the past but gets only its actual hit/MISS. Pose labels are retained. An ancillary point record contributes no object distinction if it is an identical independent factor or identical conditional kernel in the complete record law; mere equality of marginals under a varying coupling does not suffice. The upper rate discussed below uses iid poses on a fixed square inside the available patch; it is not a statement about an arbitrary predetermined menu.

The target tensor is \(T=\operatorname{Cov}(\sum_j\mu_j)\). Its spin component is \(T_{11}-T_{22}\). If the pre-shear aggregate central covariance is \(\tau I\) with τ bounded below and the common physical shear is determinant-one SPD, then \(T=\tau S^2\) and \(S=T^{1/2}/(\det T)^{1/4}\). This aggregate constraint does not require the individual band shapes to be radial.

## 2. Exact open-patch observability

The spectrum \(\widehat Y\) is integrable and supported on the disk of radius \(\kappa_B\), so inverse Fourier integration gives a real-analytic function on the whole plane. If two fields agree on an open pose patch, they agree on the plane. On an open subset of the outer annulus \(\kappa_{B-1}<|k|<\kappa_B\), only the last band is present. Choose the subset off the square's sinc-zero lines. On it, the known aperture, active OTF and phase are nonzero. Cancelling them gives equality of the two **weighted** last-band transforms. A compactly supported measure has an entire transform, so equality on that open real subset implies equality on all real frequencies and hence equality of the measures. Subtract this band and descend to the next annulus. For a one-band list start with any interior disk portion off the aperture zeros.

This identifies each weighted \(\mu_j\), including its mass, without separately dividing by \(w_j\). A zero-weight slot simply yields the zero measure. The post-shear aggregate tensor is then identified, and under the stated intrinsic-isotropy and determinant-one premises so are the intrinsic covariance τI and S. No rate follows from equality and analytic continuation.

## 3. A bounded-pose spin functional has no Lipschitz representation

For the lower, restrict the source class to one smooth centered strictly interior baseline with positive density on a small open disk D centered at the registered post-shear pre-optical origin in one band b of fixed positive weight \(w_b\). Take the conditional band centroids to be zero at baseline. Keep all other bands fixed at their post-shear profiles. On D use real separately even \(f\in C_c^\infty(D)\) with zero mass and zero trace moment,
\[
 \int f=0,\qquad \int |u|^2 f(u)\,du=0,\qquad
 \ell(f)=\int (u_1^2-u_2^2)f(u)\,du.
\]
The parity gives zero first moments and zero mixed second moment. Let \(Af=(K_b*f)(\,\cdot-d_b)\) restricted to X.

There is no finite C for which \(|\ell(f)|\le C\|Af\|_{\infty,X}\) on this space. Indeed, such a bound would make \(\ell\) a bounded functional of \(Af\). Extend by Hahn–Banach to C(X) and represent it by a finite signed measure λ on X. Moving the convolution to the adjoint gives the bounded real-analytic function
\[
 \psi(u)=\int_X K_b(x-d_b-u)\,d\lambda(x).
\]
The separately even part of ψ has identical integrals against the test space. The difference \(u_1^2-u_2^2-\psi_{\rm ev}(u)\) annihilates the common kernel of the two mass/trace rows. It therefore equals \(c_0+c_2|u|^2\) on D, first against even tests and then pointwise by continuity and parity. Analytic identity gives the same relation everywhere on the real plane. The remaining quadratic polynomial \((1-c_2)u_1^2-(1+c_2)u_2^2-c_0\) is unbounded, contradicting boundedness of \(\psi_{\rm ev}\).

Consequently for every M>0 there is one fixed smooth \(f_M\) with \(\ell(f_M)=1\) and \(\|Af_M\|_{\infty,X}\le 1/M\). For sufficiently small t>0, change the conditional density in band b by \(tf_M/w_b\). It remains nonnegative and normalized in the same compact support, and all band centroids remain zero. Its weighted aggregate tensor changes by \((t/2)\operatorname{diag}(1,-1)\). Thus its spin changes by t at fixed trace, while the patch mean discrepancy is at most \(t/M\). For a genuine open patch the two forward means are not exactly identical, by the previous section.

For an actual shear lower, choose the baseline at an interior aligned \(S_0\) with \(T_0=\tau_0 S_0^2\), and strict support and covariance slack. For small t, set \(S_t=T_t^{1/2}/(\det T_t)^{1/4}\) and pull back all resulting post-shear conditional profiles by \(S_t\). The intrinsic aggregate tensor is now exactly \(\sqrt{\det T_t}I\). Its floor and the strict supports persist by continuity. An aligned \(S=\operatorname{diag}(a,a^{-1})\) has reduced \(g=(a^2-1)/(a^2+1)\) and tensor spin divided by trace \(2g/(1+g^2)\); the derivative of this last ratio has magnitude at most two. At the fixed trace, the reduced-shear gap is at least \(t/(2\operatorname{tr}T_0)\). No extra exact intrinsic-size constraint or all-band radiality is used.

## 4. Exact fixed-menu aliases and the adaptive non-root-n theorem

**Fixed menu.** If X is any fixed finite menu and \(\ell\) vanished on the kernel of its finite measurement vector, it would factor linearly through that vector. This would give precisely the bounded analytic adjoint contradicted above. Thus there is a smooth f with \(\ell(f)=1\) and \(Af=0\) on the menu. A sufficiently small positive t gives an admissible exact equal-law pair, retaining even the true MISS at every menu pose. Any procedure restricted to that menu has equal transcript laws under the pair, including adaptive repeats, regardless of incident count. Its worst-case RMSE is at least half the pair's nonzero target gap. The pair and gap may depend on the menu; this says nothing about a common gap for an increasingly fine grid.

**Bounded adaptive continuous poses.** On X the baseline hit and MISS probabilities have a common positive floor η: the square and its complement each receive positive Airy flux and the capture is continuous on a compact set. For small t the modified floors are at least η/2. Ber(\(p\)) versus Ber(\(q\)) has KL at most \((p-q)^2/[q(1-q)]\). For any common adaptive policy, at a fixed history the pose-selection kernels coincide; the KL chain rule therefore adds only the Bernoulli divergences. The joint bound is
\[
 {\rm KL}(P_0,P_t)\le 4n(t/M)^2/\eta^2.
\]
The same applies with a pathwise cap n and common padding. Fix M first, and use \(t=\eta M/(8\sqrt n)\) for all sufficiently large n. The source perturbation is then admissible, KL≤1/16 and TV<1/4. For equal binary priors the Bayes squared risk of any scalar estimator is at least the squared half-gap times \(1-\mathrm{TV}\): with record densities p and q the exact Bayes expression uses harmonic overlap \(\int 2pq/(p+q)\), which dominates \(\int\min(p,q)\). Thus the worst-case RMSE is at least \(t/4\) for spin, and at least \(t/(8\operatorname{tr}T_0)\) for the aligned shear submodel. The chosen \(f_M\) works uniformly over policies on X. Taking n large after each fixed M proves
\[
 \sqrt n\,R_n\longrightarrow\infty
\]
for the minimax RMSE over the stated admitted class. This is qualitative, since no bound on the size of \(f_M\) as M increases was used. It is compatible with a root-n result for a fixed known radial profile or a different fully radial prior.

## 5. Comparison with later lower and upper bounds

**Quantitative lower in the same broad class.** A later independently checked constructive result gives, for bounded adaptive true hit/MISS and the same strict centered lower submodel,
\[
 R_n\ge c\,n^{-1/4}\exp[-C\log n/\log\log n]
\]
for all sufficiently large n, and a corresponding deterministic spatial patch-modulus lower \(\delta^{1/2}\exp[-C\log(1/\delta)/\log\log(1/\delta)]\). Its additional mechanism is exact cancellation of the low spatial Taylor jets, not simply the preceding Hahn–Banach argument. For orientation, multiply the known square transfer by the fixed polynomial with matching axis sign flips at its in-band sinc zeros. Together with a positive Fourier bump this gives a definite nonnegative frequency weight. If \(R_d\) represents the spin functional on degree ≤d polynomials and \(\Pi_d\) is its weighted projection, the degree-≤d+2 polynomial \(Z=(I-\Pi_d)(|k|^2R_d)\) kills every ordinary spectral moment through degree d and satisfies
\[
 \ell(Z)=-\int |k|^2R_d(k)^2 W(k)\,dk .
\]
Here \(\ell\) is the equivalent frequency-jet functional \(-\partial_{11}+\partial_{22}\). Testing \(R_d\) against \(k_2^2-k_1^2\) proves nonzero spin after normalization. The compact bump is a fixed smooth bump convolved with order-M small square laws; assigning each derivative to a different square costs \((CM)^M\) without enlarging the permitted support. The orthogonality through \(M-2\) makes the actual spatial response cost \((C/M)^M\) on the bounded pose set. At \(t_M=\exp[-M\log M-O(M)]\) positivity is maintained, the mean difference is of order at most \(\exp[-2M\log M]\), and \(M\log M=\tfrac14\log n+O(\log\log n)\) gives the displayed lower by the same Bernoulli KL method. This is an all-estimator lower, not a pure \(n^{-1/4}\) endpoint, a matching rate, or a passive full-plane conclusion. It transfers to actual aligned shear only under the strict aggregate-isotropic construction above.

**Sufficient fixed-gap upper.** A later independently checked deterministic comparison gives \(\|g_1-g_2\|\le C\delta^\beta\) for some model-dependent \(\beta>0\), where \(\delta\) is the uniform difference of the two admitted raw means on the same fixed open patch. This applies to arbitrary compact conditional shapes and weighted bands, including unknown or zero masses, with the known fixed separated list, exact phase, and aggregate covariance reserve. It makes no uniform claim as gaps vanish. The proof first propagates the real-patch discrepancy to a small complex spatial polydisc by tensor interpolation, which gives the ordinary spectral polynomial moments with error amplification \(\exp(CN\log(N+2))\) through degree N. Approximate each weighted square-convolved band characteristic on the fixed frequency disk by its degree-m Taylor polynomial, with error \(\exp[-m\log m+O(m)]\). Test the actual mixed spectral moments against degree-\(O(m)\) polynomial windows concentrated inside known annuli. The positive diagonal norm on each inner window costs only \(\exp(O(m))\); descending through the bands and taking sufficient localization degree absorbs, rather than leaves, the lower-band leakage. Setting \(m\asymp\log(1/\delta)/\log\log(1/\delta)\) with a sufficiently small prefactor gives the stated positive Hölder exponent. The Taylor jets give weighted raw moments; known square jets and phases are removed, bands are summed and centralized, and the tensor reserve stabilizes the shear normalization. Individual band masses are never divided out.

A fixed-square iid hit/MISS histogram and admitted-model fit can give a continuous-field comparison radius \(O((\log n/n)^{1/4})\) with failure probability \(n^{-2}\): use a square mesh with order \((n/\log n)^{1/4}\) bins per axis, divide each hit count by its known incident pose mass and apply a simultaneous Bernstein bound, then the uniform spatial Lipschitz bound and a fit to admissible means. Inserting the radius into the Hölder comparison and bounding the output on the failure event gives sufficient iid RMSE \(O((\log n/n)^{\beta/4})\). This is not a continuation of an arbitrary noisy histogram. The fixed positive known weights of the lower are an admitted subset of the upper's mass class, and the aligned strict baseline is a subset of the upper's broad compact aggregate-isotropic model whenever that baseline is admitted. The bounds do not close the rate gap. In particular, the exact open-patch statement does not imply parametric estimation, and the exact finite-menu pair is not a counterexample on a continuously observed open patch.

## Recovery and reproducibility boundary

This document is a newly written analytic proof, not a byte-identical copy of the former manuscript or its history. The original historical source, numerical witness bytes, checker programs, execution outputs, and their original Git objects or hashes were not supplied to this recovery and have not been reconstructed here. No missing optical fixture, exact numerical receipt, or old repository state is certified by this note. The qualitative proofs above are self-contained and require no archived numerical asset; the two later rates are distinguished comparisons, not substitutes for any missing numerical certificate. No data, optical simulation, publication, or repository action is represented.

Recovery status: this newly written analytic account is based on earlier checked mathematical results; the exact reconstructed text has received independent mathematical review with the stated copy and scope repairs (see RECOVERED_ANALYTIC_THREE_DOCUMENT_REVIEW.md). This review is not human sign-off. It is not an original historical file nor a fresh numerical replay. Separate hash-identical nominal 9/225 source recovery is recorded elsewhere.
