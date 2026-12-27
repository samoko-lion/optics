# Conditional quantitative transverse-offset stability for a single actual axial line, unknown arbitrary spectrum, fixed outside-square margin

**New very conservative deterministic location modulus, not spectral W1 or finite-count stability.** In the fixed known normalized ordinary clear-Airy or hard-annular model, compare two actual single-common-point worlds with arbitrary unknown true spectral probabilities on the known positive compact reciprocal-cutoff bracket. Assume both point locations lie on the known side of the axial scan with transverse offset at least the aperture half-side plus a fixed strict margin. From the complete actual square mean over a fixed bounded nonempty open line segment, the transverse coordinate has a uniform inverse modulus bounded by a positive power of a triple-log quotient. Specifically \(|d_1-d_2|\le C[\log\log(1/\delta)/\log\log\log(1/\delta)]^{-a_0}\) for small raw sup discrepancy δ, fixed \(a_0>0\). This is intentionally weak. The proof quantifies the independently accepted one-line resolvent/DC parity/Stieltjes/Gaussian ratio obstruction only in the strictly outside-square offset regime, where the ratio forces separation exponentially. It does not cover inside-square or touching offsets, unknown mirror sign without support guard, broad multipoint/diffuse competitors, spectral inverse modulus at unknown point, or finite photon/noisy data. No computation.

## 1. Known physical model and precise outside-square prior

Fix one known normalized clear disk (Airy) or fixed known normalized real hard annulus with \(0<\rho<1\), calibrated positive compact reciprocal-cutoff bracket \(s\in[L,S]\subset(0,\infty)\), unit admitted gain, zero chromatic displacement, known centered square \(W=[-h,h]^2\) of side \(w=2h>0\), common compact spatial disk \(K_R\), known fixed horizontal side-aligned registered line \(p=(t,b_0)\). Each actual source is \(\nu_i(ds)\delta_{a_i}(dx)\), one unknown common spatial point \(a_i=(a_{i1},a_{i2})\), arbitrary unknown positive incident spectral probability \(\nu_i\) including atoms, i=1,2. Both satisfy the fixed strict known-side outside-square guard
\[
 d_i=b_0-a_{i2}\ge h+\tau,\qquad \tau>0 \text{ fixed}.
\tag{1}
\]
(The other known side symmetric.) Assume class nonempty; from fixed compact disk and line all offsets bounded by a fixed \(d_{\max}\). Actual ordinary one HIT/MISS per true incident, real raw line HIT \(Y_i(t)=\int K_s((t,b_0)-a_i)d\nu_i(s)\) with literal normalized monochromatic PSF integrated over the actual finite square. True pooled MISS \(1-Y_i(t)\). For fixed nonempty bounded open t interval I define
\[
 \delta=\sup_{t\in I}|Y_1(t)-Y_2(t)|.
\tag{2}
\]
All constants below depend only on fixed pupil, cutoff bracket, square, line, I, compact spatial support, margin τ; may change between steps. The statement concerns deterministic complete mean norm on this bounded segment, not finite samples/realized means or an extra Fourier measurement.

**Claim:** There exist fixed \(C<\infty,\ a_0>0,\ \delta_0>0\) such that for \(0<\delta<\delta_0\),
\[
 |d_1-d_2|\le
 C\left[\frac{\log\log(1/\delta)}
               {\log\log\log(1/\delta)}\right]^{-a_0}.
\tag{3}
\]
Take δ threshold small enough all logs positive and later scales large. Exact at δ=0 by the accepted single-line \(|d|\) theorem. The guard (1) is stronger than just known one-sided support; it is needed for the final quantitative Gaussian ratio separation proof. We derive no modulus for spectral W1 with these unknown point positions.

Dependencies: prior dual-PASS actual one-line offset/spectrum exact theorem \`the corresponding research theorem` (whole point-comparison resolvent/DC parity); prior audited bounded-segment known-point spectral *upper* \`the corresponding research theorem`, §§2–5 (only generic actual line bandwidth/tail, sinc and derivative interpolation, whose uniform extensions over compact unknown a are explicitly checked below). No known-point W1 estimate transferred to the unknown-point problem.

## 2. Actual line extrapolation, quantitative longitudinal alignment, and approximate transverse transform

