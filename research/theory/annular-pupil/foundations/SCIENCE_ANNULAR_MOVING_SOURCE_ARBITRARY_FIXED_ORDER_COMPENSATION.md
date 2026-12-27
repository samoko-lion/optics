**New recovery-stage exact analytic author proof; independent static PASS.** Each prechosen finite integer m, same fixed broad known calibrated annular prior, moving positive sources with gap Δ_m>0 independent of e (depends m), raw true HIT/MISS contrast O_m(e^m) incl actual cutoff. KL≤B_m N_s e^{2m} for shared bounded causal policy; uniform consistency requires N_s e^{2m}→∞ for EVERY fixed m, equivalently log(1/e)=o(log N_s). No growing m, common Δ_m or optimum/sufficient rate.

# Moving annular source compensation at every separately fixed finite order

**Author-only extension candidate, conditional on independent audit of the quadratic construction.** No order is selected as a function of e, no uniform-in-order constant or target contrast, and no claim of a sharp minimax rate. This donor gives the exact fixed-order optical construction and scope only. It inherits the full rational denominator/physical lift argument in optics_annular_contact_moving_source_endpoint_flux_quadratic_compensation_20261223.md; it is not a second optical experiment.

## 1. Fixed-order parameter and common physical prior

Retain the same known annular operator, fixed q positive on [L,U], unit efficiency, zero phase, normalized cubic selected target τ(s)=s³/Z_τ, Z_τ=∫q(s)s³ ds, common compact source support with positive baseline disk and strict target tensor/support/size reserves, actual registered native square and bounded true HIT/MISS pose set. Contact ρ_c=L/U and e=ρ_c−ρ>0. In particular [1,3], q=1/2, ρ_c=1/3, τ=s³/10. Both compared source worlds share the same known ρ in each experiment.

Fix any integer m≥1 **once and independently of e**. Use the same annular local annihilator L_{ρ,z}, rational endpoint functionals B_U,B_L, same fixed spectrum and endpoints, and same fixed compact spatial bump and positive radial baseline as in the separately sealed quadratic donor. Its rational construction with literal repeated edge factors, z=0 algebraic removals, normalized polynomial E_ρ clearing endpoint-jet and A_ρ B_ρ denominators, and Green boundary interpolation applies to any polynomial endpoint multipliers having value one at DC. We explicitly give those multipliers below and verify the only new optical estimate. All coefficients may depend on m, but must be bounded for ρ in a fixed compact one-sided neighborhood of ρ_c once m is fixed.

## 2. Exact uniform polynomial root matching

Let z=|k|², X=1−U²z, D=z[(L/ρ)²−U²]≥0, and a_j=binom(2j,j)/4^j. Define

P_{U,m}(ρ,z)=X^m,
P_{L,m}(ρ,z)=∑_{j=0}^{m−1} a_j D^j X^{m−j}.

These are actual polynomials in z of degree at most m with smooth coefficients in ρ, and both equal one at z=0. At contact D=0 both equal X^m. For the *physical* active endpoint square-root branches the weighted boundary residual is precisely

R_{ρ,m}(z)=X^m sqrt([X]_+)−P_{L,m}(ρ,z) sqrt([X−D]_+).

This is the correct active-edge expression even where one endpoint cutoff has moved past the other. On the common optical support 0≤z≤L^{-2}, one has 0≤D≤C e uniformly near contact (fixed L,U,ρ_c), by differentiating the scalar function (L/ρ)² on a fixed compact positive ρ interval. Take e sufficiently small that D≤1.

For X≤0 both roots vanish. For 0<X≤2D, use 0<a_j≤1 and X≤2D:

|X^m|+|P_{L,m}|
≤2^m D^m + ∑_{j=0}^{m−1}2^{m−j}D^m
≤C_m D^m.

Each root is ≤sqrt(2D), so |R_{ρ,m}|≤C'_m D^{m+1/2}≤C'_m D^m. This explicitly covers the whole gap 0<X<D where only the outer branch is active. If X>2D, t=D/X∈[0,1/2) and

R_{ρ,m}=X^{m+1/2}[1−sqrt(1−t) ∑_{j=0}^{m−1} a_j t^j].

Since (1−t)^{-1/2}=∑_{j≥0}a_j t^j, the bracket is nonnegative and bounded by 2t^m, from summing the geometric tail with a_j≤1. Therefore |R_{ρ,m}|≤2 D^m sqrt(X)≤2D^m. At D=0 the residual is exactly zero, and the two edge expressions agree by continuity. Thus for every separately fixed m,

sup_{0≤z≤L^{-2}} |R_{ρ,m}(z)|≤C_m e^m.                  (1)

This is a genuine uniform bound through both moving cutoff edges. It is not a Taylor approximation whose remainder excludes the moving gap. For m=2 it is exactly the previously proposed P_U=X², P_L=X²+DX/2 construction.

## 3. Green realization with fixed degree at each m

