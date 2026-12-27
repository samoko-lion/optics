**New recovery-stage document, independently statically audited; not an original historical byte stream.** Secondary finite-product calibration and menu model, not full optics. Local-to-global distinction, exact minimum when independent gains/complementary constraints, realized secant cover and uncertainty coupling, Chebyshev radii, strict compact target continuity, finite-net weighted greedy only against margin-qualified optimum. Use containing closed convex ball clipping; not arbitrary optics or cost ranking.

# Minimum-cost paid reference menu: interval-robust compact certificate

**Theory-only finite menu.** Fix a compact admitted state space, prescribed true target map \(\theta\), and continuous uncertainty intervals for every candidate paid reference packet. A packet fixes actual selector/response, true incident count, cost and numerical error/coverage contract; MISS is paid. The baseline science/known-constraint uncertainty and a required target diameter \(\Delta>0\) are frozen before any result. This note certifies a **chosen deterministic ambiguity diameter** under those interval envelopes, not an instrumental optimization or a minimax statistical dose. For scalar targets half diameter is the exact worst target radius; for vector targets the separate enclosing-ball/diameter bound is sufficient but not generally exact. For stochastic input intervals the guarantee applies on their simultaneous qualified event.

## 1. Exact minimum-cost cover criterion under independent interval boxes

Let \(\mathcal U_\Delta\) be the compact set of pairs \(z=(q,q')\) compatible with one baseline science/constraint data vector and with \(\|\theta(q)-\theta(q')\|\ge\Delta\). An empty set needs no paid reference. For candidate packet j, let \([\ell_j(q),u_j(q)]\) be its allowed reported interval at state q and define its signed separation slack against the pair:
\[
 s_j(z)=\max\{\ell_j(q)-u_j(q'),\,\ell_j(q')-u_j(q)\}.
\]
Packet j rejects the pair iff \(s_j>0\); touching intervals still permit a common data value. This assumes rectangularity of the reported intervals across purchased packets at each state, or another independently proved exact pair criterion of this form. If row nuisances or errors are coupled, coordinatewise overlap can be conservative but is not automatically the exact observation-first compatibility set. In particular a common fixed unknown row can have a different difference envelope from independently varying actual row nuisance across worlds. Any exact lower must use the stated actual joint contract, not an outer box that happens to be easier to compute.

With that guard, buying S has worst diameter **strictly below** \(\Delta\) iff \(S\) covers \(\mathcal U_\Delta\) by the sets \(s_j>0\), equivalently
\[
 \gamma_S=\min_{z\in\mathcal U_\Delta}\max_{j\in S}s_j(z)>0.
\]
Continuity and compactness equate coverage and positive minimum clearance. Positive clearance is the relevant robustness to deterministic arithmetic or small enlargement of reported intervals. If an exact non-strict diameter cutoff is desired, use target gaps \(>\Delta\) for its exact set cover; that challenge set may be noncompact and no positive clearance follows, so we use the stricter closed challenge by design. For a vector radius gate convert a verified diameter with the actual Chebyshev/diameter bound; optimizing that sufficient diameter test is not necessarily optimizing the exact radius.

With costs \(c_j>0\), the minimum under this stated menu/cutoff is the weighted integer cover
\[
 \min\sum_j c_j b_j,\qquad b_j\in\{0,1\},\qquad
 \sum_{j:s_j(z)>0} b_j\ge1\quad(z\in\mathcal U_\Delta).
\]
There are at most \(2^M\) distinct separator masks over all pairs for M packets, so only realizable masks matter formally. This is an exact characterization, not a claim that determining realizability is cheap. If alternate precisions of one row form nested rejection sets and nondecreasing costs, one can retain just the strongest purchased option and discard weaker duplicates without changing a cover or increasing cost. General incompatible packet choices need their own additional constraints; neither unconstrained cover nor the greedy statement below transfers automatically. Predeclare coverage/error probabilities for the eventual packet selection or charge a suitable simultaneous construction; a design picked from outcomes must not inherit one-packet confidence levels for free.

**Proof-carrying upper and lower.** A candidate upper receipt is a certified positive lower bound on \(\gamma_S\), from an analytical inequality, covering enclosures or an outward partition; unresolved cells do not pass. To prove cost minimality it suffices to attach a feasible uncovered secant to each less expensive permitted subset. A smaller static lower receipt may specify a finite list of actual admitted bad pairs \(z_i\) and nonnegative priorities \(\lambda_i\) such that
\[
 \sum_{i:j\ \mathrm{separates}\ z_i}\lambda_i\le c_j\quad\text{for all }j.
\]
Every valid cover then costs at least \(\sum_i\lambda_i\), by summing the witness constraints. In an outward check, unresolved incidences may be marked as potentially separated for this lower certificate, not declared missing. This fractional dual can leave an integer gap; a matching cost lower may require explicit witnesses for excluded subsets or a separate certified integer proof. A failed cover supplies an exact disjointness/overlap obstruction at its actual interval level, not necessarily an equal-law optical pair when the intervals are statistical confidence envelopes. If no packet covers a bona fide bad secant, then no menu subset can pass; more true photons help only by formally replacing the packet tolerances.

