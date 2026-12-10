# Change 0384 — Installed CLI and example replay verification (I047)

Issue: #864. Infrastructure track #374, P1.

## Reason and design impact

The 944-line legacy source integration module combines installed CLI checks with recorded example replay, extrusion protocol tests and component/occurrence verification. Separate the first two responsibilities under the existing source integration owner. The installed CLI checks exercise the isolated installed package, not an in-process substitute. The replay checks retain the authored connector requests, independently expected identities and existing evidence files. No running CAD system is required for these checks.

## Ordered work and acceptance

1. Review the current source, exact I046 case inventory and overlapping PRs. Record the six installed CLI and five replay functions before changing the source.
2. Extract those functions to `tests/integration/source/test_installed_cli.py` and `tests/integration/source/test_example_replay.py`. Preserve function names, executable statements, evidence paths and expectations; adjust the examples directory depth only. Add meaningful descriptions. Remove only imports no longer needed by each module.
3. Leave the extrusion helpers, extrusion checks and component/occurrence checks unchanged in the original file. Their ownership is a separate review with the modeling and documentation tracks. Do not add a shared helper or new test framework.
4. Compare executable function bodies and exact case identities. Eleven of 47 original cases change path within the same source integration layer; 36 remain. Expect 1,572 unit, 296 integration, 2,934 total cases. Run cheap checks, confirm the current DEV base and qualify all five layers on the exact merge tree.
5. Verify permanent and Extended evidence and record the actual result in the existing plan. Preserve S136, all accepted snapshots, CAD selection and product behavior. No speed improvement is claimed.

## Accepted evidence

PR #865 integrated at `c486ff46`. Draft 48507624567 and Ready 48507802259 passed on the verified merge tree; permanent 48508682980 and Extended 48509324318 passed. [Permanent evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79c6141834ac4e3ce144335051ef6b75ef0073bc/current/step0136/manifest.json) records 156.386 s full primary, 101.352 s backend and 770 CLI launches. Ready summary was 238.6 s. Runner identity mismatch prevented reuse even though both logs show Ubuntu image version 20261129.15.1; the specific mismatch is not established by these logs.

All eight JUnit reports match I046 after exactly eleven within-integration path mappings. The 2,934 cases, 360 logical test records, 826 linked outcomes and 253 diagnostic outcomes are preserved. Inventory: 697 documented and 373 legacy-pending functions. All 73 selected example artifact paths match; nine blobs are identical and five sampled changed execution JSON files differ only in execution_id. No byte-equality claim for the other changed files. The original file is now 539 lines. No CAD behavior or gate change.
