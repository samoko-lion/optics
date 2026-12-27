**New recovery-stage document, independently statically audited; not an original historical byte stream.** Known rational q=C A/B, special distinct nonpositive pole locations with multiplicity≤2: exact Airy residues force divisor B in signed conditional contrast. Constant numerator b=degB shifts full shape 23+b/24+b and optical-weighted shear24+b/25+b; fixed incident target polynomial residual m≤3 retains, m≥4 first shear alias24+b, under specified guards. No general poles or noise stability.

# Reciprocal-polynomial optical weights: extra exact branch residues shift the degree thresholds

Analytic donor pending independent audit. Same clear Airy cutoff \(1/s\), \(s\in[l,u]\subset(0,\infty)\), fixed known \(d(s)=(s^2,s^4)\), known nonconstant affine physical hit tag, true registered square and two HIT categories plus pooled true MISS. Conditionals are individually normalized positive compact spatial profiles polynomial in \(s\), with fixed compact coefficient supports. Compare exact mean laws on a nonempty open 2D translation patch. No noise regularity, rate, generic continuity or physical implementation claim.

## 1. Exact reduction for a finite class of known rational weights

Let the effective optical \(q(s)=C A(s)/B(s)\) be strictly positive on the admitted interval, with \(A,B\) real coprime polynomials. Suppose all roots of \(B\) are distinct nonpositive real locations \(\alpha_i\le0\), each of multiplicity \(m_i\in\{1,2\}\). The phrase distinct refers to locations; \(B(s)=\prod_i(s-\alpha_i)^{m_i}\) may include a double root at zero. Let \(\widehat F(s,k)\) be the paired signed preoptical conditional contrast. Then any exact optical null has
\[
B\mid\widehat F\quad\text{as an \(s\)-polynomial with entire spatial Fourier coefficients},
\]
and the effective contrast \(\widehat G=A(\widehat F/B)\) is exactly a uniform-\(s\) null with degree \(\le D-\deg B+\deg A\). Conversely, multiplication by \(B\) translates any compact polynomial numerator submodel admitted by \(A\) to this known rational-weight null equation (when such contrasts can be added at small amplitude to a common admissible baseline). There is no approximate pole test here.

**Proof.** Equality of the raw square means extends by the common compact OTF bandwidth, and square division off zero lines then continuity supplies the ordinary and \(s\)-weighted measured null rows. Fix a real direction \(e\) with \(e_2>0\), write \(f(s,t)=\widehat F(s,te)\), and let \(\phi_e=e_1s^2+e_2s^4\). In the real positive annulus \(1/u<t<1/l\), for \(a=0,1\) the actual Airy cutoff yields
\[
0=\int_l^{1/t}s^aH(ts)e^{-it\phi_e(s)}A(s)f(s,t)/B(s)\,ds ,
\]
with \(H(z)=1-(2/\pi)(\arcsin z+z\sqrt{1-z^2})\). Absorb \(C\). This positive-anchor integral continues down the positive real line to any small \(t>0\): all poles in \(s\) are nonpositive, outside the integration interval. Set \(z=ts\), take one fixed \(z_0\in(0,1)\), and split at \(z_0\) for \(t\) sufficiently small. For the central path \(tl\to z_0\), in a fixed disk within \(|z|<1\), subtract all principal parts at \(z=\alpha_i t\). After subtraction the central integrand is jointly holomorphic for \(t\ne0\) in a small punctured disk and regular in \(z\) on that central domain: the moving poles are distinct for \(t\ne0\), and their Laurent coefficients depend holomorphically on \(t\ne0\). The regular-part primitive and fixed segment \(z_0\to1\) are single valued for all sufficiently small \(t\ne0\); the physical Airy edge is integrable on that fixed segment. Double-pole primitive terms are rational and also single valued. The simple-pole term is its residue \(R_{i,a}(t)\) times
\(\log(z_0-\alpha_i t)-\log(t(l-\alpha_i))\). Each latter logarithm winds once at \(t=0\); none of the former does. Continuing the zero annulus identity once around the puncture forces
\[
\sum_i R_{i,a}(t)=0,\qquad a=0,1.
\tag{1}
\]
The residue is invariant under the change \(z=ts\); it is just the residue at \(s=\alpha_i\) in the displayed original annulus integrand. This assertion includes the pole at \(\alpha_i=0\). No nonphysical spectrum is observed; all continuations start at the measured annulus identity.

