# Two square-aligned perpendicular line scans do not identify a two-point source

Short deterministic exact counterpair, 2026-12-24. It concerns the reflection-symmetric same-capture model only and does not extend the separate single-common-point theorem. No optical run, covariance or statistical bridge.

Let a known centered monochromatic capture kernel have coordinate-reflection symmetry
\[
 K_s(u_1,u_2)=K_s(-u_1,u_2)=K_s(u_1,-u_2),
\]
at every admitted color s. This holds for a radially symmetric normalized intensity integrated over a centered coordinate-aligned square (change variables in the square under either coordinate reflection), with the same fixed registration and no unaccounted color-dependent shift. Write the two perpendicular, square-aligned pose lines as \(p_0+\mathbb R e_1\) and \(p_0+\mathbb R e_2\). Assume their crossing \(p_0\) lies strictly inside the allowed spatial source disk, so some open ball about it is admitted.

Choose a,b>0 sufficiently small that all four points \(p_0+(\pm a,\pm b)\) are in that disk. Use the two positive probability profiles, independently of color,
\[
 \mu_s^+=\tfrac12\delta_{p_0+(a,b)}
                 +\tfrac12\delta_{p_0+(-a,-b)},\qquad
 \mu_s^-=\tfrac12\delta_{p_0+(a,-b)}
                 +\tfrac12\delta_{p_0+(-a,b)} .
\]
Each has exactly two fixed common spatial points, weights strictly positive and summing to one. The two supports are distinct (indeed disjoint). Take any common admissible positive incident spectral measure in both worlds; no need to modify it, or know it.

For a pose \(p=p_0+(t,0)\) on the horizontal line, the monochromatic mean for the first world is
\[
 \tfrac12K_s(t-a,-b)+\tfrac12K_s(t+a,b),
\]
and for the other is \(\tfrac12K_s(t-a,b)+\tfrac12K_s(t+a,-b)\). They coincide by y-reflection. For the vertical line \(p=p_0+(0,t)\), the first mean is \(\tfrac12K_s(-a,t-b)+\tfrac12K_s(a,t+b)\), and the other is \(\tfrac12K_s(-a,t+b)+\tfrac12K_s(a,t-b)\). They coincide by x-reflection and swapping the two summands. Equality holds for every real t on either line and separately for every color s. Therefore integrating against any common incident spectrum/known scalar efficiency or fixed color-only marking probability preserves the same actual square HIT mean on the two lines; corresponding residual category/true MISS means are likewise equal in the stipulated exhaustive shared-kernel law. No latent spectral observation or extra photon is used.

This is an exact **two-line** mean-law counterpair within the class allowing at most two common spatial atoms, even with an identical (if desired known) true color spectrum. It does not contradict an identification theorem restricted to one common spatial point, because neither profile above is in that narrower family. It also does not assert a counterpair for arbitrary differently oriented lines, a crossing outside or exactly on the source-support boundary, asymmetric/shifted kernels, a larger set of poses with two-dimensional interior, or a minimum number of line scans. No covariance or finite-data conclusion, physical apparatus claim or evaluation of any optical integral.
