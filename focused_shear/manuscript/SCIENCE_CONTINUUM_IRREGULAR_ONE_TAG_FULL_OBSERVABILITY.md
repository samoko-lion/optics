# One sufficiently irregular ideal spectral tag gives exact continuum deblending

**Reviewed scope:** Ideal fixed measurable split each color positive ν measure in every open interval, or continuous h without a locally Lipschitz interval can yield exact complete conditional source law via Abel induction. No conventional filter realizability, stability or practical dose; countably many directions and uniform compact physical source support.

New analytic donor subsequently independently reviewed. Unlike the earlier low-jet rescue, this uses the **full exact tagged and untagged fields**. It separates an arbitrary calibrated probability function in an ideal categorical experiment from a conventional smooth physical spectral response. The proof is exact, not stable, finite-dose or an implementation claim.

## Model and actual categorical law

Fix a registered physical square Q, compact positive cutoff interval \(I=[a,b]\), known unit-gain incident probability \(\nu(d\kappa)=q(\kappa)d\kappa\) with \(q\) continuous strictly positive on the interior (locally bounded there, integrable globally), known bounded optical displacement \(d(\kappa)\), and measurable compact post-shear conditional source laws with a uniform support bound. Each true incident supplies at one pose either a tagged hit, the complementary untagged hit, or a pooled MISS. Conditional on cutoff \(\kappa\), the tag assignment has known probability \(h(\kappa)\in[0,1]\) and does not alter the registered Airy/square hit kernel. The two hit fields sum to the original ordinary HIT field, and all normalization is per true incident, not conditional on either tag or capture. This is one actual categorical trial per incidence, not free point or spectral replicates.

Assume the calibrated h has **no locally Lipschitz representative on any nonempty open subinterval**, in the sense of agreement Lebesgue-a.e. (equivalently \(\nu\)-a.e. in the interior). Then exact ordinary and tagged square mean functions on an open two-dimensional pose patch identify the entire family of shifted conditional source laws \(\nu\)-a.e. Since the optical displacement is known, their pre-phase aggregate covariance and hence det-one SPD shear under the positive aggregate isotropy prior are identified. No smoothness of the conditional laws in cutoff is required.

## Raw aperture equality to the Abel equation

In two compared worlds, let \(F_\kappa(z)=\int e^{-iz e\cdot y}\,d(\rho_{1,\kappa}^{\rm shift}-\rho_{2,\kappa}^{\rm shift})(y)\) along a fixed unit direction e. Measurable conditional laws and the uniform compact shifted support imply measurability in \(\kappa\), entire dependence on z at each \(\kappa\), and uniform bounds for every fixed real derivative order on compact intervals. The exact square means are real analytic in pose by compact Fourier support; equality on the open patch therefore gives equality as functions over the plane. The square transform has only discrete lines of zeros in frequency. Divide away from those lines and use continuity of the admitted spectra to conclude equality of the pre-square row spectra at all real frequencies. This is a noiseless uniqueness argument, not stable global continuation.

For \(r\in(a,b)\), the clear Airy OTF is zero for \(\kappa<r\) and factors on the triangle \(a\le r\le\kappa\le b\) as
\[
 H_\kappa(r)=(\kappa-r)^{3/2}B(r,\kappa),\qquad
 B(r,\kappa)=\frac4{\pi\kappa^{3/2}}\int_0^1
     \sqrt{v[2-(1-r/\kappa)v]}\,dv .
\]
The factor follows by substituting \(u=1-(1-r/\kappa)v\) into the Airy overlap integral. B and all its \(r\)-derivatives are bounded on the triangle, and \(B(\kappa,\kappa)>0\). Writing \(A(r,\kappa)=q(\kappa) F_\kappa(r)\), the untagged and tagged rows both satisfy the exact zero equations
\[
 0=\int_r^b(\kappa-r)^{3/2}B(r,\kappa)A(r,\kappa)\,d\kappa,\qquad
 0=\int_r^b(\kappa-r)^{3/2}B(r,\kappa)h(\kappa)A(r,\kappa)\,d\kappa.
\]

## Diagonal regularity and iteration

The basic lemma applies also after increasing the power \(3/2\) by any nonnegative integer n. Suppose \(A_n(r,\kappa)\) is measurable in \(\kappa\), entire in r for a.e. \(\kappa\), and each fixed real r derivative on this compact triangle is dominated by a constant times q(\(\kappa\)). If its untagged equation with power \(3/2+n\) vanishes, then \(g_n(\kappa)=B(\kappa,\kappa)A_n(\kappa,\kappa)\) has a locally Lipschitz representative.

