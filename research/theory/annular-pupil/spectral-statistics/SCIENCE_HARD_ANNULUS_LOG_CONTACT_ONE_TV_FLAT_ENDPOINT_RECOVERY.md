# Cross-touching annular log row: conditional one-endpoint flat recovery and finite gluing jets

**Archival status:** independent mathematical and physical scope PASS. Restricted pairwise source-class theorem; unrestricted contact ambiguity remains established, no finite-count guarantee. The joint classifier requires the stated common admissible class and local interior perturbations.

**Separate author analytic candidate, independent review required.** This is an actual profile-**difference** regularity condition at exact cross-support contact. It is not identification for the unrestricted equality case or for merely smooth conditional sources. No numerical work.

## 1. Fixed actual model and conditional hypothesis

Use the known normalized uniformly illuminated concentric hard annulus \(D_1-D_\rho\), fixed \(0<\rho<1\), reciprocal outer cutoff \(s\in[L,U]\subset(0,\infty)\), \(q>0\) continuous on the closed band and normalized, unit efficiency and zero known chromatic displacement, independent measurable unit conditional spatial probabilities in one compact disk. \(l=(1-\rho)/2,u=(1+\rho)/2\). The actual observation is ordinary registered square HIT and true complement MISS on a nonempty open two-dimensional pose patch. At exact cross contact
\[
 U/L=u/l,\qquad t_*:=l/L=u/U>0 .
\]
Consider any two admitted source worlds with identical actual observation fields. The following is a sufficient additional source restriction for pairwise identification of their log-weighted first/second moments: at **either one** endpoint, say \(L\) or \(U\), their actual conditional probability differences are flat in total variation,
\[
 \forall m=0,1,2,\ldots,\quad
 \|u_s^+-u_s^-\|_{\rm TV,total}\le K_m |s-L|^m\quad
 \text{for a.e. }s\text{ in some one-sided neighborhood of }L
\tag{1}
\]
(or the same using \(U-s\)). The neighborhood may depend on \(m\); constants finite. Here total-variation norm of a signed measure is its total variation mass, not the half convention for two unit probabilities (factor two immaterial). This is a condition on **differences of actual spatial laws**, not just zero jets of an optical auxiliary or equality of a finite list of spectral moments. It is enough, for example, if profiles agree on a nonempty one-sided endpoint interval. Merely individual smoothness or a fixed finite \(C^m\) envelope does not impose (1). An admissible class whose every pair satisfies such an endpoint condition has the corresponding uniform *exact* identification; no quantitative modulus is asserted.

## 2. Isolate the actual cross field and glue its continued difference

By exact full optical deconvolution off the square-factor zeros and real analyticity, the two actual intensity Fourier fields agree. The audited hidden summed-clear boundary reconstruction, valid at every spectral width, then gives equality of their actual summed-clear fields and hence their actual cross fields. This does not require a common partial cross collar. Also \(G_0^+(t)-G_0^-(t)=0\) entire on each real signed frequency direction. These are the earlier physical consequences of the actual two central signed annular germs and boundary averaging of the clear sum, not additional observed channels.

Fix a real unit direction \(v\). Let \(\Delta\Phi_s(t)=\int e^{-it v\cdot x}(u_s^+-u_s^-)(dx)\). It is entire and locally uniformly bounded in \(s\); for real \(t\), \(|\Delta\Phi_s(t)|\le\|u_s^+-u_s^-\|_{\rm TV,total}\le2\). The actual cross field difference is
\[
 \Delta Y_C(t)=\int q(s) C(|t|s)\Delta\Phi_s(t)ds=0 .
\tag{2}
\]
Here the physical \(C\) is saturated below \(l\), partial between \(l,u\) and zero above \(u\). Its analytic partial primitive has derivative
\[
 C'(y)=-\frac4{\pi y}\sqrt{u^2-y^2}\sqrt{y^2-l^2}
 \quad(l<y<u).
\]
Denote the continuations \(C_\uparrow,C_\downarrow\) in the open right upper/lower quadrants of complex \(y\), respectively, fixed by the same physical primitive in the partial interval. These are well-defined holomorphic primitives: choose each root by its positive partial real value, then no root or pole lies in either open quadrant and the domain is simply connected. For example in the upper quadrant \(y^2\) has positive imaginary part, so the two principal roots extend from the proper sides. The primitive constants agree with the physical partial branch. Their boundary values are continuous on positive real \(y\), including both threshold edges, and
\[
 \frac{C_\uparrow(y+i0)+C_\downarrow(y-i0)}2=C(y)\quad(y>0).
\tag{3}
\]
In the partial interval both are real and physical. Below \(l\), the two derivatives are opposite purely imaginary and the primitive values start from \(\rho^2\) at \(l\), so their average is the saturated value. Above \(u\), the derivatives likewise have opposite imaginary boundary values starting from the common physical zero at \(u\). They therefore average to zero. This is arithmetic averaging of the optical branches with a common possibly complex source factor, not taking a real part of the measured cross integral.

