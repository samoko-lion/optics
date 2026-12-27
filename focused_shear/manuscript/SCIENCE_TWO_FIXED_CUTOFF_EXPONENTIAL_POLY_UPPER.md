# Two known Airy cutoffs: a stable discrete moment separation without spectral localization

**Reviewed scope:** for every fixed positive distinct known Airy cutoff pair, fixed compact true-square/known phase prior, degree ≤4d+2 is a sufficient budget, not necessary. This gives iid RMSE n^(-1/10+o(1)); constants depend on the fixed gap. This improves the earlier monomial-only ratio-1/2 upper and the ratio-7/10 mixed-window candidate; the latest ratio-1/2 5/48 candidate, if independently verified, is stronger at that ratio. The known wide ratio 1/15 bound 1/6 remains stronger. No sharpness, no physics transfer.

**New analytic donor, subsequently independently reviewed.** For any fixed positive distinct clear-Airy cutoff pair with exactly known signed phases, ordinary moments of degree at most \(4d+2\) control the two degree-\(d\) physical angular Taylor blocks with only exponential-in-\(d\) conditioning. This gives a sufficient deterministic shear error \(\delta^{1/5}\exp[O(D/\log D)]\) for \(D=\log(1/\delta)\) and iid true-incidence RMSE \(n^{-1/10+o(1)}\). It improves the previously certified moderate-gap exponents at ratios \(1/2\) and \(7/10\); it is weaker than the specialized \(1/15\) upper. The separation uses an exact exponential-polynomial sequence, not approximate passband separation or a presumed exact aggregate dual at small degree.

## Raw square model and exact Airy sequence

Keep one actual registered centered square \(Q\), a fixed bounded open 2D pose patch, true unit incident normalization, two exactly known positive distinct Airy cutoffs and common-across-world signed band shifts, compact weighted preoptical source laws and bounded absolute support. No individual radial morphology is assumed. The shear translation uses the same admitted positive isotropic intrinsic aggregate tensor and compact determinant-one shear bracket. At frequency \(k\), \(F=\widehat{\Delta Y}/|Q|=\sum_{b=1}^2 H_b A_b\), where \(A_b=W\Delta G_b^{\rm shifted}\) and \(W=\widehat{\mathbf 1_Q}/|Q|\). The square is the exact convolution of each shifted weighted difference by a compact square probability; it is not replaced by a radial window. The two \(A_b\) are entire transforms of compact signed measures of uniformly bounded total variation norm. Replace them by their ordinary degree-\(d\) Taylor polynomials only after evaluating the true ordinary-moment error, at an additional supremum cost at most \(C^{d+1}/(d+1)!\) times the test sup norm.

Set \(a=(\kappa_1/\kappa_2)^2\in(0,1)\), \(u=|k|^2/\kappa_2^2\). For each independent real angular harmonic component of order \(l=0,1,2\), after removing its fixed imaginary unit for \(l=1\), the Taylor amplitude has radial part \(u^{l/2}p_b(u)\), \(\deg p_b\le m=\lfloor(d-l)/2\rfloor\). Up to fixed angular and disk scaling factors, test with the matching degree-\(l\) solid harmonic times \(u^i\) to obtain
\[
 y_i=\int_0^1u^i\{w_1(u)p_1(u)+w_2(u)p_2(u)\}\,du,\qquad
 w_b(u)=u^l H_b(\kappa_2\sqrt{u}) .
\]
The factor \(u^l\) is the product of the two angular radial factors; the Jacobian is a constant times \(du\). The physical test degree is \(l+2i\) and its sup norm on the disk is at most one in normalized harmonic units. The two supports are \([0,a]\) and \([0,1]\); no term is set to zero on their overlap.

Write \(I_{i,l}=\int_0^1 u^{i+l}H(\sqrt u)\,du\) for the unit-cutoff high transfer. Since \(\frac{d}{du}H(\sqrt u)=-(2/\pi)\sqrt{(1-u)/u}\), integration by parts and the beta integral yield
\[
 I_{i,l}=C_0\frac{\Gamma(i+l+3/2)}{(i+l+1)\Gamma(i+l+3)},
 \qquad f_j(z)=\frac{z+l+1}{z+l+1+j}
                  \frac{(z+l+3/2)_j}{(z+l+3)_j}.
\]
Here \((z)_j\) is the rising product, \(f_j(i)=I_{i+j,l}/I_{i,l}\), and \(f_0=1\). Define \(D_m(z)=(z+l+2)_m(z+l+3)_m/(m+1)^{2m}\). For \(1\le j\le m\) its first factor contains \(z+l+j+1\) and its second factor contains the denominator rising product, with both copies present when they overlap. Thus \(D_mf_j\) is a polynomial of degree at most \(2m\), even when a pole is double before clearing. Exact rescaling of the low moment by \(a^{i+j+l+1}\) now gives
\[
 S_i:=D_m(i)y_i/I_{i,l}=a^i P(i)+R(i),\qquad \deg P,\deg R\le 2m,
\]
\[
 P(z)=a^{l+1}\sum_{j=0}^m p_{1,j}a^jD_m(z)f_j(z),\qquad
 R(z)=\sum_{j=0}^m p_{2,j}D_m(z)f_j(z).
\]
In particular \(S_i\) is a sum of distinct exponential-polynomial sequences, not an approximation to one.

For integer \(0\le i\le4m+1\), \(e^{-C(m+1)}\le D_m(i)\le e^{C(m+1)}\). The numerator factors are bounded above by \(C(m+1)\); for the lower bound each rising-factor product is at least \(m!\), hence Stirling bounds the normalized product below exponentially. The moment \(I_{i,l}\) is bounded above and bounded below by \(c b^i\) for a fixed \(b>0\) by integrating over a fixed positive-weight inner interval. All sequence rescalings therefore cost at most a fixed exponential, not a new factorial loss.

