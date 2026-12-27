<!-- Independent mathematics and physical scope reviews PASS; dependency v218 independently qualified. Alternative concise proof of existing theorem, not a new threshold. Raw scalar contact references point to v193/v194. Historical proofs retained. -->

# Concise replacement proof of accepted finite-step deterministic joint cubic/log design threshold (v213/v215) using finite-island log peeling

**Author proof simplification, NOT a new theorem claim or class upgrade.** The previously independently accepted v213 binary exact width result and v215 three-color universal/restricted minimum remain intact, including their branching gap graph and generic endpoint choices in historical proofs. The new finite-island log classifier makes those branches unnecessary. This short proof depends on the independently reviewed finite-island log theorem (acceptance to be verified before promoting simplified text); separate review of this copy requested. No arbitrary measurable/nonbinary mask result, covariance, counts, device, optical execution.

## 1. Exact known model, prior theorems and statement

Known calibrated normalized hard annulus with fixed 0<rho<1, ell=(1−rho)/2,u=(1+rho)/2, positive calibrated full cutoff bracket [L,S], unit true admitted gain, zero displacement, registered finite native square, common compact spatial support with interior, broad arbitrary nonnegative true unit joint incident probability P(ds,dx) with unknown spectrum. Actual complete exact category HIT mean fields on nonempty real 2D open pose patch. A finite-step deterministic HIT assignment partitions nondegenerate spectral-log interval interiors into finitely many positive-width consecutive cells, assigns each one of finitely many fixed mutually exclusive colors (tags plus one ordinary residual), arbitrary specified assignment at finitely many seams. Same actual conditional spatial capture kernel for every color, one exhaustive actual outcome per true incident among color HIT or one pooled true MISS. No extra observed component, wavelength value or retained-count normalization.

Define log coordinate x=log(s/L)∈[0,W],
    W=log(S/L)>0, d=−log rho>0, b=log(u/ell)>0.
Target raw true incident pair (∫s³dP, ∫log(s/s_ref)dP).

Accepted author sources:
- v213 SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_SHARP_JOINT_CUBIC_LOG_WIDTH_THRESHOLD.md (binary deterministic joint iff W<d+min(d,b), equality fails).
- v215 SCIENCE_HARD_ANNULUS_THREE_CYCLIC_COLORS_EXACT_DETERMINISTIC_STEP_0_1_2_MIN.md (cyclic three colors universal). Both independently math/physical accepted per root; retain earlier proofs.
- Recently derived finite actual interval+singleton pure log classifier SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT.md (19399 B). It gives exact raw log identification iff each actual nondegenerate interval width log <b, arbitrary many separated intervals and singleton colors; specifically strict narrow interval hulls imply suff even for arbitrary compact subsets with gaps. This new optical lemma replaces branching log graph in both prior proofs. Use only upon its independent qualification.
- Earlier exact local cubic alias and separated clear-threshold recovery for finite actual interval sets SCIENCE_HARD_ANNULUS_FINITE_INTERVALS_EXACT_CUBIC_AND_EXPOSED_SINGLETON_CHAINS.md (math audit PASS), plus two orientation disconnected contact author SCIENCE_HARD_ANNULUS_TWO_NARROW_CLOSED_ISLANDS_EXACT_CUBIC_AND_SINGLETON.md. Pure log local alias SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS.md. All actual raw scalar, not a conditional covariance transfer.

Restricted exact theorem restated (not new):
    one finite-step binary deterministic tag joint recovery iff W<d+min(d,b);
    m_det,step(W)=0 if W<min(d,b),
                 =1 if min(d,b)≤W<d+min(d,b),
                 =2 if W≥d+min(d,b).
Here m counts ADDED ideal HIT labels, excluding one residual ordinary HIT and the pooled true MISS. All widths strict, no universal two-tag lower beyond finite-step deterministic exclusive class.

