<!-- Independent mathematical and physical scope reviews PASS. New proof record, not recovered original bytes. -->

# Clear m=0: converse compact adjoint finite-measure factorization implies actual full-law null, via uniform s-mollifier commutator at W^{2,1} edge
**New exact converse for independent review.** Fixed known normalized clear disk under calibrated reciprocal cutoff [L,S], L>0, fixed registered square, unit true gain and zero shift. Compact admitted product J=[L,S]×K_R (disk unnecessary for this converse, compact K suffices). Direct clear operator
\[
 A=L_0+C\Delta_x,qquad L_0=\partial_s²,\quad C=s²\partial_s²-s\partial_s.
\]
Suppose B∈L¹(ds dx), real signed or complex, is compactly supported in J, and D=A*B as a joint distribution is a **finite real signed or complex Radon measure** (then supported in J). Then D has total mass zero and its exact physical pre-square Fourier/ordinary full registered-square mean perturbation is zero for all real k/poses. In particular B compact L² suffices on bounded admission. This supplies converse to separately authored compact L² Green factorization D actual full-null ⇒ D=A*B; that direction is not reproved here and its acceptance is separate. No arbitrary weaker pairing of H″ with L² asserted; the proof explicitly avoids that potential critical edge failure. Exact law only, no finite samples/counts/rates, covariance/statistical or computation.

## 1. Actual clear weak cutoff identity
True clear normalized clipped H(y)=1−(4/π)∫_0^y√(1-v²)dv for 0≤y≤1, zero y≥1. For fixed real t>0 and positive s, h_t(s)=H(st) is continuous C¹ and W^{2,1}_loc on positive compact spectral intervals including moving cutoff s=1/t; no requirement C² or H″ in L². On active st<1, H′=−(4/π)√(1−y²), H″=(4/π)y/√(1−y²), integrable inverse square-root physical edge. H,H′ vanish at cutoff, so second weak derivative of clipped H has this locally integrable active expression, zero beyond, no delta (jump of first derivative zero). For t>0 fixed,
\[
 a(s) h_t''(s)+b(s) h_t'(s)=0\ \text{in distributions/a.e. for }s>0,
 \qquad a(s)=1-t²s²,\ b(s)=t²s .
\tag{1}
\]
Indeed true active clear ODE (1-y²)H″+yH′=0, chain rule; beyond cutoff both derivatives0. Also t=0 gives h0=1 and same identity constant. This is literal physical clipped transfer everywhere, not native exterior. In general h_t″∉L² across interior moving edge; so cannot directly use ∫B A K without justification.

## 2. Uniform coefficient commutator estimate after smoothing only s
Fix any real spatial k, t=|k|, including t=0. Choose fixed compact positive s interval I' containing [L,S] with nonzero margin (e.g. [L/2,S+1]). Let ρ_ε nonnegative smooth mass-one mollifier on line supported [−ε,ε], ||ρ_ε||∞≤C_ρ/ε with C_ρ constant independent ε. For ε below margin define
\[
 h_ε(s)=\int ρ_ε(s-u)h_t(u)du
\]
on smaller open positive s neighborhood containing [L,S]. Smooth in s and h_ε→h_t uniformly there on closed admitted band by continuity and uniform continuity margin. Weak derivative convolution gives h_ε′=ρ_ε*h′, h_ε″=ρ_ε*h″ (local integrals on margin), each smooth. Equation (1) a.e. integrated against ρ yields exact residual
\[
 \begin{split}
 a(s)h_ε''(s)+b(s)h_ε'(s)
  =&\int ρ_ε(s-u)[a(s)-a(u)]h_t''(u)du\\
   &+\int ρ_ε(s-u)[b(s)-b(u)]h_t'(u)du .
 \end{split}\tag{2}
\]
On fixed margin I', coefficients a,b Lipschitz with constants finite for this fixed t; when |u−s|≤ε, differences≤C_t ε. Thus
\[
 \sup_{s∈[L,S]}|a h_ε''+b h_ε'|
 \le C_t' \sup_{s∈[L,S]}\int_{|u-s|≤ε}(|h_t''(u)|+|h_t'(u)|)du
 \longrightarrow0.\tag{3}
