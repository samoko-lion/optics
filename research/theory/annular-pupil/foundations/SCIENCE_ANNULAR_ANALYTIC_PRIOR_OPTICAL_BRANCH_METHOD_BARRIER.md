> Archived author-only theorem with independent static PASS; no experimental validation or hardware claim.

# A fixed analytic spectral prior does not remove the optical edge in the guarded tagged-field proof

Limited method obstruction, not an optimal upper/lower coefficient. The earlier matched-tag analytic-TV candidate already gives a true-count subpower lower if independently accepted; this note only asks whether the **existing** guarded Fourier continuation proof can be sharpened simply by assuming a stronger spectral analyticity of the source. No new numerical or device result.

## Exact same actual chart and an analytic-in-color pair

Keep the normalized hard annulus, \(s\in[1,3]\) uniform, \(h(s)=s^3/54\), unit efficiency, known zero displacement, known registered square and actual tagged HIT/other HIT/MISS true-incidence record. Use one fixed known \(\rho=1/4\), which is inside the declared compact ratio range crossing critical; a single such ratio is enough to obstruct uniform enlargement of the frequency analyticity domain over that range. The desired normalized target remains \(s^3/10\).

Let two actual conditional sources be \(f_s^\pm=f_0\pm\alpha T\chi\) for every color, with fixed smooth compact centered radial positive baseline reserve, \(T=\partial_1^2-\partial_2^2\), nonnegative centered even unit compact bump \(\chi\), and fixed small \(\alpha>0\) ensuring both sources nonnegative and normalized. They are constant in \(s\), hence holomorphic in spectral total variation on **every** fixed complex neighborhood, with norm one there (they are the same positive real probability measures at every complex parameter). They satisfy the spatial support and positive selected tensor reserves. Choose the bump sufficiently small inside the open baseline reserve that \(\widehat\chi(t e_1)>0\) near the first inner edge \(t_c=\rho/U=\rho/3\); the cosine transform is positive if the compact support keeps \(|t e_1\cdot x|<\pi/2\). On the positive axis
\[
 \Delta\Phi_s(t)=-2\alpha t^2\widehat\chi(t e_1)=:\Delta\Phi(t)
\]
is independent of color, analytic, and nonzero near \(t_c>0\). Both profiles have exactly their prescribed unit conditional mass.

## Nonremovable moving-cutoff primitive jump even for these spectrally entire sources

The positive signed central summed-clear tagged germ is
\[
 \mathcal U_T^+(z)=\int_1^3 qh(s)
   [P(zs)+\rho^2 P(zs/\rho)]\Phi_s(z)ds,
 \quad P(z)=1-(4/\pi)\int_0^z\sqrt{1-u^2}\,du .
\]
It is formed from the actual signed raw central observations by known square division, scaling and the added entire source average row, as in the existing signed-germ proof. It has analytic upper and lower continuations on the respective slit sides. For real \(y>1\), these have the actual clear primitive jump
\[
 P(y+i0)-P(y-i0)=\frac{8i}{\pi}\int_1^y\sqrt{u^2-1}\,du,
\]
using the square root positive at zero. This follows from their opposite imaginary derivatives and common value zero at one. For \(y\le1\) the jump is zero.

For \(t>t_c\) sufficiently close to \(t_c\), the outer term is all active. The inner argument crosses its cut only for \(s>\rho/t\) (a nonempty interval ending at \(U=3\)). Thus the upper minus lower lip of the **difference of the two admitted worlds** is
\[
 \Delta\mathcal U_T^{\rm up}(t)-\Delta\mathcal U_T^{\rm down}(t)
 =\rho^2\Delta\Phi(t)\int_{\rho/t}^{U}
 qh(s)\{P(ts/\rho+i0)-P(ts/\rho-i0)\}\,ds .
\]
For the chosen pair \(qh(U)>0\) and \(\Delta\Phi(t)\ne0\) near \(t_c\). The right side is nonzero for every sufficiently close \(t>t_c\). More quantitatively,
\(\int_1^{1+v}\sqrt{u^2-1}\,du=(2\sqrt2/3)v^{3/2}(1+o(1))\).
Set \(\epsilon=t-t_c>0\),
\(s=\rho/t+\sigma\) with \(0\le\sigma\le U\epsilon/t\). Then \(ts/\rho-1=(t/\rho)\sigma\); integrate \(\sigma^{3/2}\) over this interval, using the continuous positive endpoint weight. This gives a nonzero leading jump of order \(\epsilon^{5/2}\) with coefficient
\[
 i\,\rho^2\Delta\Phi(t_c)\,q h(U)
 \frac{32\sqrt2}{15\pi}(t_c/\rho)^{3/2}(U/t_c)^{5/2}.
\]
Here \(q=1/2\). The precise constant is not needed for the obstruction. No numerical evaluation or near-zero tolerance is used.

If the common positive central germ difference extended holomorphically through \(t_c\) into a neighborhood, that branch would agree by analytic uniqueness with the upper and lower continuations on their overlapping half-neighborhoods, whose real limits would then agree beyond \(t_c\). The displayed nonzero jump contradicts this. The central signed Fourier germ therefore has a genuine optical edge singularity even for conditional sources constant (hence entire) in the spectral variable. Subtracting its known entire \(G_h\) multiple and multiplying by the known square factor cannot remove this jump; the square factor is nonzero near \(t_c\). At the chosen \(\rho=1/4\) the mixed cross remains physically saturated for a real neighborhood through this first inner edge (since \(\ell>\rho\)), so one sees this obstruction in the actual positive tagged-field branch, not solely an unrelated formal continuation. At other ratios the same obstruction applies to the central clear-sum analytic germ; do not infer the exact singularity of the physical total field beyond a mixed edge without checking that branch.

## Limited conclusion for the statistical proof

The existing raw-field tagged upper uses uniform **local** holomorphic neighborhoods of real Fourier windows below the first optical edge, to control flat-top Taylor remainders. Source compact support and analytic spectral dependence govern compact majorants, but the nearest genuine optical edge cannot simply be crossed or analytically enlarged uniformly over the fixed spectral-TV class. Even a color-constant admitted pair has an unknown, shape-dependent nonzero jump coefficient; a known source-independent flux correction does not remove it. Thus improved leading constants cannot be inferred merely by replacing the compact-source majorant with a spectral analytic one and pretending the active Fourier branch is analytic over a larger guarded set. Another estimator could exploit known fractional edge structure or constrained target-specific approximation rather than a generic local Taylor continuation; nothing here rules that out.

The previously reviewed fixed-band matched-tag upper remains valid on the analytic subclass. The separate actual analytic-envelope lower (pending its independent review) still rules out a uniformly algebraic count rate on that subclass with baseline slack. Together these are subpower-order bounds with unmatched leading constants. This optical-branch argument is a method barrier, not an information-theoretic optimal-constant theorem, an impossibility of every improved estimator, or an extrapolation to another pupil, real hardware or unknown calibration. No count, source data or simulation was evaluated.
