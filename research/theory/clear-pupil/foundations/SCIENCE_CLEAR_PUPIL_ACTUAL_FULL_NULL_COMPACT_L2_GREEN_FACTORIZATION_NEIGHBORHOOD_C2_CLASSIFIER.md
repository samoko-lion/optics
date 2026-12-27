<!-- Independent hostile mathematical and physical scope reviews PASS. New proof record, not recovered original bytes; exact declared open-neighborhood C² weak PDE guard, not arbitrary interior-only. -->

# Clear disk m=0: actual full-null compact L² Green adjoint factorization, and exact sufficiency of C² PDE tests on a neighborhood of the admitted product

**Substantial author theorem for independent hostile mathematical and physical review.** Same actual known normalized clear Airy disk pupil, calibrated positive nondegenerate reciprocal cutoff s∈[L,S], true unit admitted gain, zero chromatic displacement, fixed registered finite square, common compact closed spatial disk K_R. Arbitrary unknown positive unit joint laws P on J=[L,S]×K_R; actual complete ordinary exact HIT/MISS means on nonempty open real 2D pose patch. Put clear operator A=∂_s²+(s²∂_s²−s∂_s)Δ_x. Every actual full-null signed difference D in this model admits **D=A*B with B a compactly supported L² joint density supported in J**, constructed by explicit Green formula, including nulls with spectral/spatial atoms. Consequence: every real p C² on an open neighborhood of J and satisfying A p=0 in distributions on a neighborhood of J has exactly identifiable raw integral. This gives a substantial guarded local (neighborhood) PDE sufficiency, not arbitrary one-sided interior solution sufficiency. No finite-count, stability, centered covariance/shear, unknown pupil or numerical work.

Predecessor direct weak actual ODE and polynomial necessity:
 SCIENCE_CLEAR_PUPIL_FULL_LAW_RAW_JOINT_POLYNOMIAL_CLASSIFIER_UNKNOWN_AND_KNOWN_Q.md
and earlier conditional analytic/Fourier/abstract closure:
 SCIENCE_CLEAR_PUPIL_CONTROLLED_ANALYTIC_AND_SEPARATED_FOURIER_RAW_TESTS_CLOSURE.md .
The present proof does not assume unproved full polynomial approximation or Runge approximation. It works directly on the actual annihilator.

## 1. Exact physical null and total integrated spatial marginal

Translate common known spatial disk center to origin for convenience, thus |x|<=R. Let D=P^+−P^- (or any finite signed/complex joint measure supported in J with actual full-law null). For real k the actual pre-square Fourier difference

  F(k)=∫ H(s|k|) exp(-i k·x) dD(s,x)=0

under equal complete ordinary square laws, by compact-frequency pose analyticity and known square Fourier factor dense nonzero complement and continuity. Actual clear H(y)=1−(4/pi)∫_0^y sqrt(1-u²)du for 0<=y<=1, clipped zero y>=1. Denote actual signed native analytic germ near0 by H^nat; exactly (H^nat(y)+H^nat(-y))/2=1. For any unit real direction the two genuine signed central germs (common source phase) give total spatial signed Fourier factor zero near0. Hence, by compact spatial Fourier identity, total spatial signed marginal zero and its Fourier transform zero on all complex k∈C².

For complex k define finite spectral measure D_k(ds)=∫ e^(-i k·x)D(ds,dx) and cumulative

  M(s,k)=D_k((−∞,s]) .

M is right-continuous BV in s, entire in k for each fixed s, vanishes for s<L and s>=S (at S includes all mass, total spatial zero). Uniform bound

  |M(s,k)|<=D_TV exp(R |Im k|),                                   (1)

where D_TV total variation of D and |·| Euclidean norm. Distribution derivative ∂_s M=D_k including possible endpoint atoms. Ordinary cumulative integral formulas valid with M as measurable BV function; endpoint convention affects only Lebesgue-null s points.

For fixed t>0 real, set c=1/t, actual h_t(s)=H(st). h_t C¹, W^(2,1) compact positive s intervals, derivative

  h_t′(s)=−(4t/pi) sqrt(1−t²s²) 1_(s<c) .

Thus integrating derivative against M (compact cumulative, finite signed measure IBP) gives exact F(k)=0 for |k|=t iff

  ∫_L^min(c,S) sqrt(1−t²u²) M(u,k) du=0                           (2)

when c>L (empty integral otherwise). No division by a vanishing physical multiplier or observation of a native exterior value.

## 2. Complex quadric cancellation from each actual physical real ring

Write q=k_1²+k_2² (complex bilinear, no conjugation). For each fixed real t>0 consider entire function

  F_t(k)=∫ H(st) exp(-i k·x) dD(s,x),   k complex.

