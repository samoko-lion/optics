# Known three-component color gradients: actual branch geometry gives a third independent optical row

**Archival status:** independent mathematical and physical-scope PASS for the specified observation law and prior only. No numerical execution or empirical device claim.

**New fixed-model analytical candidate, independent mathematical and physical review required.** Extends the accepted known two-component source model using three simple calibrated positive spectral fractions. The main new point is full exact identification even in one broad clear-overlap/cross-touching geometry, by the first physical cross-saturation departure. No separately observed channels, arbitrary rank classification, numerical optics, practical sampling or finite-dose bound.

## 1. Three calibrated positive fractions and two fixed optical geometries

Fix \(s\in[1,3]\), normalized known incident density \(q=1/2\), unit efficiency and zero chromatic shift. The known actual normalized hard-annular OTF is
\[
 H_\rho(rs)=\{H_c(rs)+\rho^2H_c(rs/\rho)-2C(rs)\}/(1-\rho^2),
\]
where \(H_c\) is the true clear transfer and \(C(y)\) the actual unequal disk overlap, saturated \(\rho^2\) for \(y\le l=(1-\rho)/2\), partial strictly decreasing in \(l<y<u=(1+\rho)/2\), zero \(y\ge u\). Observe the complete actual true ordinary registered square HIT and complement MISS field on a nonempty open 2D pose patch. It is one calibrated annular physical field, not independently measured clear and cross components.

The independently variable color morphology is restricted to a physically interpretable known three-component mixture
\[
 \mu_s=w_0(s)\mu_0+w_1(s)\mu_1+w_2(s)\mu_2,\quad
 w_1=s/8,\quad w_2=s^2/24,\quad w_0=1-s/8-s^2/24 .
\tag{1}
\]
All three fractions are known positive through the entire band, sum to one and span precisely the polynomials of degree \(\le2\). In particular \(w_0\ge1/4\), \(w_1\ge1/8\), \(w_2\ge1/24\). The unknown spatial emission components \(\mu_i\) are unit nonnegative probabilities on one fixed compact spatial disk. They are otherwise arbitrary, not required radial, centered alike or distinct. Physically this is three spatial components with calibrated analytic conditional spectral fractions, not an unknown factorization or an added spectral observation.

**Claims.** In each of the two explicit known geometries below the actual exact ordinary optical field identifies all three complete component spatial laws, and hence all integrable incident color-weighted raw first/second moment rows and normalized positive selected covariances. In geometry A, \(\rho=1/4\), strict clear separation, the third low-frequency moment row is the already available cubic. In geometry B, \(\rho=1/2\), clear overlap and cross contact, that broad-prior cubic row is unavailable, but a third independent component row is supplied by the first actual cross-saturation departure at a nonzero radius. This second proof is not a finite-DC-jet recovery. No classification of general higher rank/unknown fractions or an assertion that the broad cubic/log ambiguities disappear without this source restriction.

## 2. Common actual-field and signed-germ ingredients

The complete exact square field on an open patch determines the entire physical intensity Fourier field by compact-frequency real analyticity, then dividing the known square Fourier multiplier off its zero lines and continuing by continuity. This is exact information, not stable noisy deconvolution. On each real unit ray direction \(e\), write \(\Phi_i(t)=\int e^{-it e\cdot x}\mu_i(dx)\), entire in the signed variable \(t\) by common compact support. The actual conditional factor is \(\phi_s(t)=\sum_i w_i(s)\Phi_i(t)\). For a scalar spectral test \(a\) use \(G_a(t)=\int q(s)a(s)\phi_s(t)ds\), entire; in particular \(G_0\) below denotes \(a=1\) (unit spectral power zero).

Near zero the cross overlap is saturated and both clear branches are active. Let \(h\) be the analytic central clear primitive \(h(-z)=2-h(z)\) with odd coefficients \(c_1=-4/\pi,\ c_3=2/(3\pi),\ c_5=1/(10\pi)\). From the positive and negative actual real signed ray intervals one determines the corresponding two holomorphic signed germs of the **scaled physical annular field**
\[
 A_\pm(t)=\int q(s)\{h(\pm ts)+\rho^2h(\pm ts/\rho)-2\rho^2\}\phi_s(t)ds.
\tag{2}
\]
These use the same signed-variable entire source factor in both formulas, not a reality/conjugation assumption. Their average is \((1-\rho^2)G_0(t)\), so \(G_0\) is determined entire by analytic uniqueness. Adding \(2\rho^2G_0\) to the positive germ \(A_+\) gives the all-active analytic clear-sum germ
\[
 \mathcal U(t)=\int q(s)[h(ts)+\rho^2h(ts/\rho)]\phi_s(t)ds ,
\tag{3}
\]
holomorphic on \(|t|<\rho/U\), and known there by identity continuation. In that disk's real positive all-active region it is precisely the physical clear-sum field, no component separation assumption. More generally the accepted hidden-clear boundary averaging recovers the true physical clear sum at all real radii. Thus formulas (2)–(3) are consequences of the one actual optical field and known transfer, not extra observables.

