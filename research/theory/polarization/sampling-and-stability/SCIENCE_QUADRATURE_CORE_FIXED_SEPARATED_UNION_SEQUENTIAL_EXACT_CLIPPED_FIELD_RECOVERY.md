**Archive status 2026-12-24 06:00 SGT: independently reviewed mathematics and physical scope PASS.** Retained below is the original dated proof wording, including its historical candidate status. See the separate companion audits. No new experiment, hardware validation, or priority claim.

# Sequential exact recovery from a fixed phase-core union HIT field: optical field versus raw moments

**New bounded analytic result, pending independent review.** This addresses the specific known quadrature-core two-clear sum, fixed finite strict spectral separation windows, and exact raw field law; not a finite-count upper, moving collar, arbitrary interlaced groups, arbitrary pupil or physical implementation. It explains when a two-group argument can genuinely be iterated to three groups.

## 1. Actual law and orientation of each isolation collar

Fix one normalized calibrated pupil D_1+iβD_ρ, known β>0 and 0<ρ<1. Its actual normalized OTF is

K(r,s)=[H_c(rs)+c H_c(rs/ρ)]/(1+c),   c=β²ρ²,

where H_c is the physical clipped clear-disk overlap, r=|k| and s reciprocal outer cutoff in one fixed compact positive real interval [L,U]. Assume unit declared admitted gain, known zero chromatic displacement, fixed physical registered square. Let q be the known normalized positive color density, each source μ_s an arbitrary measurable spatial unit law on fixed compact support. For disjoint known selected groups B_j of known positive prewindow mass m_j, the single true union HIT mask 1_{∪B_j} produces the actual categorical T/O/M law; observed T(p)=Σ_j J_j(p), with J_j the unnormalized square-convolved capture field for B_j. No individual color or group added.

For fixed windows B_j⊂[l_j,u_j] ordered by increasing s (decreasing outer cutoff), a sufficient recursive guard is

                    ρ l_{j+1} > u_j                 (G)

for each adjacent pair j before the last. On I_j=(1/l_{j+1},ρ/u_j), every remaining later group's outer and inner branches is physically extinct, and both j-th branches are active uniformly on compact subintervals. The nearest later group's lower s bound is the relevant one; the preceding groups must already have been removed as full fields. The actual order in the earlier two-group example was ρ=1/2, B_1⊂[1,5/4], B_2⊂[3,13/4], giving I_1=(1/3,2/5).

## 2. Exact raw patch to physical Fourier function

Compact real optical bandwidth and finite measure source imply that each raw square field is real analytic, indeed entire of exponential type in spatial coordinates. Hence the exact union T on any nonempty open two-dimensional registered pose patch determines T everywhere by the real analytic identity theorem. Each field is integrable (spatial integral equals the square area times its prewindow mass). Its mathematical full-space Fourier transform is thereby determined. The known square factor W(k), continuous and nonzero near zero, has a union of zero lines with dense complement. Divide the exact transform by W on its complement; the resulting unnormalized pre-square Fourier transform extends through these zeros by continuity. Any known fixed pose-origin phase is removed once. This is a uniqueness argument on exact laws, not measured Fourier values, numerical analytic continuation or a finite noisy record.

For a fixed unit ray e write Φ_s(t)=∫exp(−it e·x)dμ_s(x), entire with |Φ_s(t)|≤exp(R|Im t|) for common support radius R. For group j, define its unnormalized same-source signed germs on |t|<ρ/u_j:

A_{j,±}(t)=∫_{B_j}q(s)[P(±st)+c P(±st/ρ)] Φ_s(t)ds/(1+c),

where the clear signed analytic primitive

P(z)=1−(2/π)[arcsin z+z sqrt(1−z²)],   P(z)+P(−z)=2

uses branches at z=0. On the positive isolation collar the remaining physical pre-square transform equals A_{j,+}(t), on the negative mirror it equals A_{j,−}(t), by (G). These determine the two analytic germs by identity. Integration against the positive compact spectral measure and the compact source bounds gives holomorphy by locally uniform domination; no regularity of μ_s in color is needed.

## 3. Crucial stronger recoverable object: the entire clipped optical group field

It is not enough for recursion to know a few raw moments of group j. The analytic *germs* in §2 carry more information.

The primitive P is single-valued holomorphic on the plane slit along the two real rays from ±1 to infinity, with the branch at 0 as specified above. For example sqrt(1−z²) is obtained with its positive central value and asin z by its analytic derivative there; the displayed primitive extends holomorphically to that domain. Therefore the positive signed germ extends by the same integral to the plane slit along the two rays from ±ρ/u_j to infinity, using simultaneously the two powers st, st/ρ. Equality of two candidate positive germs on the collar implies equality of these extensions, in particular on the upper and lower half planes, by identity. A real t>0 boundary value on either side exists: for fixed t the explicit P expression is bounded on the compact set of arguments s(t±iδ) and s(t±iδ)/ρ, s∈[l_j,u_j], 0<δ≤δ_0, including at the branch endpoints; upper/lower limits of the square root and arcsine exist there. The common compact source factor is uniformly bounded and has its ordinary entire limit. Thus dominated convergence gives the lip integrals.

