<!-- Independent mathematical and physical scope reviews PASS for fixed positive power strict single-cross width, not equality. New proof record. -->

# Every fixed positive-power hard-annular HIT mask admits actual log scalar ambiguity on strict cross overlap: single-hull rational cross-basis construction

**New exact mathematical candidate for independent review.** Fix one known normalized hard-annular pupil 0<ρ<1, positive calibrated [L,S] with L<S, true unit admitted gain, zero chromatic displacement, registered native square, common compact spatial support K with nonempty interior. Broad arbitrary nonnegative unit joint incident probabilities P(ds,dx), unknown marginal spectrum. Actual complete T/O/M mean fields on nonempty open real 2D pose patch, one exclusive same-kernel conditional HIT mask h(s)=(s/S)^β with **any fixed real β>0**, positive residual and true pooled MISS. Write l=(1−ρ)/2,u=(1+ρ)/2. We prove actual full-category positive equal-law pairs with distinct pure incident logarithmic scalar whenever
\[
       \log(S/L) > \log(u/l).\tag{1}
\]
This is a direct proof for every fixed positive power, not extrapolation from integer powers. It strictly improves the prior independently reviewed strict double-cross-hull lower (which required log(S/L)>2log(u/l)). Equality of (1) not claimed. No arbitrary other masks, joint unknown optical parameters, finite-count or covariance/statistical claim. No run.

## 1. Exact physical Mellin and two rational bases

Normalized actual hard-annular optical transfer
\[
 H_\rho(y)=\frac{P_{clip}(y)+\rho²P_{clip}(y/\rho)-2C(y)}{1-\rho²},
\]
with physical clear P_clip, normalized mixed overlap C=ρ² below l, partial on (l,u), zero above u. Its actual partial chord derivative g(y)=−C′(y)=4√((u²−y²)(y²−l²))/(π y) on (l,u), zero elsewhere. Set H^*(p)=∫_0^1 y^{p−1}P_clip(y)dy and C^*(p)=∫_0^u y^{p−1}C(y)dy, initially Re p>0. The accepted literal clear beta recurrence H^*(p+2)/H^*(p)=p(p+1)/[(p+2)(p+4)] gives real rational functions R_j(p)=H^*(p+2j)/H^*(p) for integers j≥0 (multiplied analytic identity), R_0=1. They are regular at p=0 and every positive real p. Since P_clip(0)=1, p H^*(p)→1 as p→0+, so for j≥1 R_j(p)=p r_j(p) with rational r_j regular at zero, r_j(0)=H^*(2j)>0. In particular no used zero-pole issue from H^*(p).

Define entire compact-log transform
\[
 D(p)=\int_l^u y^p g(y)dy,\qquad D_j(p)=D(p+2j).
\]
Physical IBP gives D(p)=p C^*(p) on Re p>0. Put a=l²,b=u²,Q(v)=(b-v)(v-a). Substitution v=y² yields
\[
 D(p)=(2/\pi)\int_a^b v^{p/2-1}\sqrt{Q(v)}dv.
\]
Integrate derivative of v^{p/2} Q(v)^{3/2} across [a,b], both endpoint terms vanish for all p because a>0; Q′=a+b−2v. The resulting exact recurrence is
\[
 (p+6)D(p+4)=(p+3)(a+b)D(p+2)-pabD(p).\tag{2}
\]
Hence real rational functions A_j(p), B_j(p) with initial A_0=1,B_0=0,A_1=0,B_1=1 and shifted (2) yield
\[
 D_j(p)=A_j(p)D(p)+B_j(p)D(p+2).
\]
Denominators arise only from positive shifts p+2j+6. Thus A_j,B_j regular at p=0 and p=β>0; A_j(0)=0 for j≥1 by recurrence induction, and
\[
 B_j(0)=D(2j)/D(2),\qquad D(2)>0.\tag{3}
\]

