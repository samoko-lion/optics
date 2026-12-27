# Quantitative radial nullspace: a stronger two-band lower for a fixed wide separation

**Reviewed scope:** The independent audit confirms the quantitative construction with these scope repairs: centered **pre-aperture Taylor coefficients** (not ordinary moments of the blurred image) vanish; any point ancillary is an identical independent factor or identical conditional kernel in the complete likelihood, not only an equal marginal. Fixed sufficiently wide pair only; exact ratio 1/15 example; constants depend on fixed admitted class.

New analytic donor, subsequently independently reviewed. This is a genuinely independently shaped two-band construction, not the dilation-locked additive cancellation from the previous note. It gives a leading lower exponent strictly below 1/4 for some **fixed, exactly known and distinct** clear Airy cutoff pairs and admitted compact morphologies. It does not establish this lower for narrower separations, arbitrary conditional source supports, or the optimal rate.

## Class and explicit fixed separation

Fix two active cutoffs \(0<\kappa_-<\kappa_+\), both fixed positive incident weights, exact common-across-world band shifts \(d_\pm\), and a fixed bounded pose set X with one registered physical square Q. A point reference, if present, is an identical independent factor or identical conditional kernel in the complete likelihood. The conditional compact smooth baseline densities must have positive floors on small disks centered at \(u_\pm=x_0-d_\pm\) for some common optical center \(x_0\), together with strict support slack. Common physical phase and a common centered strict baseline suffice. This is the same broad independently varying morphology class restricted to a genuine admitted submodel; if the shifted positive regions cannot overlap the proof does not supply a pair.

Normalize radial frequency by \(t=|k|^2/\kappa_+^2\), put \(a=(\kappa_-/\kappa_+)^2\), and choose once
\[
 0<a<b<c<d<1,\qquad 0<\lambda<1,\qquad
 \lambda\log(c/b)>(3-2\lambda)\log R_0,\quad
 R_0=\frac{\sqrt d+\sqrt c}{\sqrt d-\sqrt c}.
 \tag{1}
\]
For instance the **exact fixed** choices
\[
 \lambda=1/2,\quad a=1/225,\quad b=1/200,\quad c=1/20,\quad d=4/5
\]
give \(R_0=5/3\), \(c/b=10>(5/3)^4\), and thus satisfy (1). This example has cutoff ratio \(\kappa_-/\kappa_+=1/15\); no claim is made that it describes visible-band colors of one actual survey.

## A quantitative radial moment nullspace

Let \(\chi_m\) be a radial smooth nonnegative unit bump of fixed small support, with \(\widehat\chi_m(k)\in[1/2,1]\) for \(|k|\le\kappa_+\); it can depend on m within that uniform support. In radial t notation put \(w_\pm(t)=t^2\widehat\chi_m(\kappa_+\sqrt t)H_{\kappa_\pm}(\kappa_+\sqrt t)\). The low weight is supported in [0,a], and has a fixed positive floor on \([a/4,a/2]\); the high weight has a fixed positive floor on [c,d] and is bounded above by one. These floors are uniform in m by the Fourier bump bound and distinct fixed cutoffs.

For large integer m set \(L=\lceil\lambda m\rceil\), \(m_2=m-L\), and \(D=m+m_2=2m-L\). Choose real polynomials p₁,p₂ of degrees ≤m and ≤m₂, respectively, in the nontrivial nullspace
\[
 \int_0^1 t^r\big[w_-(t)p_1(t)+w_+(t)t^L p_2(t)\big]dt=0,
 \qquad r=0,\ldots,D .
 \tag{2}
\]
There are \(D+2\) unknown coefficients for \(D+1\) real homogeneous constraints, so a nonzero real pair exists without any rank assertion. Normalize \(\max(\|p_1\|_{\infty,[0,1]},\|p_2\|_{\infty,[0,1]})=1\). The essential quantitative target bound is
\[
 |p_1(0)|\ge c_1 e^{-C_1 m}.
 \tag{3}
\]
It does not follow from dimension; it follows from the next argument.

### Sign test and absorption of the true high-band leakage

