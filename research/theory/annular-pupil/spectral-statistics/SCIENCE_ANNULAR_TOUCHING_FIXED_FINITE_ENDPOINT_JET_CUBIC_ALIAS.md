**New recovery-stage analytic author proof, independent static math PASS.** Fixed finite M actual conditional endpoint derivatives in TV can agree through M while true positive normalized source pair matches entire raw optical law at touching and differs cubic covariance. Smooth positive q and local reserve, no arbitrary endpoint table/uniform M contrast. All-order actual flat source prior separate.

# Touching annular supports: any fixed finite number of actual endpoint profile jets can still admit a cubic alias

Status: new exact analytic refinement for independent audit. This is distinct from the independently verified all-order-flat endpoint identification theorem and does not alter the broad unregularized cubic threshold. No optical computation or noisy-rate assertion.

## 1. Precise class and held dependencies

Use the known normalized uniformly illuminated annular pupil, obstruction ratio \(0<\rho<1\), \(0<L<U\), touching \(\rho U=L\), zero chromatic displacement, unit efficiency, and calibrated positive normalized spectral density \(q(s)\,ds\) on \([L,U]\). For the smooth conditional source refinement take \(q\in C^\infty([L,U])\), with \(q>0\) through both endpoints (the fixed uniform density is included). In fact \(C^M\) on one-sided endpoint neighborhoods suffices for agreement of actual endpoint jets through the fixed order \(M\) if smoothness elsewhere is not required. The target \(\tau(s)=A s^3,\ A=(\int q(s)s^3ds)^{-1}\) is the same fixed selected covariance target. The conditional **post-shear, pre-phase** sky profiles may vary independently except for the specified common endpoint jets. They have exact unit flux, a common compact support bound, and a fixed smooth centered even baseline \(f_*(x)\) positive on a smaller spatial disk, with strict support/selected positive covariance reserve. In particular the baseline may be independent of \(s\). We impose equality with its actual one-sided spectral jets at both endpoints through a specified finite order \(M\ge0\). These are not intrinsic (pre-shear) endpoint templates, and no claim for an arbitrary prescribed endpoint jet table without admissibility reserve is made.

Depend on the accepted touching Green-flux construction:
- optic and differential operator: optics_annular_pupil_continuum_DC_rows_and_polynomial_annihilator_exact_alias_20261223.md;
- touching endpoint functionals and rational endpoint prescription: optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md §§1–4.

In that notation \(z=|k|^2\), \(\mathcal L_z=\sum_{j=1}^4 c_j(s,z)D_s^j\) has smooth \(s>0\) coefficients polynomial in \(z\), satisfies \(c_4(L,0)c_4(U,0)\ne0\), \(\mathcal L_0 s^3=0\), and annihilates the actual piecewise annular OTF \(H_\rho(|k|s)\) distributionally. Its Green boundary concomitant depends only on \(b,b',b'',b'''\) and the same orders of the optical test. The accepted touching proof provides rational boundary rows \(\mathsf B_L,\mathsf B_U\) regular at \(z=0\), prescribed independently as functionals of an arbitrary smooth test. Evaluated on the true physical OTF in the endpoint neighborhoods (away from the finite exceptional frequencies), they give equal values, not merely equal analytic continuations. The ordinary triangular Green-coefficient inversion supplies eight rational endpoint jets
\[
R_{e,j}(z)=D_s^j b(e,z),\quad e\in\{L,U\},\quad 0\le j\le3,
\]
regular at \(z=0\), before any denominator clearing. The accepted nonzero DC pairing of these boundary rows is
\[
-\{\mathsf B_U(s^3)|_0-\mathsf B_L(s^3)|_0\}
=\frac{54(\rho^{-2}-1)}{UL}(1+\rho^{-1}).
\tag{1}
\]
No new optical operator or endpoint boundary prescription is needed.

## 2. Prescribe actual-adjoint endpoint zero jets recursively

