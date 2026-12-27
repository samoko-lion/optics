# Independent math audit — signed hard-annular gap rows and chosen triangular inverse near special cancellation

**PASS.** Audited \`SCIENCE_HARD_ANNULUS_NEAR_SPECIAL_TRIANGULAR_INVERSE_CONDITIONING.md\` (97 lines, 11,354 B at read). Scope exactly conditioning of a selected algebraic row inverse for certified gap rows at known fixed pupils, not optical-law or minimax conditioning. No numerical/optical run.

## 1. Minor, path expansion, and row norm

For all four physically clustered threshold types (outer 1, cross upper u=(1+ρ)/2, inner ρ, cross lower ℓ=(1−ρ)/2), z=ρ² in (0,1), Z=1−z, signed increment columns A_i=e_{o_i}−2z e_{x_i}+z e_{p_i}. Cross lower contributes zero increment but remains in physical grouping. Previous exact signed-cluster audit gives R=L_c A/Z, with L_c the unit cumulative matrix of actual gap rows (including central). Ordered cluster indices satisfy o_i≤x_i≤p_i since thresholds ordered for each fixed wavelength and connected clusters preserve order. Ordinary row rank test unaffected by invertible L_c and positive Z.

Distinct outer cluster rows sorted and selected as minor T give lower triangularity: column i has no support before its own distinct outer row. Diagonal cases and entries follow by literal sum of coefficients at o_i: 1 if both subsequent thresholds later; 1−2z if cross upper coalesced but inner later; 1−z if all three coalesced. No cross-upper-later but inner-coalesced possibility by ordering. Off diagonal contains no other column's outer term, hence belongs {0,−2z,z,−z} and has absolute value ≤2. For z≤z_max<1, stable diagonal ≥c=1−z_max; weak diagonals absolute δ=|1−2z|. For known δ>0 the minor invertible. At δ=0 a weak diagonal makes this minor singular, not necessarily the full row collection.

Write T=D+N strictly subdiagonal N. Exact T^−1=Σ_{k=0}^{K−1}(−D^−1N)^kD^−1 by triangular nilpotence. Indeed each entry is a sum over paths j=i_0<...<i_k=i; the kth product is (−1)^k ∏N_{i_l,i_{l−1}} /∏_{l=0}^k D_{i_l,i_l}. Singleton path covers inverse diagonal. Nonzero path visits distinct vertices. If p is maximal weak-vertex count among nonzero paths including singleton, denominator lower c^{k+1−q}δ^q, q≤p; since c,δ≤1, absolute term ≤2^k c^{−k−1}δ^−p. Total paths ending at row i over all starting columns and length k ≤C(i−1,k) by choosing the k earlier vertices; any missing edges reduce count. Sum yields
\[
\|T^{-1}\|_\infty\le c^{-1}(1+2/c)^{K-1}\delta^{-p}.
\]
Correct, conservative, no absence-of-cancellation assumption. If no weak vertices, p=0. If weak vertices cannot lie together on a nonzero path, p≤1; possible cancellation can improve actual norm. For fixed pattern, entries may be zero by coalescence; definition uses actual nonzero paths. No claim sharp p exponent except the separately exact 2x2 example.

## 2. Raw data row error transport

Given true scalar raw moment group vector x and already valid gap-row moment vector y=Rx, exact recovery is x=T^−1 P Z L_c^−1 y where P selects outer rows. Selection row norm one; L_c^−1 successive differences with first vs known all-extinct zero has induced infinity norm ≤2. Therefore
\[
\|\hat x-x\|_\infty\le 2Z \|T^{-1}\|_\infty\|\hat y-y\|_\infty.
\]
For coordinatewise RMS errors ≤σ, same expression bounds each coordinatewise RMS by scalar L2 triangle inequality on the fixed linear combination, without row independence. This does NOT assert expected maximum norm bound with the same σ; donor correctly says maximum coordinatewise RMS. Shared actual incidents remain the same. Tensor components via fixed polarization; normalize each unnormalized group raw moment by its known m_i (or by m_i/m when score estimates are under union normalization), then centralize; positivity/tensor and shear-specific guards still required if extending to normalized selected shear. Certified gap errors come only from actual previously qualified optical score proof at the fixed geometry; algebra alone gives no uniform analytic-continuation constants as geometry varies.

## 3. Near-special fixed bracket and literal geometry

Windows W1=[1,6/5], W2=[3/2,15/8] in [1,2]. For 707/1000≤ρ≤708/1000, direct threshold intervals in decreasing radial coordinate:
O1=[5/6,1], X1=[5u/6,u], P1=[5ρ/6,ρ],
O2=[8/15,2/3], X2=[8u/15,2u/3], P2=[8ρ/15,2ρ/3],
lower thresholds L1=[5ℓ/6,ℓ], L2=[8ℓ/15,2ℓ/3].
Bracket lies strictly inside (2/3,5/7). ρ*=1/√2 inside by squares .499849<.5<.501264 (literal rational arithmetic). Verify C1=O1+X1 connected: u>5/6, X1 lower smaller than outer lower, upper u<1. Its lower endpoint 5u/6 exceeds ρ exactly when ρ<5/7. C2=P1+O2+X2+P2 connected: P1 lower<2/3 requires ρ<4/5, P1 upper>8/15 obvious. O2 lower< X2 upper since u>4/5, O2 upper> X2 lower. X2 lower<P2 upper equivalent ρ>2/3, and X2 upper>P2 lower. Its top ρ>2/3 and ≥ other upper ends, bottom 8ρ/15; this bottom exceeds ℓ since ρ>15/31. Lower clusters separate: 2ℓ/3<5ℓ/6 and ℓ>0. Thus four exact distinct components C1,C2,L1,L2 throughout bracket. Cross-lower clusters remain physically present even though no increment. Noncentral interval (ρ,5u/6) a true gap; uniform subinterval (709/1000,710/1000) because maxρ=.708 and min 5u/6=569/800>.710. Central interval (1/100,1/50) below smallest edge 8ℓ/15=4(1−ρ)/15≥(4/15)(292/1000)>.02. A fixed protected square-safe subinterval can be chosen since isolated transform zeros on any nontrivial ray, known square and fixed intervals. These are actual fixed real status gaps, no uniform moving-pupil continuation theorem.

C1 row increment (1−2z,0); C2 (z,1−z); lower rows zero. Cumulative normalized row first y_1=(1−2z)x_1/Z, central y_c=x_1+x_2. For δ>0 exact chosen inverse
\[
\binom{x_1}{x_2}=
\begin{pmatrix}
Z/(1-2z)&0\\
-Z/(1-2z)&1
\end{pmatrix}\binom{y_1}{y_c}.
\]
Induced infinity norm max(Z/δ, Z/δ+1)=1+Z/δ exactly (attain by generic algebraic signs of row perturbations). Diverges at special z=.5 for this chosen representation, remaining finite for known non-special. At exact special, y_1=0 source row and all ordinary average rows span only sum, not necessarily actual optical gap field zero. In particular recently audited log-coefficient partial rows may add information in other geometries; this algebraic sensitivity does not prove that full optical records or an alternative estimator have this instability.

## Final scope

PASS path series, weak-vertex exponent and finite row-count bound, fixed bracket and real protected gaps, exact two-row inverse norm, coordinatewise RMS transport without independence. Known fixed geometry and certified upstream row errors only; no unknown ρ, uncertain cluster membership, closing gaps, growing K constants, rate or physical noise lower, no full-law rank necessity. No run performed.
