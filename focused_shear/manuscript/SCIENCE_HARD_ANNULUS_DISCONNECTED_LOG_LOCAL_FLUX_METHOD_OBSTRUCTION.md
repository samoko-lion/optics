# Disconnected log cross-edge contact: exact endpoint-flux method obstruction, and scope of the accepted Mellin support

**Archival status:** independent mathematical and physical-scope PASS for this stated model and restricted claim. No numerical execution, hardware inference, or unreviewed extension.

**New bounded analytic candidate for independent review.** This is a rigorous limitation of a specified polynomial local-adjoint endpoint method with separately nulled physical cross component, not a no-alias theorem for disconnected binary masks. The literal accepted log-touching Mellin syzygy has a full connected spectral support hull; we explain why it cannot simply be transplanted into narrow separated same-label intervals. The log-dominated intermediate binary design question remains unresolved. No simulation, numerical work or hardware.

## 1. Same actual model and guarded construction class

Fix known normalized hard annulus D_1−D_ρ, 0<ρ<1, l=(1−ρ)/2,u=(1+ρ)/2. Reciprocal cutoff s∈[L,U], known positive continuous normalized q, unit declared gain, zero displacement, actual same registered square, independently varying unit compact frequency-independent spatial source conditionals in broad positive density reserve. A given deterministic binary HIT mask assigns colors to two groups, potentially finite unions of disjoint intervals, with true pooled MISS. A genuine physical spin difference in one group preserves the complete categorical law if the physical group optical difference is zero there. Both clear components and the cross component are fixed parts of one actual transfer, not separate measurements.

Use the accepted polynomial local fourth-order scalar differential annihilator L_z, z=r², from optics_annular_pupil_continuum_DC_rows_and_polynomial_annihilator_exact_alias_20261223.md. By its explicit derivative-branch Wronskian and edge multipliers it annihilates not only the total hard-annular transfer but each of the three actual physical scalar overlap branches separately on s>0 in the weak sense (off edges it kills each active derivative shape or the inactive constant, and the stated edge multipliers remove distributional residues). Its DC kernel contains 1,s,s³,log(s/s_ref) and is regular on positive s.

Consider the particular attempted analog of the clear-touching endpoint construction: choose finitely many nondegenerate intervals inside one group and on each actual interval I set F(s,z)=L_z^* v_I(s,z). Take v_I smooth in s up to endpoints, polynomial in z, or rational in z with single common denominator cleared and regular at z=0, so the induced boundary row functions below have rational z coefficients regular at 0. F is the resulting ordinary piecewise spectral function, zero elsewhere; it is NOT a global derivative across spectral seams or a sum of endpoint atoms. This is exactly the local-adjoint endpoint-flux method template, including the accepted disconnected clear-contact adaptation. Assume all the usual boundedness and true positive compact spin lift conditions if it is used for source pairs. We will show a log pairing obstruction within this template whenever the actual cross component alone is also nulled. Both clear components could additionally be required separately zero as in the accepted Mellin alias; that stronger requirement is not needed for the obstruction. This does not assume that every physically realizable optical alias admits such a local-adjoint piecewise representation.

Green's identity applied separately on each interval, using the weak individual cross annihilation in its interior, gives for real nonexceptional z>0

∫ C(s sqrt(z)) F(s,z)ds = − Σ_α σ_α B_{α,z}[C(s sqrt(z))],

where distinct positive spectral endpoints s_α index boundary rows, σ_α is the ordinary orientation sign and B_{α,z} is the Green concomitant evaluated there. If two interval endpoints coincide, combine their signed rows first at that endpoint, so we can always use one row per distinct s. We may absorb each nonzero orientation sign into the row. Explicitly (absorbed signs in the rest of the proof)

B_{α,z}(f)= Σ_{k=0}^3 P_{α k}(z) (D_s^k f)(s_α),

