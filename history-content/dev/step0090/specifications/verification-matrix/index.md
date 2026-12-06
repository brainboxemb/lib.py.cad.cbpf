---
title: "Verification matrix"
---

# Verification matrix

Snapshot: **step0090**

Qualified source: `7be749cb1d16df7d64dafe5da102d907637fec0c`

Qualification: **passed**

A declaration is not proof of completeness or assertion adequacy.
Counts are concrete pytest cases, not unique logical tests or requirements.
Cases linked to multiple verification IDs appear in multiple rows.

| Verification | Verifies | Family | Logical tests | Observed cases |
| --- | --- | --- | --- | --- |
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
