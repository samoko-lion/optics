**New recovery-stage exact analytic author proof, independent static mathematical PASS.** Fixed known real A=D1−bDρ, contrast b∈(0,1], core amplitude1−b, true normalized pupil autocorrelation. Strict disjoint ρU<L cubic exact, known b²ρ² inner coefficient, same untagged true square law. No b→0 uniform, no generic apodization, rate/gain hardware.

# Exact separated cubic-target recovery for a known partially transmitting circular core

**Author analytic extension, pending independent audit.** This proves only the strict-separated sufficient direction for one known achromatic two-zone scalar pupil. No touching/overlap converse, stability as central attenuation vanishes, finite-count claim, apparatus, calibrated instrument, optical computation or practical exposure estimate.

## 1. Actual optical model and source law

In dimensionless outer-pupil-radius coordinates let \(D_r(u)=\mathbf1_{\{|u|\le r\}}\) and take real flat-phase amplitude
\[
 A_b(u)=D_1(u)-bD_\rho(u),\qquad 0<\rho<1,\quad 0<b\le1,
\]
with fixed known \(\rho,b\) at every admitted wavelength. The central amplitude transmission is \(1-b\) relative to the outer zone, and central intensity transmission is \((1-b)^2\). The interval endpoint \(b=1\) is the opaque-core annulus. No decentering, spiders, chromatic variation of pupil weights or radius ratio, unqualified phase or extra blur is included.

Use the Fourier convention \(e^{-ik\cdot x}\) in calibrated image-plane coordinates. The physical outer angular spatial cutoff of radius \(R\) and focal scale \(f\) at wavelength \(\lambda_{\rm opt}\) is \(\kappa=4\pi R/(\lambda_{\rm opt}f)\) in the adopted scalar paraxial model. The known reciprocal cutoff \(s=1/\kappa\) belongs to the compact positive interval \([L,U]\); set \(y=s|k|\). The normalized OTF follows from pupil autocorrelation. In outer-radius units its relative pupil displacement is \(2y\). Let \(C_\rho(y)=|D_1\cap(D_\rho+2y e_x)|/\pi\) denote the unequal-disk overlap, where disk notation in the intersection refers to their supports, and \(H(y)=|D_1\cap(D_1+2y e_x)|/\pi\) be the physical normalized clear-disk OTF (zero for \(y\ge1\)). The exact autocorrelation identity is the annular transfer construction of O'Neill [JOSA 46, 285–288 (1956)](https://doi.org/10.1364/JOSA.46.000285), with its [publisher erratum](https://doi.org/10.1364/JOSA.46.1096_1); the coefficient expansion below directly follows from the pupil product and is not obtained from an approximate plot.

By multiplying the amplitude copies and integrating, the diagonal inner overlap is \(\rho^2 H(y/\rho)\), and the two off-diagonal overlaps are equal. Thus the actual normalized OTF is
\[
 Z_b=1-(2b-b^2)\rho^2,\qquad
 H_{b,\rho}(y)
 =\frac{H(y)+b^2\rho^2H(y/\rho)-2bC_\rho(y)}{Z_b}.
\]
Indeed the pupil energy is \(\pi Z_b\), \(Z_b\ge1-\rho^2>0\), and \(H_{b,\rho}(0)=1\). This normalization is by actual transmitted pupil power. If true opportunities are instead counted at a unit-uniform pre-stop plane on the entire outer disk, the factor \(Z_b\) must enter the known gain \(\eta\) at that plane; it is not free throughput. The normalized diffraction probability law is nonnegative and of unit mass. The known pupil/ratio/cutoff mapping and throughput are the same in the two compared worlds. No unknown pupil is inferred from a broadband point image.

Let \(\nu\) be the fixed known true spectral probability measure, \(\eta(s)\in(0,1]\) the known gain, and \(d\mu(s)=\eta(s)d\nu(s)\) the known admitted optical weight. Conditional source probability measures \(\mu_s^{\rm src}\) lie in a common compact spatial support and vary measurably with s; no independent within-band radial shape or smooth spectral morphology is required. The registered zero-phase observation is the raw probability of capture in one fixed physical square translated to the known pose, with complementary MISS. A nonempty open two-dimensional patch of exact mean values is stipulated. The square side and orientation, incidence plane, absolute unit flux conditional on s and known optical state remain fixed. No postselected capture normalization or additional color labels are supplied.

For each unit direction \(e\), put \(\Phi_s(t)=\int e^{-it e\cdot x}d\mu_s^{\rm src}(x)\), and \(G_j(t)=\int s^j\Phi_s(t)d\mu(s)\). These scalar functions are entire, with uniform compact complex bounds by compact source support. Write \(F(te)=\int H_{b,\rho}(s|t|)\Phi_s(t)d\mu(s)\) for the pre-square optical Fourier mean.

