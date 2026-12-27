**New recovery-stage document, independently statically audited; not an original historical byte stream.** One actual affine tag, exact polynomial conditional source injection through D7 uniform s, D9 uniform κ; fixed spectra, threshold analytic continuation, no matching noise rate or optimal cap.

# One affine tag: exact degree seven for uniform reciprocal cutoff, degree nine for uniform cutoff

Analytic donor pending independent audit. This improves the previously certified degree-five result for two particular fixed known spectra. It uses exact full continuum fields from one affine tag, not finitely many poses, a rate or a minimum spectral degree of aliasing. There is no additional physical negative-wavelength or complex-angle observation.

## Statement

Let \(J=[l,u]\subset(0,\infty)\) parameterize reciprocal cutoff \(s=1/\kappa\). Use the fixed ideal centered clear Airy law, calibrated \(d(s)=(s^2,s^4)\), the fixed native translated square, and one nonconstant physical affine Bernoulli response \(h(s)=a+bs\), \(b\ne 0\), scaled into [0,1]. Ordinary and tagged HIT means give rows 1,s per true incident; the actual records are two exclusive HIT labels and true MISS. The preoptical post-shear conditional source is polynomial in s with uniformly compact spatial measure coefficients (as follows for polynomial intrinsic conditionals under a constant common shear). Assume the exact means are known on an open 2D pose patch.

* If q is **uniform in s** on J, every conditional source is uniquely determined through polynomial degree \(D\le7\).
* If q is **uniform in cutoff κ**, hence \(q(s)=C/s^2\) on J, every conditional source is uniquely determined through polynomial degree \(D\le9\).

Unit known gain (or a fixed nonzero scalar efficiency) is stipulated; a nonconstant throughput that changes q should not be included without verifying the identities below. The conclusion is linear injectivity on signed differences of compact conditional coefficient measures. In particular it identifies actual shear when the fixed aggregate intrinsic covariance is positive and isotropic. Exact continuum fields do not identify a shear decomposition without that extra shape premise.

## 1. From the actual square to physical cutoff identities

For two models with identical exact means, let \(F_s\) be the signed conditional difference and write \(\widehat F_s(te)=\sum_{j=0}^D s^j\widehat F_j(te)\) for unit real direction e and signed frequency t. Every coefficient is entire in directional t. Optical bandwidth is compact, so equality of raw square-convolved mean on the open real pose patch implies equality of those fields globally. Divide the known square Fourier factor off its sinc zero lines and use continuity to conclude exact equality of the unwindowed two Fourier rows. The strict physical Airy cutoff and the two spectral rows then give the appropriate lower-support integral identities for directional signed frequencies. Define
\[
\mathcal H(z)=1-\frac{2}{\pi}\left(\arcsin z+z\sqrt{1-z^2}\right)
\]
with the principal analytic germ, \(\mathcal H(0)=1\). It is analytic for |z|<1 and continuous from below to z=1; physical Airy uses \(\mathcal H(|t|s)\) when |t|s<1 and zero otherwise. The six previous exact rows at real \(r\in(1/u,1/l)\) are:
\[
1,\ s\quad\text{on }[l,u];\qquad H_r,\ sH_r,\quad H_r(s)=\mathcal H(rs)\mathbf1_{\{s<c\}};\qquad
C_r,\ sC_r,\quad C_r(s)=\frac2\pi[rs\sqrt{r^2s^2-1}-\operatorname{arcosh}(rs)]\mathbf1_{\{s>c\}},
\]
where \(c=1/r\). These exact rows follow as before from the unblurred sum of signed t germs and the upper/lower positive Airy boundary values; all integrals include \(q(s)e^{-ir e\cdot d(s)}\widehat F_s(re)\). The last two are continuation identities, not observations in additional categories.

## 2. Uniform s: a negative-threshold continuation adds two rows

Suppose first \(q(s)=C\) on J. For \(t\in(-1/l,-1/u)\) and \(a=0,1\), the actual *negative-frequency* physical lower integral is zero:
\[
U_a^-(t)=\int_l^{-1/t} C s^a\mathcal H(-ts)e^{-it e\cdot d(s)}\widehat F_s(te)\,ds=0.
\]
Change variables \(z=-ts\). With t now a complex variable this gives
\[
U_a^-(t)=-t^{-1}\int_{-tl}^1 C(-z/t)^a\,\mathcal H(z)
    e^{-it e\cdot d(-z/t)}
    \sum_j(-z/t)^j\widehat F_j(te)\,dz .
\]
For \(0<|t|<1/l\), define the integral by splitting at z=0: the segment from \(-tl\) to 0 is inside the open unit disc, and the fixed real segment [0,1] is inside the same Airy branch up to its continuous zero endpoint. There is no pole at z=0 because q is constant, d is polynomial, and the spectral source polynomial only has nonnegative powers of s. The moving first segment is holomorphic in t by parameterizing \(z=-tl\,v\); the fixed second segment is holomorphic by compact dominated integration locally away from t=0. Thus this is a **single-valued holomorphic** function on the connected punctured disc, despite possible growth near t=0. Physical vanishing on the negative interval gives \(U_a^-=0\) throughout by identity.

