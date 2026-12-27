# Every fixed integer polynomial radial pupil \(A_m=(1-r^2)^m_+\): exact joint uniqueness for singular spatial variation, and one finite-spatial-atomic truth versus broad competitor

**New exact general integer-order theorem.** For every fixed known integer \(m\ge1\), the normalized compact radial polynomial pupil amplitude \(A_m(\xi)=(1-|\xi|^2)^m_+\) under its known calibrated positive cutoff dilation, true ordinary full square HIT/MISS exact means on an open real 2D pose patch identify the entire unknown spectral/spatial joint probability whenever the spatial marginal of its signed difference's total variation is singular. In addition, a single positive true world's integrated spatial marginal supported on any **finite** set of unknown points forces arbitrary broad positive equal-law competitors onto that same finite set, even with arbitrary unknown dependent spectra at each spatial atom. This gives full unknown joint uniqueness against broad compact competitors in that finite-spatial-support case. Proof uses exact weighted lens integral, untruncated polynomial central even part with alternating strictly nonzero coefficients by integration by parts, a native exterior Stieltjes/log reconstruction proving every negative Laurent coefficient nonzero for all m, descending all-angle AC elimination, and a separate nonnegative holomorphic spatial polynomial test for finite atoms. It does not establish one arbitrary singular positive world versus broad comparator for all m, countable spatial support beyond earlier special cases, arbitrary continuous/apodized/complex pupils, finite counts, stability, or experiment.

## 1. Fixed actual optical experiment and unknown joint law

Fix one integer \(m\ge1\), known literal radial amplitude \(A_m(\xi)=(1-|\xi|^2)^m\) for \(|\xi|\le1\), zero outside, energy \(E_m=\pi/(2m+1)>0\). This is a real nonnegative pupil, vanishing at edge (not a finite disk-step amplitude, not smoothed transfer approximation). Its normalized incoherent intensity nonnegative unit PSF, true optical transfer normalized autocorrelation H_m of that pupil with displacement length 2y. Known fixed shape under calibrated reciprocal outer cutoff \(s\in[L,S]\subset(0,\infty)\), positive compact bracket, unit admitted gain and zero chromatic shift, fixed registered square with positive finite area, known common compact spatial disk \(K_R\), finite R>0. True unknown incident joint probability \(P(ds,dx)\) on \(\mathcal K=[L,S]\times K_R\), arbitrary spectral marginal including atoms, not known common q or per-color flux. Actual ordinary one HIT or pooled MISS each true incident. Compare \(P^+,P^-\) with complete exact actual registered-square mean equality on a nonempty open real 2D pose patch. Put \(\Delta=P^+-P^-\), finite signed joint TV \(D\le2\); \(\mu_f(E)=\int_{[L,S]\times E} f(s)d\Delta(s,x)\), in particular \(\mu_\beta\) for \(s^\beta\), \(\mu_{2r,\log}\) for \(s^{2r}\log s\), \(\mu_0\) unweighted. Fourier convention \(e^{-ik\cdot x}\); \(\Delta_x\) spatial Laplacian, distinct from signed Δ.

Physical radial H_m(y) supported \(0\le y\le1\), continuous, |H_m|≤1 by normalized autocorrelation Cauchy–Schwarz and strictly positive for \(0\le y<1\) because both positive pupil factors on the nonempty open overlap of disk interiors. Actual pre-square real difference
\(F(k)=\int H_m(s|k|)e^{-ik\cdot x}d\Delta\) bounded compact-frequency support |k|≤1/L. Actual square mean integrable by unit PSF and finite aperture, real analytic by this frequency support. Equality on actual real open 2D patch gives equality everywhere; known nonzero square factor near DC gives F=0 near zero. No independently measured Fourier/complex field, only actual normalized probability means.

## 2. Exact weighted lens formula and native even polynomial

