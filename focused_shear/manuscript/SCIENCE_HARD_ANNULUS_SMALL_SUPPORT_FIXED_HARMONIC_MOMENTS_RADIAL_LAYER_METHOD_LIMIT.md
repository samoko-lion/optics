# Small-support exact-fiber bounds for every fixed harmonic moment; precise lower radial-layer limitation

**Archive v126 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**New scoped extension of the accepted actual shared-clear small-support covariance argument.** Every fixed pure homogeneous harmonic moment has the same positive shrinking-support relative ambiguity exponent as the reviewed centroid/spin/trace cap, without spectral regularity or morphology rank. A trace-weighted harmonic moment of higher degree has the same bound if its lower same-angular-mode conditional moment differences vanish identically a.e. in color (unit conditional flux already supplies this for the ordinary raw trace). For arbitrary higher radial layers, lower-degree mixed color moments genuinely enter the exact Taylor hierarchy; they are not eliminated by known leading harmonic bounds. We prove a precise finite-row cancellation obstruction, not an actual optical full-law alias, a general impossibility or a theorem for all polynomial moments. The central covariance theorem remains the main complete low-order result. No tests.

## 1. Actual calibrated model and fixed comparison quantities

Use exactly the same accepted fixed normalized hard-annulus \(\rho=\sqrt2-1,\ c=1/\rho\), groups \(B_1=[1,c], B_2=[c^2,c^3]\), \(U=B_1\cup B_2,\ S=c^3\), positive continuous known incident q on \([1,S]\), unit gain, known zero chromatic shift, fixed registered square. Actual union HIT, other HIT and pooled true MISS. Conditional source distributions are genuinely nonnegative unit spatial measures supported on common compact ball \(K_R=\{|X|\le R\}\), independently measurable across s. Compare two worlds with exactly equal actual full union mean field on a nonempty open two-dimensional pose patch; then the established whole clipped clear-sum difference is zero. These exact components are derived from one physical field, not extra measurements.

Vary only the upper compact spatial source radius R with fixed known operator and spectrum, in the same calibrated dimensionless coordinates (reciprocal cutoff minimum one; Fourier convention \(e^{-it e\cdot X}\)). Write \(0<R\le S\), \(\varepsilon=R/S\), \(Q_U=\int_Uq\), known true prewindow group mass \(m_i=\int_{B_i}q>0\). Signed effective difference \(M(s)=q(s)(\mu_s^+-\mu_s^-)\) has zero per-color mass and TV norm ≤2q(s). The actual selected group probability worlds are \(P_i^\pm=m_i^{-1}\int_{B_i}q(s)\mu_s^\pm ds\). No additional spectral weighting within group, captured-mass normalization or source smoothness assumption.

This note uses the dual-reviewed actual clear same-source spin hierarchy and explicit small-support raw spin/centroid/trace covariance proof, especially
\(\texttt{optics\_hard\_annulus\_exceptional\_contact\_actual\_clear\_same\_source\_odd\_spin\_hierarchy\_explicit\_small\_support\_power\_ambiguity\_upper\_20261224.md}\)
and
\(\texttt{optics\_hard\_annulus\_exceptional\_contact\_actual\_clear\_same\_source\_small\_support\_power\_centroid\_trace\_and\_full\_central\_covariance\_ambiguity\_20261224.md}\).
The polynomial approximation and its quantitative constants are unchanged; the extension below is the exact leading-angular-layer interpretation and its conditional generalization.

## 2. All angular radial-layer coefficients of a single true source