For each fixed assigned color, actual positive submeasure P_c(ds,dx)=1_{c assigned(s)}P(ds,dx) has exact measured ordinary capture field T_c(p) for that submeasure. Its finite prewindow mass is inferred from actual full field (native square deconvolution/known positive-pupil DC), no normalization by retained counts. We work with raw unnormalized submeasure scalar integrals, sum across colors. For sufficiency, choose explicit half-open stripe assignment (last includes final endpoint) and take known compact containing E_c UNION OF CLOSED STRIPES. These containing closures may share across colors at seams, but true atom assigned only once. Recover on the larger closed containing supports; no seam atom ambiguity assumed away for suff. For necessity, actual local positive signed perturbations use ordinary spectral densities with no endpoint atoms, so arbitrary assignments at finitely many points irrelevant.

## 2. Binary NECESSITY, short proof from actual local aliases

Take any finite-step binary assignment, merge adjacent interiors of same color (ignore isolated seam labels). For c=0,1 let K_c be compact union of closed nondegenerate interior cells of that color in log x coordinate. These K cover [0,W], omitting endpoint-only labels from the closure representation (all points are endpoints or interiors of positive-length cells and covered by some cell closure).

If a same-color pair x,x+d in K_c exists, the actual raw cubic local alias is established: if both in one cell closure its width≥d gives connected strict/contact alias; if in different actual intervals the scaled overlap or exact one-sided endpoint contact pair alias embeds. Every such coefficient witness ordinary bounded density with no spectral atoms, strictly on its two actual cells up to null seam points. Hence binary joint recovery NECESSARILY
    K_c∩(K_c+d)=empty,   c=0,1.                                (2)
This is ACTUAL full-category obstruction: local joint signed perturbation changes true cubic, actual total ordinary response zero, tag h constant a.e. on its supports so same single category response zero (and others unchanged); positive reserve yields normalized unknown joint pair. Not assuming a sufficient geometric gap condition is necessity in arbitrary masks. If a color lacks positive-width cells, other entire band interior; same reasoning ordinary alias.

At any genuine boundary x between adjacent different-color nondegenerate interiors, x belongs to both K_0 and K_1. If x≤W−d, then x+d∈[0,W] belongs to at least one K_c; since x∈that K_c, (2) violated. If x≥d, similarly x−d. Thus every genuine boundary in any cubic-identifying assignment must lie strictly in

    ( W−d, d ).                                                 (3)

If W≥2d then interval (3) empty: no genuine boundary permitted, so entire band interior one color and width≥d gives connected cubic alias. This includes W=2d exactly, no seam assignment rescue.

If d+b≤W<2d (possible only b<d), then W−d≥b>0. By (3) first wing (0,W−d) has no genuine color boundary, hence all its positive-width interior same color a.e., length≥b. It contains actual cross-contact width b subinterval (closed endpoints may differ label, null for ordinary density); previously accepted unspun pure spectral log alias at/above cross contact uses compact bounded ordinary spectral coefficients on that subinterval, mass zero and true log contrast, actual radial annular transfer identically zero. Embed there; tag constant a.e., full total+that color fields equal, residual/MISS equal. Exact W−d=b also fails (closed contact coefficient source has no spectral atoms, no smoothing slack needed).

Combining gives W<min(2d,d+b)=d+min(d,b) necessary. This uses only actual local aliases plus shared closure boundaries, no abstract shift graph failure. For W≤d condition automatically possible in width sense (suff below).

## 3. Binary SUFFICIENCY, one elementary stripe construction for entire allowed width

Assume W<d+min(d,b). Choose

    A_0=max(0,W−d),   A_0 < c < min(b,W/2).                     (4)

This open interval is nonempty: if W≤d then A0=0<min(b,W/2); if W>d, inequality gives W−d<b and W<2d gives W−d<W/2. Choose any such c (no generic relative threshold choices). It is positive, less than b, and W−c<d. Use EVEN total number N≥4 of stripes. First and last each width c; N−2 intervening equal positive widths

    y=(W−2c)/(N−2) < b                                         (5)

by taking even N sufficiently large. Assign successive stripes alternating colors 0,1 starting from 0, so final stripe color1 (N even). Define each cell half-open on right except final closed right endpoint; seam belongs right cell, first0 included, final1 included. This is explicit valid deterministic finite-step mask; all cell widths positive, no overlap or unassigned points. Distinct same-color cells separated by nondegenerate opposite color cell. Whole containing color-0 log HULL [0,W−c] (it excludes last width c stripe), color-1 hull [c,W] (excludes first). Both widths W−c<d by (4). Thus actual strict clear bracket cubic theorem identifies raw true cubic of each category on its containing hull even if all holes, arbitrary atom assignments in actual support. No same-color shifted pair at contact, even on closures.

