# Pupil reserves that upgrade weak calibration to uniform transfer and shear control

**Reviewed scope:** fixed compact zero-extended pupil, strictly positive normalization/power and appropriate bounded amplitude. Real nonnegative pupil is needed for nonnegative OTF claim. Uniform capture/core floor alone does not give OTF equicontinuity. Quantitative nondecreasing L²-translation modulus or BV etc needed for weak-to-sup; assumed same registered known ledgers and state-matched science/point within each world, not identical unknown pupils across alternatives. Actual matched near-DC projected phase/cross span and real/odd reserves required for conditional deterministic shear modulus. No instrument/dose.

**Analytic sufficiency, no instrument or dose claim.** Keep the actual bounded-pose square, fixed known dilation and prewindow point spectrum, known phase/throughput ledger, and calibrated exclusive science labels. This gives concrete assumptions that exclude the previous instability examples. A lower bound on core capture is useful but is not a substitute for a uniform OTF modulus. No data, run, or hardware choice.

## 1. A core floor without frequency equicontinuity

Let the real nonnegative pupil amplitude a, zero-extended outside its known compact support \(|\xi|\le R\), satisfy \(0\le a\le M\) and \(E=\|a\|_2^2\ge E_*>0\). Use normalized PSF \(P_a(x)=(2\pi)^{-2}|\int a(\xi)e^{ix\cdot\xi}d\xi|^2/E\). This pupil-power normalization does not replace independent knowledge of actual absolute science/point throughput. Since \(a^2\le Ma\), \(\int a\ge E/M\). Nonnegativity and \(|e^{ix\cdot\xi}-1|\le R|x|\) imply
\[
 P_a(x)\ \ge\ \frac{E_*}{4(2\pi)^2 M^2},\qquad |x|\le(2R)^{-1}.
\]
After dilation \(P_s(x)=s^{-2}P_a(x/s)\) this gives a common core radius \(s_0/(2R)\) and density floor divided by \(s_1^2\). Overlap of an actual registered square with that core gives its corresponding positive capture floor; do not assume overlap for a displaced point or every compact off-center source component.

A uniform positive but potentially much smaller floor even for offset bounded squares also follows in this same nonnegative class. In intrinsic scaled coordinates their centers lie in a fixed ball B and their side lengths have a positive lower bound p. Normalize the focal amplitude by \(\sqrt E\). Its value at zero is \(\ge\sqrt{E_*}/M\), and its real directional jth derivative is bounded by \(\sqrt{|\mathrm{support}|}R^j\). On the line joining the square center to 0, choose equispaced nodes in a fixed small central segment (inside every such square). For evaluation at 0 the real divided-difference integral bound controls the order-N interpolation remainder by \(\sqrt{|\mathrm{support}|}[R(B+p)]^{N+1}/(N+1)!\). Pick one finite N so this is smaller than half the known origin amplitude floor, and let \(\Lambda_N\) be the finite Lagrange absolute coefficient bound over that fixed range. Some node must have amplitude at least \(\sqrt{E_*}/(2M\Lambda_N)\). A disk around that node inside the square, using the uniform first derivative bound, carries a uniform positive integrated intensity. This is an optical lower-floor argument, not a finite-dose recommendation or a tail/translation bound.

Neither capture floor fixes transfer stability. Let \(a_N\propto a_0[1+b\cos(N\xi_1)]\), \(0<b<1\), with \(a_0\) smooth nonnegative real even and fixed compact support. Normalize to a common positive pupil energy; the uniform L∞ bound is retained. As in the prior donor, its OTF is \(H_0(k)[1+(b^2/2)\cos(Nk_1)]/(1+b^2/2)+o(1)\) uniformly near zero. In particular at \(k_N=\pi e_1/N\to0\), \(H_{a_N}(k_N)\) stays a fixed distance from \(H_{a_N}(0)=1\). Distant symmetric focal lobes coexist with the common nonzero central lobe. Thus nonnegative fixed-power compact pupils can have common core capture and still fail **uniform** equicontinuity at DC or sup calibration on guarded positive frequencies. The previous nearly all-MISS signed witness is separately excluded by a uniform capture floor; the nonnegative oscillation witness is not.

## 2. Quantitative pupil or PSF regularity

