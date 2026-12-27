# Automatic one-singular-positive-truth uniqueness for monochromatic or two-bracket-endpoint spectrum, every fixed integer polynomial apodizer

**Author corollary conditioned on all-m theorem and forward coefficient audit.** Fixed known integer m>=1, physical normalized radial polynomial pupil amplitude (1-|xi|²)^m_+, calibrated reciprocal outer cutoff s in known compact [L,S] subset (0,infinity), unit admitted gain, zero chromatic shift, fixed registered native square, common compact admitted spatial K. True actual ordinary HIT/MISS exact means on a nonempty open 2D real pose patch. Both compared worlds arbitrary positive joint probabilities P+,P- on [L,S] x K, spectral marginals not supplied, include atoms or continuous distributions. Here P+ is a positive truth spatially supported on a Borel planar null set N in K. For each m, exact law automatically fixes the incident scalar moment at d=2m+1. Combined with the previously derived all-angle AC leading marginals, this yields exact one-singular-world full joint identification if its actual spectrum is a single arbitrary unknown cutoff, or supported on the two known bracket endpoints with unknown weights. No external measured spectral moment or spectral label needed, no assumption these restrictions hold in the competing world.

Dependencies:
 - the corresponding research theorem section 3 first odd coefficient (5).
 - the corresponding research theorem sections 3,5,6 (all-angle actual parity, exterior leading coefficient nonzero, full singular signed-variation uniqueness, independent math PASS).
 - the corresponding research theorem section 1 derives AC *before singularity assumption* and the resulting shared null-support weighted restrictions and leakage inequalities. The short identities used here are spelled out.

## 1. A true incident scalar spectral moment is automatically determined by the first odd native germ

Put D=P+-P-, let d=2m+1, mu_beta the signed spatial marginal with weight s^beta. For any fixed real unit vector e, write native central optical function H^nat, with centered analytic germ about zero. The actual ordinary exact equal law gives both identical-zero signed germs

  integral H^nat(+s t) exp(-it e dot x) dD(s,x) = 0,
  integral H^nat(-s t) exp(-it e dot x) dD(s,x) = 0

through analytic continuation of the distinct actual positive and negative real rays near zero. Both share exactly the same compact-source Fourier factor; neither is an extra observation nor source conjugation. In fact the physical square field is compact-bandlimited real analytic; equality on pose patch extends to whole plane and its known square Fourier factor nonzero near DC supplies these optical germs.

The literal normalized apodizer's odd native part first arises in order d, and its coefficient is nonzero:

  [H^nat(y)-H^nat(-y)]/2 = c_m y^d + O(y^(d+2)),
  c_m = (-1)^(m+1) 2^(4m+1) B(m+1,m+1) B(1/2,m+1)/E_m !=0,
  E_m=pi/(2m+1).

This is the forward theorem (5), not an asserted generic analytic property. Since compact s and x make the remainder uniform in the integrated germ, subtract the two zero germs, divide by 2 c_m t^d and let nonzero real t tend to 0. Dominated convergence of exp(-it e dot x) gives exactly

  mu_d(K) = integral s^d dD=0,
  M_d(P+)=M_d(P-)=:M,   M_beta(P):=integral s^beta dP .               (1)

The spatial Fourier constant at t=0 is the true unit total incident mass per compared world; no independent spectral reference is invoked. In particular unknown arbitrary spatial dependence of the spectrum does not affect this scalar identity. This does not identify all higher odd spectral moments because subsequent Taylor terms can mix with spatial moments. The present argument only uses the first nonzero odd term.

## 2. Both DC and exterior weighted singular restrictions are exact

The accepted all-m parity row has nonzero highest term q_(m,m), gives muhat_(2m)(te)=O(t^-2) uniformly all real e, by bounding lower fixed weighted marginal Fourier transforms. The actual upper native exterior after exact parity log-t cancellation has leading nonzero polynomial b_(2m+1)t^(4m+2)muhat_(4m+2)(te); all other terms grow at most O(t^(4m)), by compact s, constant weighted/log TVs and absolutely convergent inverse tail, giving muhat_(4m+2)(te)=O(t^-2) all-angle. Both conclusions need no singularity of D initially. Planar Plancherel therefore gives both signed marginals AC with H^sigma density for 0<=sigma<1.

Thus on the true area-null N, their signed restrictions vanish. With beta=2m=d-1 or beta=4m+2=2d,

  [integral s^beta dP+]|_N = [integral s^beta dP-]|_N.

