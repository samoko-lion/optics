**New recovery-stage document, independently statically audited; not an original historical byte stream.** Secondary finite-product calibration and menu model, not full optics. Local-to-global distinction, exact minimum when independent gains/complementary constraints, realized secant cover and uncertainty coupling, Chebyshev radii, strict compact target continuity, finite-net weighted greedy only against margin-qualified optimum. Use containing closed convex ball clipping; not arbitrary optics or cost ranking.

# Combined paid calibration and true-source constraints: local count versus global design

**Exact multilinear finite-mode model.** The observed science products are \(x_i=\theta_i g_i\), \(g=D\beta\) in the strictly positive gain box \(g_i\in[\gamma,G_{\max}]\). The true source constraint is \(H\theta=b\), optionally with a positive box; work on a fixed active face, relabeling its coordinates \(1,\ldots,m\), with \(\theta_i>0\) there. Exact free rows \(C_0\beta=y_0\) include the affine tangent constraints of \(\beta\). Extra paid known-excitation rows give \(z=M\beta\). Source and slope priors include the stated relative-interior local products; the exact summary mark law is determined by these products (and calibrated MISS mass). A true target constraint, not capture normalization, supplies b. All assertions remain within this model, not a statement about an additional full source image.

## 1. Local minimum count: pay for the unresolved regular gain quotient

Before adding the rows M let \(V=\ker C_0,\ Z=V\cap\ker D,\ W_0=D V,\ k=\dim W_0\). At a fixed positive-data state, put \(J=\operatorname{diag}(x_i/g_i^2)=\operatorname{diag}(\theta_i/g_i)\). The local unpaid gauge in slopes is
\[
 N=\ker(HJD|_V),\qquad Z\subset N,\qquad
 \dim(N/Z)=k-r,\quad r=\operatorname{rank}(HJ|_{W_0}).
\]
A paid design removes the local target tangent precisely when \(\ker(M|_N)\subset Z\), or equivalently \({\rm row}(D|_N)\subset{\rm row}(M|_N)\). Necessity/identification in this differential sense is for active positive products; exact local ambiguity when it fails needs the regular constant-rank hypothesis on the **post-payment** constraint map on the calibrated gain plane. When it holds, full column rank of that map in effective gain coordinates yields exact local inverse by the inverse/constant-rank theorem, without a global assertion.

At least \(k-r\) scalar rows are required to remove the full local tangent ambiguity, by rank-nullity on N. If all relevant gain functionals can be chosen, \(k-r\) suffice: choose a dual basis separating \(N/Z\), extended to rows on \(V\) annihilating Z. For a restricted actual menu, equality is attainable iff \(k-r\) allowed restrictions to N span \((N/Z)^*\) and individually annihilate Z there: if equality holds their common kernel in N must be exactly Z by dimensions. If the menu rows mix an invisible slope direction with the target direction, more paid rows may be needed to cancel it. For example \(N=\mathbb R^2,\ Z=\operatorname{span}e_2\), menu \(e_1+e_2,e_2\): the target quotient is one-dimensional, but both directions are needed. These are counts of supplied independent excitation rows, not literal read or detector counts.

## 2. Global positive criterion and an attained minimal count in a structured case