In the convention \(H_a(k)=\langle \tau_k a,a\rangle/E\) we have
\[
 |H_a(k+h)-H_a(k)|\le\|\tau_h a-a\|_2/\sqrt E,\qquad
 1-\Re H_a(h)=\|\tau_h a-a\|_2^2/(2E).
\]
A known common normalized \(L^2\) translation reserve \(\|\tau_h a-a\|_2/\sqrt E\le\Omega(|h|)\to0\) thus gives global transfer equicontinuity and the stronger DC estimate \(\Omega^2/2\). The real pupil makes H real even and nonnegative here; for arbitrary complex pupils the second formula controls only the real part. A residual odd phase then needs its own known first-order correction and reserve.

If the zero-extended pupil has uniform total variation at most V (including its physical edge), then \(\|\tau_h a-a\|_1\le V|h|\), by directional integration along h and BV approximation. Direct L¹–L∞ pairing gives the better global bound
\[
 |H_a(k+h)-H_a(k)|\le M V |h|/E_* ,
 \qquad 1-H_a(h)\le M V |h|/(2E_*).
\]
The latter uses \(\|\tau_h a-a\|^2_2\le M\|\tau_h a-a\|_1\) for \(a\in[0,M]\). Merely using the L² bound would give only a global square-root modulus. More generally a normalized \(L^2\) translation power \(C |h|^\beta\), \(0<\beta\le1\), gives global \(\beta\)-Hölder and real DC exponent \(\alpha=2\beta\) (or any smaller positive exponent). The BV row gives global \(\beta=1\) and real DC \(\alpha=1\).

A direct uniform spatial PSF tightness envelope \(P_a(|x|>B)\le q(B)\to0\) is a distinct sufficient input: \(\sup_k|H_a(k+h)-H_a(k)|\le |h|B+2q(B)\); \(1-\Re H_a(h)\le |h|^2B^2/2+2q(B)\). A known moment \(E_{P_a}|X|^p\) controls power moduli of exponent \(\min(p,1)\) globally and \(\min(p,2)\) for the real DC term. Conversely the L² translation reserve gives a true tail debit: average \(1-\Re H_a(h)\) on the box \([-r,r]^2\). The average test is \(1-\operatorname{sinc}(r x_1)\operatorname{sinc}(r x_2)\ge1/2\) for \(|x|\ge2\sqrt2/r\), hence \(P_a(|x|\ge2\sqrt2/r)\le\Omega(\sqrt2r)^2\). This is absence of mass escape, stronger than one positive core fraction. Dilation on a fixed compact positive bracket preserves all such moduli with known constants.

## 3. Upgrading actual bounded-patch calibration

For two optical worlds let \(F=H_1-H_2\). If the preceding common-phase, full-support square-guard proof gives bounded-Lipschitz dual error \(E_w\) on the recovered intrinsic frequency disk, test with a unit spatial-frequency mollifier at k of width h. Its dual test norm is \(O(h^{-3})\) in two dimensions. Globally extend both transfers by zero outside the declared disk (they are actual continuous compactly supported OTFs). Therefore
\[
 \|F\|_\infty\ \le\ C E_w h^{-3}+2\omega_H(h),
\]
where \(\omega_H\) is the stated common modulus; the restriction of each smooth test to the disk is allowed. Under \(\omega_H(h)\le C h^\beta\), choose \(h\asymp E_w^{1/(3+\beta)}\) to obtain \(C E_w^{\beta/(3+\beta)}\). Apply the prior \(E_w\lesssim(\log D/D)^{1/2}\), \(D=\log(1/\delta_{\rm pt})\), using the actual raw point patch. This does not silently invert sinc zeros outside the full-support guard.

