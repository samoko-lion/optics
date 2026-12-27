# A concrete moderate-gap upper by exact orthogonality and one monomial

**Reviewed scope:** Explicit known fixed square iid true-incidence upper at ratios 1/4 and 1/2 with exponents 2/15 and 1/15; conditional lower-class comparison only, no sharpness. Point/noisy calibration cases separate.

**Proposed analytic extension subsequently independently reviewed.** This supplies explicit power upper bounds at moderately separated fixed known cutoff ratios, including \(1/4\) and \(1/2\), without treating overlapping optical support as disjoint. It does not narrow the existing known \(1/15\) exponent gap.

## Physical model and error budget

Keep the actual fixed translated centered square, fixed bounded open 2D pose patch, per-incident normalization, and two exactly known positive clear-Airy cutoffs and signed shifts shared between worlds. Weighted pre-Airy band source laws are compact, with unit total admitted flux and possibly zero individual band mass. The individual source profiles need not be radial. For shear, impose the same positive central aggregate tensor and intrinsic isotropy reserve in a compact det-one shear prior. With square area \(A\), write the normalized raw Fourier difference as \(F=\widehat{\Delta Y}/A=\sum_{j=1}^{2}H_j A_j\), where each \(A_j\) is the shifted weighted characteristic difference times the normalized square multiplier \(W\). Each \(A_j\) is therefore the transform of a compact signed measure with bounded TV norm. No nonzero-frequency aperture or OTF division is used.

Let \(\delta\) denote the raw mean sup discrepancy on the same fixed interior square, and \(D=\log(1/\delta)\). By the independently audited fixed-complex-polydisc continuation and Cauchy argument, an ordinary degree-\(N\) polynomial test of frequency-disk sup norm one costs at most \(\delta e^{O(D/\log D)}C^N N!\) on the actual \(F\). Replacing the \(A_j\) afterwards by their ordinary degree-\(d\) Taylor polynomials loses at most \(C^{d+1}/(d+1)!\) times the test's sup norm, by real-frequency Taylor truncation and the bounded physical bandlimit. In particular the derivative factorial does not multiply the Taylor remainder.

For \(u=|k|^2/\kappa_2^2\), \(a=(\kappa_1/\kappa_2)^2\), and each real angular row of order \(l=0,1,2\) (after the fixed imaginary unit on odd rows), the radial polynomial degrees are at most \(m=\lfloor(d-l)/2\rfloor\); the corresponding tested integrand is \(w_1p_1+w_2p_2\), with \(w_j=u^l H_j(\kappa_2\sqrt{u})\), positive on the interiors of \([0,a]\) and \([0,1]\), respectively. The square factor is already inside \(A_j\); it is not assumed radial. An ordinary polynomial radial test \(q\) with the accompanying solid harmonic costs degree \(l+2\deg q\).

## Monomial shift in the orthogonality weight

Fix one interval \(I=[b,c]\) with \(a<b<c<1\). Define
\[
 \xi=\frac{a}{b-a},\qquad \rho=\frac{\sqrt c+\sqrt b}{\sqrt c-\sqrt b},\qquad
 K=\xi\max\{\rho^2,\xi\}.
\]
For any fixed \(\gamma\ge0\) with \(K(a/b)^\gamma<1\), set \(J=\lceil\gamma m\rceil\). Factor nonzero \(p_2=p_{\rm in}p_{\rm out}\), where \(p_{\rm in}\) is monic and includes with multiplicity all real roots on the closed lower interval. Write \(s=\deg p_{\rm in}\), \(t=\deg p_{\rm out}\), so \(s+t\le m\). The remaining factor is of nonzero constant sign on \([0,a]\). Define \(R_{m+1}\) as the monic polynomial orthogonal to all degrees at most \(m\) under the strictly interior positive weight
\[
 u^J w_1(u)|p_{\rm out}(u)|\,du
\]
on \([0,a]\). Its \(m+1\) roots are simple and in \((0,a)\) by the same sign-change argument. Although this weight may be small on the lower interval, the proof uses only existence and root location, not a lower condition number for its Gram matrix or a numerical solution.

