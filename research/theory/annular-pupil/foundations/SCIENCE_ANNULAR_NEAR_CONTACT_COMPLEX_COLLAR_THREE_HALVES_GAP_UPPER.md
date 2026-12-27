**New recovery-stage exact analytic sufficient upper improvement, independent static mathematical PASS and physical PASS reported.** Same actual fixed iid true-incidence pose law, compact source/tensor reserve, d=1/3−ρ. Both analytic lips extend through local physical clear collar; tangent half-plane disk linear d exponent, followed by sqrt(d) slit continuation. RMSE≤C exp[−c d^{3/2} log n/loglog n]+D_g/n. Sufficient d^{3/2}log n/loglog n→∞ only. No match to independent arbitrary fixed order and joint lower; no practical/minimum dose.

# A stronger actual-law closing-gap upper by continuing both lips through their common local collar

Status: new sufficient upper proof, pending independent audit. It replaces the noisy to-lip limiting step in the earlier audited actual-law upper, and then uses the already audited slit-conformal square-root gap factor. No additional optical observables, no rate match, numerical run, or practical count claim.

## 1. Identical physical law and guarded input

Keep the known normalized annular pupil, \(\rho\in[1/4,1/3)\), \(s\in[1,3]\) uniform, unit throughput, zero displacement, true absolute square HIT/MISS at bounded registered poses, compact conditional source support, selected positive covariance reserve, \(\tau=s^3/10\) and the same fixed iid true-incident acquisition and raw fitting square. Define \(d=1/3-\rho\in(0,1/12]\), \(t_c=1/3\), and \(x_d=t_c-d/2\). Let \(\delta\) be the actual fitting-square raw mean discrepancy of two admitted worlds at this same known \(\rho\), \(B=\log(1/\delta)\), \(D=B/\log B\).

Use the independently audited precursor, optics_annular_near_contact_hidden_collar_explicit_gap_dependent_count_upper_20261223.md, §§1–3 only up to its first *horizontal* chain. The fixed real near-DC guarded flat-top and fixed analytic segment interpolation give both signed summed-clear germ difference bounds \(M\exp(-cD)\) on a fixed central disk. There is a common fixed \(y_0>0\) (e.g. \(a/4\) in that proof), so a fixed-length small-disk horizontal chain yields
\[
 \sup_{|z-(x_d+i y_0)|\le y_0/4}|\Delta\mathcal U^{\rm up}(z)|
 \le M e^{-c_1D}
\]
and likewise in the lower half-plane. This step is uniform in \(d\): \(x_d\in[1/4,1/3]\). Here \(\mathcal U^{\rm up}\), \(\mathcal U^{\rm down}\) denote the same positive **signed** summed-clear germ analytically continued from the central germ into the upper and lower half-planes, not different physical data. They are uniformly bounded on the fixed compact-sized parts of their half-planes used below. As in the precursor this follows from the bounded clear primitive on each bounded slit-side region and compact-source transforms, since \(s/\rho\le12\). Throughout use one enlarged a priori constant \(M\) if needed. No unknown Fourier ordinates are treated as observations.

## 2. One tangent disk gives a linear height exponent

In place of the earlier height-halving chain, take the disk centered at \(z_0=x_d+i y_0\) of radius \(y_0\). Its entire open interior lies in the upper half-plane. The holomorphic outer bound \(M\) holds throughout; the real line is touched only at the boundary \(x_d\). The preceding input gives smallness on its radius \(y_0/4\) concentric disk.

Fix \(c_h=\min\{1/16,\, y_0/(2(1/12))\}>0\) and \(h=c_h d\). Then \(h\le y_0/2\) and \(h\le d/16\). The target disk centered at \(z_h=x_d+i h\) of radius \(h/4\) lies within the concentric disk about \(z_0\) of radius \(y_0-3h/4\), strictly between \(y_0/4\) and \(y_0\). Hadamard three-circle with outer radius approaching \(y_0\) gives interpolation exponent
\[
 \frac{\log(y_0/(y_0-3h/4))}{\log4}
 \ge \frac{3h}{4 y_0\log4}.
\]
Thus
\[
 \sup_{|z-z_h|\le h/4}|\Delta\mathcal U^{\rm up}(z)|
 \le M \exp(-c_2 dD).
\]
Reflect the disk in the real line for the down continuation, centered at \(x_d-i h\) with small radius \(h/4\). This gives the same bound. No boundary limiting noise estimate has been used.

## 3. Both branches extend through one local disk; their average is the outer branch

For every admitted color, the branch points of the outer clear analytic primitive as a function of \(z\) are \(\pm1/s\), with the positive ones at least \(t_c\). Those of the inner primitive are \(\pm\rho/s\), with the positive ones at most \(\rho=t_c-d\). The open disk
\[
 \mathcal K_d=\{|z-x_d|<d/2\}
\]
therefore contains **none** of these branch points, for any admitted color. It lies on the positive side of the origin. For a fixed color, choose on \(\mathcal K_d\) the analytic square-root derivative branch matching the upper germ at \(z_h\). Such a branch exists on this simply connected zero-free disk; its primitive with the matching value at \(z_h\) extends the upper clear primitive on the upper-disk intersection. Do this for each outer and inner term. The choice depends measurably on color, for example by taking the known upper branch value and its analytic square-root derivative and continuing within the disk. The same construction from \(x_d-i h\) extends the lower primitive. No physically inactive branch is claimed as physical there; these are analytic lifts of the two previously known germs.

