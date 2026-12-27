> Independent mathematical and physical static PASS; specified known calibrated hard annulus/target class, no actual run, unknown operator or general pupil result.

# Hard annulus: complete exact polynomial color-weighted moment rows for all scaled-clear support geometries

**Author analytical candidate, independent review required.** This is the hard-annular counterpart of the audited quadrature-core polynomial target classification. It uses the actual mixed-overlap operator, not a transfer of the two-clear quadrature proof. All optical identities are exact, with no numerical computation, finite-dose rate or instrument assertion.

## 1. Fixed model and claim

Fix known normalized uniformly illuminated real concentric annulus \(D_1-D_\rho\), \(0<\rho<1\) known and fixed, reciprocal outer cutoff \(s\in[L,U]\subset(0,\infty)\), known normalized positive continuous incident density \(q(s)\) on the entire closed band, unit efficiency and no chromatic shift. The actual normalized OTF is
\[
 H_\rho(r s)=\{H_c(rs)+\rho^2 H_c(rs/\rho)-2C(rs)\}/(1-\rho^2),
\]
where \(H_c\) is the actual normalized clear-disk transfer, zero above cutoff, and \(C(y)=A_{1,\rho}(2y)/\pi\) is the real unequal disk overlap, contained for \(y\le l=(1-\rho)/2\), partial for \(l<y<u=(1+\rho)/2\), zero for \(y\ge u\). There are no separately acquired clear or cross components. Observe the true ordinary square HIT/MISS law on a nonempty open registered 2D pose patch.

Each actual conditional sky source \(u_s\) is a unit compact probability, measurable independently in \(s\), with a common compact spatial support. For lower directions the broad prior admits a common strict positive density reserve and the sufficiently small finite smooth spatial derivative perturbations below, with adequate support and target tensor reserve. For contact this reserve extends through both admitted spectral endpoints; no endpoint atoms. No independently fixed spectral source shape or all-order flat endpoint constraint.

Given a real **polynomial target weight** \(a(s)\) (not a polynomial-in-color source prior), let
\[
 M_j(a)=\int_L^U q(s)a(s)\int x^{\otimes j}u_s(dx)ds,\quad j=1,2.
\]
Zeroth mass \(\int q a\) known. Then the exact identifiable polynomial weights for the full raw second tensor are
\[
 V_{\rm sep}^{\rm poly}=\operatorname{span}\{1,s,s^3\}
        \quad\text{if }\rho U<L,\qquad
 V_{\rm shared}^{\rm poly}=\operatorname{span}\{1,s\}
        \quad\text{if }\rho U\ge L .
\tag{1}
\]
The same polynomial row spaces hold for raw first vectors if per-color centroids may vary, including with a fixed zero unweighted incident aggregate center. If individual color centers are known, first rows are trivial known integrals for all weights; no first-vector necessity in that case. All second-row counterpairs have zero centroid at each color.

For any nonnegative polynomial selected weight with known positive mass, normalize the corresponding first and second moments once and center to get the selected covariance; outside (1) the centered spin pairs give genuinely different central covariances (not just unknown first moment terms). Under the separately admitted selected aggregate intrinsic isotropy model, strict size/support reserve permits determinant-one inverse pullback to obtain different true normalized shears. Not an individually radial source law.

## 2. Actual sufficiency, including the hidden rather than exposed clear collar

The exact square law determines the full optical Fourier field: equality on the 2D patch extends everywhere by compact-frequency analyticity of square-integrated means, and divide the known square Fourier factor off its zero lines, then use continuity. This is an identification step, not noisy continuation.

On each fixed real unit direction, use signed \(t\), entire source factor \(\Phi_s(t)=\int e^{-it v\cdot x}u_s(dx)\) and \(G_j(t)=\int qs^j\Phi_s(t)ds\). Uniform local bounds come from common compact support. The actual scaled central signed germs have the form
\[
 A_\pm(t)=\int q(s)[h(\pm ts)+\rho^2h(\pm ts/\rho)-2\rho^2]\Phi_s(t)ds ,
\]
because the physical cross overlap is saturated near zero. Here \(h\) is the holomorphic clear germ with \(h(-z)=2-h(z)\), coefficients \(c_1=-4/\pi,\ c_3=2/(3\pi),\ c_5=1/(10\pi)\) at powers \(1,3,5\). The two germs come from the positive and negative measured ray intervals in the same signed variable; their source factor is the same analytic \(\Phi_s(t)\), not conjugated.

Their half sum gives \((1-\rho^2)G_0\). The half difference divided by \(t\) gives
\[
 c_1(1+\rho)G_1+c_3(1+\rho^{-1})t^2G_3+O(t^4).
\]
The second term's quadratic coefficient is known by conditional unit mass \(G_3(0)=\int q s^3\); after subtracting it, read the first/second directional jets of \(G_1\). Thus \(1,s\) are always sufficient.

