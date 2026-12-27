**New analytic recovery-stage document; not an original historical byte stream.** Same-batch marginals jointly distributed: generic categorical association scales with batch count, paired-event scales with total incidents. Not an optical/shear or native readout lower.

# Joint batch histogram association: exact covariance identity and finite count scale

**Analytic count-law result, not an optical/shear minimax theorem.** One fixed registered pose/state, independent true incident trials in each batch and independent batches. The number \(n_b\ge1\) of true incidents in batch b is known and may vary deterministically between batches. Every photon has an exclusive port HIT and helicity upon HIT, or true MISS. Retain the port totals \(A_{b,j}\) and the *same batch's* positive-helicity HIT total \(B_b\), not paired event marks. None of these counts is presumed available for free. The statistical calculation below is for variation in an eligible categorical association family; a fixed optical apparatus needs separate proof that it realizes such a family. No acquisition, data or runs.

## Exact observation law

For per-incident indicators \(A_{ij}=1_{\{\mathrm{HIT\ port}\ j\}}\), \(B_i=1_{\{+,\mathrm{HIT}\}}\), put \(p_j=EA_{ij}\), \(p_+=EB_i\), \(p_{j,+}=EA_{ij}B_i\), \(c=p_{j,+}-p_j p_+\). The cross-trial covariances vanish, so
\[
 E A_{b,j}=n_bp_j,\quad E B_b=n_bp_+,\quad
 \operatorname{Cov}(A_{b,j},B_b)=n_b c.
\]
Thus the exact **joint** histogram law recovers \(p_{j,+}\) (and \(p_{j,-}=p_j-p_{j,+}\)) without raw event pairing. Its probability generating function is \([p_M+\sum_j z_j(p_{j,-}+w p_{j,+})]^{n_b}\). Separate unpaired marginal laws or two marginal means do not supply the cross moment. Replacing \(B_i\) by a tagged MISS means \(A_{ij}B_i=0\) identically and adds no HIT association. If one wrongly mixes optical/scene states within or across batches, the cross covariance can include a changing conditional mean rather than the desired same-trial association. Exact recovery of the joint row probabilities for exact fields at an open pose patch can be followed by the previously proved joint-helicity shear confluence, but an isolated batch is not its joint law.

## Uniform upper for finite and unequal batch sizes

Write M≥2 for the number of batches and \(N=\sum_b n_b\). If marginal probabilities were known, then
\[
 U_b=\frac{(A_{b,j}-n_b p_j)(B_b-n_b p_+)}{n_b}
\]
is unbiased for c and has variance uniformly bounded in \(n_b\). Indeed each centered total is a sum of \(n_b\) independent centered Bernoulli indicators with fourth moment \(O(n_b^2)\); Cauchy–Schwarz gives the bound even with within-incident association. Averaging across independent batches therefore gives RMSE \(O(M^{-1/2})\).

For unknown marginals use the larger half of batches (ordered by \(n_b\)) for the pilot. Its total \(N_P\) is at least the other half's \(N_E\). Pooled pilot errors \(e_p=\hat p_j-p_j,\ e_q=\hat p_+-p_+\) have L² norm \(O(N_P^{-1/2})\) and L⁴ norm \(O(N_P^{-1/2})\). Substitute pilot means in the batch covariance scores for m remaining batches. The difference from their known-pilot average is exactly
\[
 -\frac{e_p}{m}\sum_E(B_b-n_b p_+)
 -\frac{e_q}{m}\sum_E(A_{b,j}-n_b p_j)
 +\frac{N_E}{m}e_p e_q .
\]
By independent pilot and evaluation batches and the fourth-moment bound this is \(O((\sqrt{N_E/N_P}+N_E/N_P)/m)\) in L². Add the pilot product \(\hat p_j\hat p_+\) to estimate \(p_{j,+}\); its error \(O(N_P^{-1/2})\) and \(N_P\ge m\) give uniform \(O(M^{-1/2})\) RMSE (clip to [0,1] if needed). No assumption of balanced sizes is used. For equal sizes one may instead use the disjoint-batch-pair covariance estimator in the accompanying observation-law note. When M=1 a bounded error upper is trivial; do not read consistency from a noiseless covariance identity for a distribution.

