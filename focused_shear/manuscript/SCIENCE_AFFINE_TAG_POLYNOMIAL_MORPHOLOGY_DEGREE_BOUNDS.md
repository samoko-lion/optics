# Affine spectral tag: explicit polynomial alias and exact degree-three identification

**Reviewed scope:** Fixed h=s,d=(s²,s⁴), known actual positive spectrum/support: degree ≤3 complete exact source identification (≥4 distinct actual weighted spectral support points), separate low-jet only counterexample, exact polynomial-source shear alias degree≤28 uniform κ or ≤26 uniform s, spatial derivative≤11. Gap in intermediate degrees for this donor; no general rate or minimal-degree theorem.

Analytic donor, subsequently independently reviewed. This compares two analytic certificates under a single clear-Airy, compact-source continuum pose model, not a numerical tipping point. Use reciprocal cutoff s in J=[l,u], 0<l<u, known d(s)=(s²,s⁴), and a single calibrated nonconstant affine Bernoulli response h(s)=a+b s mapped into [0,1]. Ordinary and tagged HIT fields are equivalent to the two integrated rows 1,s (real linear combinations); both true retained HIT labels and pooled MISS are still the actual paid outcomes.

## 1. A low-order exact spectral annihilator

Let w=|k|², x=ws², and G=1−x. The Airy OTF H in the transmitting region solves (G ∂_s²+ws ∂_s)H=0. The following polynomial operator is sufficient:
\[
M_w=w(4-9x)\partial_s^2-10wsG\partial_s^3 +(2+3x)G^2\partial_s^4 .
\]
For any local solution f of the Airy ODE off G=0, f^{(j)}=R_j f' with R_1=1, R_2=−ws/G, R_3=−w/G², R_4=−3w²s/G³. To kill both f and sf, an operator with no zeroth/first derivatives needs its coefficients on orders 2,3,4 orthogonal to (R₂,R₃,R₄) and (2R₁,3R₂,4R₃). Divide the first row by −w on w>0; clearing powers of G produces the displayed coefficients by a cross product followed by canceling the common G. The coefficient identity is polynomial, so after verification off the threshold it is exact for every positive w. At w=0, M_0=2∂_s⁴ annihilates 1,s but M_0d=(0,48).

For the actual threshold s=1/√w, H and sH are distance-to-threshold to the 3/2 power times a smooth bounded factor on the transmitting side, extended by zero. The coefficient of order j vanishes to at least order j−2, j=2,3,4. A boundary product pairing derivative j0≤j−1 of H with derivative j−1−j0 of the coefficient times a smooth test is O(distance^(3/2−j0+max(0,j0−1))), so at worst O(distance^(1/2)). The product of the highest regular derivative on the transmitting side with its coefficient is O(distance^(-1/2)), integrable. Therefore the exact weighted annihilation extends distributionally across the Airy threshold. For compact endpoint integration a test vanishing through derivative order three at l,u kills all boundary terms, including when an endpoint is the threshold.

This is the primitive polynomial coefficient vector within order ≤4 operators annihilating the **whole** ODE solution space and its s multiple: the presence of the solutions 1 and s forces zeroth and first coefficients to vanish, the two displayed rows have generic rank two, and the resulting vector has no common polynomial factor (already the nonzero coefficients of ∂² and ∂⁴ are coprime). This is not a minimality statement for all joint optical null constructions or for higher operator order.

## 2. Explicit degree, spatial derivative, and actual shear change

