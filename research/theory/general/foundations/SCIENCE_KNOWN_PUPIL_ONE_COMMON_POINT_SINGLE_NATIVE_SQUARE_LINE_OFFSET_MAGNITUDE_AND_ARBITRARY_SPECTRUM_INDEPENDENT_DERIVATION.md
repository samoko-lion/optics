# One actual axial square line scan identifies transverse offset magnitude and spectrum of one unknown common point

**Exact restricted-source result; exterior line removes the mirror ambiguity.** Under the fixed known normalized clear disk or uniform hard annulus, the same single real side-aligned registered square-pose line trace of two sources each concentrated at one common spatial point across arbitrary unknown true spectra forces equality of the along-line coordinate, the magnitude of perpendicular offset and the spectral probability measure. In particular if the known scan line lies outside the common spatial disk, the sign of the offset is known, so one exact continuous open segment suffices to identify the entire joint source within the single-common-point class. The proof retains the actual transverse square factor, uses weighted Abel/Volterra resolvent and physical near-zero odd-power spectral structure, then a meromorphic Laplace ratio contradiction. No spectral smoothness/BV, external stripe field, actual complex measurement, broad/multiple-point competitor, finite sample/noisy or count claim. No execution.

## 1. Held model and true equal trace reduction

Use known normalized unobscured clear disk or one fixed known uniform hard annulus 0<rho<1, calibrated reciprocal outer cutoff s∈[L,S]⊂(0,∞), true unit incident probability, zero chromatic shift, unit gain, known registered square W=[−w/2,w/2]² side length w>0, common spatial disk K_R (R>0 finite), square side-aligned horizontal real pose line p=(t,b_0) with b_0 fixed known. Source world M_i(ds,dx)=ν_i(ds)δ_{a_i}(dx), arbitrary positive probability spectral ν_i on compact bracket (including atoms), each fixed unknown spatial point a_i=(a_{i,1},a_{i,2})∈K_R common across all colors. One true ordinary HIT or MISS per incident, actual mean integral of normalized PSF square capture.

As proved and independently passed in [two-line theorem](SCIENCE_KNOWN_PUPIL_ONE_UNKNOWN_POINT_ARBITRARY_SPECTRUM_TWO_NATIVE_SQUARE_LINE_SCANS.md), exact equality of actual horizontal traces on a nonempty open real line interval extends to entire real line by analyticity from compact optical support. Each trace nonzero positive integrable (line integral≤w) and even about its point's along-line coordinate. Two symmetry centers would make the common nonzero L1 trace periodic, impossible. Thus a_{1,1}=a_{2,1}. Remove this common longitudinal translation. Put d_i=|b_0−a_{i,2}|≥0. We do not presume these perpendicular magnitudes equal. Let the actual radial OTF mixtures
    B_i(r)=∫ H_rho(s r)dν_i(s),   r≥0,
compactly supported r≤1/L, continuous and normalized B_i(0)=1. Define A(v)=∫_{−w/2}^{w/2}e^(−iv y)dy real even, A(0)=w; zeros discrete, no numerical division. Actual inverse compact Fourier integral on this line, as in prior audit, gives longitudinal transform factor A(u) times inner transverse transform ∫ A(v) exp(±i v d_i) B_i(√(u²+v²))dv. Equality of actual line functions implies equality of these compact continuous coefficients by ordinary Fourier uniqueness; cancel A(u) off its isolated zeros then by continuity at all u. Odd transverse parts integrate out. Therefore for all 0≤u≤1/L
    ∫_R W_{d1}(v) B_1(√(u²+v²))dv
      =∫_R W_{d2}(v) B_2(√(u²+v²))dv,
    W_d(v)=A(v)cos(dv).                                       (1)
No 1D stripe-integrated field measured; equation derived from actual line trace with its full transverse square factor. Both d signs are irrelevant in (1).

