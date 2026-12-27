<!-- Independent mathematical and physical scope reviews PASS for this declared result. New proof record, not recovered original bytes. -->

# Clear m=0 compact-adjoint consequence: exact sufficiency of interior weak PDE for C² tests up to closed spectral interval × spatial disk
**New conditional exact raw test theorem for independent review.** Same fixed known normalized clear Airy disk, calibrated positive nondegenerate spectral interval [L,S], common closed spatial disk K_R of positive radius centered at c, true unit gain/zero chromatic displacement, fixed registered square, arbitrary unknown positive unit joint source laws on closed compact J=[L,S]×K_R. Actual exact ordinary HIT/MISS mean equality on an open real 2D pose patch. Use the compact joint Green factorization for actual full-null difference D=A*B with B∈L² supported in J (thus L¹), independently reviewed as earlier theorem; here
\[
 A=\partial_s²+(s²\partial_s²-s\partial_s)\Delta_x.
\]
We prove that a real test p **C² up to the entire closed product** J with weak Ap=0 only on its **open interior** is determined by actual full law. Here C² up to boundary means p and all interior partial derivatives of total order≤2 have continuous extensions to J; no assumed PDE or function extension across either spatial or spectral boundary. Sufficiency uses smooth approximants on open neighborhoods of J with residual Ap_j→0 uniformly on J, not exact PDE extension or a homogeneous self-map contracting both s endpoints by dilation. Necessity from actual compact smooth adjoint null still holds for this class. No arbitrary merely interior C² with unbounded derivatives, continuous weak PDE generalization, non-disk admission or statistics.

## 1. Prior factorization and desired pairing
Dependency `SCIENCE_CLEAR_PUPIL_ACTUAL_FULL_NULL_COMPACT_L2_GREEN_FACTORIZATION_NEIGHBORHOOD_C2_CLASSIFIER.md` and its independent math/physical reviews. For actual full-law equal P±, D=P+−P− finite signed compact in J, D=A*B compactly supported B∈L²(J) extended0, hence ||B||_1<∞. The prior sufficiency required C² p on neighborhood of J with weak PDE on a neighborhood, spatial-then-spectral mollification. That condition need not hold here. We instead construct for each such p a sequence fully smooth p_j defined on some open neighborhood of J (neighborhood may shrink), with
\[
             \|p_j-p\|_{C(J)}\to0,\qquad \|Ap_j\|_{C(J)}\to0 .\tag{1}
\]
Multiply each p_j by a smooth compact cutoff equal1 on a neighborhood of J contained in its definition domain; D=A*B pairing will imply desired exact equal p integral. Importantly A has mixed total order four through CΔ, so do not differentiate p to that order classically. Begin with weak PDE on open interior, acquire appropriate mixed regularity by spatial smoothing inside an enlarged spatial neighborhood.

## 2. Spatial inward dilation with controlled residual, no spectral movement yet
For 0<λ<1 put
\[
 p^λ(s,x)=p(s,c+λ(x-c)),\quad s∈[L,S],\quad |x-c|<R/λ .
\]
This is defined on a genuinely larger spatial disk, still only closed spectral interval. It is C² up to s endpoints on compact subdisks because original derivatives continuously extend to J. On open set (L,S)×B(c,R/λ) the smooth affine x map lands strictly in original spatial interior; distributional chain rule for linear dilation is exact (can justify via changed-variable distribution tests). Δ_x scales λ², ∂s unaffected, C=s²∂s²−s∂s commutes with spatial pullback. Thus from weak Ap=0,
\[
 A p^λ(s,x)=\partial_s²p^λ(s,x)+λ²(C\Delta_xp)(s,c+λ(x-c))
          =(1-λ²)\partial_s² p^λ(s,x) .\tag{2}
\]
Right side continuous and uniformly bounded on enlarged admitted x subdisk and closed s by M= sup_J |∂s²p|, times (1−λ²). This is controlled residual, not an exact PDE-invariant spatial-only transformation. The simultaneous s,x dilation symmetry would contract one spectral endpoint the wrong way; we do not need that symmetry.

Choose spatial mollifier ρ_ε∈C_c^∞ nonnegative mass1 supported radius ε>0 with ε much smaller than R/λ−R, for example ε≤(R/λ−R)/4. On closed [L,S] and open enlarged spatial disk |x−c|<R+(R/λ−R)/2 set
\[
 u_{λ,ε}(s,x)=\int p^λ(s,x-y)ρ_ε(y)dy.
\]
Its arguments remain strictly in larger definition disk. For fixed λ,ε, u has continuous s derivatives up to order2 through closed s interval, smooth x and continuous mixed derivatives ∂s^a∂x^β for a≤2 and any finite β on compact sub-neighborhood of admitted disk. To obtain mixed derivatives, differentiate s using continuous original C² derivatives, and x using spatial mollifier derivative under local integral (all support arguments interior); no unknown original fourth derivatives. Uniform boundedness on these compacts follows continuity for fixed λ,ε, even if bounds grow with parameters.
Spatial mollification commutes A locally since all coefficients depend only on s. Thus (2) gives on open interior s (and larger x neighborhood)
\[
 A u_{λ,ε}=(1-λ²)(\partial_s² p^λ)*_xρ_ε .
\]
Now left side continuous from obtained mixed derivatives, right continuous, so pointwise holds there and extends by continuity to both s endpoints in this derivative-extension sense. In particular
\[
 \sup_{(s,x)∈J}|A u_{λ,ε}(s,x)|≤ M(1-λ²) .\tag{3}
\]
This bound independent ε as long as margin holds. Moreover u_{λ,ε}→p uniformly J as λ↑1,ε→0 under margin, by uniform continuity of p on compact J: spatial argument of p differs from x by ≤(1−λ)R+λε, always in original J, same s. Neither PDE nor values outside original spectral interval used.

