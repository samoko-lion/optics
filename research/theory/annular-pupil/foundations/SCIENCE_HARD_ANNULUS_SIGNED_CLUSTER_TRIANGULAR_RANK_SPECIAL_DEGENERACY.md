**Archive status 2026-12-24: independent mathematical and physical-scope reviews PASS within the stated model.** Original historical candidate language below is retained with this updated review status. No physical validation, priority certification, or execution follows.

# Hard-annular gap-row rank algebra: signed transition clusters, triangular sufficiency and an exact special degeneracy

**Short exact algebraic corollary candidate for independent review.** The hard-annular mixed-cross lip-average theorem gives actual signed weighted source rows on fixed true uniform-status gaps. Treat their changes as signed transition-cluster increments. Distinct outer-event clusters provide a simple triangular sufficient rank test except for a particular possible cancellation at rho=1/sqrt(2). An exact two-window example realizes that rank degeneracy despite distinct outer clusters. This is rank algebra of the recovered gap rows only, not a necessary full-law classifier, optical alias, new rate or device claim. No execution.

## 1. Fixed physical gap rows and the signed incidence matrix

Use the actual known normalized hard-annular pupil and exact mixed-cross gap-row theorem

SCIENCE_HARD_ANNULUS_MIXED_CROSS_GAP_LIP_AVERAGE_EXACT_RANK.md.

Its actual specific hypotheses are fixed known obstruction 0<rho<1, containing spectral windows [l_i,u_i] on a common fixed positive compact incident band, true calibrated normalized pupil/square, union HIT label, broad compact independently measurable conditional spatial source laws and exact complete pose fields. It extracts exact signed source-characteristic rows from actual real uniform-status optical gaps via native partial-cross upper/lower origin-side lip average (rho² when not extinct) followed by same-frequency positive/negative optical average. There is one actual union HIT mark or other HIT/true pooled MISS, no separately observed optical branches.

Use z=rho², Z=1−z, ell=(1−rho)/2, u=(1+rho)/2. To avoid ambiguity u_i denotes window upper endpoint while u is the actual cross-upper threshold factor. For each group i the four transition intervals are

outer O_i = [1/u_i,1/l_i],
cross upper X_i = [u/u_i,u/l_i],
inner P_i = [rho/u_i,rho/l_i],
cross lower L_i = [ell/u_i,ell/l_i].

Merge all overlapping or touching intervals into connected clusters, ordered from highest to lowest radial frequency. Include the zero-weight lower-cross intervals in the clustering: even though they do not change the recovered row, no real uniform-status gap is available inside their transition intervals. Adjacent distinct clusters have strictly positive real gaps. Take every such between-cluster gap plus a central gap below the lowest threshold cluster. Values above the highest cluster give zero row. This is a fixed finite geometry, with conservative intervals based on containing windows regardless of selected subsets.

On the true gap just below a given cluster, the exact recovered normalized source row for each selected group i is

r_i=[1_(outer active)+z 1_(inner active)−2z 1_(cross nonextinct)]/Z.

This is the mixed-gap theorem's exact row; cross partial and saturated count equally after the two-lip average, not because their physical real-gap values agree. Define row indices o_i,x_i,p_i,b_i for the cluster containing O_i,X_i,P_i,L_i respectively. As radius decreases past these clusters, an outer branch enters the row with +1/Z, an inner with +z/Z, and the cross becomes nonextinct from above its upper transition with −2z/Z. Passage of its lower/partial-to-saturated threshold has no new row coefficient. Thus the unnormalized signed increment matrix A has columns

A_{:,i} = e_(o_i) − 2 z e_(x_i) + z e_(p_i),                 (1)

where e denotes the standard basis vector of cluster rows. Contributions in the same row add with their physical signs. The recovered rows immediately below clusters are cumulative sums of these increments, normalized by Z. If L_c is the fixed unit lower-triangular all-ones cumulative matrix on clusters, the gap row matrix is L_c A/Z. In particular it has exactly the same column rank as A (include the central last-row gap; the optional all-extinct zero row above the first cluster makes no difference). The row sums of each column of A are 1−2z+z=Z, giving the true normalized all-central row equal to one. This is the hard counterpart of known positive branch-edge cluster algebra, but includes genuine signed cross cancellation. Lower-cross transitions can merge other cluster rows through overlap, and are accounted for in the clustering even though their direct coefficient is zero.

## 2. Distinct outer clusters give a simple triangular sufficient rank test

For each fixed group all interval endpoint factors obey 1>u>rho>0. Hence as radius decreases its outer O_i appears no later than its cross-upper X_i, which appears no later than its inner P_i. More precisely their respective lower and upper endpoints are scaled by the same fixed factors, so if the intervals are in different connected clusters their order is forced; if they overlap or are bridged by other intervals, they share a cluster. Thus

o_i ≤ x_i ≤ p_i.

