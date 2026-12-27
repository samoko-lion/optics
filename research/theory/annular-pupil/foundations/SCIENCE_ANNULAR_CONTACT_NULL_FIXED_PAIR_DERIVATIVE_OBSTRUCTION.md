**New recovery-stage analytic author proof, independent static math PASS.** Actual normalized annular OTF differentiability; fixed exact contact-null target-gap pairs cannot also derivative-null. Uniform Hellinger squared Θ(e²) on exact-null fixed-gap class and simple iid oracle test iff n e² grows. Moving-source compensation not excluded or general minimax.

# Cubic target excludes first-order flatness of a fixed annular contact null

**Author-only analytic donor, independent audit requested.** A method-specific obstruction to improving the subcritical near-contact lower by choosing a different fixed contact-null pair (or even a varying sequence of exact contact-null pairs). This is not an optimality result for all nearby sources, nor a higher-order near-contact lower. No computations or new acquisition.

## 1. Exact same model and the missing derivative-matching idea

Use the actual annular touching pair and prior in optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md and its two independent audits. In particular [L,U]=[1,3], q=1/2, η=1, known d=0, cubic unit target τ(s)=s³/10, normalized annular OTF H_ρ(s|k|), same native square Q and registered bounded pose set with a nonempty open fitting square F, true source incidence with one exhaustive HIT/MISS category. Contact ρ_c=L/U=1/3, and subcritical e=ρ_c−ρ>0. Keep a common compact spatial support and strictly positive selected tensor/size reserve in the astrophysical source class. The held pair is a fixed contact alias with nonzero shear separation. The already-audited near-contact lower donor (optics_annular_touching_alias_known_subcritical_near_contact_finite_incident_lower_20261223.md and its independent Redteam audit) gives a quadratic upper on per-incident KL for that pair at known common subcritical ρ.

Can one improve this *construction* by requiring a fixed contact alias with zero first derivative in ρ of the actual full optical field difference, thus making its response o(e)? The answer is no. More strongly, a family of pairs individually in the exact contact kernel, all with a fixed positive target shear separation and fixed compact prior, cannot produce o(e) subcritical response in the same registered iid fitting-square experiment. It remains possible in principle to add a source-dependent correction that is not in the contact kernel; §5 states precisely the additional range equation such a construction would need to solve.

Write v for the difference of joint source probability measures q(s)ds f(dx|s), with equal known spectral marginal. Thus v has zero spectral marginal, compact support in (s,x), total variation ≤2, and conditional mass difference zero in the sense of its spectral disintegration. Let

G_{ρ,v}(k)=∫ H_ρ(s|k|) exp(−ik·x) dv(s,x).

This is the difference of pre-aperture Fourier fields. The square HIT response difference A_ρv(z) is the inverse Fourier transform of W(k)G_{ρ,v}(k), where W(k)=∫_Q exp(−ik·y)dy for the fixed centered registered square. A different fixed choice of center merely multiplies by a known phase; throughout W(0)=|Q|>0 and a fixed DC window is safe for division. G is compactly frequency supported in {|k|≤1/L}.

## 2. Differentiate only the common known annulus

The normalized overlap formula
H_ρ(|u|)=|A_ρ ∩ (A_ρ−2u)|/|A_ρ|,
A_ρ={y:ρ<|y|<1},
gives a uniform local Lipschitz bound in ρ on a compact neighborhood of ρ_c strictly inside (0,1), by the symmetric-difference area argument of the audited near-contact lower. For almost every u at fixed ρ_c the ρ derivative H'_c(|u|) exists: the clear inner, outer and unequal-disc cross overlap formulae are smooth in the radii away from the finite transition circles |u| in {0,ρ_c,(1−ρ_c)/2,(1+ρ_c)/2,1}. These circles have plane measure zero, including any coincidences at ρ_c. The derivative is bounded almost everywhere by the same uniform Lipschitz constant, and has the same compact support as H. Dominated convergence then shows

r(e)=∫_{|u|≤1} |[H_{ρ_c−e}(|u|)−H_c(|u|)]/(−e)−H'_c(|u|)|du →0.

For each admitted s, scaling u=sk gives at most L⁻²r(e) for the analogous k integral. Thus multiplication by the square multiplier and Fourier inversion give a uniform differentiability expansion

A_{ρ_c−e}v = A_c v − e A'_c v + o(e)

in sup over all real poses and all such signed v with TV≤2. Explicitly the remainder divided by e is bounded by 2(2π)⁻²|Q|L⁻²r(e). A'_c uses the bounded compact multiplier H'_c(s|k|) in the same law. This is a genuine derivative of the normalized intensity transfer and true raw square capture, not of crop-normalized output.