Let M0=L^−2, b_i(y)=B_i(√y) on 0≤y≤M0, g_i(t)=b_i(M0−t). Same change y=u²+v² on v≥0 and reversal t=M0−u² as in audited Abel proof yields
    (k_{d1}*g_1)(t)=(k_{d2}*g_2)(t),    0≤t≤M0,
    k_d(t)=t^−1/2 W_d(√t),     t>0,                             (2)
with convolutions in positive real coordinate. Actual b_i,g_i continuous, not assumed smooth in real y through moving spectral cutoffs. Need show this equality and their genuine physical DC structure force d1=d2.

## 2. Entire Abel resolvent and actual Gaussian Laplace ratio

Put l(t)=t^−1/2. The Abel-convolved kernel C_d=l*k_d has entire extension in t:
    C_d(t)=∫_0^1 [z(1−z)]^−1/2 W_d(√(t z)) dz,
    C_d(0)=π w .
W_d even entire, so its evaluation at √(t z) is entire in t (choose even power series). More explicitly let v=√t formally: since A even, W_d(v)=∫_{−w/2}^{w/2}cos(v(d−u))du. This gives the entire even-in-v bound |W_d(√t)|≤w exp((d+w/2)√|t|) for complex t. Therefore C_d holomorphic entire by integrable beta weight, same type of growth bound multiplied π. For q_d(t)=C_d'(t)/(π w), Cauchy estimate on unit complex disk about t gives a common growth ≤C exp(C√(|t|+1)), in particular exponential order. Apply l convolution in (2), associative by local absolute integrability of kernels and continuous g on compact interval; differentiate the resulting C¹ Volterra integrals:
    g_1+q_{d1}*g_1 = g_2+q_{d2}*g_2     on [0,M0].               (3)
No real spectral derivatives of b_i required.

Use Laplace transform in t≥0 of these auxiliary known kernels, writing λ for transform parameter, initially real λ>0. Put a_w=w/2. Then
    L k_d(λ)
      =2∫_0^∞ e^(−λ v²) A(v)cos(dv)dv
      =∫_R e^(−λ v²) A(v)e^(idv)dv
      =√(π/λ)∫_{d−a_w}^{d+a_w} e^(−x²/(4λ))dx.
First change t=v², evenness, then literal square factor A(v) and ordinary Gaussian Fourier integral, justified by bounded finite aperture and Gaussian Fubini. Since L l=√(π/λ) and C_d(0)=π w, ordinary convolution/derivative transform gives exactly
    1+L q_d(λ)=Q_d(1/(4λ)),
    Q_d(z)=(1/w)∫_{d−a_w}^{d+a_w} e^(−z x²) dx .                (4)
This Q_d entire in complex z, Q_d(0)=1, positive on all real z (including negative), not physical spectrum q. Distinguish from incident ν_i. None of these Laplace values are separately observed; they are analytic transforms of the known true line kernel.

For fixed d1,d2 define R(z)=Q_d1(z)/Q_d2(z)−1, holomorphic near z=0 as denominator 1 at0. Write its convergent Taylor series R(z)=Σ_{n≥1}r_n z^n with |r_n|≤C B^n for fixed finite constants by any smaller disk and Cauchy. Define
    h(t)=Σ_{n≥1} r_n 4^−n t^(n−1)/(n−1)! .                    (5)
This is entire in t, not merely a local series: its absolute values on complex t are bounded by C′ exp((B/4)|t|). Derivatives likewise exponential type, and series normal convergence on every complex compact follows from factorial. For real λ sufficiently large, termwise absolutely convergent Laplace integration gives
    H(λ):=L h(λ) = R(1/(4λ))
      = Q_d1(1/(4λ))/Q_d2(1/(4λ))−1 .                         (6)
Thus H also has meromorphic continuation to C\{0} by the right side (ratio of entire functions in 1/λ; denominator not identically zero). This continuation is a property of the explicit auxiliary resolvent, not a continuation of a measured pose trace.