For \(q=u^J p_{\rm out}R_{m+1}\), the entire low term vanishes exactly:
\(\int_0^a w_1 p_1 q=0\).
On \((a,1)\) the other integrand is \(u^J w_2 p_{\rm out}^2 p_{\rm in}R_{m+1}\ge0\). Put \(M_I=\|p_{\rm out}\|_{\infty,I}\). On \([0,a]\), Chebyshev extrapolation from \(I\) costs at most \(\rho^t\), because zero is the furthest endpoint from \(I\) in the normalized one-sided coordinate. On \(I\), the positive weight floor and Legendre evaluation estimate give \(\int_I w_2 p_{\rm out}^2\ge c_I M_I^2/(t+1)^2\). Also \(u^J\le a^J\) on the adverse interval and \(u^J\ge b^J\) on \(I\), while all \(m+1+s\) monic lower-root factors cost at most \(a\) on the first and at least \(b-a\) on the second. Thus
\[
 \frac{\left|\int_0^a w_2p_2q\right|}{\int_I w_2p_2q}
 \le C_I(t+1)^2 \rho^{2t}\xi^{m+1+s}(a/b)^J
 \le C_I(m+1)^2\,\xi\,[K(a/b)^\gamma]^m.
\]
This is at most one half for all sufficiently large \(m\), uniformly in the pair of fields. The rest of the high contribution cannot be adverse. Chebyshev extension over all of \([0,1]\) has some fixed exponential cost, even when its worst endpoint is different; consequently \(x_2=\|p_2\|_{\infty,[0,1]}\le e^{C m}M_I\), and \(\|q\|_{\infty,[0,1]}\le e^{C m}x_2\) from \(M_I\le(b-a)^{-s}x_2\), \(|R_{m+1}|\le1\) and \(u^J\le1\). Meanwhile the surviving high test response is at least \(e^{-C(m+1)}x_2^2\), since \(J=O(m)\) for this fixed gap. Divide by \(x_2\) if positive. If \(p_2\equiv0\), omit this step. Recover \(p_1\) by the \(q=p_1\) test, positive lower inner interval and exponential norm propagation as in the audited wide-gap proof. All constants are uniform over the admitted field comparisons for the fixed optical model.

## Concrete rates

Now \(\deg q\le m+1+t+J\), so \(N\le (2+\gamma)d+4\). A fixed number of low radial coefficients of the \(l=0,1,2\) rows give the two band jets through order two. Use the known inverse aperture and signed phase *jets*, sum the corrected weighted jets without dividing by a band mass, then centralize and apply the positive aggregate-tensor shear map. From \(\log N!\le (2+\gamma)\log(d!)+O(d)\) and the maximal integer \(d\) with \(\log(d!)\le D/(3+\gamma)\), the deterministic error is at most
\[
 \exp[-D/(3+\gamma)+O(D/\log D)] .
\]
For the same actual iid fixed-known-\(n\) raw HIT/MISS design, the independently qualified direct Legendre fit on that same square gives \(n^{-1/2+o(1)}\) mean radius; a measurable admitted near-fit, with failure \(n^{-2}\) and bounded squared loss, gives unconditional RMSE \(n^{-1/[2(3+\gamma)]+o(1)}\). The deterministic comparison tests are not new poses or extra physical data.

* **Cutoff ratio \(1/4\)**: \(a=1/16\), \(b=9/25\), \(c=(99/100)^2\), \(\gamma=3/4\). Here \(\rho=53/13\), \(\rho^2<17\), \(\xi=25/119<1\), and \(K(a/b)^\gamma< (25/7)(5/12)^{3/2}<1\), since the last square is \(78125/84672\). This gives \(N\le(11/4)d+4\), deterministic exponent \(4/15\) and iid RMSE exponent \(2/15\), with the same subpower qualification.
* **Cutoff ratio \(1/2\)**: \(a=1/4\), \(b=16/25\), \(c=(99/100)^2\), \(\gamma=9/2\). Here \(\rho=179/19<10\), \(\xi=25/39<1\), and \(K(a/b)^\gamma<(2500/39)(5/8)^9<1\), since \(4{,}882{,}812{,}500<5{,}234{,}491{,}392\). This gives the sufficient deterministic exponent \(2/15\) and iid RMSE exponent \(1/15\). Neither explicit choice is an optimized exponent or a measurement.

The same criterion is feasible for each fixed positive \(a<1\) by taking a finite sufficiently large \(\gamma\), but its constants and exponent are not claimed uniform as cutoffs close. At \(1/15\), already-admitted \(\gamma=0\) gives the better \(1/6\) count exponent and this degree augmentation cannot narrow its gap to the separate \(1/5\) lower. In particular a proposed shortcut that lowers a Taylor block to \(\theta d\), \(\theta<1\), and charges its remainder only through fixed-geometry \(e^{-C d}\) leakage loses leading factorial order: \(\log(d!)-\log(\lfloor\theta d\rfloor!)=(1-\theta)d\log d+O(d)\). That is a proof-budget obstruction for that shortcut, not a minimax lower or a veto of more structured aggregate-only cancellations.

No data, optics, software, experiments, external searches or repository work was used.