Both A_cv and A'_cv are real analytic in the two pose coordinates (inverse Fourier transforms of bounded compact-frequency functions). If each vanishes on the nonempty open F, each vanishes everywhere by real analyticity and hence its Fourier field vanishes by Fourier uniqueness. Near DC, W is nonzero, so

G_{c,v}(k)=0,       G'_{c,v}(k)=0

on a fixed low-frequency disk. Conversely the stationary fixed-source derivative-matching hypothesis would require precisely this simultaneous vanishing there. Only this local necessary implication is needed.

## 3. The signed order-five and order-four rows force zero target contrast

For small positive t on a real unit ray u, let M_j(s) denote the signed conditional directional raw moment of (u·x)^j of v at color s (or integrate directly against v). All directional source Taylor expansions are uniform because the spatial support is fixed and compact. For ρ near ρ_c and t so small that tU<min(ρ,(1−ρ)/2), the cross overlap is physically saturated, with normalized area C=ρ². The known clear OTF H(x)=(2/π)[arccos x−x sqrt(1−x²)] has H(x)=1−(4/π)x+(2/(3π))x³+O(x⁵). Therefore the actual low annular branch satisfies

H_ρ(st)=1+c_1(ρ)st+c_3(ρ)s³t³+c_5(ρ)s⁵t⁵+O(t⁷),

c_1=−4/[π(1−ρ)],   c_3=2/[3πρ(1−ρ)],   c_3/c_1=−1/(6ρ).

There are no higher even powers on this signed positive branch: the constants in the saturated cross term leave constant one, and the other clear Taylor terms are odd. In particular (c_3/c_1)'=1/(6ρ²)≠0.

Let U_4=∫ s(u·x)^4 dv and V_2=∫ s³(u·x)^2 dv. Taking the **real** coefficient of t⁵ in G( t u ), with Fourier exponent −ik·x, yields

[t⁵] Re G_{ρ,v}(tu) = c_1 U_4/24 − c_3 V_2/2.

The c_5 pure mass contribution cancels exactly because v has zero spectral marginal; the signed compact-source real transform itself is even. If A_cv=0 on F, the row is zero at contact, so U_4=12(c_3/c_1)V_2. Its derivative at contact, with v fixed, is consequently

[t⁵] Re G'_{c,v}(tu)
= (c'_1 c_3/c_1 − c'_3)V_2/2
= −c_1 (c_3/c_1)' V_2/2
= V_2/[3πρ_c²(1−ρ_c)].

At the held contact ρ_c=1/3 this equals (9/(2π))V_2. Thus if the fixed derivative field also vanishes on F, V_2=0 in every real direction. Polarization gives the entire s³-weighted raw second moment difference zero.

The held sources already have the same known zero centroids, but even without that assumption the target first moment is forced equal in this fixed-chart model. Put U_3=∫s(u·x)^3dv and V_1=∫s³(u·x)dv. The coefficient of t⁴ in Im G is c_1 U_3/6−c_3 V_1, by the convention Im exp(−it u·x)=−t u·x+t³(u·x)^3/6+…. Contact equality yields U_3=6(c_3/c_1)V_1, and the derivative coefficient equals −c_1(c_3/c_1)'V_1, nonzero multiple of V_1. At 1/3 the multiplier is 9/π. Thus simultaneous zero field and zero derivative also give equal target first moments.

The actual target is the normalized s³-weighted source law (factor 1/10 here), so these are precisely its raw covariance/centroid rows. Equal raw first and second moments give equal centered target covariance, hence equal selected shear whenever the common intrinsic isotropy/positive tensor reserve converts that covariance to shear. The touching alias has a nonzero trace-free covariance difference, so in particular its stationary first derivative cannot vanish on any nonempty open pose patch. This proof does not require evaluating the touching witness's rational endpoint cofactors; it rules out stationary derivative matching for *every* contact-null pair with different cubic target covariance in this known zero-phase/unit-efficiency model.

## 4. Actual one-shot Hellinger order of contact-null families

Fix a logged iid pose design ν_F uniform on the same nonempty fitting square F, with its compact closure in the declared pose bound. The full observation is (pose, HIT/MISS) with raw probability J_{ρ,f}(pose) under each world. For a fixed contact-null pair with Δ>0, the preceding argument implies ‖A'_cv‖_{L²(ν_F)}>0: a nonzero continuous function analytic on F cannot be zero ν_F-a.e. there. From the uniform differentiability expansion and A_cv=0,