Write \(p_m(x)=(1-|x|^2)^m\) as the **untruncated real polynomial** on plane (its product under actual overlap equals the pupil). Actual correlation integral for \(0\le y<1\) use midpoint coordinate \((u,v)\) relative to disk centers at ±y e1. Symmetry u→−u, for u≥0 write t=u+y∈[y,1], \(|v|\le \sqrt{1-t^2}\). Two pupil factors \(p_m(t,v)\,p_m(t-2y,v)\). Thus
\[
 H_m(y)=\frac2{E_m}\int_y^1\int_{-\sqrt{1-t^2}}^{\sqrt{1-t^2}}
                     p_m(t,v)p_m(t-2y,v)\,dv\,dt.
\tag{1}
\]
This is actual weighted overlap, not sharp edge disk substitute. Let \(a^2=1-t^2\); product
\((a^2-v^2)^m[(a^2-v^2)+4y(t-y)]^m\).
Expand second kth term, integrate \((a^2-v^2)^{2m-k}\) in v:
\[
 H_m(y)=\sum_{k=0}^m\sum_{\ell=0}^k C_{k,\ell}
                y^{2k-\ell} I_{k,\ell}(y),\qquad
 I_{k,\ell}(y)=\int_y^1 t^\ell(1-t^2)^{2m-k+1/2}\,dt,
\tag{2}
\]
\[
 C_{k,\ell}=\frac2{E_m}\binom mk 4^k
       {\rm B}(1/2,2m-k+1)\binom k\ell(-1)^{k-\ell}.
\]
Here B is ordinary Euler beta of the vertical integral after v=a u; exponent \(2m-k+1/2>0\). The finite sum (2) gives a genuine native analytic germ around zero, rooted at active positive square root; lower-bound primitive analytic there despite real endpoint t=1 where integrable. At real negative small y this is native analytic extension, not physical negative clipping (actual radial multiplier uses |t|).

For positive small real y, use the same native formula (1) at −y; in it change horizontal t↦−t and use p_m even in first coordinate. The resulting \(H_{m,\rm nat}(-y)\) is the complementary t∈[-1,y] integral of the **same untruncated** product \(p_m(t,v)p_m(t-2y,v)\) over each first-disk vertical slice. Hence the exact even native part is the polynomial (denote its argument w=y²)
\[
 \frac{H_{m,\rm nat}(y)+H_{m,\rm nat}(-y)}2
       =Q_m(y^2)
       =\frac1{E_m}\int_{|\xi|\le1}p_m(\xi)p_m(\xi-2y e_1)d\xi .
\tag{3}
\]
The second factor polynomial not clipped in this *derived native even part only*. This is not the actual optical overlap evaluated beyond its physical support. Expand the polynomial in y; odd derivatives integrate zero by reflection of first coordinate, and degree≤2m. For \(0\le r\le m\), its coefficient at \(y^{2r}\) is
\[
 \frac{2^{2r}}{(2r)! E_m}\int_{D_1}p_m(\xi)\partial_{e_1}^{\,2r}p_m(\xi)d\xi
   =(-1)^r q_{m,r},\quad
 q_{m,r}=\frac{2^{2r}}{(2r)!E_m}\int_{D_1}|\partial_{e_1}^{\,r}p_m(\xi)|^2d\xi>0 .
\tag{4}
\]
For r integrations by parts all boundary terms vanish: successive first factor derivatives of orders 0,...,r−1<m vanish on unit circle from multiplicity m of \(1-|\xi|^2\); directional integration by parts on smooth disk. Derivative order r not identically zero (e.g. restriction along e1 has degree2m). q_{m,0}=1 by energy normalization. Thus
\[
 Q_m(w)=\sum_{r=0}^m(-1)^r q_{m,r} w^r
\tag{5}
\]
with every indicated coefficient nonzero and sign exact. This agrees with the separately derived explicit Beta q_{m,r} forward coefficients (Instrument); (4) suffices here without evaluating factorial constants.

## 3. Actual signed parity rows and initial descending AC elimination