Actual radial normalized nonnegative spatial PSF has frequency support \(|k|\le1/s\le K:=1/L\), positive real capture over any nonempty square, and any actual axial line trace continuous nonnegative nonzero with L¹ norm ≤w by normalized PSF and Fubini over t and square. Thus for the line difference shifted by a fixed center t0 of a closed subinterval \([t_0-b,t_0+b]\subset I,\ b>0\),
\(f(t)=Y_1(t_0+t)-Y_2(t_0+t)\), we always have \(\|\widehat f\|_\infty\le\|f\|_1\le2w\), true compact line frequency support [-K,K], and \(|f^{(n)}(0)|\le C K^n\) by actual inverse compact Fourier representation. These do not require the unknown point locations equal. Also both PSFs uniformly obey the prior physical tail bound on any real s∈[L,S], \(\pi_s(z)\le C/(1+|z|^2)\) (disk/annular known amplitude Fourier bound ∝1/|z| from divergence theorem, squared and scaled); all unknown point/square/line offsets bounded by fixed constants. Consequently \(Y_i(t_0+t)\le C/t^2\) for |t| sufficiently large, uniformly over both spectra/points.

Apply the exactly audited Taylor/Chebyshev extrapolation of the prior upper to these uniform guards: for \(\Lambda=\log(1/\delta)\) large, choose integer \(m=\lfloor\Lambda/(4\log\Lambda)\rfloor\), fixed small \(\gamma>0\), \(X=\gamma m\asymp\Lambda/\log\Lambda\). Taylor degree m remainder on [-X,X] ≤\(C(eKX/(m+1))^{m+1}\) for γ small. Extrapolate polynomial from [-b,b] by factor \(4(2X/b)^m\), including multiplication of the original seed Taylor remainder \(C(eKb/(m+1))^{m+1}\); with small γ both remainders exponentially small, δ factor ≤\(C\delta(2X/b)^m\le Ce^{-\Lambda/2}\). Thus
\[
 e_X:=\sup_{|t|\le X}|f(t)|\le Ce^{-c m},\qquad
 \|\widehat f\|_\infty\le\|f\|_1\le2X e_X+C/X\le C/X .
\tag{4}
\]
All actual means, no independent Fourier observations or unrestricted exact continuation of small δ. These estimates use only uniform pupil/state, compact a, arbitrary probability ν, finite aperture and known line.

**Longitudinal alignment bound.** Each true horizontal trace \(Y_i\) even about its own unknown \(a_{i1}\) by radial normalized PSF and axial square parity. We need quantitative alignment rather than assuming them equal. The same true square capture continuous in compact \((s,d)\), strictly positive at all such real points because nonnegative nonzero analytic PSF cannot vanish on an open square. Thus \(Y_1(a_{11})\ge c_0>0\) uniform in ν and admitted transverse d1. By the uniform actual tail bound choose a fixed \(D_0>0\) such that \(Y_1(a_{11}+u)\le c_0/2\) whenever |u|≥D0, uniformly. Write \(\Delta_a=a_{21}-a_{11}\). For any t where the compared poses lie in the extrapolation interval of (4), axial reflection gives
\[
 |Y_1(t)-Y_1(t+2\Delta_a)|\le2 e_X
\]
by reflecting t about a11, comparing there to Y2, reflecting about a21, comparing again. If Δ_a≠0 start at \(t=a_{11}\), repeat translation \(2\Delta_a\) for \(n=\lceil D_0/(2|\Delta_a|)\rceil\). All visited points and their reflected counterparts have displacement bounded by fixed constants depending on D0 and \(a_{i1}\) compactness, not Δ_a; for sufficiently small δ they lie within the growing interval of (4). Last pose at least D0 from a11, and n≤C/|\Delta_a| because |Δ_a| bounded. Telescoping
\[
 c_0/2\le 2n e_X\ \Longrightarrow\ |\Delta_a|\le C e_X .
\tag{5}
\]
When Δ_a=0 trivial. This uses no noisy shifted-segment equivalence or unguarded pose motion; only actual deterministic control (4) on the explicitly growing interval containing this fixed range. We will align Fourier phases using (5), not assume actual source points already aligned or shift the measured interval without control.

