# Nominal 9/225: author verification and exact-file recovery specification

**Internal research handoff; no new replay or human sign-off.** The five original manifest members from `focused_shear/airy_capture_size_bounds/` at prior pin `a17dc5a604b04ad758a5447a22c34ecaa0053920` are now identified byte-for-byte against its previously recorded SHA-256 entries. This was an integrity comparison of preserved material only. It recovers a standalone mathematical certificate, not the original Git history, a complete optics archive, or instrument evidence. Restore these files only under their original relative names or in a clearly named recovery packet.

## Exact recoverable files

| Relative name in the nominal module | Byte count | Provenance |
|---|---:|---|
| `PROOF.md` | 21,566 | Exact original full proof text, including its two Python fences; already has one terminal LF. |
| `verify_compact_alias.py` | 5,271 | First Python fence's UTF-8 content, no fence markers, **one** final LF. |
| `verify_larger_stamp_upper.py` | 5,660 | Second Python fence's UTF-8 content, no fence markers, **one** final LF. |
| `verify_compact.txt` | 218 | Original expected 3×3 stdout, reproduced verbatim below and SHA-matched; not newly generated output. |
| `verify_larger.txt` | 175 | Original expected 15×15 stdout, reproduced verbatim below and SHA-matched; not newly generated output. |
| `MANIFEST.sha256` | 429 | Reconstructed five-line manifest from the previously read pinned listing; all five child bytes match. The reconstruction digest is `e6d69c5f62b97bb97287d16373cf49b4a6088ea34a27a95aba167df49b07ac87`; an independent original manifest-blob digest was not preserved. |

Reconstructed manifest (two ASCII spaces, original order, LF including after the last line):
~~~text
510fc2e267dcb4c8c32e02272222e5d96d63f08b169bda0127d91c68bca40a3f  PROOF.md
f87d6986bc0aca0dfec0691949b1cdda7a0c447bfa006ec60cecf747904c91dd  verify_compact.txt
db89b6f01fd67bc7b75b05f852369e4acb0e547de3af4fa9f62325d0c2a48d35  verify_compact_alias.py
1abd520338817c8eaef305119b984d42d0708950872536774749075acf85b16f  verify_larger.txt
8ba3ce4405b9dabc0f241bfaf5816cf014c3a705048860820272ab098b2ea8d4  verify_larger_stamp_upper.py
~~~

Archived expected `verify_compact.txt`:
~~~text
3x3 matched capture pi times fraction enclosing endpoints 1.5670114378954656 1.5670114702954656
3x3 exact endpoint shear gap 0.0011752902318451625 correction bound 2.6440273884838367e-05 min weight 0.03476010339611516
~~~

Archived expected `verify_larger.txt`:
~~~text
x and y normalized second-moment adjoint error 3.275179624140467e-07 analytic truncation 4.877217707392715e-11
all equal-native-law shear gaps bounded by 6.86636097606187e-07
~~~

## Analytic contract and certificate inputs

Use pitch units below: \(p=0.10''\), one native square centered at each integer grid coordinate, the source center at the central pixel, and a normalized monochromatic clear circular Airy intensity with dimensionless **radian** cutoff \(pk_c=5\). The intrinsic radial density is nonnegative and unit flux, supported on \(r\le3.5\), with half-light radius in \([0.59,1.40]\). Only aligned \(S(a)=\operatorname{diag}(a,a^{-1})\), \(a\in[51/50,5106/5000]\), \(g(a)=(a^2-1)/(a^2+1)\), is claimed. Photometry is normalized per admitted incident before cropping, not per detected photon. The stipulated nominal model supplies the same exact point projection to both crops, not a paid noisy calibration.

With forward Fourier sign \(\exp(-\mathrm{i}k\cdot x)\), the normalized OTF is \(H(s)=2[\arccos s-s\sqrt{1-s^2}]/\pi\) for \(0\le s\le1\) and zero beyond. For native square \(Q_j\), \(B_j(k)=\int_{Q_j}\exp(\mathrm{i}k\cdot y)\,dy\). The raw per-incident shell probability and rational spectral moments are
\[
 P_j(a,r)=\frac1{(2\pi)^2}\int H(|k|/5)B_j(k)J_0\!\left(r|S(a)k|\right)\,dk,
 \qquad I_n=\int_0^1 H(s)s^{2n+1}ds
 =\frac{C_{n+1}}{(2n+2)4^{n+1}},
\]
where \(C_m\) is Catalan. The checker vector is \(\mathcal K(a,r)=\pi P(a,r)\); the factor \(\pi\) is arithmetic, not an optical gain. A general intrinsic radial source is its radius-law mixture of uniform angular shells. Fixed known incident \(N\) gives retained-cell counts with inferred miss count \(N-\sum_j y_j\). With known Poisson mean \(\lambda>0\), retained counts are independent \(\operatorname{Pois}(\lambda P_j)\); the realized miss count is latent. Equal native probabilities imply equal laws in both models, and those ideal records determine the probabilities. An arbitrary common erasing readout can preserve an alias but need not preserve the upper.

