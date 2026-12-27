# Two actual perpendicular native-square pose line scans identify a single unknown common spatial point and arbitrary spectrum

**Exact restricted-source theorem, independently reviewed by two mathematical auditors; no finite measurement/count or optical execution.** For the fixed known normalized unobscured clear disk or one fixed known normalized hard annulus, a source supported at a single unknown spatial point common to all colors, with completely arbitrary unknown positive true spectral probability measure in the known positive compact reciprocal-cutoff bracket, is exactly identified by two native-square real pose line scans parallel to the known square's two perpendicular sides. Each scan can be the exact continuous mean over any nonempty open segment of its line. This is not an observed stripe-integrated or projected field; the proof keeps the actual transverse square factor in the line-trace Fourier relation. No result for general finite M>1 spatial support or broad diffuse morphology, no finite dose/stability/device claim.

## 1. Actual known model

Use the fixed calibrated normalized clear OTF P_clip(y) or hard annulus H_rho(y)=[P_clip(y)+rho²P_clip(y/rho)−2C(y)]/(1−rho²), with actual saturated/partial/extinct mixed overlap; real y=s|k| and physical outer cutoff y=1. Positive calibrated reciprocal cutoff s∈[L,S], 0<L<S<infinity, unit admitted gain, zero chromatic shift, fixed registered square W of known side length w>0. Choose coordinates aligned with square sides and its pose center; W=[−w/2,w/2]^2 in local coordinates. True incident unknown probability joint law has form M(ds,dx)=ν(ds)delta_a(dx) with one fixed unknown spatial point a=(a1,a2) in compact K_R and arbitrary positive spectral probability ν on [L,S], including atoms. Here “single spatial point” means shared across all true incident colors, not moving with wavelength. No known q or spectral regularity.

Let pi_s be the real normalized radial incoherent PSF, known Fourier transform H_rho(s|k|) (rho=0 denotes literal clear model). Actual point-to-square capture

    K_s(z)=int_W pi_s(z+u) du,

actual HIT at real registered pose p is Y_M(p)=int K_s(p−a)dν(s), true pooled MISS 1−Y_M(p). Every true incident gives one ordinary category. The two scan lines can be (t,b_0) and (a_0,t), with arbitrary known fixed perpendicular coordinates a_0,b_0; choose exact nonempty open real t intervals on each. Complete exact means over those intervals only, not finite sampled poses. Known compact optical bandwidth |k|≤1/L makes actual 2D pose field real analytic, so each restricted line function real analytic on the connected real t line. Equal means on each given open segment therefore give equal complete functions on that real line by one-variable identity. No assertion that one/two lines alone determine an arbitrary general 2D analytic function.

## 2. Two symmetry centers identify the unknown true point

Radial pi_s and reflection-symmetric square W imply K_s(z1,z2) is even separately in z1 and z2. Thus horizontal scan t↦Y_M(t,b_0) is even about t=a1; vertical scan t↦Y_M(a_0,t) is even about t=a2, independently of unknown ν and transverse offset.