Let \(F_i(r)=\int H_\rho(sr)d\nu_i(s)\) (literal physical radial OTF mixture). Each continuous, supported \(r\le K\), \(F_i(0)=1,F_i(K)=0\); signed or positive as appropriate. Uniform Lipschitz in r since clear clip and fixed unequal disk overlaps Lipschitz in displacement (disk translation symmetric-difference area bound), finite normalized combination, s bounded, probability ν. Define actual square axial factor \(A(q)=\int_{-h}^h e^{-iqu}du\) even real on real axis, A(0)=w, simple zeros at nonzero \(2\pi n/w\). Actual line identity
\[
 \widehat{Y_i}(k)=\frac1{2\pi}e^{-ik a_{i1}}A(k)T_i(k),\qquad
 T_i(k)=\int_\mathbb R A(q)\cos(d_i q)F_i(\sqrt{k^2+q^2})dq .
\tag{6}
\]
Just the actual restricted 2D compact Fourier inverse, with transverse square factor and phase; not projection/stripe. Fixed t0 shift in \(\widehat f\) only gives common unit phase. Multiply the difference (6) by known-in-the-comparison unit phase \(e^{ik a_{11}}\), use \(|e^{ik\Delta_a}-1|\le K|\Delta_a|\) for |k|≤K, uniform |A|,|T_i|, (4),(5). Hence \(\|A(T_1-T_2)\|_\infty\le C/X\) on all real k (outside optical cap T_i zero). This is comparison math with actual unknown values, not an estimator requiring their independent measurement.

Each T_i uniformly bounded and Lipschitz on the **whole** real line by fixed compact q support, \(|A(q)\cos(d_iq)|\le w\) and \(|\sqrt{k^2+q^2}-\sqrt{k'^2+q^2}|\le |k-k'|\) against uniform F_i Lip. Remove longitudinal simple zeros as in prior actual upper: on fixed extension [-K−1,K+1], \(|A|\ge c u\) away by ≥u from its finitely many simple zeros, and near any zero choose k' within 2u at distance ≥u from zeros, allowed also at cap endpoint using larger compact interval where actual T_i zero outside cap. Uniform Lip fills difference. Choose u=X^-1/2. It gives
\[
 \eta:=\|T_1-T_2\|_\infty\le C X^{-1/2}.
\tag{7}
\]
The values T_i may be sign-changing; no positivity or uniform division by A assumed.

## 3. Approximate actual weighted Abel resolvent relation, all unknown spectra and offsets compactly controlled

Let \(M_0=K^2\), \(b_i(y)=F_i(\sqrt y)\), \(g_i(t)=b_i(M_0-t)\) for \(0\le t\le M_0\), true transverse weights
\[
 W_{d}(q)=A(q)\cos(dq)=\int_{d-h}^{d+h}\cos(uq)\,du,\quad
 k_d(v)=v^{-1/2} W_d(\sqrt v),\quad l(v)=v^{-1/2}\ (v>0).
\]
Actual line equation (6) with q² substitution and reverse y support gives \(T_i(\sqrt{M_0-t})=(k_{d_i}*g_i)(t)\). All causal convolutions on positive coordinate; actual k integrable on finite interval, g continuous and uniformly half-Hölder because F_i uniformly Lipschitz. By (7),
\[
 \|k_{d_1}*g_1-k_{d_2}*g_2\|_\infty\le\eta .
\]
Convolve with l to get \(V=U_1*g_1-U_2*g_2\), \(\|V\|_\infty\le2\sqrt{M_0}\eta\), where
\[
 U_i(t)=(l*k_{d_i})(t)=
 \int_0^1[z(1-z)]^{-1/2}W_{d_i}(\sqrt{t z})dz,\quad U_i(0)=\pi w .
\tag{8}
\]
Even entire W makes U entire, and because \(d_i\) bounded their U',U'' uniformly bounded on compact [0,M0]. Derivative \(V'=U_1(0)g_1-U_2(0)g_2+U_1'*g_1-U_2'*g_2\) has uniformly 1/2-Hölder norm: first terms g_i so, convolution terms uniformly Lipschitz by differentiating smooth U' kernel (g_i continuous bounded). For small η, one-sided finite differences of length q=η^{2/3}≤M0/2 at each t give \(\|V'\|_\infty\le2\|V\|_\infty/q+C q^{1/2}\le C\eta^{1/3}\). This is deterministic derivative interpolation from the actual norm plus prior regularity, not accurate observed derivatives. At η=0 use exact equality.