At fixed positive \(r\in(1/u,1/l)\), reapply the real change of variables. The orientation is reversed, so two new exact rows are equivalent to
\[
\int_{-c}^{l} s^a \widetilde H_r(s)e^{-ir e\cdot d(s)}\widehat F_s(re)\,ds=0,\qquad
\widetilde H_r(s)=\mathcal H(-rs),\quad a=0,1 .
\]
At these \(s\) one has \(-rs\in[-rl,1]\subset(-1,1]\), and \(\widetilde H_r>0\) except at \(-c\). The integral uses the *polynomial extension* in s of the signed difference, not any physically observed negative cutoff or any required positivity of the profile outside J. This continuation is available because q and phase in the written formula extend as given globally and is not implied by arbitrary positive q. The derivative at the new cutoff gives \(\widetilde H_r(s)=\widetilde K_r(s+c)^{3/2}(1+O(s+c))\) with \(\widetilde K_r>0\).

## 3. Eight-row rank at generic real directions, uniform s

At fixed r let the rows on the extended interval \([-c,u]\) be, in order:
1. \(\widetilde H_r,s\widetilde H_r\) supported on \([-c,l]\);
2. \(H_r,sH_r\) supported on \([l,c]\);
3. \(1,s\) supported on \([l,u]\), and \(C_r,sC_r\) supported on \([c,u]\).

Take their moments against columns \(1,s,\ldots,s^7\), with the common phase \(e^{-ir e_\theta\cdot d(s)}\), \(e_\theta=(\cos\theta,\sin\theta)\), and absorb the common uniform-density factor. This determinant is entire in the angular parameter since all integrals are on a bounded real interval. To show it is not identically zero, put \(\theta=iT\), \(\Lambda=r\sinh T\) and \(\Phi(s)=s^4-i s^2\). Then the test phase is \(e^{\Lambda\Phi(s)}e^{-ir e^{-T}s^2}\); the second factor tends uniformly to one and never creates a hidden amplitude blowup. This is only a mathematical certificate for real-angle rank.

By the ordered Andréief determinant expansion the integrand is the determinant of the eight row evaluations times the ordinary eight-node Vandermonde and the product of these phases. Exactly two nodes must lie in the extension \([-c,l]\): fewer give row rank loss, and more give column rank loss because all six physical rows vanish there. At least two physical nodes must be below \(c\) to supply the H rows. The unique highest-real-exponent allocation is then:
* two extension nodes at \(-c+\) (unique maximum of \(s^4\) on the extension since \(c>l>0\));
* two physical lower nodes at \(c-\);
* four upper nodes at \(u-\).

Allocations with more than two physical lower nodes are exponentially smaller by at least \(e^{-\Lambda(u^4-c^4)}\) relative to \(e^{\Lambda[4c^4+4u^4]}\) in modulus. More/fewer extension nodes gave exact zero. A positive fixed exponential saving (not necessarily the same gap) holds off small fixed neighborhoods of the listed maxima on the surviving allocation. All row amplitudes and phases' non-exponential factors are bounded on the compact real interval, even though the row supports switch at l and c.

For the optimal allocation the row evaluation determinant factors by zero blocks:
* the extension pair determinant is \(\widetilde H_r(s_1)\widetilde H_r(s_2)(s_2-s_1)\);
* the physical lower pair contributes \(H_r(s_3)H_r(s_4)(s_4-s_3)\);
* the upper four-node determinant has rows \(1,s,C_r,sC_r\).

