> Independent mathematical and physical static PASS, calibrated known hard annulus exact log-target ambiguity under strict cross-width overlap. Opposite strict recovery earlier PASS; equality explicitly unresolved. No run, general nonpolynomial or hardware claim.

# Hard-annular log-row alias throughout the strict cross-support overlap regime

**New exact analytic candidate, independent mathematical and physical review required.** This improves the earlier broad sufficient nonidentifiability guard \(U/L>u/(\rho l)\) to \(U/L>u/l\), by annihilating both actual clear terms separately in the Mellin construction. Together with the separate audited single hidden cross-collar sufficiency \(U/L<u/l\), it would close the **strict** regimes only. Equality remains unresolved by this proof. No numerical optics, degree sweep, data or instrument/finite-dose claim.

## 1. Actual normalized model and target

Use fixed known normalized uniformly illuminated annulus \(D_1-D_\rho,\ 0<\rho<1\), reciprocal outer cutoff \(s\in[L,U]\subset(0,\infty)\), known normalized positive continuous incident density \(q(s)\), unit efficiency, zero chromatic displacement. Put \(l=(1-\rho)/2,\ u=(1+\rho)/2\). Define \(C(y)=A_{1,\rho}(2y)/\pi\) the actual cross overlap and \(H_c\) the actual normalized clear transfer of cutoff one, so
\[
 H_\rho(y)=\frac{H_c(y)+\rho^2H_c(y/\rho)-2C(y)}{1-\rho^2}.
\]
These are the mathematical components of one calibrated physical optical field, **not** additional obtained channels. The conditional source model consists of independently variable unit compact laws with a common strict positive baseline density reserve and support/tensor slack. The observation is the complete true ordinary square HIT/MISS field on an open registered 2D pose patch.

Assume strict cross-support overlap, equivalently absence of the common partial cross collar with strict reversed inequality,
\[
 lU>0,\qquad \boxed{\ U/L>u/l=(1+\rho)/(1-\rho)\ } .
\tag{1}
\]
The extra \(lU>0\) is automatic. We construct actual positive normalized compact spectral source pairs with identical full optical intensity and different log-weighted raw second tensors, hence different normalized selected central covariance for any physical weight proportional to a constant plus a nonzero log (with positive mass and nonnegative values). The reference unit in the log is any fixed \(s_{\rm ref}>0\). If per-color centroids are allowed to vary, including a known zero unweighted aggregate center, the same construction also yields first-vector ambiguity. No first-vector necessity for known per-color source centers.

## 2. The three physical null rows, without a clear shift support penalty

