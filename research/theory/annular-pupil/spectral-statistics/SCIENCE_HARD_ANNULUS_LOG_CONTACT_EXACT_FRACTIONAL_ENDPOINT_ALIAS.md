# Log cross contact: fractional endpoint regularity, an exact half-integer alias, and a separate analytic contact-jet obstruction

**Archival status:** mathematical and physical-scope independent PASS; retain stated model, source prior, fixed-order or mask-family boundaries. No numerical execution or practical device claim.

**New author analytic candidate, independent mathematical/physical review required.** Work in the accepted hard-annular cross-touching model, including simultaneous clear/cross touching. This note sharpens the regularity accounting for the accepted bounded polynomial-Mellin log alias, rather than tuning numerical parameters. No new computations. It does not claim that the smallest analytic contact-jet order permitted by Hölder regularity is attained by a physical equal-law pair, and it does not give a photon-rate result.

## 1. Model and two distinct notions of regularity

Known normalized hard annulus \(D_1-D_\rho,\ 0<\rho<1\), \(l=(1-\rho)/2,\ u=(1+\rho)/2\), reciprocal outer cutoff \(s\in[L,U]\) and true positive continuous normalized incident density \(q\). Unit efficiency at the admitted normalized plane, zero chromatic phase. Actual registered square HIT and true complement MISS field on open 2D patch, conditional unit spatial probabilities with common compact support and genuine common strict positive reserve for the counterpairs. At cross touching
\[
 U/L=u/l,\quad t_*:=l/L=u/U .
\]
Simultaneous clear/cross touching is the special admitted \(\rho=\sqrt2-1,\ U/L=\sqrt2+1\). The results below for log at cross touching do not require clear touching, and use actual one-pupil mixed optical field, no separate observed clear terms.

For an equal-law pair, write its actual effective signed difference as the measure-valued endpoint function \(V(s)=q(s)(u_s^+-u_s^-)\). The norm is actual spatial total variation mass. A one-sided \(C^{k,\alpha}\) bound (\(k\) nonnegative integer, \(0<\alpha\le1\)) means the first \(k\) derivatives exist continuously to the endpoint in TV norm, and the \(k\)-th derivative is \(\alpha\)-Hölder. For regularity of actual unweighted conditional laws instead of \(V\), take the known positive \(q\) smooth through the band; this also ensures the positive counterpairs remain in the specified actual class.

We distinguish (i) actual endpoint regularity of the source pair, and (ii) order of vanishing of the glued **analytic optical branch difference** at the real contact frequency. It is not justified to identify these orders blindly since the spatial Fourier difference can have extra zeros at that frequency.

## 2. Sharp necessary integer contact-jet bound from fractional TV regularity

Use the independently accepted cross-contact gluing proof optics_hard_annulus_cross_touching_log_identification_one_Cinfty_endpoint_half_integer_clipping_candidate_20261223.md. The actual equal annular law recovers equal actual summed-clear fields, hence equal physical cross fields. On every real signed ray one has zero unweighted aggregate difference and zero actual cross difference. The upper/lower continuations of the cross partial primitive (with derivative \(-4\sqrt{(u^2-y^2)(y^2-l^2)}/(\pi y)\)) have physical arithmetic-average boundary value: real partial in the middle, opposite imaginary deviations from the saturated/zero values outside. Their integral difference therefore glues upper and negative lower to a holomorphic function \(W(t)\) at every positive real ray location, in particular at \(t_*\).

