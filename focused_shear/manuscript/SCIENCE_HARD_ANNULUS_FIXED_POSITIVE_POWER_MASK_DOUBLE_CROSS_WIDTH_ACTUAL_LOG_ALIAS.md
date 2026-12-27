<!-- Independent mathematical and physical scope reviews PASS, fixed mask strict wide-band scope only. New proof record, not recovered original bytes. -->

# Hard annulus with one fixed positive-power HIT tag: exact full-category log alias on a sufficiently wide cross band

**New scoped author lower theorem, independent review requested.** Fix known normalized hard annulus D_1−D_ρ, 0<ρ<1, calibrated positive nondegenerate reciprocal cutoff [L,S], true unit gain/zero chromatic displacement, same registered square, common compact spatial admission with interior, arbitrary unknown positive unit joint source P(ds,dx). One known ideal same-kernel conditional HIT tag with fixed legal positive-power mask

  h(s)=(s/S)^β, a fixed real β>0

(in particular integer polynomial masks, including h=s²/S² or s³/S³). Actual complete category fields T=∫hQ dP, O=∫(1−h)Q dP, M=1−∫Q dP on nonempty open real 2D pose patch, one exhaustive outcome per true incident. Put ℓ=(1−ρ)/2,u=(1+ρ)/2, true clipped mixed overlap C, clear P_clip. We prove genuine positive full-category exact log-moment ambiguity for this family whenever

  log(S/L) > 2 log(u/ℓ), equivalently S/L>(u/ℓ)².                   (1)

No equality in (1) claim, arbitrary polynomial or rational mask not asserted. For β=2, true cubic scalar **is** identified from actual tagged first-moment row; for β=3 from tagged mass. Thus in either fixed design this proves exact exclusion of nonzero log direction modulo {1,s,s³} in (1). Does not rule out a different single designed mask or characterize complete spectral continuous space of these masks. No covariance, statistics, hardware or numerical work.

## 1. Six physical Mellin rows for complete untagged and positive-power tagged nulls

Physical normalized hard-annular OTF is Hρ(y)=[P_clip(y)+ρ²P_clip(y/ρ)−2C(y)]/(1−ρ²), where P_clip true clear radial cutoff1, C true normalized mixed overlap saturated ρ² below ℓ, partial (ℓ,u), zero beyond u. Let H^*(p)=∫_0^1 y^(p−1) P_clip(y)dy, C^*(p)=∫_0^u y^(p−1) C(y)dy for Re p>0. Known literal clear derivative beta identity

 H^*(p+2)/H^*(p)=p(p+1)/[(p+2)(p+4)].

Use finite rational R_j(p)=H^*(p+2j)/H^*(p), j nonnegative integer, defined by repeated recurrence (R_0=1), valid in the multiplied analytic form, not actual channel division. For b=0 or β shifted index define the entire compact-log transforms

  D_j^(b)(p)=∫_ℓ^u y^(p+b+2j)[−C′(y)]dy
             =(p+b+2j)C^*(p+b+2j).

The second identity is actual physical integration by parts when Re(p+b)>0. Cross derivative on actual partial interval −C′(y)=4/(π y) sqrt((u²−y²)(y²−ℓ²)), zero elsewhere, ordinary integrable.

Given a finite set of columns j (to be fixed exactly by rank below), choose a common polynomial d(p) clearing all denominators of rational R_j(p+b) and (p+b)/(p+b+2j) with b in {0,β}; use cancellation at j=0. All denominators have roots strictly negative real (β>0, j>=1), so d(0)>0 possible by product of positive-shift factors. Form six entire rows, three for each b in {0,β}:

  A_j^(b)=d(p) R_j(p+b),
  I_j^(b)=d(p) ρ^(2j+2) R_j(p+b),
  X_j^(b)=d(p) [(p+b)/(p+b+2j)] D_j^(b)(p).

