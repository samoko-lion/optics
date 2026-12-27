# Primary comparison: polynomial differential constraints, exact moment recurrences and optical joint tests

Bounded primary-literature check for the known polynomial-apodizer ordinary broadband inverse question. The purpose is appropriate algebraic-sampling credit, not an exhaustive priority review or an assertion of a new optical theorem.

## Directly checked mathematical precedent

Dmitry Batenkov, *Moment inversion problem for piecewise D-finite functions*, Inverse Problems 25(10) (2009), 105001, [DOI 10.1088/0266-5611/25/10/105001](https://doi.org/10.1088/0266-5611/25/10/105001), [primary author's paper, arXiv:0901.4665](https://arxiv.org/pdf/0901.4665).

The unknown is a univariate integrable piecewise D-finite function g on a fixed interval [a,b], with unknown or prescribed differential complexity, whose ordinary power moments m_k=∫_a^b x^k g(x)dx are directly supplied. Each piece solves a homogeneous linear differential equation with polynomial coefficients.

- §2, Theorem 2.9, Eq. (2.10), [author PDF p. 6](https://arxiv.org/pdf/0901.4665#page=6): for Dg=0 on [a,b] and D=∑_{j=0}^N∑_{i=0}^{k_j}a_{ij}x^i∂^j, the moment sequence satisfies

(E−aI)^N(E−bI)^N [∑_{j=0}^N∑_{i=0}^{k_j} a_{ij}(−1)^j(i+k)_j E^{i−j}] m_k=0,

where E shifts the moment index and (i+k)_j is the falling factorial. The endpoint factors are necessary in the general unrestricted boundary case, as derived from the integration-by-parts endpoint sequences in Lemma 2.5 and Theorem 2.8. Remark 2.3 bounds recurrence length by 3N+max k_j+1, with coefficients linear in a_{ij}, polynomial in k. This is established exact algebraic relation between differential constraints and moment rows, not an empirical fitting scheme.

- §2.2.1 Theorem 2.12, [author PDF p. 9](https://arxiv.org/pdf/0901.4665#page=9): for pieces satisfying the same Nth-order D with jump locations ξ_1,...,ξ_K, the distributional annihilator of the entire piecewise function can be built as Dhat=∏_i(x−ξ_i)^N D. The polynomial multiplier kills the possible delta derivatives from ordinary differentiation at the interior discontinuities. Theorem 2.13 supplies the corresponding endpoint-corrected recurrence, and Lemma 2.14 relates multiplication of a differential operator by a polynomial to multiplication by its shift-polynomial counterpart. This is direct precedent for explicitly treating weak boundary terms instead of extrapolating an interior ODE to a clipped profile.

- §3.1 Theorem 3.1(A), Eq. (3.4), [author PDF p. 11](https://arxiv.org/pdf/0901.4665#page=11): the unknown ODE coefficient vector lies in a homogeneous linear system formed from shifted moment sequences. Remark 3.1 calls the matrix Hankel-striped. Section 3.2 Theorem 3.4, [author PDF p. 14](https://arxiv.org/pdf/0901.4665#page=14), states that a finite matrix-null candidate coefficient vector forces the first specified moments of an endpoint-weighted candidate differential residual to vanish. This finite algebraic null condition alone is not unconditional proof of a zero residual or a universal finite moment bound.

This directly credits polynomial tests, formal adjoints, exact weak-edge corrections, and algebraic kernel constraints in moment inversion. It must not be represented as an existing theorem for arbitrary compact joint optical brightness laws.

## Difference from calibrated broadband optical observation

In the parabolic/general polynomial-amplitude pupil direction the known **optical kernel** satisfies a differential equation (see independently scoped DLMF Bessel identity derivation). It is not the unknown density or joint probability itself that is assumed piecewise D-finite. The actual observation is a single wavelength-integrated incoherent capture law with true incidence and registered square poses, and the arbitrary compact spatial–spectral source distribution need not satisfy a fixed finite differential equation. The ordinary mixed moments are target functionals, not directly supplied observations. An optical coefficient-row or polynomial-annihilator theorem must first show how the actual transfer law constrains those mixed rows, identify the relevant cokernel/closure and treat every clipped boundary, then give any required positive same-law realizations and target separation. A finite row calculation for one fixed degree of polynomial targets does not automatically identify complete joint source laws or establish finite photon dose stability.

Other bounded search results on generalized moment matrices and holonomic densities similarly use directly supplied moments or algebraic/holonomic support-density priors. Bréhard–Joldes–Lasserre's *On Moment Problems with Holonomic Functions* (ISSAC 2019, DOI 10.1145/3326229.3326258) was returned, but the complete primary proof did not open; do not cite an uninspected exact theorem from it. Held Marengo–Devaney adjoint differential-source nonradiation and Flusser circular-blur moment invariants are separately scoped, not the claimed optical row classifier.

No directly matching ordinary incoherent broadband, polynomial-apodized, broad joint spatial–spectral exact polynomial target-space or positive alias theorem was located in these bounded queries. The result is epistemic only; not a novelty guarantee. No experiment, numerical run, data download or generalized device claim.
