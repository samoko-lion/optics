# Clear-touching hard annulus: one actual TV-flat endpoint suffices to identify cubic moments

**Archival status:** independent mathematical and physical scope PASS. Restricted pairwise source-class theorem; unrestricted contact ambiguity remains established, no finite-count guarantee. The joint classifier requires the stated common admissible class and local interior perturbations.

**New conditional author analytical candidate, independent review required.** This strengthens the formerly audited sufficient condition requiring both actual endpoints to be all-order TV-smooth and flat. It uses the already held recovery of the physical summed-clear field and a direct square-root analytic gluing at its contact. No unrestricted touching identification, finite-count modulus, hardware or numerical optics claim.

## 1. Model and exact one-sided hypothesis

Fix known normalized hard annulus \(D_1-D_\rho,\ 0<\rho<1\), reciprocal outer cutoff \(s\in[L,U]\subset(0,\infty)\), known positive continuous normalized \(q\), unit efficiency, zero chromatic displacement. Independent measurable unit conditional sky probabilities have a common compact spatial support. Observe actual registered square HIT and true complement MISS exactly on a nonempty open 2D pose patch. Suppose the effective clear supports touch:
\[
 \rho U=L,\qquad t_*:=1/U=\rho/L>0 .
\]
For any two compared admitted source worlds let \(\Delta u_s=u_s^+-u_s^-\) denote the actual signed difference of their conditional spatial probability measures. Assume their actual laws agree. The sufficient extra condition is **one** endpoint's difference is TV-flat in this precise decay sense:
\[
 \forall m\in\{0,1,\ldots\},\quad
 \|\Delta u_s\|_{\rm TV,total}\le K_m(s-L)^m
\]
for a.e. \(s\) in a one-sided neighborhood of \(L\), or the corresponding bound \(K_m(U-s)^m\) at \(U\). Neighborhoods and constants may depend on \(m\). Total variation here is the signed measure's total variation mass. No differentiability of \(q\) or of the conditional laws in color is required for this decay hypothesis. Exact agreement on one endpoint interval implies it. This is pairwise actual sky-profile difference decay, not an assumption on an auxiliary Green function, source-intrinsic endpoint template, or merely individual smoothness. We show the raw \(s^3\)-weighted first and second moment differences both vanish. The normalized positive cubic target therefore has equal selected covariance; physical shear interpretation still requires its separately stipulated intrinsic aggregate isotropy.

## 2. Actual summed-clear equality and complex outer branch

Equality of true square laws on the nonempty open patch gives global square-integrated equality by real analyticity (compact optical Fourier bandwidth); de-aperture off the known square zeros then by continuity. The already independently audited physical summed-clear boundary reconstruction applies at every spectral width, not just strictly separated cases: the two central signed total annular germs give the unweighted source difference \(G_0\) identically zero, and the clear-sum primitive from their known saturated cross term; average its two analytic boundary lips to recover the actual two-term summed-clear field on each real signed ray. Hence the physical summed-clear optical difference is zero for every real frequency.

Fix any real unit direction \(e\) and signed frequency variable \(t\). Put \(\phi_s(t)=\int e^{-it e\cdot x}\Delta u_s(dx)\), entire and uniformly bounded on compact complex disks by common compact support. For real \(t\), \(|\phi_s(t)|\le\|\Delta u_s\|_{\rm TV,total}\le2\). Let
\[
 O_{\rm phys}(t)=\int q H_c(|t|s)\phi_s(t)ds,\quad
 I_{\rm phys}(t)=\rho^2\int q H_c(|t|s/\rho)\phi_s(t)ds .
\]
Their sum is zero for all real \(t\), and \(G_0(t)=\int q\phi_s(t)ds=0\) entire. They are mathematical components of the known single physical annulus, **not** separately observed channels.

The clear central analytic primitive \(h(z)=1-(4/\pi)\int_0^z\sqrt{1-w^2}\,dw\) is holomorphic on the plane slit along \((-\infty,-1]\cup[1,\infty)\), with \(h(-z)=2-h(z)\). The physical actual \(H_c(y)\) is the arithmetic average of the upper/lower lips of \(h\) for every \(y\ge0\); both are zero at \(y=1\), above it their derivatives and primitive values are opposite imaginary. Define
\[
 O_\pm(t)=\int_L^U q(s) h(ts)\phi_s(t)ds
\]
on the upper/lower right quadrants, respectively, by the appropriate continued boundary branch of \(h\). Local compact-complex bounds give holomorphic integrals and continuous boundary values for positive real \(t\) including threshold edges by dominated convergence. For the chosen direction, actual source factors are the **same signed** \(\phi_s(t)\) in both lips, not conjugates.

## 3. Square-root gluing through the touching clear cutoff

Take a sufficiently small complex disk about \(t_*>0\), so the two open halves are inside the right quadrants. For real \(t<t_*\) sufficiently near it, **all outer clear branches are active** (\(ts<1\) for \(s\le U\)); thus \(O_+(t)=O_-(t)=O_{\rm phys}(t)\).

For real \(t>t_*\), **all inner physical branches are extinct**, since \(s\ge L=\rho U\) gives \(ts/\rho>1\). The physical summed-clear null implies \(O_{\rm phys}(t)=0\), hence \(O_+(t)+O_-(t)=0\) by the true arithmetic lip identity. It is the actual inner inactivity, not analytic continuation of its values, that gives this difference relation.

