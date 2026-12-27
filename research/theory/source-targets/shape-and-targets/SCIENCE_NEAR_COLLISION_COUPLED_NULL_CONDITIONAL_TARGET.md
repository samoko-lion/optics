# Near-collision coupled radial nulls: forced exterior growth and a conditional target theorem

**Reviewed scope:** Actual coupled nulls force exterior amplification; exponential target separation conditional on near-full low sign roots whose existence not established. Normalization transfer uses valid upper interval extrapolation, not the exterior amplification lower bound. No unconditional near-collision rate, no all-large-n inference from sparse degrees.

New static analytic progress, subsequently independently reviewed. Unlike the worst-root scalar-filter barrier, this note uses the **actual coupled moment equations**. For every fixed squared cutoff ratio \(0<a<1\), including those from 0.95–0.999 physical ratios, it proves forced exterior growth of the low-band polynomial and rules out a large family of near-cutoff root clusters. It also proves an exponential target separation **conditional on near-full real low sign-root count**. Existence of a null vector with that root count is not proved, so there is no new unconditional adaptive rate or endpoint claim.

## 1. Moment problem and actual amplification

Use the same radial moment representation as the true two-band spatial construction: \(t=|k|^2/\kappa_+^2\), \(a=(\kappa_-/\kappa_+)^2\), and weights
\[
 w_\pm(t)=t^2\widehat\chi(\kappa_+\sqrt t)H_{\kappa_\pm}(\kappa_+\sqrt t),
\]
with a real radial bump transform in [1/2,1] on the passband. The low weight is supported on [0,a], the high on [0,1], both bounded. Phase offsets are exactly known; a common shifted optical center with positive baseline support overlap is the premise for any subsequent physical use. For \(L=\lceil\lambda m\rceil,\ k=m-L,\ D=m+k\), consider any nonzero real solution \(\deg p_1\le m,\ \deg p_2\le k\) of
\[
 \int_0^1 t^r [w_-p_1+w_+ t^L p_2]\,dt=0,\qquad r=0,\ldots,D. \tag{1}
\]
Write \(M_1=\|p_1\|_{\infty,[0,a]}\), \(M_2=\|p_2\|_{\infty,[0,1]}\). Both are positive for a nonzero solution: if one polynomial vanishes identically, testing by the other (or by \(t^m p_2\)) forces the other zero as well.

Pick fixed \(\sqrt a<c_0<d_0<1\). Test (1) with \(t^m p_2\), admissible because its degree is ≤m+k. The high weight has a positive floor on [c₀,d₀], while the low term has \(t^m\le a^m\). The fixed-interval Legendre norm comparison \(\int_{c_0}^{d_0}p_2^2\ge C^{-1}e^{-Ck}M_2^2\) gives
\[
 M_2\le C e^{Ck}(a/c_0^2)^m M_1, \tag{2}
\]
since \(c_0^{m+L}\ge c_0^{2m}\). All fixed-interval constants are uniform over the stated bump floor. Put \(g_0=\log(c_0^2/a)>0\). For all \(\lambda\) sufficiently close to one, the right side is at most \(e^{-g_0m/2}M_1\) for all sufficiently large m, uniformly in such fixed λ.

Test (1) with \(p_1\). The right term costs at most \(C M_2\|p_1\|_{\infty,[0,1]}\), whereas
\[
 \int_0^a w_-p_1^2\ge C^{-1}m^{-27/2}M_1^2 .
\]
Indeed the clear Airy disk-overlap estimate gives \(w_-(t)\ge c_a t^2(a-t)^{3/2}\): use \(\sqrt{1-u^2}\ge\sqrt{1-u}\) in the OTF integral and \(1-\sqrt{t/a}\ge(a-t)/(2a)\). For a degree-m polynomial on [0,a], its derivative sup is ≤C m³ times its sup by its Chebyshev expansion. A one-sided if necessary interval of length \(c m^{-3}\) around any maximizer retains at least half of the sup. Removing endpoint strips of one quarter of that interval's length leaves positive measure with both t and a−t at least a fixed multiple of \(m^{-3}\), giving the stated polynomial floor.