For the cubic in strict separation use the independently audited hard-annular hidden summed-clear recovery in optics_annular_broad_summed_clear_boundary_split_s3_recovery_20261223.md. Briefly, adding \(2\rho^2G_0\) to the positive central scaled germ recovers the holomorphic clear sum. Analytic continuation in each of the right upper/lower quarter-planes and arithmetic averaging of the two boundary lips gives the physical signed clear sum at every positive radius, since the sum of the clear primitive's two boundary values equals twice the physical truncated clear OTF. This is not taking its real part when the source factor is complex. Repeat on the negative signed ray. The hidden collar \((\rho/L,1/U)\) is nonempty in strict separation. There the recovered clear sum, not necessarily the original hard-annular field, equals the all-active outer clear component. Recover its positive and negative central germs by analytic identity uniqueness, then the inner ones by subtraction and division by \(\rho^2>0\). For the respective odd half differences,
\[
 (J_i-\rho^{-1}J_o)/t^3
 =c_3(\rho^{-3}-\rho^{-1})G_3+
 c_5(\rho^{-5}-\rho^{-1})t^2G_5+O(t^4).
\]
The first coefficient is nonzero; \(G_5(0)=\int qs^5\) is known. Removing its quadratic term identifies first/second jets of \(G_3\). Coordinate and diagonal directional jets give the full moment vectors/tensors with the usual Fourier signs. This is the actual hard-annulus sufficient cubic proof, not a hypothetical split of separately observed disk components.

## 3. Mixed-branch compact adjoint: necessity outside the three polynomial rows throughout all geometries

Use the independently audited local annihilator optics_annular_pupil_continuum_DC_rows_and_polynomial_annihilator_exact_alias_20261223.md. Set \(z=r^2\). In every smooth physical partial-overlap interval, each active derivative of the actual optical branches is a constant in \(s\) times one of
\[
 g_o=(1-zs^2)^{1/2},\quad g_i=(1-zs^2/\rho^2)^{1/2},\quad
 g_c=s^{-1}[(1-zs^2/l^2)(1-zs^2/u^2)]^{1/2}.
\]
A possible fixed phase of the last continued square root is harmless to the real operator. The mixed derivative follows from the actual unequal disk common-chord formula. Divide each column of the order-0-to-3 Wronskian of \((g_o,g_i,g_c,\psi)\) by its own \(g_o,g_i,g_c\) in the first three columns. The entries are rational logarithmic derivative recurrences; before common \(z\)-division the first two columns coincide at DC. After clearing their smooth rational denominators by polynomial factors nonzero at DC, the common factor \(z\) cancels. The resulting normalized Wronskian operator acting on \(D_s f\), times \(\prod_{e\in\{1,\rho,l,u\}}(zs^2-e^2)^5\), is a real fourth-order scalar differential operator \(L_z\) polynomial in \(z\) with smooth coefficients on \(s>0\). It annihilates each active derivative branch and all constant overlap pieces. In physical weak form, the residual before the final edge factor is distributionally supported at actual finite edges with local order at most four (bounded field with derivatives through four). The fifth-order zero at each edge kills these delta derivatives, retaining all factors even for coincident edges. Therefore it annihilates the **actual** annular transfer globally. This is the mixed hard-annular operator, not the simpler third-order quadrature-core one.

At \(z=0\), replace the inner column by inner minus outer before the removable \(z\)-division. The derivative columns limit to nonzero multiples of \(1,s^2,s^{-1}\); their Wronskian is \(6/s^2\ne0\). Solving the resulting regular third-order scalar Wronskian equation for the derivative and integrating once gives exactly
\[
 \ker L_0=V_4=\operatorname{span}\{1,s,s^3,\log(s/s_{\rm ref})\},\quad s_{\rm ref}>0 .
\tag{2}
\]
The polynomial multipliers are nonzero at positive \(s\) and DC. The logarithmic kernel row is genuine but outside the polynomial class: if a polynomial equals a combination of those four on an open positive interval, differentiating and multiplying by \(s\), then applying the polynomial identity at zero, forces the log coefficient to vanish. Hence \(V_4\cap\mathbb R[s]=\operatorname{span}\{1,s,s^3\}\).

