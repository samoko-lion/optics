# Necessary W₁ Hölder exponent ceiling for finite common-point spectral atoms

Short deterministic bound, 2026-12-24. A separate obstruction to increasing an arbitrary global Hölder exponent in the held finite spectral-atom common-point class; not an achieved exponent, sharp inverse modulus, finite noisy/statistical lower, covariance or optical execution.

## Same fixed admitted family and normalized shrinking pairs

Keep the known normalized centered clear-Airy or hard-annular square-capture model, true unit incident mass, positive known spectral bracket \(0<L<S<\infty\), bounded spatial support and any one admissible common point \(x_0\) (we hold it fixed in both worlds). The spectral law may be any true probability with at most N atoms, including collision limits/fewer atoms; it is not an additionally fixed known spectrum. The same fixed deterministic pose set can be any finite set of actual line positions, or an entire bounded line interval, with the known operator and zero chromatic shift. For purposes of this obstruction the same bound holds uniformly on its compact pose closure.

Put \(m=2N-1\) (N≥1). Choose fixed \(s_*\in(L,S)\) and a fixed compact interior spectral interval containing all \(s_j=s_*+jh\) for \(j=0,\ldots,m\) as \(h\downarrow0\), choosing h small enough. Define two normalized positive spectral probabilities
\[
 \nu^+_h=2^{-(m-1)}\!\!\sum_{\substack{0\le j\le m\\j\ {\rm even}}}
                {m\choose j}\delta_{s_*+jh},\qquad
 \nu^-_h=2^{-(m-1)}\!\!\sum_{\substack{0\le j\le m\\j\ {\rm odd}}}
                {m\choose j}\delta_{s_*+jh}.
\]
Since \(m\) is odd, each parity class has exactly N nodes; the binomial sums over either parity equal \(2^{m-1}\) for m≥1. Hence these are actual probabilities with positive weights and at most N spectral atoms, same total mass exactly one. Their joint laws are \(\mu^\pm_h=\nu^\pm_h\otimes\delta_{x_0}\), distinct for h>0. Both converge to \(\delta_{s_*}\otimes\delta_{x_0}\), an admissible common-point collision limit.

## Exact W₁ gap

Use Euclidean W₁ on joint (s,x) coordinates. Since every atom has the same \(x_0\) in both laws, the transport cost is precisely the 1D spectral cost \(|s-s'|\). The one-dimensional W₁ formula is the integral of the absolute difference of the cumulative probabilities. For \(s_k\le s<s_{k+1}\), \(0\le k\le m-1\), that cumulative difference equals
\[
 2^{-(m-1)}\sum_{j=0}^{k}(-1)^j{m\choose j}
     =2^{-(m-1)}(-1)^k{m-1\choose k}.
\]
The identity follows by Pascal expansion and cancellation of adjacent terms. It is zero outside the span of nodes, since the total masses agree. Therefore the exact joint gap is
\[
 W_1(\mu^+_h,\mu^-_h)
    =h\,2^{-(m-1)}\sum_{k=0}^{m-1}{m-1\choose k}
    = h .
\tag{1}
\]
A fixed equivalent scaling of the spectral ground coordinate merely multiplies this by a fixed factor; (1) uses the stated coordinate cost.

## Actual means: cancellation to order \(2N-1\)

Write \(F_p(s)=K_p(s,x_0)\) for the actual monochromatic fixed-square capture probability at a permitted pose p. The held spatial-PSF scaling guard gives uniform derivatives of each fixed order in s on the above compact interior bracket and bounded pose closure: for known normalized compact-bandwidth native \(\pi_1\), the capture is the fixed square integral of \(s^{-2}\pi_1((p+u-x_0)/s)\), holomorphic locally in complex s away from zero with compact-uniform bounds. In particular, for the one fixed finite order m let \(M_m<\infty\) be a uniform bound on \(|\partial_s^m F_p(s)|\) over the entire chosen real subbracket and pose closure. This uses the actual square/PSF scaling, not a spectral analytic assumption on the unknown measure, whose finite atoms are arbitrary.

The actual scalar mean difference exactly equals
\[
 \int F_p(s)\,d(\nu^+_h-\nu^-_h)(s)
    =2^{-(m-1)}\sum_{j=0}^{m}(-1)^j{m\choose j}F_p(s_*+jh).
\]
The sum is \((-1)^m\Delta_h^m F_p(s_*)\) with forward difference operator. Repeated fundamental theorem of calculus gives
\[
 \Delta_h^m F_p(s_*)=\int_{[0,h]^m}
        F_p^{(m)}(s_*+t_1+\cdots+t_m)\,dt_1\cdots dt_m .
\]
All arguments stay in the fixed interior bracket. Thus the **actual** mean discrepancy is uniformly bounded by
\[
            \sup_p |\text{mean}^+_h(p)-\text{mean}^-_h(p)|
                \le 2^{-(m-1)}M_m\,h^{m}.
\tag{2}
\]
True pooled MISS is its complementary probability and has negative the same difference. A fixed finite vector of scalar mean samples has the same bound in sup norm or the bound times its fixed square-root dimension in Euclidean norm. If one chooses any other fixed finite components with the same uniform s-derivative premise, combine their fixed constants. There is no hidden frequency/complex sample or growing pose region.

## Necessary global exponent ceiling

Suppose a fixed deterministic measurement map consisting of these pose means (finite or complete bounded real line trace with the stated norm) satisfied a uniform Hölder W₁ inverse bound \(W_1(\mu,\widetilde\mu)\le C\|\mathsf F(\mu)-\mathsf F(\widetilde\mu)\|^\alpha\) throughout this admitted class. Apply it to the positive pair (1),(2). Enlarging the finite derivative constant if needed,
\[
                  h\le C C_N^\alpha h^{(2N-1)\alpha},
\qquad C_N<\infty\ \text{fixed}.
\]
As h↓0 this is impossible when \((2N-1)\alpha>1\). Hence any such exponent must satisfy \(\alpha\le1/(2N-1)\). For N=1 this only gives the usual ceiling α≤1, no deterioration within Hölder exponents ≤1. If a chosen sample map is not identifying, an inverse already fails; for the held identifying (e.g. generic known-side) line design these are distinct measures with necessarily distinct but small means.

This is a ceiling on a **uniform global** exponent via genuine coalescing positive probabilities in the fixed finite-atom prior. It does not establish that the ceiling is achievable, the optimal modulus/exponent of a particular line map, or a matching upper/lower. The earlier relative Łojasiewicz argument gives existence of some exponent on the fixed identifying compact class, not that it equals this one. Nothing here is a finite-count, noisy-estimator, statistical-risk, covariance, hardware or practical accuracy claim. No execution.
