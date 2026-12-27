**New recovery-stage document, independently statically audited; not an original historical byte stream.** Separate finite-dimensional product-model calibration analysis, not full diffraction. Scalar quotient row span iff under relative interior, common scalar product anchor, vector targets and true Jacobian gauge; exact simplex/equality example self-calibrates, fold counterexample & appropriate constraints/margins. Cost variance proxy only.

# Multiple shared slopes: target quotients, exact reference rank and paid conditioning

**Fixed, known excitations in a declared finite centroid-summary law.** There is an unknown shared slope vector \(\beta\in\mathcal B\subset\mathbb R^d\), constrained to an admitted convex compact state set. Independently paid reference stream j with known true excitation row \(C_j\) identifies a signed raw product \(y_j=C_j\beta\) in its exact mark law. A reference mark can, for example, have probabilities \((p_j\pm y_j/R_j)/2\) for two bounded signed HITs and \(1-p_j\) for true MISS; the fixed true incident n includes every outcome. The actual response calibration, registered source, incident spectrum and relation of all rows to the **same** \(\beta\) are assumed. Row rank is about those actual known rows, not nominal filters, actual detector read counts, or a generic unknown-pupil model. Any already known exact linear constraints \(C_0\beta=y_0\) can be included as free rows; for a relative-interior prior include rows spanning the orthogonal complement of its affine tangent.

## 1. One unknown source target and its exact slope quotient

First suppose the science product is \(x=\theta\,d^T\beta\), with true target \(\theta\in[-\Theta,\Theta]\) and a known physical reserve \(d^T\beta\ge\gamma>0\) throughout the admitted prior. Use \(C\) for the stack of paid and exact free reference rows, and y for their supplied products. Compute the exact feasible source target interval by
\[
 \mathcal B_{x,y}=\{\beta\in\mathcal B:C\beta=y,\ d^T\beta\ge |x|/\Theta\},
 \qquad
 \mathcal T(x,y)=\{x/g:g\in [\min_{\mathcal B_{x,y}}d^T\beta,\max_{\mathcal B_{x,y}}d^T\beta]\}.
\]
The endpoints are sorted by the sign of x; if x=0 then \(\theta=0\). Convexity makes the gain image a genuine interval. Empty means the products and declared prior are incompatible. These extreme gains are linear optimization over the actual prior fiber, not optimal detector weights.

If \(d\in{\rm row}(C)\), find \(C^T w=d\); the exact actual effective gain is \(w^T y\) and \(\theta=x/(w^Ty)\). No reconstruction of slope directions orthogonal to the science target is needed. Conversely if \(d\notin{\rm row}(C)\), choose \(v\in\ker C\) with \(d^Tv\ne0\). At a relative-interior \(\beta_0\) of a prior with the declared affine tangent and a sufficiently small nonzero interior \(\theta_0\), use \(\beta_1=\beta_0+\lambda v\) and \(\theta_1=\theta_0\,d^T\beta_0/(d^T\beta_1)\). For sufficiently small \(\lambda\ne0\) the physical reserves and the rectangular source range persist, and the whole declared science and reference mark laws agree while the targets differ. Thus the row-span guard is necessary and sufficient for uniform identification in this scalar quotient class. A specialized prior coupling \(\theta\) and \(\beta\), calibration restrictions at an isolated boundary, or an optical law carrying extra source information is outside this necessity argument.

## 2. One common source scalar, several science products: the intersection is the relevant rank

Suppose instead \(x=\theta D\beta\) with known science rows D and the **same** \(\theta\) on all those rows. This is a fixed-mode assumption on science, not implied by separately calibrated photometry. For example if a declared science direction \(\ell_0^TD\beta\ge\gamma>0\), then x=0 forces \(\theta=0\), and for x≠0 the inverse source scalar \(\lambda=1/\theta\) has a fixed observable sign. Its exact feasible interval is the projection of
\[
 \left\{(\lambda,\beta):\ \beta\in\mathcal B,\ C\beta=y,\ D\beta=\lambda x,\
     \operatorname{sign}(\lambda)=\operatorname{sign}(\ell_0^Tx),\
     |\lambda|\ge1/\Theta\right\}
\]
onto \(\lambda\), and take reciprocal endpoints. With no fixed nonzero science direction, retain the actual sign branches; zero x can then be ambiguous if \(D\beta=0\) is admitted. Convexity only gives an interval within a declared sign branch.

Put \(S={\rm row}(D)\cap{\rm row}(C)\). At an actual state, a common anchor \(h=D^Tu=C^T w\in S\) with \(h^T\beta\ne0\) determines \(\theta=(u^T x)/(w^T y)\). If every such h annihilates an interior state \(\beta\), then \(D\beta\in D(\ker C)\): the orthogonal complement of \(D(\ker C)\) consists exactly of u with \(D^Tu\in{\rm row}(C)\). Choose \(v\in\ker C\) with \(Dv=D\beta\). Then the slope state \(\beta+\epsilon v\) and target \(\theta/(1+\epsilon)\) preserve every observed product and whole paid mark law at sufficiently small \(\epsilon\), for nonzero interior target and physical state. Thus lack of any working common anchor gives a sharp local ambiguity at such states, not necessarily at prior boundaries. Generically a nonzero S suffices outside its common annihilator; robust uniform recovery requires a margin away from that annihilator. On a convex compact \(\mathcal B\) disjoint from \(S^\perp\), strong separation of the projected set \(P_S\mathcal B\) from zero supplies one fixed \(h\in S\) with \(h^T\beta\ge\gamma_h>0\). No requirement to learn the whole row space of D when one such anchor is enough.