Use the new prescribed rows P_{U,m}B_U, P_{L,m}B_L in the quadratic donor's endpoint triangular Green solve. Only their polynomial numerators change; the rational denominators are still the literal edge factors and the finite endpoint powers of c_4. One can use the same chosen normalized product E_ρ for all these rows (or a separate such product for the fixed m), including explicit clearing of A_ρ B_ρ and E_ρ(0)=1. For fixed m the eight cleared endpoint jets have fixed finite polynomial-in-z degree and smooth bounded ρ coefficients throughout the compact neighborhood. Ordinary fixed-endpoint Hermite interpolation gives b_{ρ,m}(s,z) polynomial in s of degree at most seven, polynomial in z of fixed finite degree, smoothly dependent on ρ. Put

F_{ρ,m}(s,z)=L_{ρ,z}^* b_{ρ,m}(s,z)=∑_{j=0}^{M_m} z^j f_{ρ,m,j}(s)

with M_m finite and fixed once m is chosen. Its coefficient functions are uniformly bounded and smooth in (s,ρ) on the closed spectral interval and one-sided compact ρ-neighborhood. No high-order computation or m-dependent geometry is called for.

Exactly the inherited distributional Green identity, with all internal edges handled by the fixed edge powers, gives

∫_L^U H_ρ(rs) F_{ρ,m}(s,r²) ds
= [4r/(π(1−ρ²))] r² (E_ρ A_ρ B_ρ)(r²) R_{ρ,m}(r²).

The cleared product is a smooth polynomial with a uniform bound on the compact optical support. Exceptional endpoint/pole frequencies follow by continuity exactly as in the quadratic proof. The left physical transfer is zero above |k|=1/L. Hence (1) gives the uniform whole-real-Fourier mixture bound O_m(e^m) for this genuine adjoint, not merely for an abstract edge function.

The two polynomial multipliers are still one at z=0, so the exact DC calculation is unchanged:

∫_L^U s³ f_{ρ,m,0}(s) ds
=54(ρ^{-2}−1)(1+ρ^{-1})/(UL)>0.

The row is uniformly positive as e→0 for fixed L,U. This does not imply uniform-in-m physical target separation, since the admissible amplitude may decrease with m.

## 4. Actual sources and fixed-order target separation

Keep the very same compact even unit bump χ, T=∂_1²−∂_2², and uniformly positive baseline support in the fixed prior. The signed conditional density increment is

b_{ρ,m}(x|s)=q(s)^{-1}∑_{j=0}^{M_m} f_{ρ,m,j}(s) (−Δ_x)^j Tχ(x).

For each fixed m, this is a finite sum of derivatives of the same bump, bounded uniformly in (x,s,ρ) on the compact sets, and with support in the very same smaller disk. The exact conditional mass and centroid vanish; the trace-free second moment comes only from j=0. Choose a small constant a_m>0 depending on m but not e, to keep f_{±,ρ,m}=f_0±a_m b_{ρ,m} nonnegative, unit conditional densities with the fixed support, tensor and inverse-pullback reserve. This is possible for every fixed m because the uniform bound is finite for that m and the baseline has strict room. If one also imposed a fixed finite C^k spectral cap with strict baseline room in the uniform-q version, each separately fixed m's smooth coefficients similarly have uniform finite derivatives up to k and one could decrease a_m further. No general fixed all-order norm or endpoint-vanishing restriction is claimed. The broad compact positive source prior does allow these profiles, as it allowed the touching endpoint lift.

Their actual selected covariance contrast is

(4 a_m/Z_τ) [54(ρ^{-2}−1)(1+ρ^{-1})/(UL)] diag(1,−1),

with fixed trace and zero centroids, and therefore a true shear separation Δ_m>0 uniformly for all sufficiently small e, under the same strict selected isotropy and size pullback. Δ_m may be extremely small and depends on the order through a_m. It is not allowed to shrink with e for that fixed m.

The actual Fourier difference between those positive sources is the common bounded Fourier-spin bump factor times the adjoint integral above, O_m(e^m) on the fixed optical support, exactly zero outside. Multiplying by the actual square transfer and absolutely inverting gives true additive raw HIT mean difference O_m(e^m) uniformly over real poses; MISS is its negative. The strictly positive HIT and MISS floors in the fixed declared bounded pose set hold uniformly by compact support and annular normalization/analyticity near ρ_c. Applying the same pairwise Bernoulli and conditional-chain argument yields KL≤B_m N_s e^{2m}, with fixed finite B_m for a given order. An identical conditional matched point kernel gives zero extra information and all its incidences remain charged if included. The pairwise risk conclusion is

worst RMSE ≥ Δ_m/(2√2) exp(−B_m N_s e^{2m}/2)

for this fixed order and pair family. In particular this is a legitimate stronger polynomial-order obstruction when m is separately fixed above two, *if* the new arbitrary-fixed-order donor and the quadratic ancestor pass independent audit.

## 5. Boundary

We have not established a bound uniform in m for the high spatial derivatives, the amplitude, or the covariance contrast. In particular do not pick m=m(e), assert a fixed positive Δ independent of m, or infer a stretched-exponential per-pair discrepancy with a fixed target gap. The mathematical construction is one finite order at a time in the same broad source class. Whether combining these fixed-order statements yields a qualitative count requirement for uniform consistency must check that one and the same declared prior admits each fixed order, and must be stated separately after independent audit. There is no implication about resolving the same pair under active spectral HIT labels, different point states, captured-normalized counts, or a practical finite device measurement.
