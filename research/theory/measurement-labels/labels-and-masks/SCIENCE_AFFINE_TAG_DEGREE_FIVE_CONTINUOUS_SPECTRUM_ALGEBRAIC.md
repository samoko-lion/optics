**New analytic recovery-stage document, independently audited; not an original historical byte stream.** One actual affine tag with positive continuous effective spectrum, fixed known phase, D≤5. Fixed cut-integrated polynomial tests remove the local q analyticity assumption. Sufficient algebraic rate, not matching, no complex samples or D≥6.

# One affine tag through degree five: integrated Airy cut frame for continuous spectra

Analytic donor pending independent audit. This removes the local-analytic-density assumption of the earlier fixed-sheet branch-bypass frame. The new estimate transfers **polynomially integrated** boundary rows to fixed complex arcs, not individual spectral values at a branch edge. It uses only the two actual calibrated HIT rows.

## Statement and scope

Use known positive reciprocal band \(J=[l,u]\subset(0,\infty)\), normalized clear Airy cutoff \(1/s\), known chromatic translation \(d(s)=(s^2,s^4)\), exact registered square, and one known nonconstant affine Bernoulli tag \(h(s)=a+bs\in[0,1]\). The true incident outcomes are tagged HIT, complementary HIT and pooled MISS; their two raw HIT means correspond to calibrated spectral weights 1,s by a fixed conversion. The known effective density \(q(s)\) is **continuous and strictly positive on the closed interval J**, with no derivative or analytic extension required anywhere in s. Conditional source profiles are fixed-degree polynomials in s of degree \(D\le5\), with arbitrary spatial coefficients of uniformly compact support. Use the admitted positive aggregate intrinsic isotropic tensor floor and common true shear. Actual iid fixed-incidence poses on a fixed bounded square constitute one available design.

