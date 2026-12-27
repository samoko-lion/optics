# Degree barriers for the known-band polynomial localization proof

**Reviewed scope (controls the proof):** Formal exact reconstruction degree and separately budgeted proof architecture only; no approximate aggregate dual exclusion or physical minimax result.


*Proposed analytic note. These are obstructions for a particular ordinary-moment proof architecture, not lower bounds for the observed statistical experiment.*

## Same fixed experiment and the spectral polynomial model

Keep the fixed bounded registered two-dimensional pose domain, true \(n\) iid incident HIT/MISS trials (or the same domain for a separate adaptive comparison), exact fixed distinct positive Airy cutoffs \(\kappa_1<\cdots<\kappa_B\), known signed shifts, and the broad aggregate-tensor-isotropic compact source class. As in the spectral localization argument, write the normalized difference of two raw Fourier means as \(\sum_j H_j A_j\). The entire \(A_j\) includes the known square factor and the weighted shifted source characteristic. Replacing \(A_j\) by its real-frequency Taylor polynomial \(P_j\) of total degree \(d\) costs a factorial tail \(C^d/d!\). Ordinary spectral moments up to total degree \(N\) are controlled from the local spatial patch, with the derivative factor \(C^N N!\), up to the previously stated subexponential patch and coefficient factors. The issue below is whether the admitted moment tests can recover the **full truncated band tuple** at degree \(N=d+o(d)\), or instead directly recover the aggregate low jet.

## A necessary degree for full tuple control

Already restrict to the real spin-2 polynomial block
\[
 P_j(k)=(k_1^2-k_2^2)\,p_j(|k|^2),\qquad \deg p_j\le m,\qquad d=2m+2 .
\]
This block has \(B(m+1)\) real coefficients. It has the Hermitian parity of a real centered source difference, and its mass, first and trace jets vanish. In particular the trivial normalization and centroid constraints do not shrink this block. Since \(H_j\) is radial, a polynomial test of total degree at most \(N\), integrated against this block over the full Fourier disk, sees only its matching angular harmonic. That harmonic is \((k_1^2-k_2^2)q(|k|^2)\) with \(\deg q\le \lfloor(N-2)/2\rfloor\); the sine component integrates to zero. Thus the rank of **all** such ordinary moment observations on this block is at most \(\lfloor(N-2)/2\rfloor+1\). This is not a count of physical poses.

The map from the polynomial tuple to its spectral mixture is injective as a full function: on the outer annulus only the top nonzero band remains, and a polynomial zero there is identically zero; descend. Consequently when
\[
 N<Bd ,
\]
there is a nonzero spectral polynomial mixture with every ordinary moment through degree \(N\) zero, and no norm inequality can control the full tuple from those moments. A universal full-tuple recovery at monoband total degree is impossible in this truncated model for \(B>1\). This argument does not, by itself, show that the aggregate spin row varies on every such nullspace, nor that the exact Airy fields (with analytic Taylor tails) have the same law.

In particular, suppose a full-tuple proof were to achieve the necessary degree \(N=Bd\) with only exponential-in-degree conditioning, while retaining the existing leading error budgets \(\delta N!\) and \(1/d!\). Even in that ideal version of the method it could not certify a patch exponent exceeding \(1/(B+1)\) by balancing those two positive budgets: \(N!\ge(d!)^B\). Requiring each budget to be \(O(\delta^\gamma)\) forces \(B\gamma\le1-\gamma\) in leading log scale. Conversely \(d\log d\asymp\log(1/\delta)/(B+1)\) is the best such factorial balance, ignoring subpower constants; no spectral norm inequality at this degree is supplied here. For a near-parametric iid forward error this template would give at best the corresponding nominal RMSE exponent \(1/[2(B+1)]\), not the monoband quarter exponent. This is a statement about this two-budget proof template, not a bound on minimax RMSE.

## Even the aggregate spin row fails at exactly monoband degree

