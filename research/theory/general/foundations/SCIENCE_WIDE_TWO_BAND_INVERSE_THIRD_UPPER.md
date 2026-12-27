# Widely separated known cutoffs: stable two-band moment comparison

**Reviewed scope:** fixed exactly known separated pair, cutoff ratio 1/15 (or fixed smaller ratio), physical centered square, compact broad independently varying pre-phase sources, fixed registered phases, true binary incident record. The comparison to n^-1/5 lower requires the same admitted strict shifted-center source subclass, pose law, and no differing informative point factor. The sufficient n^-1/6 exponent is not matching.

**Analytic upper, subsequently independently reviewed.** For the fixed known cutoff ratio \(\kappa_1/\kappa_2=1/15\) (the argument also works for a fixed smaller positive ratio), there is exponential-in-degree polynomial stability at ordinary test degree \(2d+2\). For the broad compact known-phase aggregate-isotropic class this gives a sufficient deterministic tensor/shear modulus \(\delta^{1/3}\exp[O(\log(1/\delta)/\log\log(1/\delta))]\) on the same fixed open pose patch. With the direct iid posed Legendre estimator it gives an unconditional \(n^{-1/6+o(1)}\) shear RMSE upper. This does not match a near-fifth lower.

## Model and observable moment budget

Use the same physical centered square \(Q\), bounded registered open 2D pose patch and exact known signed phases in both candidate worlds. Their shifted pre-Airy weighted band measures have total mass one and common fixed compact absolute support; band masses may vanish. The square factor \(W=\widehat{\mathbf1_Q}/|Q|\) is the transform of a uniform probability on \(Q\). For \(F=\widehat{Y_1-Y_2}/|Q|=\sum_{b=1}^2 H_{\kappa_b}A_b\), each \(A_b\) is the weighted shifted source characteristic difference times \(W\), hence the transform of a compact signed measure of TV norm at most two. No Fourier OTF zero is divided out; the square factor is included in this physical convolution from the start. At the end its local DC jets are undone using \(W(0)=1\).

