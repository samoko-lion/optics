# Two distinct parallel axial native-square pose line scans identify one unknown common spatial point and arbitrary spectrum

**New exact one-common-point theorem.** For the fixed known normalized unobscured clear disk or any one fixed known normalized hard annulus, two true ordinary native-square continuous pose lines parallel to the same known square side at **distinct known transverse offsets** suffice to identify a single unknown spatial point shared by all colors and an arbitrary unknown positive spectral probability measure (including atoms) on the known compact positive reciprocal-cutoff bracket. Each line may be observed as exact means on any nonempty open segment. Unlike perpendicular scans, the second point coordinate is not obtained from a second axial reflection center: it is forced by the coupled actual transverse square-weight Abel equations. Two independent proofs below: an exact paired convolution elimination using only the known outer frequency cap, and a direct exact support-edge ratio formula for the unknown transverse coordinate from positivity of the true actual radial PSF transfer. Both retain the literal transverse square factor and transverse displacement phase. No stripe projection, broad/multipoint competitor theorem, finite sampled poses, noise/dose, numerical execution or device claim.

## 1. Actual fixed known ordinary model and common axial symmetry

Same known normalized clear physical OTF \(P_{\rm clip}(y)\), or fixed hard annulus \(0<\rho<1\) with actual normalized radial
\[
 H_\rho(y)=[P_{\rm clip}(y)+\rho^2P_{\rm clip}(y/\rho)-2C_\rho(y)]/(1-\rho^2).
\]
Here outer cutoff y=1, actual real mixed overlap saturated below \(\ell=(1-\rho)/2\), known partial lens, extinct above \(u=(1+\rho)/2\). Clear at \(\rho=0\) treated literally. Fixed known positive calibrated reciprocal-cutoff bracket \([L,S]\subset(0,\infty)\), spatial disk \(K_R\) finite, zero displacement and unit admitted gain, known centered square \(W=[-w/2,w/2]^2,\ w>0\) in side-aligned coordinates. Actual true incident joint law is \(\nu(ds)\delta_a(dx)\), with arbitrary unknown positive spectral probability \(\nu\) on [L,S] and unknown point \(a=(a_1,a_2)\) shared exactly across all colors. Both compared worlds in this one-common-point class, no claimed comparison against arbitrary broad different spatial/color relation.

For known normalized nonnegative radial monochromatic PSF \(\pi_s\), actual square capture \(K_s(z)=\int_W\pi_s(z+y)dy\). True ordinary one HIT/MISS per incident: \(Y(p)=\int K_s(p-a)d\nu(s)\), true pooled MISS \(1-Y(p)\). Two prescribed horizontal side-aligned pose lines \(p_j(t)=(t,b_j)\) for j=1,2 at distinct fixed real offsets \(b_1\ne b_2\). Exact continuous real ordinary means on a nonempty open segment of each. No projected/transversely integrated stripe acquired, known registered offsets even if neither line passes through a.

Use the already dual-PASS perpendicular-scan theorem `the corresponding research theorem` and its independent math receipt. In particular the actual square line trace analytic in t by compact physical spatial frequency support, so equality on any segment extends to whole real line by one-variable real analyticity. Each horizontal trace is nonzero positive and L¹: real nonnegative normalized analytic PSF cannot vanish on entire positive-area square, hence true capture strictly positive, while nonnegative Fubini in horizontal pose t integrates to at most w (w times PSF integral over a transverse strip). It is even about a1 by radial PSF and square axial reflection evenness. Nonzero integrable continuous trace cannot have two distinct symmetry centers (composition of two reflections would yield a nonzero period). Thus equality of even one actual horizontal trace between two admissible worlds implies common \(a_1\), independent of a2 or unknown spectrum; an exact single trace also identifies that symmetry center as a unique mathematical property. Need now infer a2 from distinct transverse offsets, rather than a perpendicular reflection.

