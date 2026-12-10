# Change 0247 — Reusable Hole native test ownership

Refs #374 (T09/T10), S110 accepted source
`a77105bfe7f81c0ecb9ad80f1365255fe07bf8d1`; working base
`dfc89d118a2f9bffea280d67b688de22d078f67d`.

## Objective and scope

The reusable Hole native family exercises the public authoring chain
and actual geometry, not an isolated neutral adapter. Its two cases
still reside in `tests/native_legacy/test_hole_composition_native.py`
and import private helpers from another test module. Move the family
into the existing Forge integration owner and reuse the already
available case and query fixtures. No new fixture or infrastructure.

The orthogonal-arm case verifies sixteen native holes, one receiver,
direction order, analytic bounds/volume and exact four positions
before and after reopening and eight independent sequential edits.
These edits prove distinct dependencies and are retained. The public
example separately verifies exact IR, two hole positions and volume,
and publishes the existing saved model, screenshot and evidence.

## Ordered work and acceptance

1. Preserve every executable test body assertion, expected value,
   edit, saved artifact and TEST/VER identity. Add specific
   Given/When/Then descriptions. Replace the legacy private imports
   with the existing `native_case` and `native_query` fixtures; use
   `snapshot_examples` for the public example source. Retain the
   original session phases and evidence filenames.
2. Remove only this basename from the legacy list in qualification.yml;
   its primary membership, model collections and scheduling weight
   remain unchanged. Update the two existing verification owner fields
   to `integration.forge`; their IDs, criteria and links remain unchanged.
   No product, gate, scope, step marker or historical
   source/evidence change.
3. Run cheap source gates and native candidate qualification. Compare
   the two collected nodes with the accepted baseline after only the
   declared directory prefix migration. Verify identical TEST/VER
   mappings, same evidence keys and passing native geometry and edits.
4. Integrate with the next compatible modeling milestone, not as a
   software-only merge on archived S110. Do not claim runtime savings
   from this ownership migration.

Status: implementation authorized within the existing T09 program;
candidate qualification pending.
