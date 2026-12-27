**New recovery-stage exact author proof, independent static mathematical and physical PASS.** Known uniform annular pupil, touching ρU=L, unit η and zero d, known continuous positive density through both endpoints; broad actual prior admits bounded compact perturbations in the same positive disk through full closed band, no forced endpoint extinction. Actual same-law positive cubic target alias uses endpoint Green fluxes without spectral atoms. No tapered gain or endpoint-vanishing prior, no noisy rate or real device.

# Touching annular clear supports can admit an exact \(s^3\) alias

Status: new analytic candidate for independent audit. This is a full-law ambiguity construction at a touching boundary, not a failure-of-proof argument, a noisy continuation result, or a general overlapping-spectrum classification.

## 1. Setting and the held differential operator

Fix positive \(L<U\) and obstruction ratio \(0<\rho<1\) with \(\rho U=L\). All colors \(s\in[L,U]\) are admitted, with a known continuous density \(q(s)>0\) and \(\int q=1\); unit throughput and known zero chromatic displacement suffice here. Independently variable measurable conditional spatial probability densities have a common compact support prior and admit a fixed smooth even spatial baseline strictly positive on a smaller fixed disk, with strict positive target covariance/support reserve. The target is \(\tau(s)=s^3/\int q(v)v^3dv\). Raw outcomes are HIT of one translated registered square or true pooled MISS, with independent true incidences. No conditional-capture normalization. An exact equal pre-aperture field implies identical full raw laws for every pose. This is the same optical model as the held broad/narrow annular proofs. Unlike those local compact-in-color perturbations, this proof uses bounded smooth coefficients extending all the way to the two admitted color endpoints; it uses no spectral atoms or unbounded conditional profiles.

At angular spatial frequency radius \(r\ge0\) set \(z=r^2\), \(l=(1-\rho)/2\), \(u=(1+\rho)/2\). The true annulus OTF is
\[
H_\rho(rs)=\{H(rs)+\rho^2H(rs/\rho)-2C(rs)\}/(1-\rho^2)
\]
with normalized clear \(H\) and cross overlap \(C\). Use the held analytic derivative branches
\[
g_o(s,z)=\sqrt{1-zs^2},\quad
g_i(s,z)=\sqrt{1-zs^2/\rho^2},\quad
g_c(s,z)=s^{-1}\sqrt{(1-zs^2/l^2)(1-zs^2/u^2)} .
\]
Whenever the corresponding physical overlap term is active, its \(s\)-derivative is a factor depending on \(r\) only times the indicated branch. Inactive pieces of overlap are constant. In particular, the outer contribution has derivative \(-4r g_o/\pi\), and the \(\rho^2\)-weighted inner contribution has derivative \(-4\rho r g_i/\pi\). For real physical use on clear active branches the square roots are positive. The continued cross branch can differ by a common phase but its logarithmic derivatives are rational in \((s,z)\) on the active interval.

By the held proof (optics_annular_pupil_continuum_DC_rows_and_polynomial_annihilator_exact_alias_20261223.md), a fourth-order real differential operator
\[
\mathcal L_z=\sum_{j=1}^{4}c_j(s,z)D_s^j
\]
has coefficients polynomial in \(z\) and smooth in \(s>0\), annihilates the actual piecewise \(H_\rho(rs)\) distributionally for each \(r\), has \(c_4(s,0)\ne0\) for \(s>0\), and
\[
\ker\mathcal L_0=\operatorname{span}(1,s,s^3,\log s).
\]
Its edge multipliers and removable common \(z\)-power have already been treated there. No inverse at a physical edge is required. The freedom exploited here is a nonzero **endpoint** Green boundary flux that is identical from the two ends at their touching effective clear cutoff.

## 2. Rational endpoint row functions

For \(a=i,o\), define an order-two differential operator on a scalar function \(\psi\) by
\[
M_{a,c}\psi=\frac{\det\left(
\begin{array}{ccc}
g_a&g_c&\psi\\
D_sg_a&D_sg_c&D_s\psi\\
D_s^2g_a&D_s^2g_c&D_s^2\psi
\end{array}\right)}{g_a g_c}.
\]
Its coefficients are rational in \((s,z)\), real as rational functions, since the first two columns after division use only branch logarithmic derivatives and their derivatives. It annihilates \(g_a,g_c\) on regions with nonzero branches (no need to divide by their Wronskian). At fixed \(s>0\) these coefficients are regular at \(z=0\), and
\[
M_{a,c}\big|_{z=0}=M_0=-s^{-1}D_s^2-2s^{-2}D_s,
\qquad M_0(s^2)=-6/s .
\]