Write the formal adjoint in ordinary differential form
\[
F(s,z):=\mathcal L_z^*b(s,z)
=\sum_{j=1}^4(-D_s)^j(c_j b)
=\sum_{j=0}^4 d_j(s,z)D_s^j b(s,z),
\]
where the \(d_j\) are smooth in \(s>0\) and polynomial in \(z\), with \(d_4=c_4\). The existing jets of \(b\) through order 3 at each endpoint are reserved for the old Green boundary flux. There are additional free higher endpoint derivatives. For \(k=0,1,\ldots,M\), impose \(D_s^k F(e,z)=0\). The exact recursion is
\[
R_{e,k+4}
=-\frac{1}{c_4(e,z)}
\sum_{\substack{0\le j\le4,\ 0\le i\le k\\(j,i)\ne(4,k)}}
\binom{k}{i}\,D_s^{k-i}d_j(e,z)\,R_{e,j+i}.
\tag{2}
\]
All jet indices in the sum are \(\le k+3\). Thus the finite recursion is triangular. Every new \(R_{e,k+4}\) is rational in \(z\) with real coefficients, regular at \(z=0\): \(c_4(e,0)\ne0\), and all the input jets and coefficients have this property. The possible exceptional frequencies where rational formulas are singular need not be evaluated.

Choose a common real polynomial \(D_M(z)\) clearing the denominators of the finitely many rational functions \(R_{e,j}\) for \(0\le j\le M+4\), normalized \(D_M(0)=1\). This is possible by reducing all rational representations at zero first. Ordinary two-endpoint Hermite interpolation with endpoint derivatives
\[
D_s^j b(e,z)=D_M(z)R_{e,j}(z),\qquad 0\le j\le M+4
\]
gives a \(b(s,z)\) polynomial in \(s\) of degree at most \(2M+9\) and polynomial in \(z\) of some fixed finite degree depending on \(M\). The coefficients can be real because the endpoint data are real rational functions and \(L,U\) real distinct. This interpolation is used over the polynomial coefficient ring in \(z\); equivalently apply scalar Hermite interpolation to each coefficient. We never need singular rational endpoint values themselves. The interpolant need not vanish at either endpoint: forcing those old auxiliary jets to zero would destroy the optical Green flux.

The resulting actual signed spectral multiplier \(F(s,z)=\sum_{m=0}^{K_M}z^m f_m(s)\) has smooth bounded real coefficients \(f_m\) on \([L,U]\). Equation (2), after multiplication by the common \(D_M(z)\), gives polynomial identities \(D_s^k F(e,z)=0\) for every \(0\le k\le M\). In particular every coefficient satisfies
\[
 f_m^{(k)}(L)=f_m^{(k)}(U)=0,\qquad m=0,\ldots,K_M,\quad k=0,\ldots,M.
\tag{3}
\]
This is a statement about the **adjoint output**, not the auxiliary \(b\).

## 3. Same optical identity and same nonzero DC target pairing

The Green identity uses only endpoint derivatives of \(b\) through order three. They are the old prescribed ones multiplied by the **same** \(D_M(z)\) at both ends. For every real \(r=|k|\) away from the finite exceptional endpoint/denominator set, the held distributional interior annihilator and boundary identity therefore give
\[
\int_L^U H_\rho(rs)F(s,r^2)\,ds
=-D_M(r^2)\{\mathsf B_U(H_\rho)-\mathsf B_L(H_\rho)\}=0.
\tag{4}
\]
The interior moving-edge terms remain absent by the unchanged held distributional annihilation. The integral on the left is continuous on each compact \(r\)-interval, including every exceptional \(r\), because the actual OTF is continuous and \(F\) is polynomial in \(z\) with compact spectral interval and bounded coefficients. Hence (4) holds for all \(r\). This creates no spectral atom: \(F\) is an ordinary bounded function on the closed admitted interval, not a distributional endpoint derivative.

