# Bounded primary comparator: finite known noisy class channels and mixture Fisher information

**Dated scope update:** finite known band-conditioned mark criterion now independently math/physical PASS; see SCIENCE_KNOWN_ANNULAR_FINITE_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md. Continuous mark candidate separate pending. Established mixture information algebra is not claimed as new.

**Finding:** the quantity \(D=\sum_i(v_i-u_i)^2/a_i\) is exactly classical Fisher information for the scalar mixing proportion of a finite categorical mixture with two **known** component distributions. The minimum weighted inverse-score identity is an elementary efficient-score projection. Do not assert novelty of this information or of its general multi-category extension. The separate finite-mark optical consistency theorem was pending independent audits at this memo's cutoff.

## 1. Exact primary anchors

- Kharazmi & Balakrishnan (2021), “Discrete Versions of Jensen–Fisher, Fisher and Bayes–Fisher Information Measures of Finite Mixture Distributions,” *Entropy* 23,363, [DOI 10.3390/e23030363](https://doi.org/10.3390/e23030363), [publisher primary full text](https://www.mdpi.com/1099-4300/23/3/363). Section 3, proof of Theorem 4, Eq.(7), **first two expressions** for Fisher information of a mixing parameter in a finite PMF; specialize the number of component PMFs to 2 (not the number of observations). In notation \(u,v\) for the two fixed PMFs, \(\theta=m\), \(a_i=(1-m)u_i+mv_i\), this gives exactly \(\mathcal I(m)=\sum_i(v_i-u_i)^2/a_i\) on nonzero support. This is the ordinary score derivative in the mixing parameter, not the paper's separate discrete difference-based Fisher measure in §2. Do not rely on Eq.(7)'s subsequent displayed chi-square rearrangement (its written normalizing factors are not needed here); the derivative/summation line suffices.
- Louis (1982), “Finding the Observed Information Matrix When Using the EM Algorithm,” JRSS B44,226–233, [DOI 10.1111/j.2517-6161.1982.tb01203.x](https://doi.org/10.1111/j.2517-6161.1982.tb01203.x), [primary paper PDF](https://markirwin.net/stat221/Refs/louis1982.pdf), §3.1 p.227 observed score = conditional expectation of complete-data score, and missing-information decomposition \(I_Y=I_X-I_{X\mid Y}\), Eq.(3.3). Its example §4.1 explicitly interprets information loss in effective sample size. This is a classical latent-class information-loss principle; no need for optical application of the EM algorithm.
- Earlier historical primary abstract: “Information for Estimating the Proportions in Mixtures of Exponential and Normal Distributions,” JASA 58,918–932 (1963), [DOI 10.1080/01621459.1963.10480678](https://doi.org/10.1080/01621459.1963.10480678). Accessible abstract explicitly investigates \(I(p;f_1,f_2)\) for a two-density mixture and diminished precision when components are similar. Only its abstract was verified. No claim of exact finite-category score formula from its unseen full text.

The earlier Reiczigel known-test correction and Cai–Wu sparse-mixture Hellinger memo remain relevant when K=2. The finite PMF derivative formula above is the closer direct precedent for arbitrary many categories.

## 2. Elementary score comparison, not a new theorem from the sources

Fix \(0<m<1\), known K-category routing PMFs u (outside band) and v (inside band), \(a=(1-m)u+mv\), \(d=v-u\), and omit coordinates a_i=0 (then u_i=v_i=0). In the **hypothetical direct category mixture** with probabilities a, a single score \(S_i=d_i/a_i\) has \(\mathbb E_a S=0\), \(\mathbb E_a S^2=D\). Classical known-noise efficient correction gives the following exact rescaling, by elementary weighted projection:

Require optical inverse weights \(w\cdot u=0,\ w\cdot v=1/m\), so \(a\cdot w=1,\ d\cdot w=1/m\). Then
\[
 \sum_i a_i(w_i-1)^2\ge
 \frac{(\sum_i a_i(w_i-1)S_i)^2}{D}=
 \frac1{m^2D},\quad
 w_i=1+\frac{d_i}{mD a_i}
\]
attains equality for D>0. Thus the minimum weighted **total second moment**, not variance, is \(1+1/(m^2D)\); the centered variance under a is \(1/(m^2D)\). This is a rescaled ordinary local Fisher-efficient score at the supplied m, not a novel inverse-weighting idea. Unlike standard prevalence estimation, the optical task supplies m and uses the weight to reconstruct a class-selected field.

For the same hypothetical color-mixture experiment, if Z indicates the latent band, posterior \(p_i=P(Z=1|i)=mv_i/a_i\). Then
\[
 S_i=\frac{p_i-m}{m(1-m)},\quad
 D=\frac{\operatorname{Var}_a(p_i)}{m^2(1-m)^2}
 \le \frac1{m(1-m)}.
\]
This follows from the classical conditional-score/missing-information principle (or total variance) and the latent indicator's complete information. Equality requires p_i∈{0,1} almost surely, i.e. disjoint class routing supports. Hence arbitrary many labels cannot exceed perfect class information without changing this observation contract. This is not a universal optical detector-channel count or cross-pupil risk ordering.

## 3. Exact difference from the developing optical multi-mark theorem

The actual optical selected-band mass m and u,v are known. At each square pose the label probabilities are \(p_i(z)=u_i J_C(z)+v_i J_B(z)\) for the true HIT categories plus one real pooled MISS. **These probabilities are not generally a_i**: capture probabilities depend on color, spatial source laws, and pose; the underlying latent class is not observed. The reference categorical weights a are an upper-variance/floor accounting measure, not the whole experiment's actual Fisher information for a nonlinear covariance or unknown image.

The proposed optical use of the classical projection score has expectation \(J_B(z)/m\) (set weight zero on MISS), the true selected normalized optical mean field. Even if its second-moment upper bound has the elementary form above, consistency for the **preoptical central covariance** with exactly n true incident opportunities and real bounded iid poses requires a separate uniform optical inverse moment proof. Classical mixture-fraction estimation does not provide it.

On the already audited two-pupil broad-class same-ordinary-law source pair, the proposed finite-channel comparison keeps the entire ordinary H and MISS law unchanged, and label differences are proportional to \(d_i\Delta J_B(z)\). The actual physical compact positive source witness maintains a nonzero selected covariance gap and may depend on the known shrinking band. Actual category probabilities have a known floor proportional to a_i over the allowed poses on this pair. Extending its KL/causal chain bound to arbitrary varying finite K and verifying the uniform count/weighted estimator guards would yield the proposed optical criterion based on nm²D; **that extension was still under independent review here**, not asserted as established. It is distinct from standard iid prevalence or mixture testing because of physical optical equality, target normalization, arbitrary causal poses and actual one-of mark law including MISS.

**Author boundary:** credit the exact classical categorical mixture Fisher metric, conditional score/information loss and elementary efficient-score projection. A model-specific contribution, if the finite-mark theorem passes, is the matching necessary/sufficient normalized optical covariance task under that known band-conditioned (not arbitrary spectral) channel, with actual physical same-ordinary-law positive source alternatives and bounded-pose inference. No generic Fisher-information, noisy-class scaling or optimal multi-channel decoder priority claim, no claim of a physical splitter or empirical dose. Bounded primary comparison only; no new data, simulations, manuscript edits or exhaustive priority opinion.