There are also sharper local upgrades on the prior known-chromatic-phase guarded Volterra chains. For the positive edge atom, the directly recovered smoothing on a fixed radial-angle window obeys \(\|F_h\|_\infty\lesssim h+(Lh)^{-2}\) (exponentially small patch term omitted). Add \(O(h^\beta)\), using smooth chart geometry and zero extension at the top optical support, and choose \(h=L^{-2/(2+\beta)}\), giving \(O(L^{-2\beta/(2+\beta)})\). With only the positive C¹ density edge and arbitrary known more distant spectrum, the earlier finite-slab proof gives \(\|(\int_{-\infty}^tF)_{h_j}\|_\infty\lesssim L^{-\beta_j}\) at \(h_j=L^{-\beta_j}\). A one-sided time difference of this primitive at spacing \(r\) approximates \(F_{h_j}\) to \(O(r^\beta)\), with data error \(O(L^{-\beta_j}/r)\); stay within the fixed guarded window or its reserved endpoint margin. Add the \(O(h_j^\beta)\) mollification bias and optimize, giving \(O(L^{-\beta_j\beta/(1+\beta)})\) on that fixed recovered window. Neither statement claims global DC coverage from a single fixed positive annulus.

## 4. Matched-reference covariance and actual science shear

In the full-support calibration branch, the sup optical error \(\epsilon_{\rm pt}\) propagates to each synthesized matched point Fourier row by its known positive (or known signed combination's total variation) prewindow weight. A fixed real calibration error in that weighting does not vanish by increasing n. The raw *science* Fourier field of each actual tag row is also globally \(\beta\)-Hölder on the compact transfer envelope, with uniform constants: the compact shifted source characteristic is Lipschitz, its phase is known/bounded, and the recovered pupil class has the above common modulus. Starting from an actual bounded-patch science discrepancy \(\delta_{\rm sci}\), smooth on a fixed near-DC region where the known square factor is nonzero. With \(L_{\rm sci}\asymp D_{\rm sci}/\log D_{\rm sci}\), the same tests give a sup science spectral error
\[
 \epsilon_{\rm sci}\le C[h^\beta+(L_{\rm sci}h)^{-2}+L_{\rm sci}^2e^{-cL_{\rm sci}}]
 \quad\Rightarrow\quad O(L_{\rm sci}^{-2\beta/(2+\beta)}).
\]
Reference and science errors correspond to distinct actual incident records and separately qualified data, not identical draws or free reference photons.

At \(k=t e\), the true matched-subtracted row is
\(\int w_i(s)H_a(st e)e^{-it e^\top d_i(s)}[\hat\mu_s(te)-1]d\nu\).
For real even H with \(|1-H_a(k)|\le C|k|^\alpha\), \(0<\alpha\le2\), the compact conditional source gives imaginary linear and real quadratic terms with respective remainder \(O(t^{1+\alpha})\) and \(O(t^{2+\alpha})\). This uses the imaginary odd and real even Taylor orders of the source difference; the real cusp introduces no cross term into the real quadratic. For a complex actual pupil require separately that the residual unknown imaginary part after the known phase is \(O(|k|^{1+\alpha})\) and its real part obeys the stated reserve. Read the jets along axes and their diagonal. For two paired admissible worlds with the same actual calibration, \(\epsilon=\epsilon_{\rm pt}+\epsilon_{\rm sci}\) gives moment discrepancy at most
\[
 C(t^\alpha+\epsilon/t^2).
\]
Set \(t\asymp \epsilon^{1/(2+\alpha)}\); the covariance/shear allowance is \(C\epsilon^{\alpha/(2+\alpha)}\), provided \(t\) and all dilated arguments lie in the genuinely calibrated near-DC region. Combine only with the matched-point **target** span: \(\tau=\sum c_i w_i\) and each coordinate of \(\sum c_i w_i d_i\) in \(\operatorname{span}\{w_i\}\), with known bounded coefficients, correct target centroid and fixed positive tensor bracket. This is not the stronger s-weighted known-Airy span without further optical theory. For example uniform BV, both fixed patch discrepancies of order δ and full guard give a conservative shear bound of order \((\log D/D)^{1/24}\) from the point branch, \(D=\log(1/\delta)\); no sharpness or practical value is asserted.

The optical regularity, common point state, throughput and target row-span assumptions are all independent requirements. A single positive core capture, perfect knowledge of the tag probabilities, or compact pupil support by itself does not supply the others. No rate for arbitrary pupils, any measured phase/calibration, or a finite exposure threshold is claimed.

Dependencies: optics_common_dilated_pupil_bounded_patch_weak_stability_and_no_uniform_shear_20261223.md; optics_minimal_same_state_point_reference_hierarchy_independent_audit_20261223.md.