The relative position of lower-cross L_i is immaterial to the direct signed column formula; it can cause cluster mergers and is already in the true cluster partition.

Assume all o_i are **distinct**. Sort columns by increasing outer row index (highest to lowest), and take those rows in the same order as a square minor of A. Because every nonzero contribution of a column lies at or after its own outer cluster, this minor is lower triangular. Its i-th diagonal is exactly

1                       if x_i>o_i (thus p_i≥x_i>o_i),
1−2z                    if x_i=o_i<p_i,
1−z                     if o_i=x_i=p_i.

The impossible ordering p_i=o_i<x_i is not used. Both 1 and 1−z are nonzero for an actual 0<rho<1. Therefore:

**Simple sufficient interval criterion.** Distinct outer clusters imply full column rank of the hard-annular gap-row matrix for every fixed rho≠1/sqrt(2). At rho=1/sqrt(2) the same proof works if no group has o_i=x_i<p_i. In either case the exact prior mixed-gap theorem gives the corresponding selected source moment rows from the actual full union law.

This is a sufficient criterion, not necessary. If outer clusters collide, other signed rows may still give full rank. If one of the displayed diagonal entries vanishes, the chosen minor is singular but the whole matrix might still be full rank through other rows. The physical range rho<1 also keeps Z nonzero; the special obstruction is specifically 1−2rho²=0, not pupil normalization degeneration. No generic rank claim under arbitrary changing cluster order.

## 3. Exact example of genuine gap-matrix degeneracy at the special obstruction

Set fixed rho=r=1/sqrt(2), so z=1/2, u=(1+r)/2 and ell=(1−r)/2. Use two disjoint fixed windows

[l_1,u_1]=[1,6/5],       [l_2,u_2]=[3/2,15/8],

within a known fixed admitted [1,2]. This is a symbolic exact optical geometry; no practical spectral recommendation. The true transition intervals are

group 1:
O_1=[5/6,1], X_1=[5u/6,u], P_1=[5r/6,r], L_1=[5ell/6,ell];

group 2:
O_2=[8/15,2/3], X_2=[8u/15,2u/3],
P_2=[8r/15,2r/3], L_2=[8ell/15,2ell/3].

All required order facts follow exactly, for example from 2/3<r<5/7 (square both sides against 1/2), and the consequent 4/5<u<1 and ell<1/6:
- O_1 and X_1 overlap since u>5/6 follows from r>2/3. Their combined range starts at 5u/6, strictly above r because 5u/6>r is equivalent to r<5/7.
- P_1 overlaps O_2 because 5r/6<2/3 (r<4/5) and 8/15<r. O_2 overlaps X_2 since 8/15<2u/3 (u>4/5). X_2 overlaps P_2 since 8u/15<2r/3 (r>2/3). The intervals' other endpoints have the required overlap order directly from r<u<1. Thus these four intervals lie in one combined cluster whose lower edge is 8r/15 and upper edge r. None reaches the earlier O_1+X_1 cluster because r<5u/6.
- The two lower-cross intervals L_1,L_2 lie below ell<1/6<8r/15 (r>2/3), and are strictly separated since 2ell/3<5ell/6. Therefore they neither bridge the first two clusters nor merge with each other.

Hence all actual transition clusters descending by radius are

C_1: O_1+X_1,
C_2: P_1+O_2+X_2+P_2,
C_3: L_1,
C_4: L_2.

The outer clusters o_1=1 and o_2=2 are distinct. But z=1/2 gives the actual signed increment rows

C_1: (1−2z, 0) = (0,0),
C_2: (z, 1−2z+z) = (1/2,1/2),
C_3,C_4: (0,0).

This is a true rank-one matrix, not just a bad square minor. After cumulative sum and normalization by Z=1/2, all gap rows are either (0,0) or (1,1). The two group constant source-moment rows are not separated by these specific gap averages, even with distinct outer clusters and strict gaps. The exact cancellation at rho=1/sqrt(2) is a property of the actual normalized pupil's weighted cross lip average.

Nothing in this matrix example proves an actual full-law alias. The nonaveraged/log-bearing branch information or data inside transition clusters may supply additional rows. In particular losing rank after arithmetic lip/signed averaging need not imply losing all information in the physical union field. We do not infer covariance nonidentifiability or a finite count failure from the degeneracy.

## 4. Scope

The rank result applies only to the fixed actual normalized hard annular geometry and gap source rows (including every true edge interval in the cluster partition), conditional on the accepted exact mixed-cross row extraction. It is a simple sufficient interval/weight test, with a concrete exact degeneracy of that method at a held obstruction ratio. No rank necessity outside it, no universal classification of partial mixtures or arbitrary mask observations, no finite-sample or moving-rho/window-gap rates, no device or practical measurement conclusion. Independent review requested of signed row increments, triangular ordering, and exact example cluster inequalities. No execution, data or numerical optical calculation.
