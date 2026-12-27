# Nonmatching paid point states: a robust upper allowance and an exact pure-pupil ambiguity

**Reviewed scope:** Deterministic comparison requires certified δ_r and mismatch b. For the claimed reference-arm statistical patch rate, the actual nonmatching reference family must itself have a known uniform compact optical bandwidth/envelope or independently certified δ_r. Upper and lower mismatch orders do not match in this general class.

*Proposed analytical supplement, subsequently independently reviewed. The upper and lower below are separate and do not match in the mismatch radius.*

## A state-mismatch upper for the separately paid reference

Retain the single-band, fixed bounded registered pose experiment with one native square \(Q\), raw unit admitted normalization, a compact pre-optical source prior, positive isotropic aggregate intrinsic covariance and a compact determinant-one SPD shear range. The uncertain **science** pupil in each world belongs to the matched-point theorem's admitted class: common compact OTF support and central reserve, a real even nonnegative centered transfer (or one fixed calibrated polynomial sign correction), and possibly a bounded common phase ramp. Reference trials are separately paid raw point HIT/MISS and may use a different stationary actual pupil from science. The reference is otherwise a true registered point with the same square and normalization. State discrepancies are measured after any explicitly supplied registration correction; an uncalibrated relative shift does not count as corrected.

Let \(P_i^s,P_i^r\) be the actual science and point PSFs in world \(i\), each normalized in that admitted experiment. Suppose the two state families have an independently qualified common bound
\[
 \sup_x\left|\int_{x+Q}(P_i^s-P_i^r)(y)\,dy\right|\le b .
\]
Sufficient physical-norm conditions are probability TV \(d_{\rm TV}(P_i^s,P_i^r)\le b\), or
\[
 b=\frac{|Q|}{(2\pi)^2}\|\widehat P_i^s-\widehat P_i^r\|_{L^1}
\]
as a bound, in the radian Fourier convention. The OTF comparison is of the complete actual registered operators, including phase. A sup OTF error on a common compact containing disk gives the corresponding area-times-sup bound. These are raw point-response controls, not capture-normalized or point-flux error bars.

