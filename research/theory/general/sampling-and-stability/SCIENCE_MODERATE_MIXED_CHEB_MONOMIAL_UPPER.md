# Explicit moderate-gap Airy comparisons by mixed monomial–Chebyshev sign tests

**Reviewed scope:** Exact known fixed physical pair; sufficient iid exponent 5/48 at ratio1/2, marginally stronger than all-fixed1/10, and 1/14 at ratio7/10, weaker than all-fixed1/10. No sharpness, independent proof architecture, no hardware.

This is an actual deterministic upper in the same normalized known-phase two-band model, not a truncated rank count. For \(\kappa_1/\kappa_2=7/10\) it gives patch exponent \(1/7\) up to subpower loss; for \(\kappa_1/\kappa_2=1/2\) it gives \(5/24\). The corresponding sufficient fixed-iid shear RMSE exponents are \(1/14\) and \(5/48\). These are concrete choices in this proof architecture, not optimality claims (a different general two-band proof may be stronger at \(7/10\)).

## Common physical and comparison inputs

Keep one registered physical square, the actual fixed open fitting pose square, known positive distinct cutoffs and signed shifts, compact shifted pre-Airy weighted source supports and total raw incident unit mass. The Fourier comparison is \(F=\sum_jH_jA_j\), with known square transform included in the compact-measure characteristic \(A_j\). After the total-degree \(d\) Taylor truncation and angular decomposition for orders \(l=0,1,2\), normalize \(u=|k|^2/\kappa_2^2\). The real radial polynomial pair \(p_b\) has degree at most \(m=\lfloor(d-l)/2\rfloor\); a fixed imaginary factor makes the odd-harmonic coefficient real. The radial weights are \(w_b(u)=u^lH_{\kappa_b}(\kappa_2\sqrt u)\), positive inside their supports \([0,a]\), \([0,1]\) respectively, where \(a=(\kappa_1/\kappa_2)^2\). Multiplying \(q(u)\) by the matching normalized degree-\(l\) real harmonic gives an ordinary spectral polynomial of total degree \(l+2\deg q\), with disk sup at most the radial test sup. The actual bounded patch supplies moment-dual budget \(\delta e^{O(D/\log D)} C^N N!\) for \(D=\log(1/\delta)\) and test degree \(N\). Replacing true band characteristics by polynomials has an independent error \(C^d/(d+1)!\) times the ordinary test sup, not times the derivative factorial.

## Joint attenuation and exact sign-test cancellation

Pick \(b>a\), \(I=[b,1]\), and let
\[
 C_b(u)=\frac{1+b-2u}{1-b}
        +\sqrt{\left(\frac{1+b-2u}{1-b}\right)^2-1},\quad 0\le u<b .
\]
A degree-\(t\) real polynomial bounded by \(M_I\) on \(I\) is bounded by \(C_b(u)^tM_I\) at \(u<b\) by Chebyshev extrapolation. Factor the upper radial polynomial as \(p_2=p_{\rm in}p_{\rm out}\) with \(p_{\rm in}\) monic containing every real root in \([0,a]\) with multiplicity, of degree \(s\); \(p_{\rm out}\) has degree \(t\le m-s\) and constant nonzero sign on \([0,a]\). The zero-polynomial case needs no test. For integers \(J,K\) form the nonnegative real window
\[
 \mathcal L(u)=u^J[1+\mathsf T_K(2u/a-1)]
\]
with \(\mathsf T_K\) the Chebyshev polynomial. It lies between zero and \(2u^J\) on the lower interval, and on \(I\) is at least \(b^J\Lambda_b^K/2\), where \(\Lambda_b= (2b/a-1)+\sqrt{(2b/a-1)^2-1}\). Its exact zeros do not destroy positivity almost everywhere of the orthogonality weight. Take monic \(R_{m+1}\) orthogonal through degree \(m\) against \(w_1|p_{\rm out}|\mathcal L\) on \([0,a]\). All its roots lie there. Then \(q=\mathcal L p_{\rm out}R_{m+1}\) cancels \(\int w_1p_1q\) exactly, and the upper integrand \(w_2p_2q=w_2\mathcal L p_{\rm out}^2p_{\rm in}R_{m+1}\) is nonnegative for \(u>a\).

