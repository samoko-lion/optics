# Fixed finitely many individually known Airy cutoffs: simultaneous annihilators for true aperture moments

**Reviewed scope:** Fixed B and known distinct cutoffs/phases only: actual square iid n^(-1/(4B+2)+o(1)) sufficient, fixed-gap constants and no matching wide-ladder lower or uniform B. Negative Mellin identity only formal evaluation, not observed sample.

**Proposed analytic extension subsequently independently reviewed.** For fixed \(B\ge3\) positive distinct known clear-Airy cutoffs and exactly supplied signed registration, deterministic compact-source aggregate tensor/shear stability on one bounded open square-pose patch is bounded above by a constant times \(\delta^{1/(2B+1)}\exp[O(\log(1/\delta)/\log\log(1/\delta))]\) as a sufficient upper modulus. At the same known true fixed count \(n\), iid randomized poses with both HIT and MISS give a sufficient unconditional RMSE upper \(n^{-1/[2(2B+1)]+o(1)}\). All heterogeneity constants have fixed \(B\), cutoff dynamic range and minimum gap; there is no large-\(B\), closing-gap or hardware claim.

## Model and the physical difference moments

Fix the actual centered detector square, its translated raw HIT probabilities on one fixed open pose patch, unit true incident normalization, and per-band exactly known signed shifts and cutoff values shared between candidate worlds. Let \(a_b=(\kappa_b/\kappa_{\max})^2\in(0,1]\), all distinct, and \(u=|k|^2/\kappa_{\max}^2\). The band-weighted preoptical source measures are compact with uniformly bounded absolute support, arbitrary individual morphology, at most unit mass and unit total admitted mass. The same selected aggregate isotropic intrinsic covariance and positive tensor/shear bracket are required only for the final conversion to shear. Individual band masses may vanish. The real square multiplier is \(W=\widehat{\mathbf1_Q}/|Q|\): the normalized actual Fourier difference is \(F=\sum_b H_b A_b\) with \(A_b=W\Delta G_b^{\rm shifted}\). Thus \(A_b\) is a transform of a compact signed measure, including convolution with a square probability; no square factor is regarded as radial or divided out on a nonzero-frequency region.

Following the two-band sequence identity, restrict each of the degree-\(d\) Taylor polynomials of \(A_b\) to one normalized angular row of order \(l=0,1,2\), with a fixed imaginary factor removed for the odd row. The radial coefficient is \(u^{l/2}p_b(u)\), with \(m=\lfloor(d-l)/2\rfloor\). Let \(w_b(u)=u^l H_b(\kappa_{\max}\sqrt u)\); it has support \([0,a_b]\) and is positive inside. The tested radial moment is \(y_i=\sum_b\int u^i w_b p_b\), corresponding to the disk-bounded ordinary test \(u^i\) times the matching solid harmonic. Its total degree is \(l+2i\). For the unit cutoff,
\[
 I_{i,l}=C_0\Gamma(i+l+3/2)/[(i+l+1)\Gamma(i+l+3)],\qquad
 f_j(z)=\frac{z+l+1}{z+j+l+1}\frac{(z+l+3/2)_j}{(z+l+3)_j}.
\]
The first formula follows by integration by parts of the actual clear-Airy overlap \(H(\sqrt u)\) using derivative \(-2\sqrt{(1-u)/u}/\pi\); the second is \(I_{i+j,l}/I_{i,l}\) at integer \(i\). Let \(D_m(z)=(z+l+2)_m(z+l+3)_m/(m+1)^{2m}\). Both denominator factors are cleared, with multiplicities. Dilation of each radial weight, including its \(u^l\,du\), gives exactly
\[
 S_i=\frac{D_m(i)}{I_{i,l}}y_i
 =\sum_{b=1}^B a_b^i P_b(i),\qquad
 P_b(z)=a_b^{l+1}\sum_{j=0}^m p_{b,j}a_b^j D_m(z) f_j(z),
 \quad \deg P_b\le2m .
\]
On integer \(0\le i\le B(2m+1)-1\) both \(D_m(i)/I_{i,l}\) and its inverse cost at most \(e^{C_B(m+1)}\): the two normalized rising products admit the simple \(m!\) lower and fixed-\(B\) linear-in-\(m\) factor upper, and the moment has at worst an exponential lower from any fixed positive high-band inner interval. No conditioning of a potentially ill-scaled numerical Gram matrix is assumed.