Define rational functions \(A,B\) of \(z\) at the two fixed spectral endpoints:
\[
zA(z)=\left.\frac{M_{i,c}g_o}{g_o}\right|_{s=U},\qquad
zB(z)=\left.\frac{M_{o,c}g_i}{g_i}\right|_{s=L}.
\]
The divisions by \(z\) are removable at DC, because \(g_o=g_i=1\) there. More explicitly, put \(\Delta=\rho^{-2}-1>0\). Then \(g_o-g_i=(\Delta/2)zs^2+O(z^2)\). Since each operator kills its own clear branch,
\[
 A(0)=-3\Delta/U,\qquad B(0)=3\Delta/L .
\]
In particular neither vanishes.

The desired boundary functionals on a test \(f(s)\), evaluated at fixed \(z\), are
\[
\mathsf B_U(f)= B(z)\left.(M_{i,c} D_s f)\right|_U,\qquad
\mathsf B_L(f)=\frac{A(z)}{\rho}\left.(M_{o,c} D_s f)\right|_L .
\]
They involve derivatives through order three and no zeroth derivative. For all positive \(r\) away from the finitely many values at which an endpoint is an overlap edge or these fixed rational formulae have a pole, evaluate on the actual physical \(f(s)=H_\rho(rs)\) in neighborhoods of the endpoints. At \(U\) inner and cross derivatives are annihilated, and at \(L\) outer and cross derivatives are annihilated. Constants also vanish. The surviving outputs are respectively
\[
-\frac{4r}{\pi(1-\rho^2)}\,zA(z)B(z)g_o(U,z)\mathbf 1_{rU<1},\qquad
-\frac{4r}{\pi(1-\rho^2)}\,zA(z)B(z)g_i(L,z)\mathbf 1_{rL/\rho<1}.
\]
They are equal **because \(U=L/\rho\)**: both activity conditions and the two active branch roots coincide. When inactive they both vanish. Thus the endpoint functionals give equal actual values regardless of which of the other overlap pieces is active. This is a physical edge identity, not treating an inactive physical continuation as measured.

At DC the same functionals need not agree on \(s^3\). Since \(M_0D_s(s^3)=-18/s\),
\[
\mathsf B_U(s^3)\big|_0=-\frac{54\Delta}{UL},\qquad
\mathsf B_L(s^3)\big|_0=\frac{54\Delta}{\rho UL}.
\]
Their difference is nonzero. By contrast each vanishes on 1 and \(s\) at DC.

## 3. Realize these functionals by a polynomial spectral adjoint

For smooth \(f,b\) at an endpoint the usual Green concomitant for \(\mathcal L_z\) is
\[
\mathsf C_z(f,b)=\sum_{j=1}^4\sum_{k=0}^{j-1}(-1)^kD_s^k(c_j b)\,D_s^{j-1-k} f .
\]
With \(\mathcal L_z^* b=\sum_{j=1}^4(-D_s)^j(c_jb)\), it obeys
\(\int b\mathcal L_z f-\int f\mathcal L_z^*b
=[\mathsf C_z(f,b)]_L^U\).
At each fixed endpoint, the four coefficients of \(D_s^3 f,D_s^2 f,D_s f,f\) are triangular linear functions of \(b,D_sb,D_s^2 b,D_s^3b\), with nonzero diagonal \(c_4,-c_4,c_4,-c_4\) whenever \(c_4\ne0\). Thus the endpoint requirements \(\mathsf C_z(f,b)|_U=\mathsf B_U(f)\), \(\mathsf C_z(f,b)|_L=\mathsf B_L(f)\), as functionals on **all** smooth \(f\), prescribe rational endpoint jets of \(b\). They are regular at \(z=0\) because every prescribed row is regular there and \(c_4(L,0),c_4(U,0)\ne0\).

Choose a common real polynomial \(D(z)\) clearing the denominators of these eight rational jet functions. Reduced rational representations admit \(D(0)\ne0\). Normalize \(D(0)=1\). Prescribe the eight endpoint jets after multiplication by \(D(z)\). For each polynomial coefficient in \(z\) use ordinary two-endpoint Hermite interpolation of orders 0 through 3, producing \(b(s,z)\) polynomial in \(z\) and polynomial in \(s\) of degree at most seven. No optimization or root search is involved. Put
\[
F(s,z)=\mathcal L_z^*b(s,z)=\sum_{m=0}^{M}z^m f_m(s).
\]
The real finite coefficient functions \(f_m\) are smooth and bounded on the closed interval \([L,U]\). No distributional spectral endpoint atoms are included in \(F\).

