<!-- Independent mathematical and physical scope reviews PASS; direct clear weak edge. New proof record, not recovered original bytes. -->

# Direct unobscured clear pupil (m=0): exact complete-law raw joint polynomial classifier and known-spectral-marginal quotient

**Author exact theorem conditional on acceptance of direct clear clipped W^(2,1) ODE (not an extrapolation from m>=1).** Fixed known normalized clear disk/Airy pupil, calibrated positive nondegenerate reciprocal cutoff s∈[L,S], 0<L<S, true unit admitted gain, zero chromatic displacement, same registered finite square, compact admitted spatial disk K_R with R>0 and interior. Unknown positive true incident joint probability P(ds,dx) on [L,S] x K_R with arbitrary spectral/spatial dependence. Actual ordinary exact HIT/MISS mean law on nonempty open real 2D pose patch. First prove exact raw real joint polynomial information when spectral marginal arbitrary unknown. Separately when full spectral marginal q is independently known fixed (positive density floor on some open subinterval), prove the quotient characterization with exact q-preserving positive full-law aliases. No centered covariance, physical shear or finite-count/statistical result.

Direct edge antecedent:
 SCIENCE_CLEAR_PUPIL_SHARP_MONOCHROME_DISK_THRESHOLD_SAME_SPATIAL_MARGINAL.md
This proof repeats the exact relevant clear formulas and weak regularity, not relying on positive integer pupil C² edge. Methodologically analogous but separate from all-m>=1 polynomial classifier:
 optics_fixed_integer_polynomial_apodizer_clipped_ODE_adjoint_exact_full_law_raw_joint_polynomial_classifier_finite_central_angular_row_span_20261224.md .

## 1. Actual clear transfer and true full-law smooth compact adjoint

Actual physical normalized clear OTF H(y)=1−(4/pi)∫_0^y sqrt(1-u²)du for 0<=y<=1 and zero for y>=1. On active y>0, H'=-4/pi sqrt(1-y²), H''=4y/[pi sqrt(1-y²)]. At y=1 H and H' meet zero continuously; H'' has integrable edge singularity, no jump delta. For any t>0, h_t(s)=H(st) belongs to W^(2,1) on compact positive s interval, C¹ with h_t' absolutely continuous, and equals zero wherever st>=1. Its literal clipped ODE is

  (L0−t² C)h_t=0 a.e., L0=∂_s², C=s²∂_s²−s∂_s.                    (1)

Indeed (1−y²)H''+yH'=0 by displayed direct derivatives on active y; inactive derivatives zero and weak edge no singular measure. Scaling gives (1), and t=0 constant h_0=1 also satisfies. No C² at edge assumed.

Set A=L0+CΔ_x. For each real k, t=|k|, K_k(s,x)=h_t(s)exp(-i k dot x) is weakly annihilated by A. Thus any real φ∈C∞_c((L,S) x int(K_R)) gives smooth compact signed density v=A*φ with exactly zero total mass (A1=0), and

  ∫ K_k v ds dx = 0 for every real k .                               (2)

To check weak IBP without C²: A*=∂_s²+Δ_x[(s²·)_{ss}+(s·)_s]. First integrate x against exp(-ik dot x); compact φ and ordinary integration by parts move Δ_x to factor -t². Remaining s integral for ψ_k(s)=∫φ(s,x)exp(-ik dot x) dx smooth compact equals

  ∫ h_t[ψ_k″ - t²((s²ψ_k)″+(sψ_k)′)] ds
    = ∫ [(L0−t² C)h_t] ψ_k ds =0

by W^(2,1) weak integration by parts. This proves actual (2) through moving cutoff; no use of nonphysical native extinction values. Same actual square multiplier then gives same ordinary HIT/MISS law all real poses.

For any real polynomial p failing A p=0, A p polynomial nonzero hence has fixed strict sign somewhere inside any nonempty admitted open product. Choose compact nonnegative real φ there. Then ∫p v=∫φ A p !=0, and with smooth unit positive baseline having strict floor on supp v, perturb ±epsilon v to obtain actual positive unit compact counterpairs, identical complete actual law by (2), distinct p moment. Broad unknown spectral marginal permits this perturbation. Consequently A p=0 necessary for full-law polynomial identification (not a finite-summary counterpair argument).

## 2. Entire polynomial kernel, clear indicial roots 0 and 1