## Annihilator and quantitative inverse

Use \(L=2m+1\), forward shift \(E\), and the nilpotent polynomial difference \(\Delta=E-I\), \(\Delta^L=0\) on degree at most \(2m\). For a target band \(b\), apply all other exponential annihilators:
\[
 a_b^{-i}\Big[\prod_{j\ne b}(E-a_j I)^L S\Big]_i
 =V_b(i),\qquad
 V_b=\prod_{j\ne b}\big[(a_b-a_j)I+a_b\Delta\big]^L P_b .
\]
Indeed, \((E-a_j)^L\) kills \(a_j^iP_j(i)\), all factors commute, and \(E(a_b^i P_b(i))=a_b^{i+1}P_b(i+1)\). Thus \(V_b(i)\) is sampled as a polynomial of degree at most \(2m\) for \(i=0,\ldots,L-1\). The largest required index of \(S\) is \((L-1)+(B-1)L=BL-1\), not \(B^2L\). The coefficient sum of the shift polynomial is at most \(2^{(B-1)L}\), and the division on these indices costs at most \(a_{\min}^{-(L-1)}\).

Each factor inverse on polynomials is
\[
 \big[(a_b-a_j) I+a_b\Delta\big]^{-L}
 = (a_b-a_j)^{-L}
 \sum_{k=0}^{L-1}(-1)^k\binom{L+k-1}{k}
 \left(\frac{a_b}{a_b-a_j}\right)^k\Delta^k.
\]
This follows algebraically modulo \(\Delta^L=0\); negative gaps are allowed because they are fixed and nonzero. Writing \(\rho=\min_{b\ne j}|a_b-a_j|>0\), the sum of absolute coefficients weighted by \(2^k\) for each factor is at most \(L\,2^{3L}\rho^{-2L}\). Multiplying the \(B-1\) truncated polynomials and discarding terms of degree \(\ge L\) cannot increase that product of norms. Therefore evaluating the whole inverse requires \(\Delta^k V_b(i)\) only for \(k\le L-1\), not for \(k\le(B-1)(L-1)\). To bound \(P_b(i)\) for \(i=0,\ldots,m\), obtain all needed \(V_b(i+k)\) up to \(3m\) by interpolation from \(0,\ldots,2m\). The sum of absolute Lagrange coefficients there is at most \(2^{2m}(3m)^{2m}/(2m)!\), and each difference takes at most another factor \(2^k\), already counted. Thus \(\max_{i\le m}|P_b(i)|\le e^{C_{B,a}(m+1)}\max_{i\le BL-1}|y_i|\), with entirely explicit dependence on fixed \(a_{\min}\) and \(\rho\) through the stated finite factors. There are no unobserved moment samples; the extrapolation is solely a bound on a polynomial in the moment index.

Multiplying \(a_b^iP_b(i)\) by \(I_{i,l}/D_m(i)\) now recovers the separate weighted radial moments through index \(m\). To bound \(p_b\), test against itself, expanding the square pairing using its ordinary monomial coefficients, whose sum is at most \(e^{C(m+1)}\|p_b\|_{\infty,[0,1]}\). A fixed inner interval strictly inside \([0,a_b]\) has a positive weight floor, and exponential polynomial norm propagation from this interval gives \(\int w_b p_b^2\ge e^{-C(m+1)}\|p_b\|_{\infty,[0,1]}^2\). Divide by the norm if nonzero. This bounds every angular polynomial, without division by a band mass.

## Factorial cost, shear, and rate comparison