The main upper integral on \(I\) is at least
\[
 C(m+1)^{-5}(b-a)^{m+1+s} b^J\Lambda_b^K M_I^2,
 \qquad M_I=\|p_{\rm out}\|_{\infty,I}.
\]
Indeed \(w_2(u)\ge C_b'(1-u)^{3/2}\) there from the real Airy overlap, and the one-dimensional Markov inequality gives an interval of length comparable to \((m+1)^{-2}\) within that distance of a maximizer on which the polynomial is at least half of its sup, and \(1-u\gtrsim(m+1)^{-2}\). This works even when the maximizer is at \(u=1\). On the lower interval, the \(m+1+s\) monic root factors have absolute product at most \(a^{m+1+s}\). Thus the adverse/positive ratio is bounded by a constant times
\[
 (m+1)^5\left(\frac{a}{b-a}\right)^{m+1+s}
  \sup_{0\le u\le a}\frac{(u/b)^J C_b(u)^{2t}}{\Lambda_b^K}.
\]
Let \(U_a=a/(b-a)\). If \(U_a\le C_b(a)^2\), the factor from \(s\) can be discarded using \(t\le m-s\). For \(J=\lceil xm\rceil\), \(K=\lceil(c-x)m\rceil\) and \(1<\lambda_0<\Lambda_b\), the exponential base is at most
\[
 U_a\,C_b(u_0)^2\,(\lambda_0u_0/b)^x\,\lambda_0^{-c},
 \qquad x=\frac{2u_0}{\sqrt{(b-u_0)(1-u_0)}} .
\]
Indeed for \(u_0\in(0,a)\), this choice makes \(x\log(u/b)+2\log C_b(u)\) strictly concave with its maximum at \(u_0\). The formulas use only fixed positive geometry. The benefit over a pure monomial window comes from sending some attenuation toward the small-\(u\) region where extrapolation of \(p_{\rm out}\) is worst, and the rest toward the whole lower interval.

## Two exact selections

- **Cutoff ratio \(7/10\).** Take \(a=49/100\), \(b=81/100\), \(u_0=71/375\), \(C_b(u_0)=15\), \(x=71/133\), \(c=4\), and \(\lambda_0=35/8<\Lambda_b=(113+72\sqrt2)/49\). The side condition \(U_a=49/32<C_b(a)^2\) holds. Since \(\lambda_0u_0/b=497/486>1\) and \(x<1\), the base is at most \((69580/864)/(42875/512)<1\). Thus the adverse part is eventually less than half the main integral. The test degree is \(N\le6d+O(1)\).
- **Cutoff ratio \(1/2\).** Take \(a=1/4\), \(b=16/25\), \(u_0=71/800\), \(C_b(u_0)=8\), \(x=142/567\), \(c=9/5\), and \(\lambda_0=8<\Lambda_b=(103+16\sqrt{39})/25\). Here \(U_a=25/39<1\). Use \((71/64)^x\le(1-7x/64)^{-1}=36288/35294\). The base is below one because \((1600/39)(36288/35294)<211/5<8^{9/5}\); the last inequality follows from \((211/160)^5<4\). The test degree is \(N\le(19/5)d+O(1)\).

These explicit rational checks replace a numerical design search.

## Conditioning and statistical consequence

For either selection the remaining high integral is \(\ge e^{-C(m+1)}\|p_2\|_{\infty,[0,1]}^2\), since \(M_I\) controls \(p_{\rm out}\) on \([0,1]\) exponentially, the monic factors are bounded by one there, and the main interval has the stated positive integral. The test sup is \(\le e^{C(m+1)}\|p_2\|_\infty\): on \(I\), divide \(p_2\) by the root factors with lower bound \((b-a)^s\); propagate \(p_{\rm out}\) back by Chebyshev, and bound the window and monic \(R_{m+1}\) on the fixed disk. Thus division by nonzero \(\|p_2\|_\infty\) costs only exponential conditioning. The lower polynomial is then controlled by testing with \(p_1\), using a fixed inner interval of \((0,a)\) with positive \(w_1\), and subtracting the already bounded upper term. These tests depend on the compared models for a deterministic inequality, not additional paid pose locations.

The first two weighted jets are recovered from the three harmonics with polynomial/exponential coefficient cost only. Undo the known aperture DC jets and the same exact phases, sum before centralization, then use the actual positive SPD tensor reserve. When \(N\le C_d d+O(1)\), Stirling gives \(N!\le e^{O(d)}(d!)^{C_d}\). Largest-integer balancing with \(\log d!\le D/(1+C_d)\) gives a deterministic upper \(\delta^{1/(1+C_d)}e^{O(D/\log D)}\). The direct empirical Legendre fit on the **same fixed pose square**, with true incident \(n\) and shrinking polynomial failure, gives an admitted forward comparison \(n^{-1/2+o(1)}\); bounded prior loss off the event gives the stated unconditional RMSE exponents. No optimal choice within the mixed-window family, matching lower, estimated phase, detector dose, data, or optical computation is asserted.
