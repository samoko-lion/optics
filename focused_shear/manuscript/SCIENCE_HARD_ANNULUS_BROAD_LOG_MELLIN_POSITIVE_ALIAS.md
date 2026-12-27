> Independent mathematical and physical static PASS within stated actual model/guard. No experiment, numerical run, hardware or all-weight inference.

> Sufficient strict broad-band guard U/L>u/(ρ l), no equality or intermediate classification in this source; later refinement being reviewed. Preserve as separate proof.

# Positive exact log-weight alias for sufficiently broad hard-annular spectra

**New author analytic candidate, independent mathematical/physical review required.** This construction is nonlocal within one bounded spectral bracket, unlike the earlier local Wronskian or paired-interior cubic perturbations. It rules out exact recovery of the genuine logarithmic first/second row for sufficiently broad hard-annular spectra, using only the ordinary actual physical field and compact spatial derivatives through order six. It does not close the intermediate ratio region, modify any frozen illustration, or claim a numerical/finite-photon/instrument result. No numerical optics or code was run.

## 1. Fixed calibrated model and new sufficient broad-band alias condition

Use the same known normalized hard annulus \(D_1-D_\rho\), fixed \(0<\rho<1\), unit efficiency, zero chromatic phase, reciprocal outer cutoff \(s\in[L,U]\subset(0,\infty)\), known normalized positive continuous incident density \(q(s)\). Define \(l=(1-\rho)/2,\ u=(1+\rho)/2\), the actual physical cross overlap \(C(y)=A_{1,\rho}(2y)/\pi\), and the actual physical clear sum
\[
 A(y)=H_c(y)+\rho^2 H_c(y/\rho),\qquad
 H_\rho(y)=\frac{A(y)-2C(y)}{1-\rho^2}.
\tag{1}
\]
The actual cross \(C\) is constant \(\rho^2\) on \([0,l]\), decreases on \([l,u]\), zero on \([u,\infty)\). \(H_c\) is the normalized clear physical OTF of cutoff one. The optical field is the single hard-annular intensity transfer (1), not separately acquired component channels. The spectral source class admits independently variable real unit compact spatial profiles with a common strict positive spatial density reserve and adequate support/tensor slack. The observation is complete ordinary registered square HIT/MISS law on a nonempty open 2D patch.

Assume the strict, explicitly sufficient broad-band guard
\[
 \boxed{\ U/L>\frac{u}{\rho l}=\frac{1+\rho}{\rho(1-\rho)}\ }.
\tag{2}
\]
Then the untagged actual field does **not** identify the log-weighted raw second tensor for weight \(\log(s/s_{\rm ref})\), nor the raw first vector if per-color centroids may vary subject to the known zero unweighted incident aggregate center. For selected nonnegative weights proportional to \(a_0+a_{\log}\log(s/s_{\rm ref})\) with \(a_{\log}\ne0\) and known positive mass, it does not identify the true selected covariance in the broad centered prior. The pair below matches full optical intensity exactly at every pose. This is a sufficient alias guard; it is stronger than merely failing the earlier cross-collar recovery guard \(U/L<u/l\). No statement at equality of (2) or in the intermediate band-size region is made.

## 2. Actual Mellin branches and a compact log-spectral algebra

