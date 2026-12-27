# Degree-four free double-root mode: explicit forced delay and final boundary of the combo-tag nonlocal method

**Archival status:** independent mathematical PASS for the stated proof-template boundary. Pure directions excluded; coupled mode remains open. Not a theorem of arbitrary source ambiguity or recovery.

**Final bounded analytical attempt, not a degree-four solution or no-alias theorem.** Same fixed known hard annulus rho=1/4,[1,5], continuous calibrated combo HIT mask, polynomial-in-r² common-spin multiplier ansatz. We compute the exact leading forcing of the additional DC double-root mode, and exclude the special pure free-direction ansatz. This explains why the preceding degree-three negative-shift moment argument cannot be iterated on all degree-four coefficients. No additional higher-degree escalation, numerical test, general mask classification or optical execution.

## 1. Same actual Mellin conditions and true free-coordinate basis

Take the normalized actual hard-annular pupil ρ=1/4, l=3/8,u=5/8, reciprocal cutoff s∈[1,5], normalized uniform q=1/4, declared unit gain, zero chromatic displacement and the actual registered square pose patch. Fix λ>0 and h(s)=(s³+λ log s)/(2(125+λ log5)) (or the same known legal affine rescaling). One true incidence returns T/O/M with identical color-dependent kernels, not extra source shots. The unknown conditionals are broad independent compact probabilities with the common strict positive baseline/bump reserve, as in the preceding model. We seek actual two-source cubic/log covariance ambiguity for the fixed combo tag, not assume it exists.

The finite spin-multiplier template now uses degree J=4:

F(s,r²)=Σ_{j=0}⁴ r^{2j} f_j(s),   P_j(p)=∫_1^5 s^(−p−2j) f_j(s)ds,

where actual bounded real spectral coefficient functions have compact admitted support and finite spatial derivative spin lift q^-1 Σ f_j(−Δ)^j Tχ. Each P_j is entire; the actual coefficient support means that values sampled at p_0+3n are real finite signed moments on t=s^−3∈[1/125,1]. A true physical joint null for ordinary+combo-tag fields must obey the already derived true A,C Mellin equations

Σ_{j=0}⁴ K*(p+2j)P_j(p)=0,
Σ_{j=0}⁴ K*(p+2j)[P_j(p−3)−λ P_j′(p)]=0,     K=A,C, Re p>0.

A is the true combined clear sum H_c(y)+ρ²H_c(y/ρ), C the actual cross overlap; separately recovered hidden component means follow from the accepted actual full-law proof, not independent measured channels. The weight shift p−3 and −λ derivative come from actual s³ and log s multiplication in the compact spectral integral. A nonzero target gap would require P_0(−3)=λ P_0′(0)≠0 with P_0(0)=0. We do not assume both separately weighted terms zero: that would preclude the desired gap from the outset.

Normalize each real Mellin row by K*(p)>0 at large positive p to form M(p), a 2×5 matrix with indices j=0,...,4. From the actual clear Mellin ratio recurrence and differentiated cross Laplace endpoint expansions used in our degree-two/three proofs, with x=u²=25/64, γ_H=−9/4, γ_C=−99/32, the row expansion with fixed-order differentiated error is

M(p)=M_0 + M_1/p + M_2/p² + O(p^−3),

where the two rows at each index j are

M_0: 1, x^j;
M_1: −5j, −5j x^j;
M_2: (35/2)j²−2jγ_H, x^j[(35/2)j²−2jγ_C].

These hold for j=4 equally (fixed shift 2j, same true endpoint estimates), and D_p^m of the normalized expansion error is O(p^(−3−m)) for the fixed derivative orders used. Explicitly the true clear row is the finite product of rational beta-step ratios times the exponentially small inner scaling correction; true cross moments come from ∫e^(−pw) C(ue^(−w))dw with near-extinction w^(3/2) analytic front and gamma-integral tail control. No approximation of the physical inactive branches occurs.

For sufficiently large real p the first two columns of M remain invertible (limiting determinant x−1≠0). Use them to solve P_0,P_1, keeping P_2,P_3,P_4 as true free transform coordinates. At p=∞ the null subspace consists of polynomials R(v)=Σ_{j=0}^4 P_j v^j with R(1)=R(x)=0. Define the two limiting slope coordinates

