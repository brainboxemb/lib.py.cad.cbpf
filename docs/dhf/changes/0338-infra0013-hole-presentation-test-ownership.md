# Change 0338 — I013: hole and body presentation test ownership

Issue #728, parent #374 (T09). Baseline DEV 774730316f230ef054c02b2d1fd5a8a999f092e2; accepted I010 artifact 16258558776. Actual I011 draft 16258940707 and S131 Ready 16260530436 confirm the same 27 passing origin cases.

## Scope and design impact

Move direct frontend Hole validation, receiver identity and body presentation functions from two flat unit files. Preserve all original function names, decorators, parameter values, bodies and assertions; add Given/When/Then descriptions only. Retain the five mixed Hole command-translation functions, two receiver-dependent IR option tests and three presentation command-translation functions in their original files. No product, functional specification, runtime, workflow, selection, archive or modeling step change.

| Old module | New module | Function | Cases |
| --- | --- | --- | ---: |
| test_hole | frontend/test_hole_validation | test_invalid_hole_diameter | 3 |
| test_hole | frontend/test_hole_validation | test_radius_alternatives_and_symbolic_identity | 1 |
| test_hole | frontend/test_hole_validation | test_invalid_radius_alternatives | 7 |
| test_hole | frontend/test_hole_validation | test_hole_application_after_fillet_preserves_exact_receiver | 1 |
| test_hole | frontend/test_hole_validation | test_hole_family_is_owned_by_primitives3d | 1 |
| test_hole | frontend/test_hole_validation | test_extent_contract_across_hole_family | 4 |
| test_presentation | frontend/test_body_presentation_intent | test_invalid_density | 5 |
| test_presentation | frontend/test_body_presentation_intent | test_invalid_appearance | 4 |
| test_presentation | frontend/test_body_presentation_intent | test_repeated_annotation_replaces_only_its_category | 1 |

All modules are below tests/unit. The nine moved TEST declarations refer exclusively to nine VER identities. Correct their owner labels in verification/primitives3d/single-hole.yml (6) and verification/features/presentation.yml (3). Also correct the six existing I010 presentation owner labels (VER-PRES-CONTEXT, VER-PRES-FACTORY, VER-PRES-EXPOSURE, VER-PRES-LINK-INTENT, VER-PRES-INVALID-COMPONENT, VER-PRES-CONFIG-SEAL) in the same presentation file. All 15 labels change from unit.legacy to unit.frontend; exact criteria, methods, IDs and relationships stay unchanged. These six earlier moves already passed permanent qualification; the labels remained stale in S131 Ready. No owner change for the mixed VER-PARAM-SET-IR obligation or the held Tube obligations.

## Ordered acceptance

1. Confirm live DEV and no overlap with I011 #724, I012 #727 or S131 #719. Record this change before implementation and coordinate verification file ownership.
2. Compare all 19 original function blocks, ignoring only the new descriptions and formatter-required spacing. Run cheap source qualification and compare the 27 node mappings, complete source outcomes, all TEST/VER relationships, and exactly 15 owner-only verification changes. On I010 baseline: 1,050 functions, 522 to 531 documented, 528 to 519 legacy-pending.
3. Preserve independent draft evidence. After accepted S131, combine independent disjoint I011, I012 and I013 payloads under an explicitly recorded consolidation change if possible, with one full Ready and evidence comparison rather than three full qualifications. Expected combined delta on the same baseline: 35 functions / 76 cases and 28 exclusive VER owner corrections. If DEV changes, compare to its own accepted evidence.
4. Existing governed merge only on exact current DEV, then permanent current evidence, Extended, agent and website publication. Preserve historical snapshots. Record actual performance, failures, iteration and remaining risks. No new gate.
