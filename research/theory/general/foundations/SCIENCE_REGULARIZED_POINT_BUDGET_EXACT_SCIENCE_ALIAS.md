# A separately paid point-budget lower with regular nonnegative common-dilated pupils

**Reviewed scope:** Two admissible positive BV constant-power common dilated pupils, actual science records identical every wavelength and tag, point per-pose KL upper O(t⁴), fixed positive-density open iid design H² Θ(t⁴). Actual trace-free shear gap Θ(t²) yields lower c(1+n_p)^−1/2 independent science n_s, exact zero-point alias; no optimal split or dose/hardware.

**Analytic lower, no sharpness or practical exposure claim.** Even with a uniform compact pupil BV/L∞ reserve, fixed optical power, known phase and any retained science spectral tags, a broad compact independently varying morphology prior can leave all science data uninformative about a pair of distinct shears. A separately paid actual same-state point is the only differing record on this pair. In the fixed bounded-pose experiment its incident count \(n_p\) gives a conservative minimax RMSE lower \(c(1+n_p)^{-1/2}\), regardless of the science count. This does not match the earlier subpower upper or optimize an allocation.

## 1. Two genuine positive pupil families with exact convolution identity

Take \(a_0\) a fixed nonzero real even radial nonnegative smooth compact pupil in \(|\xi|\le R\), with physical power and strict uniform L∞/BV margins as needed. For unit \(e\) and \(0\le t\le t_0\), define
\[
 a_{t,e}(\xi)=a_0(\xi)\,[\cos(t e\cdot\xi)+\sin(t e\cdot\xi)] .
\]
Choose \(t_0R<\pi/4\), so the pupil remains real nonnegative on the same support. Its exact power is unchanged since the squared multiplier is \(1+\sin(2t e\cdot\xi)\) and \(a_0^2\) is even. The uniform bounds and zero-extended BV hold by the product rule (or directly by \(C^1\) compactness in t); strict margins at zero may be retained by shrinking \(t_0\). This is a genuine flat-phase amplitude, not a field-intensity mixture assumption. Throughput can be fixed at a common known value, with point and science at the same actual pupil in each world.

With the even real focal field \(f_0\) of \(a_0\), the cosine part gives the half-sum of \(f_0(x\pm te)\), while the sine part is the imaginary half-difference. The cross vanishes pointwise. Let \(Q_{t,e}=(\delta_{te}+\delta_{-te})/2\); then the normalized intensity and OTF are exactly
\[
 P_{t,e}=P_0*Q_{t,e},\qquad H_{t,e}(k)=H_0(k)\cos(te\cdot k).
\]
The physical common dilation \(s\) sends these to \(P_{0,s}*Q^s_{t,e}\) and \(H_0(sk)\cos(st e\cdot k)\), where \(Q^s_{t,e}=(\delta_{ste}+\delta_{-ste})/2\). No unknown chromatic phase is needed. A supplied common or chromatic translation can be included in both worlds; it commutes with this convolution. Compact Fourier envelopes and the guarded square conditions of the earlier upper can also be imposed simultaneously by choosing the fixed support accordingly.

## 2. Full science equality and different shear

For orthogonal \(e_1,e_2\), let world A have pupil \(a_{t,e_1}\) and true conditional source \(Q^s_{t,e_2}*Z\), and world B pupil \(a_{t,e_2}\) and source \(Q^s_{t,e_1}*Z\). The common smooth compact positive baseline Z can be radial centered with SPD intrinsic scale and strict interior/support reserves, or a strictly admitted aligned baseline when needed. Taking t small keeps both true conditional shapes positive on their required interior reserves and uniformly compact. Both have the same conditional centroid and mass, and are allowed by the independently varying morphology class. A wavelength-tied profile model need not contain them.