Define entire \(J_i=U_i'/(\pi w)\) and let e(t)=V'(t)/(\pi w). Then
\[
 g_1+J_1*g_1-g_2-J_2*g_2=e,\qquad
 \|e\|_\infty\le C X^{-1/6}.
\tag{9}
\]
Uniform entire growth of the **exact** resolvent associated to the two offsets: for all complex z, from the bounded cosine interval in W,
\(|U_i(z)|\le\pi w \exp((d_{\max}+h)\sqrt{|z|})\). Cauchy radius-one derivative bound implies \(|J_i(z)|\le C e^{A|z|}\) for fixed finite A≥1 (enlarge constants using \(\sqrt{|z|+1}\le C(1+|z|)\)), uniform all admissible offsets. The entire resolvent R satisfying
\[
 R+J_2*R=J_1-J_2
\tag{10}
\]
has Neumann series \(\sum_{n\ge0}(-1)^n J_2^{*n}*(J_1-J_2)\). For complex t, convolution straight-segment integral; analytic. Along segments t u with nonnegative simplex parameters summing1 the exponential bounds multiply to \(e^{A|t|}\); nth term ≤\(C_0 C_1^n |t|^n e^{A|t|}/n!\) by simplex volume. Hence uniform
\[
 |R(t)|\le C e^{C|t|}\quad\text{for all complex }t,
\tag{11}
\]
entire, not merely local radius-dependent bounds. All constants independent of the actual offsets in the compact permitted set. At real finite interval, with this same exact R, \((I+J_2)(g_2-g_1-R*g_1)=-e\) by (9),(10). Ordinary bounded-kernel second-kind Gronwall yields
\[
 g_2=g_1+R*g_1+E_g,\qquad
 \|E_g\|_\infty\le C X^{-1/6}=:\epsilon .
\tag{12}
\]
No smallness of R assumed; actual arbitrary spectrum retained.

## 4. Quantitative genuine native DC parity and the near-zero analytic Stieltjes residual

Reverse (12):
\[
 b_2(y)-b_1(y)=\int_y^{M_0} R(z-y)b_1(z)dz+E_b(y),
       \quad \|E_b\|_\infty\le\epsilon .
\tag{13}
\]
Actual native central signed radial germ for clear or fixed hard annulus with saturated cross gives \(b_i(y)=1+\sqrt y H_i(y)\) for small positive y, H_i holomorphic on a fixed complex disk around0 and uniformly bounded there independent of arbitrary true probability spectra, by uniform integration on common compact s and protected central radius. Constant 1 from actual unit incidence. Actual b_i continuous BV with uniform variation bound from finite clipped clear/mixed overlap terms and probability spectral mixture; endpoints b_i(0)=1, b_i(M0)=0. No assumption spectral density or monotone hard-annular total. Let
\[
 A_0(y)=\int_0^{M_0}R(z-y)b_1(z)dz-\int_{-y}^0 R(u)du .
\]
Entire by compact z integration and entire R, uniformly bounded on fixed compact complex y via (11). Split the integral in (13) at 0 and use the genuine b_1 central germ:
\[
 A_0(y)=\sqrt y\,P_0(y)- E_b(y)\quad\text{for small real }y\ge0,
\]
where \(P_0(y)=H_2(y)-H_1(y)+y H_*(y)\) and
\[
 H_*(y)=\int_0^1 R(y(v-1))\sqrt v\,H_1(yv)dv
\]
analytic uniformly on a fixed small complex disk from (11) and common central H_1 bounds. This uses actual parity and splits only its genuine near-DC real interval. Set
\[
 D(t)=A_0(t^2)-tP_0(t^2)
\]
analytic on a fixed disk around0 with uniform bound, and \(|D(t)|\le\epsilon\) on a small fixed positive real t-interval. Apply the already audited elementary real-to-small-complex seed lemma: Taylor polynomial on a disk radius R of uniform bound, choose r=R/64 real seed [0,r], Taylor remainder ≤C64^{-n}; Chebyshev extrapolation from [0,r] to |z|≤r grows ≤C8^n (mapped |ξ|≤3, recurrence), balance n≈log(1/ε)/(2log8). Hence \(\sup_{|t|\le r}|D(t)|\le C\epsilon^{1/3}\) for fixed r>0; precisely the earlier DC analytic-propagation bound, with uniformly bounded actual \(D\). The even part \(A_0(t^2)=[D(t)+D(-t)]/2\) then satisfies same smallness; for complex |y|≤r² choose root t with |t|≤r. Thus A0 small on fixed complex disk around0. By Cauchy its derivative small on a smaller fixed disk.

Let \(\tau_b=-db_1\) be the finite signed Stieltjes measure on [0,M0], total \(b_1(0)-b_1(M_0)=1\), uniformly bounded TV by actual BV (no endpoint atoms added). Define
\[
 Q(t)=\int_0^{M_0}R(t+z)d\tau_b(z)
       =\frac{d}{dt}A_0(-t) .
\tag{14}
\]
The identity follows by differentiating A0(-t) and BV integration by parts: boundary term \(-R(t)\) from b1(0)=1, b1(M0)=0 cancels derivative \(+R(t)\) of the primitive. It is exact for arbitrary approximate pair, not assumed Q=0. In particular for fixed r_q>0,
\[
 \sup_{|t|\le r_q}|Q(t)|\le C\epsilon^{1/3}\le C X^{-1/18},
 \qquad |Q(t)|\le C e^{C|t|}\quad\text{all complex }t
\tag{15}
\]
by Cauchy on the small disk and global (11) with compact τ_b. Uniform entire type crucial; no spectral density, estimated Stieltjes sign or measured DC jets. This quantifies the accepted exact single-line native parity obstruction.

## 5. Laplace residual small on a fixed large real interval

From (15) Taylor coefficients q_n at0 satisfy
\[
 |q_n|\le C X^{-1/18} r_q^{-n},\qquad
 |q_n|\le C D_2^n/n!
\]
for fixed \(D_2<\infty\). The second from Cauchy at radius n/A in global \(|Q(t)|\le C e^{A|t|}\) (n≥1), giving \(C(eA/n)^n\le C(eA)^n/n!\); n=0 by constant. Choose \(m_2=\lfloor c_2\log X/\log\log X\rfloor\) for large X with a sufficiently small fixed c2>0, and \(Z_2=\gamma_2 m_2\) with small γ2 such that \(e D_2\gamma_2<1/4\). For 0≤t≤Z2, partial Taylor sum bound \(C X^{-1/18}(m_2+1)\max(1,Z_2/r_q)^{m_2}\) ≤\(C X^{-c_3}\) for small c2 (as \(\log(Z_2/r_q)\le2\log\log X\)), and tail factorial bound ≤\(C e^{-c m_2}\) by chosen γ2 as in ordinary Taylor. Thus
\[
 \sup_{0\le t\le Z_2}|Q(t)|\le C e^{-c m_2},
 \qquad m_2\asymp \log X/\log\log X .
\tag{16}
\]
Choose a fixed real \(\lambda_0\) sufficiently large (> global exponential growth exponents for Q,R,J_i plus 1). Then for real \(\lambda\in[\lambda_0,\lambda_0+1]\),
\[
 |\widehat Q(\lambda)|=\left|\int_0^\infty e^{-\lambda t}Q(t)dt\right|
 \le C e^{-c m_2}
\tag{17}
\]
by integrating (16) up to Z2 and exponential tail \(C e^{-(\lambda_0-A)Z_2}\) using (15). No assertion Laplace integral itself converges near λ=0. This is an exact transform bound on the derived analytic residual Q, not inferred data at other coordinates by new measurements.

## 6. Exact Gaussian auxiliary identity and right-half-plane propagation with a fixed power exponent

Use the literal offset interval Laplace transforms from the audited one-line theorem:
\[
 {\cal D}_d(\lambda)=\int_{d-h}^{d+h}e^{-u^2/(4\lambda)}du,\quad \lambda\ne0.
\]
For real λ>0, substituting v=q² in \(\widehat k_d\) and using the Gaussian cosine identity over this actual finite square interval gives \(\widehat k_d(\lambda)=\sqrt{\pi/\lambda}\,{\cal D}_d(\lambda)\); with \(\widehat l=\sqrt{\pi/\lambda}\) and \(U_i(0)=\pi w\), \(1+\widehat J_i={\cal D}_{d_i}/w\). Applying Laplace to exact resolvent (10) yields
\[
 1+\widehat R(\lambda)={\cal D}_{d_1}(\lambda)/{\cal D}_{d_2}(\lambda)
          \quad\text{for sufficiently large real }\lambda .
\tag{18}
\]
No replacement of actual PSF by Gaussian; this Gaussian is the transform of the literal transverse square-interval weight.

With \(Q\) as in (14), compact τ_b and exponential R justify Fubini on sufficiently large real λ:
\[
 \widehat Q(\lambda)=H(\lambda)\widehat R(\lambda)-J(\lambda),\quad
 H(\lambda)=\int e^{\lambda z}d\tau_b(z),\quad
 J(\lambda)=\int e^{\lambda z}\int_0^z e^{-\lambda u}R(u)\,du\,d\tau_b(z).
\]
Here H,J entire, H(0)=1, uniformly bounded on every **fixed** compact complex λ disk by uniform τ_b TV, z,u compact in [0,M0], and (11). Also \(|H(\lambda)-1|\le C|\lambda|\) near0 uniformly from finite compact exponentials and mass1. Define literal auxiliary holomorphic combination
\[
 E(\lambda)=H(\lambda)({\cal D}_{d_1}(\lambda)-{\cal D}_{d_2}(\lambda))
               - J(\lambda){\cal D}_{d_2}(\lambda) .
\tag{19}
\]
It is holomorphic on the punctured complex plane, and uniformly bounded on the **open right-half-plane portion of any fixed finite disk**: indeed \(\Re\lambda>0\) gives \(\Re(1/\lambda)>0\), so for real u, \(|e^{-u^2/(4\lambda)}|\le1\), hence \(|{\cal D}_{d_i}|\le w\) uniformly even approaching0 in that half-plane; H,J bounded on the containing disk. There is no exponential blowup within this side of the plane and no assumption analytic through the origin. By (18) and exact Laplace relation, for sufficiently large positive λ, \(E(\lambda)={\cal D}_{d_2}(\lambda)\widehat Q(\lambda)\). Thus (17) supplies
\[
 |E(\lambda)|\le C e^{-c m_2}\quad(\lambda_0\le\lambda\le\lambda_0+1).
\tag{20}
\]

Quantify propagation toward λ=0 staying **only in this bounded holomorphic right-half-plane region**. Fix center \(c_*=\lambda_0+1/2>0\) and a finite disk radius \(R_*=4(\lambda_0+1)\) about 0. On \(\Re\lambda>0,\ |\lambda|<R_*\), \(|E|\le M_*\) with fixed M_* from (19). Apply the same elementary analytic interval-to-disk seed polynomial estimate used in §4, now to \(E(c_*+z)\), on a fixed disk of radius e.g.1/4 and a small real seed subinterval of (20): for a fixed r_*>0, closed disk \(D(c_*,r_*)\) contained in that right region,
\[
 \sup_{|\lambda-c_*|\le r_*}|E(\lambda)|\le C e^{-c' m_2}.
\tag{21}
\]
Only change is fixed constants/exponent. For completeness the following explicit three-circle chain yields a smallness exponent approaching zero at a controlled power. Choose fixed \(0<\gamma_* \le \min(1/8,r_*/(2c_*))\), centers \(c_n=(1-\gamma_*)^n c_*\), and radius \(\gamma_*c_n\) for the current small disk. Larger disk center c_n radius \(c_n/2\) lies wholly in Re>0, \(|\lambda|<R_*\). Hadamard three-circle theorem with radii \(\gamma_*c_n,\ 2\gamma_*c_n,\ c_n/2\), applied there to E bounded by M_*, gives smallness power
\[
 \theta_*=\frac{\log(1/(4\gamma_*))}{\log(1/(2\gamma_*))}\in(0,1).
\]
The next small disk \(D(c_{n+1},\gamma_*c_{n+1})\) lies inside \(D(c_n,2\gamma_*c_n)\) since its center shift is \(\gamma_*c_n\) and radius smaller than \(\gamma_*c_n\). Normalize sup by M_*; induction from (21), for large \(m_2\), yields current small disk sup ≤\(M_*\exp(-c''m_2\theta_*^n)\). For any small real positive λ take n with \(c_{n+1}\le\lambda\le c_n\); then λ in this closed small disk. Since
\[
 \theta_*^n=(c_n/c_*)^{p_*},\qquad
 p_*=\frac{\log\theta_*}{\log(1-\gamma_*)}>0,\quad c_n\ge\lambda,
\]
we get the uniform right-half-plane propagation estimate
\[
 |E(\lambda)|\le C\exp(-c\, m_2\,\lambda^{p_*})
     \qquad(0<\lambda\le c_*).
\tag{22}
\]
Only fixed-domain bounds and elementary three-circle power used, no continuation through the singular point of \({\cal D}\) or assumed stability there.

## 7. Outside-square ratio yields explicit transverse-offset modulus

Relabel worlds at outset if needed so \(d_1\le d_2\); definitions R,τ_b then use that labeling, all bounds uniform. On the positive small λ axis \(H(0)=1\) and preceding uniform difference bound give \(|H(\lambda)|\ge1/2\) for λ below a fixed positive threshold. J uniformly bounded. Also
\[
 {\cal D}_{d_2}(\lambda)\ge w\exp[-(d_{\max}+h)^2/(4\lambda)]>0
\]
by the literal interval integral and compact d bound. Equation (19) gives
\[
 \left|\frac{{\cal D}_{d_1}}{{\cal D}_{d_2}}-
                   \left(1+\frac JH\right)\right|
 \le C\exp\big(C/\lambda-c\,m_2\lambda^{p_*}\big).
\tag{23}
\]
Now take
\[
 \lambda=m_2^{-a_0},\qquad a_0=\frac1{2(p_*+1)}>0 .
\]
For \(m_2\) sufficiently large λ in all the prior small intervals; \(1-a_0p_* -a_0=1/2\), so negative exponent term of (23) dominates the positive \(C/\lambda\) uniformly. Hence the ratio \({\cal D}_{d_1}/{\cal D}_{d_2}\le C_4\) for this chosen positive λ, because \(1+J/H\) uniformly bounded. No assumed holomorphic extension of the ratio at 0 in the approximate case.

Finally the fixed outside-square guard (1) gives \(u_i=d_i-h\ge\tau>0\), bounded above and \(u_1\le u_2\). The Gaussian interval is [\(u_i,u_i+w\)]. For 0<λ≤w, integrate over \([u_1,u_1+\lambda]\) to obtain
\[
 {\cal D}_{d_1}(\lambda)\ge
 \lambda e^{-(u_1+\lambda)^2/(4\lambda)}
 \ge c_5\lambda e^{-u_1^2/(4\lambda)}
\]
with c5>0 fixed from uniform u1 upper and λ bounded. Gaussian tail bound (integrate \(v/u_2\ge1\) on v≥u2) gives
\[
 {\cal D}_{d_2}(\lambda)\le\int_{u_2}^{\infty}e^{-v^2/(4\lambda)}dv
 \le \frac{2\lambda}{u_2}e^{-u_2^2/(4\lambda)}
 \le (2\lambda/\tau)e^{-u_2^2/(4\lambda)} .
\]
Hence their ratio obeys
\[
 {\cal D}_{d_1}/{\cal D}_{d_2}
 \ge c_6\exp[(u_2^2-u_1^2)/(4\lambda)]
 \ge c_6\exp[\tau(d_2-d_1)/(2\lambda)] .
\]
Combine with bounded \(C_4\) from (23) to infer \(0\le d_2-d_1\le C\lambda=C m_2^{-a_0}\). No unknown Gaussian amplitude factor, tail prefactor cancels using fixed strictly positive τ. Finally \(m_2\asymp\log X/\log\log X\) from (16), \(X\asymp\Lambda/\log\Lambda\) with \(\Lambda=\log(1/\delta)\), so for sufficiently small δ,
\[
 m_2\asymp\frac{\log\log(1/\delta)}{\log\log\log(1/\delta)} .
\]
This proves exact deterministic inequality (3) with fixed unspecified positive exponent a0 from the explicit chain constants (γ_*,θ_*,p_* above). The longitudinal coordinate already much better bounded by (5) in this proof. Because known side fixed, this controls actual unknown transverse coordinate itself rather than only its magnitude.

## 8. Boundary and interpretation

The proof deliberately applies only to the **fixed strict outside-square margin** \(d_i\ge h+\tau\). For offsets both inside the square-half-side regime, the exact single-line proof instead used exponentially flat Gaussian interval ratios near λ=0, which may remain bounded even for distinct offsets; the bounded-ratio comparison above cannot imply separation there. The touching case also not covered. No rate or Hölder assertion near d=0; its true cos(dq) parity is intrinsically even, and quantitative exploitation of the exact DC flatness obstruction would require a separate argument. No generic unknown-point spectral W1 upper inferred from known-point spectral result; that is a different comparison after transverse alignment. No optimality, order-uniform constants across known pupils or offset margins, physical experimental or finite counted uncertainty claims. Actual exact ordinary mean norm on bounded line segment only; all analytic continuations and intermediate kernels mathematical implications of that norm, not independently measured channels. No execution.

Independent math and physical scope review requested.
