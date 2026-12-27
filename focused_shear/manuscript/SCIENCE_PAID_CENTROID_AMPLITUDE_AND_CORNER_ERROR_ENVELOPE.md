**New recovery-stage document, independently statically audited; not an original historical byte stream.** Explicit actual fixed-mass finite-mode selected centroid law; larger calibrated amplitude Blackwell-dominates, matching order and exact two-point minimax; unknown amplitude product alias only with same extra laws. n^-1/3 fixed-mass direct linear envelope only; n^-2/5 upper separate shrinking mass, not Airy full field.

# Paid centroid rows: amplitude, leverage and explicit finite-count risk

**One conditional centroid-summary experiment, not a detector model.** There are n known true incident auxiliary trials, independently drawn from the declared incident spectral law \(\nu\). A calibrated prewindow selection chooses one true centroid read with probability \(u(s)\in[0,1]\). Conditional on s, selection is independent of the bounded scalar response Y, with \(|Y|\le R\) and \(\mathbb E[Y\mid s]=m(s)\), the actual true science centroid coordinate. The record on each trial is selected-with-Y or one aggregate reject. Spectral s is not required as a mark. There are no free reads of rejected Y. This directly models a separately qualified centroid-response channel, not crop-normalized image centroids, the spatial moment of an Airy intensity, or an automatically available jet of a full side image. Any separately held base centroid used below is fixed/known or its actual uncertainty is charged; it is not another record for free.

## 1. Fixed finite mode: exact amplitude ledger

Use a known bounded smooth centered spectral mode \(\varphi\), with \(\int\varphi d\nu=0\). Set \(u=p+\alpha\varphi\), \(p\in(0,1)\), \(\alpha>0\); \(\theta=\int\varphi m\,d\nu\) is the target. The known base \(m_0=\int m\,d\nu\) is an equality constraint or separately supplied summary. Under actual derivative cap \(\|u''\|_\infty\le L\) and actual positivity, the largest admissible amplitude is
\[
 \alpha_*=\min\{\,p/P_-,\ (1-p)/P_+,\ L/\|\varphi''\|_\infty\,\},\qquad
 P_-=\|\min(\varphi,0)\|_\infty,\quad P_+=\|\max(\varphi,0)\|_\infty .
\]
A zero denominator drops its constraint; a stipulated strictly positive row/upper slack replaces the endpoints with those stricter reserves. For \(\alpha_*=0\) the row cannot report this directional summary. With \(T\) the selection bit and \(TY=0\) on reject, the estimator
\[
 \widehat\theta=\frac{n^{-1}\sum TY-pm_0}{\alpha},\qquad
 {\rm Var}(\widehat\theta)=\frac{\int u\,\mathbb E[Y^2\mid s]d\nu-(pm_0+\alpha\theta)^2}{n\alpha^2}
 \le \frac{R^2p}{n\alpha^2}
\]
is exactly unbiased for qualified weights/response. Normalizing the selected spectral row instead gives amplitude \(\alpha/p\) with only np expected selected trials; this is the same variance scale. Do not replace n by the random nonzero selection count in this estimator. The all-reject case is part of the unconditional experiment.

An absolute error \(\|\tilde u-u\|_{L^1(\nu)}\le e_u\) induces bias at most \(Re_u/\alpha\) for the nominal inversion; base uncertainty \(e_0\) adds \(pe_0/\alpha\). If actual survival or the response mean is miscalibrated, include its contribution to \(\mathbb E[TY]\) separately. Relative spectral errors that shrink with \(\alpha\) obey a different accounting. Under fixed absolute calibration/noise envelopes and fixed p, take the largest admissible \(\alpha\), rather than driving a smooth modulation to zero and amplifying it. If p is itself free and \(\max\varphi=-\min\varphi=P>0\), write \(d=L/\|\varphi''\|_\infty\). The displayed variance proxy \(p/\alpha_*^2\) is minimized at \(p_*=\min(Pd,1/2)\), \(\alpha_*=\min(d,1/(2P))\): on \(p\le1/2\) compare the decreasing \(P^2/p\) branch and increasing \(p/d^2\) branch, and \(p>1/2\) cannot improve. This optional calculation is only a variance-proxy optimum across physical positive reserves, not a recommendation or an exact comparison across different p laws.

## 2. Exact finite-mode statistical lower and an exact minimax pair

In a fixed finite-mode submodel let \(Y\in\{-R,R\}\) with \(m(s)=t R\varphi(s)/\|\varphi\|_\infty,\ |t|\le1\), so \(m_0=0\) and the permissible true target interval is \([-\Theta,\Theta]\) with \(\Theta=R\int \varphi^2\,d\nu/\|\varphi\|_\infty\). Any smaller strict symmetric interval also works. A true observed trial has categorical probabilities
\[
 \Pr(+)=\frac{p+\alpha\theta/R}{2},\qquad
 \Pr(-)=\frac{p-\alpha\theta/R}{2},\qquad
 \Pr({\rm reject})=1-p .
\]
The count of selected trials is \({\rm Bin}(n,p)\) independent of \(\theta\); conditional on it, the signs are iid with mean \(\alpha\theta/(pR)\). The three-cell histogram is sufficient, including zero selected trials. At fixed p, if \(\alpha_2\ge\alpha_1>0\), keep every reject and independently flip each selected sign with probability \((1-\alpha_1/\alpha_2)/2\) to obtain **exactly** the smaller-amplitude experiment. Thus maximal qualified amplitude is Blackwell optimal in this calibrated finite-mode submodel, not only in its variance proxy. This does not compare different p at fixed \(\alpha\).