Combining with (2) gives, for a fixed \(\eta>0\) (e.g. \(g_0/4\)) and all large m,
\[
 \|p_1\|_{\infty,[a,1]}\ge e^{\eta m} M_1 . \tag{3}
\]
This is a property of **actual coupled null vectors**, not a hypothetical low-root family. In particular their low polynomial must be much larger outside its own active Airy support than on it. The large values occur only outside the low band's passband and do not physically violate the source-density constraints after scaling.

## 2. Quantitative exclusion of fully clustered low roots

Let \(p_1^0=p_1-p_1(0)\). Fix \(\rho_0\in(1/2,a)\) if a>1/2, and let s be the count of distinct sign-changing roots of \(p_1^0\) in [\(\rho_0,a\)]. Factor their monic product A out of \(p_1^0=AR\), so \(\deg R\le m-s\). Choose \(0<v<2\rho_0-1\), with v<a, and \(\sigma=(1-\rho_0)/(\rho_0-v)<1\). On [0,v], \(|A|\ge(\rho_0-v)^s\); on [a,1], \(|A|\le(1-\rho_0)^s\). Real Chebyshev extrapolation from [0,v] to [0,1] costs at most \(T_0^{m-s}\), \(T_0=\frac{2}{v}-1+\sqrt{(\frac{2}{v}-1)^2-1}\). Hence
\[
 \|p_1^0\|_{\infty,[a,1]}\le 2M_1 T_0^{m-s}\sigma^s .
\]
But (3) and \(|p_1(0)|\le M_1\) imply the left side is at least \((e^{\eta m}-1)M_1\). Thus
\[
 \limsup_{m\to\infty}s/m
 \le\frac{\log T_0-\eta}{\log T_0-\log\sigma}<1
\]
along actual null solutions. In particular the nearly all-root adversarial clusters used to establish a worst-root scalar-filter obstruction cannot occur in these coupled nulls. This cap does not guarantee that many low sign-changing roots exist at other locations.

## 3. Near-full real low root count would suffice at any fixed gap

Let \(s\) now count all distinct sign-changing roots of \(p_1^0\) in (0,a), and \(V_1\) be their monic product. There exists a fixed \(\alpha>0\) depending on a and the fixed envelopes such that, if a nonzero null vector of (1) has \(s\ge(1-\alpha)m\), the aggregate-target coefficient satisfies
\[
 |p_1(0)|\ge e^{-C_1m} \max(M_1,M_2) \tag{4}
\]
for all large m and sufficiently large fixed λ<1. This is a conditional theorem, not an existence assertion.

To prove it factor \(p_1^0=V_1 R\), \(\deg R\le m-s\). Let \(v_1=\|V_1\|_{[0,a]}\) and fix \(\tau=\eta/4\). The classical polynomial Remez inequality on an interval I is \(\|P\|_I\le T_d((2-u)/u)\|P\|_E\) for degree d and measurable E occupying at least fraction u of I. It implies that \(E=\{t\in[0,a]: |V_1(t)|\ge v_1 e^{-\tau m}\}\) has a fixed positive measure: otherwise its complement occupies fraction \(1-\epsilon\) and \(\operatorname{arcosh}((1+\epsilon)/(1-\epsilon))<\tau/2\) for sufficiently small fixed ε contradicts the level. Apply Remez also to R on [0,1] with this E. This yields
\[
 \|R\|_{[0,1]}\le e^{C_\tau(m-s)}\|R\|_E
 \le e^{C_\tau(m-s)+\tau m}\,2M_1/v_1 .
\]
On [a,1], the monic V₁ is positive and increasing, so (3) forces
\[
 V_1(1)/v_1\ge \tfrac14 \exp[(\eta-\tau)m-C_\tau(m-s)] .
\]
Choose α with \(C_\tau\alpha\le\eta/4\). Next fix \(c_1\in(a,1)\) so \((c_1-a)/(1-a)>e^{-\eta/8}\). Each root factor then retains at least this fraction on going from 1 to \(c_1\), hence for all large m,
\[
 V_1(c_1)\ge e^{\eta m/4}v_1 . \tag{5}
\]
This is a quantitative positive high-side amplification of the actual low sign block, opposite to the homogeneous worst-root obstruction.

