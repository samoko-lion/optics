<!-- Independent mathematical and physical scope reviews PASS. Exact stated model only; no finite-count statistical claim. New proof record. -->

# Exact log-scalar identifiability is not open in the uniform calibrated HIT-mask topology

**Narrow deterministic consequence; independent review requested.** Fixed known normalized hard-annular pupil 0<ρ<1, positive calibrated [L,S], true unit admitted gain, zero displacement, registered known square, common compact spatial support with interior, arbitrary positive unit true incident joint probabilities P(ds,dx), unknown spectral marginal. Assume strict cross overlap S/L>u/l, l=(1−ρ)/2,u=(1+ρ)/2. One freely specified known ideal conditional HIT routing probability h(s)∈[0,1] on the same optical kernel, residual label O, true pooled MISS. Actual complete category fields on nonempty open real 2D pose patch. The fixed mask in each law comparison is exactly calibrated and shared between worlds. No hardware, finite counts, statistical/noisy minimax, centered covariance or practical tolerance claim.

## 1. A legal identifying mask and uniformly convergent legal polynomial masks that do not identify

Write b=log(S/L)>0 and target f(s)=log(s/s_ref) for arbitrary positive fixed s_ref. Direct affine log mask
\[
 h(s)=\frac{\log(s/L)}b\in[0,1].
\]
True tagged submeasure mass m_h(P)=∫h dP is exactly identified from the complete tagged square field by known PSF normalization, pose analyticity and whole-pose integral divided by square area (equivalently zero spatial frequency with known area). This is unnormalized prewindow incident mass, not captured fraction. True unit incident mass is known separately. Hence
\[
 T_f(P)=\log(L/s_{ref})+b, m_h(P)
\]
is exactly identified from actual complete category law, regardless of cross overlap, using one tag. No optical spectral sample or additional measurement.

For s=L+(S−L)x with x∈[0,1], define φ(x)=h(s), and legal Bernstein polynomial masks
\[
 h_n(L+(S-L)x)=\sum_{k=0}^n\phi(k/n)\binom{n}{k}x^k(1-x)^{n-k},\quad n\ge1.
\]
Each h_n is a polynomial in s with real coefficients and 0≤h_n≤1 pointwise because binomial weights nonnegative sum one, φ nodes in [0,1]. In particular endpoints exact 0,1, so nonconstant. No assertion monomial coefficients all nonnegative; accepted finite-power alias theorem allows arbitrary real coefficients under pointwise legality. φ is strictly concave,
\[
 |\phi''(x)|\le M_2=(S-L)^2/(L^2 b).
\]
Using binomial variable K with mean n x, var n x(1−x), Jensen and second-order Taylor remainder give for all x
\[
 0\le \phi(x)-\mathbb E\phi(K/n)
 \le \tfrac12 M_2\,\mathrm{Var}(K/n)
 \le M_2/(8n).
\]
This holds at endpoints also (zero variance). Thus \(0\le h-h_n\le\varepsilon_n\), with \(\varepsilon_n:=\|h-h_n\|_\infty>0\) and \(\varepsilon_n\le M_2/(8n)\).

Use the accepted strict single-cross-hull **finite nonnegative real exponent** mask theorem, permitting real signed coefficients and legal h(s)=c₀+Σ c_β s^β, fixed finite β>0. It gives actual normalized positive complete-field-equal pair with nonzero incident log scalar contrast for every such fixed legal mask whenever S/L>u/l. Exact author optics_fixed_hard_annulus_finite_nonnegative_real_power_combination_same_kernel_HIT_masks_actual_log_alias_strict_single_cross_hull_rational_basis_moment_rank_20261224.md and independent math audit same stem _independent_math_audit_20261224.md. Its actual simultaneous weighted component null and unspun positive lift are stronger sufficient cancellation; the theorem does not assume nonnegative polynomial coefficients or measured components. Since each h_n is such a fixed polynomial mask, for every n there exists actual positive pair P_n^+,P_n^- with identical complete actual T/O/M law under h_n but different T_f. The pairs may differ n to n, and positivity amplitudes/degrees need not be uniform.