u_1=R′(1),    u_2=x R′(x),

and the highest coefficient w=P_4. These three coordinates are independent on ker M_0: if both slopes vanish, double-root factorization forces R=w W with

W(v)=(v−1)^2(v−x)^2.

If w=0 as well, the degree bound makes R zero. Thus there is a unique fixed linear invertible change of the last-three coefficient coordinates to (u_1,u_2,w) of their limiting-null polynomial. Keep this change **constant in p**. Then the actual finite-p null vector can be written

P(p)=Q_∥(p) u(p)+Q_w(p) w(p),

where Q_∥ is 5×2 and Q_w 5×1, their bottom three rows are fixed by that constant coordinate choice and their top two rows solve the exact ordinary M P=0 system. At infinity Q_∥'s columns correspond to polynomials with leading degree-four coefficient zero and unit respective slopes; Q_w(∞) is the coefficient vector of W, with both slopes zero and largest coefficient one. Both u components and w for a physical solution are **constant linear combinations of actual P_2,P_3,P_4**, hence entire compact real spectral transforms; w is exactly P_4. There is no p-dependent normalization of their actual physical moment coefficients hidden in this choice.

## 2. Extra double-root mode has a computable cross/clear next-order forcing

Let Q_W denote the constant coefficient vector of W. At the two distinct limiting nodes 1,x, W and W′ vanish. Row M_1 Q_W=0 because M_1 probes −5 times the scaled derivative v D_v W at each node. Thus Q_w(p) has no p^−1 term: expansion against M forces any first correction to have zero last-three coordinates and be killed by M_0, so it is zero by the first-column invertible 2×2 block. Write

Q_w(p)=Q_W+Q_{w2}/p²+O(p^−3),

with derivative-controlled expansions as above (the exact first-two-coordinate solve is analytic in the large-p row expansions). At the next order M_0 Q_{w2}=−M_2 Q_W, its last three coordinates still zero. The actual row M_2 probe on W contains (35/2)(v D_v)²W and a γ term times v D_v W; the latter vanishes. At v=1 or x, (v D_v)²W=v²W″ since W′=0, and W″=2(1−x)² at both roots. Consequently

G := M_2 Q_W = 35(1−x)² (1,x²)^T ≠0,
M_0 Q_{w2}=−G.

This is an actual nonzero second-order forcing vector for the double-root mode, not simply an extra dimension of an abstract direction.

Set actual matrices for the coupled shift system

B_∥(p)=M′(p)Q_∥(p),  B_w(p)=M′(p)Q_w(p),
A_∥(p)=M(p)Q_∥(p−3),  A_w(p)=M(p)Q_w(p−3).

The same ordinary-row derivative cancellation M Q′=−M′Q as before holds for both bases. Since the ordinary limiting slope coords of Q_∥ are the unit vectors, the first real asymptotics are

B_∥(p)=5 I_2/p²+O(p^−3),
A_∥(p)=3 B_∥(p)+O(p^−3).

Indeed M′=−M_1/p²−2M_2/p³+..., and −M_1 probes the two slopes multiplied by five. The shift expansion Q_∥(p−3)=Q_∥(p)−3Q_∥′(p)+O(p^−3) yields the latter relation. This gives an invertible B_∥ for sufficiently large real p.

The free mode instead has

B_w(p)=−2G/p³+O(p^−4),
A_w(p)=−6G/p³+O(p^−4).

The first follows from M_1 Q_W=0, Q_w correction starting at p^−2 and M′ leading terms. For the second use Q_w(p−3)−Q_w(p)=6Q_{w2}/p³+O(p^−4) by its differentiated expansion and M(p)Q_w(p)=0, so the leading row product is 6M_0 Q_{w2}/p³. Both columns are genuinely nonzero for large p, with relative scale three at leading order. Every coefficient here uses the actual true A,C shifted Mellin ratios; no synthetic matrices or evaluated optical data.

## 3. Exact delay system and the remaining inhomogeneous channel

By inserting the null-basis representation into the combo equation and using M Q=0 so the derivatives of u,w themselves disappear, the exact condition is

