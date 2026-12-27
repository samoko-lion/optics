# Actual exact connected-target 0–3 arithmetic fixture run

The frozen independently audited source `verify_connected_0_to_3.py` (SHA-256 `14b9c727efecac40a1c34a68a010e7b428c194fb3018b7718b92f64fee72b6e2`, 13,145 bytes, pre-run commit `ded4faac5d073f75cb6e5661b45fa825fe39a799`) was executed on 2026-12-24 SGT. See [spec](CONNECTED_0_TO_3_FIXTURE_SPEC.md), [independent pre-run hand audit](CONNECTED_0_TO_3_FIXTURE_PRERUN_AUDIT.md), [source static audit](CONNECTED_0_TO_3_FIXTURE_SOURCE_STATIC_AUDIT.md). Each run used Python 3.12.16 with `-I -B`, a five-second wall timeout, captured stdout/stderr, and byte/exit equality with the previously frozen expected output; no network, input data or optical operations.

```text
Python 3.12.16
argv [] exit 0 stdout '{"fixed_chart":[5,6,4],"fixture":"connected-0-3-fractions-v1","intrinsic_negative_controls":"PASS","one":[2,3,4,4],"scope":"coefficient-algebra-only","selected":{"l_map_rank":5,"l_normal_rank":1,"q_det":"-10/19","quotient_rank":3,"redesigned":[6,6,7]},"status":"PASS","three":{"design_rank":8,"l_map_rank":6,"q_map_rank":8,"q_normal_rank":2,"q_nullity":1,"quotient_rank":3},"zero":[2,2]}\n' stderr ''
argv ['--negative', 'confluence-sign'] exit 41 stdout '{"check":"fixed_confluent_numerator","fixture":"connected-0-3-fractions-v1","negative":"confluence-sign","status":"EXPECTED_REJECTION"}\n' stderr ''
argv ['--negative', 'redesign-coordinate'] exit 42 stdout '{"check":"redesign_coordinate","fixture":"connected-0-3-fractions-v1","negative":"redesign-coordinate","status":"EXPECTED_REJECTION"}\n' stderr ''
ALL THREE EXACT RECEIPTS MATCH
```

The normal worked example passed all exact rational coefficient/rank and intrinsic controls. Distinct mutated controls returned the predeclared exit 41 and 42. This is **not** a proof of physical positive source counterpairs, general mask classification, a device feasibility test, or a finite-photon/simulation result.