Set
\[
 Z_\uparrow(t)=\int q(s)C_\uparrow(ts)\Delta\Phi_s(t)ds
   \quad(\Re t>0,\Im t>0)
\]
and analogously \(Z_\downarrow\) in the lower quadrant. Holomorphic integration holds by the compact \(s\)-interval and uniform analytic bounds on each compact interior set. On compact positive real boundary intervals away from \(t=0\), the primitive boundary values are bounded and depend continuously on the real threshold variable (including edges); dominated convergence gives continuous \(Z\) boundary values. Equations (2)–(3) imply \(Z_\uparrow(t)+Z_\downarrow(t)=0\) there. Therefore glue \(Z_\uparrow\) above and \(-Z_\downarrow\) below across the entire positive real line. The glued function \(W(t)\) is holomorphic on the right half-plane by the elementary boundary Morera argument (continuous matching values cancel the real boundary integrals of split triangles). In particular \(W\) is holomorphic near \(t_*\), regardless of whether there was a common partial cross collar.

## 3. Boundary clipping gives finite vanishing jets, but flat endpoints give infinite-order vanishing

At \(t_*\), every \(t_* s\in[l,u]\). Just below \(t_*\), all cross upper edges are unpassed (\(t U<u\)); the only colors for which \(C_\uparrow(ts)\) is not the actual physical \(C(ts)\) are \(L\le s< l/t\), a strip of length \(l/t-L=O(t_*-t)\). Just above \(t_*\), only \(u/t<s\le U\) clip at the upper edge, length \(U-u/t=O(t-t_*)\). For each clipped color, the analytic primitive differs from the physical constant by the integral of a square-root vanishing derivative from its respective edge. Hence for \(t\) sufficiently close to \(t_*\),
\[
 |C_\uparrow(ts)-C(ts)|\le K|t-t_*|^{3/2}
\]
uniformly over the respective clipped strip (all fixed \(l,u,L,U\) positive). Since (2) vanishes, the actual value \(W(t)=Z_\uparrow(t)\) on the real axis equals the integral of this kernel difference over just that strip. Bounded \(q\) and conditional unit laws give
\[
 |W(t)|\le K' |t-t_*|^{5/2}.
\tag{4}
\]
Therefore, for **every** equal-law pair in the actual broad model at contact, the glued partial-branch difference must have zero Taylor coefficients through order two at \(t_*\). More generally if the actual profile difference has the single bound \(\|\Delta u_s\|_{\rm TV,total}\le K_m(s-L)^m\) at the low endpoint for integer \(m\ge0\), the low-side values satisfy \(W(t)=O(|t-t_*|^{m+5/2})\), so Taylor jets through order \(m+2\) vanish; the high-endpoint analogous bound uses the opposite real side. A finite such vanishing order does not force an analytic function to be zero. No claim is made that a nonzero allowed-order analytic function is necessarily attainable by a physical positive source pair.

Under (1) at either one endpoint, on its corresponding real side the same estimate holds for **every** \(m\). A holomorphic function flat to every order on one real side of an interior point is identically zero near it and hence throughout the connected right half-plane by identity uniqueness. Thus \(Z_\uparrow\) vanishes throughout its original quadrant. No assumption about the opposite endpoint is needed for this step. In particular known exact agreement on a one-sided endpoint interval makes the clipped integral identically zero on a small real interval and proves the same conclusion.

## 4. Recover the actual log moment of the difference, with known mass correction

Near zero in the upper quadrant, the continued branch (not the physical saturated cross field) has the fixed expansion
\[
 C_\uparrow(y)=c_{\log}\log y+c_0+c_2 y^2+O(y^4),
\quad c_{\log}=-4iul/\pi\ne0,\quad
 c_2=-\tfrac{c_{\log}}4(u^{-2}+l^{-2}).
\]
This follows by the same actual analytic chord primitive used in the single cross-collar proof; choose a fixed reference unit \(s_{\rm ref}>0\) in the logarithm. There is one common branch \(\log(ts)=\log(t s_{\rm ref})+\log(s/s_{\rm ref})\) for positive real \(s\). Since \(\Delta G_0(t)=\int q\Delta\Phi_s(t)ds=0\) entire, the singular term \([c_{\log}\log(t s_{\rm ref})+c_0]\Delta G_0(t)\) disappears exactly. Uniform spectral compactness gives, on the small quadrant,
\[
 0=Z_\uparrow(t)=c_{\log}\Delta G_{\log}(t)
       +c_2 t^2\Delta G_2(t)+O(t^4),
\qquad \Delta G_{\log}=\int q\log(s/s_{\rm ref})\Delta\Phi_s(t)ds.
\]
Both \(\Delta G_{\log}\) and \(\Delta G_2\) are entire, and the remainder after explicit log removal extends holomorphically at zero. Conditional unit flux in the two worlds gives the known exact mass correction \(\Delta G_2(0)=0\). Thus the derivatives through degree two of \(\Delta G_{\log}\) vanish, including first/second directional log moments by the Fourier signs. Polarizing on coordinate/diagonal rays proves equality of the full log-weighted raw first and second tensors. A nonnegative log-affine target of known positive mass has equal first and second normalized moments and hence equal selected covariance.

## 5. Delimitation

This is a conditional exact identification at cross contact under all-order TV-flat **actual source differences** at one endpoint, not a theorem that every smooth or analytic individual spectral profile must satisfy that condition. Fixed finite endpoint TV orders yield only the stated finite jets of the continued field at \(t_*\); no real physical counterpair or general finite-\(m\) alias is asserted by this branch calculation. The unrestricted contact regime (merely measurable conditional compact laws with positive baseline) remains unresolved. The separate literal Mellin cofactor's support obstruction at contact says only that its original smoothing recipe loses spectral slack, not that such arbitrary positive aliases cannot exist. No finite-count stability, Gevrey modulus, different pupil, or experimental use claim.