Each scan trace is a nonzero integrable real nonnegative function. In fact the normalized nonnegative bandlimited pi_s is real analytic and not identically zero, so its integral over any translated positive-area square is strictly positive (otherwise by nonnegativity/continuity it'd vanish on an open square, contradict normalized mass). Horizontal trace line integral by nonnegative Fubini is

    int_R Y_M(t,b_0) dt
      = w int_{[L,S]} int_{−w/2}^{w/2} int_R
             pi_s(v,b_0−a2+u2) dv du2 dν(s)
      ≤ w,

since spatial PSF has unit total mass. Same for vertical. This integrates the observed mathematical 1D trace, not an extra transverse-aperture projection measurement.

A nonzero nonnegative integrable function on R cannot be even about two distinct centers c1,c2, since composing the reflections gives a nonzero period 2(c1−c2) and any positive mass in one period repeats infinitely. Suppose two candidate worlds M+,M− in the common-point class have equal horizontal and vertical actual scan traces. The above property forces a1+=a1− and a2+=a2−. Thus true spatial locations equal. This argument uses no out-of-line field measurements or known spectrum.

It also explains a genuine single-scan symmetry obstruction for unknown position: for an axial line through an interior region of K_R admitting mirror points on opposite transverse sides, reflection a2→2b_0−a2 leaves the entire horizontal scan equal for the same arbitrary spectrum, despite different physical points. Thus do not assert single line identifies the full unknown location. No general obstruction claimed for line positions or restricted source supports not admitting that reflection.

## 3. Actual line-trace Fourier relation for spectra at the now common point

Compare two spectral probabilities ν± at the same fixed point a. Let μ=ν+−ν− finite signed measure on positive compact [L,S], and put

    B(r)=int H_rho(s r) dμ(s),     r≥0,
    Kmax=1/L.

B is real continuous, zero for r≥Kmax by the true normalized compact outer support. The known centered square 2D Fourier factor in angular-wavevector convention exp(−ik·x) is A(u)A(v), where

    A(u)=int_{−w/2}^{w/2} exp(−iu z) dz,

real even entire, A(0)=w, zeros at the nonzero integer multiples of 2pi/w, discrete. For horizontal actual scan p=(t,b_0), let d=b_0−a2 known after location identification (initially unknown but now same in two worlds). The difference F(t) of true HIT probabilities is exactly the restriction of the actual inverse compact-frequency integral:

    F(t)=(2pi)^-2 int_R exp(iu(t−a1)) A(u)
                       [int_R A(v) exp(iv d) B(sqrt(u²+v²)) dv] du.

This follows from the real normalized monochromatic PSF OTF, known finite square, fixed point phase, Fubini and compact support regardless of arbitrary spectral atoms. Unlike a stripe integral, a **line trace** retains every transverse v inside the inner integral, including real square factor and transverse phase. The upper formula is not an observed Fourier sample; it is the mathematical representation of the actual line function.

Since all F(t)=0, Fourier uniqueness on R of the bounded compact integrable bracketed transform gives

    A(u) T(u)=0,  T(u)=int_R A(v) exp(ivd)B(sqrt(u²+v²))dv.

The inner T and product are continuous (compact support and continuous B; extend B by zero). Therefore equality holds everywhere and isolated square zeros are removable by continuity, not numerical division through small factors. Thus T(u)=0 for all u. Symmetry in v replaces exp(ivd) by cos(vd); set W_d(v)=A(v)cos(vd), an even entire function with W_d(0)=w>0. For 0≤u≤Kmax,

    0=T(u)=2 int_0^{sqrt(Kmax²−u²)}
                        W_d(v) B(sqrt(u²+v²)) dv.

## 4. Weighted Abel/Volterra injectivity with the literal transverse square weight

Let M0=Kmax², x=u², y=u²+v², b(y)=B(sqrt(y)). The preceding exact equation becomes

    0=int_x^{M0} b(y) W_d(sqrt(y−x)) (y−x)^−1/2 dy,
                      0≤x≤M0.

Reverse support coordinate: t=M0−x, g(z)=b(M0−z). Then the homogeneous Volterra convolution identity is

    0=(k*g)(t)=int_0^t k(t−z)g(z) dz,
    k(v)=v^-1/2 W_d(sqrt(v)),         0<t≤M0.

Do not replace W_d with w except in the leading local singular coefficient. Since W_d is even entire, W_d(sqrt(v))=w+v R_d(v) for a real analytic R_d on [0,M0]. Therefore k(v)=w v^-1/2+v^1/2 R_d(v). Convolve with the locally integrable Abel kernel l(v)=v^-1/2 on the positive interval. All convolutions locally absolutely integrable (g bounded continuous, both near-zero singularities integrable), so associativity yields (l*k)*g=0. Direct beta integral gives

    (l*k)(t)=w pi + r(t),
    r(t)=int_0^t(t−v)^−1/2 v^1/2 R_d(v) dv
        =t int_0^1 (1−z)^−1/2 z^1/2 R_d(tz) dz.

Thus r extends C¹ over [0,M0], r(0)=0 and sup |r'| finite by compact analytic R_d. The equation

    0=int_0^t [w pi+r(t−z)]g(z) dz

can be differentiated for continuous g, giving

    w pi g(t)+int_0^t r'(t−z)g(z) dz=0.

Since w>0, |g(t)|≤C int_0^t |g(z)|dz with finite C=sup |r'|/(w pi). Elementary Gronwall (or differentiating integral of |g| with zero initial value) forces g=0 on the whole interval, endpoints by continuity. Hence B(r)=0 for every real r≥0. This uses actual nonzero transverse zero-frequency square weight and phase cos(0)=1; no omitted square weight, no stripe integration, no spectral smoothness or numerical inverse.

## 5. Spectrum follows by direct known small-frequency coefficients

For the literal clear disk, native active analytic P(z)=1−(4/pi) int_0^z sqrt(1−v²)dv has only constant and odd powers, P(z)=1+sum_(n≥0) a_n z^(2n+1), with every a_n nonzero from binomial coefficients of sqrt(1−v²). For fixed hard annulus 0<rho<1, the true central domain 0<r<min(rho,ell)/S has both clears active and mixed saturated rho². Thus its central H_rho(sr) equals 1 plus odd coefficients a_n (1+rho^(1−2n))/(1−rho²) times (sr)^(2n+1), all nonzero. Clear handled directly with a_n, no limit. The actual signed mixture B(r)=0 on a nonempty small positive interval implies, by uniform compact spectral integration and analytic coefficient uniqueness,

    int s^(2n+1) dμ(s)=0 for all n≥0.

Odd powers are dense in continuous spectral tests on [L,S] strictly positive: for any continuous f(s), f(s)/s is continuous and s→s² a homeomorphism onto compact positive interval, approximate it uniformly by polynomials in s², then multiply by s. Hence μ=0 by finite signed measure uniqueness. This proves the arbitrary true incident spectral probabilities equal, including atoms. Equivalently the recovered radial B=0 gives whole actual 2D law equality at the common point, and the independently accepted unknown-spectrum singular-world theorem gives the same conclusion.

## 6. Precise result boundary

Two fixed perpendicular actual axial square-pose line scans (exact continuous means on any nonempty open segment of each) identify full unknown single-common-point joint probability at the fixed known pupil. With point known independently only one axial scan needed. For unknown point the theorem is within the single-common-point source class in both worlds; it does not establish equality against arbitrary broad competitors from these two lines, since the symmetry-center argument and weighted Abel reduction used a shared point, nor identify a general sum of M>1 unknown point-spectral laws whose line phases differ. Known nonunit Borel survival not analyzed here. No claim for arbitrary line orientations/quasi-static registration, finite sampled points, necessary line number across other source priors, noise conditioning/dose, practical reconstruction/optical hardware. No new measurement or execution. Independent mathematical and hostile reviews PASS and are included alongside this theorem.