The degree is \(N=l+2(BL-1)\le 2Bd+2B-2\). For actual raw means at sup discrepancy \(\delta\) on the fixed fitting square, the audited fixed-complex-polydisc continuation and Cauchy give ordinary test error \(\delta e^{O(D/\log D)}C^N N!\), \(D=\log(1/\delta)\). Only **after** taking that bound replace the true frequency functions by their degree-\(d\) Taylor approximants. Its separate real-frequency loss for these bounded tests is \(C^{d+1}/(d+1)!\) (fixed \(B\)), not scaled by the derivative factorial. Since \(N!\le(d!)^{2B}e^{O_B(d)}\), choose the maximal integer \(d\) with \(\log(d!)\le D/(2B+1)\); then both errors are \(\exp[-D/(2B+1)+O(D/\log D)]\) after the exponential sequence/jet factors.

Extract the needed finite jets from the \(l=0,1,2\) blocks, undo each known signed phase and the exact \(W(0)=1\) square jets, sum weighted moments, centralize once, and apply the uniformly regular shear map within the original positive aggregate tensor bracket. The likelihood or pose law is unchanged. The audited fixed-square iid Legendre mean fit plus measurable admitted near-fit supplies \(n^{-1/2+o(1)}\) raw mean comparison radius at failure \(n^{-2}\); bounded exceptional loss gives the claimed RMSE upper. This uses true fixed incident n with every HIT and MISS recorded and does not assume an independent point acquisition, absolute detector practicality, or uniform constants beyond this fixed finite class.

For \(B=3\) this sufficient count exponent is \(1/14\), and for \(B=4\) it is \(1/18\). A separate lower for a particular wide fixed tuple is comparable only if its positive weights, common shifted positive support subclass, phases, pose resource and reference observation all agree with a submodel here. An adaptive minimax lower then also bounds the iid experiment. This upper uses full finite Taylor separation with a safe degree budget; it is not a degree-necessity or optimality result and does not preclude a faster aggregate-only residue method. No numerical work, data, optical experiment or external search.

**Optional exact aggregate-only interface, not a rate claim.** In the analytic moment-index function \(S(z)=\sum_b a_b^zP_b(z)\), evaluate at the *negative integer* \(z_j=-l-1-j\), \(0\le j\le m\). At \(j=0\), all \(f_{j'}(z_0)\) with \(j'>0\) vanish and \(D_m(z_0)\ne0\). At \(j=1\), \(D_m\) has a simple zero there, canceled only by \(f_1\)'s simple pole. At \(j\ge2\), \(D_m\) has a double zero there, canceled only by \(f_j\)'s double pole; other \(f_{j'}\) have at most a simple pole at that point. The resulting nonzero common coefficient \(c_{m,l,j}=(D_m f_j)(z_j)\) gives \(S(z_j)=c_{m,l,j}\sum_b p_{b,j}\), since \(a_b^{z_j+l+1+j}=1\). Thus if the phases are common and known, the aggregate low jets can be posed as direct extrapolation to these specified points, without requiring separate band jets as a mathematical target. With general differing known phases, phase-corrected aggregate jets still need relevant separately weighted lower-order jets; the simple sum identity does not remove that. The identity alone yields no stability from fewer nonnegative ordinary moments than the proved annihilator construction. In particular negative Mellin moments are not physically observed and cannot simply be added to the data table or obtained by unrestricted analytic interpolation.

**Independently audited lower cross-reference (not an audit of this upper).** The reported fixed-\(B\) lower in the separate wide-ladder donor and independent receipt, \(\mathrm{RMSE}\ge c n^{-1/(B+3)}\exp[-C\log n/\log\log n]\), is for one family of fixed cutoffs with adjacent squared ratio \(1/(512B^2)\) and entire dynamic range \(\kappa_B/\kappa_1=(512B^2)^{(B-1)/2}\). Its same physical square and true fixed incident adaptive receiver, exact phases, fixed positive band weights and strict common optical-center positivity disks give a submodel of this upper whenever the shared outer class actually admits them. Its identical reference, if any, may not add information through an unequal coupling. In that subset, the exponents remain separated: \(B=3\) lower leading \(1/6\) vs sufficient upper \(1/14\), \(B=4\) \(1/7\) vs \(1/18\). The lower does not apply to every distinct ratio, to bounded dynamic range while \(B\) grows, or to a radial-only/spectrally separable source restriction. The present upper holds for each fixed distinct ladder, with constants depending on the actual ladder.