For any real unit e define entire source factors \(G_f(z)=\int f(s)e^{-iz e\cdot x}d\Delta\) for bounded weights f. The true small positive and negative radial intervals with all s positive compact active give native analytic germs
\(\int H_{m,\rm nat}(\pm s z)e^{-iz e\cdot x}d\Delta=0\) near0 by actual F=0 on their respective real intervals and identity. Both use the same actual finite source measure and signed z, no conjugation. Average with (3),(5) gives exact entire parity
\[
 \sum_{r=0}^m (-1)^r q_{m,r} z^{2r}G_{2r}(z)=0
\tag{6}
\]
every direction. Thus all-angle real Fourier also gives distribution identity
\[
               \sum_{r=0}^m q_{m,r}\Delta_x^r\mu_{2r}=0 .
\tag{7}
\]
Sign is correct because transform of \(\Delta_x^r\) is \((-1)^r|k|^{2r}\). Unlike finite disk steps, average is a differential row, not direct recovered total spatial marginal. At this stage no common Q equality or known weighted spectral mass.

For the main singular-variation theorem assume now \(\lambda(E)=|\Delta|([L,S]\times E)\) singular w.r.t. planar area. Every bounded weighted spatial marginal is singular by domination in variation by \(\|f\|_\infty\lambda\). Take real z=t≥1 in (6), highest r=m coefficient nonzero by (4), lower terms grow at most \(O(t^{2m-2})\) from compact spectral bound and finite TV. Thus \(\widehat\mu_{2m}(te)=O(t^{-2})\) uniformly all e. Low frequencies bounded by TV, so μ_{2m} has \(H^q(\mathbb R^2)\) density for all 0≤q<1 by Plancherel (integrate \((1+|k|^2)^q(1+|k|^2)^{-2}\) in 2D). AC plus singular gives zero. Descend r=m−1,...,1 in same actual identity removing each higher zero marginal: every q_{m,r}>0 and next remaining lower order gap two, so same all-angle AC ⇒ singular zero. Finally r=0 gives μ0=0 directly. Hence under this premise
\[
 \mu_{2r}=0\quad(0\le r\le m).
\tag{8}
\]
No spectral density or uniform high-degree conditioning used. We now require all exterior inverse-power weights for full joint identification. The Stieltjes reconstruction below avoids delicate direct high-order binomial coefficient cancellations.

## 4. Native upper/lower branches, exterior reality, and exact jump calculation in w=z²

For fixed e, the positive-germ integral continues to the common upper half-plane as
\[
 \int H_+(s z)e^{-iz e\cdot x}d\Delta=0,\qquad \Im z>0,
\tag{9}
\]
where \(H_+\) is the genuine upper native branch of (2). Precisely each \(I_{k,\ell,+}\) primitive with derivative \(-z^\ell(1-z^2)^{2m-k+1/2}\) and anchor matching the active real overlap, roots ±1 on real boundary, square root chosen positive at0. Upper half-plane simply connected. Every s>0 maps this domain into itself, compact s and x and finite measure give local holomorphic integration; actual zero native germ implies (9). Lower branch \(H_-(z)=\overline{H_+(\bar z)}\) concerns optical function alone, no source conjugation. On real active \(0<t<1\), both boundary values equal actual H_m(t). For real exterior \(t>1\), the upper root is \(-i\sqrt{t^2-1}\); each \((1-t^2)^{2m-k+1/2}\) then purely imaginary (integer exponent times root). The primitive \(I_{k,\ell,+}\) has continuous value exactly zero at t=1 from its \(\int_y^1\) actual anchor, integrand vanishing there. Therefore its upper boundary value beyond1 is purely imaginary by integration of that imaginary derivative from1. Multiplication by the real coefficients and powers of t in (2) preserves this property: \(H_+(t+i0)\) purely imaginary at t>1. Lower is its conjugate, so opposite value; actual clipped H=0 there. Both boundary lips continuous at1 (primitive anchored zero and all terms bounded). Thus compact physical reality/upper/lower relation exactly
\[
 H_+(t+i0)+H_-(t-i0)=2H_m(t)\quad(t>0).
\tag{10}
\]
Here H_m on right is literal clipped physical overlap, so no use of noncentral native exterior as actual transfer.

