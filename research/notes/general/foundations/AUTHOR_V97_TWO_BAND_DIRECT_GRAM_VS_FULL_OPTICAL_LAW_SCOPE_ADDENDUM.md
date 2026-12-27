# Scope addendum: two-band direct routing scores versus complete optical information

**Status addendum:** the quantitative comparable-band fixed-collar actual true-count threshold is now dual PASS; see SCIENCE_QUADRATURE_CORE_UNION_TAG_COMPARABLE_BAND_ACTUAL_COUNT_THRESHOLD.md. Unequal-mass matched criterion remains open. Dated author assessment otherwise preserved.

**v97 author-only supplementary map.** The joint direct Gram theorem and the phase-core rank-one union-label full-field recovery have independent mathematical and physical-scope PASS. The fixed-collar quantitative comparable-mass extension has three independent math PASS records, but its physical-scope readback is still pending at this seal. No change to the main manuscript or to the accepted single-band theorem.

## 1. What the direct matrix actually says

Use either named fixed known normalized pupil, common compact spatial support, known positive compact-band incident spectrum, unit gain, zero calibrated displacement and the broad independent conditional-source prior from the single-band theorem; two known disjoint selected sets $B_1,B_2$ of true prewindow masses $m_1,m_2\to0$, and complement $B_0$, $m_0=1-m_1-m_2$. One true incident yields one actual known exclusive membership-conditioned HIT mark or true pooled MISS, with registered pose. No extra independent spectral samples.

Let $U_i$ be the known mark probability laws conditional on actual HIT in group $B_i$, on a standard-Borel space (finite categories included), $A=\sum_{i=0}^2m_iU_i$, and $r_i=dU_i/dA$. Put
$$
 d=(r_1-r_0,r_2-r_0)^T,\quad M=\operatorname{diag}(m_1,m_2),\quad
 e=Md,\quad G=\int ee^T\,dA .
$$
The directly unbiased two-row scores for the actual normalized raw capture fields $(J_1/m_1,J_2/m_2)$ have constraints $\int w\,dA=\mathbf 1$, $\int we^T\,dA=I_2$. They exist iff $G$ is invertible. The unique direct Loewner minimum is $w_*=\mathbf 1+G^{-1}e$ on one actual mark and zero on MISS, with squared-reference-norm matrix $C=\mathbf 1\mathbf 1^T+G^{-1}$. The actual joint score second moment is bounded PSD by $C$; qualified fixed iid raw-field coefficients have covariance bounded by $C\otimes I/n$. Inherited real-pose moment scores therefore give **sufficiency** of $n\lambda_{\min}(G)\to\infty$. The classical information/projection algebra should receive the same Fisher and missing-information credit (Kharazmi–Balakrishnan, *Entropy* 2021, DOI 10.3390/e23030363, §3 Theorem 4 proof Eq. 7; Louis, *JRSS B* 1982, DOI 10.1111/j.2517-6161.1982.tb01203.x, §3.1/Eq. 3.3) as the earlier scalar theorem.

The independently constructed actual positive ordinary equal-law source basis has a uniformly nonsingular selected **target-covariance** response matrix; on the actual optical fields, define separately $L_{ij}(p)$ as raw band-$i$ capture difference divided by $m_i$ for the source basis pair $j$. Its diagonal is uniformly bounded and its off-diagonal entries obey $|L_{ij}(p)|=O(m_j)$ for $i\ne j$. For each unit perturbation direction $c$, true mark density differences are $(L(p)c)^Te$, with MISS unchanged and a common positive physical capture floor. The actual causal lower is governed by
$$
 n\sup_p c^T L(p)^T G L(p)c ,
$$
not merely $nc^T Gc$. The lower yields the necessary directional condition $n\inf_{\|c\|=1}\sup_p c^TL(p)^TGL(p)c\to\infty$ and in particular $n(G_{jj}+m_j^2G_{kk})\to\infty$ for $k\ne j$, or $nG_{jj}\to\infty$ in the fixed separated-support localized-alias subclass. Optical response can depend on pose and band. Neither the diagonal conditions nor the directional necessary condition are claimed sufficient.

**Do not replace this with a smallest-eigenvalue iff.** A small-eigenvalue routing direction need not remain small in $G$ after multiplication by the pose-dependent $L(p)$. That is why the scalar single-band consistency criterion $nm^2D\to\infty$ does not automatically become the smallest-eigenvalue criterion for two selected covariances.

## 2. Actual union HIT: explicit counterexample to Gram necessity

