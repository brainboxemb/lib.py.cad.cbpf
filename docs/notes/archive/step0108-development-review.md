# S108 development history and review (working record)

Status: not accepted. Source: #522, Change 0227, draft PR #539.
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
productive work. Native file/bytes parity, stale handle protection,
actual PDF rendering, dimension association and full qualification
remain unproven for this candidate. Record native artifacts, elapsed
qualification times, exact accepted snapshot, compatibility decisions,
transport limits and final technical/process retrospective before closure.
