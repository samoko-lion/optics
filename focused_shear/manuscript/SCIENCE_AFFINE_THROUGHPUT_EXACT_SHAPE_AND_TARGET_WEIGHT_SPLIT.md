**New recovery-stage document, independently statically audited; not an original historical byte stream.** Fixed known positive affine effective q on uniform incident s. Full shape and uniform-incident true shear last23/first alias24 (external root); actual arbitrarily small known affine η change shifts incident target threshold. Same pre-window q-weighted aggregate under explicit off-band determinant guard retains shear24/first25; separate target isotropy. No generic spectrum stability, unknown drift or noisy rate.

# Affine polynomial throughput: exact thresholds depend on which aggregate defines shear

Analytic donor pending independent audit. Same true registered square, clear Airy cutoff \(1/s\) on \([l,u]\subset(0,\infty)\), known \(d(s)=(s^2,s^4)\), one nonconstant affine physical tag, arbitrary normalized nonnegative compact spatial conditionals polynomial in \(s\), and actual HIT/MISS probabilities on an open 2D pose patch. No finite-dose or statistical stability claim.

Let \(q(s)\propto s-\alpha\) or \(\alpha-s\) be the known, positive effective optical weight, \(\alpha\notin[l,u]\) real. Constants are immaterial in null equations. This covers a known affine incident spectrum with constant efficiency, or fixed uniform incident spectrum and a known affine relative efficiency. The latter must be rescaled by a common known factor to be a probability in \((0,1]\); unregistered/rejected detections remain in the true pooled MISS. Distinguish:
- **Full conditional source**, for either interpretation: identified for degree at most **23**, first possible exact alias at **24**.
- **Shear of the aggregate weighted by the same optical \(q\)**: identified through **24** when \(\frac12 r(\alpha)+Z(0)/3\ne0\), with a true shear alias at **25**. Here \(r(\alpha)=(sB_8)^{(4)}(\alpha)/B_8^{(4)}(\alpha)\) and \(Z(0)=6(l+u)\). The condition holds for \(\alpha<-4(l+u)\) (thus \(q\propto1+\varepsilon s\), \(0<\varepsilon<1/[4(l+u)]\)) or for all \(\alpha>u\).
- **Shear of the uniform-incident aggregate before the efficiency \(q\)**: identified through **23**, first exact shear alias at **24** for **all** real \(\alpha\notin[l,u]\), even for arbitrarily small throughput deviations. This is an exact change relative to the constant-efficiency threshold 24/25, not a finite-data instability alone. In both shear claims the respective preoptical aggregate has positive scalar intrinsic covariance before a single common determinant-one SPD true shear.

## 1. Set-up and uniform-spectrum dependencies

Given an exact paired signed contrast \(F(s,k)\), write \(G(s,k)=q(s)F(s,k)\). After division off the known square sinc zero lines and continuation from the open patch, the ordinary and \(s\)-weighted Fourier differences vanish under weights \(1,s\) for \(G\). Indeed the two true hit categories yield those rows by a fixed invertible affine-tag conversion, and complement equality is automatic. A polynomial factor in \(s\) does not alter compact spatial coefficient support. Call \(G\) an unweighted (uniform-\(s\)) null, remembering its additional divisibility by \(s-\alpha\). The exact unweighted lower-anchor arguments imply for every real ray \(e_2>0\): a nonzero such null of degree \(\le24\) must have a nonzero coefficient of \(s^4\); a nonzero such null of degree \(\le25\) must have a nonzero coefficient of \(s^4\) or \(s^5\). The second follows from the same two independently checked inequalities: the decay leading class has at least five nonzero powers \(j\ge4\) in one residue class mod four; its largest index \(J_\mathrm{dec}\) is at most \(D-4\) by the two double growth roots. At \(D=25\), this forces first active index 4 or 5. No new analytic rows are assumed.

