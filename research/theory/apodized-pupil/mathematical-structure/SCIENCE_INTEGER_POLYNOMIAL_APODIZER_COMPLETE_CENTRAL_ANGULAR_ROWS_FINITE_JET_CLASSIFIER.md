<!-- Independent mathematical and physical scope reviews PASS; see paired review documents. New proof record, not recovered original bytes. -->

# Complete angular Taylor rows of both actual signed central germs, exact odd coefficient sequence, and finite-summary moment span

**Deterministic candidate result for independent review.** Fixed known integer m≥1 normalized compact radial amplitude \(A_m(\xi)=(1-|\xi|^2)_+^m\), positive compact calibrated reciprocal cutoff [L,S], fixed registered native square, true unit admitted gain, zero chromatic displacement, compact positive true joint probability P with arbitrary unknown spectrum and position–spectrum dependence. Exact complete ordinary HIT/MISS means on nonempty open real 2D patch determine the two signed analytic central germs. Here give their **entire coefficient information mode by mode** in angular harmonics of raw spatial moments, explicitly compute every odd native coefficient (nonzero), and characterize polynomial tests determined by any *finite* collection of central Taylor orders and all angular modes of those orders in the broad admissible prior. Equality of all the infinite rows is equivalent to equality of the two central germs; no converse from central equality to actual full clipped law is asserted. A finite-summary row-only counterpair is not an exact full-law or complete-germ alias. No centered covariance, shear, finite photon count, statistics, practical conditioning or optical execution.

## 1. Exact signed central row input

Use the fixed integer polynomial actual forward theorem `optics_fixed_compact_radial_polynomial_apodizer_integer_m_native_even_polynomial_exact_beta_coefficients_first_odd_and_outer_edge_physical_forward_theorem_20261224.md` and independent Response math audit, plus the preceding highest-angular harmonic result. Define signed even coefficients
\[
   q_{m,r}=(-1)^r
   \frac{(2m+1)4^r(m!)^2(2m-2r)!}{r!(m-r)!^2(2m-r+1)!},\quad
   a_r=(-1)^r q_{m,r}>0,\quad 0\le r\le m.
\]
Thus native even part \(Q_m(y)=\sum_{r=0}^m q_{m,r}y^{2r}\), a₀=1. Set a_r=0 outside 0,...,m when convenient. The native odd part first starts at degree d=2m+1, with reviewed nonzero first coefficient. Write its full Taylor series
\[
 R_m(y)=\frac{H_m^{nat}(y)-H_m^{nat}(-y)}2
       =\sum_{r\ge0} c_{m,r}y^{d+2r}.
\]
All quantities pertain to that actual known pupil's *native* central branch. Section 2 derives the full sequence, not just c_{m,0}.

Exact complete actual square-plane data identify the genuine pre-square Fourier mean near origin by known aperture factor nonzero there and plane analytic identity. On a fixed real unit direction e, real positive and negative near-DC rays give distinct analytic germs of \(\int H_m^{nat}(\pm st)e^{-it e\cdot x}dP\) (common compact-source phase), so their half sum and difference are determined exactly:
\[
 G_e(t)=\int Q_m(st)e^{-it e\cdot x}dP,\qquad
 Z_e(t)=\int R_m(st)e^{-it e\cdot x}dP.
\]
The first is entire t; the second analytic on a common protected central disk using compact positive spectral scale. This is a mathematical native continuation of actual rays, no statement that H is physically measured at negative signed native or extinct real frequencies.

## 2. All odd native coefficients from the literal lens, no guessed sign

