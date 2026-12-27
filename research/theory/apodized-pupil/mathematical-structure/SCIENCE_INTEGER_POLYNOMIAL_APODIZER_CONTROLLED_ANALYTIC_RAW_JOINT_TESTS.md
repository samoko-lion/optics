<!-- Independent mathematical and physical scope reviews PASS. New proof record, not recovered original bytes. -->

# Controlled analytic raw joint tests for integer polynomial pupils: exact PDE necessity and constructive sufficiency by polynomial-kernel approximation

**Author theorem with explicitly restricted analytic class.** Same fixed known integer m>=1 pupil A_m=(1-|xi|²)^m_+, calibrated positive spectral bracket [L,S], L<S, true unit admitted gain/zero displacement, fixed registered square, common compact spatial disk K_R (R>0), broad arbitrary unknown joint positive incident probability P on [L,S] x K_R. Actual exact ordinary HIT/MISS law on open real 2D pose patch. Uses the independently qualified actual clipped ODE and polynomial classifier (conditional on their acceptance). A smooth raw joint test p that fails the associated PDE somewhere in the admitted interior is not identified by complete law. We give a precise class of analytic PDE solutions that **are** identified, by constructing uniform limits of actual identifiable polynomial-kernel tests. No conclusion for arbitrary analytic solutions/local solutions or full closure of the polynomial test span.

Dependencies:
 SCIENCE_INTEGER_POLYNOMIAL_APODIZER_ACTUAL_CLIPPED_ODE_FULL_LAW_RAW_HARMONIC_IFF.md
 SCIENCE_INTEGER_POLYNOMIAL_APODIZER_FULL_LAW_JOINT_RAW_POLYNOMIAL_CLASSIFIER.md
 SCIENCE_INTEGER_POLYNOMIAL_APODIZER_COMPLETE_CENTRAL_ANGULAR_ROWS_FINITE_JET_CLASSIFIER.md

## 1. Exact full-law necessary PDE, not an artificial finite-jet obstruction

Let d=2m+1, L0=∂_s²-(2m/s)∂_s, C=s²∂_s²-(6m+1)s∂_s+4m(2m+1), A=L0+CΔ_x. The admitted clipped physical ODE gives A K_k=0 for every actual K_k(s,x)=H_m(s|k|) exp(-i k dot x), including cutoff and k=0; A1=0. The prior exact polynomial proof uses real compact smooth φ in admitted interior to generate signed density v=A*φ with zero total mass and exact zero actual pre-square Fourier and HIT/MISS differences. This construction is independent of the target's polynomial status.

For any real p smooth enough on a neighborhood of admitted product for A p to be continuous (real analytic suffices, includes mixed s² x² derivatives), if A p has nonzero value somewhere in its interior, choose real compact φ supported where A p has fixed strict sign. Then ∫p v=∫φ A p !=0. Add ±epsilon v to same smooth unit positive baseline with strict reserve on supp v. Exactly as before yields two physically admitted positive unit joint laws with identical *complete actual* square means, differing p integrals. No fixed common spectral marginal is imposed in this model. Thus A p=0 on the admitted interior is necessary. No conclusion from this step that every analytic or smooth PDE solution suffices.

## 2. Controlled analytic indicial branches

Let p be real-valued on real variables and jointly real analytic on a connected rectangular neighborhood I x U of [0,S] x K_R, with I open interval including [0,S], U connected open spatial neighborhood including the disk. For the controlled Taylor class below choose an admitted complex polydisk containing the enclosing real box [-R,R]^2, for the even seed only; the p-domain need not itself be complex globally. Assume A p=0 on admitted interior (L,S) x int(K_R). Multiply by s to clear the single s-denominator; real-analytic identity extends s A p=0 to the connected product I x U. In particular its s=0 Taylor coefficients satisfy the indicial equations. Write p(s,x)=sum_(beta>=0) s^beta p_beta(x) locally at s=0, p_beta analytic in x. Comparing s powers (per fixed x, derivatives legitimate from joint local real analyticity) gives p_1=0 and

  (beta+2)(beta+2-d) p_(beta+2)
      +(beta-2m)(beta-2d) Δ_x p_beta=0,  beta>=0.                     (1)

