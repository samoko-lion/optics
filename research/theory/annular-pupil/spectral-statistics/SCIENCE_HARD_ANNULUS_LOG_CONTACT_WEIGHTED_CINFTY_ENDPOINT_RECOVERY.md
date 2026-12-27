# Cross-touching hard annulus: one C∞ actual spectral endpoint already identifies log

**Archival status:** independent mathematical and physical scope PASS. Restricted pairwise source-class theorem; unrestricted contact ambiguity remains established, no finite-count guarantee. The joint classifier requires the stated common admissible class and local interior perturbations.

**New separate conditional author analytic candidate, independent review required.** This is stronger than the earlier sufficient all-order-flat actual endpoint difference: one-sided infinite TV differentiability is enough at cross contact, even if the endpoint jets of the two worlds differ. The result is compatible with the accepted equality log alias, whose actual spectral coefficients are only finitely smooth through the endpoints. It does not identify log in the broad unrestricted touching class or in arbitrary fixed finite \(C^k\) source classes. No computation, finite-dose, or instrument assertion.

## 1. Same physical experiment, new source smoothness hypothesis

Use the known real normalized hard annulus \(D_1-D_\rho\), \(0<\rho<1\), \(l=(1-\rho)/2,u=(1+\rho)/2\), known normalized incident density \(q>0\) on \([L,U]\), unit efficiency, zero chromatic shift. Conditional independently color-variable unit spatial probabilities lie in one common compact support. Actual true registered square HIT/MISS field is known exactly on a nonempty open 2D pose patch. At exact cross-support contact,
\[
 U/L=u/l,\qquad t_*:=l/L=u/U>0 .
\]
Consider two admitted worlds with equal actual observation fields. Suppose their actual conditional spatial signed difference \(\Delta u_s=u_s^+-u_s^-\), multiplied by \(q(s)\), is \(C^\infty\) in total-variation measure norm on a one-sided neighborhood of **either one** endpoint \(L\) or \(U\), with its actual derivative measures extending continuously to that endpoint. A sufficient setting is \(q\) smooth on that one endpoint neighborhood and each actual conditional family TV-smooth through that endpoint. No vanishing/equality of the endpoint derivatives is imposed. The other endpoint and all other colors may be merely measurable. All derivative measures are supported in the common spatial compact set by total-variation convergence. The result is for this fixed restricted source class or any pair individually satisfying this hypothesis; it says nothing about unrelated intrinsic endpoint templates.

Under this condition we show that log-weighted incident raw first and second tensors, for weight \(\log(s/s_{\rm ref})\) with fixed positive reference unit \(s_{\rm ref}\), agree exactly. Nonnegative normalized log-affine weights then give equal selected covariance. No uniform upper bound on the infinite collection of derivative norms is needed for this exact pairwise result.

## 2. Actual cross isolation and analytic gluing through cross contact

Use the already held exact square-frequency equality and actual hidden summed-clear boundary recovery. It reconstructs the actual summed clear field for every spectral width, so subtracting the known total physical annular field isolates the actual cross field. Equal actual laws thus give \(\Delta Y_C(t)=\int q(s)C(|t|s)\Delta\Phi_s(t)ds=0\) for all real signed ray values, and \(\Delta G_0(t)=\int q(s)\Delta\Phi_s(t)ds=0\) entire, where for fixed real unit direction \(e\),
\[
 \Delta\Phi_s(t)=\int e^{-it e\cdot x}\Delta u_s(dx).
\]
This uses no separately obtained cross or clear observations. Uniform compact spatial support gives entire \(t\) and compact-complex local bounds. The derivative measures in the one-sided smoothness hypothesis give joint \(C^\infty\) dependence for real nearby \(t,s\): mixed derivatives of any finite order are integration of a bounded compact-support function (powers of \(e\cdot x\) times the exponential) against the continuous TV derivative measures. Hence on each local endpoint strip all required mixed derivatives are bounded through the endpoint.

The known partial analytic cross primitive is the one with physical derivative
\[
 C'(y)=-\frac4{\pi y}\sqrt{u^2-y^2}\sqrt{y^2-l^2}\quad(l<y<u).
\]
Continue it to the upper/lower right quadrants of \(y\) with its two roots chosen positive on the partial real interval. Domains are simply connected, the roots and pole avoid their interiors. Denote the holomorphic continuations \(C_\pm\). Their actual real boundary arithmetic average is \(C(y)\) on every positive \(y\): in the partial interval they both equal the physical value; below the lower edge they have opposite imaginary boundary derivatives starting at their common saturated value \(\rho^2\); above the upper edge opposite imaginary boundary derivatives starting at their common zero. Values are continuous through each threshold; compact real boundary intervals away from zero have bounded limits.

In the right upper/lower \(t\) quadrants put
\[
 Z_\pm(t)=\int q(s)C_\pm(ts)\Delta\Phi_s(t)ds .
\]
They are holomorphic by compact spectral bounds and continuous up to compact positive real boundary intervals (uniform bounds and dominated convergence). The actual cross equality implies \(Z_+(t)+Z_-(t)=2\Delta Y_C(t)=0\) on the real positive line. Glue \(Z_+\) above to \(-Z_-\) below. The resulting \(W(t)\) is holomorphic on the full right half-plane by the continuous matching boundary Morera argument. In particular it is analytic at the real point \(t_*\) with no hole. This uses arithmetic averaging with the same possibly complex signed-source factor, not an even-source assumption.

## 3. The half-integer clipping factor and why infinite regularity forces W to vanish

