**Archive status 2026-12-24: independent mathematics and physical-scope reviews PASS in the stated model.** Historical candidate wording retained. No empirical calibration, practical dose or unrestricted converse.

# Complex minor divisibility and compact logarithmic support restriction for the three-slot hard-annular null

**New bounded complex-analytic candidate, pending independent hostile math review.** For the fixed ρ=1/2 hard-annular two-window rank-deficient example, all but finitely many zeros of the actual two-row (columns 1,2) Mellin minor force zeros of full multiplicity in the zeroth-slot transform of an actual three-slot scalar null. After a finite polynomial exceptional factor, the divided function is the Laplace transform of a compact distribution on a log-support interval shorter by ln6 than the original zeroth coefficient's full support hull. We prove the endpoint asymptotics, high common-zero exclusion, entire quotient growth and support conclusion explicitly. This delimits the missing compact correction problem; it neither rules out all 3-slot corrections across [1,4],[5,20] nor constructs one. No higher slots, numerical zeros, data or execution.

## 1. Actual three-slot Mellin setup

Same fixed known ρ=1/2 normalized hard annulus, ℓ=1/4,u=3/4, zero phase, known positive q on [1,20], actual registered square, unit admitted gain, common compact spatial support. Fixed known disjoint selected intervals B1=[1,4], B2=[5,20], actual one union HIT, other HIT, true MISS. Restrict the signed weighted **difference ansatz** to three radial slots \(\widehat{T_x\chi}(k)\sum_{j=0}^2|k|^{2j}f_j(s)\) on selected union, where f_j real compact bounded coefficients; no arbitrary-source expansion assumption. By accepted exact mathematical separation of physical clipped clear sum and cross from actual equality of open 2D union field, both physical scalar component differences vanish (divide common nonzero ray spin factor off isolated zeros and continuity). In original spectral log coordinate \(w=\log s\), \(G_j(p)=\int s^{-p-2j}f_j(s)ds=\int e^{-pw}g_j(w)dw\) entire, actual g_j supported in S=[0,ln4]∪[ln5,ln20]. With \(P(p)=(p+2)(p+4)\), \(V_j=pP(p)G_j/(p+2j)\) (literal polynomial multipliers V0=P G0, V1=p(p+4)G1, V2=p(p+2)G2), their actual Mellin equations after clearing ratios are the previously proved entire identities
\[
\sum_{j=0}^2 L_j(p)V_j(p)=0,\qquad
\sum_{j=0}^2 D_j(p)V_j(p)=0,
\tag{1}
\]
\[
L_j=a_j(p)(1+\rho^{p+2j+2}),\quad
a_0=(p+4)(p+6),\ a_1=(p+1)(p+6),\ a_2=(p+1)(p+3),
\tag{2}
\]
\[
D_j(p)=\int_\ell^u y^{p+2j}[-C'(y)]dy .
\tag{3}
\]
These are exact for physical clipped component difference after Fubini for Re p>0 and entire identity. Define minors \(\Delta_{jk}=L_jD_k-L_kD_j\). Earlier real-zero result shows Δ12 not identically zero; below also follows asymptotically. Cramer's identities where Δ12≠0:
\[
V_1=-\Delta_{02}V_0/\Delta_{12},\qquad
V_2=\Delta_{01}V_0/\Delta_{12}.
\tag{4}
\]
No pointwise kernel ⇒ compact-source inference assumed.

## 2. Uniform endpoint asymptotics of actual cross derivative Mellin transforms

Use distinct variable x=−log y for cross-kernel log coordinate (not original source w). Put a=−log u=ln(4/3), b=−logℓ=ln4, d=−logρ=ln2. Then (3), using actual cross derivative from disk geometry, is Laplace transform of
\[
D_j(p)=\int_a^b e^{-px}h_j(x)dx,\qquad
h_j(x)=\frac4\pie^{-2jx}\sqrt{(u^2-e^{-2x})(e^{-2x}-\ell^2)}.
\tag{5}
\]
It factors \(h_j(x)=\sqrt{(x-a)(b-x)}\,\phi_j(x)\), with \(\phi_j\) holomorphic on some common complex rectangle neighborhood of [a,b] and real positive on the interval: divide under-root product by its two simple zeros and note all other zeros of the exponential factors have imaginary translations by nonzero integer multiples of π; on a sufficiently thin simply connected rectangle quotient nonzero, has holomorphic square root with chosen positive real sign. Factors \(\sqrt{x-a},\sqrt{b-x}\) choose branches agreeing with real positive on interior. Endpoint expansions for sufficiently small x>0 in their complex branch charts:
\[
h_j(a+x)=\kappa_a u^{2j}x^{1/2}(1+O(x)),\qquad
h_j(b-x)=\kappa_b \ell^{2j}x^{1/2}(1+O(x)),
\]
\[
\kappa_a=\frac4\pi u\sqrt{2(u^2-\ell^2)},\qquad
\kappa_b=\frac4\pi \ell\sqrt{2(u^2-\ell^2)}.
\tag{6}
\]
These estimates uniform over j=0,1,2, powers analytic after extracting root. Define for large p in sectors used below
\[
Z_u(p)=\kappa_a\Gamma(3/2)e^{-ap}p^{-3/2},\qquad
Z_\ell(p)=\kappa_b\Gamma(3/2)e^{-bp}(-p)^{-3/2},
\tag{7}
\]
with branch values of the powers by principal arguments in the relevant upper/lower half-plane or positive-real sector (never evaluate both on real cut beyond their sectors).

Here are elementary uniform estimates covering all complex directions. Write p=σ+iτ.

**Grazing sectors \(|\tau|\ge|\sigma|\), \(\tau>0\).** Choose fixed small H>0 so rectangle from a to b and down to imaginary height −H lies inside the above branch neighborhood and endpoint expansions valid on the vertical segments. Deform real segment to the path a→a−iH→b−iH→b. This is allowed by holomorphy inside the rectangle with small arcs replacing the endpoints; for each fixed p those arc integrals vanish as radius→0 since endpoint growth O(root). Entire D_j unchanged. Horizontal segment bound \(C(e^{-a\sigma}+e^{-b\sigma})e^{-H\tau}\). On left vertical set x=a−iv, 0≤v≤H, dz=−i dv. Left leading integral is
\[
e^{-ap}\kappa_a u^{2j}e^{-3\pi i/4}
\int_0^H v^{1/2}e^{-(-ip)v}dv .
\]
Here \(\Re(-ip)=\tau\ge|p|/\sqrt2\), so extending to infinity contributes exponentially small tail, integral Γ(3/2)(−ip)^−3/2; phase product equals p^−3/2 for the chosen principal args p in upper sector. Local expansion error bounded by \(Ce^{-a\sigma}\int_0^H v^{3/2}e^{-\tau v}dv\le Ce^{-a\sigma}|p|^{-5/2}\). On right vertical x=b−iv, oriented v from H to0, endpoint b−x=iv, leading phase \(e^{3\pi i/4}\) times same (−ip)^−3/2 integral gives (−p)^−3/2, and analogous error at b. Therefore uniformly in this sector
\[
D_j(p)=u^{2j}Z_u(p)+\ell^{2j}Z_\ell(p)
 +O\!\left(|p|^{-5/2}(e^{-a\sigma}+e^{-b\sigma})\right).
\tag{8}
\]
Lower grazing sector \(\tau<0\) by conjugation of real density. In both, absolute ratio
\[
|Z_\ell/Z_u|=(\ell/u)^{\sigma+1},
\tag{9}
\]
since \(\kappa_b/\kappa_a=\ell/u\), \(b-a=\log(u/\ell)\), both fractional powers have modulus |p|^-3/2.

**Right sector \(\sigma\ge|\tau|\), large |p|.** Integrate on real interval by x=a+v and split a fixed small v neighborhood from tail. Taylor endpoint expansion (6) plus \(\sigma\ge|p|/\sqrt2\) gives leading Γ(3/2)p^−3/2 with error \(O(e^{-a\sigma}|p|^{-5/2})\) by bounding \(\int v^{3/2}e^{-\sigma v}dv\). Tail and artificial leading extension tail exponentially small in σ (fixed cutoff v>0). Thus \(D_j=u^{2j}Z_u(1+O(1/|p|))\) uniformly in this sector. Analogously for left sector \(-\sigma\ge|\tau|\), use endpoint b, parameter −p with positive real part, obtain \(D_j=\ell^{2j}Z_\ell(1+O(1/|p|))\). These arguments cover even approaching horizontal axes. No unverified all-angle Watson asymptotic.

## 3. Uniform confinement of all large Δ12 zeros and noncancellation at simultaneous minors

As |p|→∞, \(a_j(p)/p^2=1+O(1/|p|)\) uniformly. From (8)–(9) in grazing sectors and single-endpoint estimates in remaining sectors, choose C>0 fixed sufficiently large, and then R sufficiently large, to obtain
\[
|\Delta_{12}(p)|\ge c |p|^{1/2}e^{-a\sigma}\quad
   (\sigma\ge C,\,|p|\ge R),
\qquad
|\Delta_{12}(p)|\ge c |p|^{1/2}e^{-(b+d)\sigma}\quad
   (\sigma\le-C,\,|p|\ge R).
\tag{10}
\]
Indeed on the right normalize by \(p^2Z_u\); unshifted leading coefficient is \(u^4-u^2\ne0\). Corrections are \(O(\rho^C+(\ell/u)^{C+1}+1/|p|)\) from \(\rho^p\) factors, subdominant left-log endpoint and asymptotic errors, hence uniformly small by choice C,R. On left normalize by \(p^2\rho^p Z_\ell\); leading \(\rho^4\ell^4-\rho^6\ell^2=\rho^4\ell^2(\ell^2-\rho^2)\ne0\) (ℓ=.25≠ρ=.5). Corrections small \(O(\rho^C+(u/\ell)^{1-C}+1/|p|)\) from unshifted row, upper-log endpoint subdominance and J estimates. Thus all sufficiently large zeros of Δ12 lie in fixed vertical strip \(|\sigma|<C\). In particular Δ12 nonzero entire. Can increase C to exceed R in later boundary arguments without weakening prior bounds.

Now suppose there were infinitely many simultaneous rank-loss points of both entire rows (all three minors zero). A finite disk contains finitely many Δ12 zeros, so take sequence p_n→∞; by (10) lies in bounded vertical strip, hence |τ_n|→∞ and (8) applies with relative errors O(1/|p_n|). Let θ=ρ²=1/4, v_\ell=ℓ²=1/16,v_u=u²=9/16, and \(\boldsymbol v(x)=(1,x,x^2)\). Write \(z_n=\rho^{p_n+2}\) and \(r_n=Z_\ell(p_n)/Z_u(p_n)\). Both bounded and bounded away from zero on the strip; pass subsequence z_n→z and r_n→r (complex). Normalized exact clear/cross rows converge respectively to
\[
\boldsymbol v(1)+z\boldsymbol v(\theta),\qquad
\boldsymbol v(v_u)+r\boldsymbol v(v_\ell).
\]
Neither vector can be zero for any complex z or r because its two basis vectors are linearly independent. At simultaneous minor zeros exact row rank≤1, so limit vectors proportional. Apply dual linear functional to three components corresponding to polynomial \(Q(x)=(x-v_\ell)(x-v_u)\). It annihilates limiting cross row and therefore \(Q(1)+zQ(\theta)=0\). Here Q(1)=105/256, Q(θ)=−15/256, so z=7. Then
\[
\boldsymbol v(1)+7\boldsymbol v(1/4)
=\frac92\boldsymbol v(9/16)+\frac72\boldsymbol v(1/16),
\]
by the first two components and Q functional (or direct third component). Proportionality forces r=7/9. But \( |\rho^{p_n+2}|\to7\) implies \(\sigma_n\to -2-\log_2 7\). Formula (9) gives
\[
|r|=(1/3)^{-1-\log_2 7}=3^{1+\log_2 7}>3,
\]
contradicting r=7/9. Thus all simultaneous common zeros of the three minors form a finite set. This proof needs only asymptotic complex phases vanished through compact subsequences; no numerical root distribution or phase approximation.

At any zero of Δ12 outside that finite set, at least one of Δ01,Δ02 nonzero, so entire identities (4) force V0 to vanish at that zero with **at least its full multiplicity in Δ12**, not merely once. Consequently all but finitely many zeros of Δ12 divide V0 in the holomorphic sense. This gives an actual infinite-zero divisibility restriction if Δ12 has infinitely many zeros; the next support conclusion follows directly irrespective of invoking any zero-count theorem. We do not need Cartwright zero density or unverified common zero count.

## 4. Entire quotient exponential type and polynomial bounds in fixed strip

Pick finite polynomial Q_exc whose zeros at the finite possible common-minor-zero set have at least the multiplicities of those zeros in Δ12 (or include all low disk zeros, which is finite). Then
\[
W(p)=\frac{Q_{\rm exc}(p)V_0(p)}{\Delta_{12}(p)}
\tag{11}
\]
entire by divisibility. If V0≡0, no covariance transfer anyway; assume nonzero. Numerator F=Q_exc V0 and denominator Δ12 entire of exponential type (polynomial multipliers and Laplace transforms of compact coefficients/densities, fixed exponential shifts). To avoid invoking a general division theorem, prove quotient's exponential type. Define scalar circle mean \(m(r,H)=(2\pi)^{-1}\int\log^+|H(re^{i\theta})|d\theta\). Away from isolated denominator zeros, log^+ of quotient ≤ log^+|F|+log^+1/|Δ| and extends integrably as inequality of these means. Jensen's formula (factor any zero at p=0) gives circle mean of \(\log|\Delta|\) bounded below by a constant for r≥1: central nonzero coefficient log plus zero-at-origin multiplicity log r plus nonnegative interior-zero logs. Thus \(m(r,1/\Delta)\le m(r,\Delta)+C\). Exponential type of F,Δ ⇒ \(m(r,W)=O(r)\). For entire W the subharmonic function log^+|W|, Poisson upper bound on disk radius 2r has kernel ≤3 for |p|≤r, giving log^+ max≤3m(2r,W)=O(r). One may choose radii avoiding isolated zeros in the Jensen calculation or use local integrability. This proves W finite exponential type.

If zeroth log coefficient \(g_0\) compact support hull \([w_-,w_+]\subset[0,\log20]\), its transform satisfies \(|G_0(p)|\le C e^{-w_-\sigma}\) for σ≥0, and ≤\(C e^{-w_+\sigma}\) for σ≤0. Polynomial factors P,Q_exc yield same with fixed polynomial prefactor. Using (10), increasing C once so all p with |\sigma|≥C are in the large-|p| realm, we get
\[
|W(p)|\le C'(1+|p|)^N e^{-A\sigma}\quad(\sigma\ge C),
\qquad
|W(p)|\le C'(1+|p|)^N e^{-B\sigma}\quad(\sigma\le-C),
\tag{12}
\]
where \(A=w_- - a,\ B=w_+-(b+d)\). Absorb denominator power |p|^{1/2} in polynomial bound. On both strip boundary lines σ=±C this is polynomial in |τ|. To get polynomial bound inside strip, divide entire W by \((p-p_0)^N\) (increase integer N if needed), where p0 a fixed real point strictly outside closed strip, so no poles in strip and denominator magnitude ≥c(1+|p|) there. Quotient has bounded vertical boundary values and growth exp(O(|p|)) from entire exponential type. Multiply by \(e^{\epsilon p^2}\), ε>0. On vertical boundary lines multiplier magnitude ≤e^{ε C²}; on horizontal lines τ=±T inside strip it tends to zero as T→∞ since exp(O(T))·exp[ε(C²−T²)]→0 uniformly. Maximum modulus on finite rectangles, send T→∞ then ε↓0, gives bounded quotient throughout strip. Therefore W has polynomial bound there. This gives full growth bound (12) plus polynomial middle, no unproved Phragmén–Lindelöf/infinite-strip growth premise.

## 5. Rigorous compact distribution support of quotient, and remaining gap restriction

If A>B then choose t0=(A+B)/2. By (12) and strip bound, entire \(e^{t_0p}W(p)\) has globally polynomial growth (its exponential real-direction factors decay on both sides outside strip), hence polynomial by Cauchy estimates. On positive real p this tends to zero exponentially, so polynomial zero. Nonzero V0 therefore requires A≤B, equivalently support hull width \(w_+-w_-\ge b+d-a=\log6\).

When A≤B, W is bilateral Laplace transform of a compact distribution \(\mathcal W\) supported in **[A,B]**. Provide direct Fourier/test proof instead of invoking a support theorem. Polynomial bound of W(iτ) defines tempered distribution inverse Fourier \(\mathcal W\) on real w with for any smooth compact test φ
\[
\langle\mathcal W,\phi\rangle=(2\pi)^{-1}\int_\mathbb R W(i\tau)\Phi(i\tau)d\tau,\quad
\Phi(p)=\int \phi(w)e^{pw}dw .
\]
The integral absolute converges by repeated integration by parts in φ (inverse powers of |τ|), and defines inverse distribution Fourier pairing with sign consistent with Laplace e^{-pw}. For test supported w≤A−δ, δ>0, shift contour from Re p=0 to Re p=σ>0 fixed, integrand entire WΦ; horizontal edges vanish as imaginary part tends ±∞ by polynomial W bound on each finite strip and arbitrary inverse powers from smooth compact test. For large σ, (12) and \(|\Phi(p)|\le C_k |p|^{-k}e^{(A-\delta)\sigma}\) by k integrations by parts valid uniformly on that line, give shifted pairing magnitude ≤C e^{-δσ} times at most polynomial in σ (choose k>N+2). Send σ→∞, zero. Test supported w≥B+δ analogous shift negative σ gives zero. Tests supported in complement of [A,B] decompose into these types by smooth cutoff, so support contained [A,B]. Standard compact distributions have entire Laplace transforms (apply to cutoff times e^{-pw}, derivatives in p satisfy locally bounded test seminorms), and Fourier equality on imaginary axis by construction implies this transform is W via identity. Thus support conclusion follows without invoking unproved Paley–Wiener division theorem.

In actual example w_-≥0,w_+≤ln20, so quotient distribution \(\mathcal W\) supported in
\[
[w_- -\log(4/3),\ w_+-\log 8]
\subset [-\log(4/3),\ \log(20/8)] ,
\]
interval width at most
\[
\log20 - [\log8-\log(4/3)]=\log(10/3).
\tag{13}
\]
This is a genuine quantitative support-hull restriction in the log coordinate, from all high complex minors, not mere real moment matching. It is not enough to rule out this two-window experiment (ln20>ln6). A support hull narrower than ln6 would exclude nonzero V0 under these same ρ and ansatz, irrespective of actual detailed gaps.

Finally multiply Cramer equations (4) by Q_exc and use entire W:
\[
Q_{\rm exc} V_0= W\Delta_{12},\quad
Q_{\rm exc} V_1=-W\Delta_{02},\quad
Q_{\rm exc} V_2=W\Delta_{01}.
\]
Each analytic minor is Laplace transform of compact distribution in x supported within J∪(J+d)⊂[a,b+d] by (2),(5), finite constant-coefficient derivative polynomials and real shifts. Product corresponds to convolution with \(\mathcal W\). Left sides are polynomial differential transforms of actual g_j, support inside selected **disconnected** log bands; thus all three corresponding compact cofactor convolutions must vanish identically as distributions on the entire omitted interval (ln4,ln5). Further inverse polynomial divisibility and smoothness/positive lift remain necessary. The hull estimate (13) does not by itself ensure or preclude this simultaneous gap cancellation. We have not proved it, have not produced a full three-slot alias, and do not claim density/necessity beyond this class. No higher-slot escalation.

Independent review requested for contour branch phases/error uniformity, simultaneous zero contradiction, finite-factor entire quotient proof, vertical-strip polynomial bound and explicit Fourier support test. No numerical evaluations or optical execution.

### Addendum: the forced complex-zero family is genuinely infinite

The argument above does not require a zero-count theorem, but Δ12 indeed has infinitely many zeros, and by (10) all sufficiently large ones are nonreal in the bounded vertical strip. If it had only finitely many zeros, divide by their polynomial with multiplicities; the quotient H would be zero-free entire of finite exponential type (outside a large disk finite polynomial division preserves exponential growth, inside compact bounded). On simply connected complex plane H=e^{g} for entire g by integrating H'/H and fixing logarithm at one point. Its real part satisfies Re g=log|H|≤C(1+|p|). The elementary Borel–Carathéodory disk inequality on radii R and 2R, using this upper bound on Re g and fixed g(0), gives sup_|p|≤R |g(p)|=O(1+R). Cauchy estimates then imply g is affine. Thus Δ12 would be polynomial times e^{λ p+c}, whose two limits log|Δ12(x)|/x as x→+∞ and x→−∞ equal the same Re λ. The actual single-endpoint asymptotics in §2 and the nonzero leading coefficients in §3 give those limits respectively −a and −(b+d), distinct since b+d−a=log6>0 (the polynomial powers contribute O(log|x|)/x). Contradiction. This establishes an infinite complex zero set, all but finitely many requiring full divisibility of V0; no numerical roots or exact zero-density estimate.
