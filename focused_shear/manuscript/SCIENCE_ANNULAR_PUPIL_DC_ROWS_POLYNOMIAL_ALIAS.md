# Fixed annular pupil: DC observability and an exact continuum-alias operator

**Reviewed scope:** Fixed known uniform annular pupil: V2 sufficient from exact DC rows; polynomial local annihilator gives actual compact same-law distinct-shear pairs outside V4 with local strict positive site where obstruction is nonzero and qη bounded below. V4\V2 unclassified in this donor, no unknown pupil, hardware or noisy rate.

**Analytic donor only.** Retain unit-incident iid untagged wavelength, known positive continuous spectral density and scalar efficiency, known continuous registered shift, exact raw open 2D means of one actual fixed translated square, and independently variable uniformly compact normalized profiles with local strict positivity and support slack. No instrument, external data, numerical run, noisy continuation, or assertion of a full annular classifier. Use angular spatial frequency. For the optical derivation write \(\lambda=\kappa^{-1}\) (inverse outer cutoff, not a new unknown spectral label), \(r=|k|\), \(z=r^2\), \(y=r\lambda\); logarithms use a fixed unit/reference. Spectral densities are understood in \(\lambda\) after this one-to-one change of variable. The pure pupil is a uniformly illuminated radial annulus with fixed inner-to-outer radius ratio \(0<\rho<1\), same ratio at all admitted colors.

## 1. DC rows and a sufficient calibration guard

Scale outer pupil radius to 1. Set \(l=(1-\rho)/2\), \(u=(1+\rho)/2\). Its normalized real OTF is
\[
H_\rho(y)=\frac{A_{11}(2y)+A_{\rho\rho}(2y)-2A_{1\rho}(2y)}
                 {\pi(1-\rho^2)},
\]
where \(A_{ab}(s)\) is overlap area of two disks of radii a,b at separation s. It equals the smaller disk area below \(|a-b|\), and zero above \(a+b\). In \(0\le y<\min(\rho,l)\) the cross disk overlap is exactly \(\pi\rho^2\), so the clear-circle formula \(H_c(y)=(2/\pi)[\arccos y-y\sqrt{1-y^2}]\) gives
\[
H_\rho(y)=1-C_\rho y+D_\rho y^3+O(y^5),\qquad
C_\rho=\frac4{\pi(1-\rho)},\quad
D_\rho=\frac2{3\pi\rho(1-\rho)}.
\]
Indeed the numerator in units of \(\pi\) on this interval is \(H_c(y)+\rho^2H_c(y/\rho)-2\rho^2\). These constants are for inverse **outer** cutoff even when the pupil is obstructed.

Let \(d\mu=\eta\,d\nu\) and \(X=Z+d(\lambda)\) be the compact spatial law before blur but after the known shift. Angular Fourier convention \(e^{-ik\cdot x}\) gives exactly the two weighted mean and two weighted raw second-tensor rows against \(V_2=\mathrm{span}\{1,\lambda\}\). In the real direction \(k=re\), the \(r^2\) coefficient is \(-\int E[(e\cdot X)^2]d\mu/2\), and after subtracting the known \(D_\rho\int\lambda^3d\mu\), the \(r^3\) coefficient is \((C_\rho/2)\int\lambda E[(e\cdot X)^2]d\mu\). The imaginary \(r\) and \(r^2\) coefficients are respectively \(-\int E[e\cdot X]d\mu\) and \(+C_\rho\int\lambda E[e\cdot X]d\mu\). These are one-sided at DC and use no spatial moments of the PSF. Exact open-square equality yields equality of the entire compact-frequency square mean, and the square factor is nonzero near DC with value its physical area. No finite poses or noisy continuation premise is implied.

Consequently \(a=\tau/\eta\) and both coordinates of \(a d\) in \(V_2\) suffice to recover true target covariance, for nonnegative normalized target weight \(\tau\) w.r.t. \(\nu\), by the same weighted de-shift and centroid outer-product subtraction as in clear Airy. More generally any known radial OTF expansion \(1-Cy+B_2y^2+Dy^3+o(y^3)\) with \(C\ne0\) gives these same rows after subtraction of the known pure optical terms (including \(B_2\int\lambda^2d\mu\) from the real quadratic); no pupil moment beyond this local expansion is needed for the rows. For a smooth compact radial apodization the normalized optical autocorrelation is smooth and even on a signed line, so there is no nonzero linear cusp and this route gives only the unweighted shifted rows against 1, after removing the known optical quadratic. Higher jets may mix additional unknown source moments. Smoothness and positivity of a pupil alone neither give the clear-Airy span test nor guarantee a finite differential annihilator.

