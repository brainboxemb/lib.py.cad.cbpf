---
title: "Verification matrix"
---

# Verification matrix

Snapshot: **step0093**

Qualified source: `3f3ba4288feacc1dccb8788555b19ffa60e98e36`

Qualification: **passed**

A declaration is not proof of completeness or assertion adequacy.
Counts are concrete pytest cases, not unique logical tests or requirements.
Cases linked to multiple verification IDs appear in multiple rows.

| Verification | Verifies | Family | Logical tests | Observed cases |
| --- | --- | --- | --- | --- |
| VER-CONFIG-FRONTEND-IDENTITY | SPEC-CONFIG-FINAL-OWNER, body.configure | [Model configurations and feature suppression](../features/configuration/#ver-config-frontend-identity) | 1 | passed: 1 |
| VER-CONFIG-UNRELATED-PARAMETER | SPEC-CONFIG-FINAL-OWNER | [Model configurations and feature suppression](../features/configuration/#ver-config-unrelated-parameter) | 1 | passed: 1 |
| VER-CONFIG-FRONTEND-SUPPRESSION | SPEC-CONFIG-SUPPRESSION, features.feature | [Model configurations and feature suppression](../features/configuration/#ver-config-frontend-suppression) | 1 | passed: 1 |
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
| VER-PLASTIC-RECEIVER | SPEC-PLASTIC-RECEIVER, features.plastic-at | [Native plastic features](../features/plastic/#ver-plastic-receiver) | 1 | passed: 4 |
| VER-PLASTIC-SYMBOLIC | SPEC-PLASTIC-DIMENSIONS, SPEC-PLASTIC-PLACEMENT, features.boss | [Native plastic features](../features/plastic/#ver-plastic-symbolic) | 1 | passed: 1 |
| VER-PLASTIC-INNER-FLOOR | SPEC-PLASTIC-INNER-FLOOR, features.plastic-on | [Native plastic features](../features/plastic/#ver-plastic-inner-floor) | 1 | passed: 1 |
| VER-PLASTIC-DIMENSIONS | SPEC-PLASTIC-DIMENSIONS | [Native plastic features](../features/plastic/#ver-plastic-dimensions) | 1 | passed: 6 |
| VER-SC-PLASTIC-POINT-LINEAGE | BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-point-lineage) | 1 | passed: 1 |
| VER-SC-PLASTIC-INVALID-LINEAGE | BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-invalid-lineage) | 1 | passed: 2 |
| VER-SC-PLASTIC-SAVED-EDIT | SPEC-PLASTIC-GEOMETRY, SPEC-PLASTIC-DIMENSIONS, BKS-SC-PLASTIC-NATIVE | [Native plastic features](../features/plastic/#ver-sc-plastic-saved-edit) | 1 | passed: 4 |
| VER-SC-PLASTIC-SHELL-SUPPORT | SPEC-PLASTIC-INNER-FLOOR, BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-shell-support) | 1 | passed: 2 |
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
