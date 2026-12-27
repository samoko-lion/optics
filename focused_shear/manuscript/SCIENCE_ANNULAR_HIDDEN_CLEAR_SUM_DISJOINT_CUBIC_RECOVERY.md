**New recovery-stage exact analytic author proof, independently statically PASS by two reviewers.** Fixed known uniform annulus, true per-incidence normalization at the declared admission plane, compact source profiles. Strict ρU<L yields cubic row from a synthesized clear-sum collar; quarter [1,3] passes despite old total-field collars absent. No log, half ratio, full broad iff, noise/dose or instrument result.

# Exact cubic reciprocal-cutoff row for an annular pupil: a hidden clear-field collar

Status: analytic proof, pending independent review. This is strictly noiseless recovery from an exact open spatial mean patch. It is not a finite-count result and does not claim a broad-spectrum iff.

## Observation and condition

Use the centered normalized annular pupil of fixed obstruction ratio \(0<\rho<1\). Let \(s\in[L,U]\subset(0,\infty)\) be inverse outer cutoff, with fixed known admitted spectral law \(\nu\) and known positive throughput \(\eta\). In a registered direction \(e\), let \(\Phi_s(t)=\int e^{-it e\cdot x}\,d\mu_s^{\rm shifted}(x)\). All the shifted conditional probability measures lie in a fixed compact support, vary measurably with \(s\), and may otherwise be arbitrary. Then \(\Phi_s\) is entire in \(t\), uniformly bounded on compact complex sets. Put \(d\mu(s)=\eta(s)d\nu(s)\) for the known effective spectral measure, and \(G_j(t)=\int s^j\Phi_s(t)d\mu(s)\).

Let \(F(te)\) denote the normalized, pre-aperture frequency mean. The actual observed single-incident HIT at translated square \(x+Q\) has this mean convolved with the fixed square indicator; MISS is the complement. The band limit makes that real spatial mean analytic. Equality on a nonempty open 2D patch extends to equality throughout the plane; divide the known square Fourier factor off its zero lines and extend by continuity. This is an exact determination, not a claim of stable de-aperture under noise.

The sufficient condition here is
\[
\rho U<L .
\]
This separates the *effective* outer and inner clear reciprocal cutoff sets \([L,U]\) and \([L/\rho,U/\rho]\); it does not presume the annular measurement itself has an exposed outer-only collar. In particular \(\rho=1/4,L=1,U=3\) is admitted.

## 1. Recover the physical summed clear field everywhere on the ray

Write the scaled annular field on signed real \(t\) as
\[
\widetilde F(t)=(1-\rho^2)F(te)
=\int\{H(|t|s)+\rho^2H(|t|s/\rho)-2C(|t|s)\}\Phi_s(t)d\mu(s).
\]
Here \(H(x)\) is the normalized physical clear OTF, zero for \(x\ge1\), and \(C(y)\) is the normalized outer/inner overlap; \(C(y)=\rho^2\) for sufficiently small \(y\ge0\).

Define the complex clear branch
\[
h(z)=1-\frac4\pi\int_0^z\sqrt{1-v^2}\,dv,\qquad
z\in\mathbb C\setminus((-\infty,-1]\cup[1,\infty))
\]
with the square root positive at zero. It is a holomorphic primitive on that slit domain and \(h(-z)=2-h(z)\). Near \(t=0\), the measured positive- and negative-real intervals therefore determine two holomorphic germs
\[
\widetilde F^\pm(t)=
\int\{h(\pm ts)+\rho^2h(\pm ts/\rho)-2\rho^2\}\Phi_s(t)d\mu(s).
\]
Both are functions of the same **signed** \(t\); continuation of the germ from the negative data is not a substitution of \(\Phi_s(-t)\) for \(\Phi_s(t)\). Their sum divided by \(2(1-\rho^2)\) gives \(G_0(t)\), in particular its entire determination by exact continuation. Thus the near-DC positive clear-sum germ is known:
\[
\mathcal U(z)=\widetilde F^+(z)+2\rho^2G_0(z)
=\int\{h(zs)+\rho^2h(zs/\rho)\}\Phi_s(z)d\mu(s).
\]
The integral defines its unique continuation into each of the open upper- and lower-right quarter-planes. Holomorphic integration is justified by uniform bounds on compact complex sets; the compact spectral interval is positive and the scaled arguments avoid the slits in each open quarter-plane.

