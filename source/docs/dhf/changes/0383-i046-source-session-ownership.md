# Change 0383 — Authoring and host session test ownership (I046)

Issue: #861. Infrastructure track #374, P1.

## Reason and design impact

The four remaining flat modules in this package exercise public model loading, CLI composition with trusted host paths, and cooperating Forge, connector and filesystem owners. They do not require a running CAD system. Their established boundary is source integration, not an isolated unit. Retain the distinct module responsibilities and all existing observations. No additional owner category, helper layer, workflow or gate is needed.

## Ordered work and acceptance

1. Review exact I045 evidence and current concurrent PRs: authoring 11 cases, dimensioned constants 11, CLI host 1, logging 7.
2. Move the four modules into `tests/integration/source/`. Correct the examples root only where the directory depth changes. Describe the existing facts using Given/When/Then without changing diagnostic strings, fixtures or assertions.
3. Compare executable source and run the existing cheap checks. Confirm the current DEV SHA, PR base/head and merge tree before Ready.
4. Compare all eight JUnit sets, allowing exactly the thirty documented path/layer moves. Expect 1,572 unit and 296 source integration cases, 2,934 total. Verify permanent and Extended evidence before closing.

Embedded connector and component ownership remain separate because of overlapping development work. Preserve S136, all accepted snapshots, CAD selection and existing product behavior. No speed improvement is claimed.

## Accepted result — 2026-12-10

PR #862 passed draft 48505349336 and full Ready 48505553044 on current DEV `2047b57c`, head `da632141` and tested merge `f9e90d3`. The owner policy integrated at `8952f9b0b1ccae465cdcb830d76b0d00f1205d67`. Permanent qualification 48506244480 and Extended 48506513545 passed. Permanent adoption validated the exact tested source in 27.018 s with zero test executions.

The [full manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bf920a20274355bb132b3044132e5f446794eb18/current/step0136/manifest.json) records 192.341 s total, 122.510 s for SolidCraft and 770 CLI launches. The [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bf920a20274355bb132b3044132e5f446794eb18/current/step0136/adoption.json) binds it to accepted DEV. All eight JUnit sets match I045 after exactly thirty path/layer mappings: 1,572 unit, 296 source integration, 544 SolidCraft, 512 tooling, seven static and three API/documentation cases; 2,934 passed. The review inventory contains 1,070 functions, 686 documented and 384 pending in 98 files. Unit-only line coverage is 81.72% (11,530/14,109 lines). No change to assertions, parameters, gates or model behavior. The full qualification still exceeds 120 s; no controlled speed improvement is demonstrated.
