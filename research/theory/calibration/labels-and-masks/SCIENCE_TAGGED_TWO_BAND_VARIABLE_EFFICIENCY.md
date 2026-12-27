# Known-phase two-band spatial tag with varying efficiency: iid risk and pair necessity

**Reviewed scope (controls the proof):** Ideal one-shot categorical marks, known stable tag probability; fixed gap pair necessity only if nh² bounded. No matching eta-dependent optimal rate, or hardware transfer.


**Same-incidence observation law.** Fix the same bounded open registered 2D pose domain \(U\), physical translated square \(Q\), and fitting square \(V\subset U\) of positive pose mass \(\alpha\). Use exactly \(n\) independent true admitted science opportunities at uniform poses on \(U\), including poses on true MISS. The two known positive cutoffs may approach one another within a fixed compact positive interval. Signed phases are given exactly in the common coordinates and uniformly bounded. The source laws have compact absolute shifted pre-Airy support, nonnegative unknown band masses summing to one (possibly zero), and a positive isotropic aggregate intrinsic tensor floor with compact det-one SPD shear. The experiment has a real spatial mode tag on the plus band with known \(0<\eta=\eta_n\le1\), fixed across poses and worlds within its experiment. Write \(Y_+,Y_-\) for the two weighted raw hit means. One opportunity at pose \(z\) gives exactly one of
\[
  T:\eta Y_+(z),\qquad O:Y_+(z)+Y_-(z)-\eta Y_+(z),\qquad
  M:1-Y_+(z)-Y_-(z).
\]
There is no leakage, loss of ordinary remainder, unknown phase, or new side record. Erasing \(T/O\) is the untagged hit/MISS law on the very same opportunities. No physical implementation or read-count equivalence is asserted.

## Direct projection with explicit efficiency charge

Let \(H=\mathbf1_{T,O}\) and \(Z=\mathbf1_T\). Use \(S_+=Z/\eta\) and \(S_-=H-Z/\eta\), whose conditional means are \(Y_+\) and \(Y_-\). The two signed scores share the same photons. They obey \(|S_\pm|\le1/\eta\), \(E[S_+^2\mid z]=Y_+(z)/\eta\), and \(E[S_-^2\mid z]=Y_-(z)+(\eta^{-1}-1)Y_+(z)\le1/\eta\).

On the normalized fitting square use the same polynomial projection kernel \(K_m(t,u)\) of the tensor Legendre basis of degrees at most \(m\) in each coordinate. For either score use the empirical function
\[
 \widehat Y_\pm(t)=\frac1{n\alpha}\sum_{i=1}^n
       \mathbf1_{\{X_i\in V\}}\,S_{\pm,i}\,K_m(t,t_i).
\]
It is unbiased for the projection of the corresponding weighted raw mean. It uses the known design normalization \(n\alpha\), not realized capture or tag counts. For a fixed evaluation \(t\), the summand before division has variance at most \(\alpha(m+1)^4/\eta\), since \(\int K_m(t,u)^2\,d\nu(u)=K_m(t,t)\le(m+1)^4\) for conditional uniform \(\nu\) on \(V\). Its range is at most \(2(m+1)^4/\eta\) by the kernel diagonal bound. Hence Bernstein over both scores and the deterministic mathematical grid of \(G_m=(4m^2+1)^2\) evaluation points, followed by the coordinatewise Markov inequality, gives simultaneous stochastic sup radius
\[
 2\left[(m+1)^2\sqrt{\frac{2x}{N}}+
         \frac{4(m+1)^4x}{3N}\right],
 \qquad x=\log(4G_m/\gamma),\qquad N=n\alpha\eta .
\]
The virtual grid supplies no measurements; the score dependence does not invalidate the union bound. Subprobability-weighted band means have the same uniform factorial Taylor approximation and polynomial projection bias as total means: compact Fourier support and uniformly bounded Fourier \(L^1\) give a bias at most \([1+(m+1)^2]C_0 C_1^{m+1}/(m+1)!\), uniform in the band gap and masses. \(N\) is an effective variance scale, **not** an actual count of detected tags.

