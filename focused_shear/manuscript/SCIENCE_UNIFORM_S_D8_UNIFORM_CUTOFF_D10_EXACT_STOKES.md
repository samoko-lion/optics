**New recovery-stage document, independently statically audited; not an original historical byte stream.** Uniform s D≤8 / uniform κ D≤10 exact, opposite fixed directional analytic limits contradict compact-entire coefficient meromorphic ratio, no additional virtual observations. No new noisy rate or global alias degree.

# One affine Airy tag: degree eight / degree ten exact identification by two asymptotic limits

Analytic donor pending independent audit. This improves exact signed-coefficient injectivity to degree eight for uniform reciprocal cutoff and to degree ten for uniform cutoff. The proof uses compact spatial analyticity to exclude the next pointwise-available kernel, rather than assuming polynomial-in-frequency coefficients or a rational transpose representation. No noisy rate, minimum degree, or simulation is claimed.

## Fixed law and eight mathematical periods

Let \(s\in[l,u]\subset(0,\infty)\) be reciprocal cutoff, \(d(s)=(s^2,s^4)\), the pupil ideal clear Airy, square aperture known and registered, and the only calibrated spectral tag one nonconstant affine probability in s. Actual incidence gives two exclusive HIT categories and true MISS; ordinary and s-weighted HIT are exact linear combinations. Assume true known unit gain or a fixed scalar efficiency. For two models with identical continuous square means on an open pose patch, physical bandwidth/analyticity and continuity across the square sinc-zero lines give equality of the two unwindowed Fourier fields, as in the earlier exact proof. Let \(\widehat F_s(k)=\sum_{j=0}^D s^j f_j(k)\) be the conditional contrast, so every \(f_j\) is entire by the compact spatial prior.

For uniform reciprocal density q constant, absorb q into row constants. Fix any real unit direction \(e=(e_1,e_2)\) with \(e_2>0\), write \(k=te\), and let \(H(z)=1-(2/\pi)(\arcsin z+z\sqrt{1-z^2})\) be the central signed Airy branch. For complex nonzero t near zero, form eight rows against any polynomial \(p(s)\):
* the two unblurred full rows \(\int_l^u s^a p(s) e^{-it e\cdot d(s)}ds\), \(a=0,1\);
* the two full signed Airy rows with the extra factor \(H(ts)\) over that same fixed physical interval;
* the two positive fixed-anchor rows \(\int_l^{1/t} s^a p(s) H(ts)e^{-it e\cdot d(s)}ds\), and the two negative fixed-anchor rows \(\int_l^{-1/t}s^a p(s)H(-ts)e^{-it e\cdot d(s)}ds\).

All annihilate \(p(s,t)=\sum_j f_j(te)s^j\). The full signed rows vanish by actual small positive-frequency means and analytic identity; the unblurred rows follow using the actual negative-frequency germ and \(H(z)+H(-z)=2\). Positive/negative lower primitives vanish from the true real threshold integrals on the respective positive/negative annulus, then extend to the connected punctured \(|t|<1/l\) disk by \(z=\pm ts\) and splitting the contour at zero. Uniform q has no pole there; d and polynomial spectral coefficients extend mathematically. For \(s\) beyond the actual spectrum these are identities, not probabilities or extra data.

For small t set \(U(s,t)=(1-H(ts))/((4/\pi)t)=s-(t^2/6)s^3+O(t^4)\). Replace the four full rows by an invertible t-dependent row combination with weights
\[
r_i(s,t)=(1,\ s,\ sU(s,t),\ -6[U(s,t)-s]/t^2).
\]
Their limits at 0 are \(1,s,s^2,s^3\), uniformly on the physical s interval. This only scales minors by a nonzero power of t and does not change the pointwise kernel for t≠0.

## 1. The normalized degree-eight kernel as a Heine determinant quotient

Form the 8×9 matrix with columns \(1,s,\ldots,s^8\), in order: four regularized full rows, two positive-anchor rows, two negative-anchor rows. Let \(D_8(t)\) denote the determinant of its first eight columns. Where \(D_8(t)\ne0\), append the evaluation row \((1,x,\ldots,x^8)\) below the eight rows and divide the resulting determinant by \(D_8(t)\). This gives the unique monic degree-eight kernel polynomial \(p_*(x,t)\). Its coefficients are local analytic quotients on these punctured t regions; they are not presumed compact spatial transforms. The two limits below refer to this quotient only.

