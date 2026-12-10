# Change 0389 — Profile selection intent and translated point selection (I052)

Issue: #882. Infrastructure track #374, P1.

## Reason and design impact

The flat profile-selection module combines public validation and grid selection with a translated extrusion command. The first requires only the frontend and neutral selection intent. The point command test exercises public sketch authoring and the SolidCraft translator together. Keep the existing independent point coordinates and error expectations at their respective source boundaries.

## Ordered work and acceptance

1. Review DEV, the original and destination modules, formal criteria and live PRs. The I048 unit report contains exactly seven cases in four functions.
2. Add the invalid-point, grid subset/complement and foreign-grid checks to `tests/unit/frontend/test_profile_selection_validation.py` (six cases). Move the point command check to `tests/integration/source/test_profile_selection_source.py` (one case). Preserve every function name, parameter decorator, assertion and model input; add descriptions without introducing helpers.
3. Set VER-PROFSEL-POINT-WIRE owner to integration.source; set VER-PROFSEL-INVALID-POINTS, VER-PROFSEL-GRID-INTENT and VER-PROFSEL-FOREIGN-GRID to unit.frontend. Preserve all IDs, methods and criteria, including the existing seven invalid-grid cases and measured geometry obligations.
4. Review the exact diff, run draft checks and compare the eight full JUnit reports and formal verification links after six within-unit and one unit-to-integration mappings. Confirm the current DEV and exact merge tree before Ready; verify permanent and Extended evidence.
5. Record observed acceptance in the existing plan. No product, CAD selection, runtime, qualification gate, S136 or accepted snapshot changes. The full primary total remains 2,934; no speedup is claimed.