From (4),(6), for large real λ the transforms of h+q_{d2}*h and q_{d1}−q_{d2} agree. Both continuous exponential-order functions on positive t, so Laplace uniqueness gives
    h+q_{d2}*h = q_{d1}−q_{d2}      for all t≥0 .               (7)
For clarity uniqueness here follows from identity of Laplace integrals on a real half-line, holomorphy on a common right half-plane of absolute convergence, then ordinary Fourier uniqueness of the exponentially damped difference on real t≥0. Products/associativity of transforms valid there by exponential bounds. On the finite actual interval [0,M0], (7) implies (I+q_d2*) applied to g_1+h*g_1 equals (I+q_d1*)g_1. By (3) it also equals (I+q_d2*)g_2. Homogeneous second-kind equation f+q_d2*f=0 for continuous f on finite interval has only zero by bounded-kernel Gronwall. Hence
    g_2=g_1+h*g_1,    0≤t≤M0 .
Reverse to original y:
    b_2(y)−b_1(y)=∫_y^{M0} h(u−y)b_1(u)du,   0≤y≤M0.           (8)
Exact relation, no assumption of spectral positivity beyond the original known normalized sources and no free assignment of b. The construction uses one h for all y, determined by proposed transverse magnitudes.

## 3. Actual near-DC parity forces a global entire identity for h

The true normalized radial mixtures have a special near-zero structure: for sufficiently small positive y,
    b_i(y)=1+√y f_i(y),                                      (9)
where f_i holomorphic through y=0. For clear disk the native active P(z)=1+Σ a_n z^(2n+1), all odd powers; for fixed hard annulus sufficiently small |z| has both physical clears active and mixed exactly saturated, yielding normalized constant1 and only odd powers. Compact s≤S gives a common small radius of convergence after integrating probability ν_i, even with arbitrary atoms. This uses true unit incident spectral mass 1 and known normalized gain. No native partial cross germ substituted, and no regularity of b_i away from DC.

For small positive y, rewrite (8) using (9):
    b_2(y)−b_1(y)=J(y)−∫_0^y h(u−y)√u f_1(u)du,
    J(y)=∫_0^{M0}h(u−y)b_1(u)du−∫_{−y}^0 h(v)dv .            (10)
The first term in J entire on complex y by entire h, compact real u, continuous bounded b_1 and domination on complex compact sets. Second entire by entire primitive of h. The last integral in (10) equals
    y^(3/2) ∫_0^1 h(y(v−1))√v f_1(yv) dv,
whose bracket is holomorphic near y=0 with uniform compact bound after integration. Left side of (10) is √y times holomorphic f_2−f_1, since both constant terms exactly 1. Thus J(y)=√y F_0(y) for some holomorphic F_0 near0, on small positive y. Substitute y=z² for small positive real z: J(z²) is even analytic in z, zF_0(z²) odd analytic. Equality on positive interval forces equality of their analytic germs and hence both identically zero (also evaluate negative z and subtract). Therefore J vanishes near0; since J entire it vanishes everywhere.

Replace y by −z to obtain
    ∫_0^{M0} h(z+u)b_1(u)du = ∫_z^0 h(v)dv                  (11)
for all complex z, and differentiate under compact integral:
    h(z)+∫_0^{M0} h'(z+u)b_1(u)du=0 .                         (12)
The decomposition used no BV, derivatives, continuation of actual moving b_1(u), or unknown spectral moments beyond normalized physical odd central structure. Only the auxiliary kernel h and compact translated integral J are continued as entire functions.

## 4. Contradiction at λ=0 unless the transverse magnitudes agree

Take Laplace in real z≥0 of (12), initially large real λ by the global exponential-type bounds of h,h′. Compact u integration Fubini valid. For each u,
    ∫_0^∞ e^(−λ z)h′(z+u)dz
      =λ e^(λ u) H(λ) − h(u) − λ e^(λ u)∫_0^u e^(−λ t)h(t)dt
