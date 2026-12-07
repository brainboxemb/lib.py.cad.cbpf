# Change 0246 — Reuse Shell native test measurement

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

## Observed qualification (candidate before documentation renumbering)

Focused run 47675114194 passed static, unit and source integration.
Full candidate PR head `dafee3668`, tested merge
`6ba1edaa6b4642d25f2f99080193aef47d57fb82`, run 47675340406,
passed all five gates. Compared actual ZIP artifacts 15996419462
(S110 permanent source `a77105bf`) and 15998941473 (candidate);
both CRC checks passed.

- All 1501 unit, 73 integration and 487 primary native node identities
  and outcomes match. All 567 expanded TEST/VER/case/status relations
  match exactly. Three additional tooling cases belong to the already
  merged documentation navigation base #560; none removed.
- Combined Shell trace: initial measure calls 2 -> 1, reopen/edited
  calls 4 -> 2. Standalone and non-rim paths unchanged. All non-measure
  tool-name sequences match; ray picks, parameter changes and saves
  unchanged. Three Shell cases passed.
- Combined case JUnit time: 9.912 -> 10.241 s. Standalone 8.435 -> 8.438,
  no-rim 8.683 -> 8.895 s. Backend gate 122.475 -> 127.240 s on
  different runners. No wall-time improvement demonstrated.

Change renumbered 0244 -> 0246 to resolve concurrent documentation PR
#565's use of 0244. The test implementation is unchanged. The new
candidate head still requires exact-head qualification; evidence above
is the earlier qualified candidate, not final integration.
