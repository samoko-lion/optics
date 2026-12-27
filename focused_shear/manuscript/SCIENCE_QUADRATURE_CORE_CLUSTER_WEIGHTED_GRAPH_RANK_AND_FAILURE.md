**Archive status 2026-12-24: independent mathematical and physical-scope reviews PASS within the stated model.** Original historical candidate language below is retained with this updated review status. No physical validation, priority certification, or execution follows.

# Exact graph rank for the phase-core edge-cluster source-moment matrix

**New bounded linear-algebra corollary, pending independent review.** This characterizes the fixed matrix of extracted cluster signed-average source rows in the exact phase-core union-HIT theorem, not full-law identifiability when that matrix fails, not a new optical alias, finite-dose result or hardware design. No execution. The antecedent is `SCIENCE_QUADRATURE_CORE_FIXED_EDGE_CLUSTERS_EXACT_RANK_SUFFICIENCY.md`.

## 1. Actual radial intervals and graph construction

Use the actual known normalized phase-core D_1+iβD_ρ, c=β²ρ²>0, a_o=1/(1+c), a_i=c/(1+c). For each of K fixed disjoint selected containing windows [l_i,u_i], the two actual radial transition intervals are E_{i,o}=[1/u_i,1/l_i] and E_{i,i}=[ρ/u_i,ρ/l_i]. Partition their union into connected closed edge clusters, merging touching intervals as well. Under the change x=1/r these intervals become the outer copies [l_i,u_i] and inner copies [l_i/ρ,u_i/ρ], preserving connected components (reversing the real order). Each physical branch belongs to exactly one cluster. Let V be the set of these clusters and associate one directed multigraph edge e_i to each selected window: from its outer copy's cluster u(e_i) to its inner copy's cluster v(e_i) (allow loops and parallel edges). Direction follows increasing effective reciprocal cutoff x, but the proof needs no order restriction. Since x_inner≥x_outer, the construction is consistent with the actual branch geometry.

The cluster source-row matrix W has one column per e_i: a_o at u(e_i), a_i at v(e_i), or a_o+a_i=1 at a loop vertex. This is exactly the arithmetic signed-average coefficient matrix of the physical normalized OTF, not a replacement with independent branch observations. Multiplying the whole matrix by a_o^(−1)>0 gives the real weighted incidence matrix C with coefficients 1,c (loop 1+c); ranks agree. Graph connected components partition rows and columns into disjoint blocks; ranks add.

## 2. Exact rank characterization of each connected block

For a connected undirected multigraph component with v vertices and e edges (count every loop and parallel edge), a row vector x is in the left nullspace iff

                       x_{u(e)} + c x_{v(e)}=0

for every edge. For a loop this reads (1+c)x_u=0 and therefore forces that vertex, hence the entire connected component, to zero. For a nonloop, c>0 means each endpoint determines the other uniquely and a zero endpoint propagates zero along a component. Thus on a connected component the left nullspace has dimension at most one. Choose a spanning tree of the nonloop underlying graph. On this tree a root value determines every other value; a nonzero root gives nonzero values throughout. Traversing a tree edge in its assigned direction multiplies the value by −1/c, and traversing it in reverse multiplies by −c. An extra non-tree edge imposes consistency around its undirected fundamental cycle. For any oriented traversal of a cycle of length ℓ (including a loop of length 1 or a parallel-edge cycle of length 2) with f edges traversed in their assigned direction and b in reverse, the closure consistency multiplier is

                          (−1)^ℓ c^(b−f).

A nonzero propagated x exists iff this equals one on every fundamental cycle, equivalently on every cycle: necessity follows by multiplying the endpoint equations around a closed traversal; sufficiency follows from the tree propagation and checks on every non-tree edge. For a loop the one-edge closure is never one, in agreement with the direct equation; for parallel edges the two-edge cycle is included (same direction weights give one forward and one reverse, hence balanced). Reversing cycle traversal inverts the multiplier, preserving the classification.

Call a connected component balanced if every cycle satisfies that consistency condition (vacuously true on a tree or isolated vertex). Since c>0, any odd cycle is unbalanced. An even cycle is balanced precisely when c=1 or f=b. Then the exact real matrix rank on that component is

             rank(C_component) = v−1  if balanced,
                                  v    otherwise.

This follows from the established left nullity one or zero and ordinary matrix rank-nullity. It does not assume all graph components are simple.

In particular exact **full column rank** for the extracted row matrix occurs iff every connected component is a tree (including the trivial isolated case) or a unicyclic multigraph whose unique cycle is unbalanced. Indeed a connected component has e≥v−1, and trees have e=v−1 and rank=e; if e=v it is unicyclic, and the rank is e iff its cycle is unbalanced. If e>v, rank≤v<e necessarily. Loops contribute one cycle, and a parallel pair contributes a length-two cycle in this count. This is complete for the known matrix W only. It establishes when that particular exact rank sufficiency test is available, not a necessary condition for full observed optical laws to identify all targets.

## 3. Concrete rank failure although all selected windows are disjoint and individually outer-only narrow

Fix ρ=1/2, any β>0 and a known band containing [1,8] (e.g. uniformly positive q on [1,8]). Choose fixed selected containing windows

   W_1=[1,9/5],
   W_2=[21/10,13/5],
   W_3=[27/10,5],
   W_4=[51/10,8].

All are nonempty, ordered strictly disjoint, and each satisfies u_i<2l_i (equivalently ρu_i<l_i, the within-window narrow condition for the phase-core outer-only collar). In the reciprocal coordinate x=1/r their inner copies are

   W_1/ρ=[2,18/5],
   W_2/ρ=[21/5,26/5],
   W_3/ρ=[27/5,10],
   W_4/ρ=[51/5,16].

Exactly three connected branch-edge clusters result, in increasing x order:

- D_1=[1,9/5] is outer group 1 alone.
- D_2=[2,10] contains inner1, outer2, outer3, inner2, outer4, inner3. Explicit strict overlaps: inner1 intersects both outer2 and outer3; outer3 intersects inner2; inner2 intersects outer4; outer4 intersects inner3. Their union covers that closed interval.
- D_3=[51/5,16] is inner group 4 alone.

The gaps to the first and last are strict because 9/5<2 and 10<51/5. In actual radial order the clusters are [5/9,1], [1/10,1/2], [1/16,5/51], ordered descending; thus the example respects the exact optical cluster definition without any fictitious independent transition data.

The normalized cluster row matrix is exactly

           [ a_o    0   0    0  ]
       W = [ a_i    1   1   a_o ]
           [  0     0   0   a_i ].

The second and third columns are identical, and positive a_o,a_i imply rank three, strictly less than four. The graph consists of e_1 from D_1 to D_2, self-loops e_2 and e_3 at D_2, and e_4 from D_2 to D_3, connected v=3,e=4. The component is unbalanced by either loop, consistent with rank v. This is an explicit disjoint-window failure of the exact branch-cluster row rank test even when each selected window is individually narrow. No statement that the actual complete raw T/O/M union field fails to identify four selected covariances follows: other transition information or stricter actual selected supports might supply additional rows. Likewise this is not a construction of two positive equal-law optical sources. No arbitrary normalized pupil extension, device, finite-photon bound or optical run.