For a nonzero root \(\alpha_i<0\) take a loop around \(t_i=1/\alpha_i\). The other residues have holomorphic continuations through a neighborhood of \(t_i\), because their only possible finite Airy branch points are the distinct pairs \(\{\pm1/\alpha_j\}\), and the spatial coefficient germs are entire. Choose a continuation from zero so the branch \(H(\alpha_i t)\) arrives along its central side near \(+1\); avoiding the other finitely many branchpoints by small detours does not change this \(i\)-th branch. At \(+1\), \(H\) is a pure analytic multiple of \((1-z)^{3/2}\) with nonzero multiplier, and \(H'\) a pure analytic multiple of \((1-z)^{1/2}\). Hence every term in the \(i\)-th residue changes sign about \(t_i\) (both measured rows), while all other terms in (1) return unchanged. Therefore \(R_{i,a}=0\) individually as germs and back near zero. If there is a root at zero, once the other terms vanish, (1) directly makes its two residues zero without a finite branchpoint.

More explicitly let \(B_i=B/(s-\alpha_i)^{m_i}\) and \(C_i(s,t)=e^{-it\phi_e(s)}A(s)f(s,t)/B_i(s)\), holomorphic in \(s\) near \(\alpha_i\) and entire in \(t\) there. For \(m_i=1\), \(R_{i,0}=H(\alpha_i t)C_i(\alpha_i,t)=0\) implies \(C_i(\alpha_i,t)\equiv0\). For \(m_i=2\),
\[
R_{i,0}=H(\alpha_i t)C_i'(\alpha_i,t)+tH'(\alpha_i t)C_i(\alpha_i,t),\qquad
R_{i,1}=\alpha_i R_{i,0}+H(\alpha_i t)C_i(\alpha_i,t).
\]
Here the prime in \(C_i'\) means derivative in \(s\). Thus both \(C_i\) and \(C_i'\) vanish at \(\alpha_i\). The coprime numerator and \(B_i(\alpha_i)\ne0\) force \(f\) to vanish there to the required order. Directional entire identity now gives each of these coefficient evaluation identities throughout spatial frequency. Dividing the \(s\)-polynomial by the fixed \(B\) uses only fixed linear combinations of the original compact coefficient measures. Conversely the underlying ordinary and affine-tag equations become precisely those with effective weight \(A\) after this division.

## 2. Exact consequences for constant numerator

Write \(b=\deg B\), \(A\equiv1\). The accepted sharp unweighted full-source thresholds are injection through 23 and alias at 24, with true **same-weight** shear injection through 24 and first true alias at 25. Thus for reciprocal-polynomial \(q\):
\[
\begin{array}{ll}
\text{full source:} & \text{identify through }23+b,\quad\text{first alias at }24+b,\\
\text{shear of the \(q\)-weighted aggregate:} & \text{identify through }24+b,\quad\text{first alias at }25+b .
\end{array}
\]
The upper claims use divisor reduction and the accepted sharp unweighted theorems. The lower examples multiply the explicit degree-24 and degree-25 unweighted contrasts by \(B\) and use the same compact bump. This does not change individual normalization, and the effect on the true \(q\)-weighted aggregate is unchanged because \(qB=C\). A sufficiently small common amplitude preserves positivity and an interior support/size reserve. The usual constant-in-\(s\) SPD pullback enforces scalar intrinsic aggregate covariance under distinct actual true shears when the covariance changes. A point arm has the same law, since all transfer settings are shared across worlds.

Examples: \(q=C/(1+\varepsilon s)\), \(\varepsilon>0\), gives one extra degree relative to uniform \(s\) despite arbitrarily small known \(C^k\) perturbations for every fixed \(k\). Likewise \(q=C/[s^2(1+\varepsilon s)]\) gives one extra degree relative to exact uniform cutoff \(q=C_0/s^2\). Any fixed number of sufficiently small distinct positive \(\varepsilon_i\) gives any fixed finite shift; the constants or noise stability are not uniform, and no numerical risk conclusion follows. The windings, not a perturbation of the old row determinant, change the exact information.

## 3. A fixed incident target can have a different threshold

Let a baseline spectral factor be \(\eta_0(s)=1\) or \(\eta_0(s)=s^{-2}\) (known uniform reciprocal or uniform cutoff incident probability up to normalization), and write \(q(s)=C\eta_0(s)/P(s)\), where \(P\) is a product with negative roots as above and \(m=\deg P\); \(B=P\) or \(B=s^2P\) respectively. Interpret \(q/\eta_0\) after known scaling as a true efficiency in \((0,1]\), not a changed target. When the aggregate defining shear keeps its independent fixed incident weight \(\eta_0\), the signed target integrals after divisor reduction are \(\int P(s)\widehat G(s,k)\,ds\), up to a constant.

At effective degree 24 every unweighted alias is \(a(k)P_*(s,k)\) near zero with \(a\) holomorphic, and \(P_*\)'s first nonzero Fourier jet is a nonzero constant times \(k_2^2B_8^{(4)}(s)\). Consequently the target quadratic alias jet vanishes for \(m\le3\), by four integrations by parts, but the explicit template has nonzero target jet for \(m\ge4\), since
\[
\int_l^u P(s)B_8^{(4)}(s)\,ds=\int_l^u P^{(4)}(s)B_8(s)\,ds>0.
\]
All coefficients of \(P\) can be chosen positive because its roots are negative and it is monic, and \(s>0\). The template is individually normalized and aggregate centered; its nonzero rank-one covariance gives a true incident shear alias. Thus for \(m\ge4\) the fixed incident target already fails at \(24+b\), after injection through \(23+b\).

For \(m\le3\), the known degree-25 unweighted shear alias has \(P_{25}=\mathcal T_k b_{25}\) where \(b_{25}=c\,ik_2B_8+O(|k|^3)\), \(c\ne0\), and \(M_0=2\partial_s^4\). Using the same endpoint zeros,
\[
\int_l^u P\mathcal T_k b_{25}\,ds=\int_l^u b_{25} e^{-i\phi}M_w[P e^{i\phi}]\,ds .
\]
Since \(P^{(4)}=0\), the multiplier on the right starts at order one, with leading \(2i k_1(Ps^2)^{(4)}+2i k_2(Ps^4)^{(4)}\); \(M_w-M_0=O(|k|^2)\). This has zero aggregate first jet after multiplication by \(b_{25}\), and the aggregate \(k_2^2\) coefficient is nonzero because \(\int B_8(Ps^4)^{(4)}>0\). The \(k_1^2\) coefficient is zero, so the perturbed covariance is not a scalar change. This supplies a true incident shear alias at \(25+b\); hence for \(m\le3\) the fixed incident and matching-weight shear thresholds coincide. Normalized negative-root polynomials arbitrarily close to one still change the exact threshold without claiming any uniform quantitative separation.

## Scope guard

These statements classify only the described rational effective weights and targets. Repeated poles of order greater than two, positive/paired/nonreal poles requiring other continuation paths, arbitrary positive analytic or smooth throughputs, and noisy recovery are not inferred. The independent affine polynomial weight donor is a different numerator effect. No computation or external data was used.