Because the physical OTF vanishes for \(y\ge1\), the actual raw square mean is bandlimited and real-analytic in the pose. Exact equality of actual means on the nonempty open patch extends to the whole plane. Its Fourier transform equals the known square factor times \(F\); the square factor is nonzero on a dense complement of its zero lines, and continuity gives the remaining values of \(F\). This is exact identifiability, not stable noisy continuation.

## 2. Exact signed known germs and synthetic summed-clear field

Define the clear analytic branch
\[
 h(z)=1-\frac4\pi\int_0^z\sqrt{1-u^2}\,du
\]
on the plane slit from \(1\) and \(-1\) outwards along the real axis, with square root positive at zero. It has \(h(-z)=2-h(z)\), and its restriction to nonnegative real \(z<1\) equals \(H(z)\).

The unequal disks are nested for \(0\le y\le(1-\rho)/2\), so \(C_\rho(y)=\rho^2\) there. Consequently on a common nonempty central disk \(|t|<\min\{1,\rho,(1-\rho)/2\}/U\) the physical positive and negative signed intervals supply the two holomorphic scaled germs
\[
 \widetilde F^\pm(t)=\int
  \big[h(\pm ts)+b^2\rho^2 h(\pm ts/\rho)-2b\rho^2\big]\Phi_s(t)d\mu(s).
\]
The scaling is \(\widetilde F^\pm=Z_b F^\pm\); the same signed coordinate t and entire source factor occur in both germs. They are determined by exact real positive or negative data followed by unique analytic continuation, not by reflecting the source in one of the two physical worlds.

Their sum gives
\[
 G_0(t)=\frac{\widetilde F^+(t)+\widetilde F^-(t)}{2 Z_b},
\]
since \(1+b^2\rho^2-2b\rho^2=Z_b\). In particular \(G_0\) is recovered as an entire function. Adding the known constant-cross contribution to each scaled signed germ gives
\[
 \mathcal U^\pm(t)=\widetilde F^\pm(t)+2b\rho^2 G_0(t)
   =\int[h(\pm ts)+b^2\rho^2h(\pm ts/\rho)]\Phi_s(t)d\mu(s).
\]
The constant-cross subtraction is possible because b and the radius ratio are fixed known constants, not general color-dependent weights.

For \(a\ge0\), the analytic two-lip identity is
\[
 \tfrac12[h(a+i0)+h(a-i0)]=H(a).
\]
For \(a<1\) both values are the physical active clear function; at 1 both vanish. For \(a>1\), the derivative of the analytic primitive has opposite purely imaginary boundary values on the two lips, and the common primitive value at 1 is zero. Hence their upper/lower integrals are opposite purely imaginary, giving physical zero after averaging. On bounded regions each primitive has bounded boundary limits, including at the edge, as follows directly from the bounded square-root derivative and integration along a straight segment in the slit-side region.

The known positive signed germ \(\mathcal U^+\) therefore uniquely continues into the upper and lower half-planes on the indicated positive slit side. The compact spectral bracket and uniformly bounded entire source transforms justify holomorphic integration on compact subsets and dominated convergence at any bounded real frequency. For every positive real t, its two-lip arithmetic mean is exactly the synthesized *physical summed diagonal clear field*
\[
 \tfrac12[\mathcal U^+(t+i0)+\mathcal U^+(t-i0)]
  =\int[H(ts)+b^2\rho^2 H(ts/\rho)]\Phi_s(t)d\mu(s).
\]
Both terms are multiplied by the identical complex \(\Phi_s(t)\) on the two lips. The operation is not taking a single real part, nor conjugating one source transform. Reflection of the directional coordinate and the entire transform consistently yields the negative signed counterpart. This synthesized quantity is computed as an exact mathematical consequence of the sole physical two-zone pupil law; it is not a separately acquired image or extra color channel.

## 3. Strict separation recovers each clear branch