Suppose \(V\) is one-sided TV-\(C^{k,\alpha}\) at one endpoint. For the lower endpoint, set \(t=t_*-\delta\), \(\delta>0\). Only the clipped strip \(s=L+yL\delta/t,\ 0\le y\le1\), contributes to the optical branch-minus-physical difference; its length \(L\delta/t\). The primitive edge difference has form
\[
 (l-ts)^{3/2}R_l(ts)=(L\delta)^{3/2}(1-y)^{3/2}R_l(ts),
\]
where \(R_l\) is analytic through that positive edge. Therefore, exactly,
\[
 W(t_*-\delta)=\delta^{5/2}\mathcal A(\delta),\quad
 \mathcal A(\delta)=\frac{L^{5/2}}{t}
 \int_0^1(1-y)^{3/2}R_l(ts)\int e^{-it e\cdot x}V(s,dx)\,dy.
\tag{1}
\]
The smooth parameterized \(s,t\) changes and fixed spatial compact support yield \(\mathcal A\in C^{k,\alpha}\) one-sided at zero. To see the Hölder rather than merely differentiable part, differentiate the joint composition up to order \(k\): finite terms contain TV derivatives of \(V\) through \(k\) paired against the smooth compact-support exponential and its bounded derivatives. The \(k\)-th TV derivative's Hölder modulus is preserved by the uniformly Lipschitz parameter \(s(\delta,y)\); all lower orders and other factors are Lipschitz on this compact local strip. Differences of the differentiated integrand are thus bounded by a common constant times \(|\delta-\delta'|^\alpha(1-y)^{3/2}\), integrable on the fixed interval. For the upper endpoint, take \(t=t_*+\delta,\ s=U-yU\delta/t,\ ts-u=U\delta(1-y)\); the same argument yields the analogous formula on that side with analytic upper edge factor. No smoothness of the opposite endpoint is needed.

If \(W\not\equiv0\) near its analytic contact, its first nonzero Taylor degree \(n\) is an integer. The bounded strip integral first forces \(n\ge3\). Equation (1) gives one-sided leading power \(\mathcal A(\delta)=\delta^{n-5/2} A_*(\delta)\), with \(A_*\) analytic and nonzero at zero. A noninteger exponent \(\gamma=n-5/2\) with nonzero leading coefficient is in \(C^{k,\alpha}\) at zero **only if** \(\gamma\ge k+\alpha\): otherwise either a derivative through k is unbounded/discontinuous, or its k-th derivative has leading exponent \(\gamma-k<\alpha\) and violates its Hölder bound. Because \(\gamma\) is half-integer, the necessary integer-order constraint is exactly
\[
 \begin{cases}
 n\ge k+3,&0<\alpha\le1/2,\\
 n\ge k+4,&1/2<\alpha\le1 .
 \end{cases}
\tag{2}
\]
For \(\alpha=0\) understood as just \(C^k\), \(n\ge k+3\) as well. This is an additional full-law obstruction beyond the basic clipping bound; it uses actual effective source regularity. It is sharp as a regularity calculation for abstract analytic \(W(t)\), not proved sharp as a realizable optical contact-jet order. If the effective actual difference is \(C^\infty\) at either endpoint, inequalities (2) for all \(k\) force \(W\equiv0\); then the known near-zero log extraction recovers the target moments as in the accepted recovery proof.

## 3. A more exact inverse-transform identity for the accepted bounded Mellin log alias

We show the accepted equality polynomial-syzygy construction admits a **genuine endpoint half-integer source exponent** at every fixed finite order, with two fewer powers of its taper polynomial than the previously conservative derivative bookkeeping. This is not a change to a frozen numerical fixture.

Use \(v=y^2\), \(a=l^2,b=u^2,\theta=\rho^2,\ Q(v)=(v-a)(b-v)\), and Euler derivative \(D_v=v\partial_v\). For a polynomial \(B\), the accepted clear-null vector is the \(v\)-coefficient vector of
\[
 \mathfrak A_B(p,v)=\theta(p+2D_v+1)(p+2D_v+3)B
 -(1+\theta)v(p+2D_v+4)(p+2D_v+3)B
 +v^2(p+2D_v+4)(p+2D_v+6)B .
\]
For the clear Mellin recurrence \(H_c^*(p+2j)=H_c^*(p)\,p/(p+2j)\,r_j(p)\), \(r_j=\prod_{h<j}(p+2h+1)/(p+2h+4)\), this coefficient vector annihilates both \(r_j\) and \(\theta^{j+1}r_j\) rows. The proof checks three consecutive columns on every input monomial as in the accepted donor, and does not depend on B's degree. Define \(D_j(p)=\int_l^u y^{p+2j}(-C'(y))dy=(p+2j)C^*(p+2j)\) and \(S_B(p)=\sum_j A_{B,j}(p)D_j(p)\). With
\[
 \omega(v)=\frac{2}{\pi}\frac{\sqrt Q}{v},
\]
one has directly \(S_B(p)=\int_a^b v^{p/2}\omega(v)\mathfrak A_B(p,v)dv\).