by integration by parts (boundary at ∞ vanishes for λ sufficiently large), then changing variable. Consequently
    D_1(λ) H(λ)=E_1(λ),                                      (13)
    D_1(λ)=1+λ∫_0^{M0} e^(λ u)b_1(u)du,
    E_1(λ)=∫_0^{M0} b_1(u)[h(u)+λ e^(λ u)∫_0^u e^(−λ t)h(t)dt]du .
Both D_1 and E_1 entire functions of λ by finite compact u,t domains and holomorphy of exponential (no Laplace convergence outside original real right domain required). In particular D_1(0)=1, so quotient E_1/D_1 is holomorphic in some full neighborhood of λ=0 and bounded near0. By (6),(13) the meromorphic functions
    Q_d1(1/(4λ))/Q_d2(1/(4λ))−1     and     E_1(λ)/D_1(λ)
agree on an open real interval of sufficiently large positive λ where analytic. Identity of meromorphic functions on the connected punctured plane C\{0} forces agreement throughout wherever defined. Thus the former ratio minus1 must admit a bounded holomorphic continuation near0, not merely a bounded right-real limit. No assumption of zero-free Q globally; meromorphic identity accommodates possible poles away from zero.

If d1≠d2, exchange world labels if needed so d1>d2≥0. For negative real λ→0−, z=1/(4λ)=−T with T→+∞. Q_d(−T) is strictly positive for every real finite T, so no pole on this comparison ray. Its integration interval [d−a_w,d+a_w] has max x²=(d+a_w)² for d≥0. Choose fixed 0<epsilon<min(w,d1−d2) so d1+a_w−epsilon>d2+a_w≥0. Then
    Q_d1(−T) ≥ (epsilon/w) exp(T(d1+a_w−epsilon)²),
    Q_d2(−T) ≤ exp(T(d2+a_w)²).
The first bound integrates the right endpoint epsilon-subinterval inside its actual square-width interval; second uses its global max squared. Hence their ratio diverges to infinity exponentially along λ→0−, contradicting bounded holomorphic E_1/D_1 near0. Therefore d1=d2. This negative-real asymptotic is justified solely by equality of meromorphic expressions from the actual positive-real Laplace transform and proved entire identity (11); it is not an actual measured negative-Laplace quantity.

## 5. Full exact consequences within common-point class

With d1=d2, prior actual weighted Abel injectivity at fixed d applies to (1) (or (3) homogeneous equation): b_1=b_2 on [0,M0]. Actual near-DC nonzero odd normalized clear/hard-annular coefficients then imply ∫s^(2n+1)d(ν_1−ν_2)=0 all n≥0, and positive compact s bracket makes s×polynomials(s²) dense continuous tests, so spectral probabilities equal including arbitrary atoms. Alternatively same actual radial OTF mixture equality gives all spectral moments as in prior full genuine source theorem.

Together with the longitudinal center, a single actual side-aligned complete trace determines along-line coordinate, |b_0−a_2| and spectrum within common single-spatial-point class. The only possible different point has a_2 reflected across line, and same spectrum; this reflection indeed leaves the actual line trace unchanged because K even in transverse coordinate. If scan line lies outside known spatial disk (|b_0|>R for the coordinate disk centered at origin), all admissible a_2 on same side of line, known offset sign, thus full joint measure unique from one exact open real line segment. Point on line has zero magnitude so no mirror either; if exactly one reflected point admissible under other known support constraints, same uniqueness. General inside line may permit both mirror points, no contrary claim.

Fixed known clear or hard-annular normalized unit operator, no chromatic displacement, known side alignment and aperture width, unknown true spectral probability only; both worlds common single point across all colors. No inference for multiple atoms, diffuse broad comparisons, arbitrary oblique square line, unknown gain or spectral calibration, finite sampled means, finite photon/estimator/stability or hardware. Independent hostile math and physical-scope review requested; no execution.