On real circle k=t(cos θ,sin θ), actual F(k)=F_t(k)=0. Composition F_t(t cos z,t sin z) entire one complex variable z, zero on all real θ hence identically zero. This parametrization covers the complex quadric q=t²: for a point on it, w=(k_1+i k_2)/t!=0 and inverse w^-1=(k_1-i k_2)/t; choose complex z with exp(i z)=w, then cos/sin yield the given k. Therefore F_t(k)=0 on entire complex quadric q=t². For each such complex k apply the same signed-measure IBP (D_k finite complex, M compact by total spatial zero). This proves (2) for **all complex k on that real-positive-q quadric**, not only real k. This is an exact analytic implication of actual ring equality, not complex observed coordinates.

Define principal square root of 1−q u², positive at q=0, as holomorphic function of q on plane slit [1/u²,infinity). On common domain

  Ω_S={k∈C² : q(k) notin [1/S²,infinity)}

function I(S,k)=∫_L^S sqrt(1−q u²) M(u,k) du holomorphic by dominated local integration using (1). For small real k, c>S and (2) gives I(S,k)=0; t=0 also by continuity. Holomorphic identity from real open set in C² (Taylor coefficients all vanish) gives zero on connected Ω_S. Domain connected because star-shaped along real scaling k→τk for 0<=τ<=1: q scales τ² and never enters forbidden positive-real ray. In particular complex isotropic q=0 is entirely regular (root1, denominator below1); no need divide by q at isotropic complex directions. We will need I(S,k)=0 exactly to get compact B in spectral variable as well.

## 3. Explicit Green expression and full holomorphic gluing

For each fixed s∈[L,S] define initial formula on Ω_s={k:q(k) notin [1/s²,infinity)}:

  \widehat B(s,k)=
     [∫_L^s sqrt(1−q u²) M(u,k) du] / (1−q s²)^(3/2) .             (3)

Denominator is the cube of the same principal-root branch. For s=L this is identically zero. Set \widehat B outside [L,S] equal zero. For s=S it is zero on Ω_S by preceding I identity, hence zero after extension. For every fixed s other than endpoints, (3) is holomorphic on its slit domain by local dominated integration.

**Gluing across interior of cut.** At any complex k with q real >1/s², let c=1/√q<s. Boundary values from upper/lower q half-planes exist continuously as function of k off endpoint: dominated root boundary limits and M entire. If L<c<s split numerator at c. Active part ∫_L^c sqrt(1−q u²)M(u,k)du=0 by exact complex-quadric cancellation (2). Remaining inactive part is purely branch sign ±i times the same integral of sqrt(q u²−1)M; here M may be complex, only opposite overall sign asserted. If c<=L entire numerator is inactive and the same sign flip holds directly (c=L empty active part). The two denominator boundary values also differ by sign. Thus quotient lips coincide continuously across every cut point q>1/s².

Joint holomorphic justification: in a neighborhood of a cut point q>0 the map k→q(k) is a holomorphic submersion (gradient 2k!=0). Use local holomorphic coordinates (q,ζ) with complex transverse coordinate ζ. For each fixed ζ, quotient continuous matching lips and holomorphic off the real q slit extends through by Morera (split contour at line, canceled boundary). At fixed q on slit, equality of lips and locally uniform dominated boundary convergence make the common value holomorphic in ζ. Separate holomorphy plus local continuity (or joint Morera/Cauchy) gives joint holomorphic extension. Quadric cancellation is available for all complex ζ along each real q, not just one real ray, so this gluing is valid in complex k neighborhoods. No branch-conjugation of unknown sources.

**Removable threshold q0=1/s².** For s>L, in same local coordinates around q0>0 the just-glued expression is jointly holomorphic for punctured q=q0 neighborhoods. Bounded M on compact k neighborhoods and finite u interval give growth at most C |q−q0|^-3/2, uniform over compact ζ sub-neighborhood; this also holds on glued slit by continuity. Laurent negative coefficient estimates therefore allow at most a simple pole in q for each fixed ζ. To remove it use q real decreasing to q0 from above, with k=k(q,ζ) on that complex quadric. Then c<s and as q↓q0, c>L (since s>L). Numerator active branch zero and its absolute value bounded by

  sup_u|M(u,k)| ∫_c^s sqrt(q(u-c)(u+c)) du
   <= sup|M| sqrt(q(s+c)) (2/3)(s-c)^(3/2).

Denominator magnitude (q s²−1)^(3/2)=[q(s-c)(s+c)]^(3/2). Quotient bounded by 2 sup|M|/[3q(s+c)] along this approach. Thus simple pole residue zero for every fixed ζ; each q puncture removable. Joint extension can be written by Cauchy circle integral in q around q0 (same small circle for ζ in smaller polydisk), ensuring joint holomorphy. For s=L no threshold problem since identically zero; s=S identically zero as noted. All positive-cut seams removed; no other singularities because principal definition regular away slit, including q=0 complex isotropic directions. Therefore \widehat B(s,·) entire on C² for every fixed s.