The physical clear overlap is the arithmetic mean of the two limiting analytic branches on the positive real axis:

                H_c(x)=[P(x+i0)+P(x−i0)]/2  (x≥0).

For 0≤x≤1 both limits are the same ordinary real overlap. For x>1, use P(1)=0 and integrate sqrt(1−z²) along each lip from 1: its two limits on x>1 are opposite purely imaginary, hence the mean is zero, exactly the physical clipped transfer. This holds also at contact x=1. As the source factor is the same entire Φ_s in the two lip integrals, their arithmetic mean gives, with no source conjugacy assumed,

[A_{j,+}(t+i0)+A_{j,+}(t−i0)]/2
       = ∫_{B_j} q(s) K(t,s) Φ_s(t) ds   (t>0).               (1)

For t<0 apply the negative branch in the identical way, or use Hermitian symmetry of the actual real spatial group field; at zero continuity yields the known mass. The signed negative branch also has its own central analytic continuation, so no ambiguity arises from evaluating Φ_s at the same frequency argument. In particular (1) is the complete **physical clipped** unnormalized pre-square Fourier group function on every ray, including frequencies where exactly one clear branch has become extinct or colors are differently clipped. It is not the unclipped analytic germ evaluated as if it were the physical field.

Taking all real rays determines the entire physical group Fourier function, multiplying by the actual square factor yields its true raw Fourier field, and Fourier uniqueness determines J_j everywhere. This object is enough for exact sequential subtraction. It need not resolve the separate color-conditional profiles. In addition the arithmetic average (A_{j,+}+A_{j,−})/2 on the common central disk equals the unnormalized group aggregate preoptical source characteristic ∫_{B_j}q Φ_s. As this latter characteristic is entire by compact source, its central germ determines the full aggregate spatial law, hence selected first/raw second moments after known division by m_j. This observation does not by itself equate the optical field to convolution of the aggregate source with averaged optics when morphology depends on color.

## 4. Recursion and its precise limitation

Subtract J_j from the remaining *actual unnormalized raw union field* exactly. The result is the raw field of the later selected groups only, by incoherent spectral integration linearity. Apply the same known square/phase inversion and isolation collar (G) to the next ordered group. With a fixed finite chain satisfying all such guards, this determines every group's raw square field and normalized preoptical aggregate moments. For the last group use the central positive/negative fully-active germs and, if needed, the same full clipped-lip identity; no later collar is required. The result requires exact fields, known normalization and fixed optical operator, and does not count any extra incidence or group record.

For example with ρ=1/2 a larger fixed spectral window containing [1,5/4],[3,13/4],[7,15/2] admits the stated three-group recursion: ρ·3>5/4 and ρ·7>13/4. This is a symbolic exact model example, not a tested instrument. The original fixed [1,4], ρ=1/2 model cannot contain three nonempty ordered windows satisfying both strict guards: l_3>u_2/ρ≥l_2/ρ>u_1/ρ²≥L/ρ²=4. Thus do not silently extend its two-window theorem to a third window under the same bandwidth. Failure of (G) does not prove nonidentification by some other continuation or operator argument. In particular an outer-only collar with a clipped inner component does not supply the full two-clear germ defined here, so this proof must not be invoked from such a collar without separate justification.

## 5. Why a moments-only induction fails

Exact first and second moments of the isolated group determine neither its entire intrinsic aggregate source nor its clipped optical field. For a concrete admissible example take a fixed smooth centered compact unit baseline p_0 positive on an interior region, and a smooth compact nonnegative unit bump χ there. For a fixed sufficiently small ε, use p_0±ε∂_1^4χ on every color in that group, holding other colors fixed. Both are nonnegative normalized sources with identical first and second raw moments (all integrations against polynomials of degree≤2 kill the fourth derivative). Their actual pre-square optical field difference is 2ε (k_1)^4 χ_hat(k) ∫_{B_j}q(s)K(|k|,s) ds. This is not identically zero, since χ_hat and the averaged normalized optical transfer are nonzero near zero and k_1 can be nonzero; the actual square factor is also nonzero near zero. Hence the full raw square fields differ although the selected group covariances and means agree exactly. Even complete normalized aggregate source without its color-source correlation need not supply the optical field; the full signed germs and (1) are what specifically justify exact subtraction.

The reviewed fixed-collar quantitative two-group construction reconstructs only finite raw moments and does not estimate the entire optical field at controlled noise. It therefore cannot be iterated on the basis of the moment errors alone. A finite-noisy three-group theorem would need an explicit stable enough field reconstruction and subtraction error in the next guarded tubes, or new direct multi-group scores; the exact complex lip identity above alone does not provide that. No finite-count rate or arbitrary-group minimum is asserted.