Here is the grouped determinant integral used for both its numerator and denominator. Multilinearity under the eight row integrations gives an ordinary Vandermonde in the eight spectral integration nodes \(\xi_1,\ldots,\xi_8\). Antisymmetrize inside the three blocks: the first four finite nodes on [l,u] give the determinant of the \(r_i\) evaluated at them, divided by \(4!\); the two positive-anchor nodes and two negative-anchor nodes contribute respectively their pair differences in s, divided by \(2!\) per block. The common phases and Airy endpoint factors multiply unchanged. Orientation of each negative-anchor path gives its sign twice, so it cannot make the leading block vanish. The numerator equals this same grouped integral with the extra polynomial \(\prod_{i=1}^8(x-\xi_i)\), by the appended Vandermonde row. This formula is algebraic multilinearity on finite contours and does not require a positive orthogonality measure in complex t.

For each anchor use \(z=\sigma ts\), \(\sigma=+1\) or \(-1\), so \(s=\sigma z/t\) and the z contour runs from \(\sigma tl\) to 0 and then on the real [0,1]. The endpoint factor is the same \(H(z)\) on both blocks. Because \(d\) is even in s, the phase on each is
\[
\exp[-i e_1 z^2/t-i e_2 z^4/t^3].
\]
This evenness, and the finite nondegenerate full-row DC Gram, make the two different limits below possible.

## 2. Growth ray: four nodes approach \(+1/t,+1/t,-1/t,-1/t\)

Let \(t=\rho e^{-i\pi/6}\) with \(\rho\downarrow0\) and \(\Lambda=e_2/\rho^3\). The phase in z is \(e^{\Lambda z^4-i e_1 z^2/t}\). In the four anchor integrations the dominant region is z near 1 on the fixed [0,1] part of the contour. Contributions in a fixed subinterval [0,z_*] with \(z_*<1\) or the connector from \(\sigma tl\) to 0 have an exponential gap after extracting \(e^{4\Lambda-4i e_1/t}\); any polynomial factors in \(1/\rho\) and the subleading \(e^{O(1/\rho)}\) cannot close it. For the endpoint region use \(y=\Lambda(1-z)\). Since \(H(z)\sim c_H(1-z)^{3/2}\) with \(c_H>0\), the pair in each anchor contributes \(\Lambda^{-7}\): its two H factors, two measures in z, and two powers of the within-pair z difference. The endpoint-centered factor tends to \(e^{-4y}\); the subleading phase divided by its endpoint value is bounded by \(e^{C\rho^2 y}\). The main decay is bounded by \(e^{-c y}\) on a sufficiently small endpoint region, so dominated convergence holds with every polynomial factor used.

For clarity, the total t-power is \(t^{-28}\). The full eight-node Vandermonde contributes \(t^{-22}\) from its sixteen finite-anchor differences and six anchor-anchor differences (within-anchor differences counted here once); the two row pair differences contribute \(t^{-2}\), and the four anchor integration measures contribute \(t^{-4}\). The finite-full row determinant tends to the four-node Vandermonde and hence multiplies its square under the remaining finite-node integration. The signs of fixed cross differences between the groups have an even multiplicity, and their limiting magnitudes are positive. The endpoint rescaled within-pair integral is a positive multiple of
\[
\int_{[0,\infty)^2}(y_1y_2)^{3/2}(y_1-y_2)^2 e^{-4(y_1+y_2)}\,dy_1dy_2 .
\]
Both such pairs and the finite Vandermonde-square integral are strictly nonzero. Thus the regularized minor satisfies
\[
t^{28}\Lambda^{14} e^{-4\Lambda+4i e_1/t}D_8(t)\longrightarrow C_g\ne0.
\]
The same proof permits the numerator factor \(\prod_i(z-t\xi_i)\) for fixed complex z: it is uniformly bounded on the contours for t small, and tends on dominating configurations to \(z^4(z^2-1)^2\). Therefore
\[
t^8 p_*(z/t,t)\longrightarrow z^4(z^2-1)^2
\]
coefficientwise on this ray (equivalently apply the integral limit to its coefficients). If \(c_6(t)\) is the s⁶ coefficient of \(p_*(s,t)\), then \(t^2 c_6(t)\to-2\).

## 3. Decay ray: the dominant anchor nodes are much smaller than \(1/t\)