## Stable separation from \(4m+2\) moments

Let \(E\) shift the sequence forward by one, \(\Delta=E-I\), and \(L=2m+1\). Then \((E-a)^L(a^iP(i))=a^{i+L}\Delta^L P(i)=0\). Thus
\[
 V(i)=(E-a)^LS_i=(E-a)^L R(i)
\]
is a polynomial in \(i\) of degree at most \(2m\). Bound its values for \(i=0,\ldots,L-1\) by \((1+a)^L\max_{0\le j\le 2L-1}|S_j|\), using the exact finite shift expansion; \(2L-1=4m+1\). From these \(2m+1\) equispaced values, polynomial extrapolation to the real interval \([0,3m]\) costs \(e^{O(m)}\): the Lagrange denominator for node \(j\) is \(j!(2m-j)!\) and the absolute numerator is at most \((3m)^{2m}\). The sum is at most \(2^{2m}(3m)^{2m}/(2m)!\). On this polynomial space \(\Delta^L=0\), so the inverse is the exact finite binomial expression
\[
 R(i)= (1-a)^{-L}\sum_{k=0}^{L-1} (-1)^k
             \binom{L+k-1}{k}(1-a)^{-k}\Delta^k V(i).
\]
For \(0\le i\le m\), each difference uses extrapolated values up to \(i+k\le3m\), with absolute sum of coefficients \(2^k\). The binomial factor and fixed positive gap \(1-a\) also cost at most \(e^{C(a)m}\). Hence \(\max_{i\le m}|R(i)|\) is bounded by \(e^{C(m+1)}\max_{i\le 4m+1}|y_i|\); subtracting it from \(S_i\) gives the same bound on \(a^iP(i)\), without division by a band mass or by \(a^i\). Multiplying each sequence term by \(I_{i,l}/D_m(i)\) gives, respectively, the two individual **physical weighted radial moments** \(\int u^i w_b p_b\) through degree \(m\).

For either band and fixed \(a>0\), let \(x_b=\|p_b\|_{\infty,[0,1]}\). A fixed closed interval strictly inside that band's support has a positive weight floor and by one-dimensional polynomial norm propagation \(\int w_b p_b^2\ge e^{-C(m+1)}x_b^2\). The monomial coefficient sum of \(p_b\) is at most \(e^{C(m+1)}x_b\), by Chebyshev or Legendre expansion on \([0,1]\); expanding this *same* square pairing against the bounded individual moments then gives an upper \(e^{C(m+1)}x_b\max|y_i|\). Divide if \(x_b>0\) to recover both Taylor radial blocks up to \(e^{C(m+1)}\), uniformly even when a band mass vanishes. No exact determinant conditioning or complex OTF division is asserted.

## Factorial and statistical ledger

The largest test index gives \(N=l+2(4m+1)\le4d+2\). For each such true moment, the audited fixed-complex-polydisc spatial continuation and Cauchy bound on the actual fixed fitting square is \(\delta e^{O(D/\log D)} C^N N!\). Replacing the \(A_b\) by Taylor polynomials adds only \(C^{d+1}/(d+1)!\) because the actual real-frequency test has bounded sup norm. Combining with the exponential transfer just proved, \( (4d+2)!\le(d!)^4 e^{O(d)}\). The maximal \(d\) with \(\log(d!)\le D/5\) gives jet/error envelope
\[
 \exp[-D/5+O(D/\log D)].
\]
Extract constant and first radial coefficients as appropriate for \(l=0,1,2\) (endpoint Markov bounds add only polynomial factors). Undo the known signed shifts and exact aperture locally at the level of jets (\(W(0)=1\)); sum weighted jets before taking the aggregate central tensor and the shear map on its positive reserve. This function is thus identified at exact equality by letting \(\delta\downarrow0\), using no nonzero-frequency optical division.

For fixed iid genuinely incident randomized poses with actual HIT and MISS and known \(n\), use the audited bounded-patch Legendre fit and measurable admitted near-fit on that **same** fitting square. A radius \(n^{-1/2+o(1)}\) at failure \(n^{-2}\) and bounded loss on failure give unconditional iid minimax RMSE upper \(n^{-1/10+o(1)}\) (also an upper in the experiment permitting adaptive policies, since the iid policy is available). No extra moment nodes, artificial images, virtual physical acquisitions, or separately paid reference are introduced. Compared with the prior \(1/2\)-ratio sufficient \(n^{-1/15+o(1)}\), this is a real improvement in the proof exponent, but it does not match a separately established \(n^{-3/13-o(1)}\) lower when the latter's strict common-positive-source submodel is admitted. At \(7/10\) the bound requires only a fixed known gap, not a new localization threshold. Constants are not uniform as \(a\to0\) or \(a\to1\).

**Scope of the degree budget.** The selected common denominator is generically degree \(2m\), since many rising-product factors recur with multiplicity two; treating it as degree \(m\) without exploiting a new subspace identity is incorrect. The \(4m+2\) sampled indices separate arbitrary degree-\(2m\) exponential-polynomial factors, thereby giving a safe sufficient stability budget; \(P,R\) in this actual problem occupy smaller structured subspaces, so this dimensional argument cannot certify necessity of that budget or exclude an aggregate-only faster route. The strongest current full-tuple exact condition from dimension alone is the original spin-block lower \(N\ge 2d\), not \(4d\).

Pure proof, no optical jobs, data, software execution, search, or repository changes.
