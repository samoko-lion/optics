# Fixed spectral degree one: an adaptive shear power lower with two actual affine-tag hit labels

**Reviewed scope:** Actual fixed affine spectral model, known unit gain/phase and true square two rows. Global Hermitian nonnegative phase margin yields leading quarter lower up to subpower; arbitrary phase localizer cost γ gives sufficient exponent γ/[2(γ+1)], not sharp, one constant true shear per world differs between alternatives.

Analytic donor subsequently independently reviewed. This is a fixed-degree, fixed-known-phase ideal model lower: the spatial perturbation order grows, but the source dependence on reciprocal cutoff is always affine. The exponent is sufficient and not asserted sharp.

## Statement

Take the known positive spectral law \(\nu\) on a fixed \(s\in[l,u]\subset(0,\infty)\), known clear Airy cutoff \(1/s\), the known true shift \(d(s)=(s^2,s^4)\), and the same registered native square. Each paid incident produces the actual tagged HIT, complementary HIT, or true MISS, with calibrated \(h(s)=a+b s\in[0,1]\), \(b\ne0\); ordinary HIT and the weighted s HIT row are equivalent linear representations of the two actual hit cells. Poses may be chosen causally in a fixed bounded region. Keep uniformly compact source supports, uniform positivity reserve for the local baseline, positive aggregate intrinsic isotropic size floor, and a fixed common determinant-one true shear. Even restricting the intrinsic conditional density to an affine polynomial in s, there is a constant \(1/4\le\beta_*<1/2\), depending only on the fixed admitted model, such that for all large n
\[
R_n\ \ge\ c n^{-\beta_*}\exp[-C\log n/\log\log n].
\]
The class and the physical parameters are fixed before n. In particular this is an actual slower-than-root-n minimax power, not a qualitative statement that one cannot use degree growing in color. A conditionally independent same-law paid point stream contributes no divergence. The proof uses only the known optical law, the true native square and true incident categories.

## 1. Two complex response rows with a locally positive phase form

With \(\kappa_*=1/l\), let \(\mathcal K=\{|k|\le\kappa_*\}\). Put \(v_s=(1,s)^\top\) and
\[
T(k)=\int v_s v_s^\top H_s(|k|)\exp[-ik\cdot d(s)]\,\nu(ds).
\]
This is the exact pre-aperture matrix mapping affine source coefficients to the two rows; \(T(-k)=\overline{T(k)}\), and \(T(k)\) is complex symmetric. Its Hermitian part is real symmetric, equal to the same integral with cosine instead of the phase. Since \(\nu\) supports at least two distinct values, \(\int v_sv_s^\top d\nu\) is positive definite. Choose a fixed radius \(0<r_0<\kappa_*\) small enough that all Airy functions are bounded below on \(|k|\le r_0\) and all cosines there are bounded below by a positive constant. Then \(\operatorname{Re}T(k)\succeq c I\) on that central disk. Outside it we assume only a global fixed bound, not a nonnegative or real transfer. A known constant phase shift may first be removed by an unchanged translation of the pose coordinates; choose zero here. A fixed known efficiency can also be admitted if it is part of the known matrix weighting and the true hit/miss baseline probabilities below have their stated floors, but unit gain suffices.

For actual square pitch p, denote the normalized aperture factor by \(B(k)=\operatorname{sinc}(pk_1/2)\operatorname{sinc}(pk_2/2)\). Use the fixed real centrally even sign-correction polynomial
\[
C_Q(k)=\prod_{i=1,2}\prod_{1\le j\le \lfloor p\kappa_*/(2\pi)\rfloor}
                [1-(p k_i/(2\pi j))^2].
\]
Then \(B C_Q\ge0\) on \(\mathcal K\) with a positive fixed reserve near zero, because the listed zeros and sign alternations coincide there. This is a mathematical source factor, not a changed aperture. Choose a small fixed physical disk where a common strict baseline density is positive, with radius \(\rho\) small enough that \(\kappa_*\rho<\pi/3\). Let \(\chi_N\) be a fixed even smooth unit bump of support in radius \(\rho/2\) convolved with N uniform unit-square probability kernels of half-width \(\rho/(4N)\). All are centered and even. Then the support is inside radius \(\rho\) and \(\widehat\chi_N\in[1/2,1]\) on \(\mathcal K\). Putting each of at most N derivatives on a different tiny square gives every spatial derivative of total order j≤N a sup bound \(\|\chi_0\|_\infty (4N/\rho)^j\): a first derivative of one tiny square is a signed two-face measure of variation \(4N/\rho\). Additional fixed derivatives can instead act on the initial smooth bump.

For spatial polynomial depth M, introduce the centralizing polynomial
\[
L_M(k)=\left(1-\frac{|k|^2}{\kappa_*^2}\right)^{J_M},\qquad J_M=\lceil A M\rceil .
\]
Choose A≥0 below. On \(\mathcal K\), \(0\le L_M\le1\) and \(L_M(0)=1\). Write \(W_M=B C_Q\widehat\chi_{N_M} L_M\) with \(N_M=M+2J_M+\deg C_Q\), the maximum differential order we will need. This localizer controls sign/phase tails without any approximation of the true optical phases.

