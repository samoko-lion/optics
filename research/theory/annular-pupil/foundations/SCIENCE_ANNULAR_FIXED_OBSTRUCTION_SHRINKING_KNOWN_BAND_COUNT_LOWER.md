**New recovery-stage exact analytic author proof, independent math and physical static PASS.** Distinct parameter path: fixed actual known ρ,L, shrinking upper known band Uγ=L/ρ−γ, normalized actual uniform qγ and cubic Aγ, same known state in both worlds. Each fixed finite regularity cap K and order M chosen before γ, actual endpoint-neighborhood taper, O(γ^{M+2}) raw contrast and KL≤B_M nγ^{2M+4}; excludes each fixed polynomial budget under same class with fixed order dependent gap. Not fixed-band varying ρ, no common all-order derivative bound or optimum.

# Fixed annular obstruction, shrinking known-band gap: arbitrary fixed-order cancellation under one finite regularity class

Status: exact analytic candidate for independent audit. Depend on the independently verified touching actual finite endpoint profile jet alias. This is a **new distinct moving-band path**, not the moving-obstruction benchmark with fixed \([L,U]\). No new optical evaluation or sharp rate.

## 1. Fixed operators and known moving spectrum

Fix \(0<\rho<1\), \(L>0\), and contact endpoint \(U_*=L/\rho>L\). The known normalized uniformly illuminated annular pupil, zero chromatic displacement and unit efficiency are fixed. For each small \(\gamma>0\), admit the known interval
\[
I_\gamma=[L,U_\gamma],\qquad U_\gamma=U_*-\gamma,\qquad
q_\gamma(s)=1/(U_\gamma-L).
\]
Thus the same pupil has strictly disjoint effective clear cutoff supports for every \(\gamma>0\), with \(\rho U_\gamma<L\); the spectral density and upper endpoint change across these experiments, not across the two compared worlds of one experiment. The target is the true normalized cubic selected sky covariance, with \(\tau_\gamma(s)=A_\gamma s^3,\ A_\gamma=(\int_{I_\gamma}q_\gamma(s)s^3ds)^{-1}\). In particular \(A_\gamma\to A_*=(\int_L^{U_*}q_*(s)s^3ds)^{-1}>0\). There are no spectral atoms, wavelength labels, or varying unknown calibration.

Use a common compact spatial support and a smooth even centered conditional probability baseline \(f_*(x)\), independent of \(s\), with a uniformly positive density on a smaller compact disk and strict support/selected positive covariance reserve. Prescribe any finite highest derivative order \(K\ge0\) for a regularity envelope on the actual conditional sky profiles in spectral TV, with strict headroom at this baseline for the constrained finite norms. The same cap constants and compact spatial support apply throughout the moving-band family. For definiteness the norm of a signed spatial density is its \(L^1(dx)\) norm (the factor \(1/2\) in probability TV distances is irrelevant). The argument also works if finitely many additional spatial/mixed derivative norms are bounded with strict baseline headroom: the spatial derivatives here are finite fixed smooth bumps. An exact constraint that forbids spectral variation (zero derivative cap) does not have this headroom and is not covered.

Fix an integer \(M\ge K\). The accepted contact finite-jet theorem (optics_annular_touching_any_fixed_finite_actual_endpoint_profile_jets_exact_cubic_alias_20261223.md, independent redteam audit optics_annular_touching_any_fixed_finite_actual_endpoint_profile_jets_exact_cubic_alias_independent_redteam_audit_20261223.md) supplies a finite polynomial multiplier \(F(s,z)=\sum_{m=0}^{J_M}z^m f_m(s)\) with smooth real coefficients on \([L,U_*]\) such that
\[
\begin{split}
&\int_L^{U_*}H_\rho(rs)F(s,r^2)\,ds=0
  \quad(r\ge0),\\
&\int_L^{U_*}s^3 f_0(s)\,ds
=D_*:=54(\rho^{-2}-1)(1+\rho^{-1})/(U_*L)>0,\\
&f_m^{(j)}(L)=f_m^{(j)}(U_*)=0
\quad(0\le j\le M,\ 0\le m\le J_M).
\end{split}
\tag{1}
\]
These are the **physical adjoint output** zero jets, not zero boundary jets of the auxiliary contact test \(b\). The exact optical null and nonzero cubic row both hold by that theorem.