Choose the two branches of \(\sqrt{t_*-t}\) positive on the real interval left of \(t_*\); on the right their upper and lower boundary values are opposite (\(-i\sqrt{t-t_*}\), \(+i\sqrt{t-t_*}\)). Define
\[
 Z_\pm(t)=O_\pm(t)/\sqrt{t_*-t}
\]
on their respective open halves. On the left real interval both numerator values and denominator values agree. On the right they are both opposite, so the ratios agree on that interval as well. Therefore \(Z_\pm\) glue across both punctured real intervals to a holomorphic function \(Z\) on the punctured disk about \(t_*\), by continuous boundary matching and Morera's theorem on split triangles. The original numerator is bounded throughout this local disk, including approach to the branchpoint, by the compact spectral interval, bounded continued \(h\) on bounded complex subsets up to either lip, and uniform compact-source bounds. Hence
\[
 |Z(t)|\le C|t-t_*|^{-1/2}.
\]
Every negative Laurent coefficient at \(t_*\) is zero by Cauchy's integral estimate (\(a_{-n}\) bounded by \(C r^{n-1/2}\to0\) for \(n\ge1\)). Thus the singularity is removable and \(Z\) is holomorphic on the whole disk. In this gluing no regularity in the color coordinate was needed.

## 4. Either actual flat endpoint forces the analytic outer branch to vanish

If the actual TV difference is flat at \(L\), use real \(t=t_*-\delta\), \(\delta>0\) small. Only the narrow inner active strip \(L\le s<\rho/t\) contributes to \(I_{\rm phys}\), its length \(O(\delta)\). The physical clear transfer near cutoff is \(O((1-y)^{3/2})\) as \(y\uparrow1\), by the square-root vanishing derivative integrated from its zero at cutoff. Uniformly on this strip \(H_c(ts/\rho)=O(\delta^{3/2})\). The actual flat TV hypothesis bounds \(\phi_s(t)=O_m(\delta^m)\) there. With bounded \(q\),
\[
 O_+(t)=O_{\rm phys}(t)=-I_{\rm phys}(t)=O_m(\delta^{m+5/2})
\]
for every \(m\). Dividing by \(\sqrt{\delta}\) gives \(Z(t)=O_m(\delta^{m+2})\) for every \(m\), implying complete Taylor flatness of the holomorphic \(Z\) at \(t_*\).

If instead the difference is flat at \(U\), use real \(t=t_*+\delta\). Here \(O_{\rm phys}=0\). The upper continued branch differs from the actual physical one only on the clipped outer strip \(1/t<s\le U\), of length \(O(\delta)\), with primitive difference \(O(\delta^{3/2})\) uniformly: integrate the purely imaginary square-root derivative from its common zero at cutoff. Hence
\[
 O_+(t)=\int_{1/t}^U q(s)h(ts+i0)\phi_s(t)ds=O_m(\delta^{m+5/2})
\]
for every \(m\), and again \(Z=O_m(\delta^{m+2})\) after division by its right lip. Either one-sided estimate implies the holomorphic \(Z\) is identically zero near \(t_*\). By analytic identity continuation the outer positive central analytic difference germ \(O_+\) is consequently zero (it vanishes on an actual complex open quadrant neighborhood and is holomorphic on the connected quadrant to the DC disk).

Since \(G_0=0\), the outer negative signed central germ also vanishes by \(h(-ts)=2-h(ts)\) in the DC disk. Subtraction from the two zero signed **summed-clear** central germs gives zero inner signed germs, dividing by the known positive coefficient \(\rho^2\). This is exact separation of the two analytic central rows even at touching, without any open common physical separation collar.

Finally the held clear-row expansion
\[
 J_i-\rho^{-1}J_o=c_3(\rho^{-3}-\rho^{-1})t^3G_3(t)
      +c_5(\rho^{-5}-\rho^{-1})t^5G_5(t)+O(t^7),
 \quad c_3=2/(3\pi),\ c_5=1/(10\pi),
\]
with \(J_o,J_i\) the respective half-differences of the two signed clear germs (inner divided by \(\rho^2\)), now has zero left side. Here \(G_j=\int q s^j\phi_s\). Conditional unit mass gives \(G_5(0)=0\) in the difference. Divide by the nonzero cubic prefactor and remove the known zero quadratic mass correction; the first/second jets of \(G_3\) vanish. Coordinate rays and their diagonal recover the full raw \(s^3\) first/second tensors; known normalization and one centralization give the true selected covariance.

## 5. Precise finite-order limitation

The same argument with a single finite endpoint TV exponent \(m\) gives only \(Z(t)=O(|t-t_*|^{m+2})\) on the corresponding real side, so Taylor coefficients through degree \(m+1\) vanish. This is not infinite-order identification: the earlier audited finite endpoint jet Green aliases have nonzero cubic moment despite agreeing through any fixed finite number of actual endpoint jets at both ends. Merely C∞ conditional profiles with possibly differing endpoint jets do not make the flat hypothesis true. No uniform gap or rate in \(m\), source-intrinsic endpoint interpretation, or broad clear-touching recovery without the one-sided actual difference flatness is asserted.