Near the lower threshold \(y=l\), on its clipped side \(y<l\), the continued upper primitive differs from the actual saturated value by
\[
 C_+(y+i0)-\rho^2=(l-y)^{3/2}R_l(y),
\]
where \(R_l\) is real-variable analytic through \(l\), possibly complex-valued. Indeed the continued derivative on this side is a square root of \(l-y\) times an analytic factor (the other root and \(1/y\) are regular), so integration from the common threshold value gives the exponent \(3/2\) times an analytic factor. At the upper clipped side \(y>u\) the analogous expression is \(C_+(y+i0)-0=(y-u)^{3/2}R_u(y)\). Neither needs a singular optical derivative to be evaluated at an inactive physical branch.

Suppose the actual TV-smooth endpoint is \(L\). For \(t=t_*-\delta\) with \(\delta>0\) small, every upper edge is still unpassed. The only clipping is \(L\le s<l/t\). Since the actual cross difference vanishes, \(W(t)\) equals just the continued-minus-physical integral on this strip. Write \(s=L+yL\delta/t\) with \(y\in[0,1]\), so \(ds=L\delta\,dy/t\) and \(l-ts=L\delta(1-y)\). Then
\[
 W(t_*-\delta)=\delta^{5/2} A_L(\delta),
\quad
 A_L(\delta)=\frac{L^{5/2}}{t_*-\delta}
 \int_0^1(1-y)^{3/2}\,q(s)\Delta\Phi_s(t_*-\delta)
          R_l((t_*-\delta)s)\,dy .
\tag{1}
\]
The formula uses the fixed integration variable \(y\) on \([0,1]\). By the joint smoothness above, the endpoint \(s=L+yL\delta/(t_*-\delta)\) stays in the smooth one-sided neighborhood and every finite derivative with respect to \(\delta\) is bounded and continuous for \(\delta\ge0\) small, except only the displayed fixed integrable factor \((1-y)^{3/2}\). Dominated differentiation therefore gives \(A_L\in C^\infty\) one-sided at \(\delta=0\).

If the smooth actual endpoint is \(U\), use \(t=t_*+\delta\), high clipped strip \(u/t<s\le U\), parameter \(s=U-yU\delta/t\). Then \(ts-u=U\delta(1-y)\) and after orienting the integral,
\[
 W(t_*+\delta)=\delta^{5/2} A_U(\delta),
\quad
 A_U(\delta)=\frac{U^{5/2}}{t_*+\delta}
 \int_0^1 (1-y)^{3/2}\,q(s)\Delta\Phi_s(t_*+\delta)
          R_u((t_*+\delta)s)\,dy .
\]
The same one-sided smoothness holds for \(A_U\). Only the regular endpoint's strip is used; the other is irrelevant.

An analytic function at \(t_*\) cannot have nonzero one-sided leading power \(m+5/2\) for any integer \(m\ge0\). Suppose the smooth amplitude \(A_L\) (or \(A_U\)) has some first nonzero Taylor derivative of order \(m\). Equation (1) would give this nonzero half-integer leading order in \(W\), contradicting the integer order of a nonzero holomorphic function. If the amplitude has no such derivative at any finite order, it is flat, and (1) makes the analytic \(W\) flat, hence identically zero near \(t_*\). Thus in either case the only possibility is \(W\equiv0\) on the right half-plane. This conclusion requires no a priori equality of actual source endpoint jets. In particular one \(C^\infty\) endpoint suffices even when there are nonzero finite differences in those jets (it is the actual cross null and gluing that forces the relevant amplitude Taylor data to vanish).

For comparison, if just \(q\Delta u_s\in C^k\) in TV one-sided, the same \(A\) is \(C^k\). Its Taylor terms of orders \(0,\ldots,k\) must all be zero, because each nonzero leading one would give the same contradictory half-integer order. This yields \(W=o(\delta^{k+5/2})\), so integer Taylor coefficients through degree \(k+2\) vanish, **not** necessarily infinite flatness. Accepted or strengthened finite-\(k\) positive log aliases may attain nonzero analytic higher orders; the finite jet constraint is not an identification proof.

## 4. Near-zero log target moments

Since \(Z_+=W=0\), use its known partial-branch continuation near small \(t\) in the upper quadrant:
\[
 C_+(y)=c_{\log}\log y+c_0+c_2 y^2+O(y^4),
 \quad c_{\log}=-4iul/\pi\ne0,\quad
 c_2=-\frac{c_{\log}}4(u^{-2}+l^{-2}).
\]
This follows from expanding the continued chord derivative and its nonzero residue at zero, with branch fixed at the physical partial interval. The singular term \([c_{\log}\log(ts_{\rm ref})+c_0]\Delta G_0(t)\) cancels exactly because \(\Delta G_0=0\) entire; positive real \(s\) gives \(\log(ts)=\log(ts_{\rm ref})+\log(s/s_{\rm ref})\) on that common branch. Uniform bounds yield
\[
 0=Z_+(t)=c_{\log}\Delta G_{\log}(t)+c_2t^2\Delta G_2(t)+O(t^4)
\]
with holomorphic remainder after log removal, \(\Delta G_{\log}=\int q\log(s/s_{\rm ref})\Delta\Phi_s(t)ds\). Conditional unit mass ensures \(\Delta G_2(0)=0\), so the known quadratic pure-optical correction cancels. Thus first/second log moment jets of \(\Delta G_{\log}\) vanish. Coordinate and diagonal rays give equality of the actual weighted raw first/second tensors and corresponding normalized central covariance.

This strengthens the separate actual endpoint TV-flat recovery to plain one-sided total-variation infinite differentiability of the effective conditional difference. It does **not** imply fixed finite \(C^k\) smoothness suffices, or an all-order norm cap gives any usable rate. The new equality Mellin syzygy construction may yield actual endpoint coefficients vanishing through arbitrarily many finite jets without being \(C^\infty\); its nonzero log contrast cannot coexist with this stronger smoothness hypothesis. No finite-photon guarantee or real optical implementation follows.