In the separately fixed normalized quadrature-core model $D_1+iD_{1/2}$, uniform $q=1/3$ on $[1,4]$, take positive-mass fixed intervals $B_1\subset[1,5/4]$, $B_2\subset[3,13/4]$. A single real union mask $h=1_{B_1\cup B_2}$ records T (union HIT), O (other HIT), or true MISS. Both selected groups have identical label law, so $G$ has rank exactly one for all positive masses. Two membership-only direct rows cannot distinguish them.

But the **actual single union field** $T=J_1+J_2$ has a fixed strict optical support collar $(1/3,2/5)$: both normalized clear contributions from $B_2$ are extinct there, while those from $B_1$ are active. Equality of open-pose laws extends by bandlimited analyticity to equality of complete union fields. Known square-factor division on protected nonzero segments gives equality of their actual signed collar transforms. On opposite signed collars the isolated $B_1$ branches extend analytically to DC; averaging the two germs at the same signed argument (not taking a real part) removes the optical factor and gives its true aggregate raw first and second rows. Likewise two central germs give the whole union's raw rows. Subtract the $B_1$ raw rows before dividing by each true known $m_i$ and centering. Both selected covariances are identified without observed separate band fields or latent color labels.

Compactness with fixed interval boundaries of zero $q$-measure then gives a uniform fixed-band actual iid consistency existence proof. A predetermined sufficiently slow sequence of shrinking interval pairs and increasing true-count thresholds gives consistency despite $\lambda_{\min}(G)=0$ at every $n$. This is a single actual registered pupil, not separate measured clear components; only the two aggregate covariances are required, not all conditional source profiles. This exact and qualitative count example is **dual PASS**, and directly falsifies general necessity of a direct-score Gram inverse.

## 3. Dated separate quantitative candidate (math PASS; physical readback pending)

Under the same fixed strict collar and pupil, the new audited-math continuation construction applies to measurable selected sets inside the two windows with known masses and fixed comparability $m_i/(m_1+m_2)\ge c_0>0$. Let $m=m_1+m_2$. The single true union indicator has actual raw coefficient covariance $\preceq(m/n)I$. Fixed real-pose linear scores reconstruct protected collar nodes, use a finite *fixed* interpolation chain to DC for the low group, average signed germs, and subtract its raw moments from the union. The resulting sufficient normalized raw-moment error bound is
$$
 C\frac m{m_i}\left(e^{-cJ}+
 \frac{\exp[J\log(J+1)+C'J]}{\sqrt{nm}}\right).
$$
Thus under comparability, $nm\to\infty$ suffices by a degree schedule chosen from $nm$. The genuine no-latent-band-incidence coupling (a proof device, not observed colors) with fixed positive selected covariance gap implies $n\min(m_1,m_2)\to\infty$ is necessary even for allowed causal policies. Comparable masses make the two count conditions equivalent. This extension has three mathematical PASS reports, but must remain marked **physical review pending** until its formal seal; no quantitative new headline or claim of matching RMSE rate. The ratio factor in the displayed upper does not settle arbitrary unequal masses, shrinking collars or interlaced bands.

## Evidence and placement

Confirmed v97 proofs in the manuscript directory, each with independent mathematical and physical-scope records:
- [SCIENCE_KNOWN_ANNULAR_TWO_BANDS_DIRECT_GRAM_AND_DIRECTIONAL_LOWER.md](../../../theory/annular-pupil/foundations/SCIENCE_KNOWN_ANNULAR_TWO_BANDS_DIRECT_GRAM_AND_DIRECTIONAL_LOWER.md)
- [SCIENCE_QUADRATURE_CORE_UNION_TAG_SINGULAR_GRAM_FULL_FIELD_RECOVERY.md](../../../theory/polarization/labels-and-masks/SCIENCE_QUADRATURE_CORE_UNION_TAG_SINGULAR_GRAM_FULL_FIELD_RECOVERY.md)
- Single-band comparison: [SCIENCE_KNOWN_ANNULAR_FINITE_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md](../../../theory/annular-pupil/foundations/SCIENCE_KNOWN_ANNULAR_FINITE_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md), [SCIENCE_KNOWN_ANNULAR_STANDARD_BOREL_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md](../../../theory/annular-pupil/foundations/SCIENCE_KNOWN_ANNULAR_STANDARD_BOREL_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md).

The quantitative comparable-mass proof is a subsequent review-stage donor, not asserted to be among these v97 staged files. Keep the union-mask result as a particularly informative supplement demonstrating that direct statistical label separation and calibrated optical full-field separation are distinct. It does not displace the core complete target-row classification and same-budget one-target design comparison. The results do not generalize to arbitrary two/many bands, arbitrary within-group masks, unknown calibration, other pupils or real devices; no practical dose or priority claim. Covariance remains the joint target; physical shear uses target-specific isotropy and a positive tensor reserve, not simultaneous selected isotropy. No new search, simulation or experiment.