## 3. Geometry A: strict clear separation supplies three independent central jets

Take \(\rho=1/4\), so \(\rho U=3/4<L=1\). Even though the broad log row is not identified for this band's cross overlap, the accepted hidden summed-clear recovery and strict clear collar \((\rho/L,1/U)\) separately determine the outer/inner positive and negative clear germs. Let \(J_o,J_i\) denote their half differences, with the inner divided by its known optical coefficient \(\rho^2\). In the common signed variable,
\[
 \frac{J_o}{c_1t}=G_s(t)+(c_3/c_1)t^2G_{s^3}(t)+O(t^4),\quad
 \frac{J_i-\rho^{-1}J_o}{c_3(\rho^{-3}-\rho^{-1})t^3}
   =G_{s^3}(t)+
       \frac{c_5(\rho^{-5}-\rho^{-1})}{c_3(\rho^{-3}-\rho^{-1})}
       t^2G_{s^5}(t)+O(t^4).
\tag{4}
\]
The removable powers and uniform holomorphic expansions follow from the clear primitive and compact spectral/source support. Conditional unit mass gives known \(G_{s^3}(0),G_{s^5}(0)\); subtract these pure-optical quadratic corrections to read the true first and second moment jets against \(1,s,s^3\). Signs are \(G_a'(0)=-i\) times the weighted directional first moment and \(G_a''(0)\) minus the weighted raw second moment, not spatial moments of the Airy PSF.

This gives a known \(3\times3\) moment mixing matrix, rows \(\int q w_i,\int qs w_i,\int q s^3w_i\). It is nonsingular. Since \(w_i\) span the degree-\(\le2\) polynomials, a vector in its kernel represents a polynomial \(P(s)\) of degree at most two with \(\int qP=\int qsP=\int qs^3P=0\). For this fixed q the first two constraints imply either \(P=0\) or \(P\) is proportional to \((s-2)^2-1/3\). In coordinate \(x=s-2\), uniform on \([-1,1]\), the latter polynomial has \(s^3\) moment
\[
 \tfrac12\int_{-1}^1 (2+x)^3(x^2-1/3)dx=6(1/5-1/9)=8/15\ne0
\]
(the odd terms and constant row vanish). Thus no nonzero kernel. So actual first/second jets already identify each component first/second tensor, with no need for a full spatial deconvolution to identify all target moments.

For the stronger full component law result, use the three analytic functionals \(G_0,\ J_o/(c_1t),\ (J_i-\rho^{-1}J_o)/(c_3(\rho^{-3}-\rho^{-1})t^3)\) directly as the three entries of a vector. Each is a known optical analytic linear row on the three common factors \(\Phi_i(t)\); its removable value at zero has exactly the nonsingular coefficient matrix just checked. Inverse holomorphic on a small disk identifies the germs of each component factor. Their entire spatial characteristic functions by compact support are then determined along the signed ray by identity uniqueness. Repeat across directions and use Fourier uniqueness to identify all \(\mu_i\) as measures. This exact full identification is a separate stronger statement from the low-jet row inversion.

## 4. Geometry B: first actual cross clipping supplies a third row despite clear overlap

Now take \(\rho=1/2\), so \(l=1/4,u=3/4\), \(\rho U=3/2>L=1\), and \(U/L=3=u/l\) (cross contact). The broad independent-profile cubic and log targets are both genuinely ambiguous here by separately accepted positive aliases. There is no strict clear or all-partial cross collar. Our third row for the restricted three-component source is instead obtained near the **first actual departure from cross saturation**
\[
 t_0=l/U=1/12,\qquad \rho/U=1/6>t_0 .
\]
For \(t>t_0\) sufficiently close, still \(t<1/6\), every outer and every inner clear branch is active, so the physical clear sum equals the known analytic (3). The known true scaled annular field \(A_{\rm phys}(t)=(1-\rho^2)\widehat I(te)\) can be subtracted from this actual clear sum to obtain the actual cross field \(Y_C(t)=(\mathcal U(t)-A_{\rm phys}(t))/2\). No common partial interval for the cross branch is claimed. We obtain the three true scalar functional values of the same unknown \(\Phi_i(t)\):
\[
\begin{aligned}
 G_0(t)&=\sum_i m_i\Phi_i(t),&
 m_i&=\int q\,w_i,\\
 \mathcal U(t)&=\sum_i n_i(t)\Phi_i(t),&
 n_i(t)&=\int q\,w_i\,g_t(s),\quad
      g_t(s)=H_c(ts)+\rho^2 H_c(ts/\rho),\\
 D(t)&=\rho^2G_0(t)-Y_C(t)=\sum_i d_i(t)\Phi_i(t),&
 d_i(t)&=\int q\,w_i[\rho^2-C(ts)] .
\end{aligned}
\tag{5}
\]
All integrals in these rows use the known q and fractions. The last row is not an abstract optical derivative: it is the actual field visible contrast from partial departure of the saturated cross overlap.

Write \(m_D(t)=\int q(s)[\rho^2-C(ts)]ds\). It is strictly positive for every \(t>t_0\) sufficiently close to \(t_0\): the clipped high-color strip \(l/t<s\le U\) has positive measure and \(C(ts)<\rho^2\) in it. The nonnegative correction is zero everywhere else. Thus conditional normalization of this known *row coefficient* is just exact algebra:
\[
 \tilde d_i(t):=d_i(t)/m_D(t)\quad\longrightarrow\quad w_i(U)
        \quad(t\downarrow t_0).
\tag{6}
\]
Indeed it is a normalized integral of the continuous known \(w_i\) on a support shrinking to \(U\), with nonnegative weights. This is not normalization of a source-dependent detected-count law and nothing suggests that the small \(m_D\) is free of shot noise.

We prove the limiting coefficient matrix with rows \(m_i,n_i(t_0),w_i(U)\) is nonsingular. It suffices, since the \(w_i\) span \(P_2\), to consider a degree-\(\le2\) polynomial \(P\) satisfying
\[
 P(U)=0,\quad \int qP=0,\quad \int qP\,g_{t_0}=0 .
\]
If \(P\ne0\), the first two constraints force \(P(s)=\alpha(U-s)(s-\bar s)\) for some \(\alpha\ne0\), with \(\bar s=\int qs(U-s)/\int q(U-s)\). To see this, divide by \(U-s\): the resulting polynomial has degree at most one, and a nonzero constant would violate \(\int qP=0\). With the positive normalized measure \(\nu(ds)=q(s)(U-s)ds/\int q(U-s)\), the last pairing equals
\[
 \int qP g_{t_0}
 =\alpha\Big(\int q(U-s)\Big)\operatorname{Cov}_\nu(s,g_{t_0}(s)) .
\]
At \(t_0\) both clear arguments remain strictly within their active intervals for all \(s\in[L,U]\), since \(l<\rho<1\). Their actual clear derivatives are negative there. Thus \(g_{t_0}\) is strictly decreasing in \(s\). The covariance against strictly increasing \(s\) in a nondegenerate positive interval law is strictly negative: \(\operatorname{Cov}_\nu(s,g)=\tfrac12E[(S-S')(g(S)-g(S'))]<0\). Contradiction. Hence no kernel, and the limiting matrix is invertible.