Every actual closed stripe width is c or y, both <b. Finite-island log theorem applies to each category's finite compact union of these narrow stripes, including arbitrary true atoms at assigned seam endpoints through conservative containing support. Thus true raw log integral of each category identified. Sum both raw cubic rows and log rows to obtain original incident pair. This one construction covers all W satisfying bound, including b>=d and W small where midpoint was easier. Unlike accepted historical unequal-edge proof, edge widths may be EQUAL, no generic inequality between partition endpoint differences and b, no need one-branching/no-loop cluster rank: the independently proven lowest-island actual cross peel already handles every finite narrow stripe list, even globally overlapping cross thresholds.

This is the same theorem as accepted v213, shorter sufficient proof (not different class or numerical choice).

## 4. Three colors universal for all finite W, simplified log step

For arbitrary finite W pick n≥0 sufficiently large so
    y=d/(3n+3/2)<b.
Partition [0,W] into N=ceil(W/y) cells indexed j=0,...,N−1 of length y except last positive truncated length; half-open on right except last endpoint included exactly once. If W/y is integer, final interval full width y; no zero cell. Assign deterministic color j mod3 (0 residual, 1 and2 extra HIT labels). Can also choose y<W/3 to have all three assigned nondegenerate stripe types; not needed for suff. Every same-color closed stripe length≤y<b, separated from next same-color stripe by two full intervening stripes (positive gaps; truncation only at end). Use known compact containing closure for each actual color submeasure; boundary assigned once, no double-count.

For any real log x,x′ in same-color closure, difference x′−x=3k y+δ with k integer, |δ|≤y, including same cell and truncated last. Since d=(3n+3/2)y, distance from d to nearest 3k y equals (3/2)y. Thus
    |(x′−x)−d| ≥ y/2>0.
Exact positive margin, so SAME-color compact containing support STRICT clear shift-separated. Finite disconnected clear cubic theorem gives raw cubic of each color. Finite-island log theorem now directly gives raw log of each because every actual closed stripe narrow <b; no need prove a matching lower+upper threshold graph (historical v215 proof valid but unnecessary). Sum all unnormalized color integrals. One exhaustive outcome T1,T2,O,or true pooled MISS per true incident, same kernel, no additional observed branch/wavelength. Exactly two added labels suffice for ANY finite W. This is accepted v215 universal design with its simpler actual log proof.

## 5. Exact restricted minimum and theorem dependencies

With zero added labels ordinary source full connected admitted band. Prior accepted continuous raw moment chart gives ordinary cubic iff W<d and log iff W<b (nonidentification at exact contacts via actual positive spectral aliases). Thus zero labels exactly W<min(d,b). Binary iff result §§2–3 gives one label sufficient below second strict threshold, impossible at/above. Three-color §4 gives universal at most2 added labels. Thus restricted finite-step deterministic exclusive class minimum as in §1. Equality at either threshold falls on larger count side. Neither proof says arbitrary stochastic nonbinary h, infinitely fine measurable selector, noncontiguous set without full interval cells, or freely designed fixed known arbitrary mask need that many labels.

For direct dependency review: new finite-island log lemma recovers each narrow actual island's log by genuine lowest-only partial physical gap, native upper/lower reconstruction of its true clipped cross group field, aggregate zero, then subtract true group cross from working equation. It is not merely a row-rank replacement theorem and does not rely global hull cross narrow. All local alias necessity remains as previously reviewed, including endpoint contact and unknown true joint spectrum. This source is a paper-readable AUTHOR SIMPLIFICATION of fully reviewed historical v213/v215; log classifier dependency must itself have independent math/physical acceptance before simplified proof promoted. No earlier graph proof discarded. New proof review requested of elementary edge choice, closure/seam guards, exact three-color margin and inherited theorem scope only.

No simulation, optical execution, practical hardware/cost/noisy inference, covariance, arbitrary masks or class upgrade. Historical accepted proofs remain source of exact prior claim; current simplification only streamlines actual sufficient and necessity arguments.
