# Change 0390 — Presentation, drawing and exploded-view test ownership (I053)

Issue: #885. Infrastructure track #374, P1.

## Reason and design impact

Four legacy unit modules contain public authoring and command translation,
source loading and validation, engine coordination with a controlled backend,
and direct backend command suppression. Assign these tests to the boundaries
they already exercise. No changes to product behavior or measured geometry.

## Ordered work and acceptance

1. Confirm current DEV, live PR ownership and the existing JUnit identities.
   The I048 accepted inventory contains sixteen cases in these four modules.
2. Consolidate the three body and two component presentation translation
   cases in `tests/integration/source/test_presentation_translation.py`.
   Keep all five TEST/VER IDs, and change their five verification owners to
   `integration.source`. Retain methods and criteria.
3. Move the drawing action case and its controlled backend to
   `tests/unit/engine/test_drawing_actions.py`. Move the nine authored
   exploded-view cases to `tests/integration/source/test_exploded_view_source.py`
   and the direct empty-view command guard to
   `tests/unit/backend/test_exploded_view_commands.py`.
   Keep exact source strings, parameter suffixes, assertions, order,
   alias checks and existing expected commands; add concrete test descriptions.
4. Review the diff for preserved executable statements and verify the full
   primary JUnit inventory: fourteen unit-to-source-integration and two
   within-unit mappings. All other case identities, outcomes, linked
   verification results, CAD selection and composition evidence must agree.
5. Run cheap draft feedback and qualify on the exact current DEV base before
   owner-policy integration. Verify permanent and Extended evidence and
   record results in the existing plan. Coordinate with I052 and the reader
   work; do not modify their files or advance S136.

No new helper, gate, runtime test or performance claim. The existing
measured exploded-view verification remains with its current owner.
