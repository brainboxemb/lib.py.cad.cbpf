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