## 3. Minimal actual paid directions, not number of fitted slopes

Let \(S_0={\rm row}(C_0)\) be the free exact row space and \(\mathcal M\) the menu of truly available calibrated excitation rows. For a specified collection T of individual effective gain directions needing uniform exact calibration, the minimum number of paid rows is
\[
 \min\{|J|:\ T\subset S_0+\operatorname{span}\{m_j:j\in J,\ m_j\in\mathcal M\}\}.
\]
If the menu cannot give the span, the count is infinite. In the quotient by \(S_0\), it is at least \(\dim(\pi T)\); equality holds iff available quotient rows lying **inside** the target subspace span it. Necessity at equality follows because that many independent paid rows can span no larger subspace; sufficiency is selecting a basis. For one scalar denominator with available rows \(e_1,e_2,e_3\) but target \(d=e_1+e_2\), the true minimum is two, not one and not all three. A genuinely available \(e_1+e_2\) would reduce it to one. In the common-scalar multi-science case, replace target-space containment by existence of a common anchor with the required margin, since knowing every science gain is excessive. These statements require actual positive or otherwise admissible paid rows in \(\mathcal M\), although their *reconstruction* is allowed to be signed. One spectral preparation can provide more than one calibrated row if its actual law separately identifies them; conversely a detector port name is not evidence of an independent row. This theorem counts independent supplied row directions only.

If the true science unknown is a vector z, rather than the same scalar \(\theta\), then even perfect knowledge of \(\beta\) cannot eliminate unidentified source modes. For a fixed calibrated state and science map \(x=B(\beta)z\), a linear target \(l^Tz\) on a broad interior prior requires \(l\in{\rm row}(B(\beta))\), by the independent kernel test. The common-scalar quotient does not supply such missing science directions.

## 4. Conditioning and the proper count comparison

For a fixed scalar gain and paid y covariance proxy \(\Sigma\succ0\), omit free zero-variance rows by working modulo their span. For required \(C^T w=d\), the least quadratic coefficient debit is
\[
 \min w^T\Sigma w
 =d^T(C^T\Sigma^{-1}C)^+d,\qquad
 w_*=\Sigma^{-1}C(C^T\Sigma^{-1}C)^+d .
\]
This follows by Euclidean least norm after whitening; use the actual covariance for an exact variance minimum, or independently qualified covariance upper bounds for a sufficient proxy. It measures conditioning of the **target** gain, not generic inversion of every slope; exact row-span membership with large signed coefficients is not good finite calibration. In the multi-science quotient use \(D^Tu=C^Tw=h\) with uniform anchor margin \(\gamma_h\). If the science and reference sides have independent unbiased raw projected estimators with covariance bounds \(\Sigma_s,\Sigma_r\), clip the denominator to its positive physical reserve and the target to its allowed interval. Then
\[
 \mathbb E(\hat\theta-\theta)^2
 \le \frac{u^T\Sigma_s u+\Theta^2 w^T\Sigma_r w}{\gamma_h^2}.
\]
Condition on the reference estimate and use independent centered science error; if arms share actual marks, use their true joint covariance or a deterministic error ledger instead. Known constant free rows add no variance. An unqualified row direction/spectral calibration error is separate and is amplified by its signed coefficient; nominal rank alone does not certify it.

For a fixed finite menu of actual independent paid rows \(m_j\), suppose per-row raw variance proxy \(v_j^2/n_j\), with \(v_j=R_j\sqrt{p_j}\) for the stated sign model, and cost \(k_j n_j\). Under total reference cost B, a fixed coefficient vector w minimizes its reference variance proxy at continuous \(n_j\propto |w_j|v_j/\sqrt{k_j}\) on its nonzero entries. After eliminating counts, the best such bound is the square of the weighted \(\ell^1\) problem
\[
 \frac1B\left[\min_{w:\ \sum_jw_jm_j-d\in S_0}
        \sum_j |w_j|v_j\sqrt{k_j}\right]^2 .
\]
The proof is Cauchy–Schwarz on independent paid variances; integer doses, positivity of actual row mass and setup assumptions are separately checked. Equivalently the dual scalar value is \(\sup d^Tz\) subject to \(z\perp S_0,\ |m_j^Tz|\le v_j\sqrt{k_j}\) for each menu row. This absolute-coefficient design minimizes a chosen variance certificate, not the minimum count of distinct row directions, nor an optical minimax resource. No runs, hardware, instrument inference or repository changes.