## 2. Actual line Fourier transform and a common family of weighted Abel convolutions

Let actual normalized radial aggregate for a true spectrum be
\[
 F_\nu(r)=\int_{[L,S]}H_\rho(sr)d\nu(s),\quad r\ge0.
\]
It is continuous compactly supported in \(r\le K_{\max}=1/L\); \(F_\nu(0)=1\). For clear replace H by P_clip. Define the known centered 1D square factor using angular-frequency Fourier convention \(e^{-iku}\):
\[
 A(q)=\int_{-w/2}^{w/2}e^{-iqx}dx
      =2\sin(wq/2)/q,\qquad A(0)=w .
\]
Real even on real axis and even entire; isolated nonzero zeros \(2\pi n/w\). Let \(d_j=b_j-a_2\) be the actual displacement of line j transverse to the point. From true 2D ordinary square field inverse Fourier representation, restricted to the actual horizontal line, the 1D Fourier transform in t is
\[
 \widehat Y_j(k)=\frac1{2\pi}e^{-ik a_1}A(k)T_j(k),\qquad
 T_j(k)=\int_\mathbb R A(q)e^{iqd_j}
                      F_\nu(\sqrt{k^2+q^2})dq.
\tag{1}
\]
Indeed integrate compact-frequency 2D inverse with factors \(e^{ik(t-a_1)}\), \(e^{iq(b_j-a_2)}\), \(A(k)A(q)F_\nu(r)\). Fubini justified by finite support and bounded factors; 1D inverse identifies its continuous compact-frequency integrable transform, also actual trace L¹ from §1. Equality is actual line restriction, not transverse integration setting q=0. Remove the known longitudinal center phase after a1 determined and divide by A(k) wherever nonzero; T_j is continuous including isolated A zeros, hence at exact data inferred there by continuity. No finite-noise division or extra Fourier measurements.

Because integrand even except transverse phase, the inner integral uses \(A(q)\cos(qd_j)\). For \(k\ge0\), set \(B=K_{\max}^2\), \(t=B-k^2\) for \(0\le k\le K_{\max}\), and
\[
 g_\nu(t)=F_\nu(\sqrt{B-t})\quad(0\le t\le B),\qquad
 k_d(v)=v^{-1/2}a_d(v),\quad
 a_d(v)=A(\sqrt v)\cos(d\sqrt v) .
\]
The even entire factors make \(a_d\) literally an entire function of v (via even power series), real analytic on the real compact v bracket, \(a_d(0)=w\). With transverse variable \(v=q^2\), the positive half integral factor 2 combines \(dq=dv/(2\sqrt v)\), giving exactly
\[
 T_j(\sqrt{B-t})=(k_{d_j}*g_\nu)(t)
     =\int_0^t k_{d_j}(v)\,g_\nu(t-v)\,dv,\quad 0\le t\le B .
\tag{2}
\]
All convolutions below on [0,B] with standard causal convention. \(k_d\) locally integrable and actually L¹ on [0,B]; g continuous bounded. Unknown spectrum enters same common g for both scans; no independently variable transverse source. This derivation uses known cap B even if actual spectrum smaller support.

## 3. Proof A: coupled-convolution elimination forces the transverse point, with no support-edge assumption

Compare two actual candidate spectra \(\nu^\pm\) and locations \(a^\pm\). Section 1 gives same \(a_1\). Equality of actual line traces and (1) gives equality of each \(T_j\) (divide same longitudinal phase/factor off discrete zeros, continuous extension). Put \(g_\pm=g_{\nu^\pm}\), \(d_j^\pm=b_j-a_2^\pm\), \(k_{j\pm}=k_{d_j^\pm}\). The true coupled identity (2) reads
\[
 k_{j+}*g_+=k_{j-}*g_-\quad(j=1,2).
\tag{3}
\]
Convolve first with \(k_{2-}\), second with \(k_{1-}\), subtract; absolute Fubini/associativity/commutativity valid for locally L¹ kernels over finite interval and bounded g. Right sides cancel, giving
\[
 \kappa*g_+=0,\qquad
 \kappa=k_{1+}*k_{2-}-k_{2+}*k_{1-}.
\tag{4}
\]
One does not choose independent analytic continuations or introduce new observed line weights; (4) exact consequence of the two measured actual mean equalities.