The two continued primitives have uniform a priori bounds independent of \(d\), including as a branch point approaches the boundary. At their matching point they have the fixed half-plane compact bound. On the continuation disk, the derivative of \(h(\gamma z)\) in \(z\), where \(\gamma=s\) or \(s/\rho\), is a sign choice of \(-(4/\pi)\gamma\sqrt{1-\gamma^2 z^2}\); its magnitude is bounded by a fixed constant on the fixed compact-sized region, since \(\gamma\le12\). Integrating along a straight segment within \(\mathcal K_d\) gives a uniform bound on the primitive. Multiplication by the entire \(\Phi_s(z)\) retains the uniform compact bound. Integrate over the finite spectral law to obtain bounded holomorphic extensions of \(\mathcal U^{\rm up}\) and \(\mathcal U^{\rm down}\) into \(\mathcal K_d\) (holomorphic integration follows from the uniform compact bounds; equivalently Morera with Fubini). These extensions agree with their corresponding known germs on the connected overlapping complex portions by uniqueness.

On every real \(t\in(x_d-d/2,x_d+d/2)=(\rho,1/3)\), the arithmetic mean of these extension values is the **physical** summed-clear field, by the already proved two-lip identity: for the outer term both branches take the active clear value; for the inactive inner they are opposite purely imaginary values multiplied by the same \(\Phi_s(t)\), and thus average to zero. Outer clear analytic activity holds for all colors on this interval. Consequently the identity theorem on \(\mathcal K_d\) gives the holomorphic identity
\[
 Y_o^+(z)=\tfrac12\{\mathcal U^{\rm up}(z)+\mathcal U^{\rm down}(z)\},\qquad z\in\mathcal K_d .
\]
The average is not complex conjugation of a source factor. This is a known analytic identity used for pair-discrepancy estimation, not a new measured spectral quantity.

Apply one more fixed-ratio three-circle inside \(\mathcal K_d\) to each extension separately, with center \(x_d\pm i h\), inner radius \(h/4\), intermediate \(3d/16\) and outer \(d/4\). The outer disk lies strictly inside \(\mathcal K_d\) because \(h+d/4\le5d/16<d/2\). The disk \(|z-x_d|\le d/8\) lies within the intermediate disk because \(h+d/8\le3d/16\). The three-circle exponent is
\[
 \theta=\frac{\log(4/3)}{\log(d/h)}=\frac{\log(4/3)}{\log(1/c_h)}>0
\]
uniform in \(d\). Combining with the preceding exponential smallness and the two-branch arithmetic identity yields
\[
 \sup_{|z-x_d|\le d/8}|\Delta Y_o^+(z)|\le M e^{-c_3 d D}.
\]
For the negative signed germ repeat in reflected coordinate (the direction \(-e\)); reflection is applied consistently also to the entire source transform. This establishes the same bound in the disk centered at \(-x_d\) for \(Y_o^-\). It replaces the precursor's estimate that approached the real lips with finite height and paid an \(O(h)\) boundary approximation; no boundary bias remains in this local analytic continuation.

## 4. Unchanged slit-conformal continuation and fixed jet convert this to the actual count upper

Now apply the independently audited slit-conformal square-root gap step (optics_annular_near_contact_slit_conformal_sqrt_gap_upper_20261223.md and corresponding _independent_redteam_audit_20261223.md). Its proof maps the outer slit tip by \(Z(w)=2t_cw/(1+w^2)\) within the bounded tangent disk \(|w-1/4|<3/4\), and then uses a disk automorphism. For a generic relative input smallness \(u\le1\) on the disk \(|z-x_d|\le d/8\), the certified exponent is at least \(c\sqrt d\) to the fixed DC disk. Its geometric proof did not require the old particular input \(e^{-c\log D}\). With the new input \(e^{-c dD}\), both signed outer germ differences on the fixed DC disk obey
\[
 |\Delta Y_o^\pm|\le M\exp[-c_4 d^{3/2}D].
\]
Intersect this disk with the fixed original summed-clear signed-germ disk. The remaining audited linear inner extraction, signed cubic cancellation, fixed unit-flux mass correction, Cauchy coefficients of degrees four and five, fixed directions, raw tensor conversion and single centroid subtraction have constants uniformly bounded in the declared \(\rho\)-range. The original summed-clear difference is \(O(e^{-cD})\); this is no larger than the stated type of bound since \(d\le1/12\). Positive covariance reserve preserves the bound for reduced shear. Thus
\[
 \omega_d(\delta)\le C \exp[-c d^{3/2}B/\log B].
\]
For the same actual fixed iid uniform bounded-pose fit with raw sup discrepancy \(O((\log n/n)^{1/4})\) and exceptional probability at most \(n^{-2}\), compact bounded shear output and all \(n\) incident HIT/MISS photons charged give
\[
 \boxed{\displaystyle
 \mathcal R_{\rm iid}(n,d)\le
 C\exp[-c d^{3/2}\log n/\log\log n]+D_g/n
 }.
\]
In particular \(d_n^{3/2}\log n/\log\log n\to\infty\) is sufficient for uniform consistency within this known moving-gap law. For fixed positive gap this is subpower (faster than every fixed log-power), a genuine improvement over the precursor's inverse-log upper. The sufficient condition remains very different from the accepted moving-source necessary conditions \(n d_n^{2m}\to\infty\) for every fixed integer \(m\); no optimized varying order or matching count is asserted. Constants have not been evaluated for hardware. The calibrated annulus, exact registered fixed square and bounded poses remain premises; no transfer to arbitrary pupils, unknown phase or efficiency, or practical imaging.

The earlier audited square-root-loglog upper remains valid independently. This note only replaces its physical-lip estimation with a stronger local analytic continuation and tightens the upper-half-plane propagation; all other audited steps are unchanged.