For a physical transfer \(K=A,C,H_c\), define its Mellin transform \(K^*(p)=\int_0^\infty y^{p-1}K(y)dy\) for \(\Re p>0\). These converge by boundedness at zero and finite upper support. Write \(H^*=H_c^*\). The clear physical derivative gives, by ordinary integration by parts,
\[
 H^*(p)=\frac4{\pi p}\int_0^1 y^p\sqrt{1-y^2}\,dy,\qquad
 \frac{H^*(p+2)}{H^*(p)}=\frac{p(p+1)}{(p+2)(p+4)}.
\tag{3}
\]
The second equality is the beta integral ratio (substitute \(y^2=v\)); equivalently use integration by parts on that beta integral. For \(j=0,1,2\), let \(R_j(p)=H^*(p+2j)/H^*(p)\), using the rational recurrence in (3), with \(R_0=1\). In particular \(R_1=p(p+1)/[(p+2)(p+4)]\) and \(R_2=p(p+1)(p+3)/[(p+4)^2(p+6)]\). The actual summed-clear scaling is
\[
 A^*(p+2j)=(1+\rho^{p+2j+2})H^*(p+2j).
\tag{4}
\]
For the cross branch put
\[
 D_j(p)=\int_l^u y^{p+2j}[-C'(y)]dy=(p+2j)C^*(p+2j),\quad j=0,1,2.
\tag{5}
\]
The homogeneous chord derivative is continuous and bounded through both actual edges (with a square-root vanish), and \(-C'\) is a nonnegative integrable density on \([l,u]\), with total mass \(\rho^2\). The integration by parts in (5) is valid on the displayed right half-plane; \(D_j\) itself extends entire as a compact-log-coordinate Laplace transform. In particular \(D_0(0)=\rho^2\). No formal analytic continuation through physical extinction is used to prove (3)–(5).

For a compact real distribution \(T\) in a real log coordinate \(x\), write \(\mathscr L T(p)=\langle T,e^{-p x}\rangle\). This is the entire bilateral Laplace transform, with \(p\mathscr L T=\mathscr L (D_x T)\); multiplication of entire transforms corresponds to convolution of these compact distributions. Set the common polynomial
\[
 d(p)=(p+2)(p+4)^2(p+6),\qquad d(0)=192
\]
and define two entire transform rows of length three,
\[
 \mathcal A_j(p)=d(p)R_j(p)(1+\rho^{p+2j+2}),\qquad
 \mathcal B_j(p)=d(p)\frac p{p+2j}D_j(p).
\tag{6}
\]
At \(j=0\) use the algebraically canceled factor \(p/p=1\); for \(j=1,2\) all denominators are canceled by \(d\). Thus \(\mathcal A_j\) is a polynomial times a two-point shift sum \(1+\rho^{2j+2}\exp(p\log\rho)\). It is the transform of a finite linear combination of derivatives of two point masses at \(x=0,-\log\rho\). Each \(\mathcal B_j\) is a polynomial times the transform of a finite positive compact log measure: push \((-C'(y))y^{2j}dy\) on \([l,u]\) by \(x=-\log y\). Its distribution support is in \([-\log u,-\log l]\). All transforms and distributions in (6) are real (real values of \(p\) give real transforms).

Take the cofactor null vector of these two transform rows:
\[
 N_0=\mathcal A_1\mathcal B_2-\mathcal A_2\mathcal B_1,\quad
 N_1=\mathcal A_2\mathcal B_0-\mathcal A_0\mathcal B_2,\quad
 N_2=\mathcal A_0\mathcal B_1-\mathcal A_1\mathcal B_0.
\tag{7}
\]
Then \(\sum_j\mathcal A_jN_j=\sum_j\mathcal B_jN_j=0\) identically. By the support convolution just proved, each \(N_j\) is the transform of a real compact finite-order distribution \(T_j\) supported in the common hull
\[
 J=[-\log u,-\log l-\log\rho].
\tag{8}
\]
This is an actual support bound, even if some factors/cancellations improve it.

At \(p=0\), \(\mathcal A_j,\mathcal B_j\) vanish for \(j=1,2\), while \(\mathcal A_0(0)=d(0)(1+\rho^2)\), \(\mathcal B_0(0)=d(0)\rho^2\). Hence every \(N_j(0)=0\), and \(N_0=O(p^2)\). Each \(T_j\) has zero total distribution mass, so its antiderivative \(S_j=T_j*\mathbf 1_{[0,\infty)}\) is compactly supported **in the same hull** \(J\): distribution differentiation gives \(D_x S_j=T_j\); below the hull it is zero, and above the hull it is the constant \(\langle T_j,1\rangle=0\). The causal convolution is well-defined because one factor is compact. Consequently \(\mathscr L S_j=N_j(p)/p\), with the division removable also at DC. This compact antiderivative is the important common factor removal; it does not add unknown tails or any physical endpoint atoms.

By (2), \(\log(U/L)>|J|=\log(u/(\rho l))\). Choose one translated nonnegative real smooth compact unit bump \(\psi\) in \(x\) with support so narrow, and center so positioned, that \(J+\operatorname{supp}\psi\Subset(\log L,\log U)\). Such a choice uses exactly the strict slack in (2). Define ordinary smooth compact densities in log coordinate
\[
 g_j=S_j*\psi,\qquad
 P_j(p)=\mathscr L g_j(p)=[N_j(p)/p]\,\mathscr L\psi(p).
\tag{9}
\]
They are signed real smooth functions, not distributions, bounded and compactly interior to the actual log spectral bracket. Both row identities of (7) hold with \(N_j\) replaced by \(P_j\). Also \(P_0(0)=0\), and \(\mathscr L\psi(0)=1\).

## 3. Exact separate physical clear and cross nulls

Return to the original spectral variable and define actual Lebesgue spectral coefficients
\[
 f_j(s)=s^{2j-1}g_j(\log s),\quad
 F(s,z)=f_0(s)+z f_1(s)+z^2 f_2(s).
\tag{10}
\]
They are real smooth compact on \((L,U)\). The exponent \(2j-1\) is the needed conversion for the spectral Jacobian:
\[
 \int_L^U s^{-p-2j}f_j(s)ds=\int_{\log L}^{\log U}e^{-p x} g_j(x)dx=P_j(p).
\]
For every \(\Re p>0\), Fubini and \(y=rs\) show that the Mellin transforms in \(r\) of the two actual functions \(Y_A(r)=\int_L^U A(rs)F(s,r^2)ds\), \(Y_C(r)=\int_L^U C(rs)F(s,r^2)ds\) are
\[
 \sum_{j=0}^2 A^*(p+2j)P_j(p)=0,\qquad
 \sum_{j=0}^2 C^*(p+2j)P_j(p)=0 .
\tag{11}
\]
The zeros follow from (6)–(9): multiply the \(\mathcal A\)-row identity by \(H^*(p)/d(p)\), and the \(\mathcal B\)-row identity by \(1/[p d(p)]\) on this half-plane, using the exact actual transfers (3)–(5). All \(d\) factors are nonzero there. The use of complex \(p\) introduces no optical imaginary frequency measurements; it is an exact integral identity of real-frequency kernels. Each physical \(Y\) is continuous in \(r\ge0\), bounded at zero, and identically zero past a finite radius because \(s\ge L>0\). Along any fixed vertical line \(p=\sigma+i t,\ \sigma>0\), its Mellin transform is the Fourier transform (up to sign) of \(e^{\sigma v}Y(e^v)\in L^1(\mathbb R,dv)\). Fourier uniqueness thus proves \(Y_A(r)=Y_C(r)=0\) for every \(r>0\), and also \(r=0\) by continuity. Therefore
\[
 \int_L^U H_\rho(rs)F(s,r^2)ds=0
\tag{12}
\]
for every actual real optical radius, separately guaranteeing both true mixed and summed-clear cancellation. This does not assume that two such components are experimentally accessible; matching each is sufficient for the actual single normalized mixture.

## 4. The log row changes, with explicit nonzero scalar

There is no need for large polynomial degree or asymptotic determinant sign. Direct actual disk-overlap moment integrals give
\[
 H^*(2)=1/8,\quad H^*(4)=1/32,\quad
 C^*(2)=\rho^2/8,\quad C^*(4)=\rho^2(1+\rho^2)/64 .
\tag{13}
\]
To verify the last two, for the unnormalized planar convolution \(A_{1,\rho}\), its total integral is the product of the two disk areas, \(\pi^2\rho^2\), and its second radial moment is \(\pi^2\rho^2(1+\rho^2)/2\), by integrating \(|x-y|^2\) over the two centered disks (cross mean zero, each normalized disk's radial moment is radius squared over two). In polar coordinates and the change from physical center separation \(R=2y\), these two integrals are respectively \(8\pi^2 C^*(2)\), \(32\pi^2 C^*(4)\). Taking the equal-disk case gives the two \(H^*\) values. All constants are true physical full disk overlap values, not a branch extrapolation or a numerical integral.

Using the simple-pole clear Mellin residue \(H^*(p)\sim 1/p\) at zero (actual \(H_c(0)=1\)), or directly the rational row in (3), the slopes in (6) for \(j=1,2\) are
\[
 \mathcal A'_j(0)=d(0)(1+\rho^{2j+2})H^*(2j),\qquad
 \mathcal B'_j(0)=d(0)C^*(2j).
\]
Since \(N_0=O(p^2)\) and \(\mathscr L\psi(0)=1\), the derivative of \(P_0\) in (9) is exactly
\[
\begin{aligned}
 P_0'(0)
 &=\mathcal A'_1(0)\mathcal B'_2(0)-\mathcal A'_2(0)\mathcal B'_1(0)\\
 &=\frac{192^2\rho^2}{512}
   [(1+\rho^4)(1+\rho^2)-2(1+\rho^6)]\\
 &=-72\rho^2(1-\rho^2)(1-\rho^4)\ne0 .
\end{aligned}
\tag{14}
\]
This uses the actual sign ordering in (7). Since \(P_0(p)=\int s^{-p} f_0(s)ds\), the scalar log pairing is
\[
 \int_L^U f_0(s)ds=0,\qquad
 \int_L^U \log(s/s_{\rm ref}) f_0(s)ds
   =-P_0'(0)=72\rho^2(1-\rho^2)(1-\rho^4)>0 .
\tag{15}
\]
The reference shift has no effect because \(P_0(0)=0\). The compact bump translation/smoothing leaves (14) unchanged, precisely because the removed first common factor left \(P_0(0)=0\). Also \(\int s f_0=0\) follows from (12), the nonzero physical linear cusp of \(H_\rho\) at zero and the even powers of \(r\) in the other coefficients. No extra knowledge of true centroids is needed for these scalar identities.

## 5. Actual positive normalized compact source pair

Choose a fixed smooth nonnegative centered radial unit bump \(\chi\) inside a strict positive reserve of a fixed smooth centered radial unit baseline \(p_*(x)\) with common compact support. Put \(T=\partial_1^2-\partial_2^2\) for the second-row result and use
\[
 u_\pm(s,x)=p_*(x)\ \pm\ \epsilon\,q(s)^{-1}
          \sum_{j=0}^2 f_j(s)(-\Delta_x)^jT\chi(x).
\tag{16}
\]
The finite derivative order is at most six, coefficient support compactly interior to the known actual band, and \(q\) has a positive floor there. Therefore for sufficiently small fixed \(\epsilon>0\) the actual functions (16) are nonnegative with positive reserve on all signed supports, bounded, normalized at each color, centered at each color and on the same fixed compact disk. No increase of spatial support is required by the Mellin construction. Their complete actual Optical Fourier difference factors as \(2\epsilon\widehat{T\chi}(k)\int H_\rho(|k|s)F(s,|k|^2)ds=0\) by (12). Thus their ordinary true square HIT and pooled actual MISS agree at every pose and at all incidence counts. Any same source-independent reference and common allowed observation policy cannot reveal the difference.

Only the \(j=0\) term changes the quadratic spatial moment, namely \(2\operatorname{diag}(1,-1)\int\chi\) per unit spectral coefficient by compact integration by parts. The log-weighted raw second tensor difference equals \(4\epsilon(\int\log(s/s_{\rm ref}) f_0)\operatorname{diag}(1,-1)\ne0\) by (15). The true selected central covariance also differs for a nonnegative normalized selected weight formed by adding a constant to a nonzero multiple of the log (constants pair to zero). If selected aggregate intrinsic isotropy with strict support/size slack is the physical shear model, the standard determinant-one inverse pullbacks yield two different normalized stretches. There is no claim for per-color radial intrinsic morphology.

For the qualified raw first-vector result, replace \(T\) in (16) by \(\partial_1\). The true per-color centroids may vary; the unweighted incident aggregate centroid remains zero since \(\int f_0=0\). The log-weighted first-vector difference is \(-2\epsilon(\int\log(s/s_{\rm ref})f_0)e_1\ne0\), while actual fields, positive conditional mass and compact support continue to agree. This does not contradict the trivial identification of arbitrary first rows if every color centroid has been independently fixed.

## 6. Exact scope of the new boundary

The new broad sufficient alias condition (2) is stronger than failure of the all-partial cross collar. For instance \(\rho=1/2\) gives log recovery under \(U/L<3\) by the earlier single hidden cross-collar proof, and the present genuine log ambiguity for \(U/L>6\). No result here for \(3\le U/L\le6\), including the endpoints; analogous intermediate interval remains for any fixed \(0<\rho<1\). The extra factor \(1/\rho\) in (2) comes from the literal two-point clear-sum shift support in (6), plus the cross measure width; it is a sufficient support budget of this construction, not a necessary lower bound on the spectral width for log ambiguity.

Within \(V_4=\operatorname{span}\{1,s,s^3,\log(s/s_{\rm ref})\}\), this broad guard makes exactly the \(1,s\) moment rows identifiable in the same broad model. Indeed it implies \(\rho U>L\), and the already independently audited strict-overlap cubic cofactor null kills constants, linear and log rows componentwise at DC while its cubic pairing is nonzero. Hence any \(V_4\) weight having a nonzero cubic component admits that pair. If there is no cubic but a nonzero log component, the present pair has the nonzero log pairing (15), and zero constant/linear pairings. The raw first qualification and nonnegative normalized covariance interpretation are the same as above. This is only an optional consequence within the four specified rows, not a general nonsmooth target-space classification. The complete polynomial result remains unchanged in all regimes. No claim of optimal width, general nonpolynomial classification, practical signal size, matching estimator/rate, or actual instrument transfer.