For a rank proof **only**, use a positive auxiliary low-branch function
\[
 \widetilde g(y)=\frac{4}{\pi y}\sqrt{(u²-y²)(l²-y²)},\quad 0<y<l,
\quad \widetilde D(p)=\int_0^l y^p \widetilde g(y)dy \quad(\Re p>0).
\]
It is not a physical overlap or an observed additional optical response. In v=y², integrating derivative of v^{p/2}(−Q(v))^{3/2} on (0,a) (vanishes at0 when Re p>0, at a by power) yields exactly the same recurrence (2), since −Q and its derivative flip both signs. Thus \(\widetilde D(p+2j)=A_j(p)\widetilde D(p)+B_j(p)\widetilde D(p+2)\) for Re p>0. In particular at **every fixed β>0**, the high and low positive pairs are independent:
\[
 \frac{\widetilde D(\beta+2)}{\widetilde D(\beta)} < l² <
 \frac{D(\beta+2)}{D(\beta)}.
\tag{4}
\]
These are weighted means of y² on disjoint open intervals, finite and positive because β>0. Define auxiliary \(\widetilde C(y)=\int_y^l\widetilde g(v)dv\) on (0,l), zero past l. Positive primitive has \(\widetilde C(y)=(4ul/\pi)\log(1/y)+O(1)\) as y↓0; IBP gives \(\widetilde D(q)=q\widetilde C^*(q)\) for real q>0 (vanishing lower-edge term y^q log y). All rank tools below only use finite positive arguments, not a continuation of the auxiliary low branch to a measured field.

## 2. Algebraic elimination and row matrix

Seek finite Mellin coefficient vector F_j(p) including j=0 and finitely many positive indices to be chosen. Later F_j(p)=∫ s^{−p−2j} f_j(s)ds. We impose stronger separate literal physical outer/inner/cross nulls, and same component nulls with s^β weight, solely sufficient for complete actual tagged plus total null. These components are not separately observed channels.

The clear Mellin rows for untagged are R_j(p), ρ^{2j+2}R_j(p) (common H^*(p) and inner ρ^p factors omitted only from zero equations). The corresponding shifted rows are R_j(p+β), ρ^{2j+2}R_j(p+β), with actual Mellin factor p shift arising when computing the s^β-weighted field. First impose
\[
 F_0(p)=-\sum_{j\ge1}R_j(p) F_j(p).\tag{5}
\]
This exactly enforces untagged outer clear. Let F be remaining positive-index vector. Remaining three clear constraints after elimination are C_i·F=0 with
\[
 \begin{split}
 C_{1j}(p)&=(\rho^{2j+2}-\rho²)r_j(p),\\
 C_{2j}(p)&=R_j(p+\beta)-R_j(p),\\
 C_{3j}(p)&=\rho^{2j+2}R_j(p+\beta)-\rho²R_j(p).
 \end{split}\tag{6}
\]
We divided the untagged inner remainder by its removable factor p, since R_j=p r_j. The others regular at zero without any division. These rational constraints imply the original multiplied rows everywhere regular, hence actual Mellin identities by analytic extension.

The untagged cross multiplied row is p C^*(p+2j)=p D_j(p)/(p+2j) for positive j, entry D(p) for j0. By (5) and recurrence its product with F equals
\[
 p[D(p) a\cdot F +D(p+2) b\cdot F],\qquad
 a_j(p)=A_j(p)/(p+2j)-r_j(p),\quad b_j(p)=B_j(p)/(p+2j).
\tag{7}
\]
Rows a,b here named coefficients, not squared cutoffs. All entries rational regular at0. At p=0 by (3), a_j(0)=−H^*(2j), b_j(0)=C^*(2j)/D(2). The actual p C^*(p) multiplication handles its Mellin pole; p factor in (7) removable and subsequently enforcing inner bracket zero is sufficient.

For tagged cross it is crucial to **keep its own pair of shifted bases** \(D(p+\beta), D(p+\beta+2)\), regardless of whether β is an integer, even or noninteger. The shifted multiplied row is (p+β) C^*(p+β+2j)=(p+β) D_j(p+β)/(p+β+2j), entry D(p+β) at j0. After (5) the row dot product equals
\[
 D(p+\beta)c\cdot F+D(p+\beta+2)d\cdot F,
\]
\[
 c_j(p)=\frac{p+\beta}{p+\beta+2j}A_j(p+\beta)-R_j(p),
\quad d_j(p)=\frac{p+\beta}{p+\beta+2j}B_j(p+\beta).\tag{8}
\]
These rational coefficient rows regular at p=0 because β>0, all denominators positive at p0. We impose c·F=d·F=0 separately, an **algebraic stronger sufficient condition**, not independent physical measurements or a necessary characterization. Consequently construction only needs to cancel untagged cross via literal transform factors as in (7), and need never multiply by a second cross transform from (8).

