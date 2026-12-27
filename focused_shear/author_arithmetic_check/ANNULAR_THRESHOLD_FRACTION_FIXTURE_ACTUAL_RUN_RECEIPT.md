# Actual exact annular threshold Fraction fixture receipt

The frozen standard-library-only `verify_annular_threshold_fraction.py` has exact source bytes 8,558, SHA-256 `fef320cbf86ab0c7b6a880fc83e561ab83cb10673395697353d04854d22f5fcb`, commit `91e86c3fbcd2445c00e9b93d1062a392b09693b9` before execution. See [frozen spec/source](ANNULAR_THRESHOLD_FRACTION_FIXTURE_FROZEN_SPEC_AND_SOURCE.md) and [independent pre-run audit](ANNULAR_THRESHOLD_FRACTION_FIXTURE_INDEPENDENT_PRERUN_AUDIT.md). On 2026-12-24 SGT each process was executed using Python 3.12.16, isolated mode -I -B, 5-second wall timeout, captured actual exit/stdout/stderr and compared bytes to frozen receipts. No optical propagation, measured data, PSF evaluation, root evaluation, or network operation.

```text
Python 3.12.16
argv [] exit 0 stdout 'ANNULAR_GEOMETRY PASS margins=-1/4,0,1/2 quarter_collar=1/12\nANNULAR_VECTOR_DC PASS basis=-288/25 det=124416/3125 cleared=2373046875/2097152\nANNULAR_TOUCH_DC PASS A0=-8 B0=24 BU=-144 BL=432 cubic=576 pi_derivative_rows=9/2,9\nANNULAR_COMPENSATION PASS m=1,2,3 marker=1/10 X=1/10 X-D=-1/9\nPASS exact rational coefficient and geometry fixture only\n' stderr ''
argv ['--mutate-touch-as-disjoint'] exit 41 stdout '' stderr 'FAIL GEOMETRY: strict support classification\n'
argv ['--mutate-target-jacobian'] exit 42 stdout '' stderr 'FAIL VECTOR_DC: derivative-jet determinant\n'
argv ['--mutate-touch-flux'] exit 43 stdout '' stderr 'FAIL TOUCH_DC: endpoint flux\n'
argv ['--mutate-binomial-sign'] exit 44 stdout '' stderr 'FAIL COMPENSATION: lower polynomial coefficients\n'
ALL FIVE EXACT RECEIPTS MATCH
```

The exact normal geometry, six-row Fraction determinant/cleared pairing, touching DC endpoint flux/derivative coefficients, and m=1,2,3 compensation algebra passed. Purposeful geometry equality, target Jacobian, endpoint flux, binomial sign mutants rejected exactly at distinct exits 41,42,43,44. This checks finite coefficient identities only and is neither a full proof of optical-law equality nor positivity/physical cutoff edge regularity/covariance pullback/count bounds.
