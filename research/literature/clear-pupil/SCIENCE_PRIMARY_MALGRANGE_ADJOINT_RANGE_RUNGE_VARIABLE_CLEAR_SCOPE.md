# Primary mathematical credit: compact transpose range and neighborhood Runge approximation

Scope: bounded author-reference check, 2026-12-24. No optical calculation, proof execution, new source data, or priority claim. This memo concerns classical PDE range/approximation ingredients, not a proof of the proposed variable-coefficient clear-pupil optical kernel theorem.

## 1. Closest direct original reference

Bernard Malgrange, *Existence et approximation des solutions des équations aux dérivées partielles et des équations de convolution*, **Annales de l'Institut Fourier** 6 (1956), 271–355. DOI [10.5802/aif.65](https://doi.org/10.5802/aif.65). [Official full original French article](https://www.numdam.org/article/AIF_1956__6__271_0.pdf); [official bibliographic record](https://www.numdam.org/item/AIF_1956__6__271_0/).

The original article supplies the closest classical antecedent at three different levels. The following are paraphrases of the indicated primary passages, preserving the coefficient, topology, and support guards.

### Constant coefficient compact divisibility and range

Chapter I, §§1–2, [Proposition 2, printed pp. 291–292](https://www.numdam.org/article/AIF_1956__6__271_0.pdf#page=22): take a nonzero constant-coefficient differential operator D on Euclidean space, with polynomial Fourier symbol R. For a compactly supported distribution v, compactly supported distribution solvability of D μ=v is equivalent to entire extendibility of the Fourier quotient v̂/R. The proposition treats further regularity classes, which are not needed for our citation. The proof uses the polynomial-division maximum-modulus estimate of §1, Paley–Wiener, and the convolution fundamental-solution argument for regularity. The subsequent corollary identifies a closed range in compact distributions and its annihilator description by exponential-polynomial tests.

Thus the classical theorem is especially useful credit for turning *already-entire polynomial division* into compact support/range. It does not assert that every distributional equation admits a compact inverse; the entire-quotient condition matters. Nor does it apply to an arbitrary variable-coefficient operator merely because its coefficients are polynomials.

### Constant coefficient Runge density by transpose and support

Chapter I, §2, [Theorem 2, printed p. 292](https://www.numdam.org/article/AIF_1956__6__271_0.pdf#page=23): for constant-coefficient D and convex open Ω, smooth D-null solutions on Ω may be approximated by finite combinations of entire exponential-polynomial solutions, with the stated smooth compact-open topology.

The proof has the structural ingredients relevant here: a compactly supported functional annihilating all global exponential-polynomial solutions implies a Fourier divisibility condition; the preceding compact range proposition places that functional in D-transpose range; the support theorem keeps the adjoint preimage in the relevant convex hull inside Ω; the dual pairing with a local solution then vanishes. This is not merely a formal transpose identity: range and support do the work.

### Variable-coefficient general guard

Chapter III, §1, [Definitions 1–2 and Theorem 1, printed pp. 328–329](https://www.numdam.org/article/AIF_1956__6__271_0.pdf#page=59) explicitly formulate a different, conditional result. Here D' denotes the formal transpose. The reciprocal envelope of a compact K controls the supports of compact distribution μ for which D' μ is supported in K. Condition (B) is closedness of the transpose range for distributions supported in a fixed compact; condition (C) combines compactness of the reciprocal envelope of each compact with transpose injectivity. The remark after the theorem discusses weakening the injectivity component to uniformly controlled compact support preimages. Under these hypotheses, smooth local solutions on a sufficiently enlarged neighborhood containing the reciprocal envelope can be approximated on a smaller relatively compact open set by global smooth solutions, in the compact-open smooth topology. See the exact original assumptions before invoking that theorem.

Chapter III, §2, Proposition 4 (printed p. 334), and §3, Definition 6 and [Theorem 6, pp. 341–342](https://www.numdam.org/article/AIF_1956__6__271_0.pdf#page=72), develop the elliptic/unique-continuation situation. The type-(P) condition is full rank of the principal symbol for nonzero real cotangent directions. Type-(A) is the relevant vanishing-on-open-set continuation property. In the type-(PA) setting for the transpose, the theorem yields approximation on the appropriate envelope open domains; the converse has its own further hypotheses. The standard elliptic Runge result is not a statement about all variable-coefficient differential operators.

I therefore recommend citing the exact Malgrange sections above rather than attributing the desired optical approximation directly to a broad Lax–Malgrange or Malgrange–Ehrenpreis slogan. Constant-coefficient fundamental-solution existence alone is weaker than compact adjoint-range characterisation.

## 2. Why the calibrated clear optical operator does not meet these hypotheses automatically

The prior ordinary clear-pupil joint polynomial analysis uses, in the notation of that proof,

`P = ∂_s² + (s² ∂_s² − s ∂_s) Δ_x`

with its own formal transpose acting on source differences (appropriate measure and weak domain specified in the optical proof). Its total-order-four principal symbol is proportional to `s² ξ_s² |ξ_x|²`. For fixed positive s, this vanishes in pure spatial as well as pure spectral cotangent directions. It is therefore not elliptic of type (P) over the joint variables. After spatial Fourier transformation its spectral operator contains

`(1−s² k·k) ∂_s² + s(k·k) ∂_s,`

where k·k is bilinear for complex k; the leading scalar coefficient vanishes at the physical cutoff for real k. This is not a constant-coefficient PDE in the original joint space. Nor can ordinary elliptic regularity or unique continuation be presumed across its singular edge.

The classical mathematical credit supplies a method, not the required conclusion: in a suitable dual topology, the annihilator of the kernel of a continuous linear operator equals the closure of its transpose range. Replacing closure by actual compact range requires a closed-range or equivalent constructive factorization theorem. Further, keeping the adjoint factor within the precise optical support and pairing it with neighborhood weak solutions at the required regularity are substantive obligations. Uniform norm on an entire closed support does not follow just from C-infinity approximation on smaller open compacts. Finally, actual optical capture rows need not exhaust all smooth local P-solutions simply because they each satisfy P.

For the new proposed clear-pupil compact L² Green factorization, the applicable classical pieces were separately pinned in the Hörmander Paley–Wiener / Vesalainen complex-quadric memo. The specific two-lip cancellation, full actual signed-germ/active-balance identity, removable cutoff singularities, real L² bounds, spectral measurability, and weak-boundary pairing need their own optical proof and review. This literature check does not certify them or any assertion of neighborhood PDE-solution density. It does not extend the result to a new source prior.

## 3. Held narrower successful precedent and safe author wording

For an actual constant-coefficient Helmholtz density theorem, see Kow, Salo and Shahgholian, *On Positivity Sets for Helmholtz Solutions*, Vietnam Journal of Mathematics 51 (2023), 985–994, DOI [10.1007/s10013-023-00646-y](https://doi.org/10.1007/s10013-023-00646-y), [author manuscript Proposition 2.2](https://users.jyu.fi/~salomi/pub/KowSaloShahgholian2022.pdf#page=4). Its bounded Lipschitz domain, connected exterior, H^{s,p} and fixed positive frequency conditions are distinct from the mixed degenerate optical operator. For previously reviewed detail, see the separate `optics_primary_Kow_Salo_Shahgholian_Runge_Herglotz_uniform_plane_wave_approximation_nodal_support_scope_20261224.md`. No need to repeat this search.

Suggested concise attribution, conditional on verification of the new optical proof:

“The compact transpose-range and Runge approximation method has classical antecedents in Malgrange’s constant-coefficient divisibility argument and his guarded variable-coefficient approximation theory. Our joint spectral–spatial operator is variable coefficient and nonelliptic, with a singular spectral cutoff after Fourier transformation in space. We therefore establish the needed compact-support factorization and weak pairing for this particular optical law, rather than invoke an elliptic Runge theorem.”

That is literature attribution, not a novelty certificate. No directly applicable general theorem for the specified degenerate optical operator has been established by this bounded primary reading.