## 2. Smooth truncation with common finite derivative budget

Take a fixed centered even smooth compact unit-mass spatial bump \(\chi\) inside the uniform positive disk. Put \(T=\partial_1^2-\partial_2^2\) and
\[
 G_s(x)=\sum_{m=0}^{J_M} f_m(s)(-\Delta_x)^mT\chi(x).
\]
It has zero mass and centroid, the fixed support, and is smooth as a function of \(s\) with values in spatial \(L^1\) (or any fixed finite spatial derivative norm). Equation (1) and Taylor's integral remainder give, for \(0\le j\le M+1\) near either fixed contact endpoint \(e=L,U_*\),
\[
 \|\partial_s^j G_s\|_1\le C_M |s-e|^{M+1-j}.
\tag{2}
\]
For \(j=M+1\) this is just boundedness. The constants are finite because only finitely many contact coefficient functions and spatial derivatives occur.

Choose a fixed real smooth cutoff \(\vartheta:\mathbb R\to[0,1]\), zero for \(t\le1/3\) and one for \(t\ge1\). On \(I_\gamma\) put
\[
 w_\gamma(s)=\vartheta((s-L)/\gamma)\,
                 \vartheta((U_\gamma-s)/\gamma).
\]
This is zero in neighborhoods of both **actual** endpoints, and one except in two endpoint strips of width \(\gamma\). Extend \(w_\gamma G_s\) by zero for \(s>U_\gamma\) up to \(U_*\). The difference from \(G_s\) on the contact interval is supported in the left strip of width \(\gamma\) and the right strip of width \(2\gamma\) (including the removed interval \([U_\gamma,U_*]\)). Thus
\[
 \int_L^{U_*}\|G_s-w_\gamma(s)G_s\|_1\,ds
 \le C'_M\gamma^{M+2}.
\tag{3}
\]
The cutoffs incur no hidden finite regularity loss. In their transition strips, \(|s-e|\le2\gamma\) for the corresponding **contact** endpoint \(e\). Each product-rule term in \(\partial_s^j(w_\gamma G_s)\) with \(\ell\) derivatives on \(w_\gamma\) is \(O(\gamma^{-\ell}\gamma^{M+1-(j-\ell)})=O(\gamma^{M+1-j})\), for \(j\le K\le M\), by (2). Away from the strips the original smooth derivative bounds suffice. Hence the \(s\)-derivative norms through order \(K\) are bounded by constants independent of small \(\gamma\). The same argument in a prescribed finite spatial derivative norm works by the finite smooth spatial sum defining \(G_s\).

Set the physical conditional densities, for \(s\in I_\gamma\),
\[
 f^\pm_{\gamma,s}(x)=f_*(x)\ \pm\
               \epsilon_M\,q_\gamma(s)^{-1}\,w_\gamma(s)G_s(x).
\tag{4}
\]
The factor \(q_\gamma^{-1}=U_\gamma-L\) is constant in \(s\) and uniformly bounded above and below near contact. Thus (4) has the same uniform finite derivative bounds and common support before scaling. Choose one \(\epsilon_M>0\) (depending on \(M,K\), the prescribed cap constants, spatial reserves and baseline, **not** on \(\gamma\)) sufficiently small to keep both densities nonnegative within the positive reserve, and within the fixed derivative envelope. Conditional masses and centroids are exactly unchanged. These are actual smooth conditional profiles, equal to their common baseline in neighborhoods of both moving endpoints and hence matching its actual jets there to **all orders for each fixed positive \(\gamma\)**.