Take the endpoint test B(s)=[(s−l)(u−s)]^4, of degree eight. The conjugated transpose multiplier is
\[
P_s(k)=e^{ik\cdot d(s)} M_{|k|^2}^t[e^{-ik\cdot d(\cdot)} B(\cdot)](s).
\]
Here the transpose is bilinear in s, not Hermitian, and \(\int H e^{-ik\cdot d}P\,ds=\int sH e^{-ik\cdot d}P\,ds=0\). Finite polynomial spatial differential operators realize this multiplier. Specifically, take \(\widehat\psi_s(k)=q(s)^{-1}(ik\cdot e)\widehat\chi(k)P_s(k)\) with χ a fixed centered compact bump and e=(1,0), and add ±εψ_s to a fixed centered radial probability density positive around χ. Flux is preserved by the extra first derivative, and positivity, compactness and fixed support follow at sufficiently small ε. The paid law is the same at every pose. At k=0, the aggregate signed centroid vanishes because M_0 1=0. The aggregate signed second tensor is \(ev^\top+ve^\top\), with \(v=\int B M_0 d=(0,48\int B)\), from expanding the phase-conjugated multiplier to first order as in the analytic-source donor. It is nonzero and traceless. The two actual preoptical tensors \(\sigma_0 I\pm\epsilon(ev^\top+ve^\top)\) have the same determinant and yield distinct determinant-one SPD shears after pulling the individual conditionals back. Thus the pair even shares an intrinsic scalar second moment for this symmetric construction; no prescribed nonzero shear box is implied.