Since P+ is wholly supported on N, writing epsilon=P-([L,S] x (K\N)), positivity and lower cutoff bound imply

  M_beta(P-)-M_beta(P+)
     = integral_(x notin N) s^beta dP-
     >= L^beta epsilon >=0.                                       (2)

The matching upper <=S^beta epsilon also holds. In particular either shared weighted scalar would suffice to force support equality, but no such external scalar is presumed here. Instead use the automatically shared moment (1) and elementary sharp positive probability moment envelopes.

## 3. Monochromatic truth, unknown cutoff: arbitrary positive competitor

Set Y=s^d, a=L^d, b=S^d and gamma=(d-1)/d in (0,1). For each positive unit joint law with mean E[Y]=M, concavity of Y^gamma and Jensen give

  M_(d-1)(P)=E[Y^gamma] <= M^gamma.                                  (3)

If the true P+'s spectral marginal is concentrated at one unknown s_* in [L,S], regardless of where its singular spatial support lies, then M=s_*^d and P+ attains the upper envelope (3):

  M_(d-1)(P+)=s_*^(d-1)=M^gamma.

The arbitrary positive P- has same M by actual (1), so its M_(d-1) cannot exceed that of P+. But (2) forces an increase of at least L^(d-1) epsilon if any positive probability escaped N. Hence epsilon=0, both compared spatial marginals are supported on N, and the accepted all-m singular signed-variation theorem applies to D=P+-P-. Consequently full joint P-=P+, including its previously unknown spectrum and all unknown spatial positions/profiles. Competitor monochromaticity was not assumed. The result relies on true probability mass normalization and a fixed positive cutoff bracket, not knowledge of s_*. It applies even to an infinite singular spatial true support.

## 4. True spectrum supported on bracket endpoints only, unknown probabilities

For Y in [a,b], the nonnegative product (Y-a)(b-Y) gives Y² <= (a+b)Y-ab. Hence for any positive unit joint probability with E[Y]=M,

  M_(2d)(P)=E[Y²] <= (a+b)M-ab.                                     (4)

If P+ has spectral marginal carried by {L,S} (either or both endpoints, arbitrary unknown endpoint weights and arbitrary spatial dependence), then equality in (4) holds. P- has the same M by actual (1), so M_(2d)(P-)<=M_(2d)(P+). Inequality (2) now at beta=2d gives L^(2d)epsilon<=0. Thus P- also carried spatially by N, the accepted singular signed-variation theorem again proves full joint equality. No endpoint support constraint imposed on P-.

This guard is the **actual known admitted bracket endpoints**, not merely any two unknown spectral atoms: an interior two-color law generally does not saturate (4). If L=S the spectrum is automatically monochromatic and the previous result already applies (the chord envelope (4) is also then equality). The theorem does not claim arbitrary two-color truth outside these guards or arbitrary singular positive truth at all spectra.

## 5. Deterministic partial support bound even for general spectra

Under the same actual equal-law setup but P+'s spectrum arbitrary, combine (1)–(4) and (2) to obtain

  epsilon <= min{
      [M^gamma - M_(d-1)(P+)] / L^(d-1),
      [(a+b)M - a*b - M_(2d)(P+)] / L^(2d),
      1
  }.                                                               (5)

All bracketed deficits are nonnegative by Jensen/chord. Vanishing first deficit is precisely monochromatic spectrum because gamma in (0,1) is strictly concave on [a,b] when a<b; vanishing second is precisely support on the known endpoints because (Y-a)(b-Y)>0 in the open interval. Small deficits therefore bound the positive rival mass outside the true area-null spatial support, though they need not force exact support or full-joint uniqueness. No spectral weighted total except M automatically shared or separately observed; the deficits in (5) are properties of the true source (may not be independently known), not a proposed empirical estimable certificate. The bounds are sharp moment envelopes as scalar probability moment inequalities; no claim optical attainment of their leakage bounds.

All results are deterministic exact actual ordinary full-field laws of the fixed known normalized integer polynomial pupil, arbitrary compact positive joint competitors and unknown originally dependent spectral/spatial laws. They use the physical leading nonanalytic cusp to infer a scalar moment and full singular signed-variation identification after positivity support reduction. No added measured moment/category, no arbitrary broad singular-spectrum resolution, no stability for approximate equality, no finite counts, or device/experiment claim. Independent math and physical scope review requested.