The first two rows of (5) vary continuously and the third normalized row has limit (6). Therefore some nonempty real interval \((t_0,t_0+\varepsilon)\subset(1/12,1/6)\) has nonsingular coefficient matrix with rows \(m_i,n_i(t),\tilde d_i(t)\). All three scalar entries \(G_0(t),\mathcal U(t),D(t)/m_D(t)\) are determined by the actual field and known analytic continuation from central data, as above. For any two component triples yielding equal actual observations, solve this invertible real-parameter matrix: their \(\Phi_i(t)\) agree for \(t\) in that interval, along the chosen direction. By compact support each component's characteristic function is entire in the signed ray variable, so identity uniqueness gives equality for all real \(t\). Repeat across directions and use Fourier uniqueness. This proves actual full component probability laws are recovered in geometry B, **without** strict clear separation or a common partial cross collar.

## 5. Weighted target moments and limits of inference

For either geometry, any real integrable target weight \(a(s)\) has now determined raw first/second rows
\[
 M_j(a)=\sum_{i=0}^2\left(\int q(s)a(s)w_i(s)ds\right)
          M_j(\mu_i),\qquad j=1,2.
\]
All coefficient integrals known. For a nonnegative target with known nonzero mass \(\int qa\), divide raw rows by its mass and centralize once (the components need not share centroids). This includes normalized positive cubic or log-affine targets unavailable in the respective broad arbitrary-color source models. Physical true normalized shear interpretation is only under the selected intrinsic aggregate isotropy hypothesis.

The mathematical reason is the known mixture of only three spatial profiles with calibrated fractions (1), not simply analytical smoothness of independent color laws. In geometry A the known \(1,s,s^3\) **low jets** already suffice for their weighted tensors, with stronger component-law reconstruction from analytic branch rows. In geometry B the third row is obtained from a nonzero real-frequency cross clipping geometry after exact continuation of the ordinary central field; no claim that a finite set of central jets or finitely many high-frequency evaluations identifies the components. The normalized correction in (6) can be very small prior to normalization; exact rank says nothing about finite-photon stability. This is one fixed positive polynomial rank-three fractions model. The real covariance determinant argument behind (6) uses \(l<\rho\), not a proof for arbitrary overlap, arbitrary unknown rank-three spectra, other pupils or vanishing calibrated fractions. The dependence on the known hard-annular mixed overlap is essential in geometry B: the cross term is an actual nonzero component of that physical pupil, unlike quadrature-core. No practical dose, new apparatus or external calibration claim follows.