For \(a\ge0\), the physical OTF satisfies exactly
\[
\frac{h(a+i0)+h(a-i0)}{2}=H(a).
\]
For \(0\le a<1\) both branches are the usual real clear formula; at \(a=1\) both are zero. For \(a>1\) the analytic continuation's derivative has opposite purely imaginary boundary values, and its common starting value at 1 is zero. On any bounded nonnegative real interval the branch evaluations have bounded limits, including at the edge (one may bound the complex primitive along the straight ray by \(1+(4/\pi)|z|\sqrt{1+|z|^2}\)). Dominated convergence in the known finite spectral measure now gives
\[
\frac{\mathcal U(t+i0)+\mathcal U(t-i0)}{2}
=\int \{H(ts)+\rho^2H(ts/\rho)\}\Phi_s(t)d\mu(s)\qquad(t>0).
\]
One averages the two analytic boundaries, not the real part of \(\mathcal U\): \(\Phi_s(t)\) can be complex and is identical in the two terms. Repeat in direction \(-e\) to determine this physical summed clear field on negative signed \(t\) as well. This step eliminates the cross component from the measurement without ever needing it to have an exposed physical collar.

## 2. Isolate outer, then inner and extract the cubic row

The strict condition makes \(I=(\rho/L,\,1/U)\) nonempty. There every inner term is zero and every outer term is active. Thus the recovered summed clear field on \(I\) equals the positive analytic outer branch \(\int h(ts)\Phi_s(t)d\mu(s)\). On \(-I\) it equals the negative branch \(\int h(-ts)\Phi_s(t)d\mu(s)\). Both branches extend in \(|t|<1/U\), so their respective values on these intervals determine their germs at zero, denoted \(Y_o^\pm\). Subtracting each from its near-DC signed clear-sum germ and dividing by \(\rho^2\) determines \(Y_i^\pm\) for the inner clear component.

Use \(J_o=(Y_o^+-Y_o^-)/2\), \(J_i=(Y_i^+-Y_i^-)/2\). The clear odd Taylor gives
\[
J_i-\rho^{-1}J_o=c_3t^3G_3(t)+c_5t^5G_5(t)+O(t^7),
\quad
c_3=\frac{2}{3\pi}(\rho^{-3}-\rho^{-1})\ne0,\quad
c_5=\frac{1}{10\pi}(\rho^{-5}-\rho^{-1}).
\]
The remainder is holomorphic near zero under the compact support and known finite spectral interval. After division by \(c_3 t^3\), subtract the known \((c_5/c_3)t^2G_5(0)\), where \(G_5(0)=\int s^5d\mu\) by conditional unit mass. Read the Taylor jet through degree two. Since \(\Phi_s(t)\) uses \(e^{-it e\cdot x}\), the first derivative gives \(-i\) times the shifted directional mean, and the second gives minus the shifted directional raw second moment. Fixed coordinate rays and their diagonal determine the full \(s^3\)-weighted rows. This also establishes recovery of the \(1,s,s^3\) shifted rows under this condition; no logarithmic row is inferred.

For the fixed broad benchmark, \(s\) is uniform on \([1,3]\), \(\eta=1\), \(d=0\), \(\rho=1/4\), and \(\tau(s)=s^3/10\) is already normalized. Divide the recovered raw first/second \(s^3\) rows by ten and center once to get the target covariance. A positive target covariance determines its normalized anisotropy, and gives physical determinant-one shear under the separately stipulated target intrinsic isotropy. The collar used was \(1/4<t<1/3\) in the **summed clear** field, not in the original total annular field. In particular this argument does not extend to \(\rho=1/2,[1,3]\), where outer and inner effective cutoff intervals overlap; nothing about its possible aliases or recovered rows follows here. No finite-noise or instrumental consequence.

Dependencies: normalized annular decomposition and near-DC average from the held annular donor; signed cubic Taylor row and its known pure-mass correction from the existing collar theorem. The new step is obtaining the full physical summed clear field by exact boundary averaging and then using its own collar.
