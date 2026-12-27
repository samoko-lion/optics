# Proposed single-file arithmetic checker | not implemented or run

**Intent.** One small stdlib-only `verify_author_algebra.py` (no inputs, seed, external files, images, numerical solvers, or network). Use `fractions.Fraction` and coefficient vectors in ascending degree. Exit nonzero and name the first failed exact equality; use no tolerance. The three PASS lines below are planned expected output, not a run receipt. This checks reproducible algebra in already audited arguments, not the exact optical theorem, its positivity/support construction, or minima proofs.

## 1. Target and registration: four exact classifications

Use a fixed unit with κ∈[1,2], s=κ⁻¹ and uniform incident law in κ. The two theorem weights are true incident and **pre-optical source, weighted by pre-window throughput**, not capture-conditioned. Put Z=∫ηdν>0; for the throughput target multiply each tested ratio by Z. This preserves affine membership and avoids evaluating logarithms. For v=(1,0), check the following rational-function identities by polynomial multiplication, not just by evaluating sample points. Nonmembership has the exact witness Δf=f(1/2)−2f(3/4)+f(1), which vanishes for every affine f.

| Fixed optical model | Target | (a, ad₁, ad₂); throughput row scaled by Z | Δ triple | Expected criterion |
|---|---|---|---|---|
| A: η=s, d=0 | incident | (1/s, 0, 0) | (1/3, 0, 0) | NO, fails weight |
| A | throughput | (1, 0, 0) | (0, 0, 0) | YES by exact affine formulas |
| B: η=1/(1+s), d=(s/(1+s),0) | incident | (1+s, s, 0) | (0, 0, 0) | YES by exact affine formulas |
| B | throughput | (1, s/(1+s), 0) | (0, −1/42, 0) | NO, fails phase row |

Zero Δ is never the sufficiency test by itself. For example, certify the two nonmember triples from samples (2,4/3,1) and (1/3,3/7,1/2), and certify the yes rows as identities over the interval. Exact-law consequences require the separately audited Airy hypotheses; the checker does not synthesize an alias.

## 2. Fixed positive private code and its tuned hyperplane

Use L=5601/4507 and εc=1/1200 (code contrast, not optical efficiency). For σ=±1 and k∈{0,1,2,3,r}, generate v_j=σ^(j mod 2)(24·1[k=j]−2). Then f₁=v₀+v₁, f₂=v₁+v₂, f₃=v₃−Lv₀, f₄=−f₁−f₂−f₃. Q_{ik}=1/4+εc f_i for the ten signed columns. For all columns check column sum 1 and strict (1/8,3/8); additionally exact minimum (262−2L)/1200 at (output 4, σ=+, k=1) and maximum (346−2L)/1200 at (output 4, σ=−, k=1). Anchors for the f vectors at those columns: (20,20,−2+2L,−38−2L) and (−24,−24,2+2L,46−2L). No clipping.

With D=(1+s²)², use the five original conditional-HIT numerator polynomials H_j^σ=D/12+σ^(j mod 2)s^j/24 for j=0,…,3 and H_r^σ=D−∑H_j^σ. Identity for **both signs separately**: ∑_k v_j(σ,k)H_k^σ=s^j. Thus the four Q-averaged numerator rows at each sign are D/4+εc p_i, where p=(1+s,s+s²,s³−L,−[(1−L)+2s+s²+s³]). Sum to D; signs match exactly despite unequal channel columns. For p₁,p₂,p₃,D, rows in that order and columns for degrees 1,2,3,4, determinant = +1. Check ℓ=(1,−1,1,L,−3) annihilates those four polynomials; the rank certificate makes the row space exactly ker ℓ.

From (α₁,α₂,α₃)=(−1/6,−1/40,−1/112), independently form a=−α₂/α₁=−3/20, β=α₃−α₂²/α₁=−29/5600, γ=α₂−α₁²=−19/360, δ=α₃−α₁α₂=−11/840 and b=−δ/γ=−33/133. Check L=[3(a+α₁)−b]/(a+b+α₁), and the calibrated hyperplane relation at u=1: (ℓ₁,ℓ₂,ℓ₄)=(−u,u²,−1−2u²), b u⁴+(a+b+α₁)uℓ₃=(a+α₁)(1+2u²). Check Dd₁=s²+2s⁴+s⁶ and Dd₂=s⁴+2s⁶+s⁸ for the distinct chart shift d=(s²,s⁴); do not test these using model B's shift.

**Off-locus control.** Transfer εc v₀/10 from private output 4 to 1 per original column (sign of transfer follows v₀; no hidden variable). Check positivity and column sums again, unchanged effective sign equality, p₁→1+s+1/10, and normalized annihilator ℓ′=(1,−11/10,11/10,L,−16/5). Four-row rank stays 4. Expected necessary-locus residual ℓ′₂−(ℓ′₁)²=−11/100. This checks exact departure from the tuned calibration conditions, not a generated optical witness, a numerical tolerance, or unknown-drift risk.

## 3. One actual categorical outcome per incident: accounting fixture

A bookkeeping-only probability vector, not a modeled attainable optical scene: original five HIT entries (+)=(1,2,3,4,5)/100 and (−)=(6,7,8,10,9)/100 in (0,1,2,3,r) order; MISS=45/100. For all protocols check total HIT=55/100 and true MISS=45/100.

- **Fixed deterministic 9:** leave the eight signed named-port cells unchanged and combine the two residual cells to 14/100. There are 9 HIT + 1 MISS = 10 symbols, no setting. Tests count the achieved partition, not its general lower bound.
- **Fixed private 4:** apply Q only to the HIT vector; one of four outputs, original sign/cell and coin unavailable, unchanged MISS, no setting. Expected output vector is (55/400)·(1,1,1,1)+ (−12,84,−94−58L,22+58L)/120000. There are 4 HIT + 1 MISS = 5 symbols.
- **Five announced binary masks:** all plus; switch the selected sign at O₁ alone (remove (+,1) and add (−,1), not just remove); switch at O₃ alone; both signs at E₀; both at E₂. First-group mass numerator (15,20,21,7,11)/100 and complementary HIT (40,35,34,48,44)/100 at each setting. For the fixture only, announce each with probability 1/5. Expected joint numerators over 500 are those two arrays and MISS=(45,45,45,45,45) when logged per setting, or a single pooled 225/500. Preserve 10 joint HIT + 5 logged MISS = 15, or 10 + 1 pooled = 11 with known setting allocation, never “two total outputs”. At a fixed setting only the two HIT outcomes and MISS exist. Nine distinct singleton binary settings as a separate full-law **sufficient** design have 18 joint HIT, total 27 logged or 19 pooled; simple alphabet counting is not proof of any minimum or hardware cost.

Proposed exact stdout on all passes:
```text
PASS TARGET_SPAN A=NO/YES B=YES/NO DELTAS=1/3,-1/42
PASS PRIVATE4 POSITIVE_COLUMNS=10 SCALAR_RANK=4 TUNED=YES PERTURBED_RESIDUAL=-11/100
PASS RECORDS STATIC=10 PRIVATE=5 ANNOUNCED5=15/11 FULL_LAW9=27/19
```
Human anti-tautology review: construct Q from original cells, compute effective spectral rows and fixture counts independently of their expected vectors; do not define those outputs using their expected values. A wrong calibration L or residual complement, a mask that merely removes an odd cell, or a MISS normalizer conditional on HIT must fail at least one check. Do not include optical propagation, confidence bounds, simulated images, continuous transforms, proof of sharp thresholds, or IO other than planned stdout.


Historical planned output; actual separate run receipt now recorded.