The per-color pre-aperture science field in **both** worlds is exactly \(P_{0,s}*Q^s_{t,e_1}*Q^s_{t,e_2}*Z\), with the same known phase. Integrating over the actual same square and multiplying by any fixed known spectral label probability gives identical tagged hits at every pose, residual hits and true pooled MISS. It would remain indistinguishable even if the science wavelengths were individually marked. For the same target weighting \(\tau\,d\nu\) normalized to one, the true covariance difference is
\[
 T_A-T_B=t^2\left(\int s^2\tau\,d\nu\right)(e_2e_2^\top-e_1e_1^\top).
\]
This is a nonzero trace-free difference between SPD worlds. With radial Z the two tensors also have equal determinant for every fixed t. The determinant-normalized SPD transformations are distinct; on the fixed bracket the shear gap is at least \(c_0t^2\) by the smooth nonzero spin derivative (or the two eigenvalue formulas). Pulling back each world's conditional profiles by its own common shear gives the required aggregate intrinsic isotropy. No unknown size variation *between the two worlds at a fixed t* is needed; if a different prior fixes additional shape or spectral constraints, it must separately admit this pair.

## 3. Cold-start point information, with true misses

In each world the separately paid point sees that world's actual pupil. Keep its incident spectrum absolutely calibrated, nonzero and the same across worlds. For a fixed bounded registered pose patch and bounded known shifts, the base scaled point square capture \(K_s(x)\) is continuous in pose and physical shift/cutoff on a compact set, has strictly positive infimum and has a strict supremum below one. A normalized nonnegative diffraction intensity with compact Fourier support cannot vanish on an open set, so neither the true square hit nor the outside-square miss is zero. The bounds are uniform on these compact sets; adding a fixed calibrated efficiency only multiplies hit and preserves the pooled-miss floor. The same floors apply near t=0 to the two virtually translated mixtures. Finite separately calibrated point labels may also be retained; every positive-weight hit category has a lower floor, with zero-mass rows omitted.

The actual point difference at a pose equals the difference of the two central translation averages of \(K_s\) along \(s t e_1\) and \(s t e_2\), integrated against the point spectrum. Uniform second derivatives (fixed optical support and normalization) give raw differences \(O(t^2)\) in each category. With the true complementary category and the positive floors, the squared Hellinger distance per point incident is \(O(t^4)\) at every pose. In the fixed iid positive-density open patch experiment this is also the true pair order. Indeed the pooled raw Fourier difference divided by \(t^2\) tends to
\[
 -\tfrac12 |Q|W(k)(k_1^2-k_2^2)
       \int s^2H_0(sk)e^{-ik\cdot d_p(s)}\,d\zeta(s),
\]
where \(\zeta\) is the calibrated positive incident point spectrum (with survival included) and \(d_p\) known. It is nonzero near DC along \(e_1\) because \(\int s^2d\zeta>0\). Its inverse Fourier field is real analytic with compact optical support, so it cannot vanish on an open fitting patch. Fourth-derivative Taylor control gives uniform \(O(t^4)\) remainder of the raw field, and the resulting nonzero design \(L^2\) coefficient implies point Hellinger squared \(\Theta(t^4)\). Pooled HIT is part of the observed point law by deterministic coarsening. This exact pair order is neither a new phase nor an observed incident-count oracle.

The joint independent affinity is the point affinity to power \(n_p\) because the entire science law is identical. Hence joint TV is at most \(C\sqrt{n_p t^4}\). Uniform per-pose bounds also allow a common adaptive policy via the finite-chain KL inequality, but fixed iid poses suffice for the stated experiment. Choose \(t=c_1(1+n_p)^{-1/4}\le t_0\) with a fixed sufficiently small \(c_1\) so TV is at most one half. The two-hypothesis squared-error bound applied to the shear gap \(\ge c_0t^2\) gives the claimed worst RMS lower. With \(n_p=0\), even arbitrarily many exact science fields leave the positive ambiguity. For this fixed pair at t, simple testing becomes easy once \(n_p t^4\) diverges by point affinity; that is a **pair testing scale**, not a parameter-class or practical exposure threshold.

This is a point-only information floor for the same ideal registered common-dilation law and legitimate regular pupils. It does not establish a nonparametric rate matching the existing sufficient upper, a necessary optimum split, or any result for an actually calibrated known pupil or a tied source prior. No simulation, optical computation, hardware or read saving was claimed.