There is a stricter exact row check at \(N=d\), which does not require recovering the whole tuple. On the spin block the wanted summed second jet is proportional to \(\sum_j p_j(0)\): dividing by the known square transform and removing known per-band phases does not change its quadratic coefficient, since the block has zero constant and linear jets. Centralization likewise does not change this difference. With \(R_j=\kappa_j^2\), angular integration gives, up to a fixed positive factor independent of the band, the positive weight
\[
 \mu_{R_j}(du)=u^2 H_1(\sqrt{u/R_j})\,\mathbf 1_{[0,R_j]}(u)\,du .
\]
An exact ordinary-moment representation of that aggregate row at \(N=d\) would require one radial polynomial \(q\) of degree at most \(m\) with
\[
 \int p(u)q(u)\,d\mu_{R_j}(u)=p(0)\qquad
 \text{for every }\deg p\le m\text{ and every }j.
 \tag{*}
\]
For one band the representer is unique by positivity. Under \(u=R_j v\), it is \(q_{R_j}(u)=R_j^{-3}q_1(u/R_j)\), where \(q_1\) is nonzero, since the test \(p=1\) has value one. A nonzero coefficient of \(u^k\) therefore scales by \(R_j^{-(k+3)}\). Two distinct positive \(R_j\) cannot share this polynomial, so (*) is impossible. By finite-dimensional duality a nonzero aggregate spin variation can be hidden from the moment tests at exactly this degree in the truncated model. This argument does not extend automatically to degree \(d+o(d)\) or yield a statistical shear lower.

A concrete static dual check for any higher degree is supplied by (*), with \(\deg q\le\lfloor(N-2)/2\rfloor\). The matrix entries are explicit: for integer \(s\ge0\),
\[
 \int_0^1 v^s H_1(\sqrt v)\,dv
  =\frac{(2s+2)!}{4^{s+1}(s+1)!(s+2)!(s+1)}.
\]
Indeed \(H_1(r)=(4/\pi)\int_r^1\sqrt{1-t^2}\,dt\); exchanging the two integrals and evaluating the resulting beta integral gives the formula. Thus the row for monomial \(p(u)=u^j\) and coefficient of \(q(u)=u^\ell\) has entry \(R_b^{j+\ell+3}\) times the displayed moment at \(s=j+\ell+2\). This is an analytic rank/conditioning question, not an assumption that the row becomes attainable at the next degree.

## Why factorial leakage is not a free polynomial-window repair

For a lower band with fixed positive cutoff, take a fixed interior disk on its support where the OTF is positive, and a fixed upper-band target disk. The standard fixed-interior-square polynomial norm propagation gives for every degree-\(s\) window \(L_s\)
\[
 \|L_s\|_{\mathrm{sup\ on\ target}}
 \le C^{s+1}\|L_s\|_{\mathrm{sup\ on\ lower\ disk}},
\]
with a fixed geometry constant; this follows, for example, by the same tensor Legendre coefficient bound used in the localization proof. Thus preserving at least \(e^{-C_0d}\) target reserve while requesting uniform lower-band leakage at most \(e^{-c d\log d}\) forces \(s=\Omega(d\log d)\). It cannot be done with degree \(O(d)\). This refers to uniform absolute leakage, not to algebraic cancellation between signed terms, and does not contradict the existing proof that **absorbs** merely exponential leakage. Paying \(s\) in the measured-moment degree would incur a still larger factorial derivative cost.

The useful next test is consequently **aggregate-specific**, not sharper full-tuple localization: try a controlled approximate dual for the displayed spin row at degree \(d+o(d)\), on coefficient arrays with the true compact-source factorial bounds, and corresponding mass/centroid and phase-correction rows. It would need separately bounded test coefficients and a Taylor-scale dual residual. No such dual, matching multiband exponent, finite-dose minimax lower, or sharp rate is certified here. No data, searches, numerical or optical runs, or repository work.