In the metric space of continuous legal pointwise probability masks with sup norm, h_n→h uniformly while the Boolean property 'incident log exactly identified on this fixed broad source class' is false at every h_n and true at h. Thus this exact identification property is discontinuous at the direct log mask (in particular identifying-mask set not relatively open there). This is a statement for strict cross overlap and this target and mask class, not every annular geometry or equality case. It does **not** imply a discontinuous numerical ambiguity width.

## 2. Necessary deterministic alias gap collapse and approximate scalar formula

For any two legal masks a,a′, if a′ is the compared true shared mask and P⁺,P⁻ share its actual complete category law, then their tagged true masses ∫a′ dP agree exactly, by same area/DC argument. For the direct target affine in h above and arbitrary perturbing mask h′ with sup error ε, write Δ=P⁺−P⁻. True masses equal one, so
\[
 |T_f(P^+)-T_f(P^-)|=b\left|\int(h-h')d\Delta\right|
 \le b\,\operatorname{osc}_{[L,S]}(h-h')
 \le 2b\varepsilon.
\]
Oscillation bound follows because both positive unit expectations of a bounded real function lie between its infimum and supremum (not an assumed common signed density). This applies to **every** actual equal-law pair for h′, independently of which alias construction supplies it. For h′=h_n the one-sided error gives osc≤ε_n, hence
\[
 0<\sup_{\text{actual equal-law }P^+,P^-\text{ under }h_n}
       |T_f(P^+)-T_f(P^-)|\le b\varepsilon_n
 \le \frac{(S-L)^2}{8nL^2}.
\]
Strict positivity from previous theorem; no positive n-uniform alias contrast or lower asymptotic order established. At h the width is exactly zero. This sequence thus has deterministic widths tending to zero despite exact property discontinuity. The upper certificate also holds over all perturbed masks h′ in sup ball, not only polynomials; no claim general width continuity away from h.

From exact h_n actual field alone, the scalar formula \(\log(L/s_{ref})+b\,m_{h_n}(P)\) is an explicitly known approximation to T_f(P), with true one-sided error between 0 and b ε_n under the Bernstein mask. Hence near-direct exact known masks can yield a small deterministic target interval even when they do not exactly identify T_f. Not a finite-confidence or measurement-error performance result.

## 3. Actual calibrated category-law perturbation is uniformly small

Let Q(s,x;p)∈[0,1] be the same known actual square HIT kernel, J(P,p)=∫Q dP independent of the conditional HIT route. For a fixed true source P and two legal routes h,h′, actual fields differ by
\[
 T_h(P,p)-T_{h'}(P,p)=\int (h-h')Q\,dP,
\quad O_h-O_{h'}=-(T_h-T_{h'}),\quad M_h-M_{h'}=0 .
\]
Thus for ε=||h−h′||∞ the absolute T and O differences each ≤ε J(P,p)≤ε. In a single pose the total variation between the two three-category probability vectors (half their ℓ¹ difference) is the same absolute T difference, so also ≤ε J. This is purely a deterministic comparison of actual exhaustive probability fields, uniform in pose and positive unit source; it is not a sample count, noise calculation or hardware tolerance.

Moreover an exact equal-law pair under h′ has same ordinary total J(p) in both worlds, since T+O. Under the direct h, its T contrast is ∫(h−h′)Q dΔ, O opposite, M same. Arbitrary residual bounded ±ε gives absolute contrast ≤2ε J(p). For Bernstein h′=h_n with 0≤h−h′≤ε_n, each world's correction lies in the very same interval [0,ε_n J(p)], so **pair** contrast ≤ε_n J(p)≤ε_n instead of the generic factor two. Thus pairs exact under nearby polynomial masks become only deterministically near-equal actual fields under the log mask, consistently with log being identified exactly there. No inference about testing probability, practical resolution or risk.

## 4. Scope

Strict cross overlap, fixed known single hard-annular actual operator, arbitrary compact positive joint incident probabilities with unknown spectrum, known single conditional-HIT mask and real sup norm. The nonidentification each polynomial uses accepted genuine actual full-law finite-power signed-density alias, not failure of a finite central summary. The approximation theorem does not force a common pair, uniform contrast reserve, impossibility of accurate deterministic approximate recovery, finite-dose instability, or absence of a practical calibrated log route. No cross-contact assertion for finite combinations here, no nonunit survival extrapolation, no optical execution. Independent mathematical and physical-scope review requested.
