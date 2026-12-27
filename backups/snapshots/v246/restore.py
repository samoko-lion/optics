from pathlib import Path
import hashlib
import json
import zipfile

base = Path(__file__).resolve().parent
manifest = json.loads((base / "manifest.json").read_text(encoding="utf-8"))
out = base / manifest["archive"]
temp = out.with_suffix(".zip.partial")
total = hashlib.sha256()
count = 0
with temp.open("wb") as f:
    for part in manifest["parts"]:
        b = (base / part["path"]).read_bytes()
        if len(b) != part["size_bytes"] or hashlib.sha256(b).hexdigest() != part["sha256"]:
            raise ValueError("Part integrity check failed: " + part["path"])
        f.write(b)
        total.update(b)
        count += len(b)
if count != manifest["size_bytes"] or total.hexdigest() != manifest["sha256"]:
    raise ValueError("Archive integrity check failed")
with zipfile.ZipFile(temp) as z:
    if z.testzip() is not None or len(z.namelist()) != manifest["zip_entries"]:
        raise ValueError("ZIP integrity or count check failed")
    lines = z.read("SHA256SUMS.txt").decode("utf-8").splitlines()
    if len(lines) != manifest["contents_sha256_entries"]:
        raise ValueError("Internal manifest count mismatch")
    for line in lines:
        h, name = line.split("  ", 1)
        if hashlib.sha256(z.read(name)).hexdigest() != h:
            raise ValueError("Internal member integrity check failed: " + name)
temp.replace(out)
print(f"Verified {count} bytes, {manifest['zip_entries']} entries, SHA256 {total.hexdigest()}")
print(out)