Write \(p_1^0=p_1-p_1(0)\). A real polynomial V can be chosen with leading coefficient ±1, all roots in [0,1], degree at most D, and \(Vp_1^0\ge0\) on [0,a], \(Vp_2\ge0\) on [b,1]. For nonzero \(p_1^0=t\widetilde p_1\), take its interior sign-changing roots in (0,a), at most m−1. Take also the sign-changing roots of p₂ inside (b,1), at most m₂. One bridge root in (a,b) if necessary sets the relative signs of the two intervals, and one overall sign makes both positive. Omit the associated sign requirement when a polynomial vanishes identically. This construction uses only disjointness of the two sign-test intervals, not disjoint physical optical support. It gives \(|V|\le1\) on [0,1] and \(|V(z)|\ge1\) on \(|z|=2\).

Testing (2) with V yields
\[
 0=I_-+I_++p_1(0)\int V w_-+
           \int_0^b V(t)p_2(t)t^Lw_+(t)\,dt,
 \quad I_-=\int_0^a |Vp_1^0|w_- ,\quad I_+=\int_b^1|Vp_2|t^Lw_+ .
\]
The leakage is **not** set to zero. For any polynomial P of degree q, Legendre expansion on [c,d] gives
\[
 \sup_{[0,b]}|P|
 \le C_{c,d}(q+1)^2 R_0^q\int_c^d |P(t)|\,dt .
\]
Indeed its affine Legendre coefficients cost at most \((2j+1)/(d-c)\) times the L¹ norm. The real extrapolation coordinate on [0,b] has absolute value ≤\((c+d)/(d-c)\), giving the estimate \(|L_j|\le R_0^j\) for the Legendre polynomial, by the ordinary real integral representation (or its generating series) outside [−1,1] and its unit bound inside. Here \(\deg(Vp_2)\le m+2m_2\le(3-2\lambda)m\). Since \(I_+\ge c_w c^L\int_c^d |V p_2|\) for fixed \(c_w>0\), the absolute leakage is at most
\[
 C(m+1)^2(b/c)^L R_0^{(3-2\lambda)m} I_+\le I_+/2
\]
for all sufficiently large m by strict (1). This is an exact comparison covering the overlapping physical weight on [0,b]. Hence \(|p_1(0)|\ge I_-+I_+/2\), using \(|\int Vw_-|\le1\).

To quantify the latter energies, on any fixed positive-length interval \(J\subset[0,1]\) there is a constant K_J with \(\sup_{|z|=2}|U(z)|\le K_J^{q+1}\int_J|U|\) for all polynomials U of degree q. One proof again expands in Legendre polynomials on J: their coefficients are bounded as above, and the binomial formula \(L_j(v)=2^{-j}\sum_k {j\choose k}^2(v-1)^{j-k}(v+1)^k\) bounds the complex values by a fixed exponential in j on that fixed circle. Thus for any auxiliary polynomial U in this calculation,
\[
 \int_J|VU| \ge K_J^{-\deg(VU)-1}\sup_{|z|=2}|V(z)U(z)|
      \ge K_J^{-\deg(VU)-1}\|U\|_{\infty,[0,1]} ,
\]
by the monic-root bound on V and maximum modulus for U. Apply this with \(J=[a/4,a/2]\) and \(U=p_1^0\) for \(I_-\), and \(J=[c,d]\), \(U=p_2\) for \(I_+\); the latter costs also \(c^L\). Both give \(\ge e^{-O(m)}\) times the respective sup norms, with fixed model constants. If \(|p_1(0)|<1/2\), the normalization forces at least one of these two sup norms to be ≥1/2. This proves (3). No lower determinant estimate or floating rank proposal is assumed.

## Compact positive source realization and true aperture remainder

Use signed conditional perturbation components in Fourier form
\[
 \begin{split}
 \widehat f_-(k)&=e^{-ik\cdot u_-}(k_2^2-k_1^2)p_1(t)\widehat\chi_m(k),\\
 \widehat f_+(k)&=e^{-ik\cdot u_+}(k_2^2-k_1^2)t^L p_2(t)\widehat\chi_m(k),
 \qquad t=|k|^2/\kappa_+^2 .
 \end{split}
\]
Both are derivatives of one compact radial bump translated to the corresponding baseline disk. The highest differential order is \(M=2m+2\). Each signed function has zero mass, center, mixed moment and trace; translation preserves these vanishing moments. The low spin is \(4p_1(0)\), while the high spin is zero since \(L\ge1\). Change the conditional densities by \(s_M f_j/w_j\), holding the weights fixed, so the true aggregate spin gap is \(4s_M|p_1(0)|\).

