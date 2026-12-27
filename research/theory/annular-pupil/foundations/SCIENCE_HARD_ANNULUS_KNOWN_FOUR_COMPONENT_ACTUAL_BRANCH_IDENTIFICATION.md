# Known component spectra: exact recoverable-branch rank test and one four-component overlap example

**Archival status:** independent mathematical and physical-scope PASS for stated observation law and source prior only. No empirical or universal recovery claim.

**New fixed-model analytical candidate, independent mathematical and physical review required.** Gives a general sufficient row-rank principle for known finite mixtures of compact spatial components, and one explicit four-component positive polynomial basis in a hard-annular geometry with both clear and cross support overlap. The row information comes from exact analytic continuation of the one actual optical field, including a clear lip difference. It is not a set of independently acquired channels, not noisy analytic continuation, and does not classify all larger component counts or unknown spectral bases. No numerical optics, rates or instrument claim.

## 1. Sufficient recoverable-row rank principle

Fix a known calibrated optical model and a compact spectral interval with known incident density \(q\). Suppose actual normalized conditional sky probabilities have known nonnegative spectral fractions \(w_i(s)\) summing to one, \(i=0,\ldots,B-1\):
\[
 \mu_s=\sum_i w_i(s)\mu_i ,
\]
where the unknown component spatial unit probabilities \(\mu_i\) have common compact support, and the fractions and \(q\) are the actual fixed known spectral functions, not a learned factorization. On a fixed unit spatial direction \(e\), \(\Phi_i(t)=\int e^{-it e\cdot x}\mu_i(dx)\) are entire by compact support, and the actual untagged source factor at color \(s\) is \(\phi_s(t)=\sum_i w_i(s)\Phi_i(t)\).

Suppose from the exact single physical field on an open registered 2D pose patch we can recover finitely many linear functional values
\[
 Y_j(t)=\int q(s) K_j(t,s)\phi_s(t)ds=\sum_i M_{ji}(t)\Phi_i(t),
 \qquad M_{ji}(t)=\int q(s)K_j(t,s)w_i(s)ds,
\tag{1}
\]
on some common nonempty real ray interval, with completely **known** coefficient functions \(K_j,M_{ji}\), and the row recovery follows as an exact mathematical consequence of the observed field (e.g. actual signed germs, analytic continuation and physical boundary lips). If the coefficient matrix \(M(t)\) has full column rank \(B\) on an open real subinterval for every ray direction used, then equality of the actual observed fields implies equality of all \(\Phi_i(t)\) on that interval by ordinary linear algebra. Entire source factors and identity uniqueness then imply equality for all real \(t\) along these directions. If the directions include every real unit ray, Fourier uniqueness identifies each full spatial component measure. In the radial known pupil cases here \(M\) is independent of direction, so the same verified rank works for all rays. Continuous rank on a punctured one-sided neighborhood suffices; a nonzero limiting normalized row determinant can certify rank strictly inside, not a noisy margin at its limit.

With known complete components, every real integrable \(a(s)\in L^1(qds)\) has determined incident weighted raw first/second tensors:
\[
 M_j(a)=\sum_i\left(\int q a w_i\,ds\right) M_j(\mu_i),\qquad j=1,2 .
\]
They exist by common compact support. For physical nonnegative target weights of known nonzero mass divide by that mass and center once; component centroids need not match. Physical shear interpretation requires the separately stipulated selected intrinsic aggregate isotropy, as before.

This is a **sufficient exact injectivity test** rather than a necessary general criterion. In particular failure of instantaneous column rank with a particular finite list of rows does not prove a physical alias: analyticity may tie different frequencies, known kernels may yield more rows by other branch continuations, and special source constraints may matter. A four-row list has rank at most four and so cannot by itself give full instantaneous column rank for \(B>4\); that is only a limitation of this row list/test, not a universal component-count upper bound. The following application uses a fixed known positive four-component basis, not a general high-rank classification.

## 2. Fixed four-component hard-annular overlap model

