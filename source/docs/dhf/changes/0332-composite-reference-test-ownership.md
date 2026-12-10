# Change 0332 — Composite reference test ownership

Status: draft T09 migration under approved program #374. Base DEV dded55b95c006d2ec6273924a5209269c0935e43. Independent of #621 and residual advisory #715; integration after the current S130 boundary. No functional step advancement.

## Objective and scope

Move the four existing composite TOP tests from native_legacy into integration/forge because they author public models and exercise the complete Forge-to-native chain. The I008 Bolted Flange evidence remains a library composition regression, not catalog product acceptance. Keep all four tests in primary. The three explicitly referenced composition nodes receive only the reviewed module-path mapping. Retain the ambiguous equal-height diagnostic as well.

Use existing native_case and native_query fixtures in place of the identical legacy _runtime and _query helpers. Inline the existing parameter-table read and cycle assertion in the existing verification helper; no new shared abstraction. Preserve the Forge open/close/reopen lifecycle, original fixture data, ray batching, all geometry expectations and saved artifacts. Add concise Given/When/Then descriptions. Adjust the relative fixture directory for the move. Remove only the module's legacy declaration from qualification.yml; the primary basename, collection membership and scheduler weight remain unchanged. No TEST/VER IDs, modeling source, runtime, new gate, workflow or Extended changes.

## Acceptance

1. Confirm no shared path overlap with active modeling and other test slices. Preserve exact existing fixture data and three composition references, with a path-only mapping. No cross-test helper imports after the move.
2. Run focused composite-reference + core/primary-smoke. Compare each actual geometry/parameter edit, view.pick vector, save/reopen and evidence path to accepted I008 and #621 evidence. Preserve four passing nodes, no scope reduction; new documentation records replace four legacy-pending records.
3. Restore the inherited build.yml request. Compare exact full JUnit inventory and outcomes after the four-node mapping, all composition cases/links, TEST/VER records and native evidence. Coordinate the exact-base integration only after earlier independent slices are accepted or deliberately parked.
4. Use existing governed merge and permanent primary, Extended, agent and Pages verification. Retain all immutable history. Record actual performance and limitations; no speedup claimed for a test ownership move.
