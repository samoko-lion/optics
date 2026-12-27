> Archived author-only static independent PASS, specified calibrated quadrature-core model only. No optical run/device claim.

# The frozen quadrature touching pair is not an alias after a known nonquadrature perturbation

**New narrow exact analytic consequence, pending independent readback.** Apply the independently passed degree-four phase-core touching pair unchanged, and the exact normalized complex-coefficient autocorrelation. This shows failure of that *specific* sum-only null when a real mixed coefficient is restored. It is not a classification of the new operator, does not exclude other positive aliases, and does not transfer any quantitative count or practical calibration threshold. No optical evaluation or numeric run.

## Fixed pair and known actual forward state

Use the accepted quadrature-core degree-four positive pair (optics_quadrature_phase_core_touching_explicit_degree4_positive_pair_relative_contrast_candidate_20261223.md): \(\rho=1/2\), uniform \(s\in[1,2]\), zero displacement, common registered square, unit throughput at the declared normalized admitted plane, fixed \(R=40\) source scale and positive amplitude \(\epsilon_R\). The original complex pupil is \(D_1+iD_{1/2}\) up to its known passive scalar. Its normalized physical diagonal-sum transfer is
\[
 H_{\rm q}(y)=\frac{H_c(y)+(1/4)H_c(2y)}{5/4}.
\]
The exact proved source pair has Fourier contrast after pupil proportional to \(\widehat{T\chi_R}(k)\int_1^2 H_{\rm q}(rs)F(s,z)ds=0\), \(r=|k|,\ z=r^2\), for every real r. Here \(F=\sum_{m=0}^4 z^m f_m(s)\) is the specific accepted low-degree auxiliary-adjoint polynomial, smooth in s through the closed band. Its physical source support and target contrast are left untouched.

Now consider a different calibrated optical design or actual known phase state \(D_1+\zeta D_{1/2}\), where \(\zeta\) is a fixed finite complex coefficient with \(u=\operatorname{Re}\zeta\ne0\). Within this design the same physical pupil is used in both worlds. The normalized incoherent response is exactly
\[
 H_\zeta(y)=\frac{H_c(y)+|\zeta|^2\rho^2 H_c(y/\rho)+2u C_\rho(y)}{Z_\zeta},
 \quad Z_\zeta=1-\rho^2+\rho^2|1+\zeta|^2>0.
\]
This is the known actual pupil autocorrelation, not its nominal pure-quadrature approximation. Retain the same true normalized admitted unit gain (or one common constant scalar survival in both source worlds) for this fixed-pair comparison. The passive scalar required for the actual relative core modulus is at most \(1/\max(1,|1+\zeta|)\), and its entrance power fraction is separately \(\gamma^2 Z_\zeta\). No equal entrance transmission across these design states is asserted.

## A nonzero restored mixed integral (exact hand check)

For every \(r\in(1/2,3/4)\), \(rs>1/2\) for all \(s\in[1,2]\). The actual inner clear response vanishes on the whole band (\(2rs>1\)). The original physical diagonal-sum null therefore implies
\[
 \int_1^2 H_c(rs)F(s,r^2)ds=0
\]
on this entire real interval. This remains the same ordinary integral of the fixed old source coefficient polynomial, regardless of the new value of \(|\zeta|^2\). Hence on this interval the actual residual under the restored mixed pupil is exactly
\[
 \int_1^2 H_\zeta(rs)F(s,r^2)ds=\frac{2u}{Z_\zeta}\int_1^2 C_\rho(rs)F(s,r^2)ds.
\]

The positive upper mixed cutoff is \(r_*=3/4\) at s=1. At that endpoint, \(w=-2,\ w'=w''=0,\ w'''=180,\ a=-4,\ d=-12\) in the accepted author coefficient table (their fixed smoothstep variables; here \(w,a,d\) are just that table's scalar coefficients). Substituting \(s=1\) gives the exact polynomial
\[
 F(1,z)/6=(15/2)\,p(z),\qquad
 p(z)=24-324z+1575z^2-2855z^3+1580z^4.
\]
At \(z_*=(3/4)^2=9/16\), ordinary integer Horner algebra gives
\[
 \begin{aligned}
 16^4p(9/16)
 &=(((1580\cdot9-2855\cdot16)\cdot9+1575\cdot16^2)\cdot9
                  -324\cdot16^3)\cdot9+24\cdot16^4\\
 &=-646212<0.
 \end{aligned}
\]
This is an exact hand rational identity, not an optical simulation or evaluation of a physical edge continuation. Therefore the accepted coefficient polynomial \(F(s,z)\) is strictly negative in a sufficiently small real neighborhood of \((1,z_*)\). Take real r sufficiently close to \(3/4\) from below. Its actual mixed overlap \(C_\rho(rs)\) is strictly positive on \(1\le s<(3/4)/r\) and identically zero beyond that threshold; the active interior interval has positive length, tends to the endpoint 1, and lies in the stated negative neighborhood of F. Thus
\[
 \int_1^2 C_\rho(rs)F(s,r^2)ds<0
\]
throughout a nonempty open real interval of r below \(3/4\). It follows that for every \(u\ne0\) the restored mixed contribution is nonzero there. This proof works even if \(|\zeta|^2\) changes from the ideal value one; the inner clear term is inactive and the old outer integral already vanishes on this interval.

For the original fixed positive source pair, the actual signed broadband image Fourier difference along \(k=(r,0)\) is
\(2\epsilon_R\,\widehat{T\chi_R}(k)\) times the nonzero restored mixed integral. The compact unit bump's real-ray characteristic is analytic and not identically zero (mass one at zero), so its real-ray zeros are isolated, and \(\widehat{T\chi_R}(r,0)=-r^2\widehat\chi_R(r,0)\) is nonzero at some r in the interval just established. The known pitch-one square Fourier multiplier is nonzero there (or more generally its analytic ray zeros are isolated and it is nonzero at zero). Hence the actual raw square mean Fourier difference is nonzero at some real frequency. The normalized physical pose fields then differ, and by their real analyticity cannot agree on any nonempty open two-dimensional pose patch. The original fixed positive quadrature source pair ceases to be a full-law alias in this nonquadrature calibrated operator. This is not a comparison of the two source worlds through different pupils.

## What the actual optical geometry retains

For known concentric radial pupil with fixed finite \(\zeta,\rho\), normalized transfer still has compact outer support \(y\le1\), and above the upper mixed ratio \((1+\rho)/2\) its only active term is the outer clear contribution. For nonzero \(u\), the mixed overlap is physically constant through \((1-\rho)/2\), partial to \((1+\rho)/2\), and zero beyond; it restores the mixed derivative branch absent from the quadrature order-three operator. The low-order sum-only null did not encode this branch. The actual fixed known real coefficient of the mixed term and total power must be part of any new exact proof. With purely imaginary fixed coefficient it is the diagonal-clear sum again; different known \(|\beta|\) changes the relative inner weight and may require a changed boundary normalization. Known color-dependent phase/amplitude, unknown registration or unequal cutoff geometry is not the fixed chart analyzed here.

This exact *specific-pair failure* does **not** say that the selected cubic target is identifiable in the restored mixed pupil, that no new mixed-branch positive pair exists, or that a nonzero phase residual yields a meaningful finite-data distinction. In particular the broader hard-annular mixed-branch null construction is a different proof. The earlier deterministic forward residual bound addresses known calibration error but not a uniform inverse. No numerical tolerance, exposure, practical device or general exact iff is inferred.
