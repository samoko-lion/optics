# Executed core explicit counterpair formal arithmetic fixture

Pinned design and independent pre-run audit in commit 0c4e011. Python 3.12.16 stdlib Fraction, sparse bivariate polynomials and formal rational functions. No actual optical field propagation, integration of a numerical bump (mass μ is only a formal token), source sampling, numerical positivity certification, data, experimental runs or finite-dose claims. The full physical same-law statement requires the separately audited analytic cutoff-edge and source positivity proofs.

Code SHA-256 `8e7d13f38e82379f2500fea5ef0ef865e7243362c3dd786bdeadc9738849fd66`, `verify_core_counterpair.py`.

Commands from repository root:
```sh
python3 -I -B focused_shear/author_arithmetic_check/verify_core_counterpair.py
python3 -I -B focused_shear/author_arithmetic_check/verify_core_counterpair.py --mode flip-drift
python3 -I -B focused_shear/author_arithmetic_check/verify_core_counterpair.py --mode double-mass
python3 -I -B focused_shear/author_arithmetic_check/verify_core_counterpair.py --mode flip-shift
python3 -I -B focused_shear/author_arithmetic_check/verify_core_counterpair.py --mode violate-tensor-cap
```

Actual ordinary stdout (exit 0):
```text
PASS OPERATOR residual=0 transpose=(x^3-xu,4x^2+u,2x)
PASS SPECTRAL actions=(0,0,-2mu) unit_mass=-2 incident_guard=YES effective_second_difference=-1/42
PASS SPATIAL incident_cross=0 effective_cross_coefficients=-2,2 determinant_cap=3/64 eigen_caps=1/8,3/8
PASS SUPPORT radius=53/180 positive_density_cap=3/(4pi) formal_M>=0
```

Expected negative-control terminal messages observed (each exit 1, preceded by any applicable unchanged checks):
```text
REJECT: interior residual={(0, 1): Fraction(6, 1)}; expected zero
flip-drift exit=1
REJECT: spectral pairing=-4; expected -2
double-mass exit=1
REJECT: effective plus-world 12/e=2; expected -2; constant phase=False
flip-shift exit=1
REJECT: smallest eigenvalue=0; expected at least 1/8
violate-tensor-cap exit=1
```

The test uses formal polynomial differentiations and rational cross-multiplication, exact monomial integration by parts on the stipulated unit translated bump moments (not numerical evaluation), stipulated zero boundary data, and declared symbolic unit mass. (Z>0), (M\ge0), (e=\epsilon/Z\) and the interval constraints remain mathematical assumptions; testing the rational endpoint bounds does not establish actual source positivity numerically. No distributional edge or whole observation-law verification is claimed from this fixture. Static independent review covers expected constants only, not human proof sign-off or independent code execution.