A_∥(p)u(p−3)+A_w(p)w(p−3)
 + λ B_∥(p)u(p)+ λ B_w(p)w(p)=0.                              (1)

This holds on the sufficiently large real range, with the usual ordinary equations elsewhere. Write r=3/λ>0 and c_*=(2/5)G=14(1−x)²(1,x²)^T. Invert the actual 2×2 B_∥. Equation (1) becomes an inhomogeneous two-coordinate recurrence:

u(p)=−r[I_2+O(p^−1)]u(p−3)
     +[c_*/p+O(p^−2)]w(p)
     +[r c_*/p+O(p^−2)]w(p−3).                             (2)

The displayed vector coefficients are from the nonzero leading B_w,A_w above: −B_∥^−1 B_w=+ (2/5)G/p+..., −λ^−1 B_∥^−1 A_w=+ (6/(5λ))G/p+.... This precisely locates the additional free highest coefficient's forcing on the two opposite-slope channels. The signs here are important: the degree-three result was a homogeneous recurrence with multiplier −r. At degree four, the forcing appears at order 1/p and has the **same sign combination** w(p)+r w(p−3), not a forced negative recurrence for w or for the entire physical moment vector.

There is one further rigorous subcase exclusion. If the sought solution uses the *pure double-root null direction*, i.e. fixes u identically zero and permits only the exact Q_w(p) times scalar w(p), choose the first component of (1). Its B_w coefficient is nonzero for all sufficiently large p (G first coordinate positive). It implies the scalar recurrence

w(p)=−λ^−1 [A_w(p)]_1/[B_w(p)]_1 · w(p−3)
     =−r[1+O(p^−1)] w(p−3).

Here w=P_4 is itself a true compact real spectral moment transform, not an arbitrary meromorphic multiplier. The positive-variable moment-support argument in the preceding degree-three proof applies directly in its scalar version: sample p=p_0+3n for p_0 sufficiently large with nonzero w, obtain nonzero r^n norm with polynomial bounds; the moments come from t=s^(−3)∈[1/125,1]. Real Stieltjes support forces measure support ≤r, normalized weighted measure variation at most polynomial in n, whereas negative-shift products for j=O(log n) make the bounded polynomial (1−t/r)^k have integral of size 2^k. Contradiction as in that proof. Thus a pure exact Q_w direction is not a nontrivial physical compact-transform solution either. Similarly w identically zero leaves the already excluded degree-three homogeneous system.

Neither exclusion rules out simultaneous nonzero u,w. The leading inhomogeneous equation makes the difference concrete. At purely asymptotic level the natural correction u(p)≈(c_*/p)w(p) gives

u(p)+r u(p−3) ≈ (c_*/p)[w(p)+r w(p−3)],

precisely canceling the leading forcing in (2) up to the next order (since 1/(p−3)=1/p+O(p^−2)). No forced alternating moment behavior for w follows from that leading balance. Moreover 1/p is not intrinsically incompatible with compact spectral transforms: for a nonzero compact log-coordinate density g of zero total mass, w(p)=∫e^(−p t)g(t)dt has w(0)=0 and w(p)/p is the transform of the ordinary compact antiderivative ∫_{−∞}^t g, with the same closed support hull. Thus this leading correction has the correct *kind* of moment-transform compatibility in principle. This is only an example of why the homogeneous negative-shift contradiction cannot be generalized: it is NOT a solution of the exact system (1), not a chosen nonzero cubic target coefficient, and not evidence that an actual degree-four alias exists.

An exact scalar-times-vector choice u(p)=k(p)w(p) would need simultaneously

[A_∥(p) k(p−3)+A_w(p)]w(p−3)
+ λ[B_∥(p) k(p)+B_w(p)]w(p)=0

as a genuine difference equation and compact-transform representation. Simply imposing both bracket columns zero separately would kill the desired cubic/log contrast by eliminating the shifted and differentiated optical fields independently. We do not claim an analytic solution of that exact system, even if the leading expansion is formally compatible, nor that an asymptotic Laurent series is automatically of finite spectral support. The exact target condition P_0(−3)=λ P_0′(0)≠0 and all five entire compact spectral coefficient transforms on the actual band remain essential and unresolved. The preceding forced-mode computation isolates that unknown rather than continuing a dimension-only or formal-series escalation. It does not decide degree four, any higher degree, general conditional profiles, or arbitrary one-label masks. No additional degree extensions are proposed in this note.

