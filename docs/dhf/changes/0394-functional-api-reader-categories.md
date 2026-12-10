# Change 0394 — Functional API reader categories

Issue #893, maintainer approved 2026-12-10; follow-up to #845/#846.
Reserve this change ID for the documentation workstream.

## Design impact

Function precedes call form. Drawing values and drawing attachment are not
component construction. Move the eight `components.drawing-*` / `components.with-drawing` records (seven drawing definitions and one attachment method) to Drawing. Move `components.material`, `components.with-material` and `body.with-material` to Material. Appearance remains separate from physical material; do not imply that changing color changes mass. Preserve the canonical IDs, API YAML paths, bindings, public signatures, evidence, historical presentation and all old deep links. Use the existing compact reader classification shared by page generation, example links and rendered audits. No MAIN change or product milestone.

## Inventory review

The 184 canonical definitions span body, Booleans, CAD mathematics, components, features, geometry, parameters, planar and solid primitives, Shape2D/named geometry, sketch and transformations. The reader already splits sheet metal and plastics from general features. Drawing and physical material are the immediate incorrect assignments. Potential follow-up: a Presentation category (appearance and exploded views), a drilling category (hole creation/placement), and a Path category (path construction and direction helpers); retain those established routes for now rather than silently reorganize the entire reader. Shape and Shape2D remain receiver-based overview pages, not duplicate definitions. Booleans, geometry, parameters, CAD mathematics, sketch, transformations and general body/features retain their functional roles.

## Ordered work and acceptance

1. Extend the existing reader mapping; preserve legacy source-category anchors and link to the new details. Ensure the root index, cheatsheet, examples and rendered audit use the same classification.
2. Test the actual canonical inventory, new groups, method names, compatibility anchors, candidate/current parity and unchanged historical output; retain all previous usage/contract assertions at the new destinations.
3. Run exact current candidate primary and Pages qualification; inspect the published TEST HTML and verify MAIN/DEV site trees are unchanged by TEST publication. Keep the existing #846 claim so the maintainer can inspect the result. No direct generated-branch edits.

## Component reference naming

Maintainer follow-up: use Component (singular) as the current reference title,
consistent with Shape and Shape2D. Preserve the existing components route and
canonical IDs; the page also covers Assembly and Occurrence, with explicit
receiver names. Historical reader titles remain unchanged.

Maintainer follow-up: use Drawing and Material in the singular as well.
Keep the planned drawings and materials route slugs and canonical IDs.
The preceding Pages and module checks passed, but the primary gate rejected
a variable name reused for two types and two test formatting differences.
Correct these without changing any evidence assertions; rerun qualification.

## Current type labels

The published reader inventory also exposed a mismatch between the Shape2D
navigation label and the Shape 2D page title and named-geometry group.
Align the current labels with the exact public type name, without modifying
canonical category metadata, URLs, historical pages or operation IDs.

## Supporting path elements

Maintainer correction 2026-12-10: Down is not a planar primitive.
The same applies to Up, Left, Right, Start, Close, LineTo, LineBy,
ArcTo and ArcBy. The canonical contracts and bindings establish that
these are constructors of path element values, not independently
usable planar geometry. Keep Path2D itself in Primitives 2D because
it creates a closed profile. Expose the ten helpers in Path elements
under Supporting values and elements, with an explicit reader role
and reciprocal links to Path2D. Keep the constructor form, symbols,
canonical IDs, existing YAML and qualified example evidence unchanged.
Use the existing reader category mapping for all routes and preserve
the old Primitives 2D fragments as compatibility links. Verify current
and TEST parity, the complete index, cheatsheet, specification links
and unchanged history. No product API or MAIN change.
