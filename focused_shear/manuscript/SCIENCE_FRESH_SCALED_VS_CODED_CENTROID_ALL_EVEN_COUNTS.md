**New recovery-stage document, independently statically audited; not an original historical byte stream.** Fixed admitted finite-mode selected-centroid actual scaled fresh vs exclusive coded law at equal expected hits. Exact strictly lower symmetric-pair risk for fixed fresh at even n, fixed-pair asymptotics, common leading fixed interval minimax RMSE. Actual n/MISS and Blackwell incomparability, not finite-interval risk ranking or optical device.

# Same expected hits, fixed incidents: all-even-n centroid risk

**Exact continuation of the admitted two-arm finite-mode centroid toy.** Keep known zero base, fixed incident spectrum, a bounded calibrated sign response \(Y=\pm R\), actual modulated selectors \(u_0=p,\ u_1=p+\alpha\varphi\), \(\int\varphi d\nu=0,\ \int\varphi^2d\nu>0,\ 0<\alpha\|\varphi\|_\infty<p<1/4\). The coded trial yields its actual exclusive label with Y or true MISS. In the scaled fresh experiment the even total \(n=2m\) is fixed, with m trials in each arm using \(2u_j\); a nonhit is MISS of the designated arm. Source and conditional response are the same in the two designs, and both have expected np retained signal signs and np retained ancillary-base signs. In either design, when a signal sign is retained its conditional signed mean is \(c\theta\), \(c=\alpha/(pR)>0\), for fixed admitted target \(\theta\) in an interval surrounding zero. The signal count K is Binomial(\(m,2p\)) for fixed fresh and Binomial(\(n,p\)) for coded, independent of \(\theta\); conditionally, its signs are iid. All other labels/misses are conditionally ancillary given K, not new turns or duplicate reads. The reference here is an exact known base in this declared model, not a measured independent optical point.

## 1. Exact minimax at a fixed symmetric pair, for all even n

Fix admitted \(\theta=\pm b\), \(b>0\), and let \(0<\delta=cb<1\), \(q=\sqrt{1-\delta^2}\), \(a=\operatorname{atanh}\delta\). Equiprobable priors are least favorable by sign switching, since their posterior mean has equal risks. For k retained signal signs with sum \(S_k\), write their sequence probabilities under the two worlds as \(2^{-k}q^k e^{\pm a S_k}\). The posterior-mean squared risk conditional on \(K=k\) is exactly
\[
 b^2 q^k\,\mathbb E_{\rm fair}\big[\operatorname{sech}(a S_k)\big].
\]
Indeed the pair-prior mixture weights each fair sequence by \(q^k\cosh(a S_k)\), and its posterior variance is \(b^2\operatorname{sech}^2(a S_k)\). This includes k=0.

Use the positive Fourier identity
\[
 \operatorname{sech}(a x)=\int_{\mathbb R}e^{itx}g^{\rm line}_a(t)\,dt,\qquad
 g^{\rm line}_a(t)=\frac1{2a}\operatorname{sech}\frac{\pi t}{2a}.
\]
For completeness integrate \(e^{izu}/\cosh u\) around a horizontal rectangle of height \(i\pi\): vertical terms vanish, the sum of the bottom and reversed top gives the real-line factor \(1+e^{-\pi z}\), and the unique pole \(i\pi/2\) gives \(2\pi e^{-\pi z/2}\). Hence the real-line integral is \(\pi/\cosh(\pi z/2)\); scaling directly proves the identity. Since \(S_k\) is integer, fold this positive probability density to \(g_a(t)=\sum_{\ell\in\mathbb Z}g^{\rm line}_a(t+2\pi\ell)\) on \([-\pi,\pi]\). It is continuous, positive and even by exponential convergence.

Write \(z(t)=1-q\cos t\). Conditional on k, the fair-sign characteristic is \((\cos t)^k\), so the binomial generating functions give the exact minimax squared risks
\[
 \mathcal R_F=b^2\int_{-\pi}^{\pi}g_a(t)[1-2p z(t)]^{m}dt,\qquad
 \mathcal R_C=b^2\int_{-\pi}^{\pi}g_a(t)[1-p z(t)]^{2m}dt .
\]
Because \(p<1/4,\ z(t)\in[1-q,1+q]\), all bases are positive; moreover \([1-pz]^2=1-2p z+p^2 z^2>1-2p z\) everywhere. Hence \(\mathcal R_F<\mathcal R_C\) on every such pair and every even n≥2. For \(z_-=1-q,z_+=1+q\), finite comparison factors are
\[
 \left(1+\frac{p^2 z_-^2}{1-2p z_-}\right)^m
 \le \mathcal R_C/\mathcal R_F
 \le \left(1+\frac{p^2 z_+^2}{1-2p z_+}\right)^m .
\]
The old n=2 formula follows by expanding the binomial average. Code therefore cannot Blackwell-dominate fixed scaled fresh in this finite-mode class. Fresh cannot Blackwell-dominate code either: every fresh histogram probability is a polynomial of degree at most m in the conditional arm-1 positive-sign probability x; coded has the observable event all n signals positive with probability \((p x)^n\). A fixed Markov kernel cannot manufacture its degree over a nonempty admitted open interval. This is full-law incomparability of these stated experiments, **not** a general order of fresh versus coded optics or a risk order for all tasks.

