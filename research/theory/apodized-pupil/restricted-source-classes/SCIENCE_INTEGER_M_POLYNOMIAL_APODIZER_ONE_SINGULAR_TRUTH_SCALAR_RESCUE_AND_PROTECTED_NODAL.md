# Two support-enforcing corollaries of the fixed integer-m polynomial pupil exact joint theorem

**Author corollaries; conditioned on acceptance of the independently reviewed all-m predecessor.** Fixed known integer m>=1, literal amplitude (1-|xi|^2)^m_+ on normalized circular pupil, known reciprocal-cutoff s in [L,S] subset (0,infinity), unit admitted gain, zero chromatic displacement, registered native square, common compact admitted spatial K subset R^2 (in particular the K_R disk of the predecessor), and arbitrary unknown incident joint positive probabilities P+,P- on [L,S] x K. Actual ordinary HIT/MISS exact mean equality on a nonempty open 2D pose patch. No known common spectral marginal or per-color source normalization. Denote signed difference D=P+-P-, weighted spatial marginal mu_beta(E)=integral_(s,x) in [L,S]xE s^beta dD, and mu_(2r,log) likewise with s^(2r) log s.

Predecessor exact source:
 the corresponding research theorem
 Its formal independent math PASS is same stem _independent_redteam_audit_20261224.md; physical review pending at author seal. These corollaries require the all-angle actual signed parity (6), exterior (15), leading coefficient nonzero, and singular spatial signed-variation joint identification in that source. They do not assume arbitrary-one-singular-world uniqueness.

## 1. One arbitrary singular true support plus one independently fixed positive spectral moment

The parity (6) and exterior (15) yield two useful AC marginals **before assuming singular signed variation**. Indeed for every real unit e, t>=1, parity is

  sum_(r=0)^m (-1)^r q_(m,r) t^(2r) muhat_(2r)(t e)=0,

with q_(m,r)>0, so division by nonzero top q_(m,m)t^(2m), using compact positive s and finite D, gives muhat_(2m)(t e)=O(t^-2) uniformly every e. Bounded zero/low frequencies and Plancherel imply mu_(2m) has H^sigma density for every 0<=sigma<1 in the plane.

Separately, the exact exterior Stieltjes relation (15) on t>=max(2,2/L) is

  0=sum_(j=0)^(2m+1) b_j t^(2j) muhat_(2j)(te)
    -(2i/pi) sum_(r=0)^m (-1)^r q_(m,r)t^(2r) muhat_(2r,log)(te)
    +sum_(n>=1) p_(m,n) t^(-2n) muhat_(-2n)(te).

Here the log t term canceled by the full parity; no lower weighted marginal has yet been set to zero. Crucial top b_(2m+1) is nonzero by the imaginary-ray expansion in predecessor section 5. More explicitly with C_k>0 and alpha_k=2m-k+1/2 in its unexpanded lens formula, this leading coefficient is i times the strictly positive sum

  sum_(k=0)^m C_k integral_0^1 (1-v)^k v^(2alpha_k) dv.

This coefficient follows by dividing its exact imaginary-ray expression by T^(4m+2), dominated convergence and comparison to R_m(-T^2); the sign is positive imaginary because the highest polynomial index 2m+1 is odd. Thus divide exterior by b_(2m+1)t^(4m+2). Every other pure polynomial has degree at most 4m, the log-weight terms degree <=2m with bounded weighted-measure TV, and the negative series is uniformly O(t^-2) using |p_(m,n)|<=1/(pi n) and ||mu_-2n||TV<=2 L^-2n. Consequently muhat_(4m+2)(te)=O(t^-2) all-angle, and mu_(4m+2) also has H^sigma density for 0<=sigma<1. The two constants are fixed-model finite, not uniform in growing m; no estimation of exterior from errors.

Now let P+'s integrated spatial law be supported on a Borel planar null set N subset K (possibly infinite, not necessarily polar, closed, or known). For each beta in {2m,4m+2}, AC of the signed marginal implies exact equality of restrictions as finite positive spatial measures:

  [integral s^beta dP+(s,dx)]|_N = [integral s^beta dP-(s,dx)]|_N.       (A)

This is stronger than matching only a scalar at N. It uses nullity of N, not positivity of the signed difference itself. Put

  M_beta(P)=integral s^beta dP(s,x),   epsilon=P-([L,S]x(K\N)).

Because P+ is wholly supported on N, (A) yields

  M_beta(P-)-M_beta(P+) = integral_(x notin N) s^beta dP-,
  L^beta epsilon <= M_beta(P-)-M_beta(P+) <= S^beta epsilon.          (B)

Thus both these weighted totals are nondecreasing from the singular true world to any positive equal-law competitor. If **either one** M_(2m) or M_(4m+2) is fixed independently and has the same value in both compared worlds, its positive lower bound forces epsilon=0. Both worlds supported on common area-null N now satisfy the predecessor singular signed-variation theorem, hence P-=P+ as full unknown joint probabilities (including their spectra). Equivalently an admitted class with either known scalar incidence moment admits exact one-singular-world identification.

Merely knowing total probability one does not give either weighted scalar equality when spectral marginal is unknown; no such extra measured channel is inferred from ordinary imaging. Without the scalar restriction or an independent support proposition, (A),(B) provide exact partial identification and leakage restrictions only, not arbitrary one-singular-world uniqueness. This genuinely generalizes the m=1 weighted-moment conditional rescue to all fixed m.

## 2. One protected Helmholtz nodal positive truth: all fixed integer m

