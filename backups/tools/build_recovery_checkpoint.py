"""Create an owner-private, checksum-verified recovery ZIP; never claim completeness."""
import hashlib
import pathlib
import subprocess
import sys
import zipfile

PROJECT = pathlib.Path(__file__).resolve().parents[2]
if len(sys.argv) != 4:
    raise SystemExit("usage: build_recovery_checkpoint.py ORIGINAL_INPUT_DIR RECOVERY_BUNDLE OUTPUT_ZIP")
inputs, bundle, output = map(lambda x: pathlib.Path(x).resolve(), sys.argv[1:])
assert not output.exists(), "Choose a fresh local output path; do not replace a saved version before verification."
def git(*args):
    return subprocess.check_output(["git", *args], cwd=PROJECT)
def sha(data):
    return hashlib.sha256(data).hexdigest()
assert not git("status","--porcelain"), "Commit/verify the recovery staging before packaging"
head=git("rev-parse","HEAD").decode().strip()
source_files=[n.decode() for n in git("ls-files","-z").split(b"\0") if n]
originals = {
    "Optics-Progress-2026-12-21.zip":"0dd456f2fe52dda20c9f78deae8dcac8c34fa92aea01b432c96ad4f48f3c24cf",
    "optics-milestone-01.bundle":"a51271d5c27a919a91e928010784f1c5dadcf361ccae182c24e34b4bed01289e",
    "optics-milestone-01.zip":"8953c6f6999bd4853f4745036f99594490452da99e3e971600551cda27522e17",
}
for name,digest in originals.items():
    assert sha((inputs/name).read_bytes())==digest,(name,"original digest changed")
subprocess.run(["git","bundle","verify",str(bundle)],cwd=PROJECT,check=True)
assert head in subprocess.check_output(["git","bundle","list-heads",str(bundle)],cwd=PROJECT).decode()
status=f"""# Optics research recovery checkpoint — NOT complete historical archive

This owner-private checkpoint contains authenticated earlier archives and a
separately maintained, currently clean recovery staging project at {head}.
It is not a recovery of the original latest Git commit, the full original
history, or the original Stage358 archive. See recovery-project/backups/provenance/RECOVERY_LEDGER.md
for recovered/missing groups, evidence thresholds and priorities.

- original-preserved/: three intact earlier saved files, independently hashed.
- recovery-project/: tracked recovery work and original authenticated members
  where available. New reconstructions and inert code explicitly retain their
  own evidence and run status. Original nominal 9/225 five members were hash
  matched and freshly replayed with exact historical stdout; original 5x5
  endpoint solver-free source and exact rational inputs were matched and freshly
  rechecked. These do not reproduce the paid 9/41 proof's missing optical
  intermediates, instrument data, or the entire history. Held and proposed
  computations are inert; do not execute without separate admission.
- recovery-project.bundle: recovery-only Git history, SHA256 {sha(bundle.read_bytes())}.
- SHA256SUMS.txt: checksum of every other member.

Still unrecovered: the 4,051,715 B Stage358 ZIP recording 636 research members
plus manifest; its historical SHA-256 is
8cfa926e81add58881ef3b4dcb2efe0631df5ca41f465bea2e8d2e9593ea784f. The latest
original checkout at 1c8fa5a24e6eaa65c5b8f38be97b49a950889c6c and its bundle,
plus other original program/data/figure/output files not yet reauthenticated,
are unavailable. Newly reconstructed proofs are not old byte identities or new
human sign-off. No verified remote push or physical instrument validation.
"""
with zipfile.ZipFile(output,"w",zipfile.ZIP_DEFLATED) as z:
    z.writestr("ARCHIVE_STATUS.md",status)
    for n in sorted(originals): z.write(inputs/n,"original-preserved/"+n)
    for name in source_files:
        p=PROJECT/name
        assert p.is_file() and not p.is_symlink()
        assert not any(x in {".git",".codex",".aws",".agents"} for x in pathlib.Path(name).parts)
        assert not any(x in {".ssh","id_rsa","id_ed25519"} for x in pathlib.Path(name).parts)
        z.write(p,"recovery-project/"+name)
    z.write(bundle,"recovery-project.bundle")
with zipfile.ZipFile(output,"a",zipfile.ZIP_DEFLATED) as z:
    assert z.testzip() is None
    manifest="".join(f"{sha(z.read(n))}  {n}\n" for n in sorted(z.namelist()))
    z.writestr("SHA256SUMS.txt",manifest)
with zipfile.ZipFile(output) as z:
    assert z.testzip() is None
    lines=z.read("SHA256SUMS.txt").decode().splitlines()
    assert len(lines)==len(z.namelist())-1
    for row in lines:
        checksum,name=row.split("  ",1)
        assert sha(z.read(name))==checksum,(name,"digest mismatch")
    print(f"verified members={len(z.namelist())}; size={output.stat().st_size}; sha256={sha(output.read_bytes())}")
