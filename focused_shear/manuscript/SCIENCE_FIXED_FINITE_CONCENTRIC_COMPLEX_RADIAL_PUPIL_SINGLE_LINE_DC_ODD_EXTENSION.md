# Physical/operator extension: fixed concentric finite-zone complex pupil meets the single-line common-point inverse proof guards

**Exact fixed ideal pupil admission; proposed direct inheritance of the audited single-line theorem, not arbitrary radial apodization or device realization.** Consider a known finite concentric piecewise-constant complex amplitude in a fixed dimensionless circular pupil coordinate, represented as a disk sum

    A(ξ)=sum_{j=1}^J c_j 1_{|ξ|≤r_j},
    0<r_1<...<r_J=1, c_j complex, c_J≠0,

after combining equal radii/removing zero terms and scaling by the known outer active radius. This represents an arbitrary finite piecewise-constant concentric radial amplitude (coefficients are differences of successive zone amplitudes, not probabilities). Assume literal wavelength-independent *normalized* pupil shape under the known calibrated dilation, fixed known relative complex phases, same pupil in both worlds. It is an ideal stipulated spectrum-to-cutoff operator, not a claim ordinary wavelength-independent material optical path automatically gives constant relative complex phase. Scalar energy normalization is not a claim of equal entrance-aperture throughput.

## 1. Actual normalized autocorrelation

Let Z=pi^-1 int |A|² dξ>0. For real normalized radial frequency y≥0, actual normalized incoherent OTF is

    H_A(y)= [sum_j |c_j|² r_j² P_clip(y/r_j)
             +2 sum_{j<l} Re(c_j conjugate(c_l)) C_{j,l}(y)]/Z,

where C_{j,l}(y)=pi^-1 area(D_{r_j} ∩ (D_{r_l}+2y e)) is the true unequal-disk overlap for any unit direction e. Explanation: normalized pupil autocorrelation expands into all ordered disk pairs. Their real overlap is symmetric in (j,l) by translating/reflection of concentric disks, so opposite complex coefficient terms combine to 2 Re(c_j conjugate(c_l)); same-radius self overlap is r_j² P_clip(y/r_j) with true cutoff y=r_j. All terms use actual clipped overlap. At y=0, C_{j,l}(0)=min(r_j,r_l)² and self terms r_j² give exactly numerator Z by direct expansion of physical pupil energy. Hence H_A(0)=1 regardless of possible negative cross coefficients.

The true OTF is real, radial, continuous, zero at and above y=1 (all pupil intersections have zero area there); also bounded by 1 in modulus by autocorrelation Cauchy–Schwarz. It need not be pointwise nonnegative on noncentral radii with arbitrary complex zone phases; that is not assumed. Its corresponding real incoherent spatial intensity is proportional to squared modulus of the actual radial amplitude Fourier transform, nonnegative radial and normalized to unit integral. Compact Fourier support and continuous bounded transfer give entire spatial PSF extension as in the known clear/annular proofs; actual square capture is positive since a normalized nonzero analytic nonnegative PSF cannot vanish across an open square. Under the calibrated known dilation its OTF is H_A(s|k|), physical support |k|≤1/s, fixed real square aperture. Each overlap term continuous bounded variation on y≥0: clear and unequal disk overlap individually nonincreasing with displacement, constant/partial/clipped as appropriate. Finite coefficient sum preserves uniform finite variation, including possible sign-changing H_A. This is enough for the earlier Stieltjes argument.

## 2. Genuine central active/saturated odd germ

Let δ be any strict positive number less than min_j r_j and, when J≥2, all (r_l−r_j)/2 for j<l. Distinct finite radii ensure δ>0. Then for real 0≤y<δ every same-radius clear overlap active, and every unequal-radius overlap fully contained/saturated at min(r_j,r_l)². Thus H_A has the known native signed analytic central germ

    H_A^nat(y)=1+sum_{n≥0} a_n (Z^-1 sum_j |c_j|² r_j^(1−2n)) y^(2n+1),