Exactly as for polynomials: even branch free f(x)=p_0(x) and terminates at s^(2m); odd lower powers vanish below d, free g(x)=p_d(x)=∂_s^d p(0,x)/d!, all later coefficients determined. Recall a_r=(-1)^r h_(2r), r=0..m, b_r=(-1)^r h_(d+2r)/h_d with h_beta the native H_m Taylor coefficients, h_0=1,h_d!=0. These solve recurrence (1) with Laplacian iteration, by the actual native ODE as in preceding classifier. Thus the Taylor expansion is locally

  E_f(s,x)+O_g(s,x)
    = sum_(r=0)^m a_r s^(2r) Δ_x^r f(x)
       + sum_(r>=0) b_r s^(d+2r) Δ_x^r g(x).                          (2)

For arbitrary analytic seeds, the odd series need not converge through s=S (Δ^r g can grow factorially); local series identities are not themselves sufficient for uniform approximation on admitted product. We now impose an explicit approximation envelope.

### Sufficient even and odd seed guards

Even seed f extends holomorphically to some centered complex polydisk {|z_i|<R_i}, R_i>R, as a real-valued restriction on real x. Its multivariable Taylor polynomials f_N of total degree <=N converge uniformly on K_R with all spatial derivatives through order 2m (Cauchy absolute convergence on smaller closed polydisk with R<R_i'<R_i). Therefore E_(f_N) converges uniformly to E_f for all admitted s. This could be weakened to any fixed uniform polynomial approximation of those finitely many derivatives, but the explicit holomorphic guard suffices.

For the odd seed assume either of the following precise sufficient guards:

(A) g entire in two complex spatial variables with real Taylor coefficients t_alpha about origin, satisfying

  |t_(alpha1,alpha2)| <= C T_1^(alpha1) T_2^(alpha2)/(alpha1! alpha2!),
  Λ²=T_1²+T_2²,       S Λ < 1                                      (3)

for finite T_i>=0 (zero means only degree zero in that coordinate). Use total-degree Taylor truncations g_N. For each derivative multiindex beta, absolute termwise summation on |x_i|<=R shows, for all N,

  sup_(K_R) |∂^beta g_N|
     <= C T_1^(beta1) T_2^(beta2) exp(R(T_1+T_2)),

and the same for g. Indeed differentiating truncation coefficient t_(alpha+beta) multiplies (alpha+beta)!/alpha!; resulting absolute series bounded by the product of two exponential series. Thus binomial expansion Δ_x^r=(∂_1²+∂_2²)^r yields

  sup_(K_R) |Δ_x^r g_N|, sup_(K_R)|Δ_x^r g|
       <= C exp(R(T_1+T_2)) (T_1²+T_2²)^r.                          (4)

For fixed r, Δ_x^r g_N -> Δ_x^r g uniformly by ordinary entire Taylor convergence.

(B) a different sufficient convenient spatial Fourier class: g(x)=∫ exp(i κ dot x) dν(κ), where ν is a finite complex signed spatial-frequency measure carried in |κ|<=Λ with SΛ<1, and g real on real x. Then g is entire and its total-degree Taylor polynomials g_N replace exp(i κ dot x) by sum_(j<=N)(i κ dot x)^j/j!. Derivatives commute with integration by compact κ and finite total variation. In particular Δ_x^r of the truncated series equals (-|κ|²)^r the truncated series of degree N-2r (zero if N<2r). Hence (4) holds with constant ||ν||TV exp(Λ R) and the same Λ, and fixed-r derivative convergence. Taylor coefficients real because g real, or impose conjugate-symmetric ν directly. This permits bounded spatial Fourier superpositions with the actual Euclidean frequency guard, not a measured spatial-spectrum separation.

### Convergent full approximation

The known native odd analytic series is analytic for |y|<1 by literal lens branch. Hence B(w)=sum_(r>=0) b_r w^r converges absolutely for |w|<1. In particular ∑|b_r|(SΛ)^(2r)<∞. From (4), each term of O_(g_N) and O_g in (2) is uniformly bounded on [0,S] x K_R by a constant times S^d |b_r|(SΛ)^(2r). All g_N polynomials have only finitely many nonzero Δ^r. Use fixed-r derivative convergence, summable dominating sequence, or explicit finite-head/arbitrary-small-tail argument, to get

  sup_(s,x) in [0,S]xK_R |O_(g_N)(s,x)-O_g(s,x)| ->0.                (5)

Also the infinite odd series defines an analytic function in complex s for each x and |s|<1/Λ (if Λ=0 only r=0 nonzero), with radius >S by strict (3). Both (2) and the original p share their local Taylor coefficients at s=0 by (1); for each x in K_R the original is real analytic on I and generated expression analytic on containing real s interval, so equality near0 extends by 1D identity through [0,S]. Thus the original p is exactly (2) on the admitted product. Conversely one may simply define p by the generated series (2) under these guards; uniform approximation (5) directly gives an identifiable test without needing to posit a separately constructed analytic PDE solution. We do not invoke sufficiency of arbitrary formal or merely local solutions.

Now take actual real polynomials

  p_N=E_(f_N)+O_(g_N).

By prior exact polynomial kernel recurrence every p_N lies in A's polynomial kernel, equivalently finite real central E/O row span, and is exactly identified by actual full law. Equations (4),(5) and even derivative convergence give p_N ->p uniformly on admitted product. For any two positive unit equal-law worlds, |∫p d(P+-P-)| bounded by 2||p-p_N||∞ because each p_N equal, hence zero. This proves exact sufficiency in the stated controlled analytic class without treating unbounded evaluation as stable or assuming all analytic solutions approximate. Together with section 1 this yields PDE necessity plus sufficient controlled analytic PDE membership (if p satisfies the analytic extension and seed guards, PDE is an iff in that class). No general analytic-class closure beyond this proof.

## 3. Explicit nonpolynomial positive joint test

Take f=0, g(x)=cos(κ x_1) with a fixed strictly positive small κ. It meets class (A) with T_1=κ,T_2=0 or class (B) via symmetric two-point ν at ±κ e_1. Choose κ S<1 and κ R<pi/2, and small enough that the native odd shape factor R_m^nat(y)/(h_d y^d)>0 on 0<=y<=κ S, with its continuous value 1 at y=0. Such fixed κ exists since first odd coefficient h_d nonzero and all higher terms start y^(d+2). Then (2) becomes the explicit real test

  p(s,x)=s^d cos(κ x_1) Σ_(r>=0) b_r (-κ² s²)^r
        = cos(κ x_1) R_m^nat(κ s)/(h_d κ^d).                        (6)

Here R_m^nat(y)=(H_m^nat(y)-H_m^nat(-y))/2. On every admitted s in [L,S] and x in K_R this is strictly positive, since s>0, cos positive on guard and normalized odd shape factor positive. It is genuinely nonpolynomial for κ>0 (already in spatial x_1 on any open interval, coefficient nonzero), with nonconstant spectral shape as well. It is a strictly positive raw joint source functional, not an optical probability, and does not require an additional mask or label. Indeed (6) could directly be evaluated from the real part of the identified central odd signed germ at t=κ, consistently with its approximation by finite identifiable polynomial rows. The example is not arbitrary target or normalized covariance recovery.

All guards held fixed; no claim growing m, unknown pupil, extra calibration channels, arbitrary analytic PDE solutions, complete characterization of nonpolynomial continuous tests, open-patch/noisy continuation stability, finite photon counts or physical shear. Actual positive complete-law counterpairs in section 1 use physical clipped ODE and arbitrary unknown incident spectral marginal. No computation or experiment. Independent audit requested.
