**Archive status 2026-12-24: independent mathematics and physical-scope review PASS for the specific construction restriction/necessary condition.** Historical candidate wording retained. No general equal-law pair or uniqueness theorem.

# Primitive monodromy obstructs mass-changing polynomial endpoint Green aliases in the two-band QA rank exception

**Method-specific mathematical candidate.** This does not establish full-field uniqueness for the exceptional quasianalytic source class, nor an exact counterpair. It rules out a useful larger class of candidate aliases: the standard finite radial polynomial, common differential-adjoint ansatz with arbitrary endpoint jets, even allowing zeroth-derivative Green fluxes. The prior derivative-only boundary constructions preserve unweighted group masses automatically. Here primitive log monodromy shows that any zeroth endpoint flux must vanish if such a perturbation cancels the actual clipped summed clear field. No numerical execution.

## 1. Actual rank-one geometry and candidate family

Use the known hard-annular pupil with rho=√2−1, c=1/rho=1+√2, lambda=rho²∈(0,1), Z=1−rho². Fixed union HIT intervals
    B1=[1,c], B2=[c²,c³], full incident band [1,c³],
known positive continuous q (uniform q admissible), known zero displacement, unit admitted gain, fixed actual registered square, compact true conditional source support and measurable independent profiles as in the established law. The exact endpoint-component matrix for these two bands has rank one, also within the local quasianalytic prior. See accepted
optics_hard_annulus_quasianalytic_endpoint_component_rank_two_disjoint_band_exact_geometric_exception_and_generic_fixed_geometry_full_rank_20261223.md .
That rank result alone neither proves nor disproves a positive true covariance alias.

For the present proof restrict attention to a standard compact spin perturbation
    δmu_s(x)=q(s)^−1 Σ_{m=0}^M f_(i,m)(s) (−Δ_x)^m Tχ(x),    s∈B_i,
    T=∂_1²−∂_2²,
and zero outside B1∪B2, with a fixed smooth compact centered even unit-mass spatial bump χ and bounded real coefficient functions f_(i,m). Small amplitudes around the fixed positive common baseline give actual nonnegative unit conditional probabilities. This familiar construction has Fourier spin factor times F_i(s,z)=Σ_m z^m f_(i,m)(s), z=|k|². At degree two only m=0 contributes, hence a difference of a selected band's covariance in this centered spin ansatz requires
    ∫_{B_i} F_i(s,0)ds ≠ 0                                  (1)
for some i, because the prewindow known mass divisor is a strictly positive constant. If the spectral functions f_(i,m) are analytic in s on each open band, the effective source differences are in the analytic subclass of the admitted local QA class. No new q analytic premise is needed since q cancels in the effective perturbation.

Assume the more specific common-adjoint ansatz on each whole interval
    F_i(s,z)=L_z^* b_i(s,z),  L_z=Σ_{j=1}^p d_j(s,z) D_s^j,
with finite p. It suffices that the coefficients d_j and b_i are smooth through the interval endpoints for forming Green boundary jets and polynomial in z, as in the already audited hard-annular common branch annihilator. More generally one may admit single-valued rational z-dependence in the endpoint Green coefficients, regular at z=0, provided F_i itself obeys the bounded finite radial polynomial lift above. We use only:
(a) L_z kills both active clear primitives P(rs), P(crs) in the central all-active range z=r²; this is true for the held common branch differential annihilator because its derivative-stage operator annihilates both clear radical derivatives separately;
(b) L_0 1=0;
(c) endpoint Green coefficients are single-valued polynomials or rational functions of z.
There is no zero-endpoint-jet assumption on b_i, no restriction to the earlier specially chosen derivative-only flux rows, and no need to solve for endpoint jets. In the analytic spectral subclass one may in particular take the common operator rational/polynomial in s (regular on the fixed positive bands at each coefficient) and b_i polynomial in s,z as in the earlier Hermite endpoint constructions. The accepted endpoint-flux donor
optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md
supplies this type of common-adjoint setting and standard Green formula. We do not require that donor's particular endpoint functionals or s³ target.

We prove that any actual full-law equal pair built by this ansatz has (1) false for both groups. This obstruction remains even if only exact cancellation of the actual clipped summed-clear field is required, independently of cross equations.

## 2. Central physical clear identity becomes a finite endpoint primitive relation

Exact equality of the original actual union HIT field on an open registered pose patch implies equality of the derived actual physical clipped clear sum by the accepted exact clear/cross split. As usual de-aperture only at nonzero square factors then continuity suffices. Along the first spatial axis and for sufficiently small r>0 the common spin factor −r² chi_hat(r,0) is nonzero since chi_hat(0)=1. Therefore a necessary identity for this actual pair is
    Σ_i ∫_{B_i} [H_c(rs)+lambda H_c(crs)] F_i(s,r²) ds=0
for all such r. In particular for r<1/c⁴ all clear arguments are strictly active, so H_c equals its analytic primitive
    P(y)=(2/π)[arccos(y)−y sqrt(1−y²)]
with real central branches, continued as a germ near y=0. No propagation across physical cutoff edges or fictitious measured continuation is invoked: this is a necessary identity from the actual field in its central range only.

On each interval integration by parts gives
    ∫ f L_z^*b_i = ∫ b_i L_z f − [C_z(f,b_i)]_(l_i)^(u_i),
    C_z(f,b)=Σ_{j=1}^pΣ_{h=0}^{j−1}(−1)^h D_s^h(d_j b) D_s^(j−1−h) f.
