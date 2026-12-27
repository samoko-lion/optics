# Independent Response math addendum: below-band versus omitted-gap first leakage (§§3–4)

PASS, narrow mathematical scope. This completes the separate check of §§3–4 of SCIENCE_HARD_ANNULUS_COMPLETE_SPIN_GRAPH_TWO_STEP_DISTRIBUTION_RELATION.md. The earlier §§1–2 audit remains separate. No optical transfer, source alias, target membership or data/run audited here.

**1. Antecedent convergence used with the new support location.** I checked the held, independently reviewed full graph mechanism in SCIENCE_HARD_ANNULUS_CENTRAL_JET_COMPLETE_POLYNOMIAL_GRAPH_CONVERGENCE.md, specifically §§2–4. Its \(C^1\) multiplier norm bound on \([0,Y]\), Taylor-shift integral, explicit Gevrey-2 estimate for a fixed compact-interior bump, simultaneous Bernstein derivative bounds and summable \(v\)-series do not require the support to lie below 1. They apply to a bump strictly inside the omitted gap \((c^2,c^4)\subset(0,Y)\), \(Y=c^6\), as well as to the below-band bump. Both vanish near y=0 and on the actual squared-spectral selected sets \([1,c^2]\cup[c^4,c^6]\). Thus setting \(P_*=yh\) gives zero leading restriction in both cases and the same inherited full compact-uniform graph convergence (not just convergence of the first coefficient). In the first lowering formula \(Qh(0)=0\), so the singular Euler factor simplifies to the stated R without the constant subtraction. This validates the support substitution conditional on that earlier accepted graph-to-test-span premise, not an independent optical membership proof.

**2. Exact dilation algebra.** Expand \(Qh(c^4y)\). The first two terms in the summation are \(a_0h(c^2y)\) and \(-\rho a_0h(y)\); relabeling the remaining indices j→j−2 gives \(\rho^2[Qh(y)-h(y)]\). Since \(\rho a_0+\rho^2=1\), donor (5) follows exactly. All sums are legitimate on bounded arguments, indeed only finitely many nonzero h terms there for a bump supported away from zero. R commutes with fixed inner dilation wherever arguments are defined, by its integral formula; no endpoint subtraction reappears because h,Qh and H vanish at zero. For \(y\in[1,c^2]\), the largest \(c^4y\le c^6=Y\), so no extension outside the admitted mathematical approximation interval is needed.

For the below-band bump, \(H(y)=h(c^4y)+a_0h(c^2y)-h(y)\) is supported below 1. Substitution gives its two weighted integrals with factors \(c^2+a_0c-1=2(c^2-1)\) and \(\rho^2+a_0\rho-1=0\) against \(A_h,B_h\). With \(z=ty\), for \(y\ge1\) one gets
\[
 RH(y)=3\sqrt y\!\int z^{-3/2}H(z)dz
      -\frac{1}{2\sqrt y}\!\int z^{-1/2}H(z)dz
      =6(c^2-1)A_h\sqrt y .
\]
Since \(\rho^2c^2=1\), \(d_1(c^2s)-d_1(s)=s RH(s^2)=6(c^2-1)A_hs^2\) on B1. Thus (6) is correct, including the absence of a constant term.

**3. Gap bump counterdirection.** For \(h\ge0\) nonzero supported strictly inside \((\alpha_g,\omega_g)\subset(c^2,c^4)\), all Q and R arguments for \(y\le c^2\) lie below support, so \(d_1=0\) on B1. Choose \(y'\in[c^4,c^4+\delta]\) with \(\delta>0\) small enough for \(\rho^2(c^4+\delta)<\alpha_g\) and \(c^4+\delta\le c^6\); possible since \(\rho^2c^4=c^2<\alpha_g\). For every \(z\le y'\) all nonidentity Q dilations have argument below support, hence \(Qh(z)=h(z)\). But \(y'>\omega_g\), so the same z=ty substitution integrates the entire bump and gives
\[
 d_1(s')=\rho^2[3A_g(s')^2-B_g/2],\qquad s'=\sqrt{y'}.
\]
For s in a positive interval next to 1, \(s'=c^2s\) belongs to that next-band region, and \(d_1(s)=0\), so the difference is \(3\rho^{-2}A_gs^2-\rho^2B_g/2\), exactly (7). Both integrals \(A_g,B_g>0\). The nonzero constant term cannot agree with a homogeneous quadratic on a positive-length interval. Independent s-constant first radial additions cancel in the two-band difference, and the zero graph gives the same zero B1 first coefficient with a different B2 first coefficient from this gap bump. Thus the below-band subclass relation is not universal even among these controlled analytic-in-v graph limits.

No correction required. The first coefficients are derived from the strong inherited uniform graph convergence with compact radial-series control in these particular bump families; no Taylor extraction from an arbitrary mixed-norm limit is asserted. These are test-space directions, not source perturbations. No inference about the group-indicator target or a physical instrument.
