# Registered square-aperture Airy imaging: exact finite-band recovery and a bounded-patch comparison

*Analytic reconstruction from independently checked proof receipts. It is a standalone account of the model and proof, not a claim to reproduce the wording or bytes of an earlier document.*

## Model and absolute normalization

Use angular spatial frequency \(k\), with transform \(\widehat f(k)=\int e^{-ik\cdot x}f(x)\,dx\) and inverse factor \((2\pi)^{-2}\). One clear circular pupil band has intensity cutoff \(\kappa>0\). Write \(\beta=\kappa/2\). The field amplitude formed by the inverse transform of the uniformly illuminated disk \(\{|k|\le\beta\}\) is
\[
 a_\beta(x)=\frac{\beta J_1(\beta|x|)}{2\pi|x|},
 \qquad \|a_\beta\|_2^2=\frac{\beta^2}{4\pi}.
\]
The first equality comes from angular and radial integration on the disk; the second is Plancherel. Thus the **unit-mass intensity** is \(P_\kappa(x)=J_1(\beta|x|)^2/(\pi|x|^2)\), with the value at zero understood by continuity. Its optical transfer function \(H_\kappa\) is the pupil autocorrelation divided by the disk area. For \(0\le u=|k|/\kappa\le1\) this is
\[
 H_\kappa(k)=\frac2\pi\{\arccos u-u\sqrt{1-u^2}\},
\]
and it is zero for \(u>1\). Hence \(H_\kappa(0)=1\), \(H_\kappa>0\) strictly inside its support, and \(0\le H_\kappa\le1\). The cutoff is that of the **intensity transfer**, not the field-pupil radius.

