# Pre-run arithmetic specification: rational Airy Hankel confluence for \(m=1,2,3\)

**Status:** Fixed expected outputs written before any implementation or execution. This is a small exact-rational test of coefficient, parity, and unit-flux accounting in the companion proof. It does not integrate an optical field, verify a physical counterpair, test a device, establish a statistical rate, or replace the analytic theorem for all \(m\). Use exact fractions and sparse integer powers only.

## 1. Fixed coefficients, determinant and normalized rows

Use \(w=t^2\), \(U(w,s)=\sum_{j\ge0}c_jw^js^{2j+1}\), \(c_j=(-1)^j{1/2\choose j}/(2j+1)\). Compute this formula independently of the following predeclared expected values:
\[
 (c_0,c_1,c_2,c_3,c_4)=(1,-1/6,-1/40,-1/112,-5/1152).
\]
For each \(m\in\{1,2,3\}\) and \(q=0,\ldots,m\), start from \(s^{m-q}U\) truncated to \(j\le4\), and subtract its terms of \(s\)-degree \(\le m\) exactly. Call the remainder \(V_q\). For \(\varepsilon=0,1\) use \(N_\varepsilon=\#\{q:q\equiv\varepsilon\bmod2\}\), \(C_\varepsilon=(c_{i+k+\varepsilon})_{i,k=0}^{N_\varepsilon-1}\), and the exact normalization
\[
 Z_{\varepsilon,k}
 =w^{-k}\sum_i(C_\varepsilon^{-1})_{ki}w^{-i-\varepsilon}V_{2i+\varepsilon}.
\]
Keep Laurent terms through \(w^1\); verify all negative-power terms cancel identically as polynomials in \(s\). The largest division order in this fixture is three, so terms \(j>4\) cannot affect a checked coefficient.

| \(m\) | \((N_0,N_1)\) | \(\det C_0\) | \(\det C_1\) |
|---:|:---:|---:|---:|
| 1 | (1,1) | \(1\) | \(-1/6\) |
| 2 | (2,1) | \(-19/360\) | \(-1/6\) |
| 3 | (2,2) | \(-19/360\) | \(29/33600\) |

Expected normalized rows written in order of desired leading degree, modulo \(O(w^2)\):

| \(m\) | Rows \((\varepsilon,k)\) | Expected leading polynomial and \(w\)-coefficient |
|---:|---|---|
| 1 | \((0,0),(1,0)\) | \(s^2-\tfrac16 w s^4;\quad s^3+\tfrac3{20}w s^5\) |
| 2 | \((0,0),(1,0),(0,1)\) | \(s^3;\quad s^4+\tfrac3{20}w s^6;\quad s^5+\tfrac{33}{133}w s^7\) |
| 3 | \((0,0),(1,0),(0,1),(1,1)\) | \(s^4;\quad s^5;\quad s^6+\tfrac{33}{133}w s^8;\quad s^7+\tfrac{605}{1044}w s^9\) |

The independent one- and two-row checks for the top \(w\)-coefficients are \(c_2/c_1=3/20\), \((c_3-c_1c_2)/(c_2-c_1^2)=33/133\), and \((c_1c_4-c_2c_3)/(c_1c_3-c_2^2)=605/1044\). Verify that the leading rows along with \(1,s,\ldots,s^m\) have rank \(2m+2\) and give exactly consecutive numerator powers \(0,\ldots,2m+1\).

## 2. Known quadratic correction, independently pinned

For a normalized bookkeeping fixture let \(s\in[1/2,1]\), \(q=2\), \(Q=1+s^m\), \(\eta=Q/2\), so \(q\eta/Q=1\). Numerators \(P_i=s^{i-1}/(4m)\), \(1\le i\le m\), are a legal small positive complement with residual. No image or physical exposure is used. For the top row write \(B(s,w)=s^{2m+1}+\beta_m w s^{2m+3}+\cdots\) and use
\[
 M_m=\int_{1/2}^1s^{2m+1}ds,\qquad I_m=\int_{1/2}^1\beta_m s^{2m+3}ds .
\]
The known additive term in the **second \(t\)-derivative** of the normalized field is \(2I_m\), not \(I_m\); the \(t^2\) coefficient itself uses \(I_m\). Test two purely algebraic unit-flux source jets. With \(\Phi_0(t)=1\) the normalized second derivative is \(2I_m\), so the corrected raw second moment is zero. With \(\Phi_1(t)=1-t^2/2+O(t^4)\) the second derivative is \(2I_m-M_m\), so \(2I_m-F''(0)=M_m\). Both cases use the same known spectral correction.

| \(m\) | \(M_m\) | \(I_m\) | \(\Phi_0\): \(F''(0)\) | \(\Phi_1\): \(F''(0)\) |
|---:|---:|---:|---:|---:|
| 1 | \(15/64\) | \(63/2560\) | \(63/1280\) | \(-237/1280\) |
| 2 | \(21/128\) | \(8415/272384\) | \(8415/136192\) | \(-13929/136192\) |
| 3 | \(255/2048\) | \(41261/712704\) | \(41261/356352\) | \(-3109/356352\) |

Use the exact monomial antiderivative as the independent check of these fixtures, not the same normalization output to define its own acceptance target.

## 3. One strict fixed-menu span test

Use a **separate** legal \(m=2\) target calibration on the same \(s\)-interval: \(Q=1+s^2\), \(P_1=1/8\), \(P_2=s/8\), \(\eta=Q/(8s)\), incident \(\tau=1\), and \(d=(s^2,s^4)\). Thus \(Qa=8s\), \(Qad_1=8s^3\), \(Qad_2=8s^5\). All membership checks are over the numerator coefficient vectors with the same known denominator \(Q\). Expected base numerator rank \(3\); ordinary paired DC rank \(4\) (exactly degrees \(0,\ldots,3\)); ordinary paired DC rank after adjoining \(8s^5\) is \(5\); full normalized rank \(6\) (degrees \(0,\ldots,5\)); full rank after adjoining \(8s^5\) remains \(6\). The three target rows must pass the full span and the last one must fail the same chart's usual DC. This is a row-space check only; equality of the whole ordinary field in the separate physical reduced-transcript counterpair needs the analytic adjoint proof.

**Negative controls.** Substitute \(c_4=+5/1152\) into the coefficient stream before the \(m=3\) row calculation: determinants and leading powers can still pass, but the last \(w s^9\) coefficient becomes \(-1145/1044\), not \(605/1044\), so reject. Separately omit the unit-flux correction on the \(m=1,\Phi_0\) case: interpreting \(-F''(0)\) as the moment returns \(-63/1280\) instead of zero, so reject. The normal acceptance record should distinguish these expected rejections from the unmodified fixture passes.

No code, execution, data, propagation, manuscript change or publication claim in this specification.