**3×3 existence certificate.** Use 13 uniform discs \(R_i=i/4\) for \(i=2,\ldots,14\) and the four representatives \((0,0),(1,0),(0,1),(1,1)\), with an exact flux row. Disc monomials are
\[
 E[X_1^{2k}X_2^{2\ell}]=
 \frac{R^{2(k+\ell)}(2k)!(2\ell)!}{4^{k+\ell}k!\ell!(k+\ell+1)!}.
\]
The endpoint checker uses the first 54 Bessel terms (indices 0–53), a rational alternating remainder and directed arithmetic. The nominal rational weights are embedded explicitly, including a final exact total-one adjustment at zero-based index 9 and 12 in the two worlds. Use the recorded common smooth inward dilation \(R(1-10^{-10}t)\) with an endpoint-flat density on \(0<t<1\) and a common \(10^{-10}\) unit-flux strictly decreasing smooth floor of radius 3.5. The certificate's per-entry smoothing budget is \(18\times10^{-10}\), and the CDF debit is \(4\times10^{-10}\) before weight-correction allowance. The fixed zero-based correction columns are \((0,2,6,10,12)\). If \(Q_0=B_{\rm mid}^{-1}\), the verified \(\|Q_0\|_\infty\|B-B_{\rm mid}\|_\infty<1\) and residual give an exact solution, not approximate pixel equality; the correction has zero flux sum and preserves positive weights and strict half-light slack. Reflection gives all nine probabilities and normalization gives complement equality. Endpoints attain the entire prior width \(W=76545000/65128593709\); the exact-law minimax RMSE is \(W/2\) at each positive dose in either ideal count law (common-law midpoint lower and constant-midpoint upper). A common downstream record must use the same kernel to preserve this alias.

**15×15 all-profile certificate.** The exact 31 representative integer coefficients at scale \(10^{-10}\) are the inline `weights0` table; they are not refitted. \(\mathcal K_0=\mathcal K(a,0)\) is the exact common point reference. The frozen X row obeys
\[
 \left|w_X^\top[\mathcal K(a,r)-\mathcal K_0]-a^2r^2/2\right|\le e r^2
\]
on \(a\in[1/1.0212,1.0212]\), \(r\in[0,3.5]\), including the continuous divided limit at \(r=0\); transpose pixel coordinates for the Y row and replace \(a\) by \(1/a\). The proof expands each spatial cosine at indices 0–63 and the normalized Bessel difference at indices 1–34, encloses their global analytic remainder, integrates exact spatial and angular moments, clears the positive denominator by multiplying by \(u^{34}\) with \(u=a^2,v=r^2\), and uses outward tensor Bernstein/de Casteljau enclosures on the entire closed rectangle. It is not verification at sampled radii or an optimization claim. Integrating each shell inequality gives errors \(\le eM_2\) in each score, \(M_2=E[r^2]\ge0.59^2/2>0\). The score ratio \(D=(X-Y)/(X+Y)\) is defined by a positive denominator and has ideal \(d(g)=2g/(1+g^2)\); the model bias is \(\le2e(1+0.043)/(1-2e)\), and \(d'(g)>1.99\). Equal model laws have equal \(D\), hence pairwise shear gap \(\le4e(1+0.043)/[(1-2e)1.99]<6.867\times10^{-7}\). This is a **strict upper on an equivalence-class diameter**, not its value, uniqueness or a finite-photon precision bound.

## Reviewer handoff and boundaries

- No external dataset or separately fitted optimizer input is needed for the recovered nominal checkers; all coefficient tables, correction inputs, assertion thresholds and arithmetic are inline. The proof intentionally certifies a family of admissible smooth profiles and an **exact solution** by a verified inverse bound; it does not serialize its final real weights, full simulated observations or an original refit history. Do not fabricate those artifacts. Exact original broader Git history and the historical Stage358 archive still require separate recovery.
- For a future authorized clean replay, verify the reconstructed manifest in the nominal module folder with `sha256sum -c MANIFEST.sha256`; use Python 3.8+ standard library, `python3 -E -B verify_compact_alias.py` and separately `python3 -E -B verify_larger_stamp_upper.py`, with assertions enabled and no data/network. Compare stdout bytes against the two expected receipts. Log human reviewer/date, source hashes, interpreter, commands, results and a separately reasoned check of normalization, analytic remainders, exact pivot, closed-box bounds and inference. No invocation was made for this recovery.
- Held primary context: [Hopkins (1955)](https://doi.org/10.1098/rspa.1955.0158) for the classical pupil OTF; [Lauer (1999)](https://doi.org/10.1086/316319) for full-lattice/dither sampling, not same-pitch finite-field aliasing; [Bernstein (2010)](https://doi.org/10.1111/j.1365-2966.2010.16883.x) for finite-domain information limits. These are precedent, not priority evidence. The recovered calculation is conditional ideal optics and not the separate paid 9/41 finite-dose result, real mask/phase transfer, or a claim about hardware or journals. Human review remains unrecorded; the generated opening remains an internal outline and the pinned COSMOS calibration gate remains HOLD.

Status note: this is a recovery-era specification/assessment, not a newly independent human review. Exact member-hash recovery is distinct from fresh execution and latest original Git history. Rewritten analytic text remains subject to separate review.