The central even identity (3) extends also in optical branch form independently of source:
\[
 H_+(-z)+H_-(z)=2Q_m(z^2)\quad(\Im z<0).
\tag{11}
\]
Indeed for small z lower, −z upper, both are their same native near-zero analytic H, giving this by true even analytic parity; both sides holomorphic over connected lower half-plane, so identity extends. In particular use it on imaginary-axis pair \(z=-i\sqrt r\). This is a branch reflection identity, not asserting physically signed y negative analytic values.

Introduce w complex off the real axis. Use principal square root \(\sqrt w\) with positive real part away negative real cut, and define
\[
 A(w)=\begin{cases}
 H_+(\sqrt w),&\Im w>0,\\
 -H_-(\sqrt w),&\Im w<0.
 \end{cases}
\]
For positive real t, its upper-minus-lower jump is \(2H_m(\sqrt t)\) by (10), zero beyond1. For negative real t=−r²<0, upper √ gives +ir, lower gives −ir; by (11) its upper-minus-lower jump \(H_+(ir)+H_-(-ir)=2Q_m(t)\). All boundary statements continuous away the indicated endpoints/cuts. Principal Log w has jump 2πi on the negative axis, no jump on positive. Define
\[
 B(w)=A(w)+\frac{i}{\pi}Q_m(w)\operatorname{Log}w .
\tag{12}
\]
The log correction has negative-axis jump −2Q_m, cancels A's entire negative-axis jump; thus B has only positive cut jump \(2H_m(\sqrt t)\) on (0,1), zero on (1,∞). This calculation tracks both sheets and actual physical saturation/cutoff, not arbitrary branch assignments.

## 5. Exact Stieltjes representation and nonzero exterior inverse weights for all m