With \(\delta\) a sup comparison bound on the actual fixed interior pose square and \(D=\log(1/\delta)\), the audited real-patch to fixed complex-polydisc interpolation and Cauchy estimate give, for each degree-\(N\) ordinary polynomial \(Q_N\),
\[
 \left|\int F(k)Q_N(k)\,dk\right|
 \le C\,\delta\, e^{C'D/\log D}\,C_0^N N!\,
                 \|Q_N\|_{\infty,\ |k|\le\kappa_2}.
\]
Use \(q_{\rm interp}\sim2D/\log D\) in the independently checked interpolation, retaining the sharper data term \(\delta e^{O(D/\log D)}\); its factorial interpolation remainder is \(e^{-2D+o(D)}\). Only this comparison of admitted continuous fields is used. For the total-degree \(d\) Taylor polynomials \(P_b\) of \(A_b\), the real exponential remainder gives \(\|\sum H_{\kappa_b}(A_b-P_b)\|_\infty\le E_d=C_1^{d+1}/(d+1)!\) after enlarging the fixed constant. Test **actual** \(F\) first. Replacing it by \(\sum H_{\kappa_b}P_b\) costs at most \(C E_d\|Q_N\|_\infty\), not the observational derivative factorial.

Normalize \(u=|k|^2/\kappa_2^2\). We need angular orders \(l=0,1,2\) only, separately in the real sine/cosine basis where present. The matching coefficient of \(P_b\) is \(u^{l/2}p_b(u)\) with \(\deg p_b\le m=\lfloor(d-l)/2\rfloor\); Hermitian symmetry makes it real for even \(l\) and purely imaginary for odd \(l\), which is reduced to the real case by a fixed factor. A radial test \(q(u)\) multiplied by the corresponding homogeneous harmonic of degree \(l\) in \(k/\kappa_2\) is an ordinary polynomial of degree \(l+2\deg q\), with disk sup at most \(\|q\|_{\infty,[0,1]}\). Angular integration reduces, up to fixed normalization factors, to
\[
 \int_0^1 [w_1(u)p_1(u)+w_2(u)p_2(u)]q(u)\,du,
 \qquad w_j(u)=u^l H_{\kappa_j}(\kappa_2\sqrt u).
\]
Here \(w_1\) is positive inside its support interval \([0,a]\), \(a=1/225\), and \(w_2\) positive on the interior of \([0,1]\).

## An exact low-band cancellation test with a positive high-band main term

Write the nonzero real upper polynomial \(p_2=p_{\rm in}p_{\rm out}\), where \(p_{\rm in}\) is monic and contains all real roots in \([0,a]\) with multiplicity. Let its degree be \(s\) and let \(\deg p_{\rm out}=t\), \(s+t\le m\). Then \(p_{\rm out}\) has constant sign and no zeros on \([0,a]\). Let \(R_{m+1}\) be the monic degree-\(m+1\) polynomial orthogonal to degrees at most \(m\) for the positive measure \(w_1|p_{\rm out}|\,du\) on \([0,a]\). Its roots are all in \((0,a)\); otherwise fewer than \(m+1\) sign changes there would permit a lower-degree sign-matching multiplier, contrary to orthogonality. Choose the test \(q=p_{\rm out}R_{m+1}\). Its degree is \(m+1+t\le2m+1\), and the entire lower contribution vanishes exactly:
\[
 \int_0^a w_1p_1q=0.
\]
The upper contribution has integrand \(w_2 p_{\rm out}^{\,2}p_{\rm in}R_{m+1}\), nonnegative on \(u>a\).

To control any adverse part on \([0,a]\), take the fixed interval \(I=[1/4,3/4]\), \(b=1/4\), and write \(M_I=\|p_{\rm out}\|_{\infty,I}\). The real Chebyshev extension bound from \(I\) to \([0,1]\) costs at most \((2+\sqrt3)^t\le4^t\). On \(I\), fixed positive \(w_2\) and the normalized Legendre evaluation kernel bound give \(\int_I w_2p_{\rm out}^2\ge c M_I^2/(t+1)^2\). All \(m+1+s\) monic factors in \(p_{\rm in}R_{m+1}\) are at least \(b-a\) there; on \([0,a]\) their absolute values are at most \(a\). Thus
\[
 \frac{\left|\int_0^a w_2 p_2q\right|}{\int_I w_2p_2q}
 \le C(m+1)^2\,16^t \left(\frac{a}{b-a}\right)^{m+1+s}
 \le C(m+1)^2(64/221)^m .
\]
It is at most one half for large \(m\). This is suppression of the remaining *upper* low-region negative contribution after **exact** lower-band cancellation, not a uniform factorial-leakage multiplier. If \(x_2=\|p_2\|_{\infty,[0,1]}\), then \(x_2\le4^t M_I\), because \(\|p_{\rm in}\|_{\infty,[0,1]}\le1\). The preceding positive lower bound is therefore at least \(e^{-C(m+1)}x_2^2\) after subtracting its adverse part. Conversely \(M_I\le (b-a)^{-s}x_2\), and \(\|R_{m+1}\|_{\infty,[0,1]}\le1\). Hence \(\|q\|_{\infty,[0,1]}\le5^m x_2\). The zero \(p_2\) case needs no test.

The measured-moment and Taylor-tail bounds now control \(x_2\) after division by \(x_2\), with only an exponential-in-\(m\) loss. For \(x_1=\|p_1\|_{\infty,[0,1]}\), test \(q=p_1\); a fixed inner subinterval of \((0,a)\) with positive \(w_1\) gives \(\int w_1p_1^2\ge e^{-C(m+1)}x_1^2\) by the same polynomial norm propagation. The now-controlled upper cross term costs at most \(C x_1x_2\). Thus both needed radial polynomial norms are controlled with only exponential conditioning. These tests depend on the two candidate fields for the deterministic inequality, not on extra optical poses or a model-known phase realization beyond the declared inputs.

## Degree balance and consequence

The total ordinary degree is at most \(N=l+2(2m+1)\le2d+2\). Constant and first radial coefficients of the three angular orders recover all raw jets through second order, with only another polynomial cost (e.g. the Markov endpoint derivative bound on \([0,1]\)). Combining the inequalities above yields a jet bound of the form
\[
 e^{Cd}\left[
 \delta e^{C'D/\log D} C_0^{2d+2}(2d+2)!+
 \frac{C_1^{d+1}}{(d+1)!}\right].
\]
Since \((2d+2)!\le e^{C''d}(d!)^2\), choose the largest integer \(d\) with \(\log(d!)\le D/3\). Maximality gives the reciprocal factorial tail at most \(e^{-D/3}\) up to its exponential factors. Thus the error is \(e^{-D/3+O(D/\log D)}\). Correct both compared weighted jets by their identical known inverse phases and known aperture jets; do not divide by a band mass. Sum before centralizing, then use the positive aggregate isotropic tensor reserve and compact determinant-one SPD class for shear. This preserves the stated order.

With known true \(n\), iid fixed-domain HIT/MISS and the direct polynomial spatial estimator, the two admitted fitted/true means differ with high probability by \(n^{-1/2+o(1)}\) on the **same** fixed fitting square. An admitted measurable fit and failure \(n^{-2}\), with bounded exceptional squared loss, then give sufficient worst-case RMSE \(n^{-1/6+o(1)}\). There is no exact quarter-power or fifth-power upper, no practical dose, and no change to the actual observation. The near-fifth lower, if separately audited in the same physical class, leaves a real exponent gap \(1/6\) versus \(1/5\). The test saves degree if the upper radial polynomial has many roots in the lower interval, but the broad prior does not guarantee that for its pairwise differences; this does not justify a uniform \(N\sim1.5d\) aggregate argument. Constants depend on the fixed absolute cutoffs, support and patch and are not uniform as the low band disappears. No optics, data, or numerical work.