## 2. Coercivity for both Galerkin forms

Let \(S\) be a fixed closed positive-area small rectangle in the central positive reserve, at nonzero distance from the origin and with \(\sup_{k\in S}|k|=r_1<r_0\). Take \(a_*=1-r_1^2/\kappa_*^2\), \(b_*=1-r_0^2/\kappa_*^2\) so \(0<b_*<a_*<1\). The factors other than L and T have fixed positive bounds on S and uniform upper bounds globally. The growth comparison for real or complex polynomial vectors of degree ≤M is
\[
\|P\|_{L^2(\mathcal K)}\le E^{M+1}\|P\|_{L^2(S)}
\]
for some fixed E>1. One elementary derivation expands each component in the tensor Legendre basis on the translated S. Its expansion coefficients are bounded in ℓ² by the rectangle L² norm; each polynomial of coordinate degree j contributes at most a fixed geometric-in-j monomial coefficient sum by the Legendre recurrence under the fixed affine rescaling. There are at most (M+1)² terms and evaluation over a fixed disk changes another geometric constant. The same argument controls monomial coefficient norm by \(E_1^{M+1}\|P\|_{L^2(\mathcal K)}\).

Work in the real vector space \(V_d\) of two-component polynomials of degree at most d satisfying \(P(-k)=\overline{P(k)}\) for real k (equivalently real coefficients in the variables ik). Set
\[
\mathcal B_j(Q,P)=\int_{\mathcal K}|k|^j\overline{Q(k)}^\top W_M(k)T(k) P(k)\,dk,\qquad j=0,4.
\]
These forms are real on this space by symmetry of the disk, W, and T. They need not be symmetric. Their operator upper bounds in the unweighted disk L² norm are fixed, uniformly in M. For the real quadratic form, central Hermitian positivity, the off-zero reserve S and comparison above give
\[
\mathcal B_j(P,P)\ \ge\
 [c_j a_*^{J_M}E^{-2(M+1)}-C_j b_*^{J_M}]\|P\|_{L^2(\mathcal K)}^2,\qquad j=0,4 .
\]
Here the entire central disk adds a nonnegative amount (use |k|^j≥0); only the outer part of the disk needs the negative term. On S the |k|^4 weight has a positive fixed floor. Choose one \(A>2\log E/\log(a_*/b_*)\). Then both forms are coercive \(\ge c e^{-C M}\|P\|^2\) for every degree through M and all sufficiently large M, and the same A handles both. If the actual Hermitian part is nonnegative over the whole disk, skip the localizer (A=0) and retain the central lower via the same polynomial comparison. That stronger case holds, for example, if \(u\le1\) in the stated units for \(d=(s^2,s^4)\): when \(H_s(|k|)>0\), \(|k\cdot d(s)|\le|d(s)|/s=\sqrt{s^2+s^6}\le\sqrt2<\pi/2\). No such global phase bound is needed in the general proof.

## 3. Constrain all physical low jets, while canceling both raw rows

Set \(d_M=M-4\), initially large enough for degree two. Let \(J(P)\) list both components' real physical moment jets \(i^{|\alpha|}\partial_k^\alpha P_j(0)\), \(|\alpha|\le2\). This map is onto the twelve real coordinates (use monomials \((-ik)^\alpha/\alpha!\)) and has norm at most \(e^{C M}\) by the coefficient bound. In \(V_{d_M}\) define \(R_v\) by the **left** representing equation
\[
\mathcal B_0(R_v,P)=v^\top J(P)\quad\text{for all }P\in V_{d_M}.
\]
Finite-dimensional coercivity guarantees existence, uniqueness and \(\|R_v\|\le e^{CM}|v|\), without needing symmetry. Conversely \(\|R_v\|\ge c|v|\) by testing on the degree-two polynomial whose jet is v and whose norm is ≤C|v|. Define the oblique projection \(\Pi\) by \(\mathcal B_0(Q,\Pi Z)=\mathcal B_0(Q,Z)\) for all \(Q\in V_{d_M}\), with \(\Pi Z\in V_{d_M}\). Its norm is at most \(e^{CM}\). Form the real jet matrix \(G_{ij}=\mathcal B_4(R_i,R_j)\) with coordinate representatives. Coercivity gives \(w^\top G w=\mathcal B_4(R_w,R_w)\ge e^{-CM}|w|^2\), hence \(G^{-1}\) exists with norm \(\le e^{CM}\).

Fix a target jet vector b with every mass and first moment zero, component 0 second tensor \(\operatorname{diag}(1/2,-1/2)\), and component 1 second tensor zero. Take \(w=-G^{-1}b\), \(Z=|k|^4 R_w\), \(P_M=Z-\Pi Z\). Multiplication by |k|^4 kills every listed jet of Z. Moreover \([J(\Pi Z)]_i=\mathcal B_0(R_i,\Pi Z)=\mathcal B_0(R_i,Z)=(G w)_i\). Therefore
\[
J(P_M)=b,\quad \deg P_M\le M,\quad
\mathcal B_0(Q,P_M)=0 \text{ for all }Q\in V_{d_M},\quad \|P_M\|\le e^{CM}.
\]
This uses only fixed real vector spaces, where complex phase is part of the genuine non-symmetric calibrated form. Testing against the appropriate component times \((ik)^\alpha\) in \(V_{d_M}\) proves exact physical pose Taylor cancellation of both raw Fourier rows through degree \(M-4\). It does not posit separate access to spectral modes or per-wavelength point counts.

