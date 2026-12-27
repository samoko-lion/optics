**Stage v134: independent generic mathematical audit PASS; no claimed optical common complex bound.**

# Banach-valued analytic continuation: a sufficient condition for Taylor coefficient extraction

Author generic analysis lemma, 2026-12-24. No optical/statistical transfer or manuscript implication. This is a standard scalar-normal-family argument with norming functionals; it avoids assuming a Montel theorem for bounded infinite-dimensional Banach-valued families.

**Proposition.** Let X be a complex Banach space, \(D_r=\{z\in\mathbb C:|z|<r\}\), and \(f_n:D_r\to X\) norm-holomorphic. Suppose that for each \(R<r\),
\[
                \sup_n\sup_{|z|\le R}\|f_n(z)\|_X <\infty .
\]
In particular a common bound on the whole complex disk suffices. Assume the restrictions to some closed positive-length real interval \(I=[a,b]\subset(0,r)\) are Cauchy in Bochner \(L^1(I;X)\). Then \(f_n\) is Cauchy in X-norm uniformly on each compact subset of \(D_r\), converges locally uniformly to a norm-holomorphic X-valued limit f, and its Taylor coefficients at zero converge in X norm to those of f, for every fixed order. This includes the constant and first derivative, and also the second derivative if “first two” refers to the first two nonconstant coefficients. Mere convergence of real values without the common complex holomorphic bound is not asserted to suffice.

**Proof.** Suppose the locally uniform Cauchy assertion fails. There are a compact set \(K\subset D_r\), a fixed \(\epsilon>0\), indices \(n_k,m_k\to\infty\) and \(z_k\in K\) with
\(\|f_{n_k}(z_k)-f_{m_k}(z_k)\|_X\ge\epsilon\).
By complex Hahn–Banach choose \(\ell_k\in X^*\), \(\|\ell_k\|\le1\), so that
\[
 |\ell_k(f_{n_k}(z_k)-f_{m_k}(z_k))|\ge\epsilon/2 .
\]
Consider the SCALAR holomorphic functions \(u_k(z)=\ell_k(f_{n_k}(z)-f_{m_k}(z))\). The assumed common local bounds make this a locally bounded scalar family. Scalar Montel gives a subsequence converging uniformly on all compact subsets of the disk to a holomorphic u. Moreover
\[
 \int_I |u_k(t)|\,dt
       \le\| f_{n_k}-f_{m_k}\|_{L^1(I;X)}\ \longrightarrow\ 0 .
\]
Uniform convergence on I implies \(\int_I|u|=0\), so by continuity u vanishes at every point of I. The scalar identity theorem on the connected disk gives \(u\equiv0\). But the same subsequence converges uniformly on K, contradicting \(|u_k(z_k)|\ge\epsilon/2\). This proves the norm locally uniform Cauchy property without claiming compactness of bounded balls in X.

Completeness gives the locally uniform limit f; the usual Banach-valued Cauchy formula (or uniform limit theorem, proved using that formula) shows f is norm-holomorphic. For a fixed \(0<R<r\) and integer \(j\ge0\), linearity of the Banach-valued contour integral and the Cauchy formula give
\[
 \left\|\frac{f_n^{(j)}(0)-f^{(j)}(0)}{j!}\right\|_X
 \le R^{-j}\sup_{|z|=R}\|f_n(z)-f(z)\|_X\ \longrightarrow\ 0 .
\]
This is the desired extraction. The analytic limit restricts to the original \(L^1\) limit on I, if one was specified, by uniqueness of the \(L^1\) limit. No quantitative continuation rate is inferred from the local bounds. In particular one need not assume finite dimensionality or a Banach-valued Montel compactness theorem; the interval Cauchy information is essential to this proof. This is generic functional analysis, with no claim that any particular optical observation span has the requisite uniform complex bounds. No execution.