For \(N\) large, choose \(m=\lceil\log N/\log\log N\rceil\) and \(\gamma=N^{-2}\) deterministically from the known design. Then the common patch error radius on the good event is
\[
 r_N=O\!\left(N^{-1/2}\frac{(\log N)^{5/2}}{(\log\log N)^2}\right).
\]
A declaration of failure probability as a function of \(N\), rather than unnecessarily as \(n^{-2}\), lets even slowly diverging \(n\eta_n\) suffice. At small \(N\) use a bounded prior output. For both components take **one** admitted joint continuous fit within \(r_N\) of the best maximum sup discrepancy. A countable dense family of admitted forward pairs with their associated admitted shear gives measurable selection. On the good event each fitted and true component mean differs by at most \(3r_N\) on the actual fixed square. There is no second division of \(Y_+\) by \(\eta\) and no fitting of each component as an independently normalized galaxy.

## From two weighted single-band laws to the science tensor

Apply the audited positive single-band spectral projection to each component comparison separately: the factorization is \(F_b=H_{\kappa_b}W\,\Delta G_b\) after square-area normalization, where \(\Delta G_b\) is a **weighted** compact pre-Airy source transform difference. The proof bounds ordinary spectral moments from the same fixed spatial patch, then projects in \(L^2(H_{\kappa_b}\,dk)\) after isolating that component. The fixed common lower cutoff allows a single protected central frequency square with uniformly positive OTF; the upper cutoff and support bounds control the Taylor tails. The proof never uses a gap between the two cutoffs or a positive lower science band mass. It extends directly from normalized to weighted subprobability fields because it uses only the fixed compact support and signed total-variation-norm ceiling, not conditional moments divided by mass.

The single-band jet bound at discrepancy \(3r_N\) gives mass, first and second *weighted* moment errors of order \(r_N^{1/2}\exp[O(\log(1/r_N)/\log\log(1/r_N))]\) in each band. Use \(W(0)=1\) and calibrated square jets, apply the same exact inverse phases in both laws, sum weights and raw moments, then centralize once. Bounded locations and the admitted positive tensor reserve convert this to the same shear error order. The estimator is bounded in the prior on the exceptional event. Thus, with constants uniform for admitted compact positive cutoffs and known bounded phases, the sufficient worst-case RMSE at large \(N\) is
\[
 C N^{-1/4}\exp[C'\log N/\log\log N]+D_g/N.
\]
This is an upper envelope, not a quarter-power endpoint or an \(\eta\)-dependent sharp rate. In particular \(n\eta_n\to\infty\) is sufficient for consistency without a separated-cutoff reserve, under the stipulated full spatial tag. A scalar band tally does not supply either component's pose response.

## Exactly what the lower implies

For the known swapped-location close pair, \(h=\tfrac12\log(\kappa_+/\kappa_-)\). In the same categorical experiment its one-shot Hellinger deficit is of order \(h^2+\eta\): the unlabeled total changes at order \(h\), while the selected band's shifted spatial law differs even at \(h=0\), giving an order-\(\eta\) tag contribution. On that pair, consistent tests are possible if and only if \(n(h^2+\eta)\to\infty\). If \(n(h^2+\eta)\) is bounded along a subsequence and the two shear values have a nonvanishing gap, affinity gives a positive worst-case absolute RMSE lower on that subsequence. Therefore a broad prior containing the fixed-phase-offset witness requires \(n\eta_n\to\infty\) **in the closing regime \(nh_n^2=O(1)\)**. Together with the upper, this is a broad consistency boundary in that scope. If \(nh_n^2\to\infty\), this pair imposes no efficiency requirement. In particular a fixed positive cutoff gap has a separate untagged consistency route.

A uniformly continuous common dispersion law can instead give a shear gap of order \(h\) for the same swapped-location observations; then this pair's obstruction is a testing or **relative half-gap** statement, not a necessity result for absolute consistency. The ordinary single-band perturbation lower can be embedded with all mass in the ordinary/unmarked band if the broad prior allows that; it does not match the \(N=n\alpha\eta\) dependence of the displayed tagged rate. Do not promote either pair argument to a universal absolute noise or efficiency lower over a narrower prior or a physically unqualified tag. No unknown phase, practical dose, detector, simulated data, optical computation or repository work.
