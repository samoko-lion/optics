# One paid spatial tag separates a coalescing science pair at the same incidence

**Conditional mathematical comparison; independent audit PASS, human verification unrecorded.** Compare two ideal observation laws on the same bounded registered two-dimensional pose region \(U\), the same physical native square \(Q\), and the same fixed number \(n\) of true incident science trials. The untagged trial gives a signed pose and binary HIT/MISS. The tagged trial gives that pose and one categorical outcome \(T,O,M\) (tagged hit, ordinary hit, true miss). The physical tag isolates one science mode with exact, stable \(\eta\in(0,1]\), no leakage, and no change of the total hit law. Its unsuccessful tag attempts remain ordinary hits. The modes have distinct known cutoffs \(\kappa_\pm\) converging to one positive cutoff \(\kappa_\star\), with known, fixed, **noncoalescing** signed shifts \(d_\pm=\pm d e_1\), \(d>0\), and known equal admitted weights \(1/2\). Optical state, aperture, incidence normalization and cutoff/phase metadata agree between hypotheses at each gap. Any independent matched point has identical law in the two hypotheses and is not needed when phases are supplied exactly. Nothing here equates hardware, electronic reads or elapsed time across the two mark laws.

## A fixed-shear-gap pair and the adaptive untagged lower

Let \(Z\) be a smooth compact centered radial probability with covariance \(\sigma^2 I>0\), and let \(Z_\pm=\tau_{\pm r e_1}Z\) with fixed \(r>d\). Choose the pre-optical sheared bands so that their ordered shifted source laws are \((Z_+,Z_-)\) in world \(L\) and \((Z_-,Z_+)\) in world \(H\). Before the known optical shifts the admitted aggregate covariance is respectively
\[
 C_L=\sigma^2 I+(r-d)^2e_1e_1^\mathsf T,\qquad
 C_H=\sigma^2 I+(r+d)^2e_1e_1^\mathsf T.
\]
Set \(S_i=(C_i/\sqrt{\det C_i})^{1/2}\) and pull the two conditional laws back by \(S_i^{-1}\) to obtain normalized compact intrinsic profiles with centered isotropic aggregate covariance and positive size. Both shears are fixed and distinct independently of the cutoff gap. This is the compact aggregate-tensor class, not a claim of strictly radial aggregate or each radial conditional profile. Support and size floors can be chosen as in the original fixed-shift pair.

Let \(q_{i,\pm}(x)\) be the two weighted raw science hit probabilities in world \(i\). For the binary hitting probability \(p_i=q_{i,+}+q_{i,-}\), the underlying science image difference is exactly \(\tfrac12(P_{\kappa_+}-P_{\kappa_-})*(Z_+-Z_-)\). The normalized clear Airy monotone-OTF identity yields
\[
 \sup_x|p_L(x)-p_H(x)|
 \le \frac{|Q|}{16\pi}|\kappa_+^2-\kappa_-^2|
 \le C h,\qquad h=|\kappa_+-\kappa_-|/\kappa_\star.
\]
For poses in \(\overline U\), positive Airy capture and miss, compact source support and cutoff bounds give a uniform floor \(p_i\in[\xi,1-\xi]\), \(\xi>0\). A Bernoulli KL is at most \((p_L-p_H)^2/[p_H(1-p_H)]\). For any common causal untagged pose policy confined to \(\overline U\), its pose kernels at identical past transcripts cancel in the KL chain, yielding \(\mathrm{KL}_n\le C_1 n h^2\). Any independent same-law point factor contributes zero. This is a bounded-pose, fixed-incidence KL argument, not a whole-plane position bound or a policy that changes the admitted spectrum.

Thus if \(h=h_n>0\) with \(n h_n^2\to0\), the untagged total variation tends to zero even if the exact known cutoff list is given at every \(n\). Let \(G=\|g(S_L)-g(S_H)\|>0\). The probability of error at least \(G/2\) is at least \((1-\mathrm{TV})/2\) in one world for every estimator. Equivalently, equal-prior squared-error Bayes risk on this pair is at least \((G/2)^2(1-\mathrm{TV})\), by the harmonic overlap bound. This is failure of uniform consistency over gap-closing bounded experiments, not nonidentification or a risk lower at any one fixed positive gap.