Write p(s,x)=sum_(beta>=0) s^beta p_beta(x), finite ordinary real polynomial coefficient functions of x, absent coefficients 0. Then L0 s^beta=beta(beta−1)s^(beta−2), C s^beta=beta(beta−2)s^beta. No negative s-power contributions at beta=0,1 because L0 annihilates both. Comparing s powers yields

  (beta+2)(beta+1)p_(beta+2) + beta(beta−2) Δ_x p_beta=0
  for beta=0,1,2,... .                                               (3)

All forward denominators nonzero; two independent branches p_0(x),p_1(x) arbitrary. At beta=0 equation forces p_2=0 regardless p0. All later even coefficients zero. No extra even resonance issue at beta=2: its input p2 already zero, next p4=0. For odd beta=1,3,5,..., multiplier beta(beta−2) never zero, each odd coefficient recursively fixed by Laplacian of prior odd one and nonzero scalar. This terminates for any polynomial p1 because repeated Δ_x nilpotent on finite polynomial degree. Thus exactly

  p(s,x)=f(x)+sum_(r>=0) b_r s^(1+2r) Δ_x^r g(x),                    (4)

f=p0, g=p1 arbitrary real plane polynomials, second sum finite. Conversely these satisfy (3) with zero outside finite range. Explicit b_r below, b0=1. No third free branch.

## 3. Clear signed central rows and exact sufficiency of PDE kernel

Actual square mean has compact Fourier support ≤1/L and thus real analytic in pose; equality on open patch identifies whole mean. Known square Fourier multiplier nonzero near 0 supplies actual F(k) there. For fixed real direction e, true positive and negative nearzero rays give genuine signed analytic native integrals ∫H^nat(±st) exp(-it e dot x)dP with same source phase, using compact s and x/protected central |t|<1/S. The native clear function equals 1+R(y), odd

  R(y)=-(4/pi)∫_0^y sqrt(1-u²)du, analytic |y|<1.

The half-sum yields exact total spatial Fourier factor G_e(t)=∫exp(-it e dot x)dP near0, hence entire unweighted integrated spatial measure by compact Fourier analytic identity/Fourier uniqueness. All f(x) polynomials are observed; in fact all well-defined pure spatial raw tests of that measure are identified. The half-difference W_e(t)=∫R(st)exp(-it e dot x)dP has odd optical coefficients

  c_r = coefficient of y^(1+2r) in R(y)
      = -(4/pi) (-1)^r binom(1/2,r)/(2r+1),  r>=0.

All nonzero, c0=-4/pi, and each c_r>0 for r>=1 since generalized binomial sign (-1)^(r-1). Define

  b_r=(-1)^r c_r/c0 = binom(1/2,r)/(2r+1),   b0=1,b1=1/6,b2=-1/40.  (5)

These are exactly odd coefficients in polynomial PDE solution (4): native ODE (1) inside cutoff gives analytic series recurrence ((beta+2)(beta+1)) h_(beta+2)=beta(beta−2)h_beta. Sign flip in (3) per Laplacian yields (-1)^r c_r/c0 starting beta=1. Even branch H^nat even part exactly1 as earlier.

Let ζ=x_1+i x_2 and e_theta=(cosθ,sinθ). Angular coefficient of source phase has exact Taylor series

  (1/(2pi))∫e^(inθ) exp(-it e_theta dot x)dθ
   = (-i)^n Σ_(j>=0) (-1)^j t^(n+2j) ζ^n |x|^(2j)
                           /[2^(n+2j) j!(n+j)!], n>=0 .

Proof Taylor expansion e·x=(ζe^-iθ+ζbar e^iθ)/2 selects ζ^(n+j)ζbar^j. Series uniform on compact source and protected t disk. Normalize odd coefficient at t^(1+n+2ell) in angular W_e by i^n(-1)^ell 2^(n+2ell) ell!(n+ell)! / c0. The actual known odd row is

  O_(n,ell) = Σ_(r=0)^ell b_r 4^r(ell)_under_r (n+ell)_under_r
                  ∫ s^(1+2r) ζ^n |x|^(2(ell-r)) dP.                (6)