Let \(Q=[-p/2,p/2]^2\) be one fixed physical square translated to known position \(x\) in a common coordinate system. It has geometric area \(A=p^2\) and Fourier multiplier
\[
 W(k)=A\,\sinc(pk_x/2)\sinc(pk_y/2), \qquad \sinc u=\sin(u)/u,\ \sinc 0=1.
\]
The square is symmetric, so its translated integrated mean is convolution by its indicator; this is not a point sample or projection. Let \(0<\kappa_1<\cdots<\kappa_B\) be a supplied finite list of distinct pure Airy cutoffs. Mode \(j\) has admitted mass \(w_j\ge0\), with \(\sum w_j=1\), and a compact intrinsic conditional probability law \(\mu_j\). A common determinant-one symmetric positive definite map \(S\) acts on all bands before optical shift and blur. Denote the weighted shifted pre-Airy law by \(\nu_j=w_j(\tau_{c+d_j}\circ S)_\#\mu_j\), where \(c\) is a possible common origin offset and \(d_j\) is the supplied signed optical shift of the cutoff label \(j\). For a uniform comparison the actual shifted positions lie in a fixed disk and the known shifts are bounded in the chosen gauge. The raw square-hit probability is
\[
 Y(x)=\int_{Q+x}\sum_j (P_{\kappa_j}*\nu_j)(y)\,dy,
 \qquad
 \widehat Y(k)=W(k)\sum_j H_{\kappa_j}(k)\widehat\nu_j(k).
\]
The probabilities \(Y(x)\) and \(1-Y(x)\) refer to one true prewindow admitted opportunity. The latter includes positions not captured by this physical square. They are not conditional on detection. If independently sampled observations are stipulated, record each registered pose and the one binary HIT/MISS mark even at a miss. The deterministic input below is either the exact continuous mean on an open patch, or a discrepancy between two admissible continuous means there. A finite histogram, collected count, set of commanded dithers, or point-PSF image is not that input.

## Exact finite-band identification from an open patch

**Theorem.** Two admitted models with the same known aperture, cutoff list and per-cutoff relative shifts, and the same exact raw \(Y\) on any nonempty open two-dimensional patch, have the same weighted shifted laws \(\nu_j\) at every listed cutoff. If their admitted aggregate intrinsic distribution \(\bar\mu=\sum_j w_j\mu_j\) has central covariance \(\tau I\), \(\tau>0\), their shear maps \(S\) are equal. Exact mode weights can be zero, but no conditional profile is identified in a zero-mass mode.

**Proof.** The transform is integrable and supported in \(|k|\le\kappa_B\); hence its inverse is real analytic, in fact it extends to an entire Fourier integral in the two spatial variables. Equality on a real open patch gives equality everywhere. The fields are integrable with \(\int Y=A\) by positivity, unit incidence, and \(H_\kappa(0)=1\), so equality also holds for their Fourier transforms. Between \(\kappa_{B-1}\) and \(\kappa_B\) all modes except \(B\) vanish. On the part of that annulus off the square's vertical and horizontal sinc-zero lines, divide by \(WH_{\kappa_B}\). This identifies \(\widehat\nu_B\) on a real open set. The transform of a compact finite measure is entire; its restrictions are real analytic, so equality on that set pins down the transform globally on \(\mathbb R^2\). Fourier uniqueness identifies the weighted measure. Subtract its full actual contribution and descend through the known list, with \(\kappa_0=0\). Divisions occur only where the real aperture and optical multipliers are nonzero. The argument works even if an entire slot is zero.

Remove each known \(d_j\) from the corresponding identified law and form their **weighted sum** before taking a central covariance \(T\). A common unknown translation does not affect \(T\), but the between-band centroid terms generally do. Thus \(T=S(\tau I)S^\top=\tau S^2\), and
\[
 S=(T/\sqrt{\det T})^{1/2}.
\]
In particular the two-component reduced shear is
\[
 g(T)=\frac{(T_{11}-T_{22},\,2T_{12})}{\operatorname{tr}T+2\sqrt{\det T}}.
\]
A compact, nondegenerate radial aggregate about its centroid suffices for the covariance hypothesis. The theorem is broader: each compact conditional profile may be nonradial and have its own centroid; only the complete aggregate's central covariance must be positive and isotropic. Bandwise radiality about different centers is not by itself enough to guarantee aggregate isotropy. Conversely, if the intrinsic central covariance is a completely free anisotropic nuisance, the same de-shifted pre-Airy laws can be pulled back under different candidate \(S\)'s, provided both pulled-back profiles meet the prescribed source support and other admission conditions, and no unique shear follows without an additional source constraint. \(\square\)

## Quantitative comparison on fixed guarded real frequency windows

Uniformly bound actual shifted source locations by \(R_s>0\), assume \(\tau\ge\tau_*>0\), and put \(S\) in a fixed compact positive range. For each detector axis and their unit diagonal \(e\), fix closed intervals \(I_{j,e}\subset(\kappa_{j-1},\kappa_j)\) of positive length off the square zeros. Such intervals exist because the real sinc zeros on these lines are discrete. Denote by \(\ell>0\) their common lower length, and by \(w_*,h_*>0\) the lower bounds there for \(|W(te)|/A\) and \(H_{\kappa_j}(te)\), respectively. Let \(\delta_F\) bound the absolute Fourier difference normalized by **the square area \(A\)** on these windows. A complete raw \(L^1\) discrepancy divided by \(A\) implies this premise.

At one of the three directions let \(f_j(z)\) be the difference of the two weighted mode transforms \(\widehat\nu_j(ze)\). It is entire and \(|f_j(z)|\le2e^{R_s|\Im z|}\). Fix \(T_f\ge\kappa_B\) for the complex evaluation disk and write \(x_j=\sup_{|z|\le T_f}|f_j(z)|\). Choose \(N\ge\max(2,R_sT_f)\) equispaced nodes **spanning both endpoints** of each real interval. For an entire \(f\) with the same exponential bound, its polynomial interpolant and Cauchy contour remainder give
\[
 \sup_{|z|\le T_f}|f(z)|\le Q_0^{N-1}\max_{\rm nodes}|f(t)|+
 R_N,\quad Q_0=\max(1,4\mathrm e T_f/\ell),\quad
 R_N=4e^{R_sT_f}(2\mathrm e R_sT_f/N)^N .
\]
For the first term, each Lagrange numerator factor is at most \(2T_f\), the node spacing is at least \(\ell/(N-1)\), and the sum of the reciprocal factorial factors is \(2^{N-1}/(N-1)!\). The remainder is the integral of
\(f(\zeta)\prod_t(z-t)/[(\zeta-z)\prod_t(\zeta-t)]\) divided by \(2\pi i\) on \(|\zeta|=T_f+N/R_s\). The radial clearance is \(N/R_s\), the ratio of radius to clearance is at most two, and the bound for \(f\) on the circle is \(2e^{R_sT_f+N}\). This establishes \(R_N\) without continuing the Airy or sinc factors off the real axis.

On the real nodes of \(I_{j,e}\), lower bands are absent. Dividing by the known real nonzero factors and accounting for errors of the higher bands gives, for \(L_N=\max(1,(w_*h_*)^{-1})Q_0^{N-1}\),
\[
 x_j\le L_N(\delta_F+\sum_{i>j}x_i)+R_N,\qquad
 \sum_j x_j\le (1+L_N)^B(\delta_F+R_N).
\]
The latter follows from summing the inequalities backward, so uncertain subtraction incurs a real error debit. For \(D=\log(1/\delta_F)\) large, take \(N=\lceil2D/\log D\rceil\). Then \(\log R_N=-2D+O(D\log\log D/\log D)\) and the amplification factor is \(\exp(O(D/\log D))\). Thus
\[
 \sum_j x_j\le C\delta_F\exp(C'D/\log D)\le C_\theta \delta_F^\theta
 \quad\text{for every fixed }0<\theta<1
\]
for sufficiently small positive \(\delta_F\). The zero-discrepancy case follows by exact recovery.

The de-shifted aggregate difference is \(\sum_j e^{iz e\cdot d_j}f_j(z)\), with disk norm at most \(e^{T_f\max_j|d_j|}\sum_j x_j\). It is an unnormalized-by-band weighted transform, so no individual mass floor or division occurs. Cauchy's first and second derivative bounds multiply this disk norm by \(1/T_f\) and \(2/T_f^2\); the respective jets are minus \(i\) times the projected raw first moment and minus the projected raw second moment. Two axes and the diagonal recover all entries (the diagonal-direction second moment minus half the axial sum is the cross entry). Centroid subtraction and the displayed shear map are Lipschitz on the bounded positive covariance bracket. Shear difference therefore has the same sufficient modulus. Constants are fixed by the aperture, spectral windows, support, band count and tensor floor. This is not a gap-uniform assertion.

## From a bounded spatial patch to the Fourier discrepancy

For clarity, the following is a separate comparison of **two admitted fields**. It does not apply analytic continuation to an arbitrary measured noise surface. Let \(f=Y_1-Y_2\), and let \(\delta_U=\|f\|_{\infty,U}\) for a fixed bounded nonempty open two-dimensional patch \(U\). A ball of fixed radius \(r_0>0\) about \(x_0\) lies in \(U\). Compact optical Fourier support and \(|\widehat Y_i|\le A\) give a bound \(\|\partial_e^N f\|_\infty\le C\kappa_B^N\) for every real unit direction and integer \(N\ge0\), using differentiation under Fourier inversion.

There is a uniform raw optical tail. One can see \(J_1(u)=O(u^{-1/2})\) for \(u\ge1\) directly: \(z(u)=\sqrt u\,J_1(u)\) obeys \(z''+(1-3/(4u^2))z=0\). Put \(b(u)=1-3/(4u^2)>0\); the energy \(E_z=(z')^2+bz^2\) satisfies \((E_z/b)'=-b'(z')^2/b^2\le0\), so \(|z|\) is bounded. The pupil formula then yields \(P_\kappa(y)=O(|y|^{-3})\) uniformly when \(\kappa\) stays in a fixed positive compact interval. Convolution with any of the admitted compact shifted sources, and integration over the fixed square, preserve an \(O(L^{-1})\) bound on the total mean outside \(|x-x_0|\le L\), for all sufficiently large \(L\). No finite optical second moment is assumed.

For any \(|x-x_0|\le L\), interpolate the real restriction of \(f\) on the line from \(x_0\) to \(x\), using \(N\ge2\) equispaced endpoint-spanning nodes on the fixed central interval \([-r_0/2,r_0/2]\) of that line. The Lagrange numerator bound \(L+r_0/2\), the factorial sum above, and the ordinary real remainder using \(\|\partial_e^N f\|_\infty/N!\) give
\[
 |f(x)|\le\delta_U[C_0(1+L)]^{N-1}
        +C_1\left(\frac{\mathrm e\kappa_B(L+r_0/2)}{N}\right)^{N}.
\]
Put \(b=\log(1/\delta_U)\). For small \(\delta_U>0\), choose \(N=\lfloor b/(4\log b)\rfloor\) and \(L=cN\) with a fixed sufficiently small \(c>0\). The first term is at most \(e^{-b/2}\) eventually; the second is at most \(C_1 2^{-N}\) eventually. Integrate over the ball of area \(\pi L^2\), then add the \(O(L^{-1})\) tail. It follows that
\[
 \frac{\|Y_1-Y_2\|_1}{A}\le C\frac{\log b}{b},
 \qquad b=\log(1/\delta_U).
\]
Hence \(C_\theta(\log b/b)^\theta\) is one sufficient shear modulus from bounded raw means for every fixed \(0<\theta<1\), with fixed guarded windows and the stated source/tensor bounds. This rate is inverse-logarithmic in patch error, not algebraic stability for arbitrary noisy spatial data. This is an older sufficient modulus; later fixed-known-gap work establishes a stronger algebraic comparison in its own declared class (SCIENCE_PATCH_POLYNOMIAL_LOCALIZATION_HOLDER_UPPER.md).

## Optical and observation limits

The phase must be registered **by cutoff**. Exact same-state point means can, under a separate contract, identify relative shifts band by band: peel the point record and read \(i\nabla\widehat\nu^{\rm pt}_j(0)/w^{\rm pt}_j\) at each active science cutoff with a positive point weight. This gives the mode shift plus one common point origin, removable by centering. A point's admitted spectral weights need not equal the science weights for this ideal *bandwise* calibration; coverage, exact separated means and shared optical state are indispensable. A broadband fitted central PSF or finite unqualified point exposures do not supply those phase records. If relative phase is free between worlds, two equal-weight bands translated oppositely before blur can be exactly compensated by opposite unknown optical shifts; the shifted band laws can coincide while their pre-optical aggregate covariances and corresponding shears differ. This is not an ambiguity after independent same-state phase is stipulated.

A repeated cutoff only gives the sum at that cutoff, unless another independent mark or provable common phase makes that sum sufficient for the target. The proof is for calibrated pure Airy transfer, fixed physical square response and raw incident normalization; extra blur, a field-dependent pupil, changed masks, detector mixing, or unknown relative gains require a separately qualified forward operator and window floors. No claim is made for a finite detector lattice, unknown or unguarded gap stability, continuum cutoffs, noisy point calibration, read savings, a specific instrument, or survey performance. No numerical run, data or experimental feasibility underlies these statements.

Recovery status: this newly written analytic account is based on earlier checked mathematical results; the exact reconstructed text has received independent mathematical review with the stated copy and scope repairs (see RECOVERED_ANALYTIC_THREE_DOCUMENT_REVIEW.md). This review is not human sign-off. It is not an original historical file nor a fresh numerical replay. Separate hash-identical nominal 9/225 source recovery is recorded elsewhere.