For the continuous parameter interval, clipping the unbiased estimator and alternatively using zero give worst RMSE at most \(\min\{\Theta,R\sqrt{p}/(\alpha\sqrt n)\}\). Take any n≥1 and \(b=\min\{\Theta,\ R\sqrt p/(4\alpha\sqrt n)\}\). The two laws at signed targets ±b have single-trial affinity
\[
 \rho=1-p+\sqrt{p^2-(\alpha b/R)^2}\quad\text{and}\quad
 1-\rho\le(\alpha b/R)^2/p .
\]
Products give \(n(1-\rho)\le1/16\) and \({\rm TV}(P_+^n,P_-^n)\le\sqrt{1-\rho^{2n}}\le1/\sqrt8\). The equal-prior squared-error Bayes lower is at least \(b^2(1-{\rm TV})\), hence the minimax RMSE is between the displayed upper and \(\sqrt{1-1/\sqrt8}\min\{\Theta,R\sqrt p/(4\alpha\sqrt n)\}\). This is an actual finite-mode paid-summary statistical boundary, not the unknown-phase ordinary-optics obstruction. For the restricted pair \(\theta=\pm b\) one can give the **exact** minimax squared risk without asymptotics: for the two histogram laws P₊, P₋,
\[
 \mathcal R_{\{\pm b\}}^*
 =2b^2\sum_{h:P_+(h)+P_-(h)>0}\frac{P_+(h)P_-(h)}{P_+(h)+P_-(h)} .
\]
The posterior mean attains this equal-prior Bayes risk, and sign-switch symmetry makes its two risks equal. The bound used above follows because \(2P_+P_-/(P_++P_-)\ge\min(P_+,P_-)\). No exact constant is claimed for the full continuous interval.

**If amplitude is actually uncertain, not merely noisy.** If two allowed actual amplitudes are \(\alpha_0\pm e_\alpha\) with \(0<e_\alpha<\alpha_0\) and p common, the worlds \((\alpha_0-e_\alpha,\Theta)\) and \((\alpha_0+e_\alpha,\Theta(\alpha_0-e_\alpha)/(\alpha_0+e_\alpha))\) have the same whole three-mark law, but target gap \(2\Theta e_\alpha/(\alpha_0+e_\alpha)\). They give an irreducible half-gap **only if** those calibration alternatives are actually possible and the rest of the supplied record (including calibration metadata) has a common law or no distinguishing input. An independently informative amplitude-calibration stream can rule out the pair and must be counted; no such lower for a richer common science field is asserted.

## 3. Approximate corner under the same fixed-mass derivative budget

Use the earlier explicit corner \(f(x)=A|x|\) on \([-1,1]\), \(\nu=dx/2\), and its affine base known exactly. Freeze p=1/2 as in the derivative-budget design. If the positive centered smooth row has actual deviation h and decoder coefficient B (use \(B=|c|\), with sign absorbed in h), then \(\|g''\|_\infty\le BL\) for decoded shape \(g=b_{\rm aff}+Bh\). For \(BL\ge4A/3\) and \(B>2A\), the rounded-corner construction with arbitrarily small mollification overhead supplies scalar deterministic bias at most \(U/B^2\) in the closure, \(U=RA^3/(6L^2)\). For finite smooth width choose any independently controlled positive enlargement of U. The actual shot variance is at most \(CB^2/n,\ C=R^2p\), and nominal spectral error e per actual row contributes at most \(ReB\). These are scalar bounds; the two-dimensional cross-covariance version has its previously declared symmetrization norm.

With exact calibration the upper squared certificate \(U^2/B^4+CB^2/n\) is minimized at \(B^6=2nU^2/C\) when this meets the fixed positivity/curvature guards. Thus \(B\asymp n^{1/6}\) and RMSE is \(O(n^{-1/3})\) for this **direct correction**. This leading order cannot improve within the fixed single-row linear method and the declared unrestricted bounded-centroid envelope: the previous dual gives worst absolute bias at least \(4RA^3/(27L^2B^2)\) in the shown large-B regime, while \(m\equiv0,\ Y=\pm R\) fair achieves variance \(CB^2/n\) with zero bias. Both admissible test instances need not be the same, since risk is worst-case. B outside the large-B regime has a positive uniform corner residual from the fixed support-function test. The infimum of the maximum of these two terms has the same \(n^{-1/3}\) RMSE order. This reasoning does not apply if the full ordinary science data are used for nonlinear estimation or if the true source class has smaller conditional centroid freedom. With absolute calibration debit, the conservative sum \(U/B^2+B(R e+\sqrt{C/n})\) suggests \(B\) of order \((R e+\sqrt{C/n})^{-1/3}\) and error of order \((R e+\sqrt{C/n})^{2/3}\) when guards permit; this fixed-error floor is a certificate, not a universal nonidentifiability result.

If p were instead allowed to shrink with B, e.g. \(p=A/B\) with a strict amplitude reserve by a harmless larger constant, the same *upper* can charge \(CB^2/n=O(B/n)\) and yield \(O(n^{-2/5})\) by balancing with \(B^{-4}\) squared bias. This is a different row-mass protocol; require known positive p_n, true rejects and no independently imposed mass floor, and do not compare it as a better rate under the fixed half-mass contract. No matching lower for that relaxed protocol is asserted. The prior exact same-law obstruction for a prescribed finite-dimensional smooth mode bank remains separate: a single compact Airy-adjoint null annihilates that bank and persists even with unlimited exact centroid data; it is not a consequence of this finite-mass noise analysis.

Dependencies: the spectral residual/covariance ledger and the derivative-budget corner/mode-bank donor. No run, apparatus, measured centroid, quantitative astronomy dose, or real read proposal.