First and second are ordinary polynomials in p; the cross row polynomial multiplier times D transform. The inner physical Mellin factor includes ρ^(p+b+2j+2), its common factor ρ^(p+b) omitted only from zero equation. In log coordinate w=−log y, D_j^(b) bilateral Laplace transforms of actual pushforward finite cross derivative density times e^(-(b+2j)w), supported in J=[−log u,−log ℓ]. Thus all polynomial rows correspond to compact distributions at 0; each cross row to a finite-order compact distribution on J, after polynomial differential operator.

For unknown Mellin coefficient functions F_j(p) intended as ∫ s^(−p−2j) f_j(s)ds, we seek vanishing of all six row dot products. For b=0 this is stronger simultaneous null of actual untagged outer, inner and cross fields (not three observed categories). For b=β it gives same actual component nulls weighted by s^β after Mellin variable shift, proved below. Both nulls imply actual T,O,M equality under known h, not extra channels.

## 2. Rank/noncancellation of six confluent columns at p=0

We now select finite indices j>=1 without a numerical sweep. At p=0 and j>=1, each b=0 row vanishes to at least first order. Because P_clip(0)=1, p H^*(p)→1 as p→0+ by elementary Mellin near zero (also from exact beta formula); rational R_j analytic at0, so the first slopes of these three unshifted rows are d(0) times

  H_j,  ρ^(2j+2) H_j,  C_j,       H_j=H^*(2j), C_j=C^*(2j).

The three b=β rows at p=0 are d(0) times

  H_{j,β}/H^*(β),  ρ^(2j+2) H_{j,β}/H^*(β),  β C_{j,β},
  H_{j,β}=H^*(2j+β), C_{j,β}=C^*(2j+β).

All harmless normalizing row constants nonzero because β>0, H^*(β)>0. Set x=ρ², r_j=H_{j,β}/H_j, c_j=C_j/H_j, τ_j=C_{j,β}/C_j. Divide each column by H_j>0 and reorder rows. Need linear independence over j>=1 of six scalar sequences

  1, r_j, x^(j+1), x^(j+1) r_j, c_j, c_j τ_j.                     (2)

We prove this exactly by the different true outer cutoff scales and the shared 3/2 endpoint exponent, no symbolic determinant size choice or numerical parameter tuning.

### Elementary endpoint Mellin estimates

For nonnegative bounded kernel K actually supported y<=a0, positive near upper endpoint with comparable behavior K(y) ≍ (a0−y)^(3/2) as y↑a0, its moments satisfy

  K^*(p) ≍ a0^p p^(−5/2), p→+∞,

constants fixed K. Indeed scale y=a0(1−η). For η small, K comparable to η^(3/2), and (1−η)^(p−1)<=exp(−(p−1)η) gives upper integral O(p^-5/2), away from endpoint exponential negligible. Lower bound by η∈[1/p,2/p], where (1−η)^(p−1) has fixed positive lower bound for p large, K ≳p^-3/2 and interval length1/p. In normalized positive Mellin probability y^(p−1)K(y)dy / K^*(p), that endpoint layer carries probability bounded below by fixed positive constant; any fixed distance away from endpoint has exponentially vanishing probability. Thus for β>0 the ratio K^*(p+β)/K^*(p) tends a0^β, and gap

  a0^β − K^*(p+β)/K^*(p) >= C_β/p >0 for all large p

by integrating a0^β−y^β on this layer, which there is bounded below by const/p (mean value at positive a0).

Clear P_clip has a0=1 and endpoint exponent 3/2 by actual derivative −4/π sqrt(1−y²) anchored at cutoff. Mixed C has a0=u<1 and same exponent 3/2 by its literal chord derivative above and C(u)=0 (other root ℓ<u, u>0). Thus

  r_j→1,      1−r_j >= c/j;
  τ_j→u^β,    u^β−τ_j >= c′/j;
  c_j ≍ u^(2j) for large j.

In particular c_j→0 exponentially, x^(j+1)/c_j→0 exponentially since ρ<u, and r_j nonconstant (strictly below1 at every finite j).

