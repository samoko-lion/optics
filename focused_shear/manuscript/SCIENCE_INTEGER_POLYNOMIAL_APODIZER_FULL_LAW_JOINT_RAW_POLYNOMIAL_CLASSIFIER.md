<!-- Independently reviewed mathematics and physical scope PASS, including the previously conditional clipped ODE and central rows; see paired review documents. New proof record, not recovered original bytes. -->

# Exact full-law raw joint polynomial classification for a fixed integer polynomial pupil, conditional on the actual clipped ODE

**Author theorem, conditioned on the all-m actual clipped optical ODE pending its independent review.** For every fixed known integer m>=1 pupil A_m=(1-|xi|²)_+^m, true unit admitted gain, zero chromatic displacement, known fixed positive compact calibrated cutoff bracket [L,S] with L<S, same registered native square, and compact admitted spatial K having nonempty interior, compare arbitrary positive unit joint laws P(ds,dx) on [L,S] x K, arbitrary unknown spectral marginal and spatial-spectral dependence. Exact ordinary complete HIT/MISS mean law on any nonempty open real 2D pose patch identifies a real raw joint polynomial test P↦∫p(s,x)dP **if and only if** p belongs to the finite real algebraic span of the central even and odd angular row polynomials (3),(4) of Response's donor. Unlike a finite-summary nonidentification, necessity here uses actual full-law positive compact equal-law pairs via the clipped ODE adjoint. The classification is conditional on the stated all-m optical ODE, not an assertion of unreviewed transfer calibration or arbitrary spectral priors.

Inputs:
- SCIENCE_INTEGER_POLYNOMIAL_APODIZER_COMPLETE_CENTRAL_ANGULAR_ROWS_FINITE_JET_CLASSIFIER.md (Response author), my exact math PASS same stem _independent_math_audit_20261224.md. Actual central even and odd signed native coefficient rows and all odd coefficients established.
- optics_fixed_compact_radial_polynomial_apodizer_integer_m_native_even_polynomial_exact_beta_coefficients_first_odd_and_outer_edge_physical_forward_theorem_20261224.md gives literal H_m and physical edge order 2m+3/2.
- Redteam all-m actual clipped ODE author antecedent SCIENCE_INTEGER_POLYNOMIAL_APODIZER_ACTUAL_CLIPPED_ODE_FULL_LAW_RAW_HARMONIC_IFF.md (13,905 B), pending independent reviews. The exact necessary identity used here is explicitly (1) below; its L1 equals -C in (2). No implication from an unreviewed optical model; this note proves the algebraic and positive-law classifier conditional on that identity for the actual clipped physical H_m.

## 1. Actual ODE and its exact optical joint-kernel annihilator

The proposed exact physical clipped ODE is, for y>0 including extinction region in the classical C² or equivalent weak sense,

  (1-y²) H_m''(y) + [(6m+1)y-2m/y] H_m'(y)
                         -4m(2m+1)H_m(y)=0 .                       (1)

Here H_m is literally zero on y>=1. The actual established edge order 2m+3/2>2 gives H_m and first two derivatives continuous to zero at y=1, so an ODE on active 0<y<1 together with zero outside does yield (1) across that edge, without boundary distributions. Near zero the native analytic function supplies its signed Taylor series; for y=0 the following separate k=0 test avoids the 1/y notation.

Set d=2m+1 and define on the product domain s>0

  L0 = ∂_s² - (2m/s)∂_s,
  C  = s²∂_s² - (6m+1)s∂_s + 4m(2m+1),
  A  = L0 + C Δ_x .                                                  (2)

Equivalent convention L1=-C makes A=L0-L1Δ_x; signs fixed as in (2). The actual monochromatic pre-square coefficient is K_k(s,x)=H_m(s|k|)exp(-i k dot x). For fixed real k, t=|k|>0, multiply (1) at y=st by t² after using ∂_sH_m(st)=t H'_m(st), ∂_s²=t² H''_m(st). Exactly

  (L0 - t² C) H_m(st)=0.