For f=P(rs)+lambda P(crs) the interior term is zero by (a). Write the four spectral endpoints as s_j=c^j, j=0,1,2,3. Let w_j(z) be the signed coefficient multiplying the zeroth derivative f(s_j) in the summed negative Green boundaries (the sign includes whether the endpoint is lower or upper). The coefficients of the higher derivatives are likewise signed rational/polynomial functions of z; no relations imposed on them. Then the central identity has the form
    Σ_{j=0}^3 w_j(r²)[P(c^j r)+lambda P(c^(j+1)r)] + B(r)=0,      (2)
where B is a sum of endpoint terms involving one or more s-derivatives of these same primitives, with their signed Green coefficients.

For each j, one s-derivative of P(ar s) is proportional to −r sqrt(1−(ar s)²), and every higher derivative is rational in r and that radical (evaluated at the corresponding fixed scale). Thus B belongs to the field
    C(r, R_0(r),...,R_4(r)),
    R_h(r)=sqrt(1−c^(2h) r²),
with the central signs. In particular B has no logarithmic primitive term. This remains true with arbitrary finite derivative order and arbitrary rational endpoint coefficient functions of r². Rearrange (2) as
    Σ_{h=0}^4 A_h(r²) P(c^h r)+B(r)=0,                         (3)
    A_h=w_h+lambda w_(h−1),
using w_(−1)=w_4=0. All A_h are single-valued rational functions. We now prove that every A_h is zero as a rational function, regardless of B in the stated radical field.

## 3. Exact independence of the clear primitives modulo the radical field

For distinct positive scales a_h=c^h the branch locations ±1/a_h are all distinct. Consider the holomorphic germs at a real basepoint r_*>0 sufficiently small, with no coefficient poles. The active P(a_h r) is the stated arccos primitive and its corresponding radical with real central signs. Equation (3), initially on a real open interval, is an identity of holomorphic germs.

Fix h. In the complex r-plane take two based paths: a small positive circuit about +1/a_h and a small positive circuit about −1/a_h, each reached along a stem and returned along its reverse, avoiding every branch location and every coefficient pole. Stems can be chosen along the interior real segment between −1/a_h and +1/a_h with small nonintersecting detours around other punctures: these detours do not cross branch cuts of the h-th central germ inside its own segment, so its limiting arccos values along the stems are respectively 0 and π. Equivalently choose each stem in a sufficiently thin neighborhood of that segment within the h-th analytic real branch near every interior real point; possible because the finitely many other punctures, unlike the h-th endpoints, are regular for its branch.

At the + endpoint a_h r=1 the arccos has local square-root form anchored at 0; one circuit maps its central germ θ_h(r)=arccos(a_h r) to −θ_h(r). At the − endpoint a_h r=−1 its local square-root form is anchored at π; one circuit maps θ_h to 2π−θ_h. These identities follow directly from cos θ=a_h r and the simple quadratic expansions of cos at 0 and π, or the corresponding analytic inverse local square-root formulas. Each circuit flips R_h. For any other scale a_k, the circuit about the h endpoint is locally trivial: that point is regular for its primitive and radical; analytic continuation along the outward stem and its exact reverse restores their germs. Single-valued rational coefficients also restore their original germs (poles, if present, were avoided). Thus composing the two selected h circuits in one fixed order changes θ_h by +2π or −2π, and restores R_h. Explicitly continuing −θ_h along the − circuit gives −(2π−θ_h)=θ_h−2π. The opposite order yields +2π. All other primitives and all radicals return to their original germs. Hence P(a_h r) is translated by exactly −4 or +4, since its algebraic term a_h r R_h is unchanged and its coefficient of θ_h is 2/π.

The radical field term B therefore returns exactly to its original germ after the two circuits, as do all A_h and all other P terms. Continue the germ identity (3) along these circuits (the zero germ remains zero), then subtract (3) itself. The resulting germ identity is simply
    ±4 A_h(r²)=0.
A rational function vanishing on a neighborhood where defined vanishes identically. Since h was arbitrary, all A_h=0. This proves independence modulo the specific radical field at these distinct scales, without asymptotic estimates or numerical cancellation. In particular no finite collection of higher endpoint derivative terms from the same clear primitive can conceal a nonzero primitive coefficient.

## 4. Consequence for the selected group covariance

Because A_0=w_0, its vanishing gives w_0=0; recursively A_h=0 implies w_h=−lambda w_(h−1)=0 for h=1,2,3. All zeroth endpoint coefficients vanish identically, and hence also at z=0 by regularity. Applying the Green identity with the smooth constant test f=1 at z=0 on each literal band, its interior term is zero (b), and every positive-order f derivative is zero. Thus the integral ∫_(B_i) F_i(s,0)ds is exactly the sum of the two signed zeroth endpoint coefficients of that band, both now zero. This contradicts (1) for either group.

This rules out all actual centered compact spin pairs in this common-adjoint polynomial/rational endpoint-flux ansatz having different group covariance and identical actual law. The conclusion is stronger than checking earlier derivative-only endpoint functionals: even initially allowed nonzero zeroth flux coefficients are prohibited by the active primitive monodromy. It does not assume vanishing endpoint jets, arbitrary spectral atom contributions, or singular inverse at a physical cutoff.

The same primitive argument applies to distinct finite positive scales generally in this endpoint-flux method, but no global arbitrary-source conclusion is made here. In particular an arbitrary admissible local QA TV-chromatic difference need not have F_i=L_z^*b_i with this finite meromorphic endpoint reduction; its genuinely distributed interior spectral dependence and independent radial orders can evade the finite primitive relation (3). The full-law identifiability question at the exact rank-one endpoint geometry remains open. This is a rigorous proof-method obstruction, not evidence of an actual alias or an information-theoretic necessity theorem. No quantitative noisy, near-contact, or physical realization claim.

Independent audit requested: central actual summed-clear implication, Green endpoint sign and radial analytic field, two-loop branch monodromy with other scales restored, triangular coefficients and constant DC consequence.
