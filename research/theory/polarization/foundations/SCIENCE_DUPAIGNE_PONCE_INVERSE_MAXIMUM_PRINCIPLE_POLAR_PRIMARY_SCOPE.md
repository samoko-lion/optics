# Primary potential-theory credit: the concentrated sign of a measure Laplacian

Scope: one targeted primary theorem check, not an optical inverse proof, experiment, or priority finding. The sign needed for a proposed parabolic-apodizer extension is an established inverse maximum principle.

## Exact primary result

Louis Dupaigne and Augusto C. Ponce, *Singularities of positive supersolutions in elliptic PDEs*, Selecta Mathematica (New Series) 10 (2004), 341–358, [DOI 10.1007/s00029-004-0390-6](https://doi.org/10.1007/s00029-004-0390-6). Publication metadata checked at the publisher and page range at the author's [publication list](https://perso.uclouvain.be/augusto.ponce/papers.html). The [author-hosted primary text, Theorem 3, p. 2](https://perso.uclouvain.be/augusto.ponce/06.pdf#page=2) proves the necessary statement in an arbitrary bounded domain Ω ⊂ R^N, N ≥ 2:

- Let U in L¹_loc(Ω), nonnegative almost everywhere, with distributional ΔU a (signed) Radon measure in Ω.
- Write a Radon measure μ = μ_d + μ_c relative to cap₂, with μ_d vanishing on every Borel cap₂-zero set and |μ_c| carried on one such set.
- Then (−ΔU)_c ≥ 0 as a measure, equivalently (ΔU)_c ≤ 0. No boundary condition, pointwise regularity, harmonicity off a specified set, or a priori H¹ bound on U itself is needed.

Their §2 Definition 1 (author PDF p. 5) defines relative cap₂(K) for compact K ⊂ Ω as inf ∫_Ω |∇φ|² over φ ∈ C_c^∞(Ω) with φ ≥ 1 in a neighborhood of K; Definition 2 (p. 7) extends it to open sets by supremum over compact subsets and then to Borel sets by outer infimum over open supersets. In particular this is W^{1,2}/H¹ capacity, not two-dimensional Lebesgue measure. Their Lemma 1(ii) gives zero capacity for compact finite sets at p=N=2, and countable subadditivity of the standard capacity covers countable unions. More general non-countable polar sets must satisfy the actual zero-capacity premise; a generic area-zero curve does not.

Proof location: §4, author PDF p. 10, Lemma 5 and proof of Theorem 3. The truncation U_k = min(U,k) has H¹_loc regularity; its measure Laplacian obeys ΔU_k ≤ (ΔU)^+. Removing any fixed compact subset of a concentrated carrier with a nonnegative H¹-convergent cutoff then removes that subset from the upper positive measure bound for ΔU_k. Taking k→∞ gives ΔU|_K≤0. Inner regularity passes from such compact subsets to the entire concentrated part. This is why the capacity-concentrated sign is available despite no assumed Sobolev bound on U.

Haïm Brezis and Augusto C. Ponce, *Kato's inequality when Δu is a measure*, C. R. Acad. Sci. Paris, Sér. I 338 (2004), 599–604, [DOI 10.1016/j.crma.2003.12.032](https://doi.org/10.1016/j.crma.2003.12.032). Their [primary text §3, printed p. 603, Theorem 3.1, Eq. (19)](https://sites.math.rutgers.edu/~brezis/PUBlications/185-J.pdf#page=5) states the identical inverse maximum principle and attributes it to Dupaigne–Ponce. Their measure Kato formula distinguishes diffuse and concentrated parts; in particular (−Δu⁺)_c = (−Δu)_c⁺. Do not substitute a classical absolutely-continuous Laplacian version of Kato for this measure statement, or reverse the sign by changing from −Δ to Δ.

## Conditional application guard for the optical extension

For a nonnegative compactly supported integrable planar U whose distributional Laplacian is a finite measure on the plane, choose a bounded disk Ω strictly containing its support. The hypotheses of Dupaigne–Ponce apply locally without imposing a new physical boundary condition. For any Borel relative cap₂-zero E ⊂ Ω, (ΔU)|_E is nonpositive. In particular, if the optical derivation independently gives μ₀ = c ΔU for c>0, and μ₀ is a true-minus-competitor spatial marginal with the true world supported on E, then the sign on E must be analyzed with that orientation (it is not automatically positive there). Any step forcing μ₀|_E = 0, ruling out rival mass elsewhere, or extending to the full joint spectral-spatial law requires the actual positive-source identities and conservation arguments. Merely invoking singularity with respect to area or an unidentified signed distribution is insufficient.

This references precisely the established mathematical ingredient for replacing atomic support by a capacity-zero carrier where the other optical premises have separately been proved. It does not establish the proposed parabolic-pupil exact identification theorem itself, general smooth radial pupils, a practical finite-image inference, photon stability, or a priority claim. No computations or optical propagation were run.