### Independence

Suppose fixed real coefficients satisfy A+B r_j+x^(j+1)(C+D r_j)+c_j(E+Fτ_j)=0 for all positive integer j. Limit j→∞ gives A+B=0. The exponential-small remaining terms cannot cancel B(r_j−1) of magnitude >=const/j unless B=0; hence A=B=0. Divide surviving equality by c_j>0. Since x^(j+1)/c_j exponentially small, limit gives E+F u^β=0; gap lower bound for τ implies F=0, hence E=0. Remaining C+D r_j=0 all j, r_j nonconstant, forces C=D=0. This proves (2) linearly independent.

Consequently there exist six distinct finite positive indices j_1,...,j_6 whose 6×6 evaluation matrix on (2) is nonsingular. Indeed if every finite set of column evaluations spanned proper subspace in R^6, all evaluations would lie in one proper span and some nonzero linear relation among the six sequences would hold. Choose such six indices by this existential finite linear algebra, no computation. Add j0=0. There is no claimed explicit degree bound or near-optimized mask amplitude; finite sufficient existence adequate. Use exactly this finite column set for rows above.

## 3. Cofactor null, two compact primitives and double cross hull

For the 6×7 entire row matrix ordered b=0 triple then b=β triple, let N_j be usual alternating signed 6×6 cofactors (column index sign with first column j0=0 positive). Cofactor row cancellations exact entire. Each determinant term contains four polynomial factors and exactly two cross-row factors supported in log J, hence is bilateral Laplace transform of a real compact distribution supported in J+J=[−2log u,−2log ℓ]. Products of these entire transforms are compact convolutions. Thus every N_j comes from a real compact distribution with this same hull.

At p=0 unshifted rows vanish to first order except the j0 column bounded; shifted rows bounded. Therefore every N_j=O(p²) (at most one of three unshifted rows can use column0), and N_0=O(p³) with **nonzero p³ coefficient** by section2 nonsingular six-column confluent determinant. Divide all N_j by p² without enlarging support: the original compact distributions have vanishing total mass and first moment by these zeros. Convolve with Heaviside to take an antiderivative supported in same hull (outside upper end tail is zero total mass, below lower end zero). First primitive total mass zero because N_j=O(p²), so repeat. Two compact primitives give transforms N_j/p², still on closed J+J, divisions removable at0. This is the same real compact distribution primitive method previously dual-reviewed for the strict log Mellin alias.

Condition (1) is exactly strict width slack log(S/L)>|J+J|. Choose a common smooth nonnegative unit compact bump ψ, translated with narrow enough support so J+J+supp ψ lies strictly inside [log L,log S]. Let g_j be convolution of twice primitive with ψ, ordinary real smooth bounded compact functions supported in (log L,log S), transforms

  P_j(p)=[N_j(p)/p²] LT(ψ)(p).

All six row nulls persist since common scalar multiplication. In particular P_0(0)=0 and P_0′(0) is the nonzero p³ coefficient of N_0, because LT(ψ)(0)=1. No spectral endpoint atom or singular conditional density. Equality of width no smoothing reserve here; no assertion N_j derivatives bounded before smoothing or alias exactly at (1) contact.

Return to actual s:

  f_j(s)=s^(2j−1) g_j(log s),      F(s,z)=Σ_(selected j) z^j f_j(s).