For realization cost choose \(\chi_m\) by convolving one fixed small smooth radial bump with M tiny centered uniform disks of radii order 1/M, keeping the support within a radius whose product with \(\kappa_+\) is ≤π/3. The first coordinate derivative of a disk probability of radius h is its signed normal boundary measure of TV \(4/(\pi h)\). Assign each derivative of the spectral polynomial to its own disk convolution factor, with fixed additional derivatives on the smooth bump. Polynomial coefficient norm in ordinary monomials is ≤\(C^m\) by Legendre expansion on [0,1] and the normalization there; \(t^L\) just shifts powers, and the fixed radial scaling costs an additional exponential at most. Thus \(\|f_\pm\|_{C^s}\le D_s(CM)^M\) for each fixed s. Choosing \(s_M=\exp[-M\log M-C_2 M]\) with a fixed sufficiently large \(C_2\) preserves positivity, exact masses/centers/trace and strict support/covariance guards as m→∞.

Known phase shifts place both perturbations at the common optical center x₀. Before applying the square aperture, the perturbation intensity has radial-spin spectrum \(s_Me^{-ik\cdot x_0}(k_2^2-k_1^2)\widehat\chi_m(k)[H_{\kappa_-}p_1(t)+H_{\kappa_+}t^L p_2(t)]\). Around x₀ its odd pre-aperture Taylor coefficients vanish by parity, and the constant vanishes by spin. For an even total degree \(2q\ge2\), polar integration gives an angular coefficient times the radial moment at \(r=q-1\) in (2), because \(r_{\rm rad}^{\,2q+3}\,dr_{\rm rad}\) is a constant times \(t^{q+1}dt\). Thus all Taylor terms through \(2D+3\) vanish exactly. On bounded X+Q the real exponential remainder at degree \(2D+4\) is valid; the normalized spectrum before multiplying by \(s_M\) has Fourier L¹ bounded by a fixed constant because \(|p_j|\le1\) on the full physical t interval, \(t^L\le1\) and the disk radius is fixed. The physical square capture is the actual integral of the blurred perturbation over \(x+Q\), so its raw hit difference satisfies
\[
 \|Y_1-Y_0\|_{\infty,X}\le
 C s_M K^{2D+4}/(2D+4)!
 \le \exp[-(3-\lambda)M\log M]
\]
for all sufficiently large M after choosing \(C_2\) sufficiently large. Here \(2D+4=(2-\lambda)M+O(1)\), and K is fixed by the enlarged real pose set. This estimate does not pretend the square OTF is radial or that the physical high band has disjoint support from the low band.

## Conditional adaptive lower, not a universal exponent

As in the single-band lower, the fixed bounded pose set and Airy square give strictly positive baseline hit/MISS floors and preserve them under the perturbation. The causal conditional KL bound for n paid incident science trials is therefore at most \(C n \exp[-2(3-\lambda)M\log M]\), uniformly over common randomized policies on X, with any identical independent reference factor or identical conditional reference kernel adding zero. Choose even M minimally with \(2(3-\lambda)M\log M\) at least \(\log n\) plus a fixed constant for TV<1/4. The even-degree rounding costs O(log M) in M log M. Combining (3) with harmonic-overlap two-point risk gives, for all large n in the admitted fixed model (1),
\[
 R_n(\text{weighted spin})\ge
 c_2 n^{-1/[2(3-\lambda)]}\exp[-C_3\log n/\log\log n] .
\]
The exact example with \(\lambda=1/2\) is \(n^{-1/5}\) up to the stated subpower loss, strictly stronger than the embedded near-quarter lower. It transfers to aligned actual g when the admitted aggregate intrinsic isotropic covariance has a strict baseline floor and interior aligned shear, by the same positive tensor determinant normalization and fixed-trace spin relation. No separate exact intrinsic size or full-radial restriction is imposed.

This is not a universal known-separated two-band exponent, a practical wavelength separation, or an optimal rate. The sufficient wide-separation test and common optical-center positive-support restriction are explicit. Fixed narrower gaps, disjoint permitted shifted supports, a vanishing weight, general band count improvements, and passive full-plane data are not covered by this construction. Purely analytic note; no data, executions, optics, numerical runs, external searches, or repository actions.