For fixed nonnegative integer m select angular mode m with the accepted bounded weak/product-measure projection \(\mathcal P_m=(2\pi)^{-1}\int e^{im\theta}(R_\theta)_\#d\theta\), so \(\|\mathcal P_mM(s)\|_{\rm TV}\le2q(s)\), support within \(K_R\). For real signed M the negative harmonic spatial moments are conjugates of the positive ones; no separate sign bound required. At the first-coordinate ray, the Fourier mode is
\[
 E_m(s,t)=\widehat{\mathcal P_mM(s)}(te_1)
 =\sum_{j\ge0} c_{m,j}(s)t^{m+2j}
\tag{1}
\]
entire. Let \(Z_-=X_1-iX_2,\ Z_+=X_1+iX_2\). Define layered raw moment functions
\[
d_{m,j}(s)=\int |X|^{2j}Z_-^m\,dM(s),\qquad D=m+2j .
\tag{2}
\]
The exact Fourier coefficient is
\[
\boxed{c_{m,j}(s)=
\frac{(-i)^{m+2j}}{2^{m+2j}(m+2j)!}
\binom{m+2j}{j}\,d_{m,j}(s).}
\tag{3}
\]
To check (3), on ray \(te_\phi\), \(k\cdot X=\tfrac t2(e^{i\phi}Z_-+e^{-i\phi}Z_+)\). In the degree-D exponential term, the angular power \(e^{im\phi}\) occurs only for \(p=m+j\) factors of \(e^{i\phi}Z_-\) and \(j\) of its opposite, since \(p+j=D,\ p-j=m\). Their binomial coefficient is \(\binom{D}{j}\), spatial factor \(Z_-^{m+j}Z_+^j=|X|^{2j}Z_-^m\). No further numerical scale. The same result applies to m=0 trace layers with p=j. Angular parity forces exactly the powers m modulo two, and derivative bounds give
\[
|c_{m,j}(s)|\le\frac{2q(s)R^{m+2j}}{(m+2j)!},\qquad
|d_{m,j}(s)|\le 2q(s)R^{m+2j}.
\tag{4}
\]
The first bound uses the TV norm of the projected compact measure, not direct estimation of the binomial ratio and not a positive measure assumption after projection. Uniform compact support/q domination permits Fourier Taylor coefficient integration in the actual optical relation.

For every fixed m, the actual fully active clear-sum identity along this ray is
\[
0=\int_U\left[(1+\rho^2)+\sum_{\ell\ge0}b_\ell (st)^{2\ell+1}\right]E_m(s,t)\,ds ,
\tag{5}
\]
where \(P'(y)=-(4/\pi)\sqrt{1-y^2}, P(0)=1\), odd coefficients \(p_\ell=-(4/\pi)(-1)^\ell\binom{1/2}{\ell}/(2\ell+1)\), \(b_\ell=p_\ell(1+\rho^{1-2\ell})\ne0\) as previously verified. Both clear scales multiply the **same** \(E_m(s,t)\) from actual same-source morphology. The angular projector is a mathematical rotation averaging on the radial known kernel, not another observed field. Actual fully active real equality extends to the central analytic germ by compactness and holomorphic uniqueness.

The constant clear term in (5) has t parity \(m\bmod2\), the odd clear terms times (1) have opposite parity. This holds even after discarding any number of initial absent same-mode terms since their order increments by two. Thus no coefficient mixing between those families, and
\[
\int_U c_{m,j}=0\quad(j\ge0),\qquad
\sum_{j=0}^{N} b_{N-j}\int_U s^{2(N-j)+1}c_{m,j}(s)\,ds=0
\quad(N\ge0).
\tag{6}
\]
The first equations are unweighted union rows; the second are actual color/spatial mixed rows, not pure odd color moments of every layer.

## 3. Leading same-angular-layer theorem

Fix any \(j_0\ge0\) and let \(D=m+2j_0\ge1\). Impose the following **conditional extra premise if \(j_0>0\)**:
\[
d_{m,j}(s)=0\quad\text{for every }0\le j<j_0,\quad q(s)ds\text{-a.e. on U}.
\tag{7}
\]
In words, the two actual worlds have identical lower raw moments of that angular mode at each actual color in the union. This is stronger than equal integrated group or union moments. For the pure harmonic case \(m\ge1,j_0=0\) premise (7) is empty; for the ordinary raw trace \(m=0,j_0=1\) it is automatic because \(d_{0,0}\) is the difference of two unit-normalized conditional masses times q. In general it is an extra real source prior/pairwise assumption.

By (3), (7) causes the series to start \(E_m(s,t)=t^D\sum_{\ell\ge0}c_{m,j_0+\ell}(s)t^{2\ell}\). Reindex \(e_\ell=c_{m,j_0+\ell}\). The leading coefficient is a fixed nonzero complex multiple of \(d_{m,j_0}\), with conversion magnitude
\[
\Lambda_{m,j_0}=\frac{2^DD!}{\binom{D}{j_0}},
\qquad |d_{m,j_0}|=\Lambda_{m,j_0}|e_0|.
\tag{8}
\]
Note \(D\equiv m\bmod2\), so the two Taylor parity families remain separated just as in (6). For N≥0, only j≥j0 contribute to original row index \(N+j_0\), giving identical hierarchy in e:
\[
\int_U e_\ell=0,\quad \sum_{\ell=0}^N b_{N-\ell}\int_U s^{2(N-\ell)+1}e_\ell=0 .
\tag{9}
\]
In particular \(\int_U d_{m,j_0}=\int_U s\,d_{m,j_0}=0\). The explicit known coefficient ratio \(|b_{N-\ell}/b_N|\le7^\ell\), and (4), imply for all N≥1
\[
R^{-D}\left|\int_U s^{2N+1}d_{m,j_0}(s)ds\right|
\le 2\Lambda_{m,j_0} Q_U S^{2N+1} C_{7,D}\varepsilon^2,\quad
C_{7,D}=\sum_{\ell=1}^\infty\frac{7^\ell}{(D+2\ell)!}<\infty .
\tag{10}
\]
This is exactly the finite-mode moment argument but with arbitrary fixed homogeneous degree and its correct leading factor; it uses no derivative norms in s.

Invoke the same reviewed odd spectral polynomial approximation \(L_{J,i}\) (real degree≤\(4J+1\)). To pin constants, \(\lambda=S^{-2}, y_-=c^{-4},y_+=c^{-2},g=(y_+-y_-)/2>0,\ \kappa=\min\{2g^2,-\log(1-\lambda)\}>0,\ C_{\rm app}=1+\lambda^{-1}\). On U it obeys
\[
\|1_{B_i}-L_{J,i}\|_{\infty,U}\le C_{\rm app}e^{-\kappa J},\qquad
L_{J,i}(s)=\sum_N\beta_Ns^{2N+1},\quad
\sum_N|\beta_N|S^{2N+1}\le2\,6^J .
\]
These are the actual earlier binomial gap indicator × truncated inverse-square-root polynomials, not a new approximation premise. Subtract L inside the group moment integral, use the zero s row and (10) on N≥1, with \(|d_{m,j_0}(s)|\le2qR^D\). With actual prewindow mass m_i,
\[
\frac{\left|\int |X|^{2j_0}Z_-^m(dP_i^+-dP_i^-)\right|}{R^D}
\le A_i e^{-\kappa J}+B_{m,j_0,i}\varepsilon^2 6^J,\quad
A_i=\frac{2Q_UC_{\rm app}}{m_i},\quad
B_{m,j_0,i}=\frac{4\Lambda_{m,j_0}Q_U C_{7,D}}{m_i}.
\tag{11}
\]
Choose the same deterministic degree \(J=\lfloor2\log(1/\varepsilon)/(\kappa+\log6)\rfloor\), valid for \(0<\varepsilon\le1\), and common positive exponent \(\beta=2\kappa/(\kappa+\log6)\). Then
\[
\boxed{
\left|\Delta\int |X|^{2j_0}(X_1-iX_2)^m\,dP_i\right|
\le (A_i e^\kappa+B_{m,j_0,i})\,R^D\varepsilon^\beta ,
\quad D=m+2j_0\ge1 .
}
\tag{12}
\]
It may be intersected with the elementary \(2R^D\) diameter. Every integer m,j0 is fixed for a given assertion; \(\Lambda_{m,j_0},C_{7,D}\), and hence constants may depend on them, not on R or individual worlds. No simultaneous uniform guarantee over unbounded degrees is asserted. Proof is uniform over all actual full-equal pairs with the chosen (7). For pure harmonic (j0=0) there is no condition beyond the original actual broad compact model. A real homogeneous harmonic polynomial of degree m≥1 is a linear combination of \(Z_-^m,Z_+^m\) (in complex coordinates \(\Delta=4\partial_{Z_-}\partial_{Z_+}\)); conjugation and triangle inequality extend (12) to every fixed such harmonic. Thus these pure harmonic moments have **relative ambiguity \(o(R^m)\)** in the actual shrinking-support regime. The raw trace is the separately automatic zero-flux case m=0,j0=1. The m=0,j0=0 mass difference is zero already. No assertion for all nonhomogeneous polynomials optimized to a higher-degree normalization.

## 4. Exact lower-layer leakage and finite-row cancellation limitation

Without (7), the leading harmonic proof cannot be applied verbatim to a higher radial layer. To expose the obstruction precisely, fix m and consider target \(j_0>0\). The actual hierarchy row (6) with index \(N+j_0\) includes
\[
 b_N\int_U s^{2N+1}c_{m,j_0}
 =-\sum_{j<j_0} b_{N+j_0-j}
     \int_U s^{2(N+j_0-j)+1}c_{m,j}
   -\sum_{j>j_0}^{N+j_0} b_{N+j_0-j}
     \int_U s^{2(N+j_0-j)+1}c_{m,j}.
\tag{13}
\]
Here the first sum is lower spatial degree \(m+2j<D\) with *different actual spectral powers*, the second higher spatial degree as in prior debit. After dividing by \(R^D\), the lower normalization differs by \(R^{-2(j_0-j)}\). Unlike higher terms, these terms need not be a small leakage simply from compact spatial support.

Already for the first higher layer \(j_0=1\), the N=0 instance is
\[
 b_0\int_U s\,c_{m,1}=-b_1\int_U s^3c_{m,0}.
\tag{14}
\]
The leading harmonic hierarchy (6) bounds the right side only at the **same natural higher-layer order \(R^{m+2}\)** via this very identity: \(|\int s^3 c_{m,0}|\le |b_0/b_1|\,2 R^{m+2}\int_Uq(s)s\,ds/(m+2)!\). It does not imply this lower-layer color row is \(o(R^{m+2})\). Nor does the leading small-support power for the *integrated selected group* harmonic moment supply a smaller mixed color moment under s³. Thus after normalizing a first higher trace layer by \(R^{m+2}\), a genuine \(O(1)\) term remains in this proof method. Higher j0 can encounter several such lower moment terms. This issue is distinct from even/odd parity separation, which already holds exactly.

There is also a precise finite-row algebraic obstruction to simply subtracting the lower source moment by a finite combination of central hierarchy equations. Regard the per-layer spectral moment fields in (6) as separate unknown rows, with no extra same-color lower-moment relation. Any finite linear combination of the odd-clear Taylor rows, say coefficients \(\alpha_N\) finitely supported in N, has for the leading \(c_{m,0}(s)\) the spectral test polynomial
\[
L_{\rm low}(s)=\sum_N \alpha_N b_N s^{2N+1}.
\]
Adding any finite combination of the constant-kernel rows \(\int_U c_{m,j}=0\) can only add a constant to this particular lower-mode test. Since \(b_N\ne0\), distinct odd powers and constant linearly independent on any nonempty interval, an identically zero \(c_{m,0}\) test forces every \(\alpha_N=0\) and that constant zero. Thus if the lower angular layer is freely unknown, **no nontrivial finite exact combination of these odd-clear rows plus constant rows by itself isolates a pure nonconstant color test of a higher layer while killing the leading layer**. For m=0 the first layer c_{0,0} is known zero by flux; start the same argument from c_{0,1} if that is the lowest freely unknown layer. This is only a statement about this finite central row system, not a proof that physical moments can be varied independently, or that some infinite approximate dual using the full source constraints cannot work.

Every homogeneous spatial monomial in the two real coordinates decomposes into trace-weighted harmonics: complex monomial \(Z_-^pZ_+^q=|X|^{2\min(p,q)}Z_{\pm}^{|p-q|}\). Thus the pure harmonic conclusions cannot be silently promoted to all homogeneous raw moments of degree D; they cover the top angular component, and higher trace-weighted components only under the appropriate lower same-mode premise (or a future independent complete argument). The known degree-two case is special: the only lower trace layer for m=0 is flux, which genuinely vanishes per color. This is why all centroid, raw spin, raw trace, and centered covariance are already controlled without extra color morphology prior. Beyond that, the unresolved issue is actual global shared-source constraints or a stronger dual controlling lower mixed color moments; an exact optical alias or broad impossibility has **not** been shown.

## 5. Scope

For pure harmonic fixed m≥1 the relative exact-fiber ambiguity \(o(R^m)\) is uniform over the actual broad compact unit conditional class as R→0; for higher layers with (7) the same conclusion holds under the explicitly stronger same-color lower moment guard. The proof does not rely on spectral polynomial morphology, endpoint derivatives, finite spatial rank, or separate pupil measurements. Fixed operator and true spectral masses throughout. No fixed-R exact identification, generic shape inference/all polynomial moments, actual positive full-law counterexample, sharper necessary exponent, noisy statistical rate or device claim. Independent review requested for exact binomial Fourier coefficient, D parity/reindexing, conditional lower-moment guard, hierarchy leakage and finite-row distinction. No execution.
