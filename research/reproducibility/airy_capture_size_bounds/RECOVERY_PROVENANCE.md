# Nominal aperture certificate source recovery

These two Python checker files were recovered from the preserved complete source text and matched byte-for-byte to the previously recorded SHA-256 entries in the original project manifest at a17dc5a. Sizes: 5,271 B and 5,660 B. The separate RECOVERED_SOURCE_SHA256SUMS.txt contains those two verified entries only; it is not a reconstruction of the entire original MANIFEST.sha256.

The recovered code parses as Python, and the original inline rational inputs/weights are present. No checker was executed during this recovery, so historical stdout and numerical validation remain previous verified receipts until reproduced. This is a recovery commit in the separate recovery history, not the original Git commit. Keep exact code bytes unchanged; any new variants must be separately identified. The original PROOF.md, manifest and stdout still require separate identity verification.

Further recovery: PROOF.md, verify_compact.txt and verify_larger.txt now also match their original manifest member SHA-256 digests. MANIFEST.sha256 was reconstructed from the five previously recorded member lines in historical order; its own original blob digest is not independently known. Its reconstructed 429-B SHA-256 is e6d69c5f62b97bb97287d16373cf49b4a6088ea34a27a95aba167df49b07ac87. All five declared member files pass sha256sum -c. This supersedes the earlier statement that their identity was pending. No new run is yet asserted.

Fresh bounded replay on 2026-12-23: both original checkers executed with exit 0, empty stderr, byte-for-byte match to historical stdout. See replay_20261223/README.md and new receipts. No old history restored.