## 4. Real compact alternatives and optical remainder

The fixed-degree-in-s signed perturbation has transforms
\[
\widehat f_{M,s}(k)=C_Q(k)L_M(k)\widehat\chi_{N_M}(k)
              [P_{M,0}(k)+sP_{M,1}(k)] .
\]
By its Hermitian polynomial symmetry this is realized by real fixed-support spatial differential operators on \(\chi_{N_M}\), with order at most \(N_M\). The three multiplying factors equal one at zero. Since the two P components have zero value and linear jets, the prescribed quadratic jets are unchanged. Thus every band retains exactly unit flux after perturbation and exactly the original center; the true aggregate spin changes by a fixed prescribed amount per unit amplitude for any normalized incident spectrum. The compact support stays in the original positivity disk. Legendre coefficient control on \(P_M\), the exponential-in-J monomial norm of \(L_M\), and the tiny-square derivative bound give, for \(\gamma=1+2A\),
\[
\sup_s\|f_{M,s}\|_\infty\le\exp[\gamma M\log M+C M].
\]
Here \(N_M=\gamma M+O(1)\); fixed additional spatial-derivative norms have the analogous bound.

The actual native square response transform is its area times \(W_M T P_M\). The aperture and all chromatic translations are already included in this equality. Subtract the real inverse-Fourier pose Taylor polynomial \(e^{ik\cdot z}\) through degree M−4; all moments there vanish by §3. On the whole fixed bounded permitted pose region, the real exponential remainder is at most \(C_0^{M-3}/(M-3)!\), and the Fourier L¹ multiplier factor is at most \(e^{CM}\) by bounded W,T and the polynomial norm. Hence the optical effect of the **unscaled** source perturbation on each raw response, uniformly over all poses, is at most \(\exp[-M\log M+C M]\). Taking any common strict smooth baseline, add either sign of
\[
t_M f_{M,s},\qquad t_M=\exp[-\gamma M\log M-C_t M]
\]
for one fixed sufficiently large \(C_t\). These are genuinely nonnegative normalized compact probability profiles for all large M, with affine dependence on s. Their positive aggregate tensors are \(\Sigma_0\pm t_M\operatorname{diag}(1/2,-1/2)\) (up to a fixed common orientation). Pull every conditional back using its state's \(S=(\Sigma/\sqrt{\det\Sigma})^{1/2}\) to get two actual common determinant-one shears; this constant-in-s change preserves affine dependence and the common compact prior. Their Euclidean reduced-shear separation is ≥c t_M because the trace is fixed, positive and bounded and the reduced distortion-to-shear map has bounded forward derivative. A baseline can be round or a strictly interior aligned elliptic tensor; no fixed individual radial morphology is required. All actual categorical probability differences between the two worlds are ≤\(\exp[-(\gamma+1)M\log M]\) for sufficiently large M by reserving slack in \(C_t\). This includes the true complementary MISS.

## 5. Statistical lower

Every baseline hit cell has strictly positive probability at each pose: the known affine tag is nonconstant on a spectrum with positive interval weight, and an Airy intensity (convolved with a nonnegative probability) assigns positive mass to any square of positive area. The outside-aperture mass is also positive. These facts follow from nonzero real analyticity of shifted Airy intensity and persist under bounded pose closure, continuity, and then the small perturbation. Thus all three baseline mark probabilities have one positive compact-pose floor and both alternatives at least half this floor for large M. The categorical KL is bounded by a constant times the squared maximum probability difference. The causal likelihood chain rule uses the same policy kernel at a given realized history, and hence yields a joint bound \(C n\exp[-2(\gamma+1)M\log M]\). Independent matching point laws add zero; no calibration mismatch or extra science side information included.

Choose the smallest admissibly large integer satisfying \(2(\gamma+1)M\log M\ge\log(C'n)\) for fixed large C'. Then TV is bounded away from one by Pinsker, and the equal-prior two-point squared-shear test gives RMSE ≥c t_M. The one-step increment in \(M\log M\) is O(log M), so
\[
M\log M=\frac{\log n}{2(\gamma+1)}+O(\log\log n),
\quad
R_n\ge c n^{-\gamma/[2(\gamma+1)]}\exp[-C\log n/\log\log n].
\]
This is all-large-n on the same fixed affine-color source class and calibrated actual square experiment. The exponent parameter A is explicit in terms of fixed optical geometry and a rectangle polynomial norm constant; it is not optimized. No conclusion of leading sharpness, endpoint \(n^{-1/4}\) constant, finite practical dose, or physical design improvement follows.