with real rational coefficients regular at z=0. Unlike the clear-contact construction we allow a zeroth-order boundary coefficient P_{α 0}; the proof below forces it to vanish rather than assuming it. Finitely many exceptional denominator roots or actual edge frequencies can be excluded when deriving identities. The proposed alias is required to null the **individual actual cross component** for all real r. It therefore forces the displayed endpoint sum to vanish for all nonexceptional real z>0.

## 2. Why matched cross edges cannot behave like the matched clear endpoints

At a fixed spectral endpoint a, the true cross branch is saturated C=ρ² below r a=l, strictly partial on l/a<r<u/a and zero above r a=u. Its positive-radius partial derivative is

D_s C(r s)=−4/(π s) sqrt[(u²-r²s²)(r²s²-l²)].

Trying to match the lower cross edge at a with the upper cross edge at b=a u/l gives common r=l/a=u/b. But the active intervals (l/a,u/a) and (l/b,u/b) lie on **opposite** sides of that common r, with disjoint interiors. A derivative-only local row that annihilates the two clear derivative shapes can leave only this cross radical (times a rational coefficient) when partial, and zero otherwise. Two such matched-edge cross outputs cannot agree on all physical r unless each vanishes in its own open partial interval. This is already a decisive obstruction to literally copying the two matched clear-root fluxes to cross edges: clear contact matched activity intervals; cross contact does not. The following stronger statement includes arbitrary finite endpoint sets, zeroth-order flux coefficients, overlapping cross partial intervals and all their possible cancellations within the local-adjoint method.

## 3. Endpoint sum monodromy lemma for separately nulled cross component

For each fixed positive s_i let C_i(z)=C(s_i sqrt(z)) denote the analytic germ of the actual partial branch at a real z in (z_{i,l},z_{i,u}), with z_{i,l}=l²/s_i², z_{i,u}=u²/s_i². The physical analytic derivative along this variable is

D_z C_i(z)=−2/(π z) sqrt[(u²-s_i²z)(s_i²z-l²)].

Both edges are positive simple roots, with l,u>0 distinct. The factor 1/z is analytic near either edge. Integrating the local half-power derivative shows near the lower edge

C_i(z)=ρ²+(z-z_{i,l})^{3/2} a_i(z),

a_i holomorphic, and near upper edge

C_i(z)=(z_{i,u}-z)^{3/2} b_i(z),

b_i holomorphic. The constants are the actual saturated and extinct overlap values. There is no other nonconstant analytic Taylor part: the derivative is exactly a half-power times a holomorphic factor at the edge. Consequently local analytic continuation around the upper simple branchpoint changes C_i to −C_i, while around the lower simple branchpoint it changes C_i to 2ρ²−C_i (in the branch continued from its adjacent real partial interval). These are formal analytic uniqueness/monodromy moves proving an identity; no optical measurement at complex radius is asserted.

For each endpoint all positive s derivatives D_s^k C(s sqrt(z))|_{s_i}, k=1,2,3, on the true partial interval are a rational coefficient in z times the single radical

W_i(z)=sqrt[(u²-s_i² z)(s_i² z-l²)].

Indeed the first s derivative is −4 W_i/(π s_i), and differentiating in s gives rational logarithmic-derivative ratios. Thus on any nonexceptional real open z cell excluding all endpoint partial edges, the endpoint sum condition takes the form

0 = Σ_{i in active} [P_{i0}(z) C_i(z)+R_i(z) W_i(z)] + Q_const(z),          (1)

where R_i is rational, and Q_const is a rational sum of inactive saturated-value contributions ρ² P_{i0} (inactive derivatives are zero; extinct value zero). All orientation signs are already in these rational coefficients. This is an equality of analytic germs on that real cell. The actual piecewise transfer selects the active set; within the chosen cell the inactive terms are precisely constant optical values, and their analytic germs continue as those constants.

**Key branchpoint distinction.** Two distinct endpoints active on the same open z cell cannot share any cross branchpoint. Equal lower-lower or upper-upper roots would mean equal s. If the lower root of one equals the upper root of another, their partial activity intervals touch but have disjoint interiors, so they cannot both be active on this cell. Thus for every active i both branchpoints are distinct from the cross branchpoints of every other active endpoint. Rational coefficients may have poles at any points but are single-valued; these poles do not create sign-flip monodromy.