To prove this, put \(\mu=5/2+n\), expand in the first argument about the diagonal,
\[
 B(r,\kappa)A_n(r,\kappa)=g_n(\kappa)+(r-\kappa)D_n(r,\kappa),
\]
where the integral remainder has all needed r derivatives dominated by constants times q. The zero equation becomes
\[
 \int_r^b(\kappa-r)^{\mu-1}g_n(\kappa)d\kappa
   =\int_r^b(\kappa-r)^\mu D_n(r,\kappa)d\kappa .
\]
Apply the right half-integral in r, \(\int_r^b(t-r)^{-1/2}[\cdot](t)\,dt\). Absolute Fubini holds by the integrable q envelope. The left becomes \(\mathrm{B}(1/2,\mu)\int_r^b(\kappa-r)^{n+2}g_n(\kappa)d\kappa\). The right becomes \(\int_r^b(\kappa-r)^{n+3}E_n(r,\kappa)d\kappa\), where
\[
 E_n(r,\kappa)=\int_0^1 u^{-1/2}(1-u)^\mu
             D_n(r+u(\kappa-r),\kappa)\,du .
\]
Its real r derivatives have the same q envelope, by differentiation of the fixed integral. Differentiate \(n+3\) times weakly in r. The left is the nonzero constant \((-1)^{n+3}(n+2)!\mathrm B(1/2,\mu)\) times \(g_n(r)\). The right remains an integral \(\int_r^b \Phi_n(r,\kappa)d\kappa\) with both \(\Phi_n\) and its first derivative in r bounded by constants times q; boundary terms through that order are zero because the original factor is \((\kappa-r)^{n+3}\). This integral is locally Lipschitz: changing r alters the integration interval by O(|Δr|) against locally bounded q and changes the integrand by O(|Δr|) against globally integrable q. This proves the lemma without differentiability in \(\kappa\) of the conditional morphologies or of q.

Apply the lemma to the ordinary and tagged equations at the same n. Both \(g_n\) and \(h g_n\) then have locally Lipschitz representatives. If \(g_n\) were nonzero, it would be bounded away from zero on some open subinterval and their quotient would give h a Lipschitz representative there. Thus \(g_n=0\), and the positive diagonal B gives \(A_n(\kappa,\kappa)=0\) a.e. Define \(A_{n+1}(r,\kappa)=A_n(r,\kappa)/(r-\kappa)\) with removable diagonal value on those \(\kappa\), and define it to be zero on the exceptional null set. It remains entire and measurable, with the required derivative envelope by the integral first-order remainder on the segment between r and \(\kappa\). Both equations persist with the power increased by one, since h depends on \(\kappa\) alone. Induction and a countable intersection imply that every Taylor coefficient at \(r=\kappa\) of the original A vanishes for a.e. \(\kappa\). Entire identity gives \(F_\kappa=0\) along this direction because q>0 inside I. Take one further countable intersection over dense unit directions and use continuity of characteristic transforms to conclude equality at every real spatial frequency for a.e. \(\kappa\). This identifies the shifted conditional laws, not just their low jets.

## Explicit admissible probability functions and limitations

A deterministic binary example is \(h=\mathbf1_E\), where both E and its complement have positive measure in every nonempty open subinterval. Construct E by enumerating rational intervals, putting a pair of disjoint positive-measure compact nowhere-dense sets into each after removing the previous finite union, and taking the union of one member of each pair. Such a function has no continuous representative anywhere locally. A **continuous** probability example also exists: use the affine coordinate \(u\in[0,1]\) on I, enumerate dense \(u_j\in(0,1)\), and set
\[
 h(u)=\sum_{j\ge1}2^{-j}(u-u_j)_+^{1/2}.
\]
The sum is continuous and in [0,1]. It is monotone, and at each \(u_j\) its right increment is at least \(2^{-j}\sqrt{\Delta u}\) because all other terms increase. Thus no interval admits a Lipschitz representative: a continuous function coinciding a.e. with such a representative would coincide everywhere. Either example is a known per-incident probability row, not an extra free spectral observation. Neither is shown realizable by a conventional smooth passive optical filter, and the exact uniqueness is not a robust approximation claim.

In particular, for \(d=(\kappa^{-2},\kappa^{-4})\) this proves one ideal irregular tag **can** recover full angular shear despite failure of the low-DC-jet span. The independently audited untagged continuum alias supplies the zero-tag impossibility when its broad positive compact prior is admitted. This gives a 0-versus-1 statement for the unrestricted ideal probability-function choice, not for smooth physically constrained h. All assertions await independent audit of this new Volterra proof. No data, execution, optics run, search or repository action.