For real \(r\) excluding the finite exceptional set above and any zeros of the denominators used to solve jets, the Green identity applies between these endpoints with \(f=H_\rho(rs)\) and \(z=r^2\). Moving overlap edges in the strict interior cause no additional terms: \(\mathcal L_zH_\rho(rs)=0\) distributionally there by the held edge-multiplied identity; one can use a test function agreeing with \(b\) on the closed interval and cutting off just outside its endpoints, where \(H_\rho\) is smooth, and apply the ordinary Green identity in those exterior neighborhoods. Consequently
\[
\int_L^U H_\rho(rs)F(s,r^2)ds
=-D(r^2)\{\mathsf B_U(H_\rho)-\mathsf B_L(H_\rho)\}=0.
\]
For the finitely many exceptional \(r\), including zero, continuity of the integral (fixed compact interval, continuous physical OTF, polynomial \(F\)) proves the same identity; no analytic pole is imposed on the actual law. At DC use the ordinary Green identity on smooth \(s^3\) and \(\mathcal L_0 s^3=0\):
\[
\int_L^U s^3 f_0(s)\,ds
=-\{\mathsf B_U(s^3)\big|_0-\mathsf B_L(s^3)\big|_0\}
=\frac{54\Delta}{UL}(1+\rho^{-1})\ne0.
\]
Similarly \(\int f_0=\int s f_0=0\). This adjoint differs from compactly supported test bump constructions precisely through its nontrivial but optically cancelling boundary flux.

## 4. Genuine bounded source perturbation and shear gap

Choose a fixed real centered smooth compact even unit-mass spatial bump \(\chi\), supported in a disk strictly inside the uniform positive baseline reserve. Let \(T=\partial_1^2-\partial_2^2\). For each admitted color define the actual signed conditional density perturbation
\[
\delta \mu_s(x)=\frac1{q(s)}\sum_{m=0}^M f_m(s)(-\Delta_x)^m T\chi(x).
\]
Here \(-\Delta_x\) is the spatial Laplacian operator, not the previously defined scalar \(\Delta\). It is bounded uniformly on the admitted interval because \(q\) is bounded below, the coefficient functions are bounded, and the finitely many spatial derivatives are compactly supported. Conditional mass and centroid are exactly unchanged. Two conditional densities equal to the baseline plus/minus a sufficiently small fixed multiple of this perturbation are therefore smooth nonnegative spatial densities with the same flux and uniform support. There is no singular spectrum. In the measured mixture the color integrals cancel \(q(s)\), and the Fourier perturbation has the common factor \(\widehat{T\chi}(k)\) times the proved radical integral. Thus the two worlds have identical optical fields at all \(k\), hence identical actual square HIT and MISS probabilities at every registered pose.

Only \(m=0\) contributes spatial moments of degree two, and the spin derivative has raw second tensor \(2\operatorname{diag}(1,-1)\) by integration by parts. With the target normalization in §1 the covariance differs by a nonzero trace-free amount (and centroids remain the known origin). The above exact value of \(\int s^3 f_0\) proves it is not zero. Use target positive covariance reserve and sufficiently small amplitude. Each positive target covariance \(\Sigma\) can be realized as determinant-one SPD shear of a target-isotropic intrinsic aggregate by applying its inverse stretch to all actual color profiles; strict support/isotropy-size reserves allow this for both worlds. Thus where this physical target shear is the estimand the different covariances yield different shear, not merely different source color laws.

A fixed example matching the broad spectrum convention is \([L,U]=[1,3]\), \(\rho=1/3\), \(q=1/2\), \(\eta=1\), \(d=0\), \(\tau=s^3/10\). Coincident *internal* edge ratios such as \(l=\rho\) do not affect the held edge-multiplied annihilation or the endpoint formula, which excluded actual edge frequencies then used continuity. The proof equally works at \([1,4]\), \(\rho=1/4\), with the corresponding normalized target. The actual restricted prior must admit a uniformly positive spatial baseline throughout the full spectral band and perturbations up to its endpoints; it need not impose any discontinuity at endpoints (the conditionals themselves are on a closed admitted interval). If a separate prior requires the perturbation to vanish to high order at the spectral endpoints, this particular mechanism loses its Green flux and does not prove the alias there.

Thus \(\rho U<L\) recovery and \(\rho U=L\) actual alias are distinct exact cases in this broad independent-profile model, subject to audit. No claim for an arbitrary overlapping pair of scaled clear supports, for nonpositive spectrum endpoint density, for logarithmic-row recovery, or for finite incident budget/noisy calibration.