At \(z=0\) use \(\mathcal L_0 s^3=0\) and \(D_M(0)=1\). Equation (1) gives
\[
 \int_L^U s^3 f_0(s)\,ds=\frac{54(\rho^{-2}-1)}{UL}(1+\rho^{-1})\ne0.
\tag{5}
\]
The higher Hermite jets do not affect this integration-by-parts identity. Thus cancellation of all actual finite endpoint jets has not forced the cubic target pairing to zero.

## 4. Lift to actual positive smooth conditional differences

Take a fixed centered smooth even compact unit-mass spatial bump \(\chi\) supported inside the baseline's uniform positive reserve disk. With \(T=\partial_1^2-\partial_2^2\) define
\[
 v_s(x)=q(s)^{-1}\sum_{m=0}^{K_M} f_m(s)(-\Delta_x)^m T\chi(x).
\]
This is a real bounded smooth function of spatial coordinates and, for smooth \(q\), jointly smooth through the closed admitted spectral interval. It has the same fixed compact spatial support. By (3), its actual one-sided derivatives \(\partial_s^k v_s\) vanish as spatial functions (hence in spatial TV) at **both** endpoints for \(0\le k\le M\). Multiplication by \(q^{-1}\) preserves these zero jets by Leibniz's rule, using the positive density floor and the corresponding regularity of \(q\). There is no hidden optical deconvolution here.

Take the two conditional probability densities \(f_s^\pm=f_* \pm \epsilon v_s\) for sufficiently small fixed \(\epsilon>0\). All per-color masses and centers are exactly unchanged by spatial integration by parts; positivity and support follow from the common baseline reserve and finite derivative bounds. Both models agree with the same baseline's actual endpoint profile jets through \(M\). If some additional **fixed finite** derivative-norm envelope is imposed and the baseline has strict slack, shrinking \(\epsilon\) further preserves that envelope: the finitely many derivatives of this perturbation are bounded. This does not establish any fixed infinite-order norm bound. By (4), the full optical Fourier difference is zero at all frequencies. The actual real-space raw square HIT and true MISS law agree at every pose; any independent same-state reference is identical.

Only the \(m=0\) term contributes spatial moments through degree two. Since \(\int x x^\top T\chi\,dx=2\operatorname{diag}(1,-1)\), the two selected covariance tensors differ by
\[
4\epsilon A\,\frac{54(\rho^{-2}-1)}{UL}(1+\rho^{-1})\operatorname{diag}(1,-1).
\]
The difference is trace-free and nonzero, with common known center. For sufficiently small \(\epsilon\) the selected positive covariance/support reserves hold. In the standard selected-target isotropic intrinsic aggregate model the unique determinant-one SPD normalizing stretch in each world gives a different true shear (and own inverse-pulled intrinsic color profiles). The asserted endpoint constraints are on the actual post-shear sky profiles, not those separately transformed intrinsic profiles.

## 5. Why no contradiction with all-order flat recovery

For each prescribed finite \(M\) we obtain a genuinely smooth admissible equal-law pair satisfying exact actual endpoint jet agreement through \(M\) and different selected covariance/shear. Uniform \(q\), any fixed touching bracket such as \([1,3]\), \(\rho=1/3\), is a concrete included setting. The source pairs and the strictly positive permitted amplitude may depend on \(M\); no uniform nonzero target gap or finite-dose rate in \(M\) is claimed.

The independently verified exact all-order-flat endpoint result instead imposes simultaneous actual jet agreement at both endpoints **to every order** for any compared pair; its signed-cut lemma separates the touching effective summed clear bands. These finite Hermite constructions do not solve infinitely many adjoint-output conditions at once. Indeed their nonzero target pairing rules out a pair also satisfying the all-order-flat hypothesis in that common model. Thus no fixed finite amount of actual endpoint jet information, even with jointly smooth source profiles and strict derivative-norm reserves, forces the all-order qualitative identification achieved by flat contact. This is a finite-versus-infinite endpoint-information distinction at exactly touching supports, not a new threshold for strict overlap/disjoint spectra, a claim about arbitrary supplied endpoint profiles, statistical efficiency, unknown phase/throughput, or an instrument.
