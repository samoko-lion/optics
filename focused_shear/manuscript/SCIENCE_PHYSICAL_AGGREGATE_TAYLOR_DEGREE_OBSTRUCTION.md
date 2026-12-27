# Negative Mellin aggregate evaluation: a physical Taylor-scale degree barrier

**Reviewed scope:** Fixed audited wide-cutoff ladder, true physical moments of square: low-harmonic sequence indices through c d exactly equal for hard pairs in centered aligned fixed-square model (fixed radial sign correction, no full-law/higher-angle equality); all ordinary bounded degree-N test interface with Taylor bias forces log Lipschitz ≥(S−c)d log d−O(d) if c<S. Negative Mellin indices only analytic surrogate, no measured negative moments, no unrestricted minimax or necessity c≥S sufficiency.

**New proposed analytic obstruction, subsequently independently reviewed.** Negative Mellin values are not observations. On the independently admitted wide fixed-cutoff hard-source submodel there is (i) exact nonrecovery from too few *low angular* nonnegative ordinary moment indices, even with perfect such moments, and (ii) a factorial stability obstruction for any approximation using *all* aperture ordinary moments in the same degree budget. This is not a bound for arbitrary ratios, and neither result proves the degree barrier sufficient.

## Target, budget and fixed optical setting

Retain one actual fixed registered centered square \(Q\) with sides on the coordinate axes, two or more fixed known distinct clear-Airy cutoffs, fixed positive admitted band masses and the strict smooth positive compact broad source submodel used in the audited wide radial-nullspace lower. Let \(A_b=(\kappa_b/\kappa_B)^2\), \(t=|k|^2/\kappa_B^2\), \(W=\widehat{\mathbf1_Q}/|Q|\), and \(F\) be the normalized raw science Fourier difference **after** the square. Use the ordinary harmonic moments
\[
 y_{l,i}^{e}=\int_{|k|\le\kappa_B}F(k)\,t^{i+l/2}e_l(\arg k)\,dk ,
 \qquad l=0,1,2 ,
\]
with all present real sine and cosine rows (apply the fixed imaginary normalization for odd parity). Each polynomial test has degree \(2i+l\) and bounded disk sup. Unit-total masses and known signed optical shifts are used, not capture normalization. The hard submodel can take common phase removed and registered center zero. Differing fixed known shifts are also allowed for this pair argument if the positivity disks center at \(u_b=-d_b\), so the shifted perturbations all center at the registered origin. Their signed per-band masses and first moments vanish, and hence aligned **central** spin is unaffected by any of these known translations. For general differing phases and source pairs this last cancellation does not hold automatically.

The target \(T\) is the physical summed preseeing spin (the aligned central covariance difference in the chosen axes); on these hard differences, \(W(0)=1\) and the zero mass/centroid rows make it a fixed nonzero multiple of the \(l=2,j=0\) aggregate Taylor coefficient. With a common phase this is precisely the normalized \(S(-l-1)\) of the negative Mellin identity. In general the simple negative-index sum for shifted amplitudes is not an automatic phase-corrected shear estimator. We consider a degree budget \(N_d\le c d+O(1)\) and a claimed worst-case deterministic Taylor accuracy \(\epsilon_d\le e^{-d\log d+C d}\) as the source truncation degree \(d\) increases. The indices in each harmonic are nonnegative; one may not insert negative Mellin moments into the recorded table.

Use the strict guards and fixed constants in the independently audited wide radial-nullspace constructions, with \(\lambda_1=0\), \(S=\sum_b(1-\lambda_b)\). The specific fixed wide ladder has \(S=(B+1)/2\); the separate actual cutoffs \(\kappa_1/\kappa_2=1/15\) have \(S=3/2\). At growing radial index \(m\), define \(L_b=\lceil\lambda_b m\rceil\), polynomial degrees \(m_b=m-L_b\), and \(D_m^{\rm null}=\sum m_b+B-2=S m+O_B(1)\). This \(D_m^{\rm null}\) is a nullspace index, not the Mellin denominator polynomial.

## Exact low-harmonic obstruction with the actual square