## 2. Construct a polynomial-in-\(r^2\) annihilator for the annulus

In a strict disk-overlap segment \(|a-b|<s<a+b\), moving the disk boundary gives \(A'_{ab}(s)\) equal to minus the length of its common chord,
\[
 A'_{ab}(s)=-s^{-1}\sqrt{[(a+b)^2-s^2][s^2-(a-b)^2]}.
\]
For example each arc-boundary derivative can be integrated by projecting its normal onto the displacement axis, leaving the chord. The equal-radius case gives \(-\sqrt{4a^2-s^2}\). Thus for fixed \(r>0\), on each smooth \(\lambda\) interval between edges, \(\partial_\lambda H_\rho(r\lambda)\) is a linear combination, with \(\lambda\)-independent coefficients on that interval, of the active branches analytically represented by
\[
g_o=(1-z\lambda^2)^{1/2},\quad
g_i=(1-z\lambda^2/\rho^2)^{1/2},\quad
g_c=\lambda^{-1}[(1-z\lambda^2/l^2)(1-z\lambda^2/u^2)]^{1/2}.
\]
In the cross interval \(l<y<u\), the last branch may differ from the real chord expression by a nonzero constant phase and a factor depending on r only. This is harmless to a real linear differential operator in \(\lambda\); its log derivative is rational in \((\lambda,z)\). Inactive overlaps contribute constants to \(H_\rho\) and zero to its derivative.

Construct \(D_z\phi=\det_\mathrm{Wr}(g_o,g_i,g_c,\phi)/(z g_o g_i g_c)\), a four-column Wronskian using derivative orders 0 through 3 and acting on \(\phi\). Each coefficient is rational: the first three columns can be divided by their g, and derivatives divided by g are rational by their logarithmic derivative recursions. Before the displayed z division, the two circle columns coincide at z=0, so clearing denominators formed from \(\lambda\) and the four edge factors gives numerators divisible by z. The division is removable, without needing to divide at a physical edge. Choose a common polynomial denominator multiplier \(K(\lambda,z)\) nonzero on \(\lambda>0,z=0\). Then \(K D_z\) is polynomial in z with smooth \(\lambda\) coefficients and still annihilates all three branches wherever active. No inverse Wronskian over the real optical domain is used. Take on \(H_\rho\) the fourth-order operator
\[
 L_z=\left[\prod_{e\in\{1,\rho,l,u\}}(z\lambda^2-e^2)^5\right]\, K(\lambda,z)\,D_z\partial_\lambda .
\]
This exact finite operator annihilates \(H_\rho(r\lambda)\) distributionally on \(\lambda>0\): before the displayed edge multiplier the residual vanishes off the finitely many edges; locally it is a distribution of order at most four because \(H_\rho\) is bounded and four derivatives at most occur. A point-supported distribution of that order is a combination of delta derivatives of orders ≤4, each killed by the fifth-order zero at its edge. If some edge locations coincide the multiplier still suffices. At r=0 the transfer is the constant 1. A change back to κ preserves polynomial dependence on \(r^2\), with cutoff-dependent coefficient functions.

The DC operator is nondegenerate. Subtract \(g_o\) from the \(g_i\) column before dividing by z. At z=0 the new three columns are nonzero constant multiples of \(1,\lambda^2,\lambda^{-1}\); in particular \((g_i-g_o)/z\to(1-\rho^{-2})\lambda^2/2\). Their Wronskian is nonzero at every positive \(\lambda\) (the Wronskian of the displayed monomials is \(6/\lambda^2\)). Consequently
\[
 \ker L_0=V_4=\mathrm{span}\{1,\lambda,\lambda^3,\log(\lambda/\lambda_0)\}
\]
on a connected positive interval, for any fixed \(\lambda_0>0\). This follows by first solving the order-three Wronskian equation for the derivative and then integrating once. All the polynomial multipliers in \(L_0\) are nonzero for \(\lambda>0\). The cutoff-domain constant and \(\rho\) are fixed; no bound uniform as \(\rho\to0\) or \(\rho\to1\). At exactly \(\rho=0\) the separate clear-Airy annihilator and its smaller DC kernel apply.

## 3. A genuine exact optical alias, but not an annular if-and-only-if

Write \(L_z^* b=\sum_{m=0}^M z^m A_m b\) for a real smooth spectral test b compact in a strict interior interval. The distributional identity gives \(\int H_\rho(r\lambda)L_z^*b\,d\lambda=0\) for every r. Inserting \(z^m\) optically is equivalent to applying \((-\Delta)^m\) to a fixed underlying real spatial derivative bump. For a known prewindow density q in \(\lambda\), build the signed true conditional perturbation
\[
 \delta f_\lambda(x)=
 \frac{1}{q(\lambda)\eta(\lambda)}
 \sum_{m=0}^M (A_m b)(\lambda)(-\Delta)^m T\chi(x-x_0+d(\lambda)).
\]
Here χ is smooth compact centered even and unit mass. Physical shift \(d\) cancels the bump shift before optical mixing, giving one common Fourier phase. Flux remains exactly unchanged per color; the adjoint integral makes the physical intensity equal at all positions for the two worlds. On the compact support of b all coefficients and \(1/(q\eta)\) are bounded. A local strictly positive baseline disk containing these finite translated derivatives lets one add a sufficiently small nonzero multiple without violating nonnegativity or compact support. No global color-profile overlap is required. Full raw actual-square HIT and true MISS are then equal on every pose; independent identically distributed reference or an identical conditional reference kernel does not distinguish the worlds.

Only \(A_0=L_0^*\) contributes moments of degree ≤2 for T of order 1 or 2. Nonvanishing of a local \(\int h A_0 b\) follows whenever continuous \(h\notin\ker L_0\): the distribution \(L_0 h\) is nonzero, can be tested in a small interior neighborhood, and a distributional solution of this smooth regular ODE is in its usual four-dimensional kernel. A direct justification is to write the scalar equation as a first-order distributional system, multiply by the inverse smooth fundamental matrix and observe that a vector distribution with zero derivative is constant. Therefore:
- If \(a\notin V_4\), take \(T=\partial_E^2-\partial_N^2\) and b with \(\int a A_0 b\ne0\). This changes the selected true covariance in a nonzero trace-free diagonal direction, at fixed conditional centroids and all true fluxes. The higher spatial derivatives cannot alter its second moment.
- If \(a\in V_4\) but some coordinate of \(ad\notin V_4\), take \(T=\partial_v\). The selected aggregate centroid update is zero since \(\int a A_0 b=0\), while the selected covariance update is proportional to \(vm^\top+mv^\top\) with \(m=\int (ad)A_0 b\ne0\). Choose \(v\perp m\) for nonzero trace-free difference between two SPD worlds, or \(v=(m_E,-m_N)\) for a diagonal aligned comparison with free trace. The higher terms contribute no degree-two moments.
In either case use strict prior slack and each actual world's determinant-one inverse pullback of every conditional law to realize different shear under *that target* aggregate isotropic intrinsic tensor. Throughput weighting is prewindow, not in-window accepted photons; none relies on fitting a measured detector.

**Concrete proof boundary, not just a possibly loose construction.** Any ordinary local differential annihilator with coefficients polynomial in z, rational/smooth in \(\lambda\) and regular at z=0, must annihilate the analytic outer branch by itself: the collar \(u<y<1\) has only that branch, and for fixed \(\lambda\) the branch identity continues in r down to small r. Its even analytic part is the constant, so \(L_z1=0\) there, and the first odd coefficient gives \(L_0\lambda=0\). Near y=0 the residual inner-minus-constant branch is also individually annihilated after removing the outer branch; subtracting \(\rho^{-1}\) times the outer odd germ from the inner odd germ leaves nonzero leading \(r^3\lambda^3\). Thus \(L_0\lambda^3=0\). In \(\max(l,\rho)<y<u\) the cross branch is individually isolated after removing the outer; analytically continue this branch through complex r avoiding its edges. Its derivative near y=0 is a nonzero constant times \(1/y+O(y)\), so the primitive is \(c\log y+c_0+O(y^2)\), \(c\ne0\), on a fixed local branch. Subtract the \(\lambda\)-constant pieces \(c\log r+c_0\) using the exact \(L_z1=0\) germ and take r→0. This gives \(L_0\log\lambda=0\) too. Remove any common whole power of z from an operator before discussing its DC kernel. Thus the four-dimensional kernel above is minimal for this *particular polynomial local-annihilator strategy*. The annular sufficient \(V_2\) and the upper exclusion to \(V_4\) leave a real intermediate logical region: this proof does not classify \(a\) or \(ad\) in \(V_4\setminus V_2\), does not rule out other exact recovery or null mechanisms, and is not an optics/noise transfer to obscured real telescopes.