Choose known normalized uniformly illuminated real annulus \(D_1-D_\rho\), \(\rho=2/5\), reciprocal outer cutoff \(s\in[1,3]\), normalized known true incident density \(q=1/2\), unit efficiency and zero chromatic phase. Its OTF
\[
 H_\rho(rs)=\{H_c(rs)+\rho^2H_c(rs/\rho)-2C(rs)\}/(1-\rho^2)
\]
uses the actual clipped clear disk \(H_c\) and actual cross overlap \(C(y)=A_{1,\rho}(2y)/\pi\), saturated at \(\rho^2\) for \(y\le l=(1-\rho)/2=3/10\), partial between \(l,u=(1+\rho)/2=7/10\), zero above \(u\). Both clear and cross supports strictly overlap: \(\rho U=6/5>L=1\) and \(U/L=3>u/l=7/3\). Thus both cubic and log target rows are unavailable in the independently accepted broad independent-color source model. This geometry remains unchanged here.

Observe the ordinary actual registered square HIT and true MISS exact field on a nonempty open 2D pose patch. Impose the physically interpretable calibrated four-component conditional color-mixture model
\[
 w_1=s/12,\quad w_2=s^2/36,\quad w_3=s^3/108,\quad
 w_0=1-w_1-w_2-w_3,\qquad \mu_s=\sum_{i=0}^3 w_i(s)\mu_i.
\tag{2}
\]
All \(w_i\) are known strictly positive polynomials on \([1,3]\), their sum is one and they span the degree-\(\le3\) polynomial space \(P_3\). In particular each \(w_1,w_2,w_3\le1/4\) and \(w_0\ge1/4\). The four unknown compact unit nonnegative spatial component profiles are otherwise arbitrary. This is a fixed known color-gradient emission mixture; no unknown basis, band assignment, extra spectral label, or per-component radiality assumption.

**Claim.** For (2) all four component spatial probability measures are exactly identified by the complete ordinary actual optical field, using an invertible four-row system on an explicit type of real-frequency interval just beyond inner clear extinction onset. Thus every integrable target first/second moment and normalized positive selected covariance is identified in this source-restricted model. No finite-jet or stable inverse claim.

## 3. Four row values recoverable from the one actual optical field

By compact-frequency real analyticity, actual square HIT equality on a nonempty open spatial patch implies equality everywhere; divide the known square Fourier factor off its zero lines and use continuity to obtain the entire physical optical intensity Fourier field (real frequency). Fix a signed ray \(t e\), with the common factor \(\phi_s(t)\) from (2). Near zero the cross overlap is saturated and the two actual scaled annular signed analytic germs are
\[
 A_\pm(t)=\int q(s)[h(\pm ts)+\rho^2h(\pm ts/\rho)-2\rho^2]\phi_s(t)ds,
\]
where \(h(z)=1-(4/\pi)\int_0^z\sqrt{1-v^2}\,dv\) is the central analytic clear primitive. Its sign relation \(h(-z)=2-h(z)\) gives the entire row \(G_0(t)=\int q\phi_s(t)ds\) through the average of \(A_\pm\) divided by \(1-\rho^2\). Both germs are determined by the respective actual positive/negative real ray intervals in the **same signed** variable, not additional channels or conjugation of a nonradial source.

Adding \(2\rho^2G_0\) to \(A_+\) determines the all-active clear-sum analytic germ
\[
 {\cal U}(t)=\int q(s)[h(ts)+\rho^2h(ts/\rho)]\phi_s(t)ds .
\]
Its continuation to the right upper and lower quarter-planes is uniquely defined by the actual analytic clear primitive integrated against the common entire component/source factor. The uniform compact spectral/spatial support gives holomorphic integrals and bounded continuous boundary limits on compact real positive t ranges, including individual cutoff thresholds. This is the already audited hidden clear-sum recovery ingredient; the arithmetic average of the two boundary lips \({\cal U}_+(t),{\cal U}_-(t)\) for real \(t>0\) is the actual physical summed-clear field
\[
 Y_g(t)=\int q(s)g_t(s)\phi_s(t)ds,\qquad
 g_t(s)=H_c(ts)+\rho^2 H_c(ts/\rho).
\]
This follows because the arithmetic mean of the two continued clear primitive values is the actual truncated \(H_c\); beyond a clear threshold their derivatives are opposite purely imaginary with common zero starting at cutoff. The source factor is the same in both terms, so it is not a real-part operation on an unknown complex characteristic function.