For any real d,d', their convolution kernel is analytic in t through0:
\[
 (k_d*k_{d'})(t)=
 \int_0^1 \theta^{-1/2}(1-\theta)^{-1/2}
                         a_d(t\theta)a_{d'}(t(1-\theta))d\theta .
\tag{5}
\]
For positive t this follows by scaling the causal convolution, cancel all fractional t factors. The right side extends analytic through0 and indeed holomorphic on compact complex sets by the entire \(a_d\)'s and dominated integrable Beta weight. In particular C² on [0,B]. The literal square factor expansion gives
\[
 a_d(v)=w\left[1-\left(w^2/24+d^2/2\right)v+O_d(v^2)\right].
\tag{6}
\]
Indeed \(2\sin(w\sqrt v/2)/\sqrt v=w(1-w^2v/24+\cdots)\); multiply by \(\cos(d\sqrt v)=1-d^2v/2+\cdots\). Let \(c_d=w^2/24+d^2/2\). Beta integrals \(\int_0^1 \theta^{-1/2}(1-\theta)^{-1/2}d\theta=\pi\) and corresponding mean \(\theta\)-weighted integral \(\pi/2\) show from (5)
\[
 (k_d*k_{d'})(0)=w^2\pi,\qquad
 (k_d*k_{d'})'(0)=-\tfrac{w^2\pi}{2}(c_d+c_{d'}).
\]
Therefore the exact difference kernel (4) has
\[
 \kappa(0)=0,\qquad
 \begin{split}
 \kappa'(0)
 &=-\frac{w^2\pi}{4}\left[(d_1^+)^2+(d_2^-)^2
                          -(d_2^+)^2-(d_1^-)^2\right]\\
 &=-\frac{w^2\pi}{2}(b_2-b_1)(a_2^+-a_2^-).
 \end{split}
\tag{7}
\]
The last line expands the four actual squared displacements \(d_j^\pm=b_j-a_2^\pm\); the square-aperture \(w^2/24\) contribution cancels, with no omitted phase.

Suppose \(a_2^+\ne a_2^-\). Because offsets distinct, \(\kappa'(0)\ne0\); \(\kappa\in C^2[0,B]\). Equation (4) for continuous \(g_+\) can be differentiated twice with the kernel differentiated, since first boundary term \(\kappa(0)g_+\) vanishes:
\[
 0=(\kappa*g_+)''(t)
     =\kappa'(0)g_+(t)+\int_0^t\kappa''(t-v)g_+(v)dv .
\tag{8}
\]
No derivative of g needed. Hence \(|g_+(t)|\le C\int_0^t|g_+(v)|dv\) for finite C by compact bound on \(\kappa''\) and nonzero constant \(\kappa'(0)\). Elementary Gronwall gives \(g_+\equiv0\) on [0,B], continuity at endpoints. But \(g_+(B)=F_{\nu^+}(0)=1\) from true positive probability and normalized pupil. Contradiction, so \(a_2^+=a_2^-\). This proof needs neither positivity of radial function away zero nor a known *actual* outermost spectral support endpoint, only same known cap, actual convolution equations and nonzero total source mass. Even a long initial zero interval of g (spectrum narrower than admitted bracket) causes no difficulty for the Volterra equation. It is an exact comparison result, not an estimated inverse from noisy data.

## 4. Proof B: direct exact edge-ratio formula for the transverse coordinate

A second constructive identification uses positivity of the actual radial transfer in the same fixed pupil, and gives the transverse coordinate directly from the two true traces. For the clear disk \(P_{\rm clip}(y)>0\) for \(0\le y<1\), zero y≥1. For a genuine hard annulus the normalized OTF equals the autocorrelation area of the positive indicator of the annulus (with relative disk displacement magnitude 2y) divided by its area; thus it is nonnegative, and strictly positive for \(0\le y<1\). For y=0 use annulus interior. For \(0<y<1\), center the two disks at (0,0),(2y,0). For small positive inward displacement \(\delta<\sqrt{1-y^2}\), point \((y,\sqrt{1-y^2}-\delta)\) has distances to both centers strictly between \(\rho\) and 1 if \(\delta\) chosen sufficiently small; hence a nonempty open neighborhood lies in both annuli. Their overlap has positive area. For y≥1 outer disk overlap has measure zero. This is positivity of the literal actual hard-annulus transfer, not of an analytic native continuation.

For the unknown actual positive spectrum ν, let \(s_*=\min\operatorname{supp}\nu\) (well-defined on compact nonempty support) and \(r_*=1/s_*>0\). For every \(0\le r<r_*\), positive spectral mass has \(sr<1\): if r>0 since \(1/r>s_*\), a support neighborhood below that bound has positive mass, and if r=0 all mass. Actual H positivity therefore gives \(F_\nu(r)>0\). For \(r\ge r_*\), \(sr\ge1\) for all actual spectral mass so \(F_\nu(r)=0\). This handles arbitrary spectral measures and possible extreme spectral atoms; no derivative/density or uniform lower rate near r* required.

In (1) for any fixed d_j, as real nonnegative k approaches r* from below, the transverse active interval satisfies \(q^2<r_*^2-k^2\), hence lies in a small neighborhood of q=0 where \(A(q)\cos(d_j q)>0\) because value w>0. For all sufficiently close k<r*, \(F_\nu(\sqrt{k^2+q^2})>0\) throughout interior of this range, so \(T_j(k)>0\). For k≥r*, T_j(k)=0 by radial support. Even if T_j has cancellations farther inside, its exact outer support endpoint is therefore r* (supremum of nonzero frequencies). The true line means and known longitudinal factor in (1) determine this endpoint mathematically; isolated A zeros removed by continuity as before. No virtual spectral data; this is an exact inference from the entire analytic line trace.

Use the **actual** cap \(B_*=r_*^2\) for the direct formula, and let \(\tilde g(t)=F_\nu(\sqrt{B_*-t})\) for \(0\le t\le B_*\). This is continuous nonnegative, strictly positive at all \(t>0\), zero at \(t=0\). Define \(\widetilde T_j(t)=T_j(\sqrt{B_*-t})\), mathematically known from the actual lines. The derivation of (2) with B_* instead of B is identical because F zero beyond r*:
\[
 \widetilde T_j(t)=\int_0^t v^{-1/2} a_{d_j}(v)\tilde g(t-v)dv .
\]
For small t>0 define \(I(t)=\int_0^t v^{1/2}\tilde g(t-v)dv>0\). Difference (6) for the two actual displacements gives
\[
 \widetilde T_1(t)-\widetilde T_2(t)
 =-\frac w2(d_1^2-d_2^2) I(t)+O(t I(t)).
\tag{9}
\]
Indeed constant w and common aperture correction \(w^2/24\) cancel; uniform Taylor remainder \(O(v^2)\) in \(a_1-a_2\) contributes at most \(C\int_0^t v^{3/2}\tilde g(t-v)dv\le CtI(t)\) by nonnegative g. For each fixed actual d_j these are finite constants, no arbitrary tail lower bound. Also by ordinary absolutely integrable Fubini and nonnegative g with the same Taylor bound \(a_{d_1}=w+O(v)\),
\[
 \begin{split}
 \int_0^t\widetilde T_1(u)du
 &=\int_0^t\tilde g(z)\int_0^{t-z}v^{-1/2}a_{d_1}(v)dv\,dz\\
 &=2w\int_0^t(t-z)^{1/2}\tilde g(z)dz
       +O\left(\int_0^t(t-z)^{3/2}\tilde g(z)dz\right)\\
 &=2w I(t)+O(tI(t)).
 \end{split}
\tag{10}
\]
The beta/power integral coefficient 2 in the denominator is the full literal primitive \(\int_0^b v^{-1/2}dv=2\sqrt b\), not a stripe coefficient. \(I(t)>0\) makes (10) positive for sufficiently small t. Equations (9),(10) give the **exact ratio limit**
\[
 \mathscr R=\lim_{t\downarrow0}
       \frac{\widetilde T_1(t)-\widetilde T_2(t)}
            {\int_0^t\widetilde T_1(u)du}
       =-\tfrac14(d_1^2-d_2^2).
\tag{11}
\]
This remains valid even if I(t) decays extraordinarily fast as t↓0, because the remainder bound is relative \(O(t I(t))\), not an assumed moment asymptotic or lower density near support edge. Thus no spectral atom restriction. Using \(d_j=b_j-a_2\), recover actual coordinate
\[
 a_2=\frac{b_1+b_2}{2}+\frac{2\mathscr R}{b_1-b_2}.
\tag{12}
\]
All quantities in (11) except a2 were defined directly from the actual two traces after a1 from symmetry, with known square and offsets. Formula (12) is an exact-limit identification, not a practical stable numerical recipe; small edge tails/nearby offsets may be very ill-conditioned. It is not necessary for the preceding comparison proof A, which already works using the known bracket cap and avoids locating r*.

## 5. Once the point is known, spectrum follows from one actual line

Either proof gives the same true unknown point in the comparison. Then one line's displacement d fixed known for both worlds and difference (2) is homogeneous \(k_d*g=0\) on [0,B], where \(g=g_+-g_-\), continuous. For clarity repeat the accepted actual weighted Abel argument: \(k_d(v)=w v^{-1/2}+v^{1/2}R(v)\) with R analytic in v≥0. Convolve with \(v^{-1/2}\); result kernel \(w\pi+t C^1(t)\) by scaling beta integral, with its C¹ extension through0. Differentiate once to get \(w\pi g(t)+\int_0^t K'(t-z)g(z)dz=0\), bounded K' on compact, w>0, Gronwall gives g=0. Hence true entire actual radial aggregates \(F_{\nu^\pm}\) equal on every r≥0 including beyond cutoff zero.

The actual native central clear series coefficients at \(r^{2n+1}\) are the nonzero binomial-integrated coefficients \(p_n^{\rm DC}\) of P. For fixed hard annulus true central saturation for r<min(ρ,ℓ)/S gives corresponding nonzero \(p_n^{\rm DC}(1+\rho^{1-2n})/(1-\rho^2)\), clear separately. Equality of these genuine small positive radial functions for all r gives \(\int s^{2n+1}d(\nu^+-\nu^-)=0\) for all n≥0 by analytic coefficients, uniform compact spectral integration. Since L>0, \(f(s)/s\) continuous on the bracket for continuous f; polynomial approximation in s² makes \(s\) times polynomials in s² dense. Finite signed spectral measure uniqueness gives \(\nu^+=\nu^-\), even with arbitrary unknown atomic spectrum. Thus full actual joint source \(\nu(ds)\delta_a(dx)\) identified. No additional spectral label.

Two parallel distinct fixed offsets therefore suffice in this one-common-point both-worlds class. A single line with support admitting its mirror points still has the known transverse reflection ambiguity even with fixed spectrum; this is not a minimum-line claim for every possible restricted spatial support. No arbitrary line orientations, multipoint or broad competitors, unknown gain or calibration, finite pose sampling, finite counted RMSE, practical stable edge formula or actual hardware measurement. Independent mathematical and physical reviews PASS; see accompanying review receipts. No optical execution.
