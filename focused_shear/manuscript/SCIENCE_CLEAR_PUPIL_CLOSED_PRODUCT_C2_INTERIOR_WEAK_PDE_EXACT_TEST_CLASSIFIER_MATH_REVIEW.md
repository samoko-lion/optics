# Independent mathematical audit of clear closed-product C² interior-only PDE sufficiency

**PASS conditional on accepted clear compact L² actual-null factorization.** Reviewed exact donor SCIENCE_CLEAR_PUPIL_CLOSED_PRODUCT_C2_INTERIOR_WEAK_PDE_EXACT_TEST_CLASSIFIER.md (10,738 B, 81 lines). Actual fixed known clear unit-gain pupil, positive nondegenerate s band, common closed spatial disk with interior. A=∂_s²+(s²∂_s²−s∂_s)Δ_x. p and all total-order <=2 interior derivatives continuous to whole closed product J, weak Ap=0 in interior only; no PDE or function extension across boundary assumed. Proof constructs smooth-neighborhood approximation in sup norm of p and PDE residual, not exact PDE invariance or polynomial density. No statistical/covariance claim.

## 1. Spatial inward dilation and distribution residual

λ in (0,1) spatial x→c+λ(x−c) maps open larger disk of radius R/λ strictly inside original disk; derivative coefficients in s unchanged. Distribution affine chain rule gives Δ of pullback =λ² pulled back Δ, and C_s commutes, so A p^λ=λ² (Ap) pullback +(1−λ²)p_ss^λ=(1−λ²)p_ss^λ on original spectral interior and enlarged x disk. Explicit residual correct. p_ss continuous bounded on original closed product, so uniform bound M(1−λ²); no unprovided mixed fourth derivatives taken.

Spatial nonnegative unit mollifier support smaller than enlarged margin gives u continuous through spectral endpoints, C² s by differentiating continuous original s derivatives, smooth x by convolving kernel derivatives, including continuous mixed ∂s^a∂x^β for a<=2. Spatial convolution commutes A weakly (all coefficients s-only). Thus Au continuous and equals mollified residual on spectral interior, extends as derivative values by continuity to both closed spectral endpoints. Sup residual bound M(1−λ²) exact and independent mollifier scale within margin. Uniform u→p on J by spatial argument distance <=(1−λ)R+λε. Values only from original admission.

## 2. Inward s affine and mixed-coefficient chain rule

Fix λ,ε before moving s. Affine s'=s_c+α(s−s_c), α=1−δ, maps full closed band strictly interior and defines v=u(s',x) on larger positive spectral neighborhood. Mixed derivatives needed for A now continuous. Chain rule yields exactly

 Av−(Au)(s',x)=(α²−1)u_ss
       +(α²s²−s'^2)Δu_ss+(s'−αs)Δu_s ,

evaluated at s',x. All coefficients O(δ) uniformly on fixed compact band. Fixed λ,ε derivative factors bounded, so error ≤C_(λ,ε)δ, no false uniform across prior mollification scales. Also v→u uniformly closed J for fixed u. Then s-only smooth mollification on genuine spectral neighborhood yields fully smooth w whose needed derivatives converge uniformly on J to v as η→0 for fixed prior params; smooth s coefficients imply Aw→Av. No claim s convolution commutes A.

## 3. Sequence, boundary atoms and exact adjoint

Select λ_j↑1, ε_j→0 within spatial margin, then δ_j small for each fixed earlier pair to control both residual and value differences; finally η_j small for fixed genuine neighborhood. This sequential choice suffices even if derivative constants diverge with shrinking earlier margin. Gives uniform w_j→p and Aw_j→0 on J. Each w_j smooth on actual neighborhood; cutoff equal1 near J with support there makes legal compact test, no cutoff derivatives on actual supports. Since D=A*B, B L²(J) thus L¹, integral ∫w_j dD=∫_J B A w_j tends0. D finite and uniform approximation on closed J (including possible spectral/spatial boundary atoms) gives ∫p dD=0. Necessity if continuous p fails interior weak PDE by real compact φ and direct actual W²,1 smooth positive baseline adjacency holds as predecessor. Thus iff exactly in C²-to-closure class conditional on factorization.

All boundary/regularity guards essential. No correction needed. Not arbitrary interior C² with unbounded boundary derivatives, arbitrary continuous weak solution, unrelated geometry or statistics. No execution.