Let \(B\) vanish at least fifth order at both endpoints. There is an exact integration-by-parts simplification, valid for arbitrary complex \(p\):
\[
 S_B(p)=\int_a^b v^{p/2}B(v)\mathcal T^*\omega(v)dv,\qquad
 \mathcal T=\mathfrak A_{(\cdot)}(0,v).
\tag{3}
\]
Indeed for each Euler factor \(p+2D_v+c\), transpose in the weight \(v^{p/2}\) using \((v v^{p/2}w)'=v^{p/2}[(1+p/2)w+D_vw]\). The \(p\) terms cancel exactly; the new factor on \(w\) is \((c-2)-2D_v\), precisely the ordinary \(p=0\) transpose. In the terms of \(\mathfrak A_B\) with outside \(v\) or \(v^2\), absorb that factor into \(w\) before transposing. Repeating for the two Euler factors proves (3). There are no boundary terms: \(B\) and its first derivative vanish to sufficiently high order, multiplying weights of square-root and at worst inverse-square-root size at the two endpoints, and the final integrals against a \(Q^{-3/2}\) factor are integrable. The identity holds for arbitrary \(p\) on this finite positive \(v\)-interval; no divergent Mellin integral is required outside the original half-plane.

Use the explicit polynomial \(N\) already derived for the accepted equality construction, namely
\[
 \mathcal T^*\omega=\frac2\pi\frac{N(v)}{v Q(v)^{3/2}},\qquad N(b)>0 .
\]
For self-contained dependency set \(P_2=4(v-1)(v-\theta)\), \(P_1=8\theta-14(1+\theta)v+20v^2\), \(P_0=3\theta-12(1+\theta)v+24v^2\), \(A=vP_2,E=P_2+P_1\). Then \(N=[v(A''-E')+P_0]Q^2+v(A'-E/2)QQ'+vAQQ''/2-vA(Q')^2/4\), so at \(b\) its value is \(-b^2P_2(b)(Q'(b))^2/4>0\). It has degree at most six.

By (3), in real log-coordinate \(w=-\log y\), \(v=e^{-2w}\), the exact inverse bilateral Laplace density of \(S_B\) is the ordinary real function
\[
 s_B(w)=\frac4\pi\,B(v)N(v)\,Q(v)^{-3/2}\quad
 \text{for }w\in J=[-\log u,-\log l],\quad 0\text{ outside},
\tag{4}
\]
since \(dv=-2v\,dw\) with reversed orientation. This identity is more informative than separately differentiating the individual coefficient envelopes in the earlier proof.

## 4. Actual log aliases with exact C^{k,1/2} endpoint exponent

For each fixed integer \(k\ge0\), choose \(M=k+5\) and the two fixed polynomial inputs
\[
 B_0(v)=Q(v)^M,\qquad B_1(v)=v Q(v)^M N(v).
\]
Write \(a_j(p),b_j(p)\) for the respective coefficients of \(\mathfrak A_{B_0},\mathfrak A_{B_1}\). Form the same accepted antisymmetric clear-and-cross Mellin null
\[
 F_j(p)=(p+2j)\big[a_j(p)S_{B_1}(p)-b_j(p)S_{B_0}(p)\big].
\tag{5}
\]
As before the two clear \(r_j,\theta^{j+1}r_j\) rows annihilate the two coefficient vectors, and the cross row cancels antisymmetrically using \(D_j/(p+2j)\). Consequently the actual three separate clipped component integrals are zero by exact real-kernel Mellin transformation and Fourier uniqueness on each vertical line \(\Re p=\sigma>0\). This is a stronger sufficient null for the actual full single-pupil field, not separate physical observations.

By (4) the two \(S_B\) inverse densities are
\[
 s_0(w)=\tfrac4\pi Q(v)^{M-3/2}N(v),\qquad
 s_1(w)=vN(v)s_0(w),
\quad w\in J.
\]
Their zero extensions have endpoint exponent \(M-3/2=k+7/2\), hence derivatives through order \(k+3\) continuous zero at endpoints and highest of these derivatives Hölder \(1/2\). The external \(p\)-polynomials in (5) have degree at most three. Thus (5) transforms actual bounded continuous compact functions
\[
 g_j=(D_w+2j)(a_j(D_w)s_1-b_j(D_w)s_0)
\]
on the same closed \(J\), with endpoint regularity at least \(C^{k,1/2}\), all actual derivatives through k zero there, no delta contributions. This is because compact density differentiation through 3 uses ordinary derivatives and the remaining \(k\)-th derivative behaves as a smooth factor times one-sided power \(1/2\). Translate by \(\log L+\log u\) onto the exact closed touching interval \([\log L,\log U]\) and set \(f_j(s)=s^{2j-1}g_j(\log s-\delta_0)\) with this common shift \(\delta_0\). The Jacobian gives \(\int s^{-p-2j}f_j(s)ds=e^{-p\delta_0}F_j(p)\) and retains all optical nulls.

Log pairing nonzero exactly as before:
\[
 S_{B_1}(0)=\frac2\pi\int_a^b Q^{M-3/2}N^2\,dv>0,\quad
 a_0(0)=3\theta(-ab)^M\ne0,\quad b_0(p)=0.
\]
The factor \(p\) in \(j=0\) of (5) gives \(F_0(0)=0\), \(F'_0(0)=a_0(0)S_{B_1}(0)\ne0\). Thus \(\int \log(s/s_{\rm ref})f_0=-F'_0(0)\ne0\); translation has no effect because \(F_0(0)=0\). Constant and linear and cubic DC pairings are zero, the latter two from the two separate true clear null expansions. Spatial lift uses finite order since \(\deg N\le6,\ \deg B_1\le2M+7,\ j\le2M+9=2k+19\), hence at most \(4k+40\) spatial derivatives for spin. No degree sweep was used.

### Exact half-integer leading coefficient of the actual source difference

At the left end of \(J\), \(w_e=-\log u,\ v_e=b\), put \(d=w-w_e\ge0\), so \(Q(v)=c_e d(1+O(d))\), \(c_e>0\), \(N(v_e)>0\). Then \(s_0=d^{k+7/2}\) times an analytic factor nonzero at zero, \(s_1/d^{k+7/2}\) has leading coefficient \(v_eN(v_e)\) times that of \(s_0\). The highest derivative in \(g_j\) is its third derivative from the degree-two polynomial coefficients \(a_{j,2},b_{j,2}\) (coefficients of \(p^2\)) and the leading \(D_w\). Consequently the vector of coefficients of \(d^{k+1/2}\) in \(g_j\) is a common nonzero constant times
\[
 c_j=v_e N(v_e)a_{j,2}-b_{j,2}.
\]
The common factor includes \((k+7/2)(k+5/2)(k+3/2)\ne0\). Terms from fewer derivatives have larger edge exponents. The vector is nonzero since its generating polynomial in a dummy variable \(z\) is
\[
 \sum_j c_j z^j=(z-1)(z-\theta)Q(z)^M[v_eN(v_e)-zN(z)]\not\equiv0.
\tag{6}
\]
Indeed the \(p^2\) coefficient of \(\mathfrak A_B\) is \((v-1)(v-\theta)B(v)\), and \(v_eN(v_e)>0\) while \(zN(z)=0\) at \(z=0\). This algebraic nonzero vector statement does not evaluate a source at the unphysical wavelength \(z=0\). It fixes the actual endpoint leading order of at least one coefficient.

Under the translation to the touching spectral band, this is the lower endpoint \(s=L\), with \(d=\log(s/L)\) a positive analytic local coordinate equivalent to \(s-L\). Thus the coefficients \(f_j(s)\) in (5) after conversion have leading vector proportional to \(L^{2j-1}c_j d^{k+1/2}\), not all zero, with analytic remaining factors. For fixed smooth centered nonnegative unit bump \(\chi\) inside a strict baseline spatial reserve, let \(T=\partial_1^2-\partial_2^2\), and form actual conditional pair
\[
 u_\pm(s,x)=p_*(x)\pm\epsilon\,q(s)^{-1}\sum_j f_j(s)(-\Delta_x)^jT\chi(x).
\tag{7}
\]
All finite derivatives and \(f_j\) bounded on compact support, and positive \(q\) floor permit actual positive unit centered conditionals for one sufficiently small \(\epsilon>0\). They match the complete actual square law by (5) and preserve unweighted, linear and cubic DC tensors, while log target tensors differ. The leading spatial profile of the effective difference \(q(u_+-u_-)\) near \(s=L\), at order \(d^{k+1/2}\), is nonzero: its Fourier transform is a nonzero constant times \(L^{-1}\sum c_j(L^2|k|^2)^j\widehat{T\chi}(k)\), where in this formula \(k\) in the spatial frequency norm denotes the Fourier vector, not the finite regularity index. The spin transform is not identically zero (unit mass of \(\chi\) and nonzero quadratic Fourier factor give a nonzero open set near zero), and the scalar polynomial is not zero by (6). Thus the leading spatial density is nonzero in \(L^1\) and TV. Analytic edge factors show that the actual \(k\)-th spectral derivative of this effective difference is \(d^{1/2}\) times a nonzero spatial \(L^1\) profile plus \(O(d^{3/2})\) in TV; it has zero endpoint value. This excludes any \(C^{k,\alpha}\) with \(\alpha>1/2\) at that endpoint. It is \(C^{k,1/2}\) and has all jets through k zero. For smooth positive \(q\), the same exact Hölder conclusion holds for the actual conditional difference before multiplication by \(q\). At simultaneous touching the other endpoint also has \(N(a)\ne0\) because \(l<\rho\) there and \(P_2(a)\ne0\); the same argument gives the exact half-integer exponent there, though one endpoint already suffices to prove the stated regularity class distinction.

The dipole version, when needed for variable conditional centroids with fixed true aggregate center, replaces \(T\) by \(\partial_1\chi\). The optical null, actual positivity and nonzero leading polynomial argument persist; the aggregate centroid remains zero because \(\int f_0=0\). The centered spin pair above directly proves selected normalized covariance ambiguity for nonnegative log-affine target weights. No per-color known-center first-vector ambiguity claim.

## 5. What this does and does not make sharp

At cross touching **no fixed finite \(C^{k,\alpha}\) Hölder regularity class alone restores the log row** in the broad independent source model with strict reserve. The above construction yields exact \(C^{k,1/2}\) physical equal-law pairs with nonzero log moment and zero derivative jets through k. For an arbitrarily fixed \(\alpha>1/2\), use the construction at index \(k+1\), which is more regular and in particular belongs to \(C^{k,\alpha}\) through the closed band (any \(\alpha\le1\)); it still has identical optical laws and nonzero log contrast. Any fixed finite Hölder/derivative norm caps with strict baseline slack are preserved by making the fixed perturbation amplitude sufficiently small. No common nonzero gap across all orders is asserted. At the joint geometry the independent smooth cubic Green alias still supplies the other missing row and fits such finite classes with finite endpoint jets and slack.

There are therefore two rigorous different half-integer statements: (i) actual log aliases can have **exact** source endpoint exponent \(k+1/2\), not just a conservative smoothness upper bound, and (ii) an equal-law pair with a fixed actual fractional regularity forces the analytic contact-jet order restriction (2). The latter's minimal possible order for an actual physical pair is **not** proved sharp here. In (6) the leading spectral polynomial can have zeros at the particular clipped frequency, so the physical divided-amplitude integral may vanish to additional orders despite a nonzero TV leading coefficient. No inference of equality between source regularity order and optical contact order is made. Actual \(C^\infty\) at one effective endpoint is qualitatively different and restores log by analytic gluing, while all-order actual TV-flat agreement at one endpoint also restores cubic at simultaneous touching by the separately reviewed clear lemma. No finite optical sampling claim, empirical source regularity assumption, noise rate, or instrument transfer follows.