Near u its quotient by that group's Vandermonde tends to \(W(u)/(0!1!2!3!)>0\), by the continuous Newton divided differences. Here \(W=3(C_r'')^2-2C_r'C_r'''\) is positive because the relevant derivative is \(C_r'''=-(4/\pi)r^3/(r^2s^2-1)^{3/2}<0\); \(C_r'=(4/\pi)r\sqrt{r^2s^2-1}>0\). The cross Vandermonde factors tend to \((2c)^4(u+c)^8(u-c)^8>0\).

Scale distances of the extension nodes from \(-c\), lower nodes from c, and upper nodes from u by Λ. Both Airy pair blocks contribute \(\Lambda^{-7}\), two measures, squared pair Vandermonde and a 3/2 edge power in each node. The upper block contributes \(\Lambda^{-16}\), four measures and squared Vandermonde of degree 12. The phase derivative parameter at \(-c+\) is \(-\Phi'(-c)=\Phi'(c)\), since \(d(s)\) and \(\Phi(s)\) are even. The other parameters are \(\Phi'(c)\) and \(\Phi'(u)\), with strictly positive real parts. Domination uses the strict positive real slopes on the local neighborhoods in the appropriate inward coordinate, the fixed finite divided difference bound, and the Airy edges. The determinant after multiplication by \(\Lambda^{30} e^{-\Lambda(4\Phi(c)+4\Phi(u))}\) therefore tends to a nonzero constant: a positive real geometric factor times two copies of the two-node Laplace integral at \(\Phi'(c)\) and the four-node one at \(\Phi'(u)\). With ordered positive radial distances these integrals have integrands \((x_1x_2)^{3/2}(x_1-x_2)^2\) and the squared four-node Vandermonde, respectively, times the decaying exponential of the total distance. They equal positive constants times \(A^{-7}\) and \(B^{-16}\) for real \(A,B>0\) by scaling, hence also for \(\Re A,\Re B>0\) by holomorphic identity. This proves nonzero determinant at some complex angles and thus nontriviality as an entire function of angle.

For each real r in the annulus the determinant is therefore nonzero at generic real angles. At such angles the exact eight relations force all \(\widehat F_j(re)=0\), padding zeros for D<7. Continuity covers every real angle. The open real annulus and the compact supports (so each coefficient transform on each line is entire) give all coefficients zero globally. This proves signed linear injectivity, with no positivity hypothesis on F outside the admissible band.

## 4. Uniform cutoff: the interior pole forces the two smallest spectral powers to vanish

Now use \(q(s)=C s^{-2}\) on J, with known \(C>0\). For real \(t\in(1/u,1/l)\), use the **positive** actual lower-support equality. With z=ts its analytic expression is
\[
t U_a^+(t)=\int_{tl}^1 \mathcal H(z)\, C (z/t)^{a-2}
       e^{-it e\cdot d(z/t)}\sum_j (z/t)^j\widehat F_j(te)\,dz=0,\qquad a=0,1 .
\]
Let the integrand be \(D_a(t)/z^2+R_a(t)/z+V_a(z,t)\) near z=0, with \(D_1=0\). The coefficients D,R are single-valued holomorphic on the punctured t-disc \(0<|t|<1/l\); the remainder is holomorphic at z=0 and for |z|<1, continuous up to z=1 along the fixed segment, and holomorphic in t away from 0. Since \(\mathcal H(z)=1-(4/\pi)z+O(z^3)\) and \(e^{-it e\cdot d(z/t)}=1+O(z^2)\) for each t≠0,
\[
R_1(t)=Ct\,\widehat F_0(te),\qquad
R_0(t)=Ct\,\widehat F_1(te)-C(4/\pi)t^2\widehat F_0(te).
\]

Integrate the explicit Laurent parts on the starting positive real branch:
\[
tU_a^+(t)=D_a(t)[(tl)^{-1}-1]-R_a(t)\log(tl)+\int_{tl}^1 V_a(z,t)\,dz .
\]
The final integral extends single-valued holomorphically on the punctured disc by splitting at z=0 as before. The only multi-valued term is the displayed log. Since the germ equals zero by actual real positive data, its continuation once around t=0 remains zero. The single-valued terms return to themselves, so the difference is \(-2\pi i R_a(t)=0\). This is a contour identity of the analytical comparison, not a measurement outside the physical band. Thus \(R_1=R_0=0\), forcing \(\widehat F_0(te)=\widehat F_1(te)=0\) along each real direction, hence as entire Fourier coefficients.

The signed source difference is therefore divisible by \(s^2\): \(F_s=s^2\widetilde F_s\) with \(\widetilde F_s\) a degree \(D-2\) polynomial of compact signed spatial coefficients. The optical laws with \(q=C/s^2\) now reduce identically to constant spectral weighting on \(\widetilde F_s\). The uniform-s result above is linear and therefore applies even though \(\widetilde F_s\) is not assumed to be a difference of probabilities. For \(D\le9\), \(D-2\le7\) and all the remaining coefficients vanish (the cases D<2 are immediate from the residues).

This shows the former six-row bound was only a bound on those particular local rows, not a limit on all exact threshold information available from one affine tag. Higher degrees outside these ranges, stability of the continuation/monodromy, and optimal noisy label efficiency are not determined. The previously explicit degree-26/28 aliases remain unchanged. No external data, experiment or optics calculation was used.