Put an aligned spin factor \(k_2^2-k_1^2\) into each signed compact perturbation, and center all their optical shifts exactly at the registered origin. The real square multiplier is even in each native axis and invariant under \(\pi/2\) rotation. Consequently every \(l=0\) row of this perturbation vanishes by that rotation, every \(l=1\) row by central inversion, and the \(l=2\) sine row by reflection. The cosine \(l=2\) row, after angular integration, has the exact common radial multiplier
\[
 U(t)=\pi^{-1}\int_0^{2\pi}
       W(\kappa_B\sqrt t(\cos\theta,\sin\theta))\cos^2(2\theta)\,d\theta .
\]
This is real entire in \(t\): the product of the even sinc power series converges uniformly in angle on every compact complex \(t\)-set. Also \(U(0)=1\). If each sinc is strictly positive on the disk then \(U>0\) and no correction is needed. For an arbitrary fixed square and cutoff disk the real zeros of \(U\) on \([0,1]\) are finite and of finite order. Choose the fixed radial polynomial \(J(t)=\prod_r (1-t/r)\), taking one factor for each odd-multiplicity interior zero \(r\). Then \(J(0)=1\) and \(Z(t):=J(t)U(t)\ge0\) on the whole interval; remaining endpoint and interior zeros are isolated. This polynomial is only an unobserved source perturbation component, not an optical mask or a changed square.

Use perturbation transforms proportional to
\[
 (k_2^2-k_1^2)J(t)(t/A_b)^{L_b}p_b(t)\widehat\chi_m(k)
\]
before convolution and with the corresponding inverse registered translation in each band. The actual physical cosine \(l=2\) moment equations now have exactly the audited radial-nullspace structure with weights
\(\omega_b(t)=t^2\widehat\chi_m(\kappa_B\sqrt t)H_b(\kappa_B\sqrt t)Z(t)\).
There are \(D_m^{\rm null}+2\) polynomial coefficients and \(D_m^{\rm null}+1\) exact equations, so a normalized nonzero kernel exists. The positive target and exponential denominator bounds in the original sign proof continue to hold, with the following check replacing its fixed positive interval floor:

On every fixed retained inner interval \(\mathcal I=[c_b,v_b]\) or the low band's \([A_1/4,A_1/2]\), \(Z\) is bounded below by a constant times a product of fixed powers of distances to its real zeros. For any real polynomial \(P\) of degree \(q=O_B(m)\), its Legendre expansion gives
\(\|P\|_{\infty,\mathcal I}\le(q+1)^2 |\mathcal I|^{-1}\int_\mathcal I|P|\).
Delete neighborhoods of radius \(c_{\mathcal I,Z}/(m+1)^2\) around these finitely many zeros, with \(c_{\mathcal I,Z}\) small and fixed. At least half the unweighted \(L^1\) mass remains by this sup bound, and every remaining point has \(Z\ge c(m+1)^{-q_0}\) for fixed finite \(q_0\). Thus \(\int_\mathcal I |P| Z\ge c(m+1)^{-q_0}\int_\mathcal I|P|\). Apply this to the *same* \(P=Vp_b\) (or \(V[p_1-p_1(0)]\)) in the audited sign test. The upper leakage weight is still bounded and the strict geometric leakage guards are unchanged; their exponential margin exceeds this extra polynomial factor. The outer target proof still gives \(|p_1(0)|\ge e^{-C(m+1)}\), since the fixed-radius Fourier bump floor and the compact polynomial propagation have not changed.

