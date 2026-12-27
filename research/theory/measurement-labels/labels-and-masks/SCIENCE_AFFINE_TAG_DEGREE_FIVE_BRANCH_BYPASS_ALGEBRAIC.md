**New analytic recovery-stage document; not an original historical byte stream.** One actual affine tag, D≤5 and effective density analytic locally at an interior crossing with known phase; real data only, no virtual samples. Sufficient algebraic rate, not optimum or arbitrary continuous q.

# Degree ≤5 with one affine tag: algebraic upper via controlled Airy branch bypass

Analytic donor pending independent audit. This extends the two-guard polynomial-frame upper, not a numerical use of the six-row exact determinant. It does not assume any virtual complex poses or pointwise complex-frequency observations.

## Model and precise additional assumption

Use fixed \(s\in[l,u]\subset(0,\infty)\), clear Airy cutoff \(1/s\), known \(d(s)=(s^2,s^4)\), known phase/registered square, and one physical nonconstant affine tag \(h(s)=a+bs\in[0,1]\). Each charged incidence yields tagged HIT, complementary HIT, or true pooled MISS; the ordinary and s-weighted mean rows follow by fixed linear conversion. Let the known effective incident density \(q\) (including any stipulated known throughput) be continuous and strictly positive on [l,u]. **Also assume q extends holomorphically to a neighborhood of a nonempty interior subinterval**, somewhere in the band. In particular the original uniform-cutoff law has \(q(s)=C/s^2\) and satisfies this. The analytic interval is needed below only around one moving Airy threshold; no analytic assumption on q away from it is used. Conditional source probability measures are polynomial in s of some fixed degree \(D\le5\), with uniform compact spatial support. The target true shear uses the admitted positive aggregate intrinsic isotropic tensor floor.

