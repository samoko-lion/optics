**New recovery-stage exact author proof, independent static PASS.** Fixed half-obstruction ρ=1/2, s uniform [1,3], known unit admitted η and d=0, true normalized target a=s³/10, broad compact positive source and selected positive-isotropy shear reserve. Two actual source worlds same total raw HIT/MISS law under one known half annular operator. No relation to quarter operator, general threshold, actual noise/dose or hardware.

# Exact cubic-target alias for the broad half-obstructed annulus

Analytic donor pending independent audit. **Fixed benchmark only:** known uniformly illuminated annular pupil, obstruction radius \(\rho=1/2\), reciprocal outer cutoff \(\lambda\in[1,3]\) with true incident law \(d\nu=d\lambda/2\), unit \(\eta\), zero known phase, one registered square and truly untagged full raw HIT/MISS means. The target is \(\tau=a=\lambda^3/10\), normalized since \(\int_1^3\lambda^3\,d\lambda/2=10\). The source conditionals are freely varying unit profiles with one compact spatial support bound and the broad strict positive density/tensor reserve. All four prior common exposed-collar conditions fail for this bracket. The pointwise local one-color ODE from the prior broad result cannot resolve this weight: its DC kernel contains \(\lambda^3\). A two-color-interval null, conditional on the same known optical operator throughout, instead **changes** the cubic target. No implication for the separate \(\rho=1/4\), \([1,3]\) benchmark, noise or instrument.

## 1. Two actual source intervals and five sufficient vector constraints

Let \(I=(9/8,11/8)\), so \(I\) and \(I/\rho=(9/4,11/4)\) are disjoint strict subintervals of \([1,3]\). On the first use \(\lambda=s\); on the second use \(\lambda=s/\rho\), both with \(s\in I\). Put \(r=|k|\), \(w=r^2\), and let \(H_c\) denote the normalized clear-circle cutoff transfer, \(C(y)=A_{1,\rho}(2y)/\pi\) the actual unequal-disc overlap including its containment and zero portions. Put
\[
 H_j=H_c(rs/\rho^j)\ (j=0,1,2), \qquad C_j=C(rs/\rho^j)\ (j=0,1).
\]
The formula \((1-\rho^2)H_{\rho}(y)=H_c(y)+\rho^2H_c(y/\rho)-2C(y)\) is for the same known annular operator at all actual colors. In values of \(y\), the four transitions are \(\rho=1/2,\ \ell=1/4,\ v=3/4,\ 1\). On \([1,3]\) the four alternative exposed collars of the prior donor would require respectively intervals with ends \((3/4,1/3),(1/2,1/12),(1/2,1/4),(1/4,1/6)\), all empty.

Let \(f(s,w),g(s,w)\) be two signed, measure-adjusted spectral amplitudes of a common spatial derivative bump, on the first and second subintervals. Their annular optical difference, apart from the common spatial multiplier and known normalization, is
\[
 \int_I (H_0+\rho^2H_1-2C_0) f+(H_1+\rho^2H_2-2C_1)g\,ds .
\]
It is enough to make the paired integrals vanish for each of the five vector functions
\[
 (H_0,0),\ (0,H_2),\ (\rho^2H_1,H_1),\ (C_0,0),\ (0,C_1).
\]
The third condition is joint cancellation at the **same effective cutoff**, not separate vanishing of the two entries. This is where the spectral overlap of the shifted subintervals is used.

## 2. Exact polynomial vector operator and the physical edge checks

