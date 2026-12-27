> Author-only theorem with independent static PASS; no new optical execution or hardware claim.

# Fixed complex-neighborhood analytic spectral TV prior: the matching-tag subpower lower survives

Status: new conditional regularity-class lower candidate, awaiting independent review. This is a genuine fixed analytic complex-envelope prior, not arbitrary finite \(C^K\), but not an assertion for every all-order spectral constraint. Uses the existing actual matched-tag likelihood proof and the explicit polynomial moment-annihilator. No optical run, hardware, practical count or change to main manuscript.

## 1. Exact regularity class and actual experiment

Keep the hard-annulus known normalized matching-tag law: uniform reciprocal cutoff on fixed \([L,U]\), \(a=L/U\in(0,1)\), unit throughput at declared plane, no displacement, same calibrated real square and physical normalized pupil, known fixed obstruction ratio (or the already guarded compact known ratio interval), calibrated \(h(s)=s^3/(2U^3)\) giving actual tagged HIT / other HIT / true pooled MISS, and normalized cubic target \(\tau=A s^3\), \(A=(\int s^3d\nu)^{-1}\). All \(n\) true incidents have actual logged bounded real poses and one observed mark. The exact matching-row upper remains available through the threshold.

Now impose the following explicit stronger *source prior*. Fix \(0<r<L/2\), and let
\[
 \Omega_r=\{z\in\mathbb C:\operatorname{dist}(z,[L,U])<r\}.
\]
The conditional spatial probability laws for real admitted \(s\) must extend to a holomorphic map \(z\mapsto\mu_z\) taking values in the Banach space of finite **complex** measures on the same fixed compact spatial support \(K\), with total variation norm \(\|\cdot\|_{\mathcal M(K)}\) (a probability measure has norm one), such that
\[
 \sup_{z\in\Omega_r}\|\mu_z\|_{\mathcal M(K)}\le M_{\rm an}
\]
for fixed \(M_{\rm an}>1\). Holomorphy is in this norm; the extensions are not required to be nonnegative complex measures, which would not specify physical sources outside the real band. On real \(s\), conditional positivity, unit mass, spatial support and positive selected covariance/inverse-pullback reserves remain mandatory. Assume the class has a constant-in-color smooth centered radial baseline \(f_0\) with strict positive floor on the support of a fixed nonnegative even unit smooth compact bump \(\chi\); it has strict spatial/tensor and analytic-envelope slack. No independent exact source profiles, specified matching endpoint jets, or entire continuation through \(s=0\) are imposed. A class adding those restrictions need not contain the following pair.

The baseline extension \(\mu_z=f_0\,du\) has TV norm one. We will fit the same analytic radius and the same \(M_{\rm an}\) for **all** approximation orders and both worlds, by choosing one fixed small real amplitude and an explicit order-dependent exponential scaling.

## 2. A polynomial annihilator and its uniform complex-size bound

Let \(x=\kappa/\kappa_+=L/s\in[a,1]\), with \(\kappa_+=1/L\). Use the explicit normalized Legendre reproducing-kernel polynomial of degree at most \(m\) from the finite-\(C^K\) proof. In detail, take the shifted orthonormal Legendre basis \(p_j(x)=\sqrt{(2j+1)/(1-a)}P_j((2x-1-a)/(1-a))\), and
\[
 K_m(x,0)=\sum_{j=0}^m p_j(x)p_j(0),\quad
 \gamma=\log\frac{1+\sqrt a}{1-\sqrt a},\quad
 b_m(x)=\frac{K_m(x,0)}{(m+1)^2 e^{m\gamma}/(1-a)} .
\]
Polynomial reproduction under Lebesgue measure and the ordinary Legendre interior and exterior Chebyshev bounds give exactly
\[
 \|b_m\|_{\infty,[a,1]}\le1,\quad
 \int_a^1 x^j b_m(x)dx=0\ (1\le j\le m),\quad
 \int_a^1 b_m(x)dx=(1-a)(m+1)^{-2} e^{-m\gamma}>0.
\]
All functions here are real polynomials on the real axis. No spectral smoothness assumption is used in the optical response itself.