The exact abstract design test is secant separation. Form the set of slope differences \(\beta'-\beta\) from admitted pairs with the same \(x\) and \(y_0\) but different true \(\theta\). A chosen M suffices globally iff its kernel avoids this set. It is an exact criterion for the specified prior and products, but not a prescription for finding all secants.

There is a useful sufficient structural check. Let \(W=D(\ker C_0\cap\ker M)\) be the residual gain subspace. If two states have the same \(x>0\) and both calibrations, then
\[
 0=H(\theta-\theta')=H\operatorname{diag}\!\left(\frac{x_i}{g_i g_i'}\right)(g'-g),
 \qquad g'-g\in W,
\]
and the diagonal is strictly positive. Thus global injectivity follows if \(H\Lambda\) is injective on W for every positive diagonal \(\Lambda\), or only for those certified secant diagonals. For unrestricted positive diagonals this sufficient criterion is exactly: no nonzero vector in W shares its sign pattern **including zero coordinates** with a nonzero vector in \(\ker H\). One direction uses that positive scaling preserves signs; conversely matching signs permit a positive coordinatewise rescaling. For normalization \(H={\bf1}^T\), any residual line spanned by a nonzero one-signed vector meets this check. General mixed-sign residuals may still be admissible if actual data/gain reserves bound the secant diagonals tightly enough.

If every active source coordinate has \(\theta_i\ge\tau>0\) and the gain box is fixed, all needed factors \(x_i/(g_i g_i')\) for matching x lie in \([\tau/G_{\max},\Theta_{\max}/\gamma]\), where \(\Theta_{\max}\) bounds the active coordinates. A positive lower singular margin of \(H\Lambda|_W\) over this compact box supplies global stability. For two **different** product vectors, write
\[
 H\operatorname{diag}(x'_i/(g_i g_i'))(g'-g)
       =-H\operatorname{diag}(1/g_i)(x-x').
\]
The actual factors on the left still lie in that box from \(x'_i=\theta_i'g_i'\). If the gain difference is \(L\,\delta y+w\) with \(w\in W\) and L a fixed bounded lift of all changed calibration products from the common affine prior, the infimum singular margin controls w by the product error and \(\|H\Lambda L\|\,\|\delta y\|\). Division by the true gain reserve then controls the target. For example with calibration unchanged and singular margin \(\sigma>0\),
\[
 \|g-g'\|_2\le \frac{\|H\|_{\rm op}}{\gamma\sigma}\|x-x'\|_2,\qquad
 \|\theta-\theta'\|_2\le\gamma^{-1}
           \big(\|x-x'\|_2+\Theta_{\max}\|g-g'\|_2\big).
\]
Apply only to admitted states; a bounded error or a deterministic near-fit on the paid raw mark means can then give a finite conditional certificate. It is not necessary to invert unrelated invisible components of \(\beta\).

**Exact global minimum in a simple positive design.** Suppose \(W_0=\mathbb R^m\) so active gains can vary independently locally, the admitted true source contains a relative open positive set of \(H\theta=b\), and \(q={\rm rank}(H)\). Assume the actual paid menu contains each coordinate-gain row \(d_i^T\) of D. Choose q independent columns \(H_J\), pay the \(m-q\) gain rows on its complement K. Then \(\theta_K=x_K/g_K\) componentwise and the unique \(\theta_J\) solves \(H_J\theta_J=b-H_K\theta_K\). This is global for every positive feasible gain/source and uses \(m-q\) paid rows. Equivalently the residual gain subspace is the coordinate space on J, where multiplying by any positive diagonal preserves injectivity. The finite error amplification for two feasible states is at most
\[
 \sqrt{1+\|H_J^+H_K\|_{\rm op}^2}\,
 \frac{\|\delta x_K\|_2+\Theta_{\max}\|\delta g_K\|_2}{\gamma}.
\]
When K is empty the admitted target is already fixed. Unpaid science products on J can give auxiliary gain information but need not be used to identify the target.

For the matching row-count lower, even for a general \(k\)-dimensional \(W_0\), restrict the slope locally to a k-dimensional affine slice on which D is injective, and the source to its positive relative interior of dimension \(m-q\). With p paid scalar products, the smooth joint observation map on this open slice has domain dimension \(k+m-q\) and output dimension \(m+p\). If \(p<k-q\), take a point of maximal Jacobian rank in that open set; this rank is constant in a neighborhood (a nonzero maximal minor remains nonzero). The constant-rank theorem gives a nontrivial same-product fiber. At fixed x and positive gains, identical target would force identical gains, and injectivity of the slice would then force the same state. Thus the fiber genuinely changes target and uniform global identification is impossible. In the independent-coordinate case \(k=m\) this proves the exact minimum \(m-q\). For a general projected gain space or restricted menu one needs a residual subspace satisfying the global secant test; a dimension count alone cannot give a global minimum.

## 3. Explicit full local rank at both points but two global solutions

Take two target coordinates \(\theta_1+\theta_2=1\) in a strictly positive region, gains \((a+t,a-t)\) with \(a\) in a compact positive interior interval and t in a small symmetric interval, both gains positive. Use one paid row \(y=a\). At any allowed nonzero sufficiently small t, the exact targets
\[
 \theta(t)=((a-t)/(2a),(a+t)/(2a)),\qquad \theta(-t)
\]
give the same positive products \(x_1=x_2=(a^2-t^2)/(2a)\) and the same paid reference product. They therefore give the same complete science/reference finite mark laws under the declared model, not just indistinguishable noisy estimates. At both distinct states the remaining scalar normalization map for fixed x,y,
\[
 F_x(s)=x_1/(a+s)+x_2/(a-s),
\]
has nonzero derivative \(F'_x(\pm t)=\pm2t/(a^2-t^2)\). Thus the one paid row removes the local gauge at **both** solutions, yet global calibration fails even with a positive convex gain prior and true simplex. A different single paid row \(y'=t\), if actually admitted, fixes the mixed-sign direction; the normalization is strictly decreasing in the remaining a and gives global recovery. This is why actual row geometry matters, not only count/rank. No runs, optical hardware or broadly applicable source calibration claim.