In the same actual model, suppose some real continuous phi on the compact admitted K and some fixed kappa>0 satisfy:

 (i) phi>=0 everywhere on K;
 (ii) N={x in K: phi(x)=0} is planar area-null, and P+ is supported spatially on N;
 (iii) phi belongs to the uniform closure on K of finite real linear combinations of plane waves of common spatial frequency magnitude kappa (equivalently their real sine/cosine parts).

Then every arbitrary broad positive equal-law P- equals P+ as the full joint measure. There is no known scalar weighted spectral moment premise here, and no observed ring of new categories.

First the actual pre-square Fourier difference

  F(k)=integral H_m(s |k|) exp(-i k dot x) dD(s,x)

is zero for all real k. Indeed the registered square mean difference is real analytic and zero on an open patch, hence zero globally; its Fourier transform is the known square multiplier times the continuous F. That square multiplier (product of axis sinc functions for finite positive side) has nonzero dense complement; continuity recovers F even at its isolated families of zero lines. This is the ordinary actual data model, not an added transfer-function measurement.

For every direction e the actual F(kappa e)=0. Also the signed central parity (6) is entire and evaluated at real kappa gives

  integral Q_m(s^2 kappa^2) exp(-i kappa e dot x) dD =0,

where Q_m(w)=sum_(r=0)^m(-1)^r q_(m,r)w^r. Both identities are therefore true for tests equal to arbitrary finite real linear combinations of same-frequency plane waves (real/imaginary parts), and pass to phi in uniform limit on K by finite D and bounded continuous optical or polynomial weights on [L,S]. No derivatives of the approximants need converge. Hence

  integral H_m(s kappa) phi(x) dD=0,
  integral Q_m(s^2 kappa^2) phi(x) dD=0.                              (C)

Both P+ integrals vanish since phi=0 on its support. Now H_m(y)>=0 everywhere, strictly positive for 0<=y<1, zero for y>=1, by actual overlap of the nonnegative pupil interiors. Since P- is a positive measure and phi>=0, the first vanishing P- integral forces

  P-({(s,x): phi(x)>0 and s kappa<1})=0.

It remains to exclude the part of P- with phi>0 but s kappa>=1. For precisely that exterior range the native even polynomial has a simple strictly fixed sign for **every** m. Using exact untruncated polynomial identity (3) of predecessor (not physical response outside cutoff),

  Q_m(y^2) = (1/E_m) integral_(|xi|<=1) (1-|xi|^2)^m
                      (1-|xi-2y e1|^2)^m dxi .

If y>=1 and |xi|<1 then |xi-2y e1|>=2y-|xi|>1. Thus throughout disk interior the first factor strictly positive and second strictly sign (-1)^m, and consequently

  (-1)^m Q_m(y^2)>0   for every real y>=1.                            (D)

Boundary set has area zero; normalizing E_m>0. On any fixed compact exterior y interval the continuous absolute polynomial value also has a positive floor, though the following exact implication needs no numerical floor. By the active exclusion from first equation of (C), the P- integrand of the second equation after multiplication by (-1)^m is nonnegative almost everywhere and strictly positive wherever phi>0 (only s kappa>=1 remains there). The second vanishing integral therefore forces P-(phi>0)=0. This is exact support equality onto N. Both joint measures now have singular spatial signed-variation marginal, so all-m predecessor identifies full joint. This proof handles both odd and even m without confusing actual extinct OTF with nonzero native even polynomial beyond cutoff.

### Actual useful admitted support examples (not new observations)

One direct example is K exactly the closure of a bounded connected Lipschitz domain D_0 with connected exterior R^2\overline D_0, with positive first Dirichlet eigenfunction phi in H^(1,p)(D_0) for some p>2, real and continuously zero on boundary. Standard first eigenfunction positivity interior; kappa=sqrt(lambda_1)>0. Such boundary has planar area zero, and phi>=0 on closure with zero set precisely boundary. The accepted primary density result Kow, Salo, Shahgholian, "On Positivity Sets for Helmholtz Solutions," Vietnam J. Math. 51 (2023) 985–994, Proposition 2.2 (DOI 10.1007/s10013-023-00646-y; author text https://users.jyu.fi/~salomi/pub/KowSaloShahgholian2022.pdf#page=4), gives global Herglotz-wave approximation of this H^(1,p) solution in H^(1,p)(D_0) for bounded Lipschitz D_0 with connected exterior. No non-eigenvalue exclusion. Sobolev embedding for p>2 on this planar Lipschitz domain gives uniform closure approximation, and each smooth angular-density Herglotz wave is uniformly approximable on the compact K by finite same-frequency plane-wave sums (ordinary uniform Riemann sums of the continuous angular integrand, take real parts). Thus condition (iii) holds without requiring phi to extend C^2 or analytically across the boundary. This is the previously accepted parabolic protected-domain method with the all-m exact sign replacement (D).

For an actual admissible larger disk enclosing but extending beyond a proposed interior nodal surface, phi must still be nonnegative on the entire K (or some separately proved positive competitor support restriction where approximants are valid). No one-world interior-hole confinement is claimed for general m by this argument; a nodal set that is only area-null without a protected sign/approximation certificate does not qualify. All statements concern fixed calibrated known polynomial apodizers and ordinary exact registered-square law, not arbitrary smooth pupils, varying unknown shapes or gains, stable inverse, finite counts, or experiments. Independent mathematical and physical reviews PASS; see accompanying receipts.
