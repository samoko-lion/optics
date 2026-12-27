> Independent mathematical static PASS; actual optical model and scope specified. No executed simulation or practical effect claim.

# Cubic overlap-width scaling of the positive order-two paired-interior quadrature-core alias

**New author-only analytic candidate; independent review required.** The statement concerns the previously audited exact vector construction and its amplitude cost, not the full ambiguity fiber or a sharp minimax rate. It neither changes the earlier fixed small-support witness nor predicts detector performance. No run, parameter sweep or numerical optics.

## 1. Fixed model and template

Use one known normalized quadrature-core pupil \(D_1+i\beta D_\rho\), \(\beta>0,\ 0<\rho<1\), with actual normalized OTF
\[
 H(r,s)=[H_c(rs)+c H_c(rs/\rho)]/(1+c),\quad
 c=\beta^2\rho^2,\quad \lambda=\rho^{-2}
\]
and known reciprocal cutoff density \(q\) on \([L,U]\), positive continuous, \(\int q=1\), \(0<L<U\). Zero chromatic displacement. Target \(\tau(s)=A_\tau s^3\), where \(A_\tau=(\int q s^3)^{-1}\). Incidence is at the declared normalized plane; known common achromatic upstream loss may alternatively be charged in true MISS without changing the alias. These are the same single-pupil actual untagged HIT/MISS fields, not two observed clear components.