Then the previous guarded raw moment argument gives an algebraic upper also for this continuous spectrum: for a fixed finite \(\gamma>1\), a raw patch discrepancy \(\delta\) yields true shear discrepancy at most
\[
C \delta^{1/(\gamma+1)}\exp[C'\log(1/\delta)/\log\log(1/\delta)],
\]
and the paid iid minimax RMSE has upper \(n^{-1/[2(\gamma+1)]+o(1)}\). Constants are fixed for the known spectrum/phase/patch and may deteriorate in degenerate families. There is no leading match, finite-pose, minimal-tag, or uniform-continuous-spectra claim.

## 1. Setup, central actual guards and a real rank site

For a vector P of polynomials in k, of degree at most m and length D+1, write its direction-e coefficient vector as \(p_e(t)=P(te)\). Let
\[
K_{aj}(k)=\int_l^u s^{a+j}H_s(|k|)e^{-ik\cdot d(s)}q(s)\,ds,\qquad a=0,1,\quad j=0,\ldots,D .
\]
The physical coefficient response is \(K P\), a two-row Fourier vector. The earlier raw-energy upper needs a quantitative test-polynomial frame on some two fixed opposite off-DC central real frequency guard balls:
\[
\|K P\|_{L^2(\Omega_+\cup\Omega_-)}\ge c e^{-C m}\,\|P\|_{L^2(\mathcal K)},\qquad
\mathcal K=\{|k|\le1/l\}. \tag{F}
\]
Only this frame proof changes. It does not acquire Fourier samples at these guards; they are regions for the deterministic raw moment analysis.

Choose any real \(r_0\in(1/u,1/l)\). The previous six-row exact rank theorem for continuous positive q yields a real direction \(e_*\) with full 6×6 rank at this r₀ when testing monomials 1 through s⁵ inclusive. Its rows are unblurred 1,s, lower true Airy weights H,sH, and upper imaginary-tail weights C,sC. For D<5 use the first D+1 columns. The fixed real matrix \(M_0(e)\) of these rows at \(r_0\) thus has a positive smallest singular value on a sufficiently small closed real cone about \(e_*\). Denote by \(M(r,e)\) the same six boundary rows on a surrounding real interval defined below. They are continuous in r and e by the compact spectrum and vanishing of the Airy cutoff edge. All subsequent cones and intervals are fixed once these facts are used.

For (F), normalize \(\|P\|_{L^2(\mathcal K)}=1\), and set \(E=\|KP\|_{L^2(\Omega_+\cup\Omega_-)}\). Place the guards at \(\pm t_*e_*\), \(t_*>0\) sufficiently small, with positive fixed radii small enough for local Airy holomorphy and the real angular cone. As in the earlier guard proof, the polynomial coefficient inequality supplies \(e^{Cm}\) bounds on P and derivatives on fixed complex sets. On the real guard balls K has fixed analytic neighborhoods. The gradient bound on K P and a local area estimate yield \(\sup |KP|\le Ce^{Cm}E^{1/2}\) on smaller guard balls if E≤1. By the same fixed real-node signed-germ interpolation, uniformly over a fixed smaller real cone about \(e_*\), the two analytic integrals near t=0
\[
A_a^\pm(t,e)=\int_l^u s^a {\cal H}(\pm ts)\,
 e^{-it e\cdot d(s)}\left(\sum_{j=0}^D s^j P_j(te)\right) q(s)\,ds,\qquad a=0,1
\]
are bounded by \(Ce^{Cm}E^{\theta_0}\) on a fixed central complex disc. Here \({\cal H}(z)=1-(2/\pi)(\arcsin z+z\sqrt{1-z^2})\) is the signed Airy analytic branch. \(A^+\) is bounded by true data comparisons on its own positive real guard interval, \(A^-\) on its own negative real guard interval; they are not physical profiles on the opposite signs. The usual geometric remainder/Lebesgue bounds on two small real intervals give a fixed \(\theta_0>0\). Their sum is twice the unblurred 1,s row vector \(X(t,e)\), which is entire.

## 2. Fixed complex contours for polynomially integrated real cut values

Choose fixed positive numbers
\[
0<r_-<1/u<r_0<1/l<r_+,\qquad I=[r_-,r_+] .
\]
No branch threshold occurs at either endpoint for any s in the admitted band. Near the lower endpoint every Airy fiber uses the ordinary analytic branch. Near \(r_+\), all arguments rs are >1 by a fixed margin, and each upper or lower sheet extends separately and holomorphically across that real endpoint by the fixed local square-root and arcosh branches. This last assertion does **not** analytically continue q in s: the s-range remains entirely real, and the complex t discs have uniform phase and transfer bounds for all fixed real s, so dominated integration supplies the endpoint extensions. Fix an upper bypass path \(\Gamma_+\) from \(r_-\) to \(r_+\) above I and a lower bypass \(\Gamma_-\) below it, for example a finite rectangle's three sides in the relevant half-plane. The only real path points are the two safe endpoints. Each bypass and its endpoints have a finite collection of known analytic neighborhoods of their own \(A^+\) sheet. Finite chains of overlapping fixed discs carry smallness from the central disc into each bypass, keeping the bound \(Ce^{Cm}E^\theta\), \(\theta>0\). Indeed use the three-circle bound between radii \(r,2r,4r\), with uniform \(e^{Cm}\) envelopes on those fixed sets; the number of steps is fixed and depends on no degree or discrepancy. The unblurred entire \(X\) obtains the same type of bound on real I by a finite chain. All bounds are uniform for e in the smaller fixed real cone.

For r∈I the two continuous real boundary values of \(A^+\) are of the form \(H_a(r,e)\pm i C_a(r,e)\). In these symbols H integrates the Airy transmitting part \(s<1/r\), C the imaginary Airy continuation \(s>1/r\), with the actual common phase, polynomial p, q and s^a. Boundary continuity and dominated limits hold for arbitrary continuous q: each fiber boundary value is bounded, continuous at its threshold (where the Airy edge vanishes), across the two compact real variables. We do not need to propagate pointwise smallness to those values.

For every holomorphic polynomial test \(\pi(t)\), Cauchy's theorem in the upper half-domain with boundary I yields
\[
\int_I \pi(r) A^+_\uparrow(r,e)\,dr
=\int_{\Gamma_+} \pi(t) A^+(t,e)\,dt,
\]
where both paths are oriented from \(r_-\) to \(r_+\); the analogous lower identity uses \(\Gamma_-\). One justification is to displace the real interval a little into its half-plane, connect to the same endpoints using their local discs, then let the displacement go to zero under the continuous bounded boundary values. The entire interval is not assumed holomorphic through the real cut. Therefore each of the six real boundary rows \(M(r,e)p_e(r)\) has polynomial-integrated size bounded by
\[
\left|\int_I \pi(r)\,[M(r,e)p_e(r)]_j\,dr\right|
 \le C e^{Cm} E^\theta
       \sup_{t\in I\cup\Gamma_+\cup\Gamma_-}|\pi(t)|.
 \tag{C}
\]
For the four H,C rows use sum and difference of the two arc integrals (complex polynomial tests may be used; no use of real/imaginary parts of arbitrary Fourier products). For the two unblurred rows use the established entire X bound on I. These are identities and analytic estimates comparing admitted polynomial fields; neither boundary values nor complex arcs are supplied as measurements.

## 3. Convert the integrated control to a real spatial-polynomial frame

At \(r=r_0\), \(M_0(e)^* M_0(e)\) has a uniform positive floor on the cone. It follows by continuity that the Hermitian part of \(M_0(e)^*M(r,e)\) stays uniformly positive on a fixed real neighborhood \(I_0\subset(1/u,1/l)\) of \(r_0\), uniformly in e. On the rest of I this matrix is merely bounded. Choose a smaller fixed interval S inside \(I_0\) and a fixed \(R>\max_{r\in I}|r-r_0|\). The real radial localizer
\[
\ell_J(r)=\left(1-\frac{(r-r_0)^2}{R^2}\right)^J
\]
is nonnegative on I, is at least \(\alpha^J\) on S, and at most \(\beta^J\) outside \(I_0\), with \(0<\beta<\alpha<1\). The fixed-interval polynomial comparison yields
\(\|p_e\|_{L^2(I)}\le C_0^{m+1}\|p_e\|_{L^2(S)}\). Consequently for \(J=\lceil A m\rceil\) with \(A\log(\alpha/\beta)>2\log C_0\), the localized form satisfies
\[
\operatorname{Re}\int_I \ell_J(r)\,
    \bigl(M_0(e)p_e(r)\bigr)^* M(r,e)p_e(r)\,dr
\ge c e^{-Cm}\|p_e\|_{L^2(I)}^2 .
\]
The proof is the same two-region coercivity estimate as in the matrix lower: central contribution \(c\alpha^J C_0^{-2(m+1)}\), possible negative exterior at most \(C\beta^J\); no smoothness outside the local rank neighborhood is required.

Every scalar test \(\ell_J(r)\overline{[M_0(e)p_e(r)]_j}\) in this form is the restriction of a holomorphic polynomial (conjugate its coefficients and evaluate at t), of degree at most \(m+2J\). Its sup on the fixed contours and I is at most \(Ce^{Cm}\) under the global normalized disk polynomial norm, uniformly over e. Apply (C) to the six tests. This gives \(\|p_e\|_{L^2(I)}\le Ce^{Cm}E^{\theta/2}\) for all e in the cone. Integrate over a real radial subinterval inside \(I_0\) and that cone; it contains a fixed planar rectangle in \(\mathcal K\) and the radial Jacobian is bounded there. Polynomial norm comparison from that fixed rectangle to the whole disk yields \(1\le Ce^{Cm}E^{\theta/2}\), hence (F).

The decisive choice is to localize after integrating the two real boundary sides, using only a constant matrix \(M_0(e)\) inside the energy test. No approximation of a possibly nonanalytic q-dependent real annular response by a degree-m Taylor series is needed. The additional contour-test degree affects only the exponential frame constant \(C\) in (F), not the eventual factorial order of the physical raw moments.

## 4. Return to the actual raw two-row energy tests and count rate

For the data comparison, write \(F=K W\), \(W=B_QG\) the compact coefficient transforms convolved with the actual normalized square. Use the earlier degree-three/locally-analytic degree-five guarded moment engine with (F): Taylor-approximate the true 2×(D+1) K on two **larger central off-DC** guards using polynomials \(K_{\pm,N}\), and multiply by polynomial guard windows \(L_{\pm,J_g}\) in k. In these central neighborhoods K is holomorphic regardless of q, so inner Taylor error \(e^{-cN}\) and exterior growth \(e^{CN}\) are balanced by shrinking the inner guard and fixing \(N=\lceil\lambda m\rceil,J_g=\lceil\tau N\rceil\). The raw test \(L_{\pm,J_g}K_{\pm,N}P_m\), for degree-m Fourier Taylor polynomial \(P_m\) of W, controls \(\sum_\pm\int L_{\pm,J_g}|KP_m|^2\) up to half the frame lower and the separate compact-source residual. These **data** tests have degree \(m+N+2J_g=\gamma m+O(1)\), \(\gamma=1+\lambda(1+2\tau)\). They involve only the actual two raw mean rows. The analytic cut-contour tests of §3 proved a frame on polynomials; they do not introduce measured rows or an extra raw derivative factorial.

Fixed real-patch bandlimited continuation to a fixed complex pose polydisc and Cauchy give an actual raw moment error \(\delta e^{C b/\log b}e^{Cm}(m!)^\gamma\), \(b=\log(1/\delta)\), for these test degrees. The degree-m compact W Taylor residual is \(e^{Cm}/m!\) and enters after row approximation without this data factorial. Balance \((\gamma+1)\log(m!)\approx b\), extract true coefficient jets (correct only the actual square at DC), aggregate with the fixed target weights, and use the positive intrinsic isotropic tensor to recover true shear. This proves the stated deterministic modulus. Actual iid uniform fixed-incidence poses and true categorical mark indicators admit a polynomially accurate fixed-patch joint mean fit using the earlier Legendre construction; bounds on the failure event plus the deterministic result yield the stated algebraic RMSE.

No step depends on q being holomorphic anywhere. The guard-matrix steps use bounded analytic frequency neighborhoods *before the first cutoff*, and the cut values are integrated from fixed safe endpoints. Beyond fixed strictly positive continuous q or beyond D≤5, the earlier real-rank premise is not addressed here. The proof does not optimize the exponent or give a positive lower on a real-angle determinant uniform across optical families. It provides no minimum label count, practical dose, or finite-raster stability.