Each normalization is deterministic exact coefficient extraction; no separately measured angular/differential channel. Here b_r given (5) all nonzero; complex rows split real/imaginary. In polar polynomial basis f=ζ^n|x|^(2ell), repeated Laplacians give Δ_x^r f=4^r(ell)_under_r(n+ell)_under_r ζ^n |x|^(2(ell-r)), zero beyond ell. Thus (6) precisely realizes odd kernel sum in (4) for g this monomial. Real/imag components of these monomials (n=0 real radial, n>=1 conjugate pairs) form basis of all real plane polynomials. Therefore any ordinary polynomial kernel solution (4) is a finite real linear combination of already known pure spatial tests and actual odd rows (6), and is identified. Conversely outside kernel gives positive complete actual aliases by section1. Exact classifier with arbitrary unknown spectrum:

  p raw real joint polynomial identifiable
    iff A p=0
    iff p lies in finite real span of pure spatial polynomial and odd rows (6).

No need topological closure to establish sufficiency for these finite polynomial targets. Pure spectral polynomials identifiable exactly span{1,s}, since A p(s)=p''(s), derivative zero iff affine s. Pure spatial polynomials all identifiable, consistent with genuine recovered unweighted spatial measure (unlike positive integer m≥1 differential even part). Mixed raw joint tests outside (4) have exact full-law counterpairs. No assertion all continuous nonpolynomial joint tests characterized.

## 4. Independently known full spectral marginal: exact polynomial quotient

Now change prior: full effective/incident spectral probability marginal ν=q(s)ds is fixed known, with q positive continuous on [L,S] (sufficient, can weaken to nonzero lower density floor on some open subinterval even if other parts of ν arbitrary). Unit gain ensures this is the true marginal, not normalized-after-loss. Conditional spatial laws still broad compact arbitrary positive. We prove exact raw joint polynomial criterion

  p identifiable under fixed ν
     iff A p is a polynomial depending only on s
     iff p belongs to ker_polynomial(A) + R[s].                    (7)

Sufficiency: if Ap=w(s) polynomial s-only, choose polynomial r(s) with r''(s)=w(s) by two elementary integrations. Since Δ_x r=0, A r=L0 r=r″=w(s). Thus p−r∈kernel already identified from actual law by section3, and ∫r dν given. Conversely any such sum satisfies (7). No fixed density regularity needed in this direction.

Necessity under the specified positive floor: if Ap not s-only, some spatial partial derivative ∂_(x_j)(Ap) is a nonzero polynomial in s,x. Choose admitted open box inside positive q-floor subinterval and spatial interior; this derivative cannot vanish throughout by polynomial identity. Take smooth compact nonnegative real ψ where derivative fixed strict sign, and φ=∂_(x_j)ψ. Then ∫_x φ(s,x)dx=0 at every s. With v=A*φ as before, actual complete-law null and zero total mass, and

  ∫p v ds dx = ∫φ A p ds dx
                    = -∫ψ ∂_(x_j)(A p) ds dx != 0.

Crucially spectral marginal perturbation vanishes pointwise in s:

  ∫_x v(s,x)dx = ∂_s² ∫_x φ(s,x)dx
                    + C* ∫_x Δ_x φ(s,x)dx =0

since each term integrates spatial derivative of compact test or derivative of zero. Choose smooth spatial probability density w compact in K_R and positive on projection of supp v; baseline actual P0=ν⊗w(x)dx has positive lower density on compact perturbation support by local q floor. Thus P±=P0±epsilon v ds dx for sufficiently small epsilon are positive normalized actual joint laws with **exactly the same entire given spectral marginal ν**, not only finitely many moment rows. They differ target p, same complete actual square law by (2). This proves necessity. Known q need not appear in s adjoint; we integrate in ds dx and add bounded joint density to positive actual baseline. If q positive continuous on whole bracket, required local floor automatic. If fixed spectral marginal is purely atomic/thin with no interval density reserve, necessity construction not admitted; no blanket classification asserted there (finite spectral-atom theorem separately identifies full joint when both spectra finite).

Equivalently fixed q enables spectral polynomial quotient of unknown-spectrum kernel, not an arbitrary enlargement of mixed rows. Pure spatial law already known from actual clear even germ, pure spectral law independently known by prior. For example raw test s|x|² can then be recovered from odd row at n=0,ell=1 since other term is known ∫s³ dν; this is raw joint moment only, not centered covariance/physical shear. No finite noise calibration or external information claim.

All proofs actual fixed-budget-independent exact known clear pupil ordinary laws and broad compact positive conditional priors with nondegenerate spectral interior reserve for alias necessity. No arbitrary pupil, spectral gain, finite counts, covariance or statistical bridge. Independent mathematics and physical review requested. No computation/experiment.