## Matching association lower in a categorical submodel

Choose a fixed hit probability \(p_H\in(0,1)\), with all misses recorded as true MISS. Conditional on HIT, let the selected port vs other, and helicity, be Rademacher variables \(X,Y\in\{-1,1\}\) with
\[
 P_\rho(X=x,Y=y\mid\mathrm{HIT})=(1+\rho xy)/4,\qquad |\rho|<1.
\]
Further split “other” into as many positive output categories as desired by fixed probabilities independent of Y given X. Their aggregate counts, conditional on the selected-port count and total HIT count, add only a parameter-independent random split; this submodel therefore allows all port totals in the recorded batch. The true incident probability of selected-port/plus is \(p_H(1+\rho)/4\) after choosing the +,+ coordinates accordingly.

Conditional on m hits in one batch, the available paired **histogram sums** are \(S_X=\sum X_i,S_Y=\sum Y_i\), not paired event vectors. Under \(\rho=0\), the full-hit likelihood ratio is \(\prod_i(1+\rho X_iY_i)\). For \(k\le m\), let \(E_k(X)=\sum_{|I|=k}\prod_{i\in I}X_i\) and \(K_k(S_X)=E_k(X)/\sqrt{\binom m k}\), and likewise Y. The elementary symmetric functions are functions of the histogram sum. Conditional on \(S_X\) any k-subset of X's has conditional product mean \(E_k(X)/\binom m k\) by exchangeability, and X and Y vectors are conditionally independent under the null when conditioned on their two separate sums. Expanding the likelihood product and conditioning yields exactly
\[
 L_{\rho,\mathrm{hist}}=\sum_{k=0}^m \rho^k K_k(S_X)K_k(S_Y).
\]
Under independent fair signs the Walsh monomials for distinct subsets are orthogonal; the \(K_k\)'s are an orthonormal family. Independence of the two histograms makes their diagonal products orthonormal too. Therefore
\[
 \chi^2(P_{\rho,\mathrm{hist},m},P_{0,\mathrm{hist},m})
     =\sum_{k=1}^m \rho^{2k}\le\frac{\rho^2}{1-\rho^2}
\]
(including zero when m=0). The observed hit count \(m\sim\mathrm{Bin}(n_b,p_H)\) is independent of \(\rho\); averaging the conditional divergence keeps this bound independent of **incident batch size**. Additional port splitting has identical conditional law and preserves the bound.

For M independent histogram batches, \(1+\chi^2\) multiplies, so it is at most \((1-\rho^2)^{-M}\). Pick \(\rho=c_0/\sqrt M\) with fixed small \(c_0>0\), making joint TV bounded away from one. The two points \(0,\rho\) differ in \(p_{j,+}\) by \(p_H \rho/4\). The usual two-point closest-parameter test gives an \(M^{-1/2}\) worst-case RMSE lower. Thus the batch count, not the summed incident count, is the worst-case association scale **in this categorical family**, even for arbitrarily heterogeneous \(n_b\). For fixed n both rates below are order \(M^{-1/2}\) with different n dependence; if M is fixed and n grows, batch histograms cannot uniformly estimate this association consistently.

With fully paired event marks, direct Bernoulli averaging of \(A_{ij}B_i\) gives \(O(N^{-1/2})\) uniformly. In the same submodel one true incident has \(\chi^2=p_H\rho^2\), because the MISS event is common and conditioned-on-HIT association contributes \(\rho^2\). Product bound at \(\rho\asymp N^{-1/2}\) gives a matching categorical \(N^{-1/2}\) lower. These comparisons do not assign physical reads, free heralding, matched temporal states, or detector precision, and do not promote a generic categorical submodel to the previously studied optical chart without an independent physical realization argument.
