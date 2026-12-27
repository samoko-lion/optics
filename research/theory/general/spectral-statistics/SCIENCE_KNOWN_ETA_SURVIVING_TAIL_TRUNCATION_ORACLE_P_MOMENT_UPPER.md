# Known efficiency: inverse-weight tail oracle for actual truncation tags and a fixed p-moment certificate

**Archive v115 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below is retained as proof provenance.**

**Author finite-count certificate, independent review requested.** Refines the accepted known-efficiency blind/UI acquisition theorem by choosing the truncation cap and the actual real-pose moment score degree together. This gives a known-target oracle bias–variance expression, an explicit inverse-tail degree condition, and a closed uniform rate for a fixed p>1 inverse-efficiency moment envelope. No optimality, sharp optical constant, ordinary-law classification, device recommendation, or execution.

## 1. Same true incidence and accepted score transfer

Use precisely the fixed known source-independent spectral efficiency eta(s)∈[0,1], fixed true admitted incident spectrum ν(ds)=q(s)ds on a known compact positive spectral band, finite surviving spectral measure λ=eta ν, and the separately normalized known centered surviving hard-annular or quadrature-core kernel with actual registered square. Common compact spatial support |x|≤R, broad independent measurable conditional source laws, fixed known zero chromatic shift, and actual iid uniform registered poses on the fixed nonempty real fitting square. All n true fresh opportunities are charged, including lost or cropped photons and ordinary/residual HIT. No lost spatial readout or altered incident spectrum.

Assume the known nonnegative true-incidence normalized target τ has zero blind mass. Set a=τ/eta on {eta>0}, zero otherwise, so ∫a dλ=∫τ dν=1. The finite measure λ is not generally a probability. The accepted theorem is
SCIENCE_KNOWN_ETA_BLIND_MASS_SURVIVING_MEASURE_UI_TARGET_ACQUISITION_BOUNDARY.md .
For a cap M≥1 define the known surviving-weight tail and mass
    b(M)=∫(a−M)_+ dλ,     A(M)=∫min(a,M)dλ=1−b(M)>0,
    h_M=min(a,M)/M,
    τ_M=eta min(a,M)/A(M).
This is exactly the actual legal truncation mask for one exclusive T/O/M record per true incidence. Its normalized target τ_M is a true-ν probability weight. The actual one-mark score Y_M=M/A(M) on T and zero on O/M satisfies
    E[Y_M|p]=J_{τ_M}(p),
    E[Y_M²|p]=(M/A(M))J_{τ_M}(p)≤M/A(M).
Hence the empirical real-pose Legendre coefficient covariance is PSD≤(M/(n A(M)))I, using the same n marks for all components. The deterministic variance reserve N_M=n A(M)/M is at most n Z, Z=λ(I), because A(M)≤M Z. It is not a realized number of retained or independently observed photons.

The already audited deterministic normalized-law moment proof (in the preceding donor and its explicit fixed-iid weighted score dependencies) provides for all sufficiently large integer J a uniform population-bias bound C_b exp(−c_0 J) and a real coefficient-score norm bound C exp[J log(J+1)+C_2 J]. The constants c_0>0,C_2,C_b,C_v below come from the fixed known surviving optics, compact support, real fitting square and protected signed central germs. They are not target-tail-dependent: the effective selected spectral law (min(a,M)/A(M))λ is always a normalized positive probability supported on the same compact band. No spectral derivative envelope or exact full-field knowledge is supplied to the estimator. Using the actual coefficient PSD bound, finite raw first/second directional moments, bounded projections and one centering yields the accepted
    RMSE(Σhat_{τ_M}) ≤ C_b e^(−c_0 J)
        + C_v exp[J log(J+1)+C_2 J] sqrt[M/(n A(M))].       (1)
The true covariance truncation debit is ≤6R² b(M) from the true target total variation bound ∫|τ−τ_M|dν≤2b(M), raw first/second support bounds and centering. No hidden captured normalization.

## 2. Explicit known-target oracle certificate

For each deterministic known pair M≥1,J≥J_0, use precisely the truncation score and degree-J moment estimator from (1). The same actual estimator can approximate the original τ with unconditional covariance RMSE bounded uniformly over the broad compact source class by
    E_n(M,J;a) =
        6R² b(M) + C_b e^(−c_0 J)
        + C_v exp[J log(J+1)+C_2 J] sqrt[M/(n(1−b(M)))].   (2)
All terms have separate meanings: the first is actual desired-target population mismatch caused by capping; the second is the optical raw-moment population score error; the third is the genuine true-count second moment reserve inflated by the real-pose inverse coefficient norm. Equivalently
    b(M)=∫_M^∞ λ({a>t})dt
by the positive layer-cake identity. This is the known inverse-efficiency weight tail under survival, not the true incident tail of τ or the captured-color distribution.

Optimizing the CERTIFICATE (2), or taking any deterministic near-infimum pair, gives a valid design bound
    inf_{M≥1, J integer≥J_0} E_n(M,J;a).
This is an explicit oracle over the known target tail and certified proof constants only; it does not use unknown source quantities, hidden additional measurements, or a noise-free Fourier oracle. It denotes the infimum of these specific available upper bounds, not the exact optimal statistical risk or an empirically optimized apparatus. No numerical minimization is needed to state it.