‖A_{ρ_c−e}v‖_{L²(ν_F)} = e(‖A'_cv‖_{L²(ν_F)}+o(1)).

For Bernoulli raw probabilities p,q, h²(p,q)=(√p−√q)²+(√(1−p)−√(1−q))² ≥(p−q)²/2 (each square-root denominator is at most four). Hence the one-incidence Hellinger discrepancy of the held stationary pair is at least c e², with c>0. Compact true HIT/MISS category floors from the independently audited previous proof and the Lipschitz response upper give h²≤C e². Its actual one-incidence Hellinger squared is therefore Θ(e²); this is not a sharp numerical constant, adaptive optimal policy, or minimax statement.

In fact the lower on the discrepancy order is uniform over the following restricted families. Fix ε>0; require every pair to be an exact raw contact alias at ρ_c and to have selected shear separation ≥ε, with the common compact source support, fixed spectral marginal and fixed positive target tensor floor. Take the weak closure of these pairs in the compact space of joint probability measures on [L,U]×K (K the fixed compact spatial support). This is a legitimate enlargement for this obstruction, not a new claim of admissibility of singular sources; the algebra above applies directly to finite compact signed joint measures without assuming densities, so it also holds at the limits.

The response and derivative kernels are jointly continuous in (pose,s,x) on compact sets. For the derivative this follows by substituting u=sk in the Fourier integral, with fixed integrable H'_c(|u|), continuous square multiplier/phase functions at u/s, and s≥L>0. The response maps are therefore continuous under weak convergence, in L²(ν_F) (indeed in the sup norm on the fixed compact pose closure by uniform kernel equicontinuity). Exact contact equality of the full continuous F field is closed, and the selected shear gap condition is closed because target weighted first/second moments are continuous on this compact support and the positive selected tensor floor ensures continuous shear extraction. If the derivative L² norm could tend to zero along such pairs, their limit would be a contact-null pair with Δ≥ε and derivative zero, contradicting §3. Thus its infimum on the restricted closed set is a strictly positive c_ε.

The previous uniform expansion then gives ‖A_{ρ_c−e}v‖_{L²(ν_F)}≥(c_ε/2)e for all sufficiently small e and all these contact-null pairs, including ones selected differently at different e. The same uniform nonzero category floors follow by compactness over all conditional source positions and colors on the fixed bounded pose set, as established earlier. Their Hellinger squared is uniformly bounded above and below by positive constants times e². In particular varying the exact contact-null witness while holding the target gap fixed does not achieve a higher power of e by itself. This is a methodological obstruction in the *same incident logged iid experiment*. It is not a lower on all pairs of the subcritical model and does not reverse the previous adaptive minimax lower.

For a fixed contact-null pair, one could distinguish the two simple hypotheses consistently in the iid design if N_s e²→∞: their one-incidence affinity is 1−h²/2≤1−ce²/2 and the product likelihood-ratio test has sum of errors at most the product affinity. This is only a two-point oracle test, not an estimator over arbitrary profiles. It helps explain why the existing fixed-pair argument alone cannot strengthen the necessary N_s e² scale.

## 5. Exact open range question for moving source corrections

The preceding impossibility assumes exact contact equality for the selected pair itself, and differentiates the common operator while holding the source difference fixed. It must not be used to rule out more general e-dependent source pairs. Suppose instead v_e=v_0+e w+o(e) in signed-measure TV, where A_c v_0=0 and v_0 has a nonzero actual target gap, and w has zero spectral marginal and support in the same compact reserve. The actual one-way subcritical expansion has first-order term

A_{ρ_c−e}v_e = e(A_c w−A'_c v_0)+o(e).

Therefore a first-order cancellation in this smooth-family ansatz is equivalent to solving the genuine optical range equation

A_c w = A'_c v_0 on F,

and the source perturbations must independently remain physically feasible on both worlds (normalized and nonnegative, with the selected size/isotropy reserves). By analytic continuation this equation constrains the whole physical square field, not just a finite collection of low DC moments. If w is split into two fixed bounded conditional density tangents supported on a common positive baseline reserve and has the required zero marginal, physical positivity and normalization can be retained for sufficiently small e. Merely writing a formal distributional inverse or shifting spectral atoms across the fixed endpoints is not enough.

For illustration the necessary real t⁵ row of such a w is

c_1 U_4(w)/24 − c_3 V_2(w)/2
= −c_1(c_3/c_1)' V_2(v_0)/2,

which is nonzero in a spin direction with the touching cubic covariance contrast. Unlike in the stationary case, the two unknown moment rows of w can in principle supply this value. They are not forced to vanish separately. No contradiction in this row alone excludes such a correction; equally, satisfying it does not solve the continuum range equation or ensure positivity. Higher-order cancellation would require additional genuine optical range conditions and the appropriate order of operator differentiability, not assumed at moving overlap edges.

This is the remaining precise feasibility obstacle for trying to improve the existing same-operator near-contact lower. We have proved the no-first-derivative-null result and the exact e² discrepancy order within the entire contact-null family, but have not established whether first-order source compensation outside that kernel exists. No stronger minimax lower, universal matching rate or practical acquisition budget is asserted.