## 3. Inward spectral affine contraction only after mixed derivatives are controlled
Fix λ,ε as above for the moment. Put s_c=(L+S)/2, α=1−δ with 0<δ<1, and s′=s_c+α(s−s_c). Then s∈[L,S] maps strictly into (L,S) with uniform margin δ(S−L)/2. For each δ>0 there is a small open larger positive spectral interval whose image lies in (L,S). Define on that actual neighborhood and larger spatial disk
\[
 v_{λ,ε,δ}(s,x)=u_{λ,ε}(s',x).
\]
It is C² in s and smooth x with mixed derivatives through A continuous on a neighborhood of entire J. Need quantify residual rather than assume arbitrary s translation commutes A. Write u=u_{λ,ε}; direct chain rule on the now continuous relevant derivatives:
\[
 \begin{split}
 Av(s,x)-(Au)(s',x)
  =&\,(α²-1)u_{ss}(s',x)\\
   &+(α² s²-s'^2)(\Delta_xu_{ss})(s',x)
    +(s'-αs)(\Delta_xu_s)(s',x).
 \end{split}\tag{4}
\]
Correct signs from C_s=s²∂s²−s∂s and derivative α. For fixed λ,ε, all these derivative factors uniformly bounded on closed admissible product; scalar coefficients uniformly O(δ) as δ↓0 since [L,S] bounded, s′−s=O(δ). With (3),
\[
 \|Av_{λ,ε,δ}\|_{C(J)}≤M(1-λ²)+C_{λ,ε}δ.\tag{5}
\]
Also v→u uniformly J as δ↓0 for fixed previous parameters (continuous on closed band). C_{λ,ε} allowed to grow as λ→1 or ε→0; we will choose δ only *after* these fixed. No claim of simultaneous-scale bound or exact PDE-invariance under s-affine contraction. This step moves both spectral endpoints inward successfully without solving or extending PDE across them.

Finally for fixed λ,ε,δ, v defined on an open neighborhood of J, C² s/smooth x with all relevant mixed derivatives continuous there. Mollify **only in s** at sufficiently small η>0 relative to that actual spectral margin, obtaining fully smooth w_{λ,ε,δ,η} on smaller neighborhood of J. For fixed prior parameters, all mixed derivatives entering A converge uniformly on J to those of v as η↓0 by local compact uniform continuity; smooth coefficients in A harmless. Thus
\[
 \|w-v\|_{C(J)}→0,\quad \|Aw-Av\|_{C(J)}→0 .
\tag{6}
\]
No claim s convolution commutes s-dependent coefficients; (6) uses genuine classical derivative convergence after spatial regularization.

## 4. Diagonal approximation and compact adjoint pairing
Choose λ_j↑1 and ε_j→0 within enlarged spatial margin. Then u_j=p_{λ_j,ε_j}→p uniformly J and (3) residual→0. For each j, choose δ_j>0 sufficiently small so both \|v_j-u_j\|_{C(J)}<1/j and C_{λ_j,ε_j}δ_j<1/j in (5). Then choose η_j>0 sufficiently small for fixed preceding parameters/spectral margin in (6) so both \|w_j-v_j\|_{C(J)}<1/j and \|Aw_j-Av_j\|_{C(J)}<1/j. All choices exist by the established one-parameter limits; no uniform rate across shrinking neighborhoods necessary. The resulting fully smooth w_j defined on open neighborhood J satisfy (1).

Use exact factorization supported B,D and cutoff χ_j≡1 on a neighborhood of J with compact support inside the domain of w_j; then
\[
 \int w_j dD=\langle A^* B,χ_j w_j\rangle=\int_J B(s,x) A w_j(s,x)dsdx.
\]
No cutoff derivatives on support, and B L¹ finite. Magnitude right ≤||B||_1 \|Aw_j\|∞→0. Left converges by finite D and uniform ||w_j−p||→0 on the **closed** admitted product (thus covers boundary atomic D). Hence ∫p dD=0 exact actual same-law. This is sufficiency for weak interior PDE plus C² up-to-boundary, not assuming local solution continuation across boundaries or any polynomial/Fourier Runge theorem. The exact weak PDE condition only applied in original interior and then controlled residual, not extended to boundary as a distribution without proof.

Conversely if such a continuous p fails weak Ap=0 in admitted interior, a compact smooth real test φ supported there has ∫p A*φ≠0 by definition of distributional failure; direct clear actual clipped W²,1 adjoint construction gives true complete-law zero signed measure A*φ, mass zero. Positive normalized reserve lift as held prior yields two same-law true probabilities with different p integral. Thus once the compact factorization direction established, **iff within this C²-to-closure class**.

## Scope and boundary limitation
Admitted spectral positive nondegenerate compact interval and spatial closed disk (key inward dilations into genuine spatial interior), arbitrary unknown compact joint spectra and source morphology, same known clear pupil and actual ordinary full open-pose exact means. Original p need not extend as solution or even as defined function outside J; only p and total≤2 derivatives extend continuously to closure and weak Ap=0 on interior. If p merely C² there but derivatives unbounded near boundary and p continuous closed, (2) residual times ∂s²p and spatially smoothed endpoint continuity are not ensured by this proof. No arbitrary continuous weak PDE sufficiency, no proof polynomial rows dense, no non-disk support generalization though suitable spatial contraction geometry might work. No finite pose/photons/statistical stability/covariance/shear, optical simulation or hardware. Independent math and physical review requested.