From the cell analytically continue (1) around the upper branchpoint z_{i,u} of one active endpoint, by a path going close to that edge and returning after a small positive loop that excludes all other distinct active branchpoints, zero, and poles (the root itself can be a pole but is not traversed). For its own C_i use the branch reached along its physical partial interval, deviating around other finite singularities as necessary; those detours do not alter its own branch. Other active terms are locally holomorphic/meromorphic around this edge in their continued branches; they return unchanged after the loop and reversed connecting path, as do rational/inactive terms. The selected term P_{i0} C_i+R_i W_i changes to its negative, because C_i vanishes at the upper edge and the radical flips sign. Identity (1) persists under analytic continuation, so subtraction gives

P_{i0}(z) C_i(z)+R_i(z) W_i(z)=0                                  (2)

as a germ on the original active cell. No independence assumption on arbitrary spectral source profiles is needed for this endpoint argument; it is a scalar finite endpoint identity.

Now continue just this isolated identity around its lower branchpoint z_{i,l}. There C_i transforms to 2ρ²−C_i and W_i changes sign; the transformed zero is 2ρ² P_{i0} minus the original zero. Since ρ>0, we conclude P_{i0}=0 as a germ, hence identically as a rational function. With W_i nonzero on the partial interval, (2) then forces R_i=0 identically as a rational function. Each positive finite endpoint has a nonempty partial interval; choose a real cell within it avoiding the finitely many other branchpoints and poles. The argument applies to that endpoint. Therefore every boundary row in the separate cross-null identity has zeroth coefficient zero and annihilates the analytic cross derivative shape identically.

This extends the simple disjoint activity observation of §2 to arbitrary overlapping groups of finite endpoint partial intervals. It also justifies why an inactive constant cross term cannot be used to repair a two-edge contact flux: upper monodromy first isolates the active term and lower monodromy forces its constant coefficient to vanish. At no step is an inactive physical branch substituted by its analytic continuation as an actual measurement.

## 4. Consequent DC log obstruction within the piecewise local-adjoint template

The analytic derivative shape used in the accepted annihilator is

g_c(s,z)=s^{-1} sqrt[(1-zs²/l²)(1-zs²/u²)].

Its derivative ratios are rational in (s,z), and g_c(s,0)=1/s with nonzero value. On the actual partial region D_s C(rs) is a fixed nonzero constant phase/scale times g_c, since the chord radical differs by a nonzero constant factor i l u s from its product of normalized factors. More explicitly D_s C=−4 W(s,z)/(π s), W(s,z)=± i l u s g_c(s,z) on the chosen analytic branch. Consequently for the derivative-only boundary row just established, vanishing of its radical coefficient R_i means the rational identity

Σ_{k=1}^3 P_{ik}(z) D_s^{k-1}g_c(s_i,z)/g_c(s_i,z) = 0 .

All coefficients are regular at z=0 by the construction contract, and g_c(s_i,0)≠0. Evaluate at zero and multiply by g_c(s_i,0). Since D_s log(s/s_ref)=1/s and D_s^{k-1} g_c(s,0)=D_s^k log(s/s_ref), this yields B_{i,0}(log)=0 at every endpoint (P_{i0}=0 as well).

Finally L_0 log=0 on every positive interval. By ordinary DC Green's identity and the just-proved boundary evaluations,

∫ log(s/s_ref) F(s,0) ds = −Σ_i B_{i,0}(log) =0.

Thus no source spin perturbation created by the described finite piecewise local-adjoint endpoint-flux template while **separately nulling the true physical cross field** can have a nonzero log target pairing. Nulling the two clear fields separately in addition cannot repair this method's failure. This is a proof-template obstruction, not an impossibility theorem for physical log ambiguity, since the already accepted connected log alias is produced by a different nonlocal Mellin-polynomial syzygy. Nor does it exclude endpoint constructions with boundary coefficients outside the regular rational-in-z template, spectral multipliers not in this piecewise L_z^* representation, or aliases in which only the total annular field (not the separate cross field) is nulled. It is stronger than merely observing that two matched cross activity intervals fail to overlap, while keeping the restriction explicit.