## 3. Full rank of seven rational rows at zero, every fixed β>0

For j≥1 abbreviate H_j=H^*(2j), H_{j,β}=H^*(2j+β). The four sequences C1,C2,C3,a at p=0 span precisely H_j,ρ^{2j}H_j,H_{j,β},ρ^{2j}H_{j,β}: a=−H_j, C1=(ρ^{2j+2}−ρ²)H_j, C2=H_{j,β}/H^*(β), C3=ρ^{2j+2}H_{j,β}/H^*(β). All changes invertible since H^*(β)>0 and ρ>0. Fifth b=C^*(2j)/D(2).

At zero, R_j(0)=0 for positive j, and tagged c,d satisfy, by recurrence for high and auxiliary low transforms respectively,
\[
 \begin{split}
 D(\beta)c_j(0)+D(\beta+2)d_j(0)&=\beta C^*(2j+\beta),\\
 \widetilde D(\beta)c_j(0)+\widetilde D(\beta+2)d_j(0)&=\beta\widetilde C^*(2j+\beta).
 \end{split}
\]
By (4) the coefficient matrix on c,d is invertible, so the seven-row rank question reduces exactly to linear independence over j≥1 of
\[
 H_j,\ \rho^{2j}H_j,\ H_{j,\beta},\ \rho^{2j}H_{j,\beta},\
 C^*(2j),\ C^*(2j+\beta),\ \widetilde C^*(2j+\beta).\tag{9}
\]
This is moment independence with literal cutoffs, even when two cutoff radii coincide, and does not require a numerical sweep or lower-bound asymptotics.