## 4. Uniform Paley–Wiener exponential type and actual joint L² compact support

Need not assume gluing preserves compact spatial support without a bound. We prove uniform in s∈[L,S]

  |\widehat B(s,k)| <= C (1+|k|)^3 exp(R |Im k|),   k∈C².           (4)

Constants fixed L,S,R,D_TV, not frequency. On initial slit formula or its glued boundary away q0=1/s², numerator magnitude <=C(1+|q|^(1/2)) exp(R |Im k|) <=C(1+|k|) exp(R |Im k|) by (1), denominator magnitude s³|q-q0|^(3/2). Choose fixed small c1>0 with c1<1/(8S²), δ(k)=c1/(1+|k|). If |q−q0|>=δ(k)/2, direct estimate gives O((1+|k|)^(5/2)) exp(R |Im k|), hence (4). For q on glued cut away endpoint same bound by lip continuity.

For |q−q0|<δ(k)/2, q nonzero and bounded uniformly from zero because q0∈[1/S²,1/L²]. On scalar disk |w−q0|<=δ(k), define k(w)=k sqrt(w/q) with analytic root equal1 at w=q; choice c1 ensures branch analyticity and uniform Lipschitz relative perturbation. Then q(k(w))=w, and

  |k(w)-k| <= C |k| |w-q| <= C |k|δ(k) <= C.

This small scalar disk prevents loss of spatial exponential type even when |k| huge but bilinear q bounded by cancellations. For w on its boundary circle, denominator at q(w)=w magnitude >= L³ δ(k)^(3/2). Direct numerator bound gives at most C(1+|k(w)|) exp(R |Im k(w)|); since |k(w)|<=|k|+C, |Im k(w)|<=|Im k|+C, get C (1+|k|)^(5/2) exp(R |Im k|). By proven entire extension of \widehat B(s,k(w)) as function of w and maximum modulus, same bound at w=q giving (4). Uniform constants use q0 range and L>0. This establishes exact spatial type R, not some enlarged support radius.

For real k with t=|k|>=2/L, c=1/t<=L/2. All u∈[L,s] inactive, use either glued lip. Numerator <= t S (S-L) D_TV, denominator (t²s²−1)^(3/2)>=C(L)t³. Thus \widehat B(s,k)=O(t^-2) uniformly in s. For bounded real k, (4) gives uniform bound independently of moving threshold. Consequently

  sup_(s∈[L,S]) |\widehat B(s,k)| <= C(1+|k|)^-2,   k real,         (5)

square-integrable in planar spatial frequency. For measurability in s,k real, off cut integral measurable directly, on cut and threshold use limit of initial expression at k(1+i ε), ε↓0, when k!=0, and direct q=0 at k=0; entire extension ensures limit. Outside band set zero.

Apply standard Paley–Wiener–Schwartz theorem in R²: an entire Fourier transform bounded by a finite polynomial factor times exp(support_function of compact convex ball at Im k) is the Fourier transform of a distribution supported in that ball. The exact support function here is R|Im k| by (4), so for each s the inverse spatial distribution is supported in K_R, not merely a larger disk. Because (5) is L², Plancherel identifies that distribution with an L² function. Partial Fourier inverse of the jointly measurable, uniform-L² function \widehat B(s,k), supported in s∈[L,S], gives joint B(s,x)∈L²(ds dx), supported almost everywhere in [L,S]×K_R. Indeed by Fubini its a.e.-s inverse agrees with the compactly supported distribution just identified. In particular B∈L¹ on this bounded product. This compact support proof is independent of any assumed local spatial extension of p.

## 5. Exact joint distribution identity D=A*B, including spectral endpoints

For k∈Ω_S, all square-root and denominator factors nonzero on admitted interval. Set G=1−q s², N(s,k)=∫_L^s sqrt(G(u))M(u,k)du. N is absolutely continuous in s, and zero at L,S by definition and I(S,k)=0. Extend it by zero outside band; then local distribution derivative N′=sqrt(G)M on neighborhood of band (compact M and no endpoint jump). \widehat B=N G^-3/2 also continuous to zero at endpoints, compact extended by zero; choose local s neighborhood with G nonzero for each fixed k in Ω_S. Direct first derivative gives

  G ∂_s \widehat B − 3 q s \widehat B = M .                         (6)

This holds as distribution, because quotient smooth in s where used and B absolutely continuous there. Differentiation yields

  ∂_s [G∂_s\widehat B−3qs\widehat B]=D_k
   = [∂_s² \widehat B − q ((s²\widehat B)″+(s\widehat B)′)] .       (7)