For any polynomial \(a\) not in this intersection, choose a real compact smooth \(b\) in an interior offending interval on which \(L_0a\ne0\) with \(\int bL_0a\ne0\). The nonzero analytic \(L_0a\) has such an interval within any nonempty interior reserve. Put \(F(s,z)=L_z^*b=\sum_{m=0}^M z^m f_m(s)\) (finite degree). The physical weak identity and compact transposition give
\[
 \int_L^U H_\rho(rs)F(s,r^2)\,ds=0,\quad
 \int_L^U a(s)f_0(s)ds=\int b L_0a\ne0,\quad
 \int f_0=0 .
\tag{3}
\]
The last follows from \(L_0 1=0\).

Here and in §4 the actual positive compact lift is direct: choose smooth radial centered nonnegative unit bump \(\chi\) inside the reserve of a compact centered unit radial baseline \(p\). With \(T=\partial_1^2-\partial_2^2\), use
\[
 u_\pm(s,x)=p(x)\pm \epsilon\,q(s)^{-1}
               \sum_m f_m(s)(-\Delta_x)^mT\chi(x).
\tag{4}
\]
All coefficients and the finitely many spatial derivatives are bounded, and the actual \(q\) floor on the spectral support is positive; a sufficiently small fixed \(\epsilon>0\) guarantees strict nonnegativity on the signed support. Both conditionals are unit, compact and centered at each color by integration by parts. The actual optical Fourier difference factors as \(2\epsilon\widehat{T\chi}(k)\int H_\rho F\), identically zero. Thus all registered actual square HIT and true MISS probabilities match. The weighted raw second difference is \(4\epsilon(\int a f_0)\operatorname{diag}(1,-1)\ne0\), since higher Laplacians integrate to zero against quadratic tests. The selected covariance centers are zero exactly. For raw first vector instead take \(T=\partial_1\), keeping unit conditional masses and positivity, allowing color centroids to vary. The weighted first difference is \(-2\epsilon(\int a f_0)e_1\ne0\), while the unweighted incident aggregate center is unchanged by \(\int f_0=0\). This addresses the stated variable-centroid prior and not a per-color fixed-center prior.

## 4. Strict overlap and touching remove the cubic from the polynomial rows

If \(a=a_0+a_1s+a_3s^3\), \(a_3\ne0\), and \(\rho U>L\), use the independently audited mixed-branch vector cofactor in optics_annular_strict_circle_cutoff_overlap_general_cubic_target_vector_alias_20261223.md. It acts on two paired interior intervals \(I,I/\rho\) with the high Jacobian included. Its five actual vector rows are the three shared clear rows and the two individual true cross-overlap rows. Its real polynomial adjoint amplitudes \(f(s,w),g(s,w)\) against \(ds\) on \(I\) give a genuine physical \(F(s,w)\) on the original band by \(f(s,w)\) on \(I\) and \(\rho g(\rho s,w)\) on \(I/\rho\). They annihilate the full actual annular field for every \(r\), including all actual cutoff edges. At DC their cubic pairing is exactly
\[
 54(1-\rho^2)(\rho^{-3}+\rho^{-4})\int_I s^{11}b(s)ds>0
\]
for nonnegative nonzero compact smooth spectral \(b\), by that donor's six-row determinant (unnormalized target \(s^3\)). Its linear and constant DC pairings vanish. With its compact spectral support, (4) applies directly for any such polynomial \(a\). This result genuinely uses mixed rows, not a quadrature-core pair assumed valid under the hard-annular cross term.

At \(\rho U=L\) the paired interior interval cannot exist. Instead use the independent endpoint Green construction optics_annular_touching_reciprocal_supports_endpoint_flux_cubic_alias_20261223.md, where the same physical mixed scalar operator and the two endpoint Green rows give a finite-degree polynomial-in-\(z\) amplitude \(F\) smooth on the whole admitted closed band. It is actual weak-field null for every \(r\) because the remaining outer endpoint flux at \(U\) and inner endpoint flux at \(L\) have exactly equal activity flags and radical factors. The common denominator clearing is normalized at DC. Its exact DC values are
\[
 \int f_0=\int s f_0=0,\qquad
 \int s^3 f_0=\frac{54(\rho^{-2}-1)}{UL}(1+\rho^{-1})>0 .
\]
The source variance and positivity proof in (4) requires the closed-band \(q\) and baseline reserve here, not a compact-in-color aux or forced flat endpoint perturbation. No endpoint atoms occur. This gives actual covariance and qualified first-vector aliases for all remaining polynomials with \(a_3\ne0\) at touching.

Thus (1) holds for the fixed hard-annular model. The mixed optical branch adds a logarithmic row to the local necessary guard (2); this does not make any additional **polynomial** weights identifiable, and the strict-overlap/contact arguments are required to remove the cubic. No broad log recovery/nonrecovery follows merely from (2); a separate positive log result needs a qualified continuation of the actual cross field. No generic throughput, nonzero phase, all-order spectral-flat endpoint constraint, finite-photon claim or priority assertion.
