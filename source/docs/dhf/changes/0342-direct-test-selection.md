# Change 0342 — S132: Direct test selection (#734)

Status: active design, 2026-12-09. Maintainer continuation after S131.
CBPF base `60572962901f700b1a7559ec618496e09c523464`;
production SCPF comparison `92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9`.
Coordinate shared code with I014 (#732) and test ownership with I015 (#735).

## Objective and design impact

Replace the active model group registry with direct selection of test
files and directories. Use the existing runner, test collection and
qualification inventory. No new CAD behavior, test registry, workflow,
test runner or test assertion changes. Existing historical snapshots,
readers and report fields remain valid.

SCPF uses `library_tests: all` or paths relative to `cadlib/tests`.
Its configuration validates containment and existence before execution.
CBPF uses pytest, not unittest, and has independent source layers and
a SolidCraft qualification inventory. Adopt the configuration concept,
not the production runner. Do not modify SCPF.

## Configuration

A branch-owned exploratory request, for example:

~~~yaml
schema: 1
branch: issue/734-step0132-test-paths
steps: [step0132]
layers: [backend]
library_tests:
  - integration/backend/solidcraft/test_adapter_box.py
~~~

For this change, path lists narrow the backend layer only; selected
source layers retain their complete scope. Omission or `all` leaves
every selected layer complete. Accept files or directories relative to
`tests/`, including legacy paths still in the qualification inventory.
Normalize separators as in SCPF; reject absolute paths, traversal,
unknown paths, duplicate paths, non-test files, empty directory matches
and requests containing no eligible primary test module. A directory may
contain tests belonging to other scopes; it selects only eligible
primary modules. Resolve each requested path independently before
combining matches. Overlap between a directory and an explicit file
must not execute the same case twice. Resolve symlinks for containment;
reject aliases outside the inventory. No glob or test-node syntax.

Direct subsets are exploratory even when all layers are requested.
Do not add automatic core or smoke cases: the requested path must be
the actual test scope. This is a deliberate change to exploratory
feedback only. Ready and permanent qualification continue to execute
every primary test; Extended and historical full execution are
unchanged. An explicit `all` request is equivalent to omission and
can use the existing complete-draft rules.

## Work plan

1. Reuse the inventory in `qualification.yml` and the test path
   discovery in the verification module. Validate paths before runtime
   setup; test using temporary files without SolidCraft.
2. Connect path selection to the existing branch-owned build request,
   runner and pytest collection hook. Keep full collection and inventory
   equality before deselection. Require at least one collected case
   for every resolved module. Preserve selected/omitted node reporting,
   composition evidence scope and single-worker focused behavior.
3. Explicitly protect canonical Ready selection, primary reuse,
   permanent adoption and publication from partial evidence. Preserve
   existing full report representation; distinguish direct path requests
   from historical group requests. No new receipt format for full runs.
4. Remove the active `model-collections.yml` only after the new route
   passes; retain historical loader and frozen migration references.
   Replace the active registry-completeness test with the existing
   qualification inventory authority. Review Pages source retrieval,
   documentation and any remaining current examples.
5. Refresh after I014 acceptance before final shared-hook integration.
   Review I015 file moves against actual paths; do not rely on basenames
   for request identity. Run cheap source/tooling tests first, then a
   representative direct SolidCraft run and full qualification. Only
   advance the milestone when ready for the agreed acceptance boundary.

## Acceptance

- Exact requested and omitted node identities for direct subsets,
  including overlap, invalid and out-of-scope requests. No implicit
  smoke cases. Invalid requests fail rather than report an empty pass.
- Full primary/Extended module and case inventories preserved; no
  retired module qualifies. Existing historical group tests retain
  their meaning, including fail-closed checks.
- Full Ready and permanent checks independent of exploratory requests;
  partial evidence cannot be reused or published as acceptance.
- Active group registry removed; no additional classification file.
- Record actual source and SolidCraft execution times, failures,
  repeated runs, remaining risks and integration/archiving results.

This design is not a qualification result. Do not merge a partial
implementation or alter another workstream's PR.


## Implementation checkpoint — source feedback

The first draft at 4fd758d1, run 48262053955, passed the independent
build module (318 passed, 2 skipped). Its primary source check rejected
three formatting differences. Applied only the formatter output.
Corrected draft c06b7db4, run 48262245110: source qualification and build
module passed; 318 passed, 2 skipped. The new path validation and
collection tests exercise exact selected/omitted nodes, invalid inputs,
directory overlap, and complete draft/Ready isolation. No SolidCraft
execution in either run.

Remove the active 195-line model group file after this successful cheap
feedback. Keep the existing historical group loader and report fields.
The current completeness authority is qualification.yml and the actual
collected test inventory. Request a direct composition/placement
backend run at the current milestone before changing the milestone
number. Compare against S131 A04's 13 requested cases and 79 additional
automatic core/smoke cases; do not treat summed case durations as wall
time or infer an unmeasured speedup.


## Direct execution and I014 reconciliation

Draft bb317f6c, run 48262620809, passed all eight affected infrastructure
modules and static, unit, source documentation and selected SolidCraft
checks after the active group file was removed. Actual request:
test_native_placement_probe.py and
test_solidcraft_plate_composition_native.py. Three cases passed, 558
deselected, backend elapsed 5.1 s. No implicit smoke cases ran. This
was a valid functional test of direct selection, but those were the
wrong files for the intended comparison with S131 A04.

Read the original S131 run 48251969276 instead of relying on the
group descriptions. It selected 93 passing cases, 468 deselected,
43.1 s backend. The two requested groups map to
test_composite_reference_native.py (five cases, including the new
stepped-box proof) and test_parametric_placement_native.py (nine cases).
The other 79 cases were automatic core/smoke coverage. Correct the
request to these two exact files. Compare actual case identities and
wall time, not an estimate based on JUnit sums.

I014 #732 is merged at 96dbd956. Preserve its 14 regression cases
and the exact group rejection condition. Apply that condition only
inside the historical group branch, where group membership exists;
the direct path branch already checks eligible collected paths. Both
branches share the existing full scope filter. Do not request Ready
acceptance until I014 permanent evidence is green and the integration
boundary with I015 is clear.