The forward donor's literal normalized lens formula on 0≤y<1 is, writing E_m=π/(2m+1),
\[
 H_m(y)=\frac{2}{E_m}\sum_{k=0}^m \binom mk(4y)^k
      B(1/2,2m-k+1)\int_y^1(u-y)^k(1-u^2)^{2m-k+1/2}du .
\]
Here the exponent 2m-k+1/2 comes from integrating the actual polynomial overlap in transverse coordinate. This supplies its signed native analytic continuation near zero. Expand \((u-y)^k=\sum_{j=0}^k\binom kj u^j(-y)^{k-j}\). When splitting \(\int_y^1=\int_0^1-\int_0^y\), the constants from \(\int_0^1\) give a finite polynomial of degree ≤2m and so cannot contribute to degrees d+2r≥2m+1. All lower-integral terms are odd in signed y, by the forward parity argument. Expand the lower integrand's analytic factor as
\[
 (1-u^2)^{2m-k+1/2}=\sum_{h\ge0}(-1)^h
           \binom{2m-k+1/2}{h}\,u^{2h}.
\]
This converges uniformly on fixed smaller central intervals and gives termwise lower integrals. Define \(h=m+r-k\ge0\) for the coefficient of \(y^{d+2r}\): the y prefactor and integrated monomial produce y^{2k+2h+1}, as required. The remaining finite inner coefficient in j is
\[
 \sum_{j=0}^k \frac{(-1)^{k-j}\binom kj}{2h+j+1}
  =\int_0^1 t^{2h}(t-1)^k dt=(-1)^k B(2h+1,k+1).
\]
Therefore the **exact full odd coefficient formula** is
\[
 \boxed{\quad c_{m,r}=\frac{2(-1)^{m+r+1}}{E_m}
     \sum_{k=0}^m \binom mk\,4^k\,B(1/2,2m-k+1)
       \binom{2m-k+1/2}{m+r-k}
       B(2(m+r-k)+1,k+1),\quad r\ge0.\quad} \tag{1}
\]
The overall sign includes the negative lower integral and \((-1)^{h+k}=(-1)^{m+r}\). All beta factors, ordinary binomial factors and 4^k strictly positive. The generalized binomial's factors are nonzero half-integers. Its sign is the same for every k at a given r: the count of negative factors in \(\binom{2m-k+1/2}{m+r-k}\) is
\[
     \max(0,\ (m+r-k)-(2m-k+1))=\max(0,r-m-1).
\]
Thus no cancellation inside this finite sum is possible. Every \(c_{m,r}\ne0\), with sign \((-1)^{m+r+1+\max(0,r-m-1)}\). In particular signs alternate from r=0 through r=m+1, and all r≥m+2 have positive sign. This is an explicit extension beyond the reviewed forward donor which established only the first nonzero odd term; it does not rely on any unproved odd noncancellation. For r=0 its value is the previously independently obtained first coefficient (both calculate the same Taylor term). The leading lower odd polynomial terms of degree <d are already known to cancel by that donor's omitted-strip/first-odd proof; we only calculated degrees ≥d here.

Define normalized odd coefficients \(b_r=(-1)^r c_{m,r}/c_{m,0}\). Then b₀=1, b_r>0 for 1≤r≤m+1, and b_r has sign \((-1)^{r+m+1}\) for r≥m+2; all nonzero. In particular b₁>0. As two exact elementary checks, for m=1 the central formula \(H=(1-6y^2)P_c(y)+(4/\pi)y(1-y^2)^{3/2}(1+2y^2/3)\) (native clear P_c) gives c_{1,0}=64/(3π), c_{1,1}=−32/(5π), hence b₁=3/10. For m=2 let the unsigned sums in (1) for r=0,1 be S_0,S_1. The three k terms for S_0 are 32/25,32/15,256/45 with sum 2048/225. For S_1 they are 16/21,16/15,64/45 with sum 1024/315. Thus c_{2,0}=−4096/(45π), b₁=S_1/S_0=5/14. These checks use exact beta algebra, no numerical evaluation or simulation.

## 3. All angular Taylor moment rows

Write ζ=x₁+i x₂ and e_\theta=(cosθ,sinθ), so e_\theta·x=(ζe^{-iθ}+\barζe^{iθ})/2. For n≥0, ℓ≥0 and β≥0 define the unnormalized complex raw moment
\[
            M_{\beta,n,\ell}(P)=\int s^\beta\zeta^n |x|^{2\ell}\,dP(s,x).
\]
For n=0 it is real; for n>0 its real and imaginary parts are the two harmonic directions. Compact positive s and x give all finite moments. The angular coefficient of source exponential is exactly
\[
 \frac1{2\pi}\int_0^{2\pi}e^{in\theta}e^{-it e_\theta\cdot x}d\theta
  =(-i)^n\sum_{j\ge0}\frac{(-1)^j t^{n+2j}\zeta^n|x|^{2j}}
                          {2^{n+2j}j!(n+j)!}. \tag{2}
\]
This follows directly by expanding the exponential and the two angular monomials: angular integral retains exactly power ζ^{n+j}\barζ^j at Taylor order n+2j, with the displayed factorials. It is the ordinary Bessel expansion but needs no special-function assumptions, and works at x=0 without a polar-direction ambiguity. Negative n angular coefficients use \barζ^n for magnitude n, with corresponding conjugate moments (same scalar (-i)^n prefactors).