Now let \(t=\rho e^{+i\pi/6}\), still with \(\Lambda=e_2/\rho^3\). The phase on the real z portion becomes \(e^{-\Lambda z^4-i e_1 z^2/t}\). Set \(x=\Lambda^{1/4}z\) and \(L=\Lambda^{-1/4}/t\), so \(|L|\asymp\rho^{-1/4}\). On the two real anchor contours the spectral nodes are \(+L x\) and \(-L x\). Their dominant x remain O(1); \(H(z)\to1\) and the extra phase \(e^{-i e_1 z^2/t}\to1\) for fixed x. For domination its absolute value is bounded by \(e^{C\rho^{1/2}x^2}\), absorbable into \(e^{-x^4}\) with any fixed polynomial factors. On the short connecting contour from \(\sigma tl\) to 0, the scaled x contour length is \(O(\rho^{1/4})\), its phases are bounded (the physical s on this connector stays finite), and the polynomial factors normalized by their L powers are bounded there; every term involving a connector variable is negligible. This is a direct finite-contour estimate, not saddle-point cancellation.

Normalize the same determinant by \(L^{28}\), from the same cross, pair and integration counts as on the growth ray. The bounded physical s nodes remain finite, and their weights again tend to produce a positive squared Vandermonde factor. Among the four large nodes the limiting real scaled values are \(+x_1,+x_2,-y_1,-y_2\) with nonnegative x,y. Within each group the row-pair and Vandermonde terms give squared differences. Between groups the four factors \( -(x_i+y_j)\) have no overall sign change, and each cross factor against the four finite nodes contributes a fourth power of its scaled large node. Thus after the common nonzero L scaling, the remaining integrand is, up to one fixed orientation sign, nonnegative and strictly positive on a product subset; it is integrable by \(e^{-\sum x_i^4-\sum y_i^4}\). Consequently
\[
L^{-28}D_8(t)\longrightarrow C_d\ne0.
\]
In the numerator, \(L^{-8}\prod_i(L z-\xi_i)\) is dominated by an additional fixed-degree polynomial in the scaled variables, so its integrals remain bounded. In particular \(c_6(t)=O(|L|^2)\) on this ray. Therefore \(t^2 c_6(t)\to0\), since \( |tL|^2=\Lambda^{-1/2}\to0\). We do not need the complete limiting monic polynomial on the decay ray.

## 4. Compact entire coefficients rule out the pointwise kernel

If \(D=8\) and \(f_8(te)\) is not identically zero as a function of directional t, it has only finite isolated zeros near 0 after a possible finite zero at 0. The first-eight-column minor is nonzero for sufficiently small t on both above rays by the two proved asymptotics. Thus the actual null vector, normalized by its eighth coefficient, equals the monic kernel polynomial there. In particular \(f_6(te)/f_8(te)=c_6(t)\). But \(t^2 f_6(te)/f_8(te)\) is meromorphic at t=0 because both source coefficient transforms are entire. A meromorphic function with distinct finite limits −2 and 0 on two radial paths is impossible (a pole has no finite radial limit, and a removable singularity has one limit). This contradiction forces \(f_8(te)\equiv0\) for every directional e with \(e_2>0\). The remaining degree≤7 contrasts vanish: along each such e the already nonzero first-eight-column minor on the growth ray suffices, followed by entire directional continuation. Hence every coefficient transform vanishes on the real plane by the open cone (indeed both positive and negative t lines) and continuity. This proves exact uniform reciprocal-cutoff injectivity through D=8. The proof actually uses only analyticity of coefficients in a neighborhood of frequency zero for the ray contradiction, in addition to the global exact fields/continuations and eventual source inference; no rational transpose representation is assumed.

For uniform cutoff \(q(s)=C/s^2\), use the already audited exact positive-anchor Laurent/log monodromy. The residues \(Ct\, f_0(te)\) and \(Ct\,f_1(te)-C(4/\pi)t^2 f_0(te)\) force \(f_0=f_1=0\). Divide the signed conditional contrast by s², reducing exactly to constant spectral weight of degree \(D-2\). Therefore the same injectivity holds through D=10 for uniform cutoff. Distinct true common shear is precluded in both cases under the positive isotropic aggregate intrinsic tensor assumption.

The proof does not classify degree nine/eleven or higher kernels, whose pointwise dimension is larger. It does not give a noisy continuation/rate through the new degrees, since the contradiction uses \(t\to0\) along complex rays and two different moving boundary scales. No machining, optics computation, data, or minimum label/degree claim.