For a fixed \(M\) and for all \(\gamma\) these are members of the same finite-\(K\) bounded regularity design class, defined by the same constants on the varying known spectral interval. The extensions by baseline beyond \(U_\gamma\) also obey the same finite derivative cap on the fixed contact interval if desired. The argument does **not** give a uniform all-order derivative envelope as \(\gamma\downarrow0\); this distinction prevents a false conflict with the all-order flat-contact uniqueness result.

## 3. Actual raw field and nonvanishing true target contrast

Let \(P_s\) be the fixed known normalized annular intensity for color \(s\). For any pose \(v\), write \(J_s(v,x)\in[0,1]\) for the probability that a point emitted from spatial position \(x\) lands in the translated unit square at \(v\). The signed null (1) after multiplication by \(\widehat{T\chi}(k)\) means
\[
\int_L^{U_*} P_s*G_s\,ds=0
\]
as an actual signed spatial density. Indeed the signed integrand is \(L^1\) in space and spectrum; uniqueness of Fourier transforms, with \(\widehat{P_s}(k)=H_\rho(s|k|)\), gives the identity. Therefore
\[
 \int_L^{U_*}\int J_s(v,x)G_s(x)\,dx\,ds=0
\quad\hbox{for every }v .
\tag{5}
\]
The difference of the actual raw HIT probabilities in (4) is
\[
\begin{split}
 p^+_\gamma(v)-p^-_\gamma(v)
 &=2\epsilon_M\int_{I_\gamma}\int
       J_s(v,x)w_\gamma(s)G_s(x)\,dx\,ds\\
 &=2\epsilon_M\int_L^{U_*}\int
       J_s(v,x)(w_\gamma(s)-1)G_s(x)\,dx\,ds .
\end{split}
\]
The known \(q_\gamma\) cancels exactly. The extended \(w_\gamma G_s\) is understood as zero outside \(I_\gamma\). By (3) and \(0\le J_s\le1\),
\[
 \sup_{v\in\mathbb R^2}|p^+_\gamma(v)-p^-_\gamma(v)|
 \le 2\epsilon_M C'_M\gamma^{M+2}.
\tag{6}
\]
The same bound holds for the negative HIT difference of the true MISS event. This is an upper on a particular pair's discrepancy, not an asymptotic equivalence or a direct-Fourier noisy-observation claim.

For the selected covariance, only \(m=0\) in \(G_s\) contributes degree-two moments, and \(\int xx^\top T\chi\,dx=2\operatorname{diag}(1,-1)\). The difference of selected covariance tensors, at unchanged center and trace, is
\[
 \Sigma^+_\gamma-\Sigma^-_\gamma
  =4\epsilon_M A_\gamma
      \left(\int_{I_\gamma}s^3 w_\gamma(s)f_0(s)\,ds\right)
      \operatorname{diag}(1,-1).
\tag{7}
\]
Dominated convergence (or the same Taylor bound) gives a strictly positive coefficient limit \(4\epsilon_M A_*D_*\), using (1). For sufficiently small \(\gamma\) the covariance contrast is bounded below by a fixed positive constant, depending on \(M\) but not \(\gamma\). The positive tensor reserve keeps both selected covariances positive definite. In the selected aggregate intrinsic-isotropy shear model the normalized SPD shear \(S=\Sigma^{1/2}/(\det\Sigma)^{1/4}\) is continuous and distinguishes these nonzero same-trace covariance contrasts. Using each world's own inverse-pulled intrinsic profile and the strict support/size reserve realizes a nonzero true shear contrast bounded below by some \(\Delta_M>0\) for all small \(\gamma\). A scalar aligned component can be used by choosing a compatible diagonal baseline with interior stretch and sufficiently small amplitudes. This is not a claim of arbitrary fixed intrinsic endpoint templates.

## 4. Actual bounded fresh-pose count consequence