Then ∫ s^(−p−2j) f_j(s)ds=P_j(p) exactly by ds=s dlog s. For each actual physical component K=P_clip,ρ²P_clip(·/ρ),C, define Y_K(r)=∫K(rs)F(s,r²)ds. Ordinary Mellin transform Re p>0 equals Σ K^*(p+2j) P_j(p), vanishes by b=0 rows (multiply back common row factors). Tagged power-weighted response Y_{K,β}(r)=∫s^β K(rs)F(s,r²)ds has Mellin transform Σ K^*(p+2j)P_j(p−β); on Re p>β let ζ=p−β, exactly the b=β rows multiplied back d(ζ), H^*(ζ+β), common inner factor ρ^(ζ+β), cross factor 1/(ζ+β), hence zero. Actual Fubini justified by positive compact s range, polynomial finite radials, bounded compact-upper-supported K. Both real radius responses continuous all r>=0, bounded near0, upper compact support, so Mellin uniqueness along one vertical line in respective right half-plane (ordinary Fourier in log radius of an L¹ weighted response) gives exact

  ∫ H_ρ(rs)F(s,r²)ds=0,
  ∫ s^β H_ρ(rs)F(s,r²)ds=0  for every real r>=0 .                  (3)

This is simultaneous **physical clipped real** null, not just native/central-germ or D-finite indicial null. Three component identities used solely as stronger sufficient cancellation of one physical annular kernel in both tag and untagged weighting.

True spectral DC pairings of f0 are

  ∫f0(s) ds=P_0(0)=0,
  ∫log(s/s_ref) f0(s)ds=−P_0′(0)!=0.                               (4)

No target contrast erased by common unit smoothing/translation. Tagged mass moment ∫s^β f0=0 also follows from second actual (3) at r=0; don't assume otherwise.

## 4. Positive compact true joint lift, actual complete two-category equality

Choose real nonnegative smooth unit spatial bump χ compact strictly inside admitted spatial reserve, base p0 smooth nonnegative unit density positive on supp χ. Define bounded real signed joint density

  v(s,x)=Σ_(selected j) f_j(s)(−Δ_x)^j χ(x).

All finite spatial derivatives bounded compact (maximum j finite, not optimized). Its true spectral marginal f0(s)ds since ∫χ=1 and higher spatial derivatives integrate zero. Thus total signed mass zero and actual pure spectral log contrast nonzero by (4). Ordinary actual pre-square Fourier (3) multiplied by χhat zero; tagged weighted actual pre-square Fourier h(s) weighting equals second (3) times S^-β χhat, also zero. Consequently ordinary total, actual tagged T, actual residual O=total−T and true pooled MISS all have zero signed mean differences at every pose. This uses same true unit incidence, legal mask 0≤h≤1 and same known physical capture kernel; no additional measured optical branches.

Choose positive normalized whole-bracket spectral baseline q0(s), e.g. uniform, and P0=q0 p0 ds dx; q0 and spatial density supply strict reserve on compact support of v. For sufficiently small ε>0, true P±=(q0 p0±εv)ds dx are nonnegative compact unit probabilities with unknown differing true spectral marginals. All complete actual category fields identical and true scalar log difference 2ε∫log f0 !=0 by (4). Actual legal h fixed same in worlds. Finite positive pair proof, not lack of sufficient reconstruction formula.

## 5. Exact partial design consequences and limitations

For β=2 the actual tagged leading odd scalar is ∫s h(s)dP = S^-2 ∫s³dP, so true cubic always identified with that fixed tag; β=3 cubic follows from actual tagged mass. Both also retain baseline 1,s. Under (1), log fails despite those known rows; in the four-dimensional original target space span{1,s,s³,log(s/s_ref)} the identifiable part for these two fixed masks is exactly span{1,s,s³} (our log alias must preserve already identified rows by exact field equality). Additional pure spectral functions such as h itself observed; no general classifier of all spectral weights for these masks. For general β>0 theorem only excludes log and establishes one actual positive two-category null, without asserting cubic elsewhere.

No claim this defeats arbitrary polynomial or rational masks, fixed-power masks outside strict wide band (1), or a freely chosen optimal one-label design. The rank proof selects a finite unspecified degree by exact sequence independence, not a numerical degree sweep or uniform conditioning claim. This is a genuine full-field lower for this fixed family, unlike the earlier first-DC-only obstruction; may coexist with other one-label designs on same band that recover both. No count rate, covariance, shear, arbitrary unknown pupil, hardware or optical execution. Independent mathematical/physical review requested.