Under these assumptions the one-tag model has an actual algebraic stability/upper rate. For some fixed finite \(\gamma>1\), an ordinary/tagged raw mean discrepancy \(\delta\) over a fixed open 2D square-pose patch gives true shear discrepancy at most
\[
C\delta^{1/(\gamma+1)}\exp[C'\log(1/\delta)/\log\log(1/\delta)] .
\]
The true fixed-n iid experiment on that same patch has one RMSE upper of \(n^{-1/[2(\gamma+1)]+o(1)}\). The exponent is not optimized. No degree-five rate is inferred just from exact rank, without the additional local controlled sheet continuation proved here.

## 1. Raw observations, central guards, and the target nonzero rank

For coefficients of the conditional polynomial use the same 2×(D+1) real-frequency optical matrix
\[
K_{aj}(k)=\int_l^u s^{a+j}H_s(|k|)e^{-ik\cdot d(s)} q(s)\,ds,\qquad a=0,1,\quad j=0,\ldots,D .
\]
The actual area-normalized square-capture Fourier vector is \(F=K W\), with \(W=B_Q G\) and G the vector of compact source coefficient Fourier transforms. Write \(\mathcal K\) for the common compact support disk of the raw optical field. The earlier guarded-moment argument needs a quantitative frame
\[
\|K P\|_{L^2(\Omega_+\cup\Omega_-)}\ge c e^{-C m}\|P\|_{L^2(\mathcal K)}
\]
for coefficient vectors P that are degree-m spatial frequency polynomials, on some fixed pair of opposite **real** guard balls near but not at DC. This is a deterministic test of polynomials in the true two-row forward map, not that guard Fourier values are measured.

Choose \(c_0\in(l,u)\) in the known analytic interval for q; set \(r_0=1/c_0\). At this r₀ the earlier exact six-row determinant theorem gives at least one real direction \(e_*\) where, against powers \(1,s,\ldots,s^5\), the six weighted rows \(1,s,H,sH,C,sC\) are invertible. Here H is the true lower-support Airy part for \(s<c_0\) and C the imaginary continuation tail for \(s>c_0\), with phase \(e^{-ir_0e_*\cdot d(s)}\) included. We use that proved real nonzero determinant only once: by continuity it has a positive fixed singular-value floor on some closed smaller real radial interval about r₀ and real angular cone about \(e_*\). For D<5 pad columns with zero coefficients. All choices depend only on the fixed known optics/spectrum. No statistical uniformity in angle, radius, or spectral gaps is asserted.

Place the two central real guard balls at \(\pm t_* e_*\) with \(t_*>0\) small enough for the known uncut Airy analytic radius, and with fixed arbitrarily small radius. Uniform derivative bounds of K on the guard balls hold by staying away from DC and every cutoff. Normalize \(\|P\|_{\mathcal K}=1\), let \(E=\|KP\|_{L^2(\Omega_+\cup\Omega_-)}\le1\), and apply the earlier polynomial coefficient comparison on a fixed rectangle. It bounds P and its derivatives by \(e^{Cm}\) on fixed complex sets. The guard-gradient and L² estimate give \(\sup|KP|\le Ce^{Cm}E^{1/2}\) on slightly smaller balls (integrate the square on a disk around a large value up to the Lipschitz radius). A short positive real ray interval and its opposite negative interval, uniformly for e in a fixed narrower cone around \(e_*\), lie in those balls.

Define the two signed analytic integrals near t=0, for each of the two row weights and an arbitrary test P,
\[
A_a^\pm(t,e)=\int_l^u s^a {\cal H}(\pm ts)
 e^{-it e\cdot d(s)}\left(\sum_{j=0}^D s^j P_j(te)\right)q(s)\,ds ,
\quad
{\cal H}(z)=1-\frac2\pi(\arcsin z+z\sqrt{1-z^2}).
\]
The positive real interval bounds \(A^+\); the negative real interval bounds \(A^-\). Each is analytic on the common slit domain away from \((-\infty,-1/u]\cup[1/u,\infty)\), and bounded by \(e^{Cm}\) on fixed compact subsets, since P has only degree m and fixed real-disk norm. Separate real-node analytic interpolation of each germ, with the known compact contour radius, gives
\[
\sup_{|t|\le b_0}|A_a^\pm(t,e)|\le Ce^{Cm}E^{\theta_0}
\]
for one fixed \(\theta_0>0\), uniformly in the cone. This is the same geometric remainder and amplification interpolation used in the earlier two-guard upper. If E=0 use continuity/analytic identity or arbitrary positive envelopes. In particular the unblurred 1,s combinations, since \({\cal H}(ts)+{\cal H}(-ts)=2\), are small on that disc. They are entire in t, so can later be propagated to r₀ entirely on fixed bounded paths.

## 2. Actual local analytic charts for the upper and lower boundary branches

We do not approach the slit by r-dependent imaginary offsets tending to zero. Instead there are fixed holomorphic sheets on one fixed complex t disc about \(r_0\), proved here. Define \(c(t)=1/t\) on this disc. Fix \(s_-<c_0<s_+\) strictly inside the analytic wavelength interval, sufficiently near \(c_0\). For real r near \(r_0\), write the lower integral using the transmitting \({\cal H}(rs)\) on [l,c(r)] and the upper integral using the imaginary tail
\[
\mathcal C(z)=(2/\pi)[z\sqrt{z^2-1}-\operatorname{arcosh} z]
\]
on [c(r),u]. Each contains the same factors \(s^{a+j}q(s)e^{-ir e\cdot d(s)}\) for a matrix entry. The lower [l,s_-] and upper [s_+,u] pieces are holomorphic in t on a fixed small disc: their real arguments stay a fixed distance away from the moving branch point at 1. Dominated integration in these fixed real s pieces requires no analytic extension of q there.

For the lower near-threshold piece, parameterize the contour by \(s=s_-+(c(t)-s_-)v,\ 0\le v\le1\). Locally \({\cal H}(z)=(1-z)^{3/2}A_-(z)\) for analytic \(A_-\), by integrating the square-root Airy derivative at 1. Thus \(1-ts=t(c(t)-s_-)(1-v)\), and its 3/2-power separates into a fixed-choice holomorphic factor positive at \(t=r_0\) and the real weight \((1-v)^{3/2}\). All other s-dependent factors now have holomorphic extensions along the short contour: this uses the locally analytic q, polynomial d, and the positive interval separated from s=0. Domain shrinking assures uniform bounds. Hence the lower integral extends holomorphically on one whole fixed complex t disc by dominated integration in v. For the upper near piece, use \(s=c(t)+(s_+-c(t))v\) and \(\mathcal C(z)=(z-1)^{3/2}A_+(z)\) with analytic \(A_+\). Here \(ts-1=t(s_+-c(t))v\) and the integrable factor is \(v^{3/2}\). This gives the upper holomorphic extension on the same reduced disc. These are genuine analytic sheets of the integrated weights, not analytic extension of the physical radial Fourier function through other cutoffs.

Call the resulting matrices \(K^{\rm lo}(t,e),K^{\rm hi}(t,e)\), each with two rows. On the real diameter, the boundary values of the positive signed Airy integral are exactly \(K^{\rm lo}\pm iK^{\rm hi}\), with opposite choices from upper/lower slit approaches. Bounded continuous boundary passage follows by dominated convergence, including N-dependence only through a fixed polynomial in t if P is included. On each respective half-disc the slit holomorphic function is therefore identical to that sheet: the difference has zero continuous boundary values on an open real interval, and by Schwarz reflection of the zero boundary values (or the zero-edge Morera argument) vanishes on the half-disc. Thus the positive signed Airy germ's upper and lower bypasses are continued on fixed discs across the slit, one for each boundary sign.

## 3. Finite propagation and exponential polynomial frame

For fixed real e in the cone, continue \(A^+(t,e)\) from its small central disc through a fixed compact upper-half-plane path in the slit domain to the overlap with the upper sheet near \(r_0\), then into its full local disc. Do the same by a fixed lower-half-plane bypass for the lower sheet. The paths are at a fixed positive distance from uncovered singularities; entering the fixed local disc avoids ever taking a vanishing-distance continuation limit. The unblurred combination propagates on a fixed bounded entire path. Uniform analytic envelopes on these finite neighborhoods are \(Ce^{Cm}\), by polynomial growth and fixed optical integrals, including the short moving contours. Propagation of smallness through a finite chain of overlapping fixed disks preserves a power \(Ce^{Cm}E^\theta\) for one \(\theta>0\): normalize by the common envelope, and use for each step the three-circle estimate from concentric radii \(r,2r,4r\), giving the square root of the prior smallness bound; a bounded finite number of steps is enough and does not grow with m. These are analytic comparisons of admitted fields from their guarded real values, not noisy contour samples.

On the chosen real interval about r₀ the sum and difference of the two continued \(A^+\) values give the lower and upper row vectors applied to \(P(te)\); the unblurred rows came from the central branch sum. Thus all six target rows acting on \(P(te)\) have magnitude at most \(Ce^{Cm}E^\theta\). The fixed real singular-value floor gives the same bound for \(P(te)\) on a real open annular sector. It contains a fixed rectangle; polynomial norm comparison from it to the disk gives
\[
1=\|P\|_{\mathcal K}\le Ce^{Cm}E^\theta,\quad\text{hence}\quad
E\ge c e^{-C'm}.
\]
This proves the required two-central-guard frame with only actual two-row guard data; the extra four linear constraints are analytic inference in a polynomial comparison. The proof needs only one real invertible annular site, not a uniform determinant bound over all angles.

## 4. Polynomial tests with actual raw moments and the rate

Reuse the real raw-energy argument of the degree-three guarded-polynomial-frame upper without changing the observation law. Choose larger central off-DC Taylor guards for K about ±\(t_*e_*\), radius \(r_g\), within its known local complex radius. Degree-N Taylor approximants \(K_{\pm,N}\) have error \(Ce^{-c_T N}\) on their own larger guards and coefficient/sup growth \(Ce^{C_T N}\) globally. Use actual polynomial localization windows
\[
L_{\pm,J}(k)=\left(1-|k\mp t_*e_*|^2/R^2\right)^J
\]
with fixed R large enough for nonnegativity on the containing disk. They are \(\ge\alpha^J\) on the inner guard balls and \(\le\beta^J\) outside the larger associated Taylor guard, \(0<\beta<\alpha<1\). Set \(a_*=-\log\alpha\), \(b_*=-\log\beta\). By choosing the inner guard radius small, fix a ratio \(J/N\approx\tau\) with \(C_T/(b_*-a_*)<\tau<c_T/a_*\). Then \(N=\lceil\lambda m\rceil,J=\lceil\tau N\rceil\) with large fixed \(\lambda\) makes \(e^{-c_TN}+\beta^J e^{C_T N}\) smaller than half the frame energy factor \(\alpha^J e^{-Cm}\), for all large m. Frame constants change when shrinking the inner guards but are fixed before choosing \(\lambda\).

For the degree-m Taylor polynomial \(P_m\) of W, \(\sum_\pm\int L_{\pm,J}|K P_m|^2\) is thus coercive at \(\alpha^J e^{-Cm}\). Replace the first factor by \(K_{\pm,N}P_m\) and then the second by the **actual two-row** F. The first error is absorbed by the frame and the second costs only the compact W Taylor tail \(C^{m+1}/(m+1)!\); the weighted Taylor matrices are uniformly bounded. The observable comparison tests \(L_{\pm,J}K_{\pm,N}P_m\) are polynomials of total order \(m+N+2J=\gamma m+O(1)\), \(\gamma=1+\lambda(1+2\tau)\) fixed. Their coefficients are bounded by \(e^{Cm}\|P_m\|\). Fixed-real-patch to fixed-complex-pose continuation and Cauchy on the actual raw fields bound their ordinary moments by \(\delta e^{C b/\log b}e^{Cm}(m!)^\gamma\), \(b=\log(1/\delta)\). Crucially the compact source residual is not multiplied by this data factorial. Balance the resulting \(e^{Cm}[\delta e^{Cb/\log b}(m!)^\gamma+(m!)^{-1}]\) polynomial norm bound, then extract DC jets and known square correction. The aggregate center/tensor and actual shear follow from the usual compact and positive eigenvalue floors. Fixed-n independent true HIT/MISS poses and a joint polynomially-accurate real raw-mean near-fit give the statistical rate, as in the earlier donor.

## Exact scope of the edge assumption

For a merely continuous q and no local analytic interval, the earlier exact six-row determination uses continuous boundary traces and remains valid, but this particular proof does **not** give a quantitative boundary-transfer rate. Its missing step is the fixed analytic disc of the moving cutoff integrals across a slit site: a generally nonanalytic density in \(s\) cannot be evaluated along the complex endpoint contour, and shrinking-distance continuation from one half-plane gives no fixed chain exponent by this argument. This is a limitation of the certificate, not an impossibility theorem for that class. The original uniform-cutoff model and other locally analytic positive effective spectra are covered. No leading-rate match or threshold on minimum tags is claimed.