## 5. Why the accepted touching Mellin syzygy does not automatically embed in disconnected narrow groups

Use the accepted log equality donor optics_hard_annulus_log_cross_touching_positive_exact_alias_polynomial_syzygy_bounded_spectral_density_candidate_20261223.md and dual audits. It nulls the two clear and cross components separately by nonlocal compact-log-coordinate polynomial identities. The physical transform coefficients are finite derivatives of densities of the following specific kind on the one **entire** closed cross hull J=[−log u,−log l]:

eta(w) Q(e^{-2w})^5 P(e^{-2w}),
eta(w)=(4/π) sqrt(Q(e^{-2w})),
Q(v)=(u²-v)(v-l²),

with P a real polynomial, extended by zero outside J and vanishing sufficiently at both endpoints for up to five ordinary derivatives to be bounded functions (no spectral atoms). The original donor's powers and antisymmetric coefficients are essential. Each resulting coefficient function is a real finite linear combination of such derivatives, hence real analytic on the **connected open** J. At least the coefficient corresponding to f_0 has nonzero log pairing, so it is not identically zero there. A nonzero real analytic function on an interval cannot vanish on an open subinterval, and its zeros have measure zero there. Thus the literal nonzero f_0 coefficient of that touching witness has full closed support J, nonzero a.e. in its interior. A common translation in log s and the known ordinary factor s^{-1} in the f_0 conversion do not alter this support fact.

Its spectral hull has the exact width b_l=log(u/l). The touching pair can be embedded directly into any group containing the full translated interval modulo q-null sets (and the known normalization can be converted exactly); it cannot be embedded, unchanged, in a finite union of separated intervals none of which contains that width. Simply multiplying its coefficients by the binary group mask truncates the physical Mellin integrals: the accepted identities use the full transforms D_j(p)=∫_l^u y^{p+2j}[−C'(y)]dy and their matched polynomial syzygies. After truncation, these are different transforms, and the known cancellation does not carry over. Nor does the support result alone prove no nontrivial linear combinations, altered Mellin syzygies, source derivative systems or total-transfer-only aliases supported in disconnected sets. We have not derived such a construction. This is a precise support obstacle to reusing the accepted equality witness, not a claim that all physical log aliases require connected spectral support.

## 6. Remaining log-dominated design gap

For the earlier joint cubic/log finite-step binary design problem define R_c=1/ρ and R_l=u/l. The log-dominated intermediate range is R_l<R_c and R_l²≤Q=U/L<R_c². Our prior new disconnected **clear** endpoint flux result can obstruct certain masks there, and any actual group interval of ratio ≥R_l triggers the accepted connected log alias. The present endpoint-method obstruction and full-hull Mellin support observation do not complete the log converse for arbitrary finite-step binary masks with disconnected narrow components.

Keep the explicit unresolved example ρ=1/4, L=1,U=3, intervals with endpoints 1,4/3,5/3,2,5/2,3 alternating between the two labels. Here R_l=5/3, R_c=4, Q=3>R_l² with Q<R_c, no clear shifted pair can overlap or touch, every separate group component has width ratio <R_l, and each same-label support has open gaps. The ordinary full-band cubic target is known by strict clear separation; the refined strict ordinary log alias exists but its literal contiguous support need not fit either group. No accepted local/group-interval alias, disconnected clear endpoint test or the literal connected log syzygy decides whether the complete marked fields of this fixed alternating design identify the log row. That remains unresolved; the failed support template is not evidence of recovery.

No arbitrary measurable-mask conclusion, no other source regularity class, no full-field row classification of disconnected spectral subsets, no finite incidence upper/lower, practical filter realization or optics run. The monodromy lemma is an exact analytic method limitation, pending independent review, in the fixed calibrated model.