Suppose two admitted worlds have raw science patch discrepancy at most \(\delta_s\) and actual reference patch discrepancy at most \(\delta_r\). Their **hypothetical science-state matched point fields** differ by at most \(\delta_r+2b\) on the reference patch by the triangle inequality. This introduces no observed point data: it is a deterministic comparison. Apply the matched-pupil comparison to these hypothetical fields and the actual science fields. For small
\[
 s=\max\{\delta_s,\delta_r+2b\}
\]
the resulting tensor and, with the admitted positive reserve, shear discrepancy is at most
\[
 \Psi(s)=C s^{1/2}\exp\!\left(C'\frac{\log(1/s)}{\log\log(1/s)}\right).
\]
In the known matched case \(b=0\) this is the matched-point theorem. With known uniform compact optical bandwidth/envelope in both actual arms (or independently qualified reference patch mean error), and separately paid comparable iid sizes \(n_s,n_r\), the bounded-patch estimator and a joint admitted fit supply \(\delta_s,\delta_r=O(N^{-1/2}\operatorname{polylog}N)\) on a simultaneous polynomial-failure event, \(N=n_s+n_r\). Bounded output controls the complement. This retains the leading quarter upper when \(b\) is no larger than that sampling envelope; fixed small \(b\) gives a deterministic upper allowance, not by itself a lower floor. Increasing only the point dose reduces sampling uncertainty, not \(b\). The known-exact-science-pupil experiment is a different one and needs no paid reference.

## An actual pure-pupil equal-law pair

This obstruction uses deterministic real nonnegative flat-phase pupils, not a fictitious multiplicative OTF error, mixed optical states, or independent photonwise jitter. Take a real even nonnegative compact \(L^2\) pupil amplitude \(a_0(\xi)\ne0\), with real focal field \(u_0=\check a_0\). For a small physical displacement length \(d>0\), set
\[
 a_d(\xi)=a_0(\xi)\,[\cos(d\xi_1)+\sin(d\xi_1)] .
\]
Choose \(d\) small enough that the bracket is strictly positive on the fixed pupil support. Thus this is another admissible real nonnegative compact amplitude on the same support. With \(u_\pm(x)=u_0(x\pm d e_1)\), its focal field is
\[
 u_d=\tfrac12(u_++u_-)+\tfrac{1}{2i}(u_+-u_-).
\]
Because \(u_\pm\) are real, \(|u_d|^2=(u_+^2+u_-^2)/2\) pointwise, and its integrated intensity is unchanged. Normalizing both pupils therefore yields
\[
 P_d=P_0*Q_d,\qquad
 Q_d=\tfrac12(\delta_{+d e_1}+\delta_{-d e_1}),\qquad
 H_d(k)=H_0(k)\cos(d k_1).
\]
The centered OTFs are real, even, nonnegative and compactly supported, with a common central floor for sufficiently small \(d\). Absolute phases and pitch can be the same and known.

Take a strict admitted smooth compact intrinsic radial baseline with covariance \(\tau_0 I\), and apply an interior aligned shear \(S_0\) to give a centered pre-optical science law \(Z\) of covariance \(T_0=\tau_0S_0^2\). In world \(A\) let the science pupil be \(a_0\) and its pre-optical law \(Z*Q_d\). In world \(B\) let the science pupil be \(a_d\) and its pre-optical law \(Z\). In **both** worlds use the point reference with pupil \(a_0\). The raw science image laws are exactly equal before any aperture integration, since
\[
 P_0*(Z*Q_d)=P_d*Z.
\]
The point laws also agree. Thus every fixed or common adaptive pose policy observes identical joint records, even if given the exact raw reference mean. This pair is allowed when the science state is bounded but not itself supplied; disclosing the actual science pupil as exact metadata would invalidate the equality of the full inputs.

The world-\(A\) pre-optical central tensor is \(T_d=T_0+d^2e_1e_1^\top\). Set \(S_d=T_d^{1/2}/(\det T_d)^{1/4}\) and pull \(Z*Q_d\) back by \(S_d^{-1}\). This is a normalized centered compact intrinsic source with exact isotropic tensor \(\sqrt{\det T_d}\,I\). Since \(S_d\to S_0\) and the support of \(Z*Q_d\) increases by at most \(d\), the strict baseline margins persist. This construction uses the broad tensor prior, not an individually radial one. If \(T_0=\operatorname{diag}(\lambda_1,\lambda_2)\), the aligned trace-normalized spin \(2g/(1+g^2)\) changes by exactly
\[
 \frac{2\lambda_2 d^2}{(\lambda_1+\lambda_2)(\lambda_1+\lambda_2+d^2)} .
\]
The corresponding shear gap is \(\Theta(d^2)\) on the compact interior prior.

## The mismatch radius really is small

On a containing bandwidth \(K\), \(\|H_d-H_0\|_\infty\le K^2d^2/2\), and the \(L^1\) version differs only by the fixed support area. For probability TV, compact pupil support gives \(u_0,\partial_1u_0,\partial_{11}u_0\in L^2\); the product derivative formula gives \(\partial_{11}P_0\in L^1\). The centered second-difference integral yields
\[
 d_{\rm TV}(P_d,P_0)\le \frac{d^2}{4}\|\partial_{11}P_0\|_1 .
\]
Thus a mismatch class admitting these pupils at TV or OTF radius \(\epsilon\) contains the displayed pair with \(d^2=c\epsilon\) for sufficiently small fixed \(c>0\) and \(\epsilon\). Its exact equality gives worst-case RMSE at least half the shear gap, \(\Omega(\epsilon)\), regardless of science or reference incident counts. In a class bounded instead by the \(L^2\) distance of unit-normalized pupil amplitudes, \(\|a_d-a_0\|_2\) in that gauge is \(O(d)\); the same construction gives an \(\Omega(\epsilon^2)\) lower for that radius. The constants are from this fixed strict optical/source submodel, not guaranteed for every narrower uncertainty class.

The actual ambiguity lower and deterministic upper allowance have different radius dependence. They do not determine a sharp robustness modulus, a universal calibration floor for a class excluding this pair, or a real detector performance. Equal-state matched point, uncertain state-mismatched point, and given exact science pupil are three different experiments. No measurements, optical or numerical jobs are used.