At unweighted degree 24 the already established exact projective identity \(G(s,k)=a(k)P_*(s,k)\) holds near zero, where \(a\) is holomorphic and \(P_*\) is the canonical boundary null with leading \(k_2^2\) term a nonzero constant times \(B_8^{(4)}(s)\), \(B_8(s)=[(s-l)(u-s)]^4\). All roots of \(B_8^{(4)}\) lie strictly in \((l,u)\): Rolle gives four distinct interior roots after successively differentiating and reducing the endpoint multiplicities, and the fourth derivative has degree four. The divisibility constraint \(G(\alpha,k)=0\) therefore gives \(a=0\), since \(P_*(\alpha,k)\) is not identically zero. An actual degree-\(\le23\) affine-model contrast has \(\deg G\le24\); hence it is zero. More generally any fixed positive real polynomial optical weight of degree \(m\ge1\) gives exact full-source injection if \(D+m\le24\): use any complex root of the weight, necessarily outside the four real root positions. This is a sufficient interval, not a sharp threshold for larger \(m\).

## 2. Two explicit degree-25 unweighted generators

Write \(w=k_1^2+k_2^2,\ g=2+3ws^2,\ \phi=k\cdot d(s)\), and \(M_w=w(4-9ws^2)\partial_s^2-10ws(1-ws^2)\partial_s^3+g(1-ws^2)^2\partial_s^4\). Use the established Airy/s-Airy distributional annihilator and conjugated transpose \(\mathcal T_k b=e^{i\phi}M_w^t(e^{-i\phi}b)\). For \(b=B_8N/g^2\), the apparent-root condition from the existing multiplier proof is \(N'\equiv (wZ+(J/w)s)N\bmod g\), where
\[
D_0=(2+3wl^2)(2+3wu^2),\quad Z=12\sum_{\xi=l,u}\frac{\xi}{2+3w\xi^2},
\quad J=-\tfrac83 i k_2+2iwk_1+w^2\left[\tfrac3{10}+12\sum_{\xi=l,u}\frac1{2+3w\xi^2}\right].
\]
For \(N=A+Bs+Cs^2+Ds^3\), set \((N\bmod g)=T+Vs\) with \(T=A-2C/(3w)\), \(V=B-2D/(3w)\). Equating the constant and linear parts of the condition gives
\[
V-\tfrac{4D}{3w}=wZT-\tfrac{2J}{3w^2}V,\qquad 2C=wZV+\tfrac{J}{w}T.
\]
Take \(T=w^2 t,\ V=w^2 v\) and obtain
\[
\begin{array}{ll}
A=(w^2+J/3)t+(w^2Z/3)v,& B=-(w^3Z/2)t+(3w^2/2+J/3)v,\\
C=(wJ/2)t+(w^3Z/2)v,& D=-(3w^4Z/4)t+(3w^3/4+wJ/2)v .
\end{array}
\]
Multiply this whole numerator by \(D_0\) to make its \(k\)-coefficients polynomial. Let \(b_T,b_V\) be the two tests for \((t,v)=(1,0),(0,1)\), and \(P_T=\mathcal T_k b_T,\ P_V=\mathcal T_k b_V\). These are actual exact unweighted null multipliers: the displayed equations cancel both apparent roots, \(B_8\) eliminates endpoint terms through order three, and the known primitive \(M_w\) handles the true Airy edge. Pole cancellation gives polynomial coefficients by division and \(g(0,w)=2\); \(b_T,b_V\) have degree at infinity at most 7, so their multipliers have degree at most \(7+18=25\). The harmless clearing \(D_0\) is independent of \(s\) and nonzero near \(k=0\). The two tests have leading frequency-order one terms \(c\,ik_2 B_8(s)\) and \(c\,ik_2sB_8(s)\) with the **same** real nonzero \(c\); hence the two multipliers have leading jets \(2c\,ik_2 B_8^{(4)}(s)\) and \(2c\,ik_2(sB_8)^{(4)}(s)\). Their coefficients are Hermitian in real frequency. Applied to the Fourier transform of a fixed smooth compact bump, they give genuine compact signed densities.

## 3. All unweighted degree-25 nulls have local holomorphic coordinates

Take the two coefficient indices 4 and 5. The minor of \(P_T,P_V\) at those indices is not identically zero because the leading spectral polynomials have degrees 4 and 5 with nonzero highest coefficients. The usual two-row Cramer cross combination of \(G,P_T,P_V\) has coefficients 4 and 5 exactly zero; all its multipliers are in \(k\) only so it is still an exact optical null. If needed, multiply the entire cross by one fixed compact bump transform to turn all differentiated compact coefficient measures into smooth compact densities. The directional criterion of §1 and then entire identity give all coefficient cross equalities. In particular \(G\) lies in the two-column span off a nonzero analytic minor.

The two columns are independent on a whole punctured complex neighborhood of \(k=0\). For \(w\ne0\) their reduced remainders \(D_0w^2(t+vs)\) are independent. The transpose map cannot send any nonzero \(b\) of this rational form to zero: at \(s=\infty\) its unique highest spectral power comes from \(a_4(-i\phi')^4 b\), where \(a_4=g(1-ws^2)^2\) and \(\phi'=2k_1s+4k_2s^3\) has degree at least one. Derivatives of rational factors decrease degree, and all lower-order terms are strictly lower. For \(w=0,\ k\ne0\), one has \(k_2\ne0,\ J=-(8/3)ik_2\ne0\), and the two tests are proportional to \(B_8,B_8s\); the same argument applies with \(M_0=2\partial_s^4\). Hence one can use a nonzero minor locally everywhere off the origin, obtaining compatible holomorphic \(U,V\) with \(G=UP_T+VP_V\). Both extend over the isolated origin by Hartogs, or the fixed-radius Cauchy formula in \(k_1\) followed by continuity in \(k_2\). This uses genuine compact-entire coefficient functions of two variables, not arbitrary directional meromorphic scalars.

## 4. A fixed affine root kills the linear jet, under the stated guard

Write \(E_j(k)=P_j(\alpha,k)\), \(j=T,V\). Divide out the common nonvanishing \(D_0\) for the local calculation only. For the four numerator basis polynomials \(s^j\), the individual evaluation functions \((\mathcal T_k[B_8 s^j/g^2])(\alpha)\) are analytic near zero even if they do not individually define global polynomial nulls. Their values at zero are \(L_j=\frac12(s^jB_8)^{(4)}(\alpha)\). In particular \(L_0\ne0\). Since \(E_T\) has nonzero \(k_2\) derivative, its zero set near the origin is \(k_2=h(k_1)\). For \(k_2=0\), \(E_T=O(k_1^3)\), so \(h(x)=O(x^3)\) for \(x=k_1\). On that graph \(J=O(x^3)\); in \(E_T\) only \(A=w^2+J/3\) can contribute below order five, so \(J=-3w^2+O(x^5)\). Now \(w=x^2+O(x^6)\), and on the graph
\[
E_V=w^2\left[\frac{Z(0)}3 L_0+\frac12 L_1\right]+O(x^5).
\]
This is not identically zero if the stated guard holds. The exact equation \(UE_T+VE_V=0\) on the graph then gives \(V(0)=0\), and its first jet gives \(U(0)=0\) because \(E_T\) has nonzero linear term. Thus \(G=O(|k|^2)\) coefficientwise. The true signed unblurred row \(\int_l^u e^{-i\phi}G\,ds=0\) now implies that \(\int_l^u G\,ds\) vanishes through quadratic order by subtracting \(e^{-i\phi}-1=O(|k|)\). This is tensor and true shear identification **only for the aggregate weighted by the same \(q\)**.

The guard is explicit. \(r=L_1/L_0=\alpha+4B_8'''(\alpha)/B_8''''(\alpha)\). All roots of \(B_8'''\) are in \([l,u]\), degree five with positive leading coefficient; \(B_8''''\) has positive leading coefficient and all its roots interior. Therefore \(r<\alpha\) for \(\alpha<l\), and \(r>\alpha\) for \(\alpha>u\). Since \(Z(0)=6(l+u)\), \(\alpha<-4(l+u)\) or \(\alpha>u\) is sufficient. No claim is made at an unguarded exceptional root.

## 5. Two explicit physical aliases; change of target weights matters

**Degree 24, same-q shape alias and different true incident shear.** Define \(R_{25}=E_TP_V-E_VP_T\). It is nonzero (by column rank and \(E_T\not\equiv0\)), Hermitian, unweighted null, polynomial of degree \(\le25\) divisible by \(s-\alpha\). Its quadratic jet is a nonzero common constant times \((ik_2)^2\) times
\[
B_8^{(4)}(\alpha)(sB_8)^{(4)}(s)-(sB_8)^{(4)}(\alpha)B_8^{(4)}(s).
\]
Every conditional has unchanged flux and first moment. Its aggregate weighted by \(q\), obtained by canceling \(q\) in \(q^{-1}R_{25}\), has zero quadratic jet by the endpoint values of \(B_8^{(3)}\) and \((sB_8)^{(3)}\). But for a **fixed uniform incident** spectral probability with actual efficiency proportional to \(q\), the unweighted integral of the displayed polynomial divided by \(s-\alpha\) is
\[
4\left[6B_8^{(4)}(\alpha)\int_l^u\frac{B_8(s)}{(s-\alpha)^4}ds
       -24 B_8'''(\alpha)\int_l^u\frac{B_8(s)}{(s-\alpha)^5}ds\right]>0 .
\]
To see the identity, first use \((sB_8)^{(4)}=sB_8^{(4)}+4B_8'''\), drop the integral of \(B_8^{(4)}\), then integrate the remaining two terms by parts using the order-four endpoint zeros. For \(\alpha<l\), \(B_8'''(\alpha)<0\) and both integrals are positive. For \(\alpha>u\), \(B_8'''(\alpha)>0\) and the fifth-power integral is negative. In both cases \(B_8^{(4)}(\alpha)>0\). Thus the rank-one true incident covariance contrast is nonzero, without disturbing centering.

**Degree 25, different shear even for the same-q aggregate.** Let \(P_0=\mathcal T_k B_8\), a genuine unweighted polynomial null of degree \(\le26\) by the same endpoint/edge proof (no apparent denominator). Its value at \(k=0\) is \(2B_8^{(4)}\); although this by itself is not a normalized contrast, set
\[
R_{26}=P_0(\alpha,k)P_V(s,k)-P_V(\alpha,k)P_0(s,k).
\]
This is an unweighted polynomial null of degree \(\le26\), zero at \(s=\alpha\), and zero at \(k=0\) in each band. It is the transpose of a test whose first spatial-frequency jet is a nonzero common constant times \(ik_2 B_8(s)[s-r(\alpha)]\); all its endpoints vanish through order three. By exact integration by parts,
\[
\int_l^u \mathcal T_k b\,ds=\int_l^u e^{-i\phi}b\,M_w[e^{i\phi}]\,ds,\qquad
e^{-i\phi}M_w[e^{i\phi}]=48ik_2+O(|k|^2).
\]
Thus the aggregate of \(R_{26}\) has no first jet and has a nonzero rank-one quadratic jet, proportional to \(\int B_8(s)[s-r(\alpha)]ds\), which has definite nonzero sign because \(r(\alpha)\) is outside \([l,u]\) beyond \(\alpha\).

In either construction the actual conditional signed perturbation is \(q^{-1}\widehat\chi R_d\), with fixed smooth compact centered unit bump \(\chi\) strictly inside a common positive compact baseline region. The divisibility gives polynomial degree \(\le24\) or \(\le25\); real coefficients and Hermitian frequency symmetry give real finite derivatives of \(\chi\), hence uniform compact support. A small fixed signed amplitude gives two normalized nonnegative fields with the same actual HIT probabilities at every pose and same true pooled MISS. Choose an isotropic strictly positive baseline tensor with the appropriate interior support/size slack. The target covariance perturbation, when asserted nonzero, is rank one with aggregate first jet zero; the two tensors are not proportional. Determinant normalization and constant-in-\(s\) SPD pullback yield distinct actual shears and exactly scalar intrinsic aggregate tensors, preserving spectral degree and compact support. Nonchanging covariance cases use the same shear and distinct source profiles. A matched optical point arm has the same law if supplied, since throughput and phase are held common.

## Scope and dependencies

Uses the audited uniform-s combined-ray four-moment ceiling, projective degree-24 boundary, and primitive apparent-root cancellation. This is an unblurred-target-weight versus optical-weight distinction, not an unknown calibration, not a generic perturbation claim, not a classification for arbitrary positive polynomial/smooth q, and not a new rate. It is valid for actual positive affine efficiency with a true paid incident denominator; conditioning away MISS or changing what the target spectrum means would be a different experiment. No computation or external data was used.