With \(M=2m+2+2\deg J\), distribute derivatives among \(M\) small disk convolution factors as in the audited positive source construction. All source support/isotropy reserves, masses and centroid rows are preserved at \(s_M=\exp[-M\log M-CM]\). Since \(J(0)=1\), \(\widehat\chi_m(0)=1\), and \(L_b\ge1\) except in the lowest band, the physical spin gap is at least \(e^{-M\log M-C'M}\). The actual square's cosine \(l=2\) moments vanish **exactly** for all \(i\le D_m^{\rm null}\). The other specified low angular rows vanish by symmetry without an index limit. No statement of exact equality is made for higher angular moments or for full native patch probabilities.

Given \(c<S\), choose an available \(M=d-Kd/\log d+O(1)\), with fixed sufficiently large \(K\) so the spin gap exceeds \(4\epsilon_d\). All low-angular moments of degrees at most \(N_d\) coincide, since \(2D_m^{\rm null}=S M+O(1)>N_d\) eventually. Therefore **no** deterministic decoder of these true moment indices, linear or nonlinear, continuous or not, can achieve the asserted Taylor accuracy on this submodel. Randomized reconstruction cannot reduce the maximum expected absolute error below half the target gap on identical inputs. In particular the result applies to \(S_i\) after its fixed rescaling. Exact noiseless inputs here are not actual finite-photon pose data.

## Quantitative stability if all ordinary aperture moments are admitted

This argument uses a **separate pair**: the original audited positive hard sources without the polynomial correction \(J\). In that pair the centered *pre-aperture* Fourier difference \(G\) annihilates every ordinary spectral monomial through \(2D_m^{\rm null}+3\). Its Fourier \(L^1\) norm is at most \(C s_M\) and spin gap is at least \(e^{-M\log M-CM}\), with \(M=2m+2\). Let
\[
 \|\mathcal M_N(F)\|=\sup_{\deg P\le N,\ \|P\|_{\infty,\mathrm{disk}}\le1}
                         \left|\int F(k)P(k)\,dk\right|.
\]
Now use the actual finite aperture and any known common optical center: \(F=G W e^{-ik\cdot x_0}\). The last two factors together are the transform of a translated bounded square probability. Truncate that transform at degree \(K_N-1\), \(K_N=2D_m^{\rm null}+4-N\ge1\). Its product with \(P\) cancels **before** the aperture by the exact pre-aperture moment zeros, and the real-frequency Taylor tail has bounded disk sup \(C^{K_N}/K_N!\). Hence
\[
 \|\mathcal M_N(F)\|\le C s_M\,C^{K_N}/K_N!.
\]
This does not replace the actual square by a radial OTF or assert exact equality after the square. It also does not depend on the pitch sign property or on the first obstruction's sign-corrected pair.

For a reconstruction with pairwise Lipschitz constant \(\mathcal L_d\) in this physical moment norm and worst-case error \(\epsilon_d\), choose \(M=d-Kd/\log d+O(1)\) again so the target gap dominates the two allowed errors. When \(N_d\le c d+O(1)\) with \(c<S\), \(K_{N_d}=(S-c)d+O(d/\log d)\) if using the maximal whole degree \(\lfloor cd\rfloor+O(1)\); smaller degrees only strengthen the lower. Cancelling the common \(s_M\) in the target and moment upper yields
\[
 \log\mathcal L_d \ \ge\ (S-c)d\log d-O(d).
\]
In particular a bounded-test coefficient norm \(e^{O(d)}\) cannot suffice. Using fixed \(D_m(i)/I_{i,l}\) scaled as in the sequence argument multiplies such physical moments by at most \(e^{O(d)}\) on \(i=O(d)\), and for the single \(l=2,j=0\) target the fixed normalized \(D_m(-l-1)\) factor and its inverse also cost at most \(e^{O(d)}\). Thus the leading obstruction is not removed by this Mellin scaling. A method proved only on the degree-\(d\) Taylor surrogate instead of the true moment table must charge the actual real-frequency Taylor tail; any linear exponentially stable extrapolator with Taylor-scale residual on the surrogate would imply the impossible exponentially stable Taylor accuracy on physical moments. No claim is made for arbitrary unstable inverse maps of all degree-\(N\) exact moments or for another estimand.

**Interpretation.** This yields a necessary \(c\ge (B+1)/2\) on the stated wide ladder for stable Taylor-scale extrapolation and for exact-data low-angular-only approximation, and \(c\ge3/2\) for the audited fixed \(1/15\) pair. It does not fill the gap to the proved sufficient degrees or pretend a theorem about all fixed separations, a uniform dynamic range, or both versions on the same witness. The exact obstruction is useful despite limited angular scope because the proposed comparator uses precisely these low angular sequences to retrieve the aggregate negative-index jet. No optics/data/experimental/compute runs or repository edits.