For each coefficient \(a_j\) write its phase-conjugated transpose term as \((-\partial_s+ik\cdot d')^j(a_j B)\). Each use of the multiplication part adds at most three powers of s and one power of k; differentiation can only lower spectral degree. The degree ledger is:

| derivative order j | degree of a_j in s / w | spectral degree before 1/q | spatial order including outer ∂_e |
|---|---:|---:|---:|
| 2 | 2 / 2 | 16 | 7 |
| 3 | 3 / 2 | 20 | 8 |
| 4 | 6 / 3 | 26 | 11 |

Consequently the signed and positive conditional profiles have polynomial degree at most **26** for uniform q(s), or **28** for the original uniform κ spectrum, since then \(q(s)=C/s^2\). The highest fixed spatial derivative order is **11**. The constant true S in each world only changes the argument of the spatial basis functions and does not increase spectral degree. The order-four coefficient contributes the unique top spectral term through its 3w³s⁶ part and all four factors of ik·d', so the stated top degree really occurs within this particular endpoint-test/conjugation construction, not from loose use of a product degree bound. The eighth-degree B is minimal for the chosen independent order-four endpoint zero rule, not for every possible endpoint cancellation protocol. Unit efficiency (or constant efficiency) is used for this explicit polynomial degree and the incident aggregate target; do not infer the same degree for arbitrary nonconstant efficiency weighting.

## 3. A positive result: exact identification through polynomial degree three

Now fix a known admitted probability law \(\nu\) and fixed known efficiency η(s), with positive finite measure \(d\mu=\eta(s)\nu(ds)\) supported on at least four distinct spectral points. Here the effective spectral weights need not be analytic. Assume each post-shear preoptical conditional density is polynomial in s of common degree ≤D≤3 with coefficient functions supported on a fixed spatial compact set. Intrinsic polynomial conditionals imply this automatically under a constant true common shear. Under exact intensity on an open 2D square-pose patch, the *full conditional source functions* are identifiable. This statement needs the full continuum of exact means, not finitely many poses, a number of photons, or just the first named DC jets.

To prove it, consider the conditional difference \(F_s(z)=\sum_{j=0}^D s^j F_j(z)\) of two worlds. Clear Airy has a common compact Fourier support and the exact raw square mean is real analytic in pose. Equal means on an open patch therefore imply equal square-convolved fields on the whole plane for both labels; divide the Fourier aperture factor away from its sinc zero lines and use continuity to extend everywhere. Fix a spatial unit vector e and let the frequency be \(k=t e\), with signed real t. Compact supports of \(F_j\) ensure that \(\widehat F_j(te)\) is entire in t. For small t define the holomorphic even function
\[
U(s,t)=s-\frac{t^2s^3}{6}+O(t^4)
\]
using the corresponding Airy Taylor branch; for 0<|t|<1/u it satisfies \(H_s(|t|)=1-(4/\pi)|t|U(s,t)\). Its expansion and holomorphic bounds are uniform over s∈J on a sufficiently small complex t disc.

For each of the two spectral row weights \(a(s)=1,s\), define analytic functions of t by
\[
X_a(t)=\int a(s)e^{-it\,e\cdot d(s)}\widehat F_s(te)\,d\mu,\qquad
Y_a(t)=\int a(s)U(s,t)e^{-it\,e\cdot d(s)}\widehat F_s(te)\,d\mu .
\]
On t>0, \(X_a-(4/\pi)tY_a=0\). On t<0, \(X_a+(4/\pi)tY_a=0\). These are vanishing identities of the two holomorphic branches, so both \(X_a=Y_a=0\) near zero. Thus for nonzero sufficiently small t the four exact rows
\[
1,\quad s,\quad sU(s,t),\quad \frac{U(s,t)-s}{t^2}
\]
annihilate that same phase-weighted source difference. The DC limits are \(1,s,s^2,-s^3/6\). The resulting first D+1 rows against the coefficient powers s^j give an invertible moment Gram matrix at t=0 (rescaling the final row by −6 if used), since a nonzero polynomial of degree ≤D cannot vanish on the stipulated support. Continuity gives invertibility for each direction on a small interval, so all \(\widehat F_j(te)=0\) there, hence on the entire line by their entire extension. The lines cover Fourier space: all coefficient functions and all admitted conditional densities agree. Aggregate isotropy with a nonzero size floor then identifies the shear of interest; without that intrinsic tensor assumption, a known preoptical image does not by itself define its shear. Fixed known η may vanish away from the four or more informative spectral support points without spoiling the algebraic polynomial conclusion. Analytic continuation and near-zero division are exact operations here, not a stability estimate.

### Why the earlier low jets alone are weaker

For the usual imaginary r,r² and real r²,r³ rows on positive radius, ordinary and affine-tag data directly provide the shifted conditional centroid and second-moment rows against \(1,s,s²\), with known optical-only terms subtracted. Those rows already suffice at degree ≤2 with positive weights by an ordinary Gram inversion, but do not certify degree-three recovery on their own. For a concrete unit-efficiency example let p₃ be the monic cubic orthogonal to \(1,s,s²\) under the known positive spectrum, let e=(1,0), and prescribe a signed pre-phase centroid \(p_3(s)e\), with signed raw second tensor
\[
Q(s)=-\Pi_{\le2}\big[p_3(s)(e d(s)^\top+d(s)e^\top)\big]
\]
(entrywise weighted orthogonal projection). These can be realized by the signed density \(-p_3(s)\partial_e\chi+\frac12\sum_{ij}Q_{ij}(s)\partial_i\partial_j\chi\), inside a compact positive baseline at small amplitude. The shifted centroid and shifted second-moment rows against \(1,s,s²\) now vanish as differences, but the unshifted aggregate tensor changes: \(\int p_3 s^2=0\), and \(\int p_3 s^4>0\). Indeed the monic cubic orthogonal polynomial has three sign-change roots \(r_i\in(l,u)\) for positive interval density; polynomial division gives \(s^4=(s+\sum r_i)p_3+\text{degree}\le2\), hence the last inner product is \(\int(s+\sum r_i)p_3^2>0\). The true aggregate center remains fixed, e gives a trace-free nonzero change, and the tensor-to-true-shear factorization works as above. This example matches **only the named imaginary and real jet rows**, not all Taylor coefficients, and is separated by the full signed-branch experiment. It explains why counting just those three moment rows understates degree-three exact identifiability.

**Current gap.** With uniform κ, exact uniqueness is certified for all degrees ≤3 and nonuniqueness is exhibited within degree 28; degrees 4–27 are not classified. With uniform s the analogous open interval is 4–25. No claim of minimal alias degree, or noisy recovery rate, or implication for a finite pose menu.
