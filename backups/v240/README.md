# Recovery checkpoint v240

This directory holds the complete byte-preserving copy of the available recovery ZIP for checkpoint v240. The parts are raw binary data, not independent archives. The manifest records every part's size and SHA-256, plus the original archive digest. The ZIP itself contains the saved research tree, recovery Git bundle, preserved originals, and checksums. It does not recreate previously missing historical original bytes.

Run `python restore.py` from this directory with Python 3.8 or later. It checks every part and the final archive, then checks ZIP integrity and the internal file manifest. Output: `Optics-Recovery-Checkpoint.zip`. No research code or simulations are run by this utility.

Keep the repository private.
