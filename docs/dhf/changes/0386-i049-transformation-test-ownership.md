# Change 0386 — Mirror intent and rotation collaboration tests (I049)

Issue: #874. Infrastructure track #374, P1.

## Reason and design impact

The two flat test modules combine public mirror intent, scripted response rejection and rotation translation through public authored models. Separate the public mirror tests from source collaboration. Rotation tests compare both authored IR and translated plans; retain these combined observations at the source integration boundary rather than replacing their public inputs with neutral IR. No running CAD system is required.

## Ordered work and acceptance

1. Confirm DEV, open PRs and the I048 baseline. Review all 23 collected cases and the five mapped mirror criteria.
2. Move the four public mirror functions to `tests/unit/frontend/test_body_mirror_intent.py`. Move the scripted mirror response and three rotation functions to `tests/integration/source/test_body_transformations.py`. Preserve names, parameter matrices, statements and assertions; adjust only the fixture directory depth and add concrete test descriptions.
3. Set the four public mirror VER owners to `unit.frontend` and the scripted mirror response VER owner to `integration.source`. Retain all IDs and criteria. No new helper or test framework.
4. Review the exact diff and execute cheap draft checks. Compare all eight JUnit sets and verification links after six within-unit and seventeen unit-to-integration path mappings. Expected: 1,544 unit, 324 source integration, 2,934 total. Confirm current DEV and exact merge tree before Ready; verify permanent and Extended evidence.
5. Record observed acceptance in the existing plan. Preserve product source, S136, accepted snapshots, CAD selection and qualification gates. No performance improvement is claimed.

## Qualification checkpoint

Draft 48514975266 passed the source feedback and independent build, verification and Pages jobs. Ready 48519909381 passed on the original base `88dc767a`, but DEV advanced to `e050b5d5` through the independent reader parity PR #869. Its ten changed files do not overlap this package. The prior Ready result cannot authorize integration on the new base. Synchronize only the issue branch and repeat exact-tree qualification; retain the previously observed result as historical feedback.

## Acceptance evidence

PR #875 integrated at `003e37e3`. The [permanent manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a89050a0b0930f0a0659767c3c6d30a236ca9d9f/current/step0136/manifest.json) belongs to DEV `003e37e3`. Ready 48520710635, permanent 48521419303 and Extended 48522173841 passed. Permanent reuse was declined on runner identity mismatch; the fresh run took 193.769 s, including 121.570 s SolidCraft, with 770 CLI launches. The earlier Ready 48519909381 became stale after #869. All eight JUnit sets match the accepted reader baseline `f1ef8b6a` (itself identical in cases and outcomes to I048), after six within-unit and seventeen unit-to-integration mappings: 1,544 unit, 324 integration, 2,934 total. All 360 logical tests, 826 linked outcomes, 253 diagnostic outcomes, model selection, 26 composition records and runtime identities match after the explicit path and composition source SHA normalization.

Inventory: 717 documented and 353 legacy-pending functions in 95 files. Five mirror VER owners follow the moved tests; IDs and criteria are retained. The 120 s target is not met. No product, gate, archive or CAD scope changes.
