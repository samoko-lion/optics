**Stage v136: independent generic mathematical audit PASS; no optical target application.**

# Distributional PDE violation as a continuous L¹ separator

Generic functional-analysis lemma, 2026-12-24. No optical, statistical or target-membership application.

Let \(\Omega\subset\mathbb R^d\) be open and \(E=L^1(\Omega,w\,dx)\), where w is positive and has a positive essential lower bound on every compact subset of \(\Omega\). The unweighted case is w=1. Let \(P=\sum_{|\alpha|\le k} a_\alpha(x)\partial^\alpha\) be a scalar linear differential operator with smooth coefficients. Use the real distributional pairing (or the complex bilinear transpose convention). Define
\[
 \mathcal K=\{u\in E:Pu=0\ \text{in }\mathcal D'(\Omega)\}.
\]
Since \(E\subset L^1_{\rm loc}\), distributional P is defined. For every \(\varphi\in C_c^\infty(\Omega)\), its formal transpose \(\psi=P^{\rm t}\varphi=\sum_\alpha(-1)^{|\alpha|}\partial^\alpha(a_\alpha\varphi)\) is smooth compactly supported. The scalar functional
\[
 \ell_\varphi(u)=\langle Pu,\varphi\rangle
                 =\int_\Omega u(x)\psi(x)\,dx
\]
is continuous on E with
\[
 |\ell_\varphi(u)|\le \|u\|_E
       \left\|\frac{\psi}{w}\right\|_\infty .
\]
The latter essential supremum is finite by the local positive weight bound; for unweighted L¹ it is simply \(\|\psi\|_\infty\). Hence \(\mathcal K\), the intersection of these functional kernels, is closed. The same construction works for a normed ambient space continuously embedding into local L¹, using a local norm bound \(\|u\|_{L^1(K)}\le C_K\|u\|_E\) on the compact support of \(\psi\), with functional norm bounded by \(C_K\|\psi\|_\infty\).

Suppose a row \(r\in E\) violates the PDE, \(Pr\ne0\) as a distribution. By the definition of nonzero distribution there exists a compact smooth \(\varphi\) with \(\langle Pr,\varphi\rangle\ne0\). Then \(\ell_\varphi\) is a nonzero separating continuous linear functional, annihilating \(\mathcal K\). In particular, for any subspace \(V\subseteq\mathcal K\),
\[
 \boxed{\quad
     \inf_{v\in V}\|r-v\|_E
     \ \ge\
     \frac{|\langle Pr,\varphi\rangle|}
          {\|P^{\rm t}\varphi/w\|_\infty}>0 .
 \quad}
\]
Indeed apply the norm inequality to r−v; the denominator is strictly positive because the numerator is nonzero. This proves strict exclusion even from the ambient closure of V. The construction is an explicit witness formula once a witnessing test is chosen; nonzero distribution alone guarantees such a test and a positive distance, but gives neither an evaluated margin nor equality to the actual distance. If r is merely locally integrable and not in E, the distributional test still exists, but an ambient E distance bound as an element of E is not asserted.

**Quotient guard.** If comparison is modulo a nuisance subspace \(N\subseteq E\), the SAME conclusion for \(\inf_{v\in V,n\in N}\|r-v-n\|_E\) (equivalently quotient distance when N is closed) requires \(\ell_\varphi|_N=0\) as well. Sufficiently, \(N\subseteq\ker P\); more generally the chosen test must pair to zero with every Pn. Then continuity also annihilates the nuisance closure and the functional descends to \(E/\overline N\) with the same norm bound, so the displayed lower survives. Without this condition, a raw-row PDE violation may be canceled by a nuisance representative and is not by itself a separator in the quotient. No further claim.