Subtract the known actual scaled annular Fourier field \(A_{\rm phys}=(1-\rho^2)\widehat I(te)\) to obtain the actual cross field \(Y_C=(Y_g-A_{\rm phys})/2\). Then the third known row is
\[
 Y_c(t)=\rho^2G_0(t)-Y_C(t)=\int q(s)c_t(s)\phi_s(t)ds,\qquad c_t(s)=\rho^2-C(ts).
\]
The fourth row is an exact analytic **lip difference**, recoverable because both continued values \({\cal U}_\pm\) were mathematically determined by the one central physical germ. With the upper and lower clear lips as above define
\[
 K(y)=
 \begin{cases}0,&0\le y\le1,\\
 (4/\pi)\int_1^y\sqrt{v^2-1}dv,&y>1 .
 \end{cases}
\]
For positive \(y>1\), the upper value of \(\sqrt{1-y^2}\) is \(-i\sqrt{y^2-1}\), and so \(h(y+i0)=+iK(y)\); the lower is opposite. Inside cutoff both lips equal the physical clear value. Thus the known analytic row
\[
 Y_k(t)=\frac{{\cal U}_+(t)-{\cal U}_-(t)}{2i}
       =\int q(s)[K(ts)+\rho^2 K(ts/\rho)]\phi_s(t)ds
\tag{3}
\]
is exactly determined. The \(K\) term outside cutoff is not a physically transmitted response of an inactive branch; it is the true analytic boundary difference of the already determined clear primitive. It is never substituted for the physically observed \(H_c\). The availability of (3) is an exact continuation statement, not another independently measured image or a stable finite-dose inversion.

Hence for any common real interval considered below, the four known row functions are \(G_0,Y_g,Y_c,Y_k\), with coefficient kernels \(1,g_t,c_t,K(ts)+\rho^2K(ts/\rho)\) in (1).

## 4. The fourth row near inner clear clipping and limiting determinant

Set \(t_1=\rho/U=2/15\). For \(t>t_1\) sufficiently close, still \(t<1/U=1/3\), all outer branches remain active so \(K(ts)=0\) everywhere, and the inner clipped lip row in (3) is nonzero exactly on the thin upper strip \(\rho/t<s\le U\). Its coefficient kernel \(k_t(s)=\rho^2 K(ts/\rho)\) is nonnegative and strictly positive in that strip. Define the known positive row mass \(m_k(t)=\int q k_t>0\). The normalized coefficient row satisfies
\[
 \frac{\int q(s) k_t(s)w_i(s)ds}{m_k(t)}\longrightarrow w_i(U)
 \quad(t\downarrow t_1)
\tag{4}
\]
by continuity of \(w_i\) and shrinking support, regardless of how small the mass becomes. This is normalization of known exact coefficient equations, not normalizing the actual detected photon count or introducing an independent measurement. The other true rows \(\int q w_i,\int q w_i g_t,\int q w_i c_t\) have ordinary continuous limits at \(t_1\) by bounded physical kernel continuity.

We show the limiting matrix with rows corresponding to the four functionals
\[
 P\mapsto \int qP,\qquad\int qP\,g_{t_1},\qquad
 \int qP\,c_{t_1},\qquad P(U)
\tag{5}
\]
is nonsingular on \(P_3\). The polynomial basis property of (2) then gives the desired four-component row rank.

First prove a strict part of a convexity relation between the two actual functions \(g_{t_1},c_{t_1}\). Put \(y=t_1 s\), spanning \([2/15,2/5]=[2/15,\rho]\). Both clear branches are active throughout except the inner ending exactly at \(s=U\). The clear derivative is \(-4\sqrt{1-y^2}/\pi\) on its active range, so \(g:=g_{t_1}\) is strictly decreasing with
\[
 -g'(s)=\frac{4t_1}{\pi}
    [\sqrt{1-y^2}+\rho\sqrt{1-(y/\rho)^2}]>0 .
\]
This denominator is strictly decreasing for the relevant positive \(y<\rho\) and remains positive at the endpoint. The cross correction \(c:=c_{t_1}\) is zero for \(y\le l\), then strictly increasing for \(l<y\le\rho<u\), since the actual chord derivative gives
\[
 c'(s)=\frac{4t_1}{\pi y}\sqrt{(u^2-y^2)(y^2-l^2)}\quad(l<y<\rho).
\]
The ratio \(c'/(-g')\) is zero below \(l\). On \(l<y<\rho\) its numerator apart from the common constant is \(N(y)=\sqrt{(u^2-y^2)(y^2-l^2)}/y\). Its square is \(u^2+l^2-y^2-u^2l^2/y^2\), whose derivative is strictly positive for \(y^2<ul\). Here \(\rho^2=4/25<ul=21/100\), so \(N\) is strictly increasing through the entire active cross strip. The denominator is positive decreasing, so \(c'/(-g')\) is nondecreasing everywhere and strictly increasing on that strip. Since \(g\) is strictly decreasing and differentiable with nonzero derivative throughout, \(c\) expressed as a function of the real variable \(g\), namely \(C_*(z)=c(g^{-1}(z))\), is convex and non-affine (strict convexity on the active part). Indeed \(dC_*/dz=c'/g'=-c'/(-g')\) is nondecreasing with \(z=g(s)\). These inequalities use the actual specified \(t_1,\rho\), not assumed branch shapes.