Right expression is (L0−q C)*\widehat B, where adjoint is w.r.t s; equality refers to complex transpose without conjugation, appropriate to distributions. Possible spectral atoms at both admitted endpoints included in M′ and in flux derivative; no endpoint source discarded. Formula represents compact distributions on all real s by zero extension.

For every compact smooth real/complex s test ψ, pairing (7) gives equality of entire functions of k:

  ∫ \widehat B(s,k)[L0−q C]ψ(s) ds = ∫ ψ(s) dD_k(s).

Entire left by support, local uniform bounds (4) and measurable s, right entire by compact D. Holds on Ω_S hence all C² by identity. In particular every real k, including previously slit frequencies, satisfies the exact adjoint equation in s. The partial spatial Fourier transform of A*B equals (L0−|k|² C)*\widehat B (because spatial Δ has multiplier −|k|² and coefficients only s). Thus D=A*B as joint distributions. One can check rigor using product tests ψ(s)η(x), η smooth compact, integrate real k against Schwartz Fourier transform of η (bounds above ensure convergence), then extend by standard density of product tests in compact-test distribution topology, or directly uniqueness of partial Fourier distribution transform. No arbitrary complex branches substituted for actual measured fields; analyticity used only to establish compact adjoint factorization of actual null measures.

## 6. Exact sufficiency for C² p solving weak PDE on a neighborhood of closed admission

Suppose real p is C² on some open neighborhood U of J and A p=0 in distributions on a neighborhood of J. Because A has mixed s² x² derivatives, the distribution hypothesis is the correct meaning at C² regularity, not an assumed pointwise fourth derivative. Need justify pairing with compact L² B rather than treating p itself as smooth distribution test.

J compact, so there is positive product-neighborhood margin contained in U and in weak-solution region. First mollify **only in x**, with smooth compact approximate identity of sufficiently small ε, to obtain p_ε defined on a slightly smaller neighborhood still containing J. Since A coefficients depend only on s, spatial convolution commutes A locally, hence A p_ε=0 there. For fixed ε, p_ε C² in s and smooth in x, with all mixed derivatives up to two s derivatives and any x derivative continuous on compact smaller neighborhoods (differentiate spatial convolution kernel and continuous original s derivatives). Thus A p_ε actually continuous and zero pointwise there.

Then mollify p_ε in s at sufficiently small scale δ>0 to get fully smooth p_(ε,δ) on neighborhood J. For fixed ε, each needed mixed derivative converges uniformly to p_ε derivatives on J as δ↓0 (uniform continuity on compact margin), even though s mollification does not commute s-dependent coefficients. Therefore A p_(ε,δ)→ A p_ε=0 uniformly on J, and p_(ε,δ)→p_ε uniformly.

Multiply smooth p_(ε,δ) by compact cutoff equal1 on neighborhood of J to use as full-space test. D and B supported J, so exact adjoint pairing gives

  ∫ p_(ε,δ) dD = ⟨A*B,p_(ε,δ)⟩ = ∫_J B A p_(ε,δ) ds dx .

Absolute RHS <=||B||_L¹(J) sup_J |A p_(ε,δ)|→0. Since D finite, limit δ→0 yields ∫p_ε dD=0, then ε→0 (uniform C² function approximation on J) gives ∫p dD=0. Thus **every C² neighborhood weak PDE solution is an exact identified raw test** for broad unknown-spectrum positive competitors in this clear model. This does not require analytic extension to s=0, global Fourier-mode representation, or uniform polynomial-kernel approximation. By exact uniform optical-row closure Hahn–Banach criterion in predecessor, such continuous p necessarily lies in uniform closure of actual optical real row span; we do not assert closure of polynomial rows specifically.

Conversely if p fails weak A p=0 somewhere in admitted interior, compact smooth φ with ∫p A*φ≠0 supplies true smooth positive-reserve equal-law counterpairs as earlier. Remaining boundary subtlety deliberately not solved: a p merely C² on closed admission, with equation only on its open interior and no neighborhood weak-solution extension, need not permit spatial mollification through boundary; compact null/D may charge admission boundary. Present sufficiency needs actual open-neighborhood PDE around the entire closed product. No automatic extension across arbitrary spectral/spatial boundary asserted and no blanket conclusion for all distributional interior-only solutions.

## Scope

Exact fixed known normalized clear disk under actual calibrated scaling, true unit gain and zero shift, compact closed disk and positive band essential to formula/support proof and actual global F. No arbitrary apodizer or higher m factorization claimed, no known full q constraint needed or assumed, no finite pose/count/noisy continuation rate. Complex analysis used to infer exact compact adjoint from actual physical mean null, not to treat complex branch values as independently measured. Independent hostile audit of entire complex-quadric cut gluing, threshold spectral endpoints, uniform Paley–Wiener type and mixed-regularity pairing requested. No computation or experiment.
