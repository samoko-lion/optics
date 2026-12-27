**New recovery-stage document, independently statically audited; not an original historical byte stream.** Fixed number c of rational common-carrier ordinary chains, quotient growth and shortest-chain deletion give (3/2−ε_c)n+c+3 generator cover for separately resolved per-block DC; asymptotic upper 4/3 c3, 7/5 c4, 23/16 c5. Relative fixed complete chart, ratio minima only if chart optimal; no growing c, matching or hardware.

# Fixed-c rational Airy shift chains: improved DC-cover upper by quotient growth

**Analytic candidate, pending independent audit.** For any fixed number c of ordinary shift chains with a common rational-carrier structure, the exact per-block DC/full asymptotic upper is strictly below \(3/2\). This is a chart-class upper, not an optimal ratio, a growing-c assertion, a theorem for arbitrary analytic carriers of different rational classes, or a hardware claim.

## Statement and physical scope

Use the exact separated active-band comparison: fixed normalized clear Airy and registered square, fixed known positive incident-throughput law, supplied signed phase, full ordinary field and complete exterior true profiles on both sides. The compressed chart is granted the usual shifted first/second DC rows **separately per active block** for its added categories. Both charts use calibrated globally analytic exclusive color-only probabilities with residual HIT and true MISS. The known complete chart identifies a selected covariance/shear target via its blockwise extension weights in the fixed leading space. We cover its whole leading space, so do not need to reduce the number of required target rows. As usual true shear inference uses positive selected intrinsic isotropy; no finite-photon or realization inference is intended.

For a finite-dimensional analytic packet (possibly a virtual signed subpacket of the physical chart) suppose its ordinary shift chains are
\[
 A=\bigoplus_{i=1}^c pP_i\Pi_{\ell_i-1},\qquad
 A+sA=\bigoplus_{i=1}^c pP_i\Pi_{\ell_i},
 \qquad n=\sum_i\ell_i,\quad \ell_i\ge1 .
\tag{1}
\]
Here p is a nonzero analytic common carrier on the admitted compact band, and the \(P_i\) are real nonzero polynomials with \(\gcd(P_1,\ldots,P_c)=1\). Remove any common polynomial divisor into p first; it need not be positive or zero-free. The two direct decompositions in (1) are those of an actual shift-chain basis, not an assertion about distinct polynomial degrees. For a physical chart having \(1\in A\) and rational common relative carriers one can take \(p=1/H\) for a zero-free polynomial H by clearing denominators, making the tuple primitive, and using the true ordinary row. A subpacket obtained by deleting chains may no longer contain 1; the argument below counts **generators without assuming a free ordinary credit** and applies to it too.

For every fixed \(c\ge2\), define
\[
 \epsilon_2=3/10,\qquad
 \epsilon_c=\frac{\epsilon_{c-1}}{3/2+\epsilon_{c-1}}\quad(c\ge3).
\tag{2}
\]
There is a full leading-space DC cover by at most
\[
 (\tfrac32-\epsilon_c)n+(c+3)
\tag{3}
\]
analytic generators (round down if desired since the constructed count is an integer). For c=1 the exact nested cover uses at most n generators, without ordinary credit. After conversion to physical masks the same numerical bound applies to additional categories (adjoin true ordinary 1 at no extra cost if absent). Thus for an independent m-mask complete chart \(n=m+1\), the asymptotic upper for fixed c is \(3/2-\epsilon_c\); examples are \(6/5,4/3,7/5,23/16\) for \(c=2,3,4,5\). This is a statement relative to that complete chart's size (or to an optimal one if it has this form). The constants intentionally give no uniform conclusion as c grows.

## 1. Two basic constructive upper bounds for a packet

Write \(d_i=\deg P_i\),
\[
 D_A=\max_i(d_i+\ell_i-1), \qquad h=D_A+1-n \ge c-1 .
\tag{4}
\]
The latter inequality follows from \((A+sA)/p\subseteq\Pi_{D_A+1}\) and its dimension \(n+c\). The numerator packet \(A/p\) has a degree-echelon basis with distinct leading degrees \({\cal E}\), of size n. Since \(|{\cal E}\cup({\cal E}+1)|\le\dim((A+sA)/p)=n+c\) (real polynomials with distinct leading degrees are independent), this integer set has at most c consecutive runs. Therefore an input parity has at most \((n+c)/2\) entries.