Indeed write all as moments with common factor y^{2j−1} on (0,1). In the scaled clear terms change variable to y=ρv: ρ^{2j}H_j corresponds to P_clip(y/ρ), and ρ^{2j}H_{j,β} to ρ^−β y^β P_clip(y/ρ), absorb nonzero constant in coefficients. A linear dependence for every positive j means all polynomial moments in y² of finite signed measure y K(y)dy are zero, with
\[
 K(y)=(A+B y^\beta)P_{clip}(y)+(C_1'+D_1'y^\beta)P_{clip}(y/\rho)
       +(E+F'y^\beta)C(y)+G y^\beta\widetilde C(y).
\]
Integrable due to bounded kernels except tildeC logarithm and β>0; polynomial density on compact [0,1] after y² homeomorphism yields K=0 a.e. The literal functions are continuous for y>0 on open subintervals between thresholds, so there equality is pointwise. Because 1>u>max(ρ,l), on (u,1) only positive outer clear survives, forcing A=B=0 (β>0 makes 1,y^β independent). On (max(ρ,l),u), only positive physical partial C survives, forcing E=F′=0. If ρ≠l, the larger of the last two cutoff radii isolates its positive remaining term on a nonempty open interval; kills either both scaled clear coefficients or G, then the other term. If ρ=l (equivalently ρ=1/3), remaining equation on (0,l) is
\[
 (C_1'+D_1'y^\beta)P_{clip}(y/\rho)+G y^\beta\widetilde C(y)=0.
\]
As y↓0, P_clip→1 and y^β tildeC→0 because β>0 and tildeC grows logarithmically. Thus C_1′=0. Divide by y^β to get D_1′P_clip+G tildeC=0; bounded clear and divergent log primitive force G=0 then D_1′=0. All coefficients zero. This proves full (9) rank for **every fixed** β>0; no uniform rank constants as β→0 or ρ varies.

Choose seven distinct positive integer indices whose evaluation vectors are independent: if no finite choice existed, all evaluations would lie in a proper linear subspace, contradicting (9). On these columns let M(p) be the 7×7 rational matrix with row order C1,C2,C3,c,d,a,b. det M(0)≠0, entries regular at0, hence rational inverse regular at zero. This is existential finite exact choice, not an explicit tiny degree claim.

## 4. Single-hull transform solution, genuine logarithmic contrast

Prescribe
\[
 F(p)=M(p)^{-1}(0,0,0,0,0,D(p+2),-D(p))^T
\tag{10}
\]
on positive chosen indices, F0 by (5). Clear3 and tagged cross c,d vanish; untagged cross bracket D(p)D(p+2)+D(p+2)(−D(p))=0 by (7). First clear already zero. Thus all six literal component Mellin rows hold (at first on rational regular domain). **Only the unshifted high transforms D(p),D(p+2) occur in F**, even though the shifted tag rows were used to define M. The low branch appears solely in the rank proof, not in F nor actual response. This is exactly why support width is single hull rather than doubled convolution of two cross transforms.

At p=0, F_j regular and R_j(0)=0 gives F0(0)=0; its derivative is
\[
 F_0'(0)=-\sum_{j\ge1}r_j(0)F_j(0)=a(0)\cdot F(0)=D(2)>0.
\tag{11}
\]
This is the needed nonvanishing prior to any positive lift. Actual Mellin pole H^*(p) at p0 only entered through r_j derivative; actual pole C^*(p)=D(p)/p was multiplied away before untagged elimination; shifted p+β nonzero. No inverse measured row or actual physical pole.

Choose a common real polynomial q(p) clearing every rational scalar coefficient denominator in F_j representations as linear combinations of D(p),D(p+2), including F0. Each rational coefficient regular at p=0, so normalize q(0)=1. Multiplying all transforms by q retains homogeneous identities and (11), removes all rational poles; identities read on regular p then extended analytically as needed. In log variable w=−log y, D(p) is bilateral Laplace transform of actual finite real pushforward g(y)dy supported in single hull
\[
 J=[-\log u,-\log l].
\]
D(p+2) just weights the same density by e^(−2w). Polynomial multipliers in p are finite-order compact distributional derivatives, so every denominator-cleared F_j represents a real compact distribution supported in this same J. No determinant of two cross transforms has entered. No auxiliary low-branch transform used in the constructed distributions.
Under (1) choose common narrow smooth nonnegative unit bump ψ with translation such that J+suppψ lies strictly inside [log L,log S]. Convolve all real compact distributions with this ψ to yield smooth bounded real log functions g_j supported there. Their transforms \(\widehat F_j(p)\) are the previous cleared ones times LTψ(p), an entire common factor with LTψ(0)=1, preserving all zero equations and
\[
 \widehat F_0(0)=0,\qquad \widehat F_0'(0)=D(2)>0 .
\]
Strict reserve necessary for this proof; at exactly width |J| no same compact smoothing is asserted, and raw distribution need not bounded.
Define f_j(s)=s^(2j−1) g_j(log s), real smooth bounded compact interior on (L,S). Then \(\widehat F_j(p)=\int_L^S s^{-p-2j}f_j(s)ds\) by log change of variable. Thus
\[
 \int f_0=0,\qquad
 \int\log(s/s_{ref}) f_0(s)ds=-D(2)\ne0.\tag{12}
\]
The reference constant drops by masszero. This is a true incident scalar pairing; no per-color spin lift.

## 5. Actual literal physical Mellin implication and positive source alias

For any one literal actual clipped component K=P_clip, ρ²P_clip(·/ρ), C, let
\[
 Y_{K}(r)=\int K(rs)\sum_j r^{2j} f_j(s)ds.
\]
Bounded continuous at r≥0, has compact upper radial support. Its Mellin transform on Re p>0 is \(\sum_j K^*(p+2j)\widehat F_j(p)\) by direct Fubini using fixed positive compact band, finite radial polynomial and bounded clipped kernels. This is zero by the three untagged equations (5),(6),(7),(10), multiplying back H^*(p), inner common ρ^p and cross factor 1/p. These identities hold for all positive real p outside finite rational exceptions, then the original Mellin integrals are holomorphic on Re p>0 so vanish there by identity principle. No physical division at a zero of H^* or M. Ordinary Fourier uniqueness along a fixed vertical Mellin line for the L¹ log-radius integrand proves Y_K=0 for all r>0 by continuity, and at r=0 likewise.

For power-weighted actual component \(Y_{K,\beta}(r)=\int s^\beta K(rs)\sum_j r^{2j}f_j(s)ds\), actual Mellin transform is \(\sum_j K^*(p+2j)\widehat F_j(p-\beta)\). For p>β put ζ=p−β, giving exactly the three shifted equations (6),(8),(10) and their common H^*(ζ+β), ρ^(ζ+β), 1/(ζ+β) factors. Same analyticity and Mellin uniqueness on Re p>β imply full zero for every real r≥0. Therefore
\[
 \int H_\rho(rs)\sum_j r^{2j} f_j(s)ds=0,\qquad
 \int s^\beta H_\rho(rs)\sum_j r^{2j} f_j(s)ds=0 \quad(r\ge0).\tag{13}
\]
Explicitly true clipped physical components, separate proof cancellations and not separate measurements, with all radial values and endpoint continuity. This addresses actual arbitrary spatial source by constructing a specific finite positive pair, not asserting arbitrary nulls are such polynomials.

Take χ smooth nonnegative real compact unit bump strictly in int K. Define bounded real compact joint signed density
\[
 v(s,x)=\sum_j f_j(s)(-\Delta_x)^j\chi(x).
\]
Its spectral marginal is f₀(s)ds (integrate Laplacian powers zero). By (12) total mass zero, pure log scalar nonzero. Actual Fourier pre-square perturbation equals χhat(k) times first (13) at r=|k|, and known tag-weighted field equals S^−β χhat(k) times second. Both vanish for all real k. Thus true actual square means total and T identical between plus/minus perturbations; O=total−T and M=1−total unchanged. This is one exhaustive true incident label per photon, not observed component decomposition. All optical inputs and fixed power mask the same between worlds.

Normalize a base P₀=q₀(s)p₀(x)ds dx with q₀ positive continuous on full band and p₀ smooth unit spatial density positive on a neighborhood of suppχ inside K. Compact bounded v on strict positive reserve allows sufficiently small fixed ε>0, true nonnegative unit P^±=(q₀p₀±εv) ds dx. Their complete actual T/O/M law is exactly identical on whole pose domain; true incident logarithmic contrast −2εD(2) nonzero. q₀ is only freely chosen baseline, not independently supplied q. Incident marginal genuinely changes; no conditional mass-fixed spin or negative source state.

## 6. Scoped consequences and audit status

At strict cross separation S/L<u/l, baseline cross-collar already identifies log, regardless of mask; at strict cross overlap (1) **every fixed positive-power mask in this family** fails log scalar despite complete actual labelled laws. Equality remains not determined here. For β=2, true cubic is always identified from actual tagged first odd scalar ∫s h dP=S^−2∫s³dP; for β=3 from actual tagged submeasure mass ∫h=S^−3∫s³dP. Hence in those two fixed designs and under (1), the original target space {1,s,s³,log} loses exactly the log direction (actual pair must preserve already observed cubic/linear/mass). General β statement just log ambiguity, not arbitrary target-space classification. No arbitrary continuously redesigned masks necessity; the earlier measurable deterministic geometric split can recover both in certain moderate bands. No contradiction: different known h. No uniform β limit, equality W=b, hardware, covariance, finite-dose or numerical result.

Antecedents: actual clear beta ratio, actual shifted six Mellin rows, compact transform support and positive unspun lift in prior dual-reviewed wide-double-hull author optics_hard_annulus_one_fixed_positive_power_same_kernel_HIT_mask_wide_cross_double_hull_actual_two_category_log_scalar_alias_six_Mellin_row_cofactor_noncancellation_20261224.md. This proof's new independent steps are two-basis recurrence (2), normalized seven-row moment rank (9), shifted coefficient constraints (8), and single-hull rational construction (10) with nonzero (11). Earlier separately sealed β2-only note contains its own exact specialization, not needed for this direct general proof. Independent hostile math and physical scope review requested before upgrading.
