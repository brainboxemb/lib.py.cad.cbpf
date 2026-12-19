# Step0108 — Native drawing and unified export: completion review

**Accepted 2026-12-06.** Issue [#522](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/522),
[Change 0227](../../changes/0227-native-drawing.md), [PR #539](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/539).
This retrospective was written after the permanent qualification, archive and
extended qualification succeeded. Times below are UTC, not Amsterdam local time.
Elapsed clock time, CI execution and active engineering time are different measures.

## 1. Objective and delivered contract

Restore production drawing parity within the independent CBPF architecture.
The final design owns immutable neutral drawing intent referencing exact
root occurrences; reusable component definitions do not own drawing layout.
Geometry execution does not create drawings or write outputs. Explicit
create_drawing/create_drawings and inspect_drawing use observed native
identities in the existing SolidCraft session. Canonical Design and Drawing
handles drive one synchronous export interface; foreign/stale handles and
incompatible formats are rejected. Directory selection, absolute file Path
return and in-memory bytes are supported for the standalone backend.
Design formats: SC, STEP, STL, PNG. Drawing formats: PDF, PNG.
STL quality and chord_mm are mutually exclusive options.
Legacy save/screenshot and ExecutionResult entry points remain compatible.

The pinned production baseline is
brainboxemb/lib.py.solidcraft.forge@538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
Reuse the existing frontend/IR/backend boundaries, observed occurrence
mapping, transport, native command adapter, test fixtures and qualification
runner. No new CAD process per drawing or shared CI redesign.
Explicit num() resolves initial model-space picks rather than implicit
production conversion; saved native association remains editable.
The public and richer technical examples were verified with actual exports,
not inferred from a recording backend alone.

## 2. Chronology

| UTC | Observed event |
| --- | --- |
| 09:32 | Maintainer approves explicit drawing creation and unified export (#522 comment 7455194413). |
| 09:33–09:38:15 | Previous S106 merge rejected during redundant ready-state CI; qualification later green. |
| 09:38:15–10:00:22 | 22m07s avoidable S106 merge follow-up delay; not S108 productive work. |
| 10:05–10:08 | Maintainer changes priority to CBPF rename; S106 acceptance verified. |
| 10:11 | Test audit baseline recorded, subsequently parked. |
| 11:39 | Drawing resumes after S107; separate publication workstream. |
| 12:22 | No functional Drawing code committed yet. |
| 12:23–12:43:40 | First implementation candidate: frontend, IR, backend, export, tests and docs; PR #539. |
| 12:43:47–12:45:15 | Qualification fails at model collection registration. |
| 12:46–12:50 | Maintainer simplifies output contract to one export, directory, bytes and canonical handles. |
| 12:50–13:22 | No new code commit or substantiated active work; user has to request continuation again. |
| 13:24–13:35:50 | Implement revised export and collection mapping; lint, format, Stepdown and embedded import failures. |
| 13:45–13:47 | Restore embedded import boundary; extend restricted host test; candidate eed5aa40. |
| 13:47:04–13:54:31 | First green primary candidate, but native tests run serially. |
| 13:54–14:00 | Maintainer detects excessive CI duration and wrong module/mode selection; diagnose completed logs, record correction. |
| 14:02–14:05:35 | Add linear/radial/metadata assertions, explicit num() picks, STL options and embedded export ownership. |
| 14:05:40–14:06:05 | Cheap qualification fails Ruff format; independent modules and agent preview pass. |
| 14:06–14:18 | No subsequent code commit; visual review identifies title-block overlap; user repeats request to finish and defer review document. |
| 14:19:46–14:21:49 | Correct exact format diff and explicit example layout; cheap layers pass (84.7 s). |
| 14:22:43–14:22:56 | Refresh onto current dev, preserve chronology in PR, remove premature working review; ready transition supersedes draft run. |
| 14:22:55–14:28:48 | Final primary candidate 5f26a677 passes with three native workers; 306.0 s qualification. |
| 14:28–14:30:59 | Review actual PDF/PNG and dimension evidence; owner-authorized merge succeeds. |
| 14:31:12–14:37:57 | Permanent dev qualification, evidence publication, archive and agent projection succeed. |
| 14:37:08 | Exact immutable snapshot tag published, source/tree verified. |
| 14:36:48–14:39:17 | Independent extended qualification passes, including adapted Simple MFT fixture. |
| After 14:39:17 | Final review and Markdown-only DHF cleanup; no modification of accepted snapshot. |

Elapsed from 09:32 approval to archive: 5h05m08s; from 11:39 resumption:
3h58m08s. Neither is active engineering time. The 32-minute gap after the
export decision and the roughly 43-minute interval from resumption until
12:22 lack substantiated productive implementation time; the former includes
a confirmed absence of new code commits, the latter no functional drawing
commit. The 14:06–14:18 gap also had no code commit, but included visual
review and documentation discussion; its active duration is unknown.
Repeated requests at 13:29, 13:32, 13:45 and 14:18 show inadequate autonomous
follow-through. The earlier rename pause was explicitly requested and is
not an implementation failure. No claim of uninterrupted 30-minute blocks
or work between active sessions is justified.

## 3. Qualification attempts and failures

The table uses Actions created-to-updated wall time, not measured Python
test runtime. These are all observed Step qualification runs on the S108 PR
branch through acceptance; independently triggered module/Pages jobs are
not added to these totals.

| Run | Candidate | Wall s | Result / cause |
| --- | --- | ---: | --- |
| 47649836799 | 9f5cca6b | 24 | Failed: step ownership |
| 47650068964 | e0170d95 | 17 | Failed: native module registration |
| 47650310786 | e9b79166 | 30 | Failed: lint |
| 47650431766 | 577123e3 | 24 | Failed: format |
| 47650574643 | 27db856c | 22 | Failed: API evidence link |
| 47650732291 | 09406e3a | 21 | Failed: format |
| 47650900866 | 1a528a58 | 88 | Failed: collection map |
| 47655005538 | ee5e245f | 29 | Failed: lint |
| 47655126283 | 3b21c68d | 22 | Failed: format |
| 47655480941 | 6760b9dc | 53 | Failed: private helper before public methods |
| 47655659442 | 2ec78060 | 151 | Failed: standalone embedded tempfile import |
| 47656985434 | eed5aa40 | 447 | Passed: full suite in wrong (serial focused) mode |
| 47658777689 | bdf47952 | 25 | Failed: format |
| 47660182288 | 1a2b2a40 | 123 | Passed: cheap feedback only |
| 47660482376 | 5f26a677 | 29 | Cancelled: superseded by ready event |
| 47660501533 | 5f26a677 | 353 | Passed: exact final primary |

12 failed runs, 3 successful runs and 1 cancellation. Failed-run wall time
506 s (8m26s); this sum is not engineering labor or necessarily critical
path time. Initial agent preview also failed on missing Given/When/Then
descriptions; separate publication startup failure was publication-owned.
The owner-authorized merge was not bypassed.

## 4. Measured execution efficiency

| Check | S107 primary 47648896041 | S108 serial 47656985434 | S108 final PR 47660501533 | S108 permanent 47661322825 |
| --- | ---: | ---: | ---: | ---: |
| Tooling | 50.4 s | 62.3 s | 76.5 s | 63.6 s |
| Unit | 6.2 s | 8.2 s | 10.0 s | 8.8 s |
| Integration | 1.3 s | 1.9 s | 2.3 s | 1.9 s |
| Native | 101.3 s | 293.6 s | 161.2 s | 155.1 s |
| Total qualification | 199.4 s | 421.8 s | 306.0 s | 278.4 s |
| Native workers | 3 | 1 | 3 | 3 |

The owning runner selects native_parallel only for primary + qualification
+ continue-on-error. The draft auto-focus route used build.yml with all
layers and fail-fast. That was our avoidable execution-plan error. Changing
only the strategy would not restore the workers. 192.3 s of the 222.4 s
serial-vs-S107 increase (86.5%) was the native stage, but the two revisions
and execution conditions differ; this is not a measured per-feature cost.

The permanent run is still 79.0 s slower than the S107 comparator, with
53.8 s extra native wall time, despite three workers. The two newly added
drawing tests took 2.902 + 1.130 s in the final PR evidence. These small
durations do not explain the complete increase. Different runner loads,
sharding and other intervening changes are possible; no isolated cause has
been established. Do not redesign the test architecture based solely on
these comparisons. Benchmark matched conditions if the increase persists.

During CI, source and parity review, actual artifact inspection, current
base checks and historical dependency discovery were performed. Some
repeated polling occurred without a productive independent package; no
reliable active-time ledger exists. The native/merge/archive dependencies
must complete before acceptance; unrelated consumer, Extended and Pages
work need not prevent approved independent work. The exact current-head
qualification and permanent evidence were required, not disposable retries.

## 5. Final verification and acceptance

| Evidence | Result |
| --- | --- |
| PR primary | [47660501533](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47660501533), 306.0 s |
| Permanent primary | [47661322825](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47661322825), 278.4 s qualification |
| Tooling / architecture | 355 passed, 10 skipped / 5 passed |
| Unit / source integration | 1491 / 72 passed |
| Primary native | 486 passed across 3 workers; 17 excluded from primary |
| Extended | [47661887362](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47661887362), 3 passed, 82.0 s total, 48.7 s native |
| Accepted source | b1e856facff3b642095a4cd9da4a655726977ae4 |
| Primary evidence | e164cf0213a66e4d345233658ca739d977908768 on build/dev |
| Immutable snapshot | [snapshot/step0108](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0108), 8beff0135fb974eee4f703e04dda42900caee83e |
| Exact shared Git tree | 4558151cf29d6069c58c474b27f773b04ece3426 |

Artifact [15993470154](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47660501533/artifacts/15993470154)
was downloaded and inspected before merge. Three A4 landscape single-page
PDFs and corresponding 1684×1191 PNGs were reviewed; explicit layout removed
the earlier title-block overlap in the public and richer examples. Technical
dimensions 80, 80 and 10 mm were measured, exact=true, status ok. The saved
face dimension follows an 80→60→80 mm parameter edit after reopening.
Native tests also cover notes, title/revision metadata, target isolation,
file/bytes output, stale handles and saved sheet persistence. A visual
review does not constitute a manufacturing-release approval.

## 6. Limitations and independent decisions

- Default native automatic layout can touch the border; the radial label in
  the richer drawing is close to the circle. Explicit example placement was
  corrected, not a general automatic layout algorithm.
- SC memory export can change the active native document filename; do not
  present it as a side-effect-free linked-document snapshot. Embedded export
  is host-owned and unsupported in the guest; no transport/ABI expansion.
  External host changes are not necessarily observed by session generation.
- Initial drawing picks use existing explicit num() rather than implicit
  production conversion. STL options follow catalog needs. These choices
  preserve current ownership without inventing a second public export API.
- Custom templates/new dimension kinds, flat-pattern DXF, unfold/refold and
  separate manufacturing operations remain deferred. Actual SamplePlate and
  Wall Hook consumer adoption is independent; no main release claimed.
- The initial interim review document was premature. It was removed from
  the candidate and the working ledger retained in PR comment
  [7458919538](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/539#issuecomment-7458919538).
  This final document was created only after acceptance, on a separate
  documentation-only branch.

## 7. Improvements for subsequent steps

1. Confirm actual owning module, existing commands, branch, expected
   selection, failure strategy and native worker count before every CI run.
   Use the existing runner, not an invented path or redundant module.
2. Batch related changes; run existing lint/format/type and cheap targeted
   checks before expensive native runs. When local execution is unavailable,
   request cheap CI feedback, then fix all observed defects together.
3. Preserve established import and standalone/host boundaries and the
   Stepdown Rule. Review registration and evidence links alongside tests.
4. Use focused feedback only for the affected development layers. Mark the
   final candidate ready and use ci.yml for full parallel qualification.
   Read the effective plan and final logs, not just status icons.
5. While a dependency runs, perform the next genuinely independent approved
   package. Avoid repeated polling and avoidable gaps; report actual active
   time only if measured. Record working chronology in issue/PR, not a
   speculative final report.
6. Review real drawings and inspect independently expected values before
   merge. On green, verify exact head/base and use the existing merge policy;
   verify permanent evidence and snapshot. Write the final review afterward.
7. For persistent CI regression, compare identical scope and worker count
   with recorded per-test/module durations; preserve all acceptance gates.

**Conclusion:** S108 is accepted on dev with primary and extended evidence
and an immutable matching snapshot. The product objective is met within the
stated scope. Development efficiency was unsatisfactory: repeated cheap
preflight defects, incorrect serial execution, gaps and user follow-ups
were avoidable. The next step should use the existing tools correctly,
rather than treating their availability as proof of effective execution.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S107](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0107/manifest.json) | [S108](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0108/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 190.8 | 277.9 |
| CAD phase (s) | 103.2 | 155.1 |
| CAD cases | 484 | 486 |
| CAD workers | 3 | 3 |
| CLI launches | 744 | 748 |
| Tooling (s) | 41.6 | 63.6 |
| Unit (s) | 6.0 | 8.8 |
| Source integration (s) | 1.4 | 1.9 |

Qualification was 87.1 s longer; CAD was 51.9 s longer. The CAD inventory changes by 2 cases and 4 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_composed_cut_pattern_saved_edits` (28.8 s) and `test_native_composed_seat_on_orthogonal_arms` (22.4 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 484 common cases: 292.5 → 435.9 summed case-seconds; 2 added identities (3.9 s), 0 removed (0.0 s). Median matched-case time ratio 1.41 across 471 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_drawing` (1 cases, 2.8 s); `test_drawing_native` (1 cases, 1.1 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0107/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0108/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