**Degree-echelon bound.** As in the two-chain proof, analytically scale \(x=t s\) for the numerator polynomials and their \(V_{t^2}\) partners; at \(t=0\) the rescaled family is the monomial packet \({\cal E}\) and the same packet multiplied by \(V_1(x)\). For each output parity choose consecutive same-parity slots beyond the largest direct degree \(D_A\), starting no later than \(D_A+3\) and at least three above all opposite-parity input exponents. Those coefficients have indices \(\alpha_j\) with \(j\ge1\). The scalar positive moment representation of \(-\alpha_j\) turns any null row vector into a polynomial with no more monomials than the number k of those slots, orthogonal to k consecutive powers against a positive measure of full interval support. Its at most \(k-1\) positive sign changes (Rolle induction after factoring its lowest power) give a polynomial of degree at most \(k-1\) making their product of constant nonzero sign, a contradiction. Thus independent Taylor pivots exist no higher than \(D_A+n+c+1\). Invert the selected coefficient matrix analytically in t, substitute \(x=t s\) and divide each normalized row by its pivot power of t. All row coefficients in any actual analytic terminal basis are its exact pivot coefficients, so bounded; the Taylor tail beyond those degrees is \(O(t)\) and cannot introduce higher leading numerator powers. Divisions in original leading elimination are removable identities of analytic numerator kernels. It follows that
\[
 W(A)/p\subseteq\Pi_{D_A+n+c+1}.
\]
Here \(W(A)\) denotes the full analytic leading space; common analytic multiplication commutes with the leading-space construction (if p has zeros, an identity of analytic kernels still cancels p on an open interval, then globally). Paired monomial weights times p cover that full polynomial space using at most
\[
 k_{\rm deg}\le n+\left\lceil\frac{h+c+1}{2}\right\rceil .
\tag{5}
\]
There is no need to retain one of those generators as the actual constant for this bound. The signed generators used in the cover are just analytic functions and later offset/rescaled when made physical masks.

**Nested singleton bound.** All \(pP_i\Pi_{2\ell_i-1}\) belong to the full leading space by the all-orders nested complete confluence, which is valid for any common analytic carrier. Their sum C is internally generated by paired weights (adjacent powers within each),
\[
 C\subset W(A)_{\rm in}
 =\{f\in W(A):sf\in W(A)\}+s\{f\in W(A):sf\in W(A)\}.
\]
The singleton shift-chain deficit \(i(W(A))=\dim(W(A)/W(A)_{\rm in})\) is therefore at most \(2n-\dim C\). The cover of pairs of odd nonsingleton chains via their final triples, followed by any singleton generators, gives
\[
 k_{\rm sing}\le n+\lceil i(W(A))/2\rceil .
\tag{6}
\]
Here again no ordinary-generator credit is counted. Results (5),(6) are for packet coverage only; degree-echelon arguments never require leading degrees of the original P_i runs to be disjoint.

## 2. Quotient growth for a dominant carrier

Choose j with \(d_j+\ell_j=D_A+1\). Set \(a=\ell_j\), so \(d_j=n+h-a\), and let \(R=\mathbb R[s]/(P_j)\). The residue image \(U_0\subset R\) of the **other once-extended** packets \(\bigoplus_{i\ne j} \Pi_{\ell_i}\) under \((f_i)\mapsto\sum_{i\ne j}P_i f_i\) is injective. Indeed if this sum is divisible by \(P_j\), the quotient has degree at most
\[
 \max_{i\ne j}(d_i+\ell_i)-d_j\le a .
\]
It would then give a relation with \(P_j\Pi_a\), forbidden by the direct second decomposition in (1); all f_i vanish. Thus \(\dim U_0=n-a+c-1\), and the quotient residual codimension is \(d_j-\dim U_0=h-c+1\). This also shows \(P_j\) is not constant when \(c\ge2\).

Let \(S\) multiply by s in the real quotient R and define \(U_t=U_0+S U_0+\cdots+S^tU_0\). The saturation of \(U_0\) is all R: primitive gcd gives a polynomial Bézout combination of the \(P_i\) equal to 1, and the residue of \(P_j\) is zero, so residues of the other \(P_i\) generate R under polynomial shifts. A dimension plateau before saturation is impossible, since \(U_{t+1}=U_t\) makes \(U_t\) invariant under S and already containing \(U_0\). No separate assumptions about simple/real roots or eigenspaces of \(P_j\) are needed, and the argument handles real factors and repetitions alike.