Here L0 - t² C is ∂_s² weighted (1-s²t²), first derivative coefficient (6m+1)st²-2m/s, and scalar -4m(2m+1)t², precisely scaled (1). Since Δ_x exp(-i k dot x)=-t² exp(-i k dot x), (2) gives A K_k=0 at every real k and across actual physical extinction. At k=0, K_0=1 and A1=0 directly. Thus any smooth compactly supported φ in the admitted interior product yields a genuinely invisible real signed joint density

  v=A*φ,      ∫K_k(s,x) v(s,x)ds dx=∫(A K_k)φ ds dx=0 for all k.     (3)

Formal adjoint is with Lebesgue ds dx, not a known spectral density. Explicitly L0*=∂_s²+∂_s[(2m/s)·]; C*=∂_s²(s²·)+∂_s[(6m+1)s·]+4m(2m+1), and A*=L0*+Δ_x C*. All coefficients smooth on s in compact positive admitted interval; integration by parts uses φ compactly supported away both band ends and admitted spatial boundary. Since actual K is C² in s across moving cutoff, smooth in x, these identities are classical; no false propagation of a native nonphysical exterior measurement is needed. Also ∫v=∫φ A1=0. Equation (3) kills the actual clipped pre-square field, hence same actual square HIT/MISS everywhere, not only finite or central germ agreement.

If a real polynomial p(s,x) fails A p=0, then A p is a polynomial times possibly s^-1, analytic on s>0. Its nonzero locus intersects every nonempty admitted open product box (multiply by s; nonzero real polynomial cannot vanish on any open set). Choose real nonnegative smooth compact φ in a smaller box where A p has strict fixed sign. Then v=A*φ is smooth compact bounded, ∫p v=∫φ A p nonzero, and v mass zero by (3). Take smooth nonnegative unit baseline density p0 strictly positive on supp v inside the admitted product (smooth compact plateau in larger interior box, then normalize). For sufficiently small epsilon>0,

  P^\pm=(p0 ± epsilon v) ds dx                                       (4)

are actual positive normalized compact incident joint laws, identical actual full clipped Fourier/square HIT/MISS laws by (3), differing target p moments by 2epsilon ∫p v !=0. Thus A p=0 is a necessary condition for full-law identifiability of every polynomial test. This construction allows the unknown spectral marginal to vary; it does not automatically establish aliases in a prior with separately fixed q or per-color-mass constraints.

## 2. Complete polynomial kernel of A

Write p(s,x)=sum_(beta>=0) s^beta p_beta(x), finite sum of ordinary real polynomials in plane x, with absent coefficients taken as zero. L0 on a monomial s^beta gives beta(beta-d)s^(beta-2); C is diagonal on s powers with eigenvalue

  c(beta)=beta²-(6m+2)beta+4m(2m+1)
          = (beta-2m)(beta-2d).

Consequently A p=0 on any admitted open s range iff the coefficient of s^-1 vanishes (forcing p_1=0 because d>=3) and the following coefficient recursion holds for every integer beta>=0:

  (beta+2)(beta+2-d)p_(beta+2)
    + (beta-2m)(beta-2d) Δ_x p_beta = 0 .                             (5)

The beta=0 L0 term contributes no s^-2. To justify coefficient comparison, multiply by s to get ordinary real polynomial vanishing on an open product; all coefficients then vanish identically.

**Even s powers.** p_0(x) arbitrary. For beta even, denominator (beta+2)(beta+2-d) nonzero (d odd). The recursion determines p_2,...,p_(2m) by repeated spatial Laplacians of p_0. At beta=2m the factor c(beta)=0 forces p_(2m+2)=0, and every higher even coefficient then zero. This holds also when Δ^r p0 vanishes earlier. No extra constraint on p0.

**Odd s powers.** p_1=0, by (5) all odd coefficients 1,3,...,d-2 vanish (induction stops just before beta=d-2, where next denominator zero). At beta=d-2 the equation is identically zero since p_(d-2)=0; p_d(x) is a free arbitrary polynomial. For each subsequent odd beta>=d, denominator nonzero and c(beta) also nonzero (both its roots are even). Thus p_(d+2r) is a fixed nonzero scalar times Δ_x^r p_d. This recursion terminates for any polynomial p_d because Δ^r lowers degree by 2 and eventually vanishes. No other resonance or free odd base.