A simpler deterministic inverse-tail choice: enlarge J_0 if necessary so e^(−c_0 J)≤1/2 there, and define
    M_a(J)=min{M≥1 : b(M)≤e^(−c_0 J)} .
The cap exists and is finite because b(M)→0 for the fixed λ-integrable a, and b is continuous (it is Lipschitz, with constant ≤λ(I), by the pointwise truncation Lipschitz bound). For M=M_a(J), A(M)≥1/2 and the first term of (2) is at most 6R²e^(−c_0 J). A sufficient exact balancing inequality is
    log n ≥ 2J log(J+1)+2(C_2+c_0)J + log(2 M_a(J)).        (3)
Indeed (3) implies exp[J log(J+1)+C_2 J]sqrt[2M_a(J)/n]≤e^(−c_0 J). Thus under (3)
    RMSE(Σhat_τ) ≤ (6R²+C_b+C_v)e^(−c_0 J).
For a fixed known target every fixed J eventually satisfies (3) as n grows, so one can let J increase deterministically and retain consistency, without asserting a rate uniform over all L1 tails. The exact tail inverse makes explicit how slowly the truncation cap may be allowed to increase relative to real-pose coefficient amplification. A general very heavy integrable inverse-efficiency tail may force much slower growth of J. This is the appropriate oracle bias/noise tradeoff rather than claiming the universal choice M=√n is rate-optimal.

## 3. Closed uniform certificate for a fixed p>1 inverse-efficiency moment envelope

Suppose now a known target family is blind-free and has fixed finite envelope
    ∫ a(s)^p dλ(s) ≤ K_p,     p>1,
uniformly over its targets. This is a moment of the inverse-efficiency weights under the finite survival measure, not E_ν τ^p alone. The positive scalar inequality for all x≥0 is
    (x−M)_+ ≤ C_p M^(1−p) x^p,
    C_p=(p−1)^(p−1)/p^p .
For x>M maximize (x−M)/x^p; putting y=x/M the maximum occurs at y=p/(p−1) and gives this constant. Thus b(M)≤C_p K_p M^(1−p). Choose
    K_0=max{1,(C_p K_p)^(1/(p−1))},
    M_J=K_0 exp[c_0 J/(p−1)] .
For every admitted target, b(M_J)≤e^(−c_0 J). For J≥J_0 chosen above, A(M_J)≥1/2, so (2) gives uniform
    RMSE ≤ (6R²+C_b)e^(−c_0 J)
         + C_v sqrt(2 K_0) n^(−1/2)
                   exp[J log(J+1)+(C_2+c_0/[2(p−1)])J].     (4)
Unlike choosing a fixed polynomial-in-n cap M_n=n^γ, the cap here only needs exp(O(J)), which is sufficient to keep the truncation tail at the level of the known optical score bias. The variance reserve still accounts for every true incident; no faster optical inverse is claimed.

Let
    d=max{1, C_2+c_0+c_0/[2(p−1)]},
    D_n=(1/2) log[n/(2K_0)].
For all sufficiently large n take the explicit integer
    J_n=floor[D_n/(loglog n+d)] .
Then J_n≥J_0, J_n+1≤log n and therefore
    J_n[log(J_n+1)+d] ≤ D_n.
Insert this into (4): the second term is at most C_v e^(−c_0 J_n) by the exact chosen balance. So
    sup target/source covariance RMSE ≤ C_* e^(−c_0 J_n),
    C_*=6R²+C_b+C_v.                                      (5)
In particular for fixed p>1,K_p and fixed calibrated geometry,
    J_n=(1/2+o(1)) log n/loglog n,
and the resulting sufficient envelope is
    C_* exp[−(c_0/2+o(1)) log n/loglog n].
The c_0 here is any fixed bias exponent actually supplied by the accepted score proof; its factor 1/2 is the chosen certificate's factorial degree/noise balance, not a fundamental optical or statistical sharp constant. No uniformity as p decreases to 1 or its envelope K_p diverges. All degree/cap values are deterministically chosen from the known envelope and proof constants; no source fitting or real experiment was run. This is an explicit sufficient moment-class bound (for positive covariance, not necessarily normalized physical shear).

For interpretive completeness M_J grows subpolynomially in n along this choice: log M_J=c_0 J_n/(p−1)+O(1)=O(log n/loglog n). Hence the true count term does not silently discard a fixed n^γ fraction of the logarithmic budget to control a polynomial tail. Any stronger tail information for the known target can instead be inserted in (2)–(3).

## Scope

Fixed known survival efficiency and true incidence spectrum, known centered normalized surviving pupil and actual recorded square, fixed iid pose upper, broad compact source prior, known blind-free nonnegative target or fixed inverse-efficiency p-moment family. The exact obstruction for blind mass, uniform-integrability consistency iff and same-incident all-causal lower are already separately audited; this note adds only upper-certificate design and does not infer new minimax necessity or exact unbounded-label minima. No ordinary exact row extrapolation, unknown efficiency, physical hardware tuning, practical photon threshold, numerical evaluation or execution.

Independent review requested: correct true λ tail and score mass, oracle infimum scope and exact inverse-tail balancing inequality, scalar p-tail constant, degree floor and asymptotic under fixed p,K_p, no asserted sharp rate.