## At the same \(n\), the tag separates this pair

In the tagged law, centered on the actual pose, the probabilities are
\[
 \Pr(T)=\eta q_{i,+},\quad
 \Pr(O)=p_i-\eta q_{i,+},\quad
 \Pr(M)=1-p_i .
\]
Use iid uniform poses on \(U\) for the tagged experiment, and retain every pose including misses. At coalescence the difference \(q_{L,+}-q_{H,+}\) has Fourier transform proportional to the square factor times \(H_{\kappa_\star}\widehat Z\sin(k_1r)\). It is nonzero on an open region arbitrarily near zero frequency because \(r>0\) and \(\widehat Z(0)=1\). The difference of the translated aperture means is analytic, so it cannot vanish on \(U\). Its \(L^2(\mathrm{Unif}(U))\) norm is therefore strictly positive at the limiting cutoff. Continuity of the centered Airy density in cutoff in sup norm preserves a fixed positive lower \(c_U\) on this norm for every sufficiently small positive gap. No observation at exactly degenerate cutoffs is required.

Under \(H^2=2-2\,\mathrm{Aff}\), the tagged outcome alone gives
\[
 H^2_{\rm one}\ \ge\
 \int_U\frac{\eta^2(q_{L,+}-q_{H,+})^2}
 {\left(\sqrt{\eta q_{L,+}}+\sqrt{\eta q_{H,+}}\right)^2}
 \,d\mathrm{Unif}(U)
 \ \ge\ (\eta/2)c_U^2,
\]
since each weighted mode has \(q_{i,+}\le1/2\). Thus the \(n\)-trial tagged affinity is at most \(\exp(-n\eta c_U^2/4)\). For the specified two hypotheses, a likelihood-ratio decision has sum of errors no larger than this affinity; the corresponding two-valued shear rule is consistent uniformly along the same closing-gap sequence. This pairwise sufficiency does not require a model fit, but the pair-specific separation constant has not been evaluated.

## A broader conditional tagged consistency bound, separate from the pair test

On the compact aggregate-tensor class with fixed known two-band phases and uniformly bounded shifted support, fixed \(\eta>0\), positive lower/upper cutoff bounds and a uniform intrinsic isotropic tensor floor, the paid joint tag bridge supplies **de-thinned** field estimates for \(q_+\) and \(p-q_+\). The latter can use the signed score \(H-\mathbf1_T/\eta\), clipped only at the estimate, and does not describe an extra optical mark. On an iid pose histogram use simultaneous Bernstein with failure \(\gamma_n=n^{-2}\) and mesh of order \((n\eta/\log n)^{1/4}\) bins per side; the per-field raw sup error is \(O((\log n/(n\eta))^{1/4})\) for fixed \(\eta\). Compare true and fitted admitted continuous two-component means on the common event, not an analytic continuation of the noisy histogram.

Each recovered component is now a single Airy cutoff. After the deterministic patch-to-Fourier comparison, use a fixed real near-DC interval with both square and Airy floors uniform under the positive lower cutoff. Continue its weighted compact-source transform and take the aggregate first/second jets (with both exact shifts removed and no band-mass division). The known-cutoff compact-jet bound yields, for example, a conditional shear radius \(O((\log\log n/\log n)^{1/2})\) at fixed \(\eta\), with constants independent of the closing two-band gap. Bounded loss on the complement of the simultaneous event gives uniform consistency, also in RMSE if the estimator stays in the bounded target prior. This is a sufficient comparison rate, not an optimal rate or a direct-shot-noise estimator.

The extra spatial color mark, not a mass tally, is the change that supports these bounds. Its exact isolation and fixed efficiency through the gap limit are assumptions, not physical conclusions about unresolved wavelengths. Under a common uniformly continuous phase-as-cutoff law the two known signed shifts would have to coalesce; this fixed-shear-gap obstruction would not follow. Unknown phases, a fixed positive gap, a finite pose-only menu, band leakage, readout resource equivalence, practical dose and detector feasibility are different or unqualified questions. No numerical optics or data are used.