Finally choose \(a<b_1<c_1<d_1<1\), let \(V_2\) contain the real sign-changing roots of \(p_2\) on (b₁,1), and let \(V_0\) be the optional single bridge root in (a,b₁). The full sign test \(V=\pm V_1V_0V_2\) matches \(p_1^0\) and \(p_2\) on their respective retained intervals, and \(\deg V\le(m-1)+k+1=D\). Compare the true overlapping high leak to its positive contribution on [c₁,d₁]. On [0,a], (5) yields \(|V_1(t)|/V_1(c_1)\le e^{-\eta m/4}\); on [a,b₁] it is ≤1 by monotonicity, while \((t/c_1)^L\le(b_1/c_1)^L\). In the high positive interval \(V_1\ge V_1(c_1)\), \(t^L\ge c_1^L\) and the bridge factor is bounded below. Legendre extrapolation from [c₁,d₁] to [0,b₁] is then applied only to \(V_2p_2\) of degree ≤2k. If the real Legendre base there is \(R_0>1\), the ratio of absolute leak to positive high energy is bounded by
\[
 C(m+1)^2 R_0^{2(1-\lambda)m}
 \max\{e^{-\eta m/4},(b_1/c_1)^{\lambda m}\}.
\]
It is at most 1/2 for all large m after choosing fixed λ sufficiently close to one. The constants η,α and the two later comparison intervals can be set first using the initial high test with uniform λ near one, so there is no circular choice.

The test of (1) with V now gives \(|p_1(0)|\ge I_-+I_+/2\), where \(I_-=\int_0^a|Vp_1^0|w_-\) and \(I_+=\int_{b_1}^1|Vp_2| t^L w_+\); use \(|\int Vw_-|\le1\). The monic sign polynomial with roots in [0,1] satisfies \(|V(z)|\ge1\) for |z|=2. Polynomial propagation from any fixed interior interval of positive weight to that circle bounds the retained integrals below by \(e^{-Cm}\) times the corresponding low/high polynomial sup norms, as in the audited wide-gap sign proof. Thus \(|p_1(0)|\ge e^{-Cm}\max(\|p_1^0\|_{[0,a]},M_2)\). If the constant coefficient already exceeds \(M_1/2\) the result is immediate; otherwise \(\|p_1^0\|_{[0,a]}\ge M_1/2\). This proves (4). By fixed Legendre upper extrapolation from [0,a] to [0,1], (4) also yields an exponential-in-m lower relative to the previous full sup normalization \(\max(\|p_1\|_{[0,1]},M_2)=1\). No exact target cancellation is possible in this near-full-root subfamily.

## Open step and scope

A positive open problem now has a precise form: for a fixed near-colliding cutoff ratio and \(\lambda<1\) fixed sufficiently close to one, show existence for arbitrarily many (or all sufficiently large) degrees m of a nonzero coupled null solution (1) with \(\deg\) sign block \(V_1\ge(1-\alpha)m\), or prove the actual amplification condition (5) directly without that count. The formal nullspace dimension guarantees a nonzero pair, not this root distribution. A root count for the total mixed function is not a root count for its low polynomial. If the existence or the direct condition is established, the existing compact derivative realization and spatial-jet construction can use (4) as the missing target control; no unconditional improved adaptive exponent is inferred here. This is compatible with the earlier worst-root barrier because (3) excludes its worst full-root configurations in actual nulls. It is neither a same-law calibration ambiguity nor empirical optics. No data, executions, numerical or optical runs, search, or repository edits.