where the literal normalized active clear primitive is P(y)=1+sum_{n≥0}a_n y^(2n+1), P'(y)=−4 sqrt(1−y²)/pi, all odd a_n nonzero. The expression follows by expanding each self term and keeping all cross constants; the constant term is exactly1 by true energy normalization. Every self coefficient contribution is a_n times a nonnegative weight with a strictly positive sum (at least c_J nonzero, all r_j>0), so **every odd coefficient is nonzero**. Negative/complex cross coefficients cannot cancel them because their native contributions here are constants. Signed analytic central parity H_A^nat(y)+H_A^nat(−y)=2, not physical negative-frequency even clipping. Uniform positive compact reciprocal cutoff s∈[L,S] gives genuine common central real |t|<δ/S, with same known pupil for all colors.

For any arbitrary true unknown spectral probability ν, real radial aggregate B_ν(r)=int H_A(sr)dν(s) is continuous, supported in r≤1/L, B_ν(0)=1, B_ν(1/L)=0, finite BV by uniform finite variation of H_A(s·). In squared radial coordinate b_ν(v)=B_ν(sqrt(v)), monotone coordinate change preserves BV; near v=0, b_ν(v)=1+sqrt(v) times a real analytic function by the just-proved common native germ and uniform compact s. No spectral density, atom floor or q known.

## 3. Which accepted single-point proof steps carry

The author one-line proof optics_clear_Airy_known_annulus_one_common_spatial_point_single_axial_native_square_line_scan_identifies_transverse_offset_magnitude_and_arbitrary_true_spectrum_20261224.md uses actual true PSF nonnegative radial normalized, real side-aligned square, known compact cutoff, and the following spectral aggregate guards, all verified above: continuity, bounded variation, b(0)=1, b(M)=0, central 1+sqrt(v) analytic remainder, and nonzero odd coefficients for spectral recovery. Its proof did **not** require the actual radial OTF positive away DC. Therefore under this fixed multizone operator with unit admitted gain/zero shift, same true unknown single common spatial point across colors, known positive compact reciprocal cutoff, the exact one-line comparison proof is unchanged:

- Actual positive L1 axial line trace and square symmetry identify the along-line point coordinate. True line Fourier restriction keeps transverse square A(q)cos(dq), not a stripe projection.
- Weighted Abel convolution comparison, entire resolvent and integer/half-integer DC separation use the above b guards. Stieltjes variation signed measure −db has total1 even if B nonmonotone. The Gaussian-interval Laplace obstruction for two different |d| depends on the fixed square and offsets, not on pupil details. Hence |d| uniquely identified.
- Fixed-offset Abel recovery of radial aggregate followed by its actual nonzero odd spectral coefficients identifies arbitrary spectral probability (positive compact s, odd powers dense). Reflection across the line only remains if both point positions admissible. One line with known one-sided support excludes it.
- The two-perpendicular and parallel coupled-convolution comparison proofs likewise require no noncentral OTF positivity and retain their actual scope. However the **specific exact edge-ratio shortcut** in the parallel theorem used F_nu>0 up to actual outer support; for sign-changing complex pupil OTF this is **not** supplied by autocorrelation and must not be transferred without a separate proof.

This is fixed known finite-zone radial pupil proof-input extension, not an arbitrary unknown pupil, wavelength-varying zone phase/shape, generic apodization (unequal continuum radii can lose the strict common saturation gap), varying survival, chromatic shift, or device. Known unit-normalized admitted probability law required; an entrance-plane gain change is separate. Actual ordinary square HIT/MISS, full exact continuum of a true registered axial line segment, one common point shared over colors in both compared worlds. No finite scalar samples, statistical rate, stability, practical dose, physical phase realization or numerical optical execution. Independent mathematical check of inheritance requested.