\]
Indeed both derivatives L¹(I'), so absolute continuity of Lebesgue integral gives uniform smallness for all intervals of length2ε. Can also use explicit edge inverse-square-root to get O_t(√ε) at possible crossing; not a uniform-in-t rate asserted or needed. This commutator is crucial: the naive smoothed h″ alone may grow, but coefficient and exact weak equation cancel before estimating. t=0 gives exact zero residual from constant h near band. No L² of H″, no distribution evaluation against B itself, no spurious cutoff jump.

## 3. Exact optical pairing consequence
For fixed real k, true clipped kernel K_k(s,x)=h_t(s)e^{-ik·x}. Use smooth approximant p_ε=h_ε(s)e^{-ik·x} defined on neighborhood of admitted closed product; multiply by compact smooth real cutoff χ equal1 on a neighborhood of entire J in (s,x) (possible since J compact and h_ε defined on larger s interval, all x). For each sufficiently small ε choose common such cutoff, p_εχ smooth compact, all derivatives on J those of p_ε. A p_ε(s,x) = [a(s)h_ε″(s)+b(s)h_ε′(s)] e^{-ik·x} by actual Laplacian plane-wave symbol −t², because A=∂_s²+(s²∂_s²−s∂_s)Δ_x. Equation (3) gives sup on J→0; e^{−ik·x} unit modulus real k.
D=A*B is finite signed measure, B∈L¹ compact, pair in distribution duality with p_εχ:
\[
 \int p_ε\,dD=\langle A^*B,χp_ε\rangle
              =\int_J B\,A p_ε\,dsdx .
\]
RHS magnitude at most ||B||_1 sup_J |A p_ε|→0. Uniform p_ε→K_k on J and finite TV D give exact equality
\[
                  \int H(s|k|)e^{-ik·x}dD(s,x)=0
                  \quad \text{every real }k .
\tag{4}
\]
No multiplication of B by unbounded h″; all preliminary pairings legitimate smooth compact. This covers finite measure endpoint atoms, cutoff-aligned spectral atoms, spatial boundary masses and signed B, because uniform convergence on closed J and finite D. By testing A*B against cutoff identically1 near support, A1=0 gives total D mass0. D support subset J by locality. Actual physical intensity signed difference L¹ by finite D and true normalized PSFs, square mean signed difference L¹ continuous with Fourier product known aperture factor×(4)=0. Fourier uniqueness then exactly zero everywhere as actual pose mean. If D real nonzero, its equal positive Jordan masses can be normalized to true positive unit joint source probabilities, equal full actual HIT/MISS by (4); arbitrary complex D has the analytic null conclusion but is not itself a pair of positive probabilities (its real/imaginary actual optical differences are null separately because the physical real kernel is real). No instrument or statistical interpretation.

## 4. Precise relationship to Green factorization and remaining boundary
Separate Lower author `SCIENCE_CLEAR_PUPIL_ACTUAL_FULL_NULL_COMPACT_L2_GREEN_FACTORIZATION_NEIGHBORHOOD_C2_CLASSIFIER.md` proves actual full-null D ⇒ compact B∈L² supported J using complex-quadric gluing/Paley–Wiener (independent review separate). Combining that accepted direction, if it passes, with this converse gives exact **null space of finite signed actual source measures** = {A*B: B∈L²(J) extended by0 and A*B finite measure}, indeed also same with L¹(J) by converse and L² inclusion. This note supplies converse independent of its proof, not a new arbitrary PDE approximation theorem.
The result does not imply automatically every continuous interior-only weak PDE solution test annihilates such compact adjoints if test cannot be extended/mollified through admission boundary. Our K_k is known globally near positive spectral band and everywhere spatially, with exact weak equation and coefficient structure; the uniform commutator treatment specifically resolves true kernel edge. The prior neighborhood C² weak solution pairing has separately guarded sufficiency. No claim arbitrary local solution closure, no arbitrary pupil/shape, unknown spectra calibrations, finite optical data/counts, rates or physical hardware.

Independent math/physical review requested. No computation.
