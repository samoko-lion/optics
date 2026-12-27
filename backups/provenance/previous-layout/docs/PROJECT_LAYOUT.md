# Repository layout and complete backups

The default private main branch is the research working directory. Use `focused_shear` for ordinary editable research materials. The proof/source and review indexes are curated reading guides; source basenames are preserved to avoid breaking frozen references. New literature notes go in `focused_shear/literature`; manuscript and source versions remain traceable in Git. Update README and PLAN to reflect substantive changes, rather than accumulating daily logs at the top level.

The `backups/` folder has one purpose: complete recoverable historical checkpoints, with manifest, ordered binary parts and integrity verification. Never delete previous backup versions or rewrite history. The latest independently restored checkpoint is linked in [backups/README.md](../backups/README.md). The prior root README and PLAN are retained byte-for-byte in [history/](history/README.md).

The full preserved working source tree and both earlier ZIP snapshots are directly browsable via the [thematic catalog](../focused_shear/catalog/README.md), preserving their canonical paths. The separately retained full archive also includes the original ZIP bytes and recoverable Git history. Some older original artifacts are missing and cannot be represented as original bytes. The complete ZIP preserves all currently available recovery materials and their identity labels. Ordinary Git files are directly readable in the repository; the ZIP remains independently available in the private Library.

