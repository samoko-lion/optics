# Executed finite exact-rational fixture (not optical simulation)

The pre-run specification and independent static receipt were frozen in commit c011d80. Python 3.12.16 standard-library Fraction only; no input files, external datasets, optical field evaluation, propagation, real measurements, device or statistical dose test. Finite fixtures m=1,2,3; not verification of theorem for arbitrary m, physical positivity of the separate whole-law witnesses, or human independent proof reconstruction.

Executed code SHA-256: `429045604d8572c4b164244b3190e2364113cd5067c40b27d78bbbe9f8eac989` (verify_rational_hankel.py).

Commands (run from the repository root):
```sh
python3 -I -B focused_shear/author_arithmetic_check/verify_rational_hankel.py
python3 -I -B focused_shear/author_arithmetic_check/verify_rational_hankel.py --mode flip-c4
python3 -I -B focused_shear/author_arithmetic_check/verify_rational_hankel.py --mode omit-correction
```

Actual unmodified stdout, exit 0:
```text
PASS m=1 det=1,-1/6 rank=4 beta=3/20 M=15/64 I=63/2560 F0=63/1280 F1=-237/1280
PASS m=2 det=-19/360,-1/6 rank=6 beta=33/133 M=21/128 I=8415/272384 F0=8415/136192 F1=-13929/136192
PASS m=3 det=-19/360,29/33600 rank=8 beta=605/1044 M=255/2048 I=41261/712704 F0=41261/356352 F1=-3109/356352
PASS SPAN base/DC/DC+s5/full/full+s5=3/4/5/6/6
```

Actual expected negative control `flip-c4`: exit 1 after m=1 and m=2 pass.
```text
REJECT: normalized row m=3 s^7: {(0, 7): Fraction(1, 1), (1, 9): Fraction(-1145, 1044)} expected {(0, 7): Fraction(1, 1), (1, 9): Fraction(605, 1044)}
```
Actual expected negative control `omit-correction`: exit 1.
```text
REJECT: unit-flux correction m=1: recovered -63/1280, expected 0
```

The source computes the binomial coefficients, parity Hankel determinants/inverses and Laurent row sums independently of the expected spec literals; checks no negative Laurent powers remain, ranks of actual polynomial numerator row vectors, and exact monomial integration of normalized second-derivative correction. The negative controls intentionally change one input or interpretation and must not be reported as failed normal checks. Static independent audit covers the pre-run mathematical constants, not a separate execution or human proof sign-off.
