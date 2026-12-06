# Change 0244 — Reuse Shell native test measurement

Refs #374 (T10), resumed by the maintainer after Drawing acceptance.
Source baseline: dev `e542adb4d2b850b4a1d088b288755646077b2713`.
S110 remains immutable.

## Problem and design impact

In `tests/integration/forge/test_shell_face_references_native.py`, the combined
face attachment/rim variant calls `backend.measure()` in both
`_verify_cuts` and `_verify_rim` without an intervening operation or edit.
The standalone rim test also calls the latter helper, but needs its own
fresh measurement. Reuse the already observed body only within the same
verification state. Retain the standalone path and its fresh measurements,
all independent geometric assertions, both ray picks, ten selector checks,
negative selector checks, every edit and save/reopen state, trace files,
test IDs and verification markers. No production source, API, qualification
scope, or accepted evidence changes.

## Work plan and acceptance

1. Inspect the existing helper calls, native measurement contract and
   current PR ownership. Keep the existing primary gate configuration.
2. Pass the measured body into the rim helper only in the combined case.
   Make the helper obtain its own measurement when no body is supplied.
   Expected: three fewer calls to `backend.measure()` across the combined
   initial, reopened and edited states; no reduction in assertions.
3. Run cheap source checks, then existing native qualification on the
   candidate. Compare collected node identities and the corresponding
   observed trace measurements; check all three Shell cases pass.
   Compare JUnit times and disclose runner variation. Do not claim a
   measured speedup from source inspection alone.
4. Review exact-head evidence and coordinate integration with the next
   modeling milestone. Do not merge this software-changing test PR into
   the already archived S110 or advance the milestone from the test track.

The separate composed-cut-pattern no-op edits are excluded: first establish
whether no-op editing is a distinct contract. No test cases are retired.