We require an explicit bound on \(b_m(L/z)\) throughout the fixed analytic neighborhood. For \(z\in\Omega_r\), take a nearest real \(s_0\in[L,U]\). Since \(|z|\ge L-r\),
\[
 |L/z-L/s_0|\le r/(L-r).
\]
Under the real affine map \(t=(2x-1-a)/(1-a)\), such a point lies at distance at most
\[
 \delta_r=\frac{2r}{(1-a)(L-r)}
\]
from \([-1,1]\). Hence its sum of distances to the two foci \(\pm1\) is at most \(2(1+\delta_r)\). It lies in the closed Bernstein ellipse of parameter
\[
 E_r=1+\delta_r+\sqrt{(1+\delta_r)^2-1}>1 .
\]
This statement holds for the whole fixed complex neighborhood, with no shrinking radius as \(m\) grows.

A direct polynomial maximum-modulus calculation gives \(|b_m(L/z)|\le E_r^m\). Indeed write the polynomial in affinely normalized coordinate as \(p(t)\) of degree at most \(m\), with \(|p|\le1\) on \([-1,1]\). For \(t=(w+w^{-1})/2\), \(|w|\ge1\),
\[
 |t-1|+|t+1|=|w|+|w|^{-1}.
\]
Thus points in this ellipse have an inverse with \(1\le|w|\le E_r\). The function \(w^{-m}p((w+w^{-1})/2)\) becomes a polynomial in \(w^{-1}\) analytic on the closed unit disk in that inverse variable. On \(|w|=1\) its modulus is at most one. The maximum-modulus principle gives the same bound outside, hence \(|p(t)|\le |w|^m\le E_r^m\). Points of the real segment are covered by the original bound.

Therefore the rescaled polynomial \(E_r^{-m}b_m(L/z)\) is holomorphic and uniformly bounded in modulus by one throughout the fixed complex neighborhood, while its positive target moment pairing loses only the factor \(E_r^{-m}\), not a factorial in \(m\).

## 3. Actual normalized positive sources obeying the fixed analytic TV envelope

In the real variable \(\kappa=1/s\) the uniform-\(s\) density is \(q_\kappa=1/[(U-L)\kappa^2]\). The color coefficient used in the earlier actual tagged pair is \(x^3/(\kappa_+ q_\kappa)=(U-L)\kappa_+ x^5\). It extends to the single holomorphic function
\[
 c(z)=(U-L)\kappa_+(L/z)^5,\qquad
 \sup_{\Omega_r}|c(z)|\le C_{\rm hol}=(U-L)\kappa_+(L/(L-r))^5 .
\]
Put \(T=\partial_1^2-\partial_2^2\) on the fixed spatial bump and define the complex measure extension by its density
\[
 f^\pm_z(u)=f_0(u)\ \pm\
 \alpha E_r^{-m} c(z)b_m(L/z)\,T\chi(u).
\]
It is a holomorphic Banach-valued measure map because its only \(z\)-dependent factor is scalar holomorphic, multiplying a fixed finite signed spatial measure. Its support is fixed within \(K\), and
\[
 \sup_{\Omega_r}\|\mu_z^\pm\|_{\mathcal M(K)}
 \le1+\alpha C_{\rm hol}\|T\chi\|_{L^1}.
\]
Choose once a fixed \(\alpha>0\) with \(\alpha C_{\rm hol}\|T\chi\|_1\le(M_{\rm an}-1)/2\), and small enough also for the common real positivity and tensor/inverse-pullback spatial support reserves. This is possible since \(M_{\rm an}>1\) and the baseline has strict slack. In particular on the real interval \(c(s)\) is real bounded, \(|E_r^{-m}b_m(L/s)|\le1\). Where the perturbation is supported use the positive floor of \(f_0\) and the single bound \(\|T\chi\|_\infty\) to ensure \(f^\pm_s\ge f_0/2\). Elsewhere \(f_0\) is unchanged. This \(\alpha\) is independent of \(m\) and of an observed record. On the real band the worlds are therefore actual nonnegative compact conditional source densities. The spatial derivative perturbation has integral and first moment zero (indeed its complex total mass is also zero), so conditional source mass remains exactly one and centroid remains fixed. This construction does not use an optical-model variation to simulate spectral regularity.

