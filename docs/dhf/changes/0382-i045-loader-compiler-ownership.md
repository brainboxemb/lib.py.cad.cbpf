# Change 0382 — Loader and compiler test ownership (I045)

Issue: #858. Infrastructure track #374, P1.

## Reason and design impact

The file loader and memory compiler tests exercise multiple collaborating source owners: model compilation, public loading, frontend authoring, IR, diagnostics and Python import isolation. Their checks require no CAD runtime. Keep the two existing responsibilities separate and use the established source integration owner. No product or test infrastructure changes are needed.

## Ordered work and acceptance

1. Review the current source, exact I043 collection and concurrent PRs. The two modules have 21 loader cases and 27 memory compiler cases.
2. Move each module to `tests/integration/source/`. Preserve the test functions, fixtures, parameter matrices and assertions; adjust only the examples directory path for the extra nesting level. Add meaningful Given/When/Then descriptions without changing diagnostic strings.
3. Compare the old and new executable test statements, run the existing cheap checks, then qualify all five layers on the current DEV base.
4. Compare the complete case and outcome inventories, allowing only the 48 documented path and layer changes. Integrate through the owner merge policy and verify permanent evidence.

Component-root migrations are separate because the modeling track is reviewing component ownership. No change to CAD selection, test gates, S136 or accepted snapshots. No speed improvement is claimed.

## Candidate feedback

I043 evidence confirms the exact 48 cases. The original source and relocated modules match after removing descriptions and normalizing the examples root. The first draft failed only Ruff formatting (a blank line before the local warning-sink class); the corrected draft passed. Ready run 48502446719 passed all five layers on the former DEV base `44f3991c`, but DEV has since integrated I044 at `dcd862e5`. That successful run is not fresh acceptance evidence for the current base. Requalify the current merge tree before requesting integration. Do not waive the base or tree check.

## Accepted result — 2026-12-10

PR #859 was synchronized to current DEV `dcd862e5`. The stale-base Ready run was not used for acceptance. A subsequent classifier run 48503212184 correctly rejected an outdated event base/head; the issue branch was synchronized without force, using the verified merge tree. Fresh Ready 48503379939 qualified merge tree `e951a3b3` on issue head `8170a5e8` and current DEV base. The owner policy integrated at `ef575ea88cc1542b935e40bce30573b708fc0e26`. Permanent run 48504138767 passed with validated adoption of the exact execution tree, zero test executions and 27.998 s validation.

The [full manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1c832372fb9d21212131763fd4456e6ec8fb691f/current/step0136/manifest.json) records 223.496 s total, 146.893 s for SolidCraft and 770 CLI launches. The [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1c832372fb9d21212131763fd4456e6ec8fb691f/current/step0136/adoption.json) binds it to accepted DEV. All eight JUnit sets match I044 after exactly 48 unit-to-source-integration identity mappings: 1,602 unit, 266 integration, 544 SolidCraft, 512 tooling, seven static and three API/documentation cases; 2,934 passed. The review inventory contains 1,070 functions, 672 documented and 398 pending in 102 files. Unit-only line coverage is 82.80% (11,682/14,109); the complete test inventory and assertions are preserved. S136 remains at snapshot `889dc2fc`.

The first Ready run on the outdated base was avoidable. Verify the current DEV SHA, PR base/head and merge tree before marking Ready. Neither the stale run nor adoption validation represents a performance improvement. Extended run 48504389886 was requested for the integrated source.