Define angular coefficient functions of the actual derived germs
\[
 E_n(t)=\frac1{2\pi}\int e^{in\theta}G_{e_\theta}(t)d\theta,\qquad
 W_n(t)=\frac1{2\pi}\int e^{in\theta}Z_{e_\theta}(t)d\theta .
\]
Integrals over 0..2π. These are analytic central functions; uniform termwise expansions justified by compact source and protected native radius. For ℓ≥0 normalize the even coefficient of t^{n+2ℓ} by \(i^n(-1)^\ell 2^{n+2\ell}\ell!(n+\ell)!\). By (2), the **exact known even row** is
\[
 \boxed{\quad \mathcal E_{n,\ell}=
  \sum_{r=0}^{\min(m,\ell)}
    a_r4^r(\ell)_{\underline r}(n+\ell)_{\underline r}
                          M_{2r,n,\ell-r}.\quad} \tag{3}
\]
Here falling factorial convention \((b)_{\underline r}=b(b-1)\cdots(b-r+1)\), value1 for r=0. To obtain the **exact known odd row** use the coefficient of t^{d+n+2ℓ} in W_n, divide by c_{m,0} and use the same normalization (equivalently coefficient at n+2ℓ after analytic division by c_{m,0}t^d):
\[
 \boxed{\quad \mathcal O_{n,\ell}=
  \sum_{r=0}^{\ell}
    b_r4^r(\ell)_{\underline r}(n+\ell)_{\underline r}
                         M_{d+2r,n,\ell-r}.\quad} \tag{4}
\]
All r≥1 terms lower spatial radial degree by r and increase the spectral exponent by 2r. The odd sequence coefficients (1) make every b_r nonzero; no unknown optical coefficient in these rows for the exact fixed pupil. No division by noisy data at t=0, only exact analytic coefficient comparison.

These are **all** angular Taylor coefficients of both native signed germs: for n≥0 the possible even powers are n+2ℓ (zero before n and other parity), and the possible odd powers are d+n+2ℓ; negative angular modes follow from conjugate moments and the same known phases. Thus two real positive compact joint laws have identical even and odd germs in every direction iff their values of every row (3),(4) coincide (including real and imaginary directions). Forward implication is coefficient extraction. Reverse: for each n and sufficiently small complex t the analytic series agree termwise and converge, so all angular Fourier coefficients agree at every sufficiently small real t, and the continuous angular functions agree by Fourier uniqueness. This equivalence concerns *central germs*, not the full real clipped law at all radii. Any finite or convergent linear processing of those entire determined rows can be used; we make no assertion that an arbitrary polynomial moment recoverable from all infinite rows necessarily belongs to their finite algebraic span.

The row with ℓ=0 reduces to \(\mathcal E_{n,0}=M_{0,n,0}\) and \(\mathcal O_{n,0}=M_{d,n,0}\), the unweighted and leading odd weighted raw harmonic moments in the earlier theorem. n=0 gives unit total mass and actual moment \(\int s^d dP\), not an external spectral observation and not normalization of weighted moments.

## 4. Explicit n=0 and n=2 mixed raw rows

For n=0 radial/trace mode, first levels are
\[
 \begin{array}{ll}
 \mathcal E_{0,0}=1,&\mathcal O_{0,0}=M_{d,0,0},\\
 \mathcal E_{0,1}=M_{0,0,1}+4a_1M_{2,0,0},
   &\mathcal O_{0,1}=M_{d,0,1}+4b_1M_{d+2,0,0},\\
 \mathcal E_{0,2}=M_{0,0,2}+16a_1M_{2,0,1}+64a_2M_{4,0,0},
   &\mathcal O_{0,2}=M_{d,0,2}+16b_1M_{d+2,0,1}+64b_2M_{d+4,0,0}.
 \end{array}
\]
For m=1 set a₂=0; for every m≥1 a₁>0,b₁>0. Thus the first raw radial second moment couples to true s² scalar, and the leading odd-weighted radial second couples to s^{d+2} scalar with a nonzero coefficient. Further trace levels couple exactly as above. For example if the true scalar \(M_{2,0,0}\) were independently supplied, that even row separates the raw trace; if \(M_{d+2,0,0}\) were supplied, that odd row separates its weighted counterpart. Neither scalar is posited automatically known from these particular rows.