Suppose a single paired spectral interval \(I=(a,a+\ell)\Subset(L,\rho U)\) is chosen with \(I/\rho\Subset(L,U)\) disjoint from \(I\). The established order-two weak vector annihilator gives, for \(b\in C_c^\infty(I)\), \(w=|k|^2\),
\[
 E_b=s^2 b''+5s b'+3b,\quad
 f(s,w)=\lambda[b''-w E_b],\quad
 g(s,w)=c[b''-\lambda^2w E_b].
\tag{1}
\]
Define the actual conditional multiplier \(F(s,w)=F_0(s)+wF_1(s)\) by \(f(s,w)/q(s)\) on \(I\), \(\rho g(\rho s,w)/q(s)\) on \(I/\rho\), and zero elsewhere. The \(\rho\) compensates the paired high-coordinate Jacobian. For every real \(r\ge0\),
\[
 \int_L^U q(s)H(r,s)F(s,r^2)\,ds=0,\qquad
 J_b:=\int_L^U q(s)\tau(s)F_0(s)ds
 =6A_\tau(\lambda+c\rho^{-3})\int_I s b(s)ds .
\tag{2}
\]
For self-contained dependency, the first identity follows by transposing the vector operator \(\lambda[wsD+(1-ws^2)D^2]\) in the first component and \(c[\lambda^2wsD+(1-\lambda^2ws^2)D^2]\) in the second. It annihilates the three actual rows \((H_c(rs),0),(0,H_c(rs/\rho^2)),(cH_c(rs/\rho),H_c(rs/\rho))\) using \(H_j''/H_j'=-\lambda^jws/(1-\lambda^jws^2)\) on active pieces and \(\lambda(1-ws^2)+(1-\lambda^2ws^2)=(1+\lambda)(1-\lambda ws^2)\). These are genuine weak identities since the actual clear OTF is \(C^1\), with locally integrable second derivative and zero inactive derivatives. The second identity is ordinary compact integration by parts on \(s^3\). No endpoint atoms or formal branch values beyond cutoff.

Fix any centered smooth radial nonnegative unit spatial densities \(p,\chi\) supported in radius \(P\), both independent of \(\ell\). Assume \(p\ge p_*>0\) on a closed neighborhood of \(\operatorname{supp}\chi\); its common per-axis variance is \(0<\mu<\infty\). Fix \(R>0\), \(p_R(x)=R^{-2}p(x/R)\), \(\chi_R(x)=R^{-2}\chi(x/R)\). Let \(T=\partial_1^2-\partial_2^2\), \(K_0=\|T\chi\|_\infty\), \(K_1=\|(-\Delta)T\chi\|_\infty\). This is a fixed positive compact spatial reserve; no spatial resolution or support increase as \(\ell\downarrow0\). The template consists of the two physical conditional densities
\[
 u_\pm(s,x)=p_R(x)\pm\alpha R^2\,[F_0(s)T\chi_R(x)+F_1(s)(-\Delta)T\chi_R(x)]
\tag{3}
\]
for a real amplitude \(\alpha\), whenever both are nonnegative. They are unit and centered by compact differentiation. The incident selected covariance tensors are
\[
 \Sigma_\pm=R^2[\mu I\pm2\alpha J_b\operatorname{diag}(1,-1)] .
\tag{4}
\]
They have identical full optical intensity and ordinary square HIT/MISS laws at all poses by (2) and Fourier uniqueness. Define their absolute relative axis covariance contrast at common trace as
\[
 C_b=\frac{|(\Sigma_+)_{11}-(\Sigma_-)_{11}|}
             {\operatorname{tr}\Sigma_+}
     =\frac{2|\alpha J_b|}{\mu}.
\tag{5}
\]
Only the \(F_0\) term contributes in (4); the fourth derivative of a quadratic test vanishes. Individual color profiles need not be radial.

## 2. Uniform positive amplitude and cubic lower scaling

Choose once a nonzero, even, nonnegative \(\varphi\in C_c^\infty((-1/2,1/2))\). Write \(M_j=\|\varphi^{(j)}\|_\infty\) for \(j=0,1,2\), \(m_\varphi=\int\varphi>0\). If \(s_I=a+\ell/2\), choose the scaled auxiliary
\[
 b_\ell(s)=\ell^2\varphi((s-s_I)/\ell).
\tag{6}
\]
Thus \(|b_\ell''|\le M_2,\ |b_\ell'|\le\ell M_1,\ |b_\ell|\le\ell^2 M_0\), so for any fixed \(\ell\le \bar\ell\) the \(E_b\) norm is at most \(E_*:=U^2M_2+5U\bar\ell M_1+3\bar\ell^2M_0\). If \(q_-\) is any positive common lower bound on the two supports, (1) gives
\[
 \|F_0\|_\infty\le D_0=q_-^{-1}\max(\lambda,\rho c)M_2,
\quad
 \|F_1\|_\infty\le D_1=q_-^{-1}\max(\lambda,\rho c\lambda^2)E_* .
\]
The spatial scaling in (3) bounds the total signed part by \(R^{-2}\alpha(D_0K_0+R^{-2}D_1K_1)\). Choose a fixed \(\alpha_0>0\) satisfying
\[
 \alpha_0(D_0K_0+R^{-2}D_1K_1)\le p_*/2 .
\tag{7}
\]
The two actual densities (3) with (6) remain positive on the signed support, are nonnegative elsewhere and are normalized at every color, uniformly in the paired interval and as its width tends to zero. Smoothness in \(x\) holds throughout; in \(s\), measurability/continuity appropriate to \(q^{-1}\) is enough, not an additional all-order uniform smoothness prior. The fixed normalized \(q\) bounds suffice for this construction; no bound on derivatives of \(q\) is used.

Evenness of \(\varphi\) yields \(\int_I s b_\ell(s)ds=s_I m_\varphi\ell^3\). Hence these explicit actual positive pairs have the **exact relative contrast**
\[
 C_{b_\ell}
 =\frac{12\alpha_0 A_\tau(\lambda+c\rho^{-3})s_I m_\varphi}{\mu}
       \ell^3 .
\tag{8}
\]
All factors outside \(\ell^3\) have fixed positive lower bounds if the geometry, incident density and spatial reserve satisfy the specified compact guards. In particular no \(\ell\)-dependent spatial smoothing, widening of support, or positivity credit from very high spatial derivatives is needed.

If a true physical normalized stretch is also desired under selected aggregate intrinsic covariance isotropy, use for each world the determinant-one diagonal square-root normalization of (4), then pull back each conditional family by this one stretch. With \(\delta=2\alpha_0 |J_b|/\mu=C_{b_\ell}\), the stretch norm is \(((1+\delta)/(1-\delta))^{1/4}\), and the signed reduced-shear separation equals \(2\delta/(1+\sqrt{1-\delta^2})\), at least \(C_{b_\ell}\). A fixed extra decrease of \(\alpha_0\) ensures \(0\le\delta\le\delta_*<1\) and preserves any predeclared strict intrinsic support slack larger than \(RP\), uniformly since the right side of (8) is bounded. The selected intrinsic covariance becomes the same scalar identity in both worlds. This is the aggregate-isotropy interpretation only, not individual radiality or a prescribed prior excluding roundness.

## 3. Matching cubic upper for this template, even allowing positivity cancellations

The cubic width dependence is not merely a loose derivative-triangle estimate for this particular order-two spin template. Keep the same fixed compact spatial support and positive trace baseline, but now allow arbitrary \(b\in C_c^\infty(I)\) (including sign changes) and arbitrary \(\alpha\) for which the actual normalized pair (3) is nonnegative. Its per-color axis second-moment contrast on the low interval is exactly
\[
 \int x_1^2(u_+-u_-)(s,x)dx=4\alpha R^2\lambda\, b''(s)/q(s).
\tag{9}
\]
The higher derivative may cancel pointwise with the low derivative in the density, but cannot change (9). Since both actual laws are unit and supported in radius \(RP\), each noncentral axis moment lies in \([0,R^2P^2]\). If \(q_+\) bounds \(q\) on \(I\), then
\[
 \|\alpha b''\|_\infty\le q_+P^2/(4\lambda).
\tag{10}
\]
This necessary bound uses actual positivity/normalization, not separate positivity of either spin term.

Let \(B=\|\alpha b''\|_\infty\). Both \(b,b'\) vanish at each boundary of \(I\). Twice integrating from either endpoint yields
\[
 |\alpha b(s)|\le \tfrac{B}{2}
       \min\{(s-a)^2,(a+\ell-s)^2\}.
\]
Integrating its right side over the interval gives \(B\ell^3/24\): twice integrate \(u^2\) on \([0,\ell/2]\) and multiply by \(B/2\). Consequently \(|\int_I s\alpha b|\le U B\ell^3/24\). Equations (2), (5), (10) give an exact upper
\[
 C_b\le
 \frac{A_\tau(\lambda+c\rho^{-3})\,U\,q_+\,P^2}
      {8\lambda\mu}\ell^3 .
\tag{11}
\]
Thus the template admits \(C_b\asymp \ell^3\) with explicit fixed bounds under these guards. The result only upper-bounds this one paired-interior compact-auxiliary template; it is **not** an upper bound on the unrestricted shear/covariance ambiguity width of the physical experiment. Multiple independently supported perturbations, noncompact-in-spectrum auxiliaries, boundary Green-concomitant aliases at contact, and other source variations are not covered by (11). In particular the distinct exact touching alias, which can have nonzero gap at zero overlap, is no contradiction.

## 4. Relating the interval to the actual cutoff overlap

Given strict positive overlap \(e=\rho U-L>0\), an explicit interior choice is \(h=\frac14\min(e,(1-\rho)L)\), \(I=(L+h,L+3h)\), so \(\ell=2h\). The low interval is compactly interior to \((L,\rho U)\), as \(3h<e\); the high mapped interval is inside \((L,U)\). For disjointness, \(\rho(L+3h)\le L+3h-(1-\rho)L<L+h\) because \(2h<(1-\rho)L\). Hence (8) supplies an actual pair with relative contrast at least a fixed multiple of
\[
 \min(\rho U-L,(1-\rho)L)^3
\]
when the other positive factors and spatial margins are uniformly guarded. For example, on a compact set \(0<L_0\le L<U\le U_0\), \(0<\rho_-\le\rho\le\rho_+<1\), fixed \(\beta>0\), \(0<q_-\le q\le q_+<\infty\), a fixed spatial reserve and scale, the admissible common \(\bar\ell=U_0\) and (7) give uniform lower constants. The target normalization \(U_0^{-3}\le A_\tau\le L_0^{-3}\), center \(s_I\ge L_0\), and positive bounded \(\lambda,c\) provide the remaining guards. No uniform claim as \(\rho\to0,1\), \(\beta\to0\), disappearing spectral support/positive reserve, or shrinking physical source scale. This is exact output-law ambiguity, not a statement about statistical rates, a smallest feasible mask, or a realized optical instrument.
