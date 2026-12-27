# Exact arithmetic run receipt — not an optical simulation or theorem proof

Python 3.12.16, recovery checkpoint, 2026-12-23 UTC. Command `python3 -I -B verify_author_algebra.py`; observed exit 0. SHA256 of the executed file: `96e6a11feab434a9f811aa5a0d81f281892534edb25e5401e8440e2cfeaf118e`.

```text
PASS TARGET_SPAN A=NO/YES B=YES/NO DELTAS=1/3,-1/42
PASS PRIVATE4 POSITIVE_COLUMNS=10 SCALAR_RANK=4 TUNED=YES PERTURBED_RESIDUAL=-11/100
PASS RECORDS STATIC=10 PRIVATE=5 ANNOUNCED5=15/11 FULL_LAW9=27/19
```

Three temporary copy negative controls, each exit nonzero and rejected as expected:

- Wrong tuned constant: `REJECT BAD_TUNING AssertionError: tuned L`.
- Odd mask only removes, rather than switches, its cell: `REJECT BAD_ODD_MASK AssertionError: announced masks`.
- Wrong true MISS denominator: `REJECT BAD_MISS AssertionError: input fixture normalization`.

Initial implementation check failed on case B affine identity because the raw rational denominator was not canceled. Replaced the representation-specific check with independent polynomial cross-multiplication against an exact affine formula; final run passes. No optical nodes, no image simulation, no data, no network, no proof of minima or risk. Arithmetic code directly checks effective rank minor and perturbed annihilator as requested in static spec audit. Only the explicitly defined finite rational fixture was tested.