## 2. Concrete linear scalar-target subclass: exact adverse LP and a convex dual

Let the admitted state be \(q\in K\), a compact convex polytope; science rows A and candidate rows \(m_j\) are known fixed linear maps, target is \(\lambda^T q\), and all additive interval radii \(e_s,e_j\) are nonnegative predeclared constants. Work with \(d=q-q'\in K-K\). The exact worst target diameter for any selected S is the linear program
\[
 D_S=\max\{\lambda^T d:\ d\in K-K,\ |A d|\le 2e_s,\
                                |m_j^T d|\le2e_j\ (j\in S)\}.
\]
Absolute values of science rows are componentwise; symmetry of the difference gives this one signed maximum. Every feasible d has a pair representation in \(K-K\), and midpoint observations are allowed by the additive boxes; no hidden support approximation has entered. Thus this LP checks the proposed subset exactly in the declared class; use \(q,q'\) variables if no explicit H-representation of \(K-K\) is available. Let \(B_S d\) denote the stack of all retained linear rows and let r be the stack of their **difference** radii. The equivalent dual certificate is
\[
 D_S=\inf_{w}\bigl\{h_{K-K}(\lambda-B_S^Tw)+\sum_i r_i|w_i|\bigr\},\qquad
 h_{K-K}(u)=\sup_{d\in K-K}u^Td .
\]
Each w splits target into an unobserved support residual and a paid interval amplification; equality follows from finite LP strong duality on the nonempty bounded polytope (also with exact rows \(r_i=0\)). This is convex for **fixed** S. It does not convexify the payment/cardinality decision or certify a nonlinear product experiment as linear.

## 3. An explicit approximation guarantee only with a declared linear-class clearance

In the scalar linear subclass use the compact bad-difference set
\[
 U=\{d\in K-K:\ |A d|\le2e_s,\ \lambda^T d\ge\Delta\}.
\]
A packet j rejects precisely when \(s_j(d)=|m_j^T d|-2e_j>0\). With the declared norm the slack is \(L_j=\|m_j\|_*\)-Lipschitz. Fix a finite **certified** h-net \(d_1,\ldots,d_N\) of U with centers in U (covering, not random profiling). For the ordinary finite set cover, let packet j cover center t only if the provable inflated slack satisfies \(s_j(d_t)>L_jh\); then it rejects the whole h-neighborhood in U. This is a sufficient continuum seal independent of any check by the final adverse LP. If the actual optimum with a common positive clearance \(\gamma\), denoted \({\rm OPT}_\gamma\), uses some row at every d with \(s_j(d)\ge\gamma\), and \(\gamma>L_{\max}h\), those packets cover the inflated finite net. If evaluating slack with nonzero outward-width uncertainty, require \(\gamma\) above the inflation plus that known width. For ordinary additive packet costs with no incompatible choices, weighted greedy (least cost per newly covered center) then has
\[
 {\rm cost}_{\rm greedy}\le H_N\,{\rm OPT}_\gamma\le(1+\log N)\,{\rm OPT}_\gamma .
\]
At every step with r uncovered centers the best available cost per newly covered center is at most \({\rm OPT}_\gamma/r\), since the margin-optimal family covers those r centers. Charge each newly covered center at that rate and sum the harmonic series. Neither this proof nor the net certificate demands smooth tuning on any observed source outcomes. A verified analytic h-cover or an exact adverse LP can always reject an incorrect discretization.

At a fixed h this is **not** an approximation to the unrestricted strict-cutoff optimum without its clearance. For example \(K=[0,1]\), target q, no science constraint, \(\Delta=1/2\), so U is \([1/2,1]\). Give a cheap unit row slack \(d-1/2+\varepsilon\) there via difference radius \(1/2-\varepsilon\), \(0<\varepsilon<h<1/2\), and an arbitrarily expensive exact unit row slack d. The cheap row covers the full actual continuum yet does not certify inflated coverage at the endpoint \(1/2\) of a net containing it; the expensive row does. Thus this fixed-resolution certification can be arbitrarily more expensive than the true strict optimum when its clearance is unqualified. This example is a limitation of the **inflated-net** guarantee, not a lower for exact LP or all design algorithms. A finite strict-optimal subset does have positive compact clearance, but until a lower bound on it qualifies the chosen h it cannot be assumed available. No transferred logarithmic factor for the nonlinear uncertain-source menu or mutually exclusive protocol families, and no runs, hardware or practical optimization claim.