For n=2 complex trace-free angular mode, first levels are
\[
 \begin{array}{ll}
 \mathcal E_{2,0}=M_{0,2,0},&\mathcal O_{2,0}=M_{d,2,0},\\
 \mathcal E_{2,1}=M_{0,2,1}+12a_1M_{2,2,0},
   &\mathcal O_{2,1}=M_{d,2,1}+12b_1M_{d+2,2,0},\\
 \mathcal E_{2,2}=M_{0,2,2}+32a_1M_{2,2,1}+384a_2M_{4,2,0},
   &\mathcal O_{2,2}=M_{d,2,2}+32b_1M_{d+2,2,1}+384b_2M_{d+4,2,0}.
 \end{array}
\]
Each complex moment represents its two real trace-free directions. These results expose exactly which radial trace extensions of a given angular degree appear with which chromatic weights. There is no step treating these as centered covariance moments, physical shear, normalized-by-weight tensors, or stable measurement at finite dose.

## 5. Exact linear span and physical positive ambiguity for any finite central Taylor summary

This paragraph concerns the *finite* coefficient summary, not the whole exact signed germs or physical complete field. For example choose all Taylor orders ≤T of each signed germ with their complete angular values. By (2) this is equivalent to a finite list of real/imaginary pairs of rows (3) satisfying n+2ℓ≤T and (4) satisfying n+d+2ℓ≤T; include known unit total mass. Or take any selected finite subcollection of these rows and known mass. Every listed row is the integral of a real polynomial test in s,x (split complex rows). A raw real polynomial target p(s,x) is determined by this finite summary uniformly over the broad compact positive joint probability prior with spatial interior and nondegenerate spectral bracket **iff it belongs to the real span of the listed row polynomials and constant**, as polynomials over that admitted product with interior. Sufficiency linearity.

Necessity with true positive compact probability lift: if p not in span, choose smooth nonnegative χ compactly supported in an open box of admitted \((L,S)\times\) spatial interior, strictly positive on a smaller open box. Polynomials vanishing almost everywhere on that smaller box vanish identically. Orthogonally project p onto the finite row-polynomial span including constant in the real inner product \(\langle f,g\rangle_\chi=\int fg\chi\,ds\,dx\), which is positive definite on this finite polynomial space. Let residual r=p−projection. Then signed compact bounded density \(r\chi\) has zero total mass, zero integral against every listed row, and integral against p equal \(\int r^2\chi>0\). Choose a smooth normalized compact nonnegative joint density p₀ with strictly positive lower bound on supp χ inside the admitted box. Laws \(P^\pm=(p_0\pm\epsilon r\chi)\,ds\,dx\) remain positive true unit probabilities for all small enough ε, same actual finite central coefficient summary, different target p moment. No extra spectral probability restrictions or arbitrary thin support assumed. These are physical admissible incident laws, not a claim of same full optical means or equality of the infinite coefficient summary.

In fact the row-polynomial span has an explicit disjoint-block description. Complex monomials \(s^\beta\zeta^{n+j}\bar\zeta^j\) and their conjugates form a polynomial coordinate basis (for n=0 a single real radial monomial; for n>0 use real/imaginary part basis). For each n, an even monomial belongs to at most one even row block ℓ=r+j with β=2r and 0≤r≤m; an odd monomial belongs to at most one odd block ℓ=r+j with β=d+2r,r≥0. Even and odd spectral powers disjoint since d odd, distinct angular modes disjoint, and distinct ℓ in same parity/mode disjoint. Within each single row block all coefficients (3),(4) are nonzero. Thus each listed row determines exactly one real linear combination per real angular component in its block; no other finite row can cancel its other monomials. In particular with ℓ≥1, an unweighted radial/harmonic trace-extended moment M_{0,n,ℓ} (or first-odd-weighted M_{d,n,ℓ}) is not separately determined from **any finite central Taylor summary alone** for the broad unrestricted prior, because each appears only in a row that also contains other nonzero spectral-weighted moments. The finite residual construction proves that assertion even allowing other angular modes and both even/odd germs at arbitrary but finite Taylor depth. Likewise individual mixed scalar terms in the same multi-term blocks are not determined by a finite summary alone. This is distinct from the earlier stronger even-row-only obstruction using commuting differential operators that matches the *entire even germ*; the present finite-summary pairs need not match either complete germ. Infinite coefficient closure under compact-source and positivity constraints may supply other information (and full optical law may add more); we make no full central or full optical nonidentification claim from finite algebraic independence.

Exact deterministic known physical pupil/pose-law moment information and finite central Taylor summary comparison only. All optical coefficients computed from the literal normalized polynomial pupil, no generic pupil or calibration inference. No independently measured spectral scalar, derivative channel, or added observation, no centered covariance, physical shear, statistical risk/finite count, practical conditioning or optical execution.