Take \(L=\min_{i\ne j}(\ell_i-1)\ge0\). Every residue of \(U_L\) is already contributed by the other nested full spaces, because \(\ell_i+L\le2\ell_i-1\). In addition, the j-th nested space \(P_j\Pi_{2a-1}\) provides \(2a\) independent numerator directions that vanish in that quotient. Therefore the nested sum C has dimension at least
\[
 \dim C\ \ge\ 2a + (n-a+c-1)
               +\min\{L,h-c+1\}
      = n+a+c-1+\min\{L,h-c+1\}.
\tag{7}
\]
This is a proved gain from the joint rational residue structure, not an assumed independence of all individually extended nested chains. In particular
\[
 i(W(A))\le n-a-c+1-\min\{L,h-c+1\}.
\tag{8}
\]
When some chain has length one, L can be zero: (7) is still valid, and the short-chain branch below is what gives a useful asymptotic bound. Dividing a common polynomial gcd into p is essential to the claimed saturation and is done in every packet/subpacket.

## 3. Induction over a fixed number of chains

The c=2 case of (3), for a packet even without the constant row, follows by the degree-echelon two-chain proof: with \(d=\max(0,\min(2\ell_1-\deg P_2,\,2\ell_2-\deg P_1))\) the rational nested intersection, (5) and (6) give an added overhead at most \(\lfloor n/5\rfloor+2\) above n, since \(\min(h,d)\le2n/5\). This uses the ordinary two-chain directness, not that 1 belongs to the packet; simply cover the numerator polynomial space by paired monomial weights without subtracting ordinary credit and retain the same bound. For c=1 the nested packet \(pP_1\Pi_{n-1}\) has full space \(pP_1\Pi_{2n-1}\), covered by n pairs.

For \(c\ge3\) define \(\delta=\epsilon_c\), so \(0<\delta\le1/6\). Split cases.

* **A short chain \(\ell\le\delta n\).** Delete it from the packet. The remaining rows and their once-extended shift system are still direct by (1), hence give a packet of exactly c−1 ordinary chains and dimension \(n-\ell\). Normalize the remaining common polynomial gcd into its carrier. The smaller packet has a \(2(n-\ell)\)-dimensional complete leading space **included in** \(W(A)\): every regularized analytic row combination of its signed germs also uses only rows of the full packet, so its leading weights lie in the full leading space. No assertion that its regularized pivot choices coincide with the full chart's is needed. Conversely \(W(A)\) has dimension \(2n\) by finite analytic leading rank. Thus take the inductive cover of the smaller packet and adjoin at most \(2\ell\) single weight generators to span the remaining full leading directions. With \(\epsilon=\epsilon_{c-1}\), the count is at most
  \[
  (\tfrac32-\epsilon)(n-\ell)+(c+2)+2\ell
       \le [\tfrac32-\epsilon+(\tfrac12+\epsilon)\delta]n+(c+2)
       =(\tfrac32-\delta)n+(c+2).
  \]
  This is why removing even a chain that includes the coordinate constant is harmless as an internal algebraic comparison: the induction made no free-constant assumption and the actual ordinary row is still available in the physical redesign.
* **All chains \(\ell_i>\delta n\).** Then \(a>\delta n\) and \(L>\delta n-1\). If \(h-c+1\ge L\), (8) gives \(i\le n-2\delta n-c+2\), so (6) gives \((3/2-\delta)n+O(1)\), within the explicit bound (3). If \(h-c+1<L\), (8) instead gives \(i\le n-a-h\). Combining (5),(6) by the minimum of \(h+c+1\) and \(n-a-h\), at most their average, gives
  \[
  k\ \le\ n+\frac{n-a+c+1}{4}+1
      \ \le\ (\tfrac54-\delta/4)n+(c+5)/4 .
  \]
  Since \(\delta\le1/3\), the slope is no larger than \(3/2-\delta\), and the additive term is below c+3. These bounds use integer ceilings only through their valid at-most-one debit.

This proves (3) inductively. For the physical comparison all designed functions are bounded analytic on the compact band, so use known offsets and small positive scales to form one legal exclusive tag chart and a positive residual. Original ordinary weights \(1,s\) remain supplied, so such offsets do not destroy the paired coverage. Known fixed exterior profiles and blockwise DC information make the leading weight cover sufficient on every active block at exact means; append ordinary outside moments and center globally as usual. This does not construct causal hardware, infer dose limits, or classify separate charts without rational common carrier. For growing c the recursion's \(\epsilon_c\) shrinks and additive constants grow; no uniform improvement of the earlier arbitrary analytic-mask \(3/2\) asymptotic upper is asserted. No runs.

Dependencies: optics_airy_two_shift_chains_degree_echelon_six_fifths_upper_20261223.md (packet-level base and degree-echelon pivot method); optics_airy_all_fixed_nested_monomial_chains_exact_signed_confluence_20261223.md (nested full spaces); optics_airy_leading_space_singleton_chain_obstruction_to_larger_mask_ratio_20261223.md (cover by singleton deficit); fixed finite analytic leading-space theorem and separated known-exterior exact target comparison.
