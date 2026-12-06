---
title: "Verification matrix"
---

# Verification matrix

Snapshot: **step0094**

Qualified source: `20199281e7d68dc9833647116fd748861955ae89`

Qualification: **passed**

A declaration is not proof of completeness or assertion adequacy.
Counts are concrete pytest cases, not unique logical tests or requirements.
Cases linked to multiple verification IDs appear in multiple rows.

| Verification | Verifies | Family | Logical tests | Observed cases |
| --- | --- | --- | --- | --- |
| VER-CONFIG-FRONTEND-IDENTITY | SPEC-CONFIG-FINAL-OWNER, body.configure | [Model configurations and feature suppression](../features/configuration/#ver-config-frontend-identity) | 1 | passed: 1 |
| VER-CONFIG-UNRELATED-PARAMETER | SPEC-CONFIG-FINAL-OWNER | [Model configurations and feature suppression](../features/configuration/#ver-config-unrelated-parameter) | 1 | passed: 1 |
| VER-CONFIG-FRONTEND-SUPPRESSION | SPEC-CONFIG-SUPPRESSION, features.feature | [Model configurations and feature suppression](../features/configuration/#ver-config-frontend-suppression), [Solid body and feature patterns](../features/solid-patterns/#ver-config-frontend-suppression) | 1 | passed: 1 |
| VER-CONFIG-SOURCE-INTENT | SPEC-CONFIG-ROWS, SPEC-CONFIG-DRIVE, body.configure | [Model configurations and feature suppression](../features/configuration/#ver-config-source-intent) | 1 | passed: 1 |
| VER-CONFIG-SOURCE-INVALID | SPEC-CONFIG-FINAL-OWNER, SPEC-CONFIG-ROWS, SPEC-CONFIG-DRIVE | [Model configurations and feature suppression](../features/configuration/#ver-config-source-invalid) | 1 | passed: 6 |
| VER-CONFIG-SOURCE-DEFINITION | SPEC-CONFIG-DEFINITION, components.configure, components.feature-reference | [Model configurations and feature suppression](../features/configuration/#ver-config-source-definition) | 1 | passed: 1 |
| VER-CONFIG-SOURCE-FINAL-OWNER | SPEC-CONFIG-FINAL-OWNER | [Model configurations and feature suppression](../features/configuration/#ver-config-source-final-owner) | 1 | passed: 1 |
| VER-CONFIG-SC-NATIVE-TABLE | BKS-SC-CONFIG-TABLE, BKS-SC-CONFIG-SUPPRESSION | [Model configurations and feature suppression](../features/configuration/#ver-config-sc-native-table) | 1 | passed: 1 |
| VER-CONFIG-SC-NATIVE-CLAMP | BKS-SC-CONFIG-TABLE, SPEC-CONFIG-DRIVE | [Model configurations and feature suppression](../features/configuration/#ver-config-sc-native-clamp) | 1 | passed: 1 |
| VER-CONFIG-PUBLIC-ROWS-DRIVE | SPEC-CONFIG-ROWS, SPEC-CONFIG-DRIVE, BKS-SC-CONFIG-TABLE | [Model configurations and feature suppression](../features/configuration/#ver-config-public-rows-drive) | 1 | passed: 1 |
| VER-CONFIG-PUBLIC-INITIAL-SUPPRESSION | SPEC-CONFIG-SUPPRESSION, BKS-SC-CONFIG-SUPPRESSION | [Model configurations and feature suppression](../features/configuration/#ver-config-public-initial-suppression) | 1 | passed: 1 |
| VER-CONFIG-PUBLIC-INDEPENDENT-CHILD | SPEC-CONFIG-DEFINITION, BKS-SC-CONFIG-BINDING | [Model configurations and feature suppression](../features/configuration/#ver-config-public-independent-child) | 1 | passed: 1 |
| VER-CONFIG-PUBLIC-BINARY-CLAMP | SPEC-CONFIG-DRIVE, BKS-SC-CONFIG-TABLE | [Model configurations and feature suppression](../features/configuration/#ver-config-public-binary-clamp) | 1 | passed: 1 |
| VER-CONFIG-PUBLIC-LINKED-DEFINITION | SPEC-CONFIG-DEFINITION, BKS-SC-CONFIG-SUPPRESSION | [Model configurations and feature suppression](../features/configuration/#ver-config-public-linked-definition) | 1 | passed: 1 |
| VER-CONFIG-PUBLIC-SIZE-EXAMPLE | body.configure, SPEC-CONFIG-ROWS, BKS-SC-CONFIG-TABLE | [Model configurations and feature suppression](../features/configuration/#ver-config-public-size-example) | 1 | passed: 1 |
| VER-CONFIG-SC-OBSERVED-BINDING | BKS-SC-CONFIG-BINDING | [Model configurations and feature suppression](../features/configuration/#ver-config-sc-observed-binding) | 1 | passed: 8 |
| VER-LOFT-INTENT | SPEC-LOFT-SECTIONS, BKS-SC-LOFT-NATIVE | [Loft](../features/loft/#ver-loft-intent) | 1 | passed: 1 |
| VER-LOFT-APPLIED-PLAN | SPEC-LOFT-APPLIED, BKS-SC-LOFT-APPLIED | [Loft](../features/loft/#ver-loft-applied-plan) | 1 | passed: 2 |
| VER-LOFT-INVALID | SPEC-LOFT-INVALID | [Loft](../features/loft/#ver-loft-invalid) | 1 | passed: 1 |
| VER-SC-LOFT-EXAMPLE | features.loft, BKS-SC-LOFT-NATIVE | [Loft](../features/loft/#ver-sc-loft-example) | 1 | passed: 1 |
| VER-SC-LOFT-SAVED-EDIT | SPEC-LOFT-SECTIONS, BKS-SC-LOFT-NATIVE | [Loft](../features/loft/#ver-sc-loft-saved-edit) | 1 | passed: 1 |
| VER-SC-LOFT-HUB75-SEAM | BKS-SC-LOFT-NATIVE, BKS-SC-LOFT-APPLIED | [Loft](../features/loft/#ver-sc-loft-hub75-seam) | 1 | passed: 1 |
| VER-PLASTIC-RECEIVER | SPEC-PLASTIC-RECEIVER, features.plastic-at | [Native plastic features](../features/plastic/#ver-plastic-receiver) | 1 | passed: 4 |
| VER-PLASTIC-SYMBOLIC | SPEC-PLASTIC-DIMENSIONS, SPEC-PLASTIC-PLACEMENT, features.boss | [Native plastic features](../features/plastic/#ver-plastic-symbolic) | 1 | passed: 1 |
| VER-PLASTIC-INNER-FLOOR | SPEC-PLASTIC-INNER-FLOOR, features.plastic-on | [Native plastic features](../features/plastic/#ver-plastic-inner-floor) | 1 | passed: 1 |
| VER-PLASTIC-DIMENSIONS | SPEC-PLASTIC-DIMENSIONS | [Native plastic features](../features/plastic/#ver-plastic-dimensions) | 1 | passed: 6 |
| VER-SC-PLASTIC-POINT-LINEAGE | BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-point-lineage) | 1 | passed: 1 |
| VER-SC-PLASTIC-INVALID-LINEAGE | BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-invalid-lineage) | 1 | passed: 2 |
| VER-SC-PLASTIC-SAVED-EDIT | SPEC-PLASTIC-GEOMETRY, SPEC-PLASTIC-DIMENSIONS, BKS-SC-PLASTIC-NATIVE | [Native plastic features](../features/plastic/#ver-sc-plastic-saved-edit) | 1 | passed: 4 |
| VER-SC-PLASTIC-SHELL-SUPPORT | SPEC-PLASTIC-INNER-FLOOR, BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-shell-support) | 1 | passed: 2 |
| VER-REVOLVE-INTENT | SPEC-REVOLVE-INTENT, SPEC-REVOLVE-SWEEP, BKS-SC-REVOLVE-NATIVE | [Revolve](../features/revolve/#ver-revolve-intent) | 1 | passed: 1 |
| VER-REVOLVE-INVALID | SPEC-REVOLVE-INVALID | [Revolve](../features/revolve/#ver-revolve-invalid) | 1 | passed: 1 |
| VER-REVOLVE-APPLIED-PLAN | SPEC-REVOLVE-APPLIED, BKS-SC-REVOLVE-APPLIED | [Revolve](../features/revolve/#ver-revolve-applied-plan) | 1 | passed: 2 |
| VER-SC-REVOLVE-EXAMPLE | features.revolve, BKS-SC-REVOLVE-NATIVE | [Revolve](../features/revolve/#ver-sc-revolve-example) | 1 | passed: 1 |
| VER-SC-REVOLVE-SAVED-EDIT | SPEC-REVOLVE-SWEEP, BKS-SC-REVOLVE-NATIVE | [Revolve](../features/revolve/#ver-sc-revolve-saved-edit) | 1 | passed: 2 |
| VER-SC-REVOLVE-HUB75-PATTERN | SPEC-REVOLVE-APPLIED, BKS-SC-REVOLVE-APPLIED | [Revolve](../features/revolve/#ver-sc-revolve-hub75-pattern) | 1 | passed: 2 |
| VER-SHELL-FRONTEND-INTENT | features.shell, SPEC-SHELL-EDITABLE-THICKNESS | [Shell](../features/shell/#ver-shell-frontend-intent) | 1 | passed: 1 |
| VER-SHELL-INVALID-OPENING | SPEC-SHELL-OPENING-VALIDATION | [Shell](../features/shell/#ver-shell-invalid-opening) | 1 | passed: 5 |
| VER-SHELL-INVALID-THICKNESS | SPEC-SHELL-OPENING-VALIDATION | [Shell](../features/shell/#ver-shell-invalid-thickness) | 1 | passed: 3 |
| VER-SC-SHELL-WIRE-BINDING | BKS-SC-SHELL-PARAMETERS | [Shell](../features/shell/#ver-sc-shell-wire-binding) | 1 | passed: 1 |
| VER-SC-SHELL-INVALID-BINDINGS | BKS-SC-SHELL-PARAMETERS | [Shell](../features/shell/#ver-sc-shell-invalid-bindings) | 2 | passed: 4 |
| VER-SC-SHELL-LINEAGE | BKS-SC-SHELL-LINEAGE, SPEC-SHELL-FACE-LINEAGE | [Shell](../features/shell/#ver-sc-shell-lineage) | 1 | passed: 1 |
| VER-SC-SHELL-NATIVE-WALL-EDIT | SPEC-SHELL-INWARD-WALL, SPEC-SHELL-EDITABLE-THICKNESS | [Shell](../features/shell/#ver-sc-shell-native-wall-edit) | 1 | passed: 2 |
| VER-SC-SHELL-IMPOSSIBLE | SPEC-SHELL-OPENING-VALIDATION | [Shell](../features/shell/#ver-sc-shell-impossible) | 1 | passed: 1 |
| VER-SHELL-NATIVE-FACE-SELECT | SPEC-SHELL-FACE-LINEAGE, BKS-SC-SHELL-LINEAGE | [Shell](../features/shell/#ver-shell-native-face-select) | 1 | passed: 2 |
| VER-SHELL-NATIVE-ATTACHED-CUTS | SPEC-SHELL-FACE-ATTACHMENT | [Shell](../features/shell/#ver-shell-native-attached-cuts) | 1 | passed: 2 |
| VER-SHELL-NATIVE-RIM | SPEC-SHELL-RIM-EDGE | [Shell](../features/shell/#ver-shell-native-rim) | 1 | passed: 1 |
| VER-SHELL-PAIR-INTENT | geometry.edges, SPEC-SHELL-RIM-EDGE | [Shell](../features/shell/#ver-shell-pair-intent) | 1 | passed: 1 |
| VER-SOLPAT-GRID-PLANE | SPEC-SOLPAT-PLACEMENT, BKS-SC-SOLPAT-BODY | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-grid-plane) | 1 | passed: 1 |
| VER-SOLPAT-NAMED-CUT | SPEC-SOLPAT-SOURCE, BKS-SC-SOLPAT-FEATURE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-named-cut) | 1 | passed: 1 |
| VER-SOLPAT-FOREIGN-FEATURE | SPEC-SOLPAT-SOURCE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-foreign-feature) | 1 | passed: 1 |
| VER-SOLPAT-EMPTY-FEATURE | SPEC-SOLPAT-SOURCE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-empty-feature) | 1 | passed: 1 |
| VER-SOLPAT-TERMINAL-BODY | SPEC-SOLPAT-BODY | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-terminal-body) | 1 | passed: 1 |
| VER-SOLPAT-ALIGNMENT | SPEC-SOLPAT-PLACEMENT, BKS-SC-SOLPAT-BODY | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-alignment) | 1 | passed: 3 |
| VER-SOLPAT-INVALID-ALIGNMENT | SPEC-SOLPAT-PLACEMENT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-invalid-alignment) | 1 | passed: 3 |
| VER-SOLPAT-EXACT-HOLE | SPEC-SOLPAT-SOURCE, BKS-SC-SOLPAT-FEATURE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-exact-hole) | 1 | passed: 1 |
| VER-SOLPAT-EARLIER-CUT | SPEC-SOLPAT-SOURCE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-earlier-cut) | 1 | passed: 1 |
| VER-SOLPAT-EXTRUDE-CUT | SPEC-SOLPAT-SOURCE, BKS-SC-SOLPAT-FEATURE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-extrude-cut) | 1 | passed: 1 |
| VER-SOLPAT-ALL-KINDS | SPEC-SOLPAT-SOURCE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-all-kinds) | 1 | passed: 4 |
| VER-SOLPAT-INVALID-SOURCES | SPEC-SOLPAT-SOURCE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-invalid-sources) | 1 | passed: 1 |
| VER-SOLPAT-COMPOSED-BINDING | BKS-SC-SOLPAT-COMPOSED | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-composed-binding) | 1 | passed: 1 |
| VER-SOLPAT-COMPOSED-SYMBOLIC | BKS-SC-SOLPAT-COMPOSED, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-composed-symbolic) | 1 | passed: 1 |
| VER-SOLPAT-COMPOSED-SCOPE | SPEC-SOLPAT-COMPOSED | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-composed-scope) | 1 | passed: 1 |
| VER-SOLPAT-NATIVE-EXAMPLES | SPEC-SOLPAT-BODY, SPEC-SOLPAT-PLACEMENT, SPEC-SOLPAT-PATH, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-examples) | 1 | passed: 5 |
| VER-SOLPAT-NATIVE-DIRECT-HOLE | SPEC-SOLPAT-SOURCE, BKS-SC-SOLPAT-FEATURE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-direct-hole) | 1 | passed: 3 |
| VER-SOLPAT-NATIVE-VENT | BKS-SC-SOLPAT-FEATURE, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-vent) | 1 | passed: 1 |
| VER-SOLPAT-NATIVE-COMPOSED | SPEC-SOLPAT-COMPOSED, BKS-SC-SOLPAT-COMPOSED, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-composed) | 1 | passed: 1 |
| VER-SOLPAT-NATIVE-PLATE | SPEC-SOLPAT-SOURCE, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-plate) | 1 | passed: 1 |
| VER-SOLPAT-NATIVE-LINEAR-ALIGNMENT | SPEC-SOLPAT-BODY, SPEC-SOLPAT-PLACEMENT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-linear-alignment) | 1 | passed: 1 |
| VER-SOLPAT-CIRCULAR-PHASE | SPEC-SOLPAT-PLACEMENT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-circular-phase) | Unmapped | — |
| VER-SOLPAT-PATH-ORIENTATION | SPEC-SOLPAT-PATH | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-path-orientation) | Unmapped | — |
| VER-BOX-NATIVE-GEOMETRY | SPEC-BOX-GEOMETRY | [Box](../primitives3d/box/#ver-box-native-geometry) | 1 | passed: 1 |
| VER-BOX-API-DIMENSIONS | primitives3d.box, SPEC-BOX-DIMENSIONS | [Box](../primitives3d/box/#ver-box-api-dimensions) | 1 | passed: 48 |
| VER-SC-BOX-ANCHOR-EDIT | BKS-SC-BOX-PLACEMENT | [Box](../primitives3d/box/#ver-sc-box-anchor-edit) | 1 | passed: 1 |
| VER-BOX-API-INTENT | primitives3d.box | [Box](../primitives3d/box/#ver-box-api-intent) | 1 | passed: 1 |
| VER-HOLE-ORDER-POSE | SPEC-HOLE-COMPOSITION-ORDER, SPEC-HOLE-ROTATION, SPEC-HOLE-PARAMETERS | [Hole composition](../primitives3d/hole-composition/#ver-hole-order-pose) | 1 | passed: 1 |
| VER-HOLE-MIXED-ROTATION | SPEC-HOLE-ROTATION | [Hole composition](../primitives3d/hole-composition/#ver-hole-mixed-rotation) | 1 | passed: 1 |
| VER-HOLE-OPTIONS-APPLICATION | SPEC-HOLE-COMPOSITION-ORDER, SPEC-HOLE-PARAMETERS | [Hole composition](../primitives3d/hole-composition/#ver-hole-options-application) | 1 | passed: 1 |
| VER-HOLE-COPY-IDENTITY | SPEC-HOLE-COPY-IDENTITY | [Hole composition](../primitives3d/hole-composition/#ver-hole-copy-identity) | 1 | passed: 2 |
| VER-HOLE-INVALID-INTENT | SPEC-HOLE-UNSUPPORTED | [Hole composition](../primitives3d/hole-composition/#ver-hole-invalid-intent) | 1 | passed: 1 |
| VER-HOLE-UNSUPPORTED-PATTERN | SPEC-HOLE-UNSUPPORTED | [Hole composition](../primitives3d/hole-composition/#ver-hole-unsupported-pattern) | 1 | passed: 4 |
| VER-SC-HOLE-NATIVE-SEATS | BKS-SC-HOLE-ORDERED-NATIVE | [Hole composition](../primitives3d/hole-composition/#ver-sc-hole-native-seats) | 1 | passed: 1 |
| VER-SC-HOLE-PUBLIC-EXAMPLE | BKS-SC-HOLE-ORDERED-NATIVE | [Hole composition](../primitives3d/hole-composition/#ver-sc-hole-public-example) | 1 | passed: 1 |
| VER-ROUND-SPHERE-ALIAS | SPEC-ROUND-ALIASES, primitives3d.sphere | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-round-sphere-alias) | 1 | passed: 1 |
| VER-ROUND-EQUIVALENT | SPEC-ROUND-ALIASES, SPEC-ROUND-CONE-TIP | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-round-equivalent) | 1 | passed: 1 |
| VER-ROUND-INVALID | SPEC-ROUND-VALIDATION, SPEC-ROUND-CONE-TIP | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-round-invalid) | 1 | passed: 18 |
| VER-ROUND-SYMBOLIC | SPEC-ROUND-SYMBOLIC | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-round-symbolic) | 1 | passed: 1 |
| VER-SC-ROUND-SAVED-EDIT | BKS-SC-ROUND-SAVED-EDIT | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-sc-round-saved-edit) | 1 | passed: 5 |
| VER-TUBE-ROUND-INTENT | SPEC-TUBE-ROUND | [Tube family](../primitives3d/tube-family/#ver-tube-round-intent) | 1 | passed: 3 |
| VER-TUBE-RECT-INTENT | SPEC-TUBE-RECT | [Tube family](../primitives3d/tube-family/#ver-tube-rect-intent) | 1 | passed: 1 |
| VER-TUBE-OVAL-ANCHOR | SPEC-TUBE-OVAL | [Tube family](../primitives3d/tube-family/#ver-tube-oval-anchor) | 1 | passed: 1 |
| VER-TUBE-INVALID | SPEC-TUBE-VALIDATION | [Tube family](../primitives3d/tube-family/#ver-tube-invalid) | 1 | passed: 6 |
| VER-SC-TUBE-FACTORY-EXAMPLES | BKS-SC-TUBE-SHELL, SPEC-TUBE-ROUND, SPEC-TUBE-RECT, SPEC-TUBE-OVAL | [Tube family](../primitives3d/tube-family/#ver-sc-tube-factory-examples) | Unmapped | — |
| VER-SC-TUBE-FACTORY-SAVED-EDITS | BKS-SC-TUBE-SHELL, SPEC-TUBE-SAVED-GEOMETRY | [Tube family](../primitives3d/tube-family/#ver-sc-tube-factory-saved-edits) | Unmapped | — |
| VER-CMIRROR-OWNED-COPY | SPEC-CMIRROR-INDEPENDENT, SPEC-CMIRROR-REFLECT | [Independent contour copy and mirror](../shape2d/contour-transformations/#ver-cmirror-owned-copy) | 1 | passed: 1 |
| VER-CMIRROR-STANDALONE | SPEC-CMIRROR-REFLECT, SPEC-CMIRROR-INDEPENDENT | [Independent contour copy and mirror](../shape2d/contour-transformations/#ver-cmirror-standalone) | 1 | passed: 1 |
| VER-CMIRROR-INVALID-OWNER | SPEC-CMIRROR-OWNER | [Independent contour copy and mirror](../shape2d/contour-transformations/#ver-cmirror-invalid-owner) | 1 | passed: 1 |
| VER-SC-CMIRROR-REOPEN | BKS-SC-CMIRROR-CONTOURS, SPEC-CMIRROR-NATIVE | [Independent contour copy and mirror](../shape2d/contour-transformations/#ver-sc-cmirror-reopen) | 1 | passed: 1 |
| VER-FRAME-INTENT | SPEC-FRAME-ORIGIN, SPEC-FRAME-ROTATION, BKS-SC-FRAME-CREATE | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-intent) | 1 | passed: 1 |
| VER-FRAME-LEGACY-OFFSET | SPEC-FRAME-OFFSET | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-legacy-offset) | 1 | passed: 3 |
| VER-FRAME-INVALID | SPEC-FRAME-VALIDATION | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-invalid) | 1 | passed: 6 |
| VER-SC-FRAME-SAVED-EDIT | SPEC-FRAME-EXTRUSION, BKS-SC-FRAME-EXTRUSION | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-sc-frame-saved-edit) | 1 | passed: 1 |
| VER-FRAME-EULER-ORDER | SPEC-FRAME-ROTATION | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-euler-order) | Unmapped | — |
| VER-FRAME-SUPPORT-LIMITS | SPEC-FRAME-VALIDATION, SPEC-FRAME-LIMITS | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-support-limits) | Unmapped | — |
| VER-SKPAT-GRID-COUNT | SPEC-SKPAT-COUNTS, BKS-SC-SKPAT-COPIES | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-grid-count) | 1 | passed: 1 |
| VER-SKPAT-CHAIN-SOURCE | SPEC-SKPAT-SOURCE, BKS-SC-SKPAT-COPIES | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-chain-source) | 1 | passed: 1 |
| VER-SKPAT-INVALID-COUNT | SPEC-SKPAT-COUNTS | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-invalid-count) | 1 | passed: 5 |
| VER-SKPAT-INVALID-OWNER | SPEC-SKPAT-SOURCE | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-invalid-owner) | 1 | passed: 1 |
| VER-SKPAT-INVALID-COUNT-UNIT | SPEC-SKPAT-COUNTS | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-invalid-count-unit) | 1 | passed: 1 |
| VER-SKPAT-INVALID-COUNT-RATIO | SPEC-SKPAT-COUNTS | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-invalid-count-ratio) | 1 | passed: 1 |
| VER-SKPAT-GRID-BINDING | BKS-SC-SKPAT-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-grid-binding) | 1 | passed: 1 |
| VER-SKPAT-INVALID-SUPPRESSION | SPEC-SKPAT-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-invalid-suppression) | 1 | passed: 4 |
| VER-SKPAT-GRID-PAIRS | SPEC-SKPAT-COUNTS, BKS-SC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-grid-pairs) | 1 | passed: 1 |
| VER-SKPAT-LINEAR-VECTOR | SPEC-SKPAT-ALIGNMENT, BKS-SC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-linear-vector) | 1 | passed: 1 |
| VER-SKPAT-INVALID-DIRECTION | SPEC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-invalid-direction) | 1 | passed: 3 |
| VER-SKPAT-GRID-COUNT-PAIR | SPEC-SKPAT-COUNTS | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-grid-count-pair) | 1 | passed: 1 |
| VER-SKPAT-ALIGNMENT-LOWERING | BKS-SC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-alignment-lowering) | 1 | passed: 3 |
| VER-SKPAT-INVALID-ALIGNMENT | SPEC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-invalid-alignment) | 1 | passed: 3 |
| VER-SKPAT-NATIVE-SAVED-EXAMPLES | SPEC-SKPAT-COUNTS, SPEC-SKPAT-MIRROR, SPEC-SKPAT-SAVED | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-saved-examples) | 1 | passed: 4 |
| VER-SKPAT-NATIVE-SUPPRESSION | SPEC-SKPAT-SUPPRESSION, BKS-SC-SKPAT-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-suppression) | 1 | passed: 1 |
| VER-SKPAT-NATIVE-UNEQUAL-PITCH | SPEC-SKPAT-COUNTS, SPEC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-unequal-pitch) | 1 | passed: 1 |
| VER-SKPAT-NATIVE-QUADRANTS | SPEC-SKPAT-MIRROR, SPEC-SKPAT-SAVED | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-quadrants) | 1 | passed: 1 |
| VER-SKPAT-NATIVE-LINEAR-ALIGNMENT | SPEC-SKPAT-ALIGNMENT, BKS-SC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-linear-alignment) | 1 | passed: 1 |
| VER-SKPAT-NATIVE-ANGULAR-GRID | SPEC-SKPAT-ALIGNMENT, SPEC-SKPAT-CIRCULAR | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-angular-grid) | 1 | passed: 1 |
| VER-SKPAT-NATIVE-MIXED-MIRROR | SPEC-SKPAT-MIRROR, SPEC-SKPAT-SOURCE | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-mixed-mirror) | 1 | passed: 1 |
| VER-PROFSEL-POINT-WIRE | BKS-SC-PROFSEL-POINT | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-point-wire) | 1 | passed: 1 |
| VER-PROFSEL-INVALID-POINTS | SPEC-PROFSEL-VALIDATION | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-invalid-points) | 1 | passed: 4 |
| VER-PROFSEL-GRID-INTENT | SPEC-PROFSEL-GRID | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-grid-intent) | 1 | passed: 1 |
| VER-PROFSEL-FOREIGN-GRID | SPEC-PROFSEL-VALIDATION | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-foreign-grid) | 1 | passed: 1 |
| VER-PROFSEL-NATIVE-GRID-COUNT | SPEC-PROFSEL-GRID, SPEC-PROFSEL-EDIT | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-native-grid-count) | 1 | passed: 2 |
| VER-PROFSEL-NATIVE-NESTED-POINTS | SPEC-PROFSEL-POINT, BKS-SC-PROFSEL-POINT | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-native-nested-points) | 1 | passed: 3 |
| VER-PROFSEL-INVALID-GRID | SPEC-PROFSEL-VALIDATION | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-invalid-grid) | 1 | passed: 7 |
| VER-PROFSEL-NATIVE-IDENTITIES | BKS-SC-PROFSEL-GRID, SPEC-PROFSEL-EDIT | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-native-identities) | Unmapped | — |
| VER-BMIRROR-INTENT | SPEC-BMIRROR-PLANE, SPEC-BMIRROR-OWNER | [Body mirror](../transformations/mirror/#ver-bmirror-intent) | 1 | passed: 3 |
| VER-BMIRROR-ROOT | SPEC-BMIRROR-OWNER | [Body mirror](../transformations/mirror/#ver-bmirror-root) | 1 | passed: 1 |
| VER-BMIRROR-INVALID-PLANE | SPEC-BMIRROR-PLANE | [Body mirror](../transformations/mirror/#ver-bmirror-invalid-plane) | 1 | passed: 1 |
| VER-BMIRROR-FOREIGN-OWNER | SPEC-BMIRROR-OWNER | [Body mirror](../transformations/mirror/#ver-bmirror-foreign-owner) | 1 | passed: 1 |
| VER-SC-BMIRROR-INVALID-RESULT | BKS-SC-BMIRROR-HISTORY | [Body mirror](../transformations/mirror/#ver-sc-bmirror-invalid-result) | 1 | passed: 4 |
| VER-SC-BMIRROR-NATIVE-EXAMPLES | SPEC-BMIRROR-PLANE, SPEC-BMIRROR-HISTORY, BKS-SC-BMIRROR-HISTORY | [Body mirror](../transformations/mirror/#ver-sc-bmirror-native-examples) | 1 | passed: 5 |
| VER-BMIRROR-OCCURRENCE-PLACEMENT | SPEC-BMIRROR-PLANE | [Body mirror](../transformations/mirror/#ver-bmirror-occurrence-placement) | Unmapped | — |
