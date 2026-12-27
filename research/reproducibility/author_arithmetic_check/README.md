**Exact arithmetic checks.** With the checker present beside this README, run from this directory with Python 3:

```sh
python3 verify_author_algebra.py
```

Only the standard library is needed. No images, optical kernels, external files, or random seeds are used. The expected successful output is:

```text
PASS TARGET_SPAN A=NO/YES B=YES/NO DELTAS=1/3,-1/42
PASS PRIVATE4 POSITIVE_COLUMNS=10 SCALAR_RANK=4 TUNED=YES PERTURBED_RESIDUAL=-11/100
PASS RECORDS STATIC=10 PRIVATE=5 ANNOUNCED5=15/11 FULL_LAW9=27/19
```

The checker tests exact rational examples of the target span criterion, the fixed private routing code and its tuning condition, and bookkeeping for actual HIT/MISS records. Outcome counts are logical symbols, not reads or saved photons. The pooled-MISS count uses known exogenous setting probabilities with no per-incident setting realization retained for MISS. The nine-setting full-law design is sufficient, not asserted minimal. A PASS is not a replay of optical propagation, a proof of classifier/converse, coding minima, or a test of risk. The separate [symbolic proof checklist](SYMBOLIC_PROOF_TESTS.md) covers the uniform boundary and the affine-weight threshold comparison; those tests are not called by this script. The checker was executed successfully on Python 3.12.16 in the recovery workspace on 2026-12-23 UTC. The [run receipt](RUN_RECEIPT.md) contains observed output and negative-control tests. The separate manual proof tests were not executed.

## Additional exact rational Hankel confluence fixture

[Design specification](RATIONAL_HANKEL_DESIGN_SPEC.md), [independent static pre-run audit](RATIONAL_HANKEL_INDEPENDENT_PRERUN_AUDIT.md), [executed receipt](RATIONAL_HANKEL_RUN_RECEIPT.md) and `verify_rational_hankel.py` compile the finite m=1,2,3 fixture. Four unmodified output lines passed; two expected negative controls were rejected. Only exact arithmetic on tiny matrices/monomials, not real optical propagation, noise simulations or the full theorem. See the receipt for commands and hashes.

## Core explicit counterpair formal arithmetic

[Design](CORE_COUNTERPAIR_DESIGN_SPEC.md), [independent pre-run constants](CORE_COUNTERPAIR_INDEPENDENT_PRERUN_AUDIT.md), [executed receipt](CORE_COUNTERPAIR_RUN_RECEIPT.md) and `verify_core_counterpair.py`. Four normal grouped checks pass; four expected negative controls reject. Symbolic mass only, no bump or optical computation; full-law same-observation proof is separate.