## 2. Fixed-pair asymptotic and finite magnitude

Set \(r_F=1-2p+2p q\), \(r_C=1-p+p q\). Each base has a unique maximum on the circle at 0, with positive quadratic falloff. For fixed pair and p, expansion \(1-\cos t=t^2/2+O(t^4)\) and the usual Gaussian change \(t=y/\sqrt n\) give
\[
 \mathcal R_F\sim b^2 g_a(0)\sqrt{\frac{2\pi r_F}{npq}}\;r_F^{n/2},
 \qquad
 \mathcal R_C\sim b^2 g_a(0)\sqrt{\frac{2\pi r_C}{npq}}\;r_C^{n}.
\]
Off a fixed near-zero neighborhood the base is strictly smaller; in the neighborhood a Gaussian upper bound follows from \(1-\cos t\ge2t^2/\pi^2\) on the whole circle. In particular the ratio has asymptotic \(\sqrt{r_C/r_F}(r_C^2/r_F)^{n/2}\), with \(r_C^2>r_F\). These are **squared-risk** exponents; take square roots for RMSE.

For an elementary finite-magnitude bracket let \(I_j=\int_{-\pi}^{\pi}g_a(t)[r-\lambda(1-\cos t)]^jdt\), with positive base as above. Let \(g_{\min},g_{\max}\) be the actual positive min and max of the explicit folded density. Then
\[
 g_{\min}r^j\min\{\pi,\sqrt{r/(j\lambda)}\}
 \ \le I_j\le\
 g_{\max}r^j\sqrt{\frac{\pi^3 r}{2j\lambda}} .
\]
For the lower, on the displayed interval of that halfwidth use \(1-\cos t\le t^2/2\) and \((1-u)^j\ge1-ju\ge1/2\); for the upper integrate the Gaussian bound over the line. Use \((j,r,\lambda)=(m,r_F,2pq)\) or \((n,r_C,pq)\). For instance \(g_{\min}\ge (2a)^{-1}\operatorname{sech}(\pi^2/(2a))\) and \(g_{\max}\le (2a)^{-1}+(2/a)e^{-\pi^2/(2a)}/(1-e^{-\pi^2/a})\) from the explicit positive exponential tails. These constants are mathematical only.

## 3. Local pairs and the full admitted interval tell a different story

For actual local pairs \(b_n>0\), \(\delta_n=cb_n,\ \sqrt{n}\delta_n\to\ell\in[0,\infty)\), unfold the Fourier integral and set \(t=a_n v\). The fixed probability density in v is \(h(v)=\tfrac12\operatorname{sech}(\pi v/2)\). For each v,
\[
 n[1-\sqrt{1-\delta_n^2}\cos(a_n v)]\to \ell^2(1+v^2)/2.
\]
Both squared risks divided by \(b_n^2\) tend to \(\int h(v)\exp[-p\ell^2(1+v^2)/2]\,dv\). More precisely
\[
 n\,\frac{\mathcal R_C-\mathcal R_F}{b_n^2}
 \ \longrightarrow\
 \frac{p^2\ell^4}{8}\int h(v)(1+v^2)^2
              \exp[-p\ell^2(1+v^2)/2]\,dv .
\]
Use the mean-value identity \(B^m-A^m=m p^2 z^2 \xi^{m-1}\) where \(A=1-2pz,\ B=A+p^2z^2,\ \xi\in[A,B]\). On the unfolded line \(n z\le C(1+v^2)\) when \(n\delta_n^2\) is bounded, by \(1-\cos(a_n v)\le a_n^2v^2/2\); h has exponential tails and \(\xi\le1\). This also proves the dominated limit. Thus fixed-pair exponential improvement does not imply a leading local improvement.

In fact the **worst-case risk over a fixed interval containing an open neighborhood of zero** has the same leading parametric constant in both experiments. Write the sign as \(W=Y/R\). Estimate \(\theta\) by \((npc)^{-1}\sum_{\rm signal}W\) and, on a closed target interval, clip it. Its variance supremum occurs at zero and equals \(1/(npc^2)\) for each design, including zero signal hits. For the lower, the exact total Fisher information of either count-plus-sign experiment is \(n p c^2/(1-c^2\theta^2)\), since K is ancillary, \(\mathbb E K=np\), and the sign gives information \(c^2/(1-c^2\theta^2)\). Take a smooth interior prior supported at width \(n^{-1/4}\) around zero, with finite Fisher information in the rescaled units. Its actual prior information is \(O(n^{1/2})\), and the averaged data information is \(npc^2+O(n^{1/2})\). The integration-by-parts/Cauchy–Schwarz Bayes bound follows by pairing estimation error with the joint prior-and-likelihood score (expectation 1, zero boundary term); it gives MSE at least \(1/[npc^2+O(n^{1/2})]\). Hence both minimax RMSEs are \((npc^2)^{-1/2}(1+o(1))\). No exact finite-interval minimax ordering follows. An uncertain base, unknown acceptance law, replaced incident denominator, different arm response, added informative ancillary data, or new optical channels change the argument. No runs, hardware, dose or read-saving claim.