Use Mellin transform \(K^*(p)=\int_0^\infty y^{p-1}K(y)dy\) for actual compact upper-supported transfers, \(\Re p>0\). Write \(H^*=H_c^*\). The actual clear derivative and actual cross derivative give
\[
 H^*(p+2)/H^*(p)=\frac{p(p+1)}{(p+2)(p+4)},\qquad
 D_j(p)=\int_l^u y^{p+2j}[-C'(y)]dy=(p+2j)C^*(p+2j).
\tag{2}
\]
For the first, integrate the clear derivative to get \(H^*(p)=4(\pi p)^{-1}\int_0^1 y^p\sqrt{1-y^2}\,dy\) and use the beta recursion. The second is ordinary integration by parts, since the real physical \(C\) is saturated at \(\rho^2\) below \(l\), partial on \((l,u)\), zero above \(u\); its first derivative is integrable and zero outside \([l,u]\). The \(D_j\) extend entire as compact log-coordinate transforms of finite measures.

Fix precisely the four columns \(j=0,1,2,3\) (no degree selection). Set \(R_j(p)=H^*(p+2j)/H^*(p)\), with \(R_0=1\) and rational recursion from (2). Use common clearing polynomial
\[
 d(p)=(p+2)(p+4)^2(p+6)^2(p+8),\qquad d(0)=9216 .
\]
This clears all \(R_j\) denominators and \(p+2j\) for the cross row \(j\ge1\). Define the three entire rows
\[
 \mathcal A_j^o=dR_j,\qquad
 \mathcal A_j^i=d\,\rho^{2j+2}R_j,\qquad
 \mathcal B_j=d\,\frac{p}{p+2j}D_j(p).
\tag{3}
\]
At \(j=0\) cancel \(p/p=1\). Crucially, the first two rows are ordinary polynomials in \(p\), not polynomials times the Mellin shift \(\rho^p\). The latter factor will multiply the *entire inner row* when verifying actual inner-clear null; thus no support penalty is needed. Requiring nulls of both individual clear terms, though not necessary for the observed annular equality, is a valid stronger sufficient construction. It does not require observing either clear term separately.

For a compact real distribution \(T\) in real log coordinate \(x\), let \(\mathscr L T(p)=\langle T,e^{-p x}\rangle\). Polynomials in \(p\) are transforms of finite distributions supported at zero, and multiplication corresponds to compact convolution. Each \(D_j(p)\) is the transform of the pushforward of \(y^{2j}[-C'(y)]dy\) under \(x=-\log y\), supported in the interval
\[
 J=[-\log u,-\log l].
\]
The polynomial factor of \(\mathcal B_j\) in (3) corresponds to differentiation, retaining this support. Let \(N_j(p)\) be the signed three-row cofactors of the \(3\times4\) matrix (3), specifically \((-1)^j\det\) of the remaining three columns, in row order outer, inner, cross. They satisfy the three algebraic row nulls identically. Every \(N_j\) is the transform of a real compact distribution \(T_j\) supported in \(J\), since each determinant term is the product of two zero-supported polynomial transforms and one cross transform supported in \(J\).

At DC, all columns with \(j\ge1\) vanish to at least first order in \(p\) in every row in (3), whereas \(j=0\) is bounded. Thus \(N_j=O(p^2)\) for all \(j\), and \(N_0=O(p^3)\). Remove the common \(p^2\) **without introducing spectral tails**. Every \(T_j\) has zero total mass and first log moment by \(N_j(0)=N'_j(0)=0\). First take the compact antiderivative \(T_j*\mathbf1_{[0,\infty)}\): it is zero below \(J\), and above \(J\) equals the zero total mass of \(T_j\). Its transform is \(N_j/p\), with zero total mass at \(p=0\) since \(N_j=O(p^2)\). Taking the same compact antiderivative a second time gives a compact distribution \(S_j\) supported in the same \(J\) with transform \(N_j/p^2\). These distribution convolutions are well-defined because the differentiated distribution is compact; the tails argument follows from testing the constant Heaviside away from its breakpoint. The divisions are algebraically removable at \(p=0\), not a division at a physical optical edge.

Now \(|J|=\log(u/l)<\log(U/L)\) by (1). Choose one real translated nonnegative smooth compact unit bump \(\psi\) with narrow support placed so that \(J+\operatorname{supp}\psi\Subset(\log L,\log U)\). With the fixed strict width slack this is possible. Define
\[
 g_j=S_j*\psi,\qquad P_j(p)=\mathscr L g_j(p)=\frac{N_j(p)}{p^2}\mathscr L\psi(p).
\tag{4}
\]
They are actual smooth real bounded signed spectral functions, all interior to the admitted log bracket, not singular conditional shapes. Their transforms obey the three row identities with \(N_j\) replaced by \(P_j\). Since \(N_0=O(p^3)\), \(P_0(0)=0\) and its derivative at zero is the leading \(p^3\) coefficient of \(N_0\) (unit smoothing mass).

## 3. Actual real-frequency equality of all three components

Return to actual \(s\) via
\[
 f_j(s)=s^{2j-1}g_j(\log s),\qquad
 F(s,z)=\sum_{j=0}^3 z^j f_j(s).
\tag{5}
\]
Then \(\int s^{-p-2j}f_j(s)ds=P_j(p)\) exactly, by the real spectral Jacobian \(ds=s\,d\log s\). All \(f_j\) are real smooth compactly supported within \((L,U)\).

For real nonnegative radius \(r\), consider each actual spectral field \(\int H_c(rs)F(s,r^2)ds,\ \int\rho^2H_c(rs/\rho)F(s,r^2)ds,\ \int C(rs)F(s,r^2)ds\). Their Mellin transforms in \(r\), justified by compact \(s\)-range, bounded physical kernels at zero and finite upper support, are respectively
\[
 \sum_jH^*(p+2j)P_j(p),\quad
 \sum_j\rho^{p+2j+2} H^*(p+2j)P_j(p),\quad
 \sum_j C^*(p+2j)P_j(p).
\]
All are zero on \(\Re p>0\): multiply the three row nulls of (3) by \(H^*(p)/d(p)\), \(\rho^p H^*(p)/d(p)\) and \(1/[pd(p)]\), respectively, using (2). These are identities of the **actual** truncated overlap/clear Mellin integrals; the \(\rho^p\) factor is common for the physical inner row. On any vertical line \(p=\sigma+i t,\ \sigma>0\), these are Fourier transforms (sign convention immaterial) of integrable \(e^{\sigma v}Y(e^v)\) functions in \(v=\log r\), so Fourier uniqueness yields \(Y(r)=0\) for every \(r>0\) by continuity and at \(r=0\) by its continuous limit. Consequently
\[
 \int_L^U H_\rho(rs)F(s,r^2)ds=0\quad(r\ge0).
\tag{6}
\]
This is exact complete actual physical equality, not an assigned analytic continuation of an inactive branch or a new spectral-label observation.

## 4. Explicit leading nonzero log target using only three fixed positive disk moments

Let \(x=\rho^2\in(0,1)\). The exact real overlap integrals are
\[
\begin{array}{c|ccc}
 p&2&4&6\\\hline
 H^*(p)&1/8&1/32&5/384\\
 C^*(p)/H^*(p)& x&x(1+x)/2&x(1+3x+x^2)/5 .
\end{array}
\tag{7}
\]
For direct verification, \(A_{1,\rho}\) integrates to \(\pi^2\rho^2\). Its radial second moment integral is \(\pi^2\rho^2(1+\rho^2)/2\), as the difference of two centered independent uniform disks has normalized radial second moment the sum of their radius-squared halves. Its radial fourth moment integral is \(\pi^2\rho^2[(1+\rho^4)/3+\rho^2]\). Indeed each disk has \(E|X|^4=\mathrm{radius}^4/3\), \(E|X|^2=\mathrm{radius}^2/2\); for independent centered radial disks of radii \(1,\rho\), the even cross terms of \(E|X-Y|^4\) are \(2E|X|^2 E|Y|^2+4E(X\cdot Y)^2=\rho^2/2+\rho^2/2=\rho^2\), all odd terms zero. Under polar integration and \(R=2y\), these three unnormalized integrals equal respectively \(8\pi^2 C^*(2),32\pi^2 C^*(4),128\pi^2 C^*(6)\). Taking the equal disk case gives \(H^*\). This establishes (7) without numerical values of any continued kernel.

Because \(H^*(p)\sim1/p\) at DC, or by the explicit rational recurrence, the first-order slopes for columns \(j=1,2,3\) in (3) are \(d(0)H^*(2j)\) times the column vector
\[
 [1,\ x^{j+1},\ C^*(2j)/H^*(2j)]^\top .
\]
Compute the three-column determinant after factoring out these positive constants. Subtract column 1 from columns 2 and 3 and use the \(2\times2\) determinant of differences:
\[
 \det\begin{pmatrix}
 1&1&1\\ x^2&x^3&x^4\\
 x&x(1+x)/2&x(1+3x+x^2)/5
 \end{pmatrix}=\frac{3x^3(1-x)^3}{10}>0.
\tag{8}
\]
For example the differences of the last row are \(-x(1-x)/2\), \(-x(1-x)(x+4)/5\), and those of the middle row are \(-x^2(1-x)\), \(-x^2(1-x)(1+x)\). Their determinant gives (8). Thus for \(N_0\), the positive-sign cofactor in (3), its leading \(p^3\) coefficient is
\[
 \begin{aligned}
 P'_0(0)
 &=d(0)^3\left(\frac18\frac1{32}\frac5{384}\right)\frac{3x^3(1-x)^3}{10}\\
 &=\frac{9216^3}{65536}x^3(1-x)^3
   = 729\cdot 16384\, x^3(1-x)^3>0 .
 \end{aligned}
\tag{9}
\]
The two compact antiderivatives and common unit smoothing/translation have already been included in this derivative. From (5),
\[
 P_0(0)=\int f_0=0,\qquad
 \int \log(s/s_{\rm ref}) f_0(s)ds=-P'_0(0)\ne0 .
\tag{10}
\]
The sign could be reversed by reversing the whole signed vector; nothing depends on that.

In fact the \(1,s,s^3\) DC pairings of this log-null amplitude are all zero. Unweighted pairing from (10), and the linear pairing follows from the nonzero clear linear cusp in the first individually nulled clear row, since (5) has even powers of \(r\). For the cubic pairing expand the real small positive radius first and second individual clear nulls from §3 (divide the inner by \(\rho^2\)). The \(r^3\) coefficients are \(c_3\int s^3f_0+c_1\int s f_1=0\) and \(c_3\rho^{-3}\int s^3f_0+c_1\rho^{-1}\int s f_1=0\), with \(c_1=-4/\pi,\ c_3=2/(3\pi)\). Subtract \(\rho^{-1}\) times the first from the second, obtaining \(\int s^3f_0=0\). No prior cubic identification is assumed in using the separately nulled clear components; their equality is by construction.

## 5. Actual positive compact pair and target scope

Choose smooth centered radial nonnegative unit spatial bump \(\chi\) inside the fixed compact strict positive reserve of a smooth centered radial unit baseline \(p_*(x)\). With \(T=\partial_1^2-\partial_2^2\), define actual conditioned source densities
\[
 u_\pm(s,x)=p_*(x)\pm \epsilon\,q(s)^{-1}
            \sum_{j=0}^3 f_j(s)(-\Delta_x)^j T\chi(x).
\tag{11}
\]
The finitely many spatial derivatives (through order eight), bounded compact interior spectral coefficients and positive \(q\) floor allow one sufficiently small fixed \(\epsilon>0\) to keep both conditional densities positive on the signed support and nonnegative elsewhere in the same fixed compact disk. Their conditional masses are one and their centers zero, by integration by parts and evenness. Their Fourier optical contrast is \(2\epsilon\widehat{T\chi}(k)\) times (6), hence zero everywhere; actual registered square HIT and true MISS are identical at every pose and count. Only \(j=0\) contributes quadratic moments, so the log-weighted raw second tensor difference is \(4\epsilon(\int\log(s/s_{\rm ref}) f_0)\operatorname{diag}(1,-1)\ne0\) by (10). The same gives differing true normalized central covariances for physical log-affine weights of positive mass: add a constant or normalize by the known mass without erasing the log pairing. Selected intrinsic tensor isotropy, where separately admitted with strict support/size reserve, gives different actual normalized stretches by inverse pullback of each entire conditional family. Not individual per-color radiality.

For raw first-vector ambiguity, instead take \(T=\partial_1\) in (11). They are still unit conditional positive compact densities, with identical full actual field. Variable per-color centroids are permitted in this version, and both unweighted incident aggregate centers remain exactly zero by \(\int f_0=0\). The log-weighted vector difference is \(-2\epsilon(\int\log(s/s_{\rm ref}) f_0)e_1\ne0\). If all individual color centers are fixed, all weighted first rows are known, and this first-vector necessity does not apply.

## 6. Strict thresholds, equality boundary, and optional V4 consequence

Combined with the independently audited log sufficiency whenever \(U/L<u/l\) (single all-partial cross collar after recovering the actual hidden summed-clear field), this construction gives exact recovery for strict cross separation and exact ambiguity for strict cross overlap. No claim at \(U/L=u/l\): the support-hull budget (4) has no positive slack to convolve with a genuine smooth bump. The distributions before that step need not be actual bounded densities at their spectral endpoints. We do not assert they have a shorter exact hull or that this limitation is necessary for every other constructive mechanism. Equality requires its own argument.

The result also permits a qualified statement within the explicit four-row span \(V_4=\operatorname{span}\{1,s,s^3,\log(s/s_{\rm ref})\}\) away from cross equality, without any general nonpolynomial classification. In strict cross overlap, the constructed log alias has zero \(1,s,s^3\) DC pairings, so any nonzero log coefficient is obstructed regardless of the clear geometry. If its log coefficient is zero, the already complete polynomial row theorem applies. In strict cross separation the log row is identified; the polynomial theorem says the cubic is identified only at \(\rho U<L\). Thus the strict cross condition governs log, the strict clear condition governs cubic, independently within \(V_4\). In the cross-separated yet clear-shared regimes the prior actual cubic alias directly excludes the cubic combined with identified log/linear/constant rows. These are exact raw moment/positive selected covariance conclusions with the stated centroid guards, not stable finite-photon claims or broader target spaces.

For \(\rho=1/2\), the previous unresolved open interval between ratio 3 and ratio 6 is now covered by this actual log alias; only ratio 3 remains unclassified. No universal band equality result, hardware implementation, practical contrast, or rate is inferred.