## 4. Author-facing exact-design summary (separate from unsolved nonlocal method)

The following are useful clean statements for the known hard-annulus project, to be admitted only with their own accepted proof/audit scope. They compare exact **information models**, not practical dose, splitter feasibility or measured data.

**Ordinary complete actual fields.** In the fixed broad compact independent-color model with known ρ,q and zero phase, the complete integrable raw target-row classifier is
span{1,s} plus s³ iff Q=U/L<1/ρ, plus log iff Q<u/l. Both equalities are on the nonidentified side by their actual positive ordinary aliases (log equality requires exactly the unrestricted broad profile prior, not a stronger flat-endpoint restriction). True selected covariance uses nonnegative normalized weights, with raw rows combined and one centering. Selected-shear interpretation is target-specific.

**A single bounded selected target and unrestricted freely designed same-kernel legal label.** A matching normalized probability tag directly supplies that target's raw field and signed-average DC moments. Where the ordinary target row is identifiable, zero labels suffice. Where its actual ordinary alias is established, one is minimal. For the positive normalized affine-log target the exact minimum is 0 for Q<u/l and 1 for Q≥u/l; for pure cubic target it is 0 for Q<1/ρ and 1 for Q≥1/ρ. These are logical spectral HIT-category minima at exact law, not independent exposures, ordinary count-rate comparisons or hardware.

**Both independent cubic/log covariance targets, finite central signed jets.** The accepted finite-jet single-mask classifier and four-row algebra exclude one freely redesigned legal mask; two exclusive bounded tags proportionate to cubic and shifted log are sufficient. This remains separate from complete fields where nonzero-frequency optical analytic collars add information. Fixed interval masks instead have only piecewise-affine finite-jet covariance rows at every finite jet order, regardless of the finite number of intervals.

**Both independent targets, complete fields with fixed interval partition.** The per-band L1 row spaces give the exact direct-sum piecewise target classifier under the common independent-color product reserve, actual known normalized group masses and true pooled MISS. For both targets every group must satisfy both strict ratios, so with R=min(1/ρ,u/l), K HIT slots in this particular interval family succeed iff Q<R^K. The interval-family minimum K−1=floor(log Q/log R) is exact with strict boundary guard but not a universal arbitrary-mask minimum. A fixed rational example is ρ=1/2,[1,7/2], threshold S=15/8: one extra threshold label succeeds for complete fields, whereas finite signed jets need two freely designed labels. The group raw vectors/tensors are combined with true prewindow masses before centering.

**Complete field, broader legal masks.** One continuous interior log mask plus ordinary law already solves the explicit log-dominated binary gap example ρ=1/4,[1,3] because cubic is ordinarily identified and log is a direct tag row. For both ordinarily missing (e.g. ρ=1/4,[1,5]), unrestricted one-mask complete-field classification remains open. The actual fixed affine-log mask joint cubic alias (separate vector-cofactor result, subject its audits) excludes that particular choice, not all choices. For the fixed cubic-plus-log combo mask, endpoint-union cross-gap recovery and the limited local-vector and nonlocal degree-≤3 obstructions concern specific alias templates; neither broad recovery nor broad ambiguity has been proved. The remaining free double-root mode of the actual degree-four Mellin system is an open candidate mechanism, not a positive result to headline. The disconnected finite-piece binary clear-contact obstruction and log-dominated gap likewise stay within their separately proved scope. A useful paper can present the accepted exact target and design distinctions without claiming the complete arbitrary-mask minimax/identifiability problem solved.

No numerical simulation, detector-read, frame, instrument, actual filter realization, practical dose or public astronomical validation follows. Text-only.

Dependency/audit scope: degree-three nonlocal negative shift/positive-real moment obstruction donor optics_hard_annulus_fixed_cubic_log_combo_Mellin_degree_three_negative_shift_moment_support_obstruction_20261223.md and earlier degree-two actual endpoint asymptotics. The degree-four forced-mode algebra and pure-direction subcase above require their own static review before inclusion; the author-facing summary merely points to separately accepted/design-scope results and keeps the unresolved branch explicit.