Put \(h(v)=H_m(\sqrt v)\) on [0,1]. It is bounded and 1/2-Hölder: for m≥1 actual amplitude \(A_m\) globally Lipschitz compact (at boundary continuous with bounded interior gradient), so translation autocorrelation H_m(y) Lipschitz by integrating \(|A_m(\xi+2ye)-A_m(\xi+2y'e)|\le C|y-y'|\) times integrable A_m. Compose with sqrt. The Cauchy function
\[
 C(w)=\frac{i}{\pi}\int_0^1\frac{h(v)}{w-v}dv
\tag{13}
\]
is holomorphic off [0,1], with upper-minus-lower jump \(2h(t)\) at t∈(0,1). For explicit sign and continuity, split \(h(v)=h(t)+(h(v)-h(t))\). Constant term integral upper/lower difference \(-2\pi i h(t)\) from \(\int_0^1(w-v)^{-1}dv\), times i/π gives +2h(t). The remaining integral has equal limits by Hölder and dominated near-t integrability, uniformly on interior compact intervals (split small local neighborhood and tail to verify continuity). Thus B−C extends holomorphically through all real intervals excluding 0 and1 by equality of continuous boundary lips and Morera.

Endpoints removable: H_+ and H_- bounded near z=0 (native active) and z=1 (primitive finite at branchpoint), so A bounded near corresponding w endpoints in its two half-plane pieces. Q polynomial times Log w contributes at most logarithmic near0, bounded near1. The Cauchy integral (13) at worse logarithmic near either endpoint, uniformly approaching from either half-plane: choose t=real-part w clamped to [0,1], split h(v)-h(t) and constant. The first integral magnitude uniformly bounded \(\int |v-t|^{1/2}/|w-v|\,dv\le C\), since \(|w-v|\ge |v-t|\) for clamped t. The second is bounded by constant times \(1+|\log|w||+|\log|w-1||\) with bounded arguments. These estimates extend to the glued analytic function by continuity. Thus B−C holomorphic punctured neighborhoods with at most O(1+|log r|) growth, no pole or essential part (Cauchy negative Laurent estimates \(O(r^j\log(1/r))\to0\)); both punctures removable. No fake cancellation assumption at cut endpoints.

Polynomial growth at infinity: from each term of native (2), integrate its primitive along a bounded-angle upper exterior path from a fixed interior upper point to z, length O(|z|), using integrand bound O(|z|^{\ell+4m-2k+1}); yields \(I_{k,\ell,+}=O(|z|^{\ell+4m-2k+2})\). More explicitly first go radially up the imaginary axis to |z| and then along upper semicircle to z, both avoiding roots on boundary, same uniform bound on the arc and radial segment. Multiplication by \(z^{2k-\ell}\) gives total \(H_+(z)=O(|z|^{4m+2})\) uniform upper exterior, lower by conjugacy and boundary continuity. Thus A(w)=O(|w|^{2m+1}); the Q(w) Log w term O(|w|^m log|w|) lower order; C(w)=O(1/|w|) on |w|>2. After all seams glued, B−C is entire of growth O(|w|^{2m+1}), hence polynomial \(R_m(w)\) of degree≤2m+1 by Cauchy estimates at arbitrarily large radius. This establishes the exact exterior representation; for upper right z and its positive real upper boundary, w=z² (principal Log w=2 Log z there):
\[
 \boxed{H_+(z)=R_m(z^2)-\frac{2i}{\pi}Q_m(z^2)\operatorname{Log}z+
                \sum_{n\ge1}p_{m,n}z^{-2n},\qquad
 p_{m,n}=\frac{i}{\pi}\int_0^1v^{n-1}H_m(\sqrt v)dv.}
\tag{14}
\]
Series only specified here for |z|>1 in that upper-right exterior/boundary, from geometric expansion of (13) uniform on any fixed radius strictly above1. Physical H positive on 0≤y<1 and ≤1 by normalized autocorrelation, so every \(p_{m,n}\ne0\), pure positive imaginary, \(|p_{m,n}|\le1/(\pi n)\). This nonzero all-n guard is now exact for every fixed integer m; no fragile cancellation of binomial tail terms. Neither the polynomial nor log terms interpreted as actual nonzero extinct response.

Optional high polynomial signs, independently suggested by Redteam and verified: although not needed for induction (skip any zero R_m coefficients), all the high powers are in fact nonzero. In unexpanded k-form of (2) with positive weights \(C_k=\frac2{E_m}\binom mk 4^k{\rm B}(1/2,2m-k+1)\),
\[
 H_+(z)=\sum_{k=0}^m C_k z^k
           \int_z^1 (t-z)^k(1-t^2)^{\alpha_k}dt,\quad
 \alpha_k=2m-k+1/2 .
\]
Evaluate z=iT,T→∞, splitting integration into \(\int_0^1-\int_0^{iT}\). The first part polynomial in iT of degree≤2m. On lower integral substitute \(t=iT v\), \(z^k(t-z)^k dt=i T^{2k+1}(1-v)^k dv\), root native positive on imaginary path. Thus lower contribution to H_+(iT) is
\[
 -i T^{4m+2}\sum_k C_k
                   \int_0^1 (1-v)^k (v^2+T^{-2})^{\alpha_k}dv .
\]
In u=T^-2 each integral C^m at u=0 from right: \(\alpha_k-r\ge1/2\) for r≤m, dominated derivatives through m. Taylor coefficients through order m are strictly positive \(\binom{\alpha_k}r\int_0^1(1-v)^k v^{2\alpha_k-2r}dv\); remainder \(o(u^m)\). Compare to (12)–(14) at upper approach w=-T² (Log w=2log T+iπ): correction terms O(T^{2m}log T) and Stieltjes O(T^-2), lower than \(T^{2m+2}\). Thus coefficient of \(w^{2m+1-r}\) in \(R_m(w)\) equals \(i(-1)^r\) times a strictly positive sum for \(r=0,\ldots,m\). This independently verifies high polynomial signs (e.g. m=1 leading \(8i/(3\pi)z^6\), \( -12i/\pi z^4\)); the main induction below need not rely on this extra coefficient calculation.

## 6. All-angle exterior induction gives exact full joint from singular variation

Write \(R_m(w)=\sum_{j=0}^{2m+1} b_j w^j\). Substitute (14) into genuine zero native upper (9) and take its positive real upper boundary \(t\ge\max(2,2/L)\), so every st>1 and uniform absolute exterior tails. Same actual compact signed joint Δ, real source factor bounded. Use \(\operatorname{Log}(s t)=\log s+\log t\); the entire \(\log t\) term multiplies exact parity (6), cancels even before singularity premise. Thus all real unit e, t sufficiently large,
\[
 0=\sum_{j=0}^{2m+1}b_j t^{2j}\widehat\mu_{2j}(te)
 -\frac{2i}{\pi}\sum_{r=0}^m(-1)^r q_{m,r}t^{2r}
                        \widehat\mu_{2r,\log}(te)
 +\sum_{n\ge1}p_{m,n}t^{-2n}\widehat\mu_{-2n}(te),
\tag{15}
\]
where \(\mu_{2r,\log}\) weight \(s^{2r}\log s\) (reference-unit log changes only a pure parity combination). Compact positive s gives all fixed positive/log weight TVs finite, inverse TVs \(\le D L^{-2n}\); bounded p_{m,n} gives geometric tail uniformly all directions. This is actual joint-source Fourier constraint, not additional measured exterior values.

Under the singular projected variation premise, pure rows through 2m already zero by (8). For the high polynomial terms j≥m+1, consider highest remaining nonzero b_j (indeed all those nonzero by optional imaginary-ray proof; any zero could simply be omitted). Divide (15) by \(t^{2j}\) after previously eliminated higher terms: all remaining polynomial/log terms of degree≤2j−2, finite TV, inverse tail bounded. Thus \(\widehat\mu_{2j}=O(t^{-2})\) uniformly all e. All-angle L² density, singular ⇒0. Descend through all nonzero high polynomial terms. Pure terms ≤m zero already. Now highest log-weight r=m, coefficient \(-2i/\pi(-1)^m q_{m,m}\ne0\); divide by \(t^{2m}\), lower log weights or inverse tail gives O(t^-2) and AC forces μ_{2m,log}=0. Descend r=m−1,...,0; at r=0 remaining negative tail O(t^-2). Every log-weight zero. Pure negative Laurent series remains, every \(p_{m,n}\ne0\) by physical moment formula (14). For each fixed integer n≥1 after earlier inverse weights gone,
\[
 |\widehat\mu_{-2n}(te)|\le
 D L^{-2n}|p_{m,n}|^{-1}\sum_{j\ge1}|p_{m,n+j}|(Lt)^{-2j}
            =O_n(t^{-2}).
\]
All-angle AC and singularity again force zero. Thus every \(\mu_{-2n}=0\), n≥0 including μ0. No uniform high order bounds needed. Polynomials in \(s^{-2}\) form a unital separating algebra on positive compact [L,S], uniformly dense in continuous tests; products with continuous spatial tests uniformly dense on compact joint domain. Therefore finite signed Δ=0 by joint measure test uniqueness. This is **full unknown joint exact law identification whenever spatial marginal of joint total variation singular** for every fixed integer m≥1. Includes both compared integrated spatial marginals singular on possibly different unknown planar null supports. It does not yet derive that premise from an arbitrary single singular positive truth.

## 7. Separate all-m finite spatial support theorem: positive polynomial differential test forces arbitrary competitor support

Now assume instead only the positive true \(P^+\)'s integrated spatial marginal supported on a finite unknown set of points \(N=\{x_1,\ldots,x_M\}\subset K_R\), any finite M≥1. Spectral distribution arbitrary at each point, may be continuous or atomic and correlated across these point groups; **not** a finite joint-atom restriction. Competing positive P^- otherwise arbitrary broad compact. Use actual exact parity differential identity (7) alone to force its support; no known total color-weighted mass or independently observed pupil component.

Identify plane with complex coordinate \(\zeta=x^{(1)}+i x^{(2)}\), true point coordinates \(\zeta_j\). Let
\[
 f(\zeta)=\prod_{j=1}^M(\zeta-\zeta_j)^{m+1},\qquad
 \phi(x)=|f(\zeta)|^2 .
\]
This is a globally smooth nonnegative real polynomial; \(\phi(x)=0\) exactly on N. In two dimensions \(\Delta_x=4\partial_\zeta\partial_{\overline\zeta}\); holomorphic f implies
\[
    \Delta_x^r\phi(x)=4^r|f^{(r)}(\zeta)|^2\ge0,\quad 0\le r\le m .
\tag{16}
\]
Every term vanishes at every true point because each root multiplicity at least m+1. Test (7) against \(\chi\phi\), smooth compact cutoff χ=1 on neighborhood of K_R. Thus on support all Laplacian powers through m coincide with those of φ, distributional derivative signs are positive (order 2r), yielding exact actual necessary identity
\[
 0=\int_{\mathcal K}\left[\sum_{r=0}^m q_{m,r}s^{2r}
                          \Delta_x^r\phi(x)\right]d(P^+-P^-).
\tag{17}
\]
No measured polynomial moment presumed; this is a distribution test of the actual parity row. True P^+ integral zero by (16) at its support. Each integrand term in P^- integral nonnegative because all q_{m,r}>0 and positive s. The r=0 term \(q_{m,0}\phi(x)=\phi(x)>0\) for every x outside N. Positivity of P^- and vanishing integral force P^-([L,S]×(K_R\setminus N))=0. Thus the broad positive competitor supported on the **same finite spatial set**, without knowing that set externally and without equal spectra. Joint variation projection now singular, and §6 gives full joint \(P^+=P^-\), including originally unknown spectral marginals and conditional spatial profiles almost everywhere under recovered marginal.

This support step is valid for **all fixed m** and any finite number of true spatial atoms, colliding/zero-weight positions irrelevant. It cannot be replaced by an analogous nonzero polynomial for arbitrary countably infinite accumulation sets without separate proof; we do not assert countable spatial-atomic one-world uniqueness for m≥2 from this lemma. Nor does positivity of q coefficients imply arbitrary area-null single-world uniqueness. The finite atomic test uses polynomial vanishing to high multiplicity only at the given finite support and all positive differential coefficients, not an observed holomorphic polynomial beam or a new physical decoder.

## Scope and dependencies

This extends the separately independently checked m=1 parabolic signed-variation theorem and m=2 exterior derivations to **every fixed integer m≥1** by the general exact Stieltjes jump representation; it does not assume m=1 special closed form, a continuum of radii with constant cross-saturation gap, arbitrary radial continuous or complex apodizer, varying shape/phase, unknown throughput, wavelength mapping or instrument. Physical pupil formula and positive central coefficient signs verified directly in §§1–2. Nonzero all inverse Laurent coefficients proved by exact matched jumps of native branch and clipped physical overlap, with endpoint/growth checks. One finite spatial support truth against a broad unknown-spectrum competitor by the separate positivity lemma; arbitrary singular positive truth against broad competitor (without singular signed variation or support guard) not established for general m. Full actual ordinary registered open-pose HIT/MISS equality, no line-only or finite raster in broad competitor theorem, no counts, inverse rate, covariance bridge, device or numerical work. Independent math/physical audit requested.
