# Change 0233 — Qualification artifact scope

Actual shared PR claim #540 on 2026-12-06 failed in trusted publisher run
47651039294 with "Unexpected evidence path: lib/cbpf/__init__.py".
The publisher correctly refused non-evidence; the upload action included
the complete build/ directory, including setuptools build/lib output.
No shared evidence or documentation ref changed.

Restrict the existing step-evidence artifact producer to build/summary.json
and build/step*/**. Preserve the existing relative paths consumed by
the trusted collector and candidate preview. Do not relax the archive
allowlist, execute candidate source, or add another artifact/publisher.
Retain existing qualification contents and all actual test assertions.

The infrastructure sync PR #540 carries this producer repair so its next
exact qualification can exercise a real claimed publication without
changing the stable publisher. Verify the actual artifact, owner and
document identities, release the claim, then port the same narrow producer
change to stable main in the reviewed reader-link/cleanup work. No CAD
model, step or frozen evidence change.