Use six derivative columns \((\partial_s,\partial_s^2,\partial_s^3)\) for the first component, followed by the same three for the second. On a nonconstant transmitting/partial branch divide every row's six entries by its scalar kernel's first \(s\) derivative. This defines a rational \(5\times6\) table \(\mathcal R(s,w)\), meromorphically away from the actual edges. For the third row the common scalar derivative is \(H_1'\), leaving component factors \(\rho^2,1\). The zero-th order is not included, so physically constant branches are killed by every candidate operator.

For clarity let \(w_j=w/\rho^{2j}\). The logarithmic derivative \(R_2=K''/K'\) for a clear scalar branch is \(-w_j s/(1-w_j s^2)\). For the mixed branch begin with the known derivative \(C'(y)=-4(\pi y)^{-1}\sqrt{(v^2-y^2)(y^2-\ell^2)}\) on \(\ell<y<v\); its logarithmic derivative as an \(s\) derivative is
\[
 -1/s-\frac{w_j s}{v^2-w_j s^2}+\frac{w_j s}{w_j s^2-\ell^2}.
\]
It equals the log derivative of \(p_{c,j}(s,w)=s^{-1}\sqrt{(1-w_j s^2/\ell^2)(1-w_j s^2/v^2)}\) on an analytic continuation, differing only by an \(s\)-independent factor on each branch. The entries of orders 1,2,3 are \(1,R_2,\partial_s R_2+R_2^2\), times the row's constant component vector. Thus every entry has denominator dividing \(E^2\), where
\[
 E=s\prod_{j=0}^2(1-w_j s^2)\prod_{j=0}^1
       (1-w_j s^2/\ell^2)(1-w_j s^2/v^2).
\]
Here \(E(s,0)=s\ne0\) on I. Coincident roots of different rows do not hurt this product; they only add zero powers.

Use the signed column cofactors \(c_m=(-1)^{6+m}\det\mathcal R_{\widehat m}\), \(m=1,\ldots,6\), to define an operator on a vector of scalar functions, with coefficients
\[
 P_m(s,w)=E^{13}c_m(s,w)/w .
\]
There is no physical division by w or edge factors: \(E^{10}c_m\) is polynomial, and all these numerators have an exact factor \(w\). Indeed at \(w=0\) the three clear rows span at most the two separate first-derivative coordinate directions, and the two mixed rows add at most two further rows, so every \(5\times5\) minor vanishes at zero as a polynomial identity in \(s\). Hence \(P_m=E^3\big(E^{10}c_m/w\big)\) is a real polynomial, with at least third-order zeros at every real physical edge when \(w>0\). The signed cofactor identity annihilates the five rows wherever their branch table is regular. A row on a constant part is already killed by positive derivative order; at an edge of another row the identity extends off that edge by continuity after clearing.

**Weak edges on the actual cutoff, not unphysical model.** For fixed \(r>0\), each true overlap is \(C^1\) at its positive transitions. The function itself is bounded (and can be nonzero at a containment edge), its first derivative is bounded and approaches zero from the partial branch, and its second derivative is \(O(\delta^{-1/2})\) at distance \(\delta\) to an edge, by the square-root chord formulas. Third derivatives off edges are \(O(\delta^{-3/2})\). Integrate by parts separately along the smooth pieces against real compact smooth spectral \(b\) and take endpoint limits. Every boundary product is between \(\partial_s^i K\), \(0\le i<j\le3\), and \(\partial_s^{j-1-i}(P_m b)\), the latter vanishing to order at least \(3-(j-1-i)\); each product tends to zero, even the \(i=0\) term at a nonzero containment value. The remaining volume term is integrable with these coefficient factors. Thus no point-supported residual is present. At \(r=0\) each row is constant and needs no edge treatment. With \(P_w=(P_{1,w},P_{2,w})\) understood in the two groups of three derivative columns, the formal transpose
\[
 (f(s,w),g(s,w))=(P_{1,w}^{\,t}b,P_{2,w}^{\,t}b)
\]
annihilates all five actual vector rows in the claimed integrals at every \(r\). Both amplitudes are finite real polynomials in \(w\) with compact smooth spectral coefficients.

## 3. The true cubic target survives at \(w=0\)

Everything in this step evaluates removable polynomial coefficients, not a physical branch beyond cutoff. Near \(w=0\), multiply each clear row by \(p_j=\sqrt{1-w_j s^2}\) and each mixed row by \(p_{c,j}\), so the table rows become derivatives of the corresponding local primitives (positive derivative orders only). These row scalars are analytic and nonzero near zero on I. The clear primitive, normalized to initial slope, is \(U_j=s-w_j s^3/6+O(w^2)\). The mixed primitive limits are \(\log s\), since \(p_{c,j}(s,0)=1/s\).

Replace the third row by itself minus \(\rho^2\) times the first and minus the second, and divide that row by \(w\). At zero this gives derivatives of
\[
 -\frac{1-\rho^2}{6}\,s^3(1,-\rho^{-4}),
\]
while the other four limit vector primitives are \(s(1,0),\,s(0,1),\,(\log s)(1,0),\,(\log s)(0,1)\). The combined row transformation has determinant \(1/w\) times a nonzero analytic factor; hence these five limit jet rows are exactly the ones determining the cleared cofactor operator at zero, up to a nonzero common multiplier. The division is not applied to the physical branches and is legitimate for every minor by the polynomial step above.

The actual target row in this parametrization is \(h_*=\tfrac{s^3}{10}(1,\rho^{-3})\), with the high spectral Jacobian **already** put into \(g\). This third-power vector is independent of \(s^3(1,-\rho^{-4})\). In each component the order \(1,2,3\) derivative rows of \(s,\log s,s^3\) have determinant \(-18/s^2\ne0\). Therefore the five normalized limit jet rows with the actual target row appended give a nonzero \(6\times6\) determinant at every \(s\in I\). The expansion along the target row proves
\[
 (P_{1,0}h_{*,1}+P_{2,0}h_{*,2})(s)\ne0
\]
there: the surviving common factor is nonzero since \(E(s,0)=s\) and all primitive row scalars are nonzero. Choose a real compact smooth \(b\) supported in a sufficiently small interior subinterval of I so its pairing with that continuous function is nonzero. By formal transposition this is exactly \(\int_I h_{*,1}f(s,0)+h_{*,2}g(s,0)\,ds\).

## 4. Actual positive normalized sources and full-law consequence

Take a real smooth compact even spatial unit bump \(\chi\) inside a strict positive disk of a common centered positive compact baseline, and let \(T=\partial_1^2-\partial_2^2\). Define the Fourier representation of the conditional signed perturbation by \(\widehat{T\chi}(k)\) times \(f(\lambda,w)/(q(\lambda)\eta(\lambda))\) on the low interval and \(\rho\,g(\rho\lambda,w)/(q(\lambda)\eta(\lambda))\) on the high interval, zero elsewhere. Here \(q=1/2,\eta=1\). The factor \(\rho\) makes precisely \(ds\) in the second spectral integral. A polynomial \(w\) multiplier is a finite sum of real compact spatial Laplacians on \(T\chi\); hence every color has zero signed mass and centroid, and one small fixed positive amplitude with opposite signs preserves normalized nonnegative compact profiles. The spectrum stays positive on the entire connected bracket; the variation only is supported on two intervals.

The five annihilations give identical complete optical fields, not just equal jets; actual square HIT and true MISS agree at every pose. Only \(w^0\) affects any true second spatial moment (all higher spatial terms have derivative order at least four). The selected covariance change is a nonzero trace-free diagonal multiple of the target pairing in §3 since \(T\chi\) has second tensor \(2\,\mathrm{diag}(1,-1)\). Both positive covariance matrices share center and trace, are distinct and nonproportional. Their positive determinant-normalized roots give distinct SPD shears under the stipulated selected intrinsic-isotropy prior, using the same-world inverse pullbacks of all compact conditionals with the held support slack.

Predecessor: *Fixed annular pupil: DC observability and an exact continuum-alias operator* (local fixed-color \(V_2\subseteq\) identified \(\subseteq V_4\)); *Exact recovery of the full four-row annular span when spectral collars are exposed*. This two-interval construction needs a spectral shift overlap: it is explicitly **not** a result for \(\rho=1/4\) on the same bracket. Existing prior-art checks cover forward annular optics; no novelty or practicality claim, no code, numerical optics, run, new data or repository edit.