Assume the strict geometric condition
\[
 \rho U<L.
\]
The positive real collar \(I=(\rho/L,1/U)\) is then nonempty. On I the inner physical clear term is inactive at every admitted color, because \(ts/\rho>1\), and the outer term is active at every admitted color, because \(ts<1\). The synthesized field is therefore the outer branch \(\int h(ts)\Phi_s(t)d\mu(s)\) on I. On \(-I\) the reflected signed-coordinate identity gives \(\int h(-ts)\Phi_s(t)d\mu(s)\). These two respective holomorphic functions determine their germs at zero uniquely in \(|t|<1/U\); denote them \(Y_o^+(t)\) and \(Y_o^-(t)\). In the common central disk recover
\[
 Y_i^\pm(t)=\frac{\mathcal U^\pm(t)-Y_o^\pm(t)}{b^2\rho^2}
  =\int h(\pm ts/\rho)\Phi_s(t)d\mu(s).
\]
The denominator is strictly positive by the fixed \(b,\rho>0\). This step explicitly uses the correct **amplitude-square** inner coefficient, not \(b\rho^2\). The collar is in the derived summed diagonal field; no exposed outer-only collar of the actual full two-zone pupil, or independent pupil state, is required.

## 4. Cubic signed cancellation and normalized selected covariance

The odd clear series is explicit at the origin:
\[
 h(z)=1+c_1z+c_3z^3+c_5z^5+O(z^7),\quad
 c_1=-4/\pi,\quad c_3=2/(3\pi),\quad c_5=1/(10\pi).
\]
Set \(J_o=(Y_o^+-Y_o^-)/2\) and \(J_i=(Y_i^+-Y_i^-)/2\). Both have the same signed t in the entire source factors. Uniform analytic expansions on a small disk, with the known finite bracket and compact support, give
\[
 J_i(t)-\rho^{-1}J_o(t)
 =C_3 t^3G_3(t)+C_5 t^5G_5(t)+O(t^7),
\]
\[
 C_3=\frac{2}{3\pi}(\rho^{-3}-\rho^{-1})\ne0,\qquad
 C_5=\frac{1}{10\pi}(\rho^{-5}-\rho^{-1}).
\]
The \(t^1G_1(t)\) term cancels exactly; no unknown color-centroid term survives it. Analytic division by \(C_3t^3\) yields
\(G_3(t)+(C_5/C_3)t^2G_5(t)+O(t^4)\).
The optical mass correction \((C_5/C_3)t^2G_5(0)\) is known, because every source conditional has unit mass and the spectral gain law is known. After subtracting it, the Taylor jet through degree two of \(G_3\) is identified. In the same way \(J_o/(c_1t)=G_1+(c_3/c_1)t^2G_3+O(t^4)\) determines the \(G_1\) jet after subtracting the known quadratic mass term. \(G_0\) was already identified. No logarithmic or additional polynomial spectral rows are inferred.

Under Fourier sign \(e^{-it e\cdot x}\), \(G_3'(0)=-i\int s^3\int (e\cdot x)d\mu_s^{\rm src}(x)d\mu(s)\), and \(G_3''(0)=-\int s^3\int(e\cdot x)^2d\mu_s^{\rm src}(x)d\mu(s)\). The axis directions and a diagonal determine the vector and full symmetric tensor. The mass \(Z_3=\int s^3d\mu(s)>0\) is known, so the normalized selected true target weight relative to the original incidence measure is \(\tau(s)=\eta(s)s^3/Z_3\). Divide the raw rows by \(Z_3\) and subtract the one selected mean outer product. This identifies the selected central covariance, and its normalized positive anisotropy. For the physical shear interpretation additionally require the stipulated positive selected intrinsic aggregate-isotropic tensor and determinant-one shear model; the conditionals need not individually be isotropic. More generally the recovered \(1,s,s^3\) jets allow known nonnegative normalized target weighting with \(\tau/\eta\) in their linear span under the same zero-phase admission.

For the frozen normalized benchmark, let s be uniform on [1,3], \(\eta=1\) at the admitted plane, zero displacement and \(\tau=s^3/10\) (known normalization). A known \(\rho=1/4\) with any fixed \(0<b\le1\) satisfies separation; the collar is \((1/4,1/3)\) **in the synthesized field**. The same source class and true normalized square HIT/MISS observation identify its selected cubic covariance exactly. If the physical incident plane is instead upstream of the amplitude stop, use the corresponding known gain and renormalized selected weighting, rather than silently interpreting the normalized kernel as unit throughput.

## Scope boundary

This is a fixed known two-zone **separated sufficient** result. At \(b=1\) it agrees with the established hard-annular recovery. At \(b=0\) the inner contribution is identically absent and the essential division by \(b^2\rho^2\) is impossible: no limit or uniform conditioning statement follows. For fixed \(b>0\), as the collar closes at \(\rho U=L\), the displayed interval vanishes; this proof establishes no necessity, positive touching/overlap alias or general full threshold for partially transmitting cores. A different pupil state in another world is not part of this theorem. Chromatic b or radius ratio, phase and throughput uncertainty, arbitrary radial apodization or actual optical hardware require separate operator admission and proof. No finite-noise, actual-count or practical performance conclusion is claimed here.