The selected target spin perturbation is
\[
 c_m=2\alpha E_r^{-m}A\kappa_+^{-3}
           \frac{1-a}{(m+1)^2}e^{-m\gamma}>0 .
\]
This follows from the same normalized target contraction \(A\kappa^{-3}\) cancelling \(x^3\) and the true Jacobian in \(\kappa\), and from the fixed spatial moment \(\int uu^T T\chi\,du=2\operatorname{diag}(1,-1)\). Therefore \(\Sigma_\pm=\mu_0 I\pm c_m\operatorname{diag}(1,-1)\); both positive tensors have trace \(2\mu_0\) and nonzero reduced-shear gap. The actual gap in either covariance or normalized shear under the stated selected intrinsic-isotropy interpretation is bounded below by
\[
 c_0(m+1)^{-2}\exp[-m(\gamma+\log E_r)] .
\]

## 4. Actual tagged category lower, upper and precise conclusion

The audited actual matching-tag lower supplies the signed raw square kernel
\(K(\kappa,p)=\kappa^4\sum_{j\ge0} A_j(p)\kappa^j\), with a uniform factorial coefficient bound for bounded real poses from the normalized compact-pupil Fourier scale and integration by parts in the fixed spatial spin. Under the above perturbation the all-HIT contrast integrates \(x^3 b_m(x)K(\kappa_+x,p)\) and the tagged contrast integrates \((a^3/2)b_m(x)K(\kappa_+x,p)\), just as before, both multiplied by \(\alpha E_r^{-m}\). Other HIT and true MISS are their actual combinations. The exact positive-power annihilation is unchanged. The actual per-pose categorical differences are bounded by the previous factorial tail, now even multiplied by \(E_r^{-m}\le1\). The original known normalized baseline floors apply to both worlds since \(f_s^\pm\ge f_0/2\); common causal histories give total KL at most \(C n(C'/m)^{2m}\). The spectral envelope does not introduce extra observed colors or conditional accepted counts.

Choose \(m=\lceil(1+\varepsilon)\log n/(2\log\log n)\rceil+6\) for any fixed \(\varepsilon>0\), eventually making this KL small uniformly over the same allowed bounded fresh causal policies. The standard two-world risk conversion then gives
\[
 \mathcal R^\star_{\rm analytic}(n)\ge
 c\exp[-C\log n/\log\log n].
\]
The exponent constants depend here on the fixed radius \(r\), bracket, compact pose/spatial supports, and strictly available analytic/physical reserve. More explicitly the previous one-sided lower leading-exponent ceiling is replaced by
\[
 \limsup_{n\to\infty}
 \frac{\log(1/\mathcal R^\star_{\rm analytic}(n))\log\log n}{\log n}
 \le \frac{\gamma+\log E_r}{2},
\]
provided the previously audited bandwidth-order normalization is kept. This is a lower-bound ceiling only, not equality or a claim of the best analytic-prior constant. The already reviewed matching-tag fixed-iid subpower upper applies on this subclass (truth stays admissible in the same feasible-fit proof), so both sides preserve the subpower scale up to unequal constants. Consequently a fixed complex-neighborhood TV bound by itself, with the stated baseline slack and radius excluding \(s=0\), does not ensure a uniform algebraic count rate on this actual matched-tag class.

No statement is made for radii varying with approximation order or \(n\), a neighborhood requiring continuation through the reciprocal singularity at \(s=0\), an arbitrary entire-function type constraint, a fixed finite spectral dimension, externally known endpoint profiles/jet values, exact separability, or a different actual label experiment. Although a finite-radius analytic TV bound implies certain all-order Cauchy derivative bounds, it is not every specified all-order spectral envelope. No practical rate, hardware or numerical run follows.

Dependencies: the reviewed unit matching-tag actual/adaptive subpower lower, the finite-\(C^K\) polynomial kernel witness, the bandwidth leading-coefficient refinement and same actual raw-field iid upper. The new complex-envelope step is the elementary ellipse maximum-modulus bound and the explicit fixed analytic TV reserve above, with unchanged actual optical/count likelihood argument.