Suppose a nonzero \(P\in P_3\) is annihilated by all four functionals (5). From \(P(U)=0\) write \(P(s)=(U-s)Q(s)\), \(\deg Q\le2\). Let \(\nu\) be the normalized positive measure \(q(s)(U-s)ds\) on the interval. Then \(Q\) is orthogonal to \(1,g,c\) in \(\nu\). A nonzero \(Q\) orthogonal to \(1,g\) has two distinct interior simple sign changes: no sign change contradicts \(\int Q=0\); if only one changing root \(s_*\), the product \(Q(s)(g(s)-g(s_*))\) has fixed nonzero sign on positive measure since \(g\) strictly decreases, contradicting both orthogonality equations. A polynomial of degree at most two then has exactly two simple interior roots \(s_1<s_2\), and no other roots. Reverse its overall sign if needed so \(Q\) is positive outside the two roots and negative between.

Let \(a+bz\) be the affine chord of the convex function \(C_*(z)\) through the two distinct points \(z_i=g(s_i)\). Convexity implies \(C_*-(a+bz)\le0\) between those points and \(\ge0\) outside. Therefore
\[
 Q(s)[c(s)-a-b g(s)]\ge0\quad\text{on }[L,U].
\]
It is strictly positive on a set of positive \(\nu\)-measure: if zero a.e., since \(Q\ne0\) except its two roots and all functions are continuous, \(C_*\) would agree with that affine function everywhere, contradicting its strict non-affinity on the active strip. Its integral is strictly positive, inconsistent with \(\int Qc=\int Q=\int Qg=0\). Thus (5) has no nonzero kernel on \(P_3\).

By (4) and continuity of the other three coefficient rows, the limiting determinant in the known basis \(w_i\) is nonzero. Some nonempty real interval \((t_1,t_1+\varepsilon)\subset(2/15,1/3)\) has an invertible matrix of the four exact rows with the normalized last row. The observed values \(G_0,Y_g,Y_c,Y_k/m_k\) are all inferred from the one actual field. Applying the rank test of §1 identifies all four component probability measures: their analytic signed ray transforms are determined on this real interval, then by entire identity and spatial Fourier uniqueness. The argument is identical for every real ray direction. It establishes exact component recovery and all target first/second/covariance rows in this fixed restricted mixture even though both special spectral rows fail in the unrestricted broad source prior at the same optical geometry.

## 5. Boundaries of the rank method

Together with the accepted known two- and three-component fixed examples, this shows that exact broadband branch geometry can supply independent noncentral information for calibrated component mixtures. The proof for B=4 used the fixed overlap ratio \(\rho=2/5\) satisfying \(l<\rho\) and \(\rho^2<ul\), a positive full interval q, fractions spanning \(P_3\), and the actual inner lip onset before outer extinction. It does not assert these guards are necessary or that a larger general known basis is impossible. For larger B the four displayed rows cannot yield full column rank at each t; this is only a limitation of this particular list. One must analyze other available branch germs or cross-frequency entire constraints before making any further identifiability conclusion. No assumption that unknown component fractions are calibrated by the data itself.

Exact identification uses analytically determined lip values and may involve very small positive \(m_k(t)\) near onset. The proof makes no statement about their stable inference from finite noisy observations, near singular values, finite-dose allocation, physical independent channel realization, or practical performance.
