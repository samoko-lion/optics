# Fresh bounded replay of the authenticated nominal 9/225 certificate, 2026-12-23

Recovered five original member files passed historical SHA verification before
execution. The manifest lines are reconstructed; manifest blob identity remains
unverified. Independent static review found finite standard-library arithmetic,
no network, inputs, paths or subprocesses. Executed one actual serial run each
in an isolated fresh directory, Python 3.12.16, Linux 6.18.64 x86_64, with
assertions enabled and empty stdin. Commands used an equivalent clean envelope:

    timeout -k 5s 180s python3 -I -B <source>/verify_compact_alias.py </dev/null
    timeout -k 5s 180s python3 -I -B <source>/verify_larger_stamp_upper.py </dev/null

A 1.5 GiB virtual-memory limit and 2048-block file-size limit were applied.
Initial wrapper preflight failed because /usr/bin/time was absent (exit 127);
neither checker launched. Corrected the wrapper using bash time and executed
each checker once. No change to scripts, precision, coefficients or model.
Both exited 0; stderr empty; 2.972 and 6.515 seconds respectively. Fresh stdout
bytes exactly equal their historical SHA-256-matched expected files. The
accompanying status, time, stdout and stderr are new replay receipts, not old
Git history. This verifies the nominal ideal exact-law certificate only:
not paid 9/41 finite risk, physical validation or the full archive. Human
review is still unrecorded.