Fix a common bounded registered pose set (with open patch if considering exact identifiability). Over its compact closure, the common compact spatial source support, and \(s\in[L,U_*]\), there are constants \(a,b>0\) with
\[
 a\le J_s(v,x)\le1-b .
\]
For each fixed finite translated square, strictly positive capture and strictly positive complement follow from the normalized nonzero annular analytic intensity: it cannot vanish identically on the open square nor on the open complement. The aperture integral depends continuously on this compact set of colors and positions by the known fixed-pupil scaling and bounded support of the square. Compactness gives the floors. They hold for every admitted mixture of compact probability profiles including both worlds in (4), since these are positive unit masses.

For one true paid incidence at a given registered pose the complete Bernoulli law has HIT probability \(p^\pm_\gamma(v)\) and true pooled MISS complement. From (6) and the elementary KL versus chi-square inequality,
\[
 \operatorname{KL}(\mathrm{Bern}(p^+_\gamma(v)),
                         \mathrm{Bern}(p^-_\gamma(v)))
 \le \frac{(p^+_\gamma(v)-p^-_\gamma(v))^2}
                 {p^-_\gamma(v)(1-p^-_\gamma(v))}
 \le B_M\gamma^{2M+4}.
\tag{8}
\]
Here \(B_M\) is a finite positive constant independent of \(\gamma\) and of the bounded-pose policy. For an adaptive fresh-pose experiment with the same causal action kernels in both worlds and a fixed true science incidence cap \(n\), the chain rule gives joint KL at most \(B_M n\gamma^{2M+4}\). If an independent matched point/reference record is separately purchased, or any common conditional source-independent reference kernel is used, its conditional KL is zero because true optics and known \(q_\gamma\) coincide across the pair. Costs include every incident HIT or MISS; no extra free spectral/phase observations are added. The result is not a lower bound for arbitrary unbounded pose regions or source-dependent additional measurements.

For \(n\le c_M\gamma^{-(2M+4)}\) with sufficiently small fixed \(c_M>0\), Pinsker gives joint TV \(\le1/4\). The two-point squared-loss testing bound for a nonzero true scalar parameter gap \(\Delta_M\) then gives worst RMSE at least \((\Delta_M/(2\sqrt2))\sqrt{3/4}\). For matrix shear/covariance use its norm metric and nearest-target testing in exactly the same way. All constants may depend on \(M\) and the common chosen finite regularity cap.

## 5. Quantifiers and boundary

For any **fixed finite** regularity order \(K\) and fixed cap with the strict baseline headroom above, each integer \(M\ge K\) yields a family of hard pairs with one amplitude fixed across sufficiently small gaps. In particular, for any prescribed fixed polynomial science budget \(n(\gamma)=O(\gamma^{-p})\), choose \(M\ge K\) once with \(2M+4>p\). Along this known-band shrinking-gap path the worst minimax risk on that finite-\(K\) class has a strictly positive lower limit bound at that budget. The positive bound may depend on \(p\) (via \(M,\epsilon_M,\Delta_M\)); it is not uniform as the requested polynomial power grows. No diagonal construction with a fixed nonvanishing gap as \(M\to\infty\), no superpolynomial matching upper or lower rate, and no practical threshold is claimed.

These pairs are even locally flat at the endpoints for each positive gap but do not have a single uniform all-order derivative envelope across shrinking gaps. The fixed positive-gap exact cubic identification theorem is not contradicted: its known subcritical operator remains injective on the target at each fixed \(\gamma>0\), and (6) only concerns small, not identically zero, raw-law discrepancy there.

This uses **fixed obstruction \(\rho\) and changing known spectral interval/density and normalized cubic target**, unlike the separate moving-source correction along a fixed spectral bracket with \(\rho\uparrow\rho_c\). No implication about that fixed-bracket varying-obstruction path follows here. It is an ideal normalized-annular-pupil statement, not an instrument or measured photon claim.
