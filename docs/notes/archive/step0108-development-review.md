# S108 development history and review (working record)

Status: first primary candidate passed; final acceptance pending. Source:
#522, Change 0227, PR #539.
All times UTC on 2026-12-06 unless noted. Clock intervals are elapsed time,
not measured active engineering work. CI run duration is created-to-updated
unless explicitly identified as a job/test duration.

| Time | Event and evidence |
| --- | --- |
| 09:32 | Explicit drawing creation and unified export approved (#522 comment 7455194413). |
| 09:33–09:38:15 | S106 merge rejected while redundant ready-state CI was running; qualification then green. |
| 09:38:15–10:00:22 | 22m07s avoidable merge follow-up delay, not productive work. |
| 10:05–10:08 | Rename priority; S106 permanent acceptance and archive verified. |
| 10:11 | Test content audit baseline recorded, later parked. |
| 11:39 | Drawing resumed following accepted CBPF S107; publication independent. |
| 12:22 | No functional Drawing code committed yet. |
| 12:23–12:43:40 | First implementation candidate: frontend, IR, backend, export, tests and docs. PR #539. |
| 12:43:47–12:45:15 | Run 47650900866, 88 s elapsed. Lint, format, API preflight, types and architecture passed. Tooling failed: two missing model collection entries. |
| 12:46–12:50 | Maintainer simplified output API: one export, directory, bytes, Design/Drawing. |
| 12:50–13:22 | No new code commit; user had to ask again. No basis to claim active engineering time. |
| 13:24 | Resume actual work: collection mapping, canonical handles, file/memory output and tests. |
| 13:28 | Run 47655126283 stopped at Ruff format (backend.py); no native tests. |
| 13:31 | 6760b9dc applied exact format diff. |
| 13:32 | Run 47655480941: lint, format, preflight, types passed; Stepdown architecture check failed. |
| 13:33 | 2ec78060 moved private export helper below public backend methods. |
| 13:35:46 | Run 47655659442: static, tooling (75.4 s), API and composition contracts passed; unit (8.4 s) failed on embedded standalone tempfile import. No native run. |
| 13:45 | Resume: fix eager filesystem imports in embedded mode; preserve restricted host test and extend it to memory-export rejection. No host ABI expansion. |
| 13:47–13:54:29 | eed5aa40, run 47656985434: first green primary; 421.8 s qualification, 486 native tests, 1491 unit, 72 integration, 350 tooling. |
| 13:54–13:55 | Maintainer noticed excessive duration. Live job-log endpoint returned BlobNotFound until completion; finished log proved serial native execution. |
| 13:59–14:00 | Maintainer flagged recurring wrong module/mode choices. PR comment 7458625743 records root cause and process correction. |
| 14:02 | Final implementation batch: explicit num() picks, native linear/radial/metadata assertions, catalog STL options, embedded export ownership. |

Earlier failed primary runs: 47649836799 (step ownership), 47650068964
(native module registration), 47650310786 (lint), 47650431766 (format),
47650574643 (API evidence link), 47650732291 (format). The agent preview
also initially failed on missing Given/When/Then test descriptions. The earlier independent build job failed on the same collection mapping;
later independent Python module and agent-preview jobs passed.
The separate Shared PR output startup failure is publication-owned.

## Interim review

The native probe #524 proved feasibility, not current CBPF acceptance.
Too many incremental pushes reached CI with avoidable preflight defects;
batch related changes, run cheap validation where available, and review
actual latest-head results before reporting. Do not count CI gaps as
productive work. Native file/bytes output, stale handle rejection and persisted face association
passed at eed5aa40. Artifact 15990573551 contains native evidence; visual
review has not been performed. Final candidate requires its own qualification.

## Execution efficiency and avoidable delays

| Metric | S107 run 47648896041 | S108 run 47656985434 |
| --- | ---: | ---: |
| Tooling tests | 50.4 s | 62.3 s |
| Unit | 6.2 s | 8.2 s |
| Native tests | 101.3 s | 293.6 s |
| Whole qualification | 199.4 s | 421.8 s |
| Native workers | 3 | 1 |

The owning runner is modules/build/src/forge_dev_tools/runner.py. It enables
native_parallel only for primary + qualification + continue-on-error.
The draft auto-focus used build.yml with all layers and fail-fast. This was
an execution-plan mistake, not a measured Drawing performance regression.
192.3 s of the 222.4 s increase (86.5%) was the native stage. Changing only
the failure strategy cannot fix the mode. Do not edit the shared runner:
use focused cheap checks during development and ci.yml for final qualification.

The 12:50–13:22 interval (32 min) had no new commit and no substantiated
active work. The earlier 22m07s delayed S106 merge follow-up is separate
dependency overhead, not S108 engineering time. The 11:39–12:22 interval
had no functional drawing commit; exact active preparation time is unknown.
Repeated user prompts at 13:29, 13:32 and 13:45 show the continuation process
did not operate as agreed. Do not add these intervals to measured work time
or infer continuous work from CI duration.

The initial series of step ownership, native module registration, lint,
format, API evidence and architecture failures should have been caught by
checking the actual owning module and cheap preflight before broad CI.
The embedded tempfile/pathlib error also reflects failure to preserve the
existing standalone/host boundary. The embedded test was kept and extended,
not bypassed. A complete current-head run is required even if an earlier
head was green. Use a single coherent batch, check ownership and expected
runtime, read the effective selection in the run log, review artifacts,
and record exact source/evidence/snapshot IDs before claiming acceptance.

## Remaining acceptance evidence

- Final candidate primary qualification, permanent qualification, archive
  and exact snapshot: pending.
- Actual PDF and PNG visual inspection: pending; file signatures are not
  visual proof.
- Extended Simple MFT #535: deterministic namespace-only fixture adaptation
  implemented; independent native extended result pending.
- Embedded exports remain host-owned, and temporary SC memory save may change
  active filename. No guest filesystem privilege or ABI expansion.
- Consumer migration of SamplePlate and Wall Hook is independent.