Therefore every polynomial solution has uniquely determined form

  p(s,x)=Σ_(r=0)^m α_r s^(2r) Δ_x^r f(x)
          + Σ_(r>=0) γ_r s^(d+2r) Δ_x^r g(x),                        (6)

where f=p0 and g=p_d arbitrary real plane polynomials, α0=γ0=1, remaining coefficients from (5), second sum finite for each g. Conversely this expression satisfies all recursions including both resonance levels and the forced even termination, so describes the entire polynomial kernel.

## 3. Exactly the already observable Response central E/O rows

No new coefficient calibration is needed. On native |y|<1 (1) is analytic ODE for H_m^nat(y) away y=0, and multiplying by y² clears the puncture for analytic coefficient comparison. If h_beta is its Taylor coefficient at y^beta, then

  (beta+2)(beta+2-d) h_(beta+2)
     = (beta-2m)(beta-2d) h_beta .                                   (7)

Derive by writing (1) as (D_y²-2m/y D_y)H - (y²D_y²-(6m+1)yD_y+4m(2m+1))H=0; compare y^beta. Thus (5) differs from (7) only by a minus sign for each Laplacian recursion step. Since even h_0=1, odd first h_d=c_(m,0)!=0, h_odd below d zero, (6) coefficients are exactly

  α_r=(-1)^r h_(2r)=a_r,
  γ_r=(-1)^r h_(d+2r)/h_d=b_r

in Response's already independently reviewed normalization. This uses the same actual native operator, not a new sign convention or hypothetical independent rows.

The real plane-polynomial basis consists of constant/radial monomials |x|^(2ell), and real/imaginary parts of ζ^n |x|^(2ell) with ζ=x_1+i x_2, n>=1, ell>=0: ordinary complex monomials in ζ,conjζ form a polynomial basis since invertible linear coordinate change. For complex basis f(x)=ζ^n |x|^(2ell),

  Δ_x^r f=4^r (ell)_under_r (n+ell)_under_r ζ^n |x|^(2(ell-r)) for r<=ell;
  Δ_x^r f=0 otherwise.

This follows from Δ_x=4∂_ζ∂_conjζ, and real/imaginary parts commute. Hence with this f and g=0, (6) is exactly the integrand of Response even row E_(n,ell); with f=0 and this g it is exactly odd row O_(n,ell). Conversely any arbitrary real f,g are finite real combinations of that basis, so (6) consists **exactly of finite real linear combinations of those actual observable row polynomials** (constant included by E_(0,0)). Independent Response proof determines each such row from actual signed central germ coefficients of full ordinary square means; all are therefore identified. This establishes sufficiency of A p=0, not assumed merely from adjoint necessity.

Combining (1)–(7) and positive alias (4), the conditional exact full-law classifier is

  p(s,x) raw real polynomial identifiable
    iff A p=0
    iff p in the finite algebraic real span of central even and odd angular row polynomials.

In particular for any source-only plane polynomial p(x)=f(x), A p=C(1)Δ f=4m(2m+1)Δ f, so harmonic polynomials are exactly the identifiable unweighted spatial polynomials in this fixed known model, agreeing with separately obtained harmonic iff route. But this is a strictly richer joint-polynomial classifier including e.g. leading weighting s^d times harmonic tests and the many mixed raw rows in (6). It establishes that **for finite joint polynomials** no topology/closure of all infinite exact germs or further physical field data can enlarge this finite algebraic span, because every outside test now has genuine actual full-law positive alias, not merely finite-summary counterexamples. No converse for arbitrary continuous/nonpolynomial tests is asserted.

All assumptions fixed: known calibrated integer polynomial pupil, true unit incidence, compact positive nondegenerate s interval and spatial interior for necessity, arbitrary unknown joint spectral marginal, actual complete registered open-pose HIT/MISS means. For sufficiency alone no interior positivity reserve needed. This note neither assumes variable pupils or arbitrary unknown gains/shifts, nor common fixed q constraints, and does not identify centered covariance, selected-target, physical shear, finite-noise or statistical risk. Exact proof conditional on independently qualifying all-m clipped ODE (1); request independent mathematical/physical review before incorporation. No numerical execution.
