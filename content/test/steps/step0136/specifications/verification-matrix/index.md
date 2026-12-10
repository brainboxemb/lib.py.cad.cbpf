---
title: "Verification matrix"
---

# Verification matrix

Snapshot: **step0136**

Qualified source: `befc83777e481a24f903b184719e8a91ca69ffdd`

Qualification: **Candidate — failed; not an accepted release**

A declaration is not proof of completeness or assertion adequacy.
Counts are concrete pytest cases, not unique logical tests or requirements.
Cases linked to multiple verification IDs appear in multiple rows.

| Verification | Verifies | Family | Logical tests | Observed cases |
| --- | --- | --- | --- | --- |
| VER-JOINEDGE-INTENT | SPEC-JOINEDGE-INTENT | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-intent) | 1 | passed: 1 |
| VER-JOINEDGE-OVERLOADS | SPEC-JOINEDGE-COMPAT | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-overloads) | 1 | passed: 1 |
| VER-JOINEDGE-INVALID | SPEC-JOINEDGE-INTENT | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-invalid) | 1 | passed: 8 |
| VER-JOINEDGE-ROLES | SPEC-JOINEDGE-ROLES | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-roles) | 1 | passed: 3 |
| VER-JOINEDGE-HISTORY | SPEC-JOINEDGE-ROLES, SPEC-JOINEDGE-SCOPE | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-history) | 1 | passed: 1 |
| VER-JOINEDGE-PLAN | BKS-SC-JOINEDGE-PLAN | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-plan) | 1 | passed: 1 |
| VER-JOINEDGE-DIRECT | SPEC-JOINEDGE-SCOPE, BKS-SC-JOINEDGE-PLAN | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-direct) | 1 | passed: 1 |
| VER-JOINEDGE-OBSERVE | BKS-SC-JOINEDGE-OBSERVE, BKS-SC-JOINEDGE-SURVIVE | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-observe) | 1 | passed: 1 |
| VER-JOINEDGE-BAD-INPUT | BKS-SC-JOINEDGE-OBSERVE | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-bad-input) | 1 | passed: 4 |
| VER-JOINEDGE-BAD-RESULT | BKS-SC-JOINEDGE-SURVIVE | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-bad-result) | 1 | passed: 4 |
| VER-JOINEDGE-NATIVE-FILLET | SPEC-JOINEDGE-INTENT, SPEC-JOINEDGE-EDIT, BKS-SC-JOINEDGE-SURVIVE | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-native-fillet) | 1 | not collected (logical test): 1 |
| VER-JOINEDGE-DEMAND-RUNTIME | BKS-SC-JOINEDGE-DEMAND | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-demand-runtime) | 1 | passed: 1 |
| VER-JOINEDGE-NATIVE-CHAMFER | SPEC-JOINEDGE-INTENT, BKS-SC-JOINEDGE-SURVIVE | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-joinedge-native-chamfer) | 1 | not collected (logical test): 1 |
| VER-CONFIG-FRONTEND-IDENTITY | SPEC-CONFIG-FINAL-OWNER, body.configure | [Model configurations](../features/configuration/#ver-config-frontend-identity) | 1 | passed: 1 |
| VER-CONFIG-UNRELATED-PARAMETER | SPEC-CONFIG-FINAL-OWNER | [Model configurations](../features/configuration/#ver-config-unrelated-parameter) | 1 | passed: 1 |
| VER-CONFIG-FRONTEND-SUPPRESSION | SPEC-CONFIG-SUPPRESSION, features.feature | [Model configurations](../features/configuration/#ver-config-frontend-suppression), [Solid body and feature patterns](../features/solid-patterns/#ver-config-frontend-suppression) | 1 | passed: 1 |
| VER-CONFIG-SOURCE-INTENT | SPEC-CONFIG-ROWS, SPEC-CONFIG-DRIVE, body.configure | [Model configurations](../features/configuration/#ver-config-source-intent) | 1 | passed: 1 |
| VER-CONFIG-SOURCE-INVALID | SPEC-CONFIG-FINAL-OWNER, SPEC-CONFIG-ROWS, SPEC-CONFIG-DRIVE | [Model configurations](../features/configuration/#ver-config-source-invalid) | 1 | passed: 6 |
| VER-CONFIG-SOURCE-DEFINITION | SPEC-CONFIG-DEFINITION, components.configure, components.feature-reference | [Model configurations](../features/configuration/#ver-config-source-definition) | 1 | passed: 1 |
| VER-CONFIG-SOURCE-FINAL-OWNER | SPEC-CONFIG-FINAL-OWNER | [Model configurations](../features/configuration/#ver-config-source-final-owner) | 1 | passed: 1 |
| VER-CONFIG-SC-NATIVE-TABLE | BKS-SC-CONFIG-TABLE, BKS-SC-CONFIG-SUPPRESSION | [Model configurations](../features/configuration/#ver-config-sc-native-table) | 1 | not collected (logical test): 1 |
| VER-CONFIG-SC-NATIVE-CLAMP | BKS-SC-CONFIG-TABLE, SPEC-CONFIG-DRIVE | [Model configurations](../features/configuration/#ver-config-sc-native-clamp) | 1 | not collected (logical test): 1 |
| VER-CONFIG-PUBLIC-ROWS-DRIVE | SPEC-CONFIG-ROWS, SPEC-CONFIG-DRIVE, BKS-SC-CONFIG-TABLE | [Model configurations](../features/configuration/#ver-config-public-rows-drive) | 1 | not collected (logical test): 1 |
| VER-CONFIG-PUBLIC-INITIAL-SUPPRESSION | SPEC-CONFIG-SUPPRESSION, BKS-SC-CONFIG-SUPPRESSION | [Model configurations](../features/configuration/#ver-config-public-initial-suppression) | 1 | not collected (logical test): 1 |
| VER-CONFIG-PUBLIC-INDEPENDENT-CHILD | SPEC-CONFIG-DEFINITION, BKS-SC-CONFIG-BINDING | [Model configurations](../features/configuration/#ver-config-public-independent-child) | 1 | not collected (logical test): 1 |
| VER-CONFIG-PUBLIC-BINARY-CLAMP | SPEC-CONFIG-DRIVE, BKS-SC-CONFIG-TABLE | [Model configurations](../features/configuration/#ver-config-public-binary-clamp) | 1 | not collected (logical test): 1 |
| VER-CONFIG-PUBLIC-LINKED-DEFINITION | SPEC-CONFIG-DEFINITION, BKS-SC-CONFIG-SUPPRESSION | [Model configurations](../features/configuration/#ver-config-public-linked-definition) | 1 | not collected (logical test): 1 |
| VER-CONFIG-PUBLIC-SIZE-EXAMPLE | body.configure, SPEC-CONFIG-ROWS, BKS-SC-CONFIG-TABLE | [Model configurations](../features/configuration/#ver-config-public-size-example) | 1 | not collected (logical test): 1 |
| VER-CONFIG-SC-OBSERVED-BINDING | BKS-SC-CONFIG-BINDING | [Model configurations](../features/configuration/#ver-config-sc-observed-binding) | 1 | passed: 8 |
| VER-CONFIG-SC-SHEET-PATTERN-SWITCH | BKS-SC-CONFIG-SUPPRESSION | [Model configurations](../features/configuration/#ver-config-sc-sheet-pattern-switch) | 1 | not collected (logical test): 1 |
| VER-CONFIG-SC-SHEET-INITIAL-ABSENT | BKS-SC-CONFIG-SUPPRESSION | [Model configurations](../features/configuration/#ver-config-sc-sheet-initial-absent) | 1 | not collected (logical test): 1 |
| VER-CONFIG-SOURCE-SHEET-PRE-FOLD-SWITCH | SPEC-CONFIG-SHEET-PRE-FOLD-SWITCH | [Model configurations](../features/configuration/#ver-config-source-sheet-pre-fold-switch) | 1 | passed: 2 |
| VER-CONFIG-SC-SHEET-PRE-FOLD-SWITCH | SPEC-CONFIG-SHEET-PRE-FOLD-SWITCH, BKS-SC-CONFIG-SHEET-PRE-FOLD-SWITCH | [Model configurations](../features/configuration/#ver-config-sc-sheet-pre-fold-switch) | 1 | not collected (logical test): 1 |
| VER-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES | SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES | [Model configurations](../features/configuration/#ver-config-source-independent-sheet-switches) | 6 | passed: 13 |
| VER-CONFIG-SOURCE-INVALID-SHEET-SWITCH | SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES | [Model configurations](../features/configuration/#ver-config-source-invalid-sheet-switch) | 3 | passed: 10 |
| VER-CONFIG-SC-FIXED-SHEET-SWITCH | BKS-SC-CONFIG-INDEPENDENT-SHEET-SWITCHES | [Model configurations](../features/configuration/#ver-config-sc-fixed-sheet-switch) | 1 | passed: 3 |
| VER-CONFIG-SC-INDEPENDENT-SHEET-SWITCHES | SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES, BKS-SC-CONFIG-INDEPENDENT-SHEET-SWITCHES | [Model configurations](../features/configuration/#ver-config-sc-independent-sheet-switches) | 1 | not collected (logical test): 1 |
| VER-CONFIG-PUBLIC-POSITION | components.configure, SPEC-CONFIG-ROWS, SPEC-OCCURRENCE-EDITABLE-TRANSLATION | [Model configurations](../features/configuration/#ver-config-public-position), [Typed occurrence translation](../transformations/occurrence-placement/#ver-config-public-position) | 1 | not collected (logical test): 1 |
| VER-CONFIG-SC-OPTIONAL-COMPONENTS | BKS-SC-CONFIG-TABLE, BKS-SC-CONFIG-SUPPRESSION | [Model configurations](../features/configuration/#ver-config-sc-optional-components) | 1 | not collected (logical test): 1 |
| VER-CONFIG-SOURCE-COMPONENT-BOX | SPEC-CONFIG-COMPONENT-BOX, features.feature, components.configure | [Model configurations](../features/configuration/#ver-config-source-component-box), [Solid body and feature patterns](../features/solid-patterns/#ver-config-source-component-box) | 2 | passed: 4 |
| VER-CONFIG-PUBLIC-COMPONENT-BOX | SPEC-CONFIG-COMPONENT-BOX, BKS-SC-CONFIG-COMPONENT-BOX | [Model configurations](../features/configuration/#ver-config-public-component-box) | 1 | not collected (logical test): 1 |
| VER-COMPENSATION-ARITHMETIC | SPEC-COMPENSATION-ARITHMETIC, parameters.compensation, parameters.grow, parameters.shrink | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-arithmetic) | 1 | passed: 14 |
| VER-COMPENSATION-INVALID | SPEC-COMPENSATION-ARITHMETIC | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-invalid) | 3 | passed: 18 |
| VER-COMPENSATION-DEPENDENCIES | SPEC-COMPENSATION-DEPENDENCIES | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-dependencies) | 1 | passed: 1 |
| VER-COMPENSATION-LOWERING | BKS-SC-COMPENSATION | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-lowering) | 1 | passed: 1 |
| VER-COMPENSATION-SOURCE | SPEC-COMPENSATION-DEPENDENCIES | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-source) | 1 | passed: 1 |
| VER-COMPENSATION-SC-NATIVE | SPEC-COMPENSATION-DEPENDENCIES, BKS-SC-COMPENSATION | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-sc-native) | 1 | not collected (logical test): 1 |
| VER-COMPENSATION-PROPERTIES | SPEC-COMPENSATION-PROPERTIES, components.component-properties | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-properties) | 7 | passed: 9 |
| VER-COMPENSATION-PROPERTIES-NATIVE | SPEC-COMPENSATION-PROPERTIES, BKS-SC-COMPENSATION | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-properties-native) | 1 | not collected (logical test): 1 |
| VER-COMPENSATION-PIN-SOCKET | SPEC-COMPENSATION-APPLICATION, BKS-SC-COMPENSATION | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-pin-socket) | 1 | not collected (logical test): 1 |
| VER-COMPENSATION-DOVETAIL | SPEC-COMPENSATION-APPLICATION, BKS-SC-COMPENSATION | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-dovetail) | 1 | not collected (logical test): 1 |
| VER-COMPENSATION-INVALID-EDIT | SPEC-COMPENSATION-DEPENDENCIES, BKS-SC-COMPENSATION | [Parametric dimensional compensation](../features/dimensional-compensation/#ver-compensation-invalid-edit) | 1 | not collected (logical test): 1 |
| VER-DRAWING-SOURCE-TARGET | SPEC-DRAWING-FINAL-TARGET | [Technical drawings](../features/drawing/#ver-drawing-source-target) | 1 | passed: 1 |
| VER-DRAWING-SC-EXPORT | BKS-SC-DRAWING-OCCURRENCE, SPEC-DRAWING-EXPLICIT | [Technical drawings](../features/drawing/#ver-drawing-sc-export) | 1 | not collected (logical test): 1 |
| VER-DRAWING-SC-SAVED-DIMENSION | BKS-SC-DRAWING-DIMENSIONS | [Technical drawings](../features/drawing/#ver-drawing-sc-saved-dimension) | 1 | not collected (logical test): 1 |
| VER-DRAWING-SC-TANGENT-EDGES | SPEC-DRAWING-TANGENT-EDGES | [Technical drawings](../features/drawing/#ver-drawing-sc-tangent-edges) | 1 | not collected (logical test): 1 |
| VER-EXPLODED-SC-NATIVE | SPEC-EXPLODED-VIEWS, BKS-SC-EXPLODED-VIEWS | [Exploded assembly views](../features/exploded-views/#ver-exploded-sc-native) | 2 | not collected (logical test): 2 |
| VER-EXTRUDE-EXTENT | SPEC-EXTRUDE-EXTENT | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-extent) | 1 | passed: 5 |
| VER-EXTRUDE-SOURCE | SPEC-EXTRUDE-SOURCE, SPEC-EXTRUDE-EXTENT | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-source) | 1 | passed: 1 |
| VER-EXTRUDE-SKETCH | SPEC-EXTRUDE-SOURCE | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-sketch) | 1 | passed: 1 |
| VER-EXTRUDE-INVALID | SPEC-EXTRUDE-EXTENT | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-invalid) | 1 | passed: 7 |
| VER-EXTRUDE-NATIVE | SPEC-EXTRUDE-EXAMPLES, BKS-SC-EXTRUDE-FINITE | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-native) | 1 | not collected (logical test): 1 |
| VER-EXTRUDE-DETACHED-PLAN | SPEC-EXTRUDE-DETACHED-CUT, BKS-SC-EXTRUDE-DETACHED-CUT | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-detached-plan) | 2 | passed: 9 |
| VER-EXTRUDE-DETACHED-NATIVE | SPEC-EXTRUDE-DETACHED-CUT, BKS-SC-EXTRUDE-DETACHED-CUT | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-detached-native) | 1 | not collected (logical test): 1 |
| VER-EXTRUDE-TAPER-PLAN | SPEC-EXTRUDE-TAPER | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-taper-plan) | 3 | passed: 9 |
| VER-EXTRUDE-TAPER-NATIVE | SPEC-EXTRUDE-TAPER, BKS-SC-EXTRUDE-TAPER | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-taper-native) | 2 | not collected (logical test): 2 |
| VER-EXTRUDE-TAPER-TRANSLATE | BKS-SC-EXTRUDE-TAPER | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-taper-translate) | 1 | passed: 2 |
| VER-EXTRUDE-OWNER-LABEL | SPEC-EXTRUDE-OWNER-LABEL, BKS-SC-EXTRUDE-OWNER-LABEL | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-extrude-owner-label) | 1 | not collected (logical test): 1 |
| VER-TAPERED-BOX-PLAN | SPEC-TAPERED-BOX | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-tapered-box-plan) | 2 | passed: 7 |
| VER-TAPERED-BOX-NATIVE | SPEC-TAPERED-BOX, BKS-SC-TAPERED-BOX | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-tapered-box-native) | 2 | not collected (logical test): 2 |
| VER-LOFT-COMPOSITE-DATUM | SPEC-LOFT-COMPOSITE-DATUM, BKS-SC-LOFT-COMPOSITE-DATUM | [Finite extrusion of planar sources](../features/finite-extrusion/#ver-loft-composite-datum) | 1 | not collected (logical test): 1 |
| VER-LOFT-INTENT | SPEC-LOFT-SECTIONS, BKS-SC-LOFT-NATIVE | [Loft](../features/loft/#ver-loft-intent) | 1 | passed: 1 |
| VER-LOFT-APPLIED-PLAN | SPEC-LOFT-APPLIED, BKS-SC-LOFT-APPLIED | [Loft](../features/loft/#ver-loft-applied-plan) | 1 | passed: 2 |
| VER-LOFT-INVALID | SPEC-LOFT-INVALID | [Loft](../features/loft/#ver-loft-invalid) | 1 | passed: 1 |
| VER-SC-LOFT-EXAMPLE | features.loft, BKS-SC-LOFT-NATIVE | [Loft](../features/loft/#ver-sc-loft-example) | 1 | not collected (logical test): 1 |
| VER-SC-LOFT-SAVED-EDIT | SPEC-LOFT-SECTIONS, BKS-SC-LOFT-NATIVE | [Loft](../features/loft/#ver-sc-loft-saved-edit) | 1 | not collected (logical test): 1 |
| VER-SC-LOFT-HUB75-SEAM | BKS-SC-LOFT-NATIVE, BKS-SC-LOFT-APPLIED | [Loft](../features/loft/#ver-sc-loft-hub75-seam) | 1 | not collected (logical test): 1 |
| VER-PARAM-SET-SOURCE | SPEC-PARAM-SET, body.set, components.set | [Post-construction parameter changes](../features/parameter-edits/#ver-param-set-source) | 5 | passed: 6 |
| VER-PARAM-SET-IR | SPEC-PARAM-SET, BKS-SC-PARAM-SET | [Post-construction parameter changes](../features/parameter-edits/#ver-param-set-ir) | 2 | passed: 2 |
| VER-PARAM-SET-CYCLE | SPEC-PARAM-SET | [Post-construction parameter changes](../features/parameter-edits/#ver-param-set-cycle) | 1 | passed: 1 |
| VER-PARAM-SET-INVALID | SPEC-PARAM-SET | [Post-construction parameter changes](../features/parameter-edits/#ver-param-set-invalid) | 2 | passed: 8 |
| VER-PARAM-SET-SC-NATIVE | SPEC-PARAM-SET-RESULT, BKS-SC-PARAM-SET | [Post-construction parameter changes](../features/parameter-edits/#ver-param-set-sc-native) | 1 | not collected (logical test): 1 |
| VER-PARAM-SET-SC-FAILURE | SPEC-PARAM-SET-RESULT, BKS-SC-PARAM-SET | [Post-construction parameter changes](../features/parameter-edits/#ver-param-set-sc-failure) | 1 | not collected (logical test): 1 |
| VER-PARAM-SET-SWITCH | SPEC-PARAM-SET-SWITCH, BKS-SC-PARAM-SET-SWITCH, body.feature-suppress-when | [Post-construction parameter changes](../features/parameter-edits/#ver-param-set-switch) | 1 | not collected (logical test): 1 |
| VER-PARAM-SET-SWITCH-INVALID | SPEC-PARAM-SET-SWITCH | [Post-construction parameter changes](../features/parameter-edits/#ver-param-set-switch-invalid) | 2 | passed: 6 |
| VER-PLASTIC-RECEIVER | SPEC-PLASTIC-RECEIVER, features.plastic-at | [Native plastic features](../features/plastic/#ver-plastic-receiver) | 1 | passed: 4 |
| VER-PLASTIC-SYMBOLIC | SPEC-PLASTIC-DIMENSIONS, SPEC-PLASTIC-PLACEMENT, features.boss | [Native plastic features](../features/plastic/#ver-plastic-symbolic) | 1 | passed: 1 |
| VER-PLASTIC-INNER-FLOOR | SPEC-PLASTIC-INNER-FLOOR, features.plastic-on | [Native plastic features](../features/plastic/#ver-plastic-inner-floor) | 1 | passed: 1 |
| VER-PLASTIC-DIMENSIONS | SPEC-PLASTIC-DIMENSIONS | [Native plastic features](../features/plastic/#ver-plastic-dimensions) | 1 | passed: 6 |
| VER-SC-PLASTIC-POINT-LINEAGE | BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-point-lineage) | 1 | passed: 1 |
| VER-SC-PLASTIC-INVALID-LINEAGE | BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-invalid-lineage) | 1 | passed: 2 |
| VER-SC-PLASTIC-SAVED-EDIT | SPEC-PLASTIC-GEOMETRY, SPEC-PLASTIC-DIMENSIONS, BKS-SC-PLASTIC-NATIVE | [Native plastic features](../features/plastic/#ver-sc-plastic-saved-edit) | 1 | not collected (logical test): 1 |
| VER-SC-PLASTIC-SHELL-SUPPORT | SPEC-PLASTIC-INNER-FLOOR, BKS-SC-PLASTIC-FLOOR | [Native plastic features](../features/plastic/#ver-sc-plastic-shell-support) | 1 | not collected (logical test): 1 |
| VER-PRES-BODY-ORDER | SPEC-PRES-BODY, BKS-SC-PRES-ORDER | [Body and component material and appearance](../features/presentation/#ver-pres-body-order) | 1 | passed: 1 |
| VER-PRES-DENSITY | SPEC-PRES-VALUE | [Body and component material and appearance](../features/presentation/#ver-pres-density) | 1 | passed: 5 |
| VER-PRES-RGB | SPEC-PRES-VALUE | [Body and component material and appearance](../features/presentation/#ver-pres-rgb) | 1 | passed: 4 |
| VER-PRES-FINAL | SPEC-PRES-BODY | [Body and component material and appearance](../features/presentation/#ver-pres-final) | 1 | passed: 1 |
| VER-PRES-COPY-PLAN | SPEC-PRES-COPY, BKS-SC-PRES-ORDER | [Body and component material and appearance](../features/presentation/#ver-pres-copy-plan) | 1 | passed: 1 |
| VER-PRES-REPLACE | SPEC-PRES-BODY | [Body and component material and appearance](../features/presentation/#ver-pres-replace) | 1 | passed: 1 |
| VER-PRES-CONTEXT | SPEC-PRES-COMPONENT, SPEC-PRES-VALUE | [Body and component material and appearance](../features/presentation/#ver-pres-context) | 1 | passed: 1 |
| VER-PRES-FACTORY | SPEC-PRES-FACTORY | [Body and component material and appearance](../features/presentation/#ver-pres-factory) | 1 | passed: 1 |
| VER-PRES-EXPOSURE | SPEC-PRES-SEAL | [Body and component material and appearance](../features/presentation/#ver-pres-exposure) | 1 | passed: 5 |
| VER-PRES-LINK-INTENT | SPEC-PRES-SEAL, SPEC-PRES-OWNERSHIP | [Body and component material and appearance](../features/presentation/#ver-pres-link-intent) | 1 | passed: 1 |
| VER-PRES-PRECEDENCE-PLAN | SPEC-PRES-COMPONENT, SPEC-PRES-COPY, BKS-SC-PRES-ROOTS | [Body and component material and appearance](../features/presentation/#ver-pres-precedence-plan) | 1 | passed: 1 |
| VER-PRES-INVALID-COMPONENT | SPEC-PRES-VALUE, SPEC-PRES-COMPONENT | [Body and component material and appearance](../features/presentation/#ver-pres-invalid-component) | 1 | passed: 1 |
| VER-PRES-CONFIG-SEAL | SPEC-PRES-SEAL | [Body and component material and appearance](../features/presentation/#ver-pres-config-seal) | 1 | passed: 1 |
| VER-PRES-MULTIBODY-GUARD | SPEC-PRES-SCOPE, BKS-SC-PRES-ROOTS | [Body and component material and appearance](../features/presentation/#ver-pres-multibody-guard) | 1 | passed: 1 |
| VER-PRES-BODY-NATIVE | SPEC-PRES-BODY, BKS-SC-PRES-ORDER | [Body and component material and appearance](../features/presentation/#ver-pres-body-native) | 1 | not collected (logical test): 1 |
| VER-PRES-COPY-NATIVE | SPEC-PRES-COPY, BKS-SC-PRES-MATERIAL, BKS-SC-PRES-PERSIST | [Body and component material and appearance](../features/presentation/#ver-pres-copy-native) | 1 | not collected (logical test): 1 |
| VER-PRES-BODY-CONFLICT | BKS-SC-PRES-MATERIAL | [Body and component material and appearance](../features/presentation/#ver-pres-body-conflict) | 1 | not collected (logical test): 1 |
| VER-PRES-BODY-EXAMPLE | SPEC-PRES-BODY, BKS-SC-PRES-ORDER | [Body and component material and appearance](../features/presentation/#ver-pres-body-example) | 1 | not collected (logical test): 1 |
| VER-PRES-BODY-LINK | SPEC-PRES-OWNERSHIP, BKS-SC-PRES-ROOTS | [Body and component material and appearance](../features/presentation/#ver-pres-body-link) | 1 | not collected (logical test): 1 |
| VER-PRES-COMPONENT-NATIVE | SPEC-PRES-COMPONENT, SPEC-PRES-OWNERSHIP, BKS-SC-PRES-ROOTS, BKS-SC-PRES-MATERIAL, BKS-SC-PRES-PERSIST | [Body and component material and appearance](../features/presentation/#ver-pres-component-native) | 1 | not collected (logical test): 1 |
| VER-PRES-COMPONENT-CONFLICT | BKS-SC-PRES-MATERIAL | [Body and component material and appearance](../features/presentation/#ver-pres-component-conflict) | 1 | not collected (logical test): 1 |
| VER-PRES-COMPONENT-COPY | SPEC-PRES-COPY, SPEC-PRES-COMPONENT, BKS-SC-PRES-ROOTS | [Body and component material and appearance](../features/presentation/#ver-pres-component-copy) | 1 | not collected (logical test): 1 |
| VER-PRES-NAME-BOUNDS | SPEC-PRES-VALUE | [Body and component material and appearance](../features/presentation/#ver-pres-name-bounds) | 1 | passed: 7 |
| VER-PRES-EXISTING-CONFLICT | BKS-SC-PRES-MATERIAL | [Body and component material and appearance](../features/presentation/#ver-pres-existing-conflict) | 1 | not collected (logical test): 1 |
| VER-PRES-BAD-OBSERVATION | BKS-SC-PRES-OBSERVATION | [Body and component material and appearance](../features/presentation/#ver-pres-bad-observation) | 1 | passed: 5 |
| VER-PRES-IMMUTABLE-FACTORY | SPEC-PRES-IMMUTABLE-FACTORY | [Body and component material and appearance](../features/presentation/#ver-pres-immutable-factory) | 1 | passed: 1 |
| VER-REVOLVE-INTENT | SPEC-REVOLVE-INTENT, SPEC-REVOLVE-SWEEP, BKS-SC-REVOLVE-NATIVE | [Revolve](../features/revolve/#ver-revolve-intent) | 1 | passed: 1 |
| VER-REVOLVE-INVALID | SPEC-REVOLVE-INVALID | [Revolve](../features/revolve/#ver-revolve-invalid) | 1 | passed: 1 |
| VER-REVOLVE-APPLIED-PLAN | SPEC-REVOLVE-APPLIED, BKS-SC-REVOLVE-APPLIED | [Revolve](../features/revolve/#ver-revolve-applied-plan) | 1 | passed: 2 |
| VER-SC-REVOLVE-EXAMPLE | features.revolve, BKS-SC-REVOLVE-NATIVE | [Revolve](../features/revolve/#ver-sc-revolve-example) | 1 | not collected (logical test): 1 |
| VER-SC-REVOLVE-SAVED-EDIT | SPEC-REVOLVE-SWEEP, BKS-SC-REVOLVE-NATIVE | [Revolve](../features/revolve/#ver-sc-revolve-saved-edit) | 1 | not collected (logical test): 1 |
| VER-SC-REVOLVE-HUB75-PATTERN | SPEC-REVOLVE-APPLIED, BKS-SC-REVOLVE-APPLIED | [Revolve](../features/revolve/#ver-sc-revolve-hub75-pattern) | 1 | not collected (logical test): 1 |
| VER-SHAPE-INDEPENDENT | SPEC-SHAPE-INDEPENDENT | [Shape placement and composition](../features/shape-composition/#ver-shape-independent) | 1 | not collected (logical test): 1 |
| VER-SHAPE-JOIN-INTENT | SPEC-SHAPE-JOIN | [Shape placement and composition](../features/shape-composition/#ver-shape-join-intent) | 1 | passed: 1 |
| VER-SHAPE-CUT-INTERSECT-INTENT | SPEC-SHAPE-CUT-INTERSECT | [Shape placement and composition](../features/shape-composition/#ver-shape-cut-intersect-intent) | 1 | passed: 1 |
| VER-SHAPE-PLACE-ON | SPEC-SHAPE-PLACE-ON | [Shape placement and composition](../features/shape-composition/#ver-shape-place-on) | 1 | passed: 1 |
| VER-SHAPE-REFERENCE-OWNER | SPEC-SHAPE-REFERENCE-OWNER | [Shape placement and composition](../features/shape-composition/#ver-shape-reference-owner) | 1 | passed: 1 |
| VER-SHAPE-TOP-PROJECTION | SPEC-SHAPE-COMPOSITE-TOP, BKS-SC-SHAPE-TOP-SELECTION | [Shape placement and composition](../features/shape-composition/#ver-shape-top-projection) | 1 | passed: 1 |
| VER-SHAPE-TOP-AMBIGUITY | SPEC-SHAPE-COMPOSITE-TOP, BKS-SC-SHAPE-TOP-SELECTION | [Shape placement and composition](../features/shape-composition/#ver-shape-top-ambiguity) | 1 | not collected (logical test): 1 |
| VER-SHAPE-TOP-STEP | SPEC-SHAPE-JOIN, SPEC-SHAPE-PLACE-ON, SPEC-SHAPE-COMPOSITE-TOP | [Shape placement and composition](../features/shape-composition/#ver-shape-top-step) | 1 | not collected (logical test): 1 |
| VER-SHAPE-TOP-OFFSET-EDIT | SPEC-SHAPE-TOP-OFFSET-EDIT, BKS-SC-SHAPE-TOP-ATTACHMENT | [Shape placement and composition](../features/shape-composition/#ver-shape-top-offset-edit) | 1 | not collected (logical test): 1 |
| VER-SHAPE-SPLIT-CUT | BKS-SC-SHAPE-SPLIT-CUT | [Shape placement and composition](../features/shape-composition/#ver-shape-split-cut) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-BLANK-EDIT | SPEC-SHEET-BLANK, BKS-SC-SHEET-NATIVE | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-blank-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-CONTOUR-EDIT | SPEC-SHEET-CONTOUR, BKS-SC-SHEET-NATIVE | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-contour-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-EXAMPLE | features.sheet-metal, features.contour-flange, SPEC-SHEET-BLANK, SPEC-SHEET-CONTOUR | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-example) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-FOLD-EDIT | SPEC-SHEET-FOLD, BKS-SC-SHEET-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-fold-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-EDGE-EDIT | SPEC-SHEET-EDGE-FLANGE, BKS-SC-SHEET-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-edge-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-CONTINUATION-EXAMPLE | sketch.line, features.fold, features.flange, SPEC-SHEET-FOLD, SPEC-SHEET-EDGE-FLANGE | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-continuation-example) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-HEM-EDIT | SPEC-SHEET-HEM, BKS-SC-SHEET-ADDITIONAL-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-hem-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-PATH-EDIT | SPEC-SHEET-PATH-FLANGE, BKS-SC-SHEET-ADDITIONAL-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-path-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-PERFORATE-EDIT | SPEC-SHEET-PERFORATE, BKS-SC-SHEET-PERFORATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-perforate-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-ADDITIONAL-EXAMPLE | features.hem, features.path-flange, features.perforate, SPEC-SHEET-HEM, SPEC-SHEET-PATH-FLANGE, SPEC-SHEET-PERFORATE | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-additional-example) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-CUT-PATTERN-EDIT | SPEC-SHEET-CUT-PATTERN, BKS-SC-SHEET-CUT-PATTERN | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-cut-pattern-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-COMPONENT-EDIT | SPEC-SHEET-COMPONENT, BKS-SC-SHEET-COMPONENT | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-component-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-PHYSICAL-CUT-EDIT | SPEC-SHEET-PHYSICAL-CUT, BKS-SC-SHEET-PHYSICAL-CUT | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-physical-cut-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-CONTOUR-HOLE-EDIT | SPEC-SHEET-PHYSICAL-CUT, BKS-SC-SHEET-PHYSICAL-CUT | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-contour-hole-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-INDEPENDENT-SKETCH-PATTERNS | SPEC-SHEET-INDEPENDENT-SKETCH-PATTERNS, BKS-SC-SHEET-INDEPENDENT-SKETCH-PATTERNS | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-independent-sketch-patterns) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-MIXED-OWNER | SPEC-SHEET-MIXED-OWNER, BKS-SC-SHEET-MIXED-OWNER | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-mixed-owner) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-BRACKET-EDGE-NAMES | SPEC-SHEET-EDGE-FLANGE, SPEC-SHEET-HEM, BKS-SC-SHEET-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-bracket-edge-names) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-EDGE-BINDING | SPEC-SHEET-EDGE-FLANGE, SPEC-SHEET-HEM, BKS-SC-SHEET-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-edge-binding) | 2 | passed: 11 |
| VER-SC-SHEET-BRACKET-SEMANTIC | SPEC-SHEET-EDGE-FLANGE, SPEC-SHEET-HEM, BKS-SC-SHEET-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-bracket-semantic) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-EDGE-OWNER | SPEC-SHEET-EDGE-FLANGE, SPEC-SHEET-COMPONENT, BKS-SC-SHEET-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-edge-owner) | 1 | not collected (logical test): 1 |
| VER-SC-SHEET-BRACKET-STUB | SPEC-SHEET-EDGE-FLANGE, SPEC-SHEET-HEM, BKS-SC-SHEET-CONTINUATION, BKS-SC-SHEET-ADDITIONAL-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-bracket-stub) | 1 | passed: 3 |
| VER-SC-SHEET-NAMED-SKIN | SPEC-SHEET-EDGE-FLANGE, SPEC-SHEET-HEM, BKS-SC-SHEET-CONTINUATION | [Native sheet creation](../features/sheet-metal/#ver-sc-sheet-named-skin) | 1 | not collected (logical test): 1 |
| VER-SHELL-FRONTEND-INTENT | features.shell, SPEC-SHELL-EDITABLE-THICKNESS | [Shell](../features/shell/#ver-shell-frontend-intent) | 1 | passed: 1 |
| VER-SHELL-INVALID-OPENING | SPEC-SHELL-OPENING-VALIDATION | [Shell](../features/shell/#ver-shell-invalid-opening) | 1 | passed: 5 |
| VER-SHELL-INVALID-THICKNESS | SPEC-SHELL-OPENING-VALIDATION | [Shell](../features/shell/#ver-shell-invalid-thickness) | 1 | passed: 3 |
| VER-SC-SHELL-WIRE-BINDING | BKS-SC-SHELL-PARAMETERS | [Shell](../features/shell/#ver-sc-shell-wire-binding) | 1 | passed: 1 |
| VER-SC-SHELL-INVALID-BINDINGS | BKS-SC-SHELL-PARAMETERS | [Shell](../features/shell/#ver-sc-shell-invalid-bindings) | 2 | passed: 4 |
| VER-SC-SHELL-LINEAGE | BKS-SC-SHELL-LINEAGE, SPEC-SHELL-FACE-LINEAGE | [Shell](../features/shell/#ver-sc-shell-lineage) | 1 | passed: 1 |
| VER-SC-SHELL-NATIVE-WALL-EDIT | SPEC-SHELL-INWARD-WALL, SPEC-SHELL-EDITABLE-THICKNESS | [Shell](../features/shell/#ver-sc-shell-native-wall-edit) | 1 | not collected (logical test): 1 |
| VER-SC-SHELL-IMPOSSIBLE | SPEC-SHELL-OPENING-VALIDATION | [Shell](../features/shell/#ver-sc-shell-impossible) | 1 | not collected (logical test): 1 |
| VER-SHELL-NATIVE-FACE-SELECT | SPEC-SHELL-FACE-LINEAGE, BKS-SC-SHELL-LINEAGE | [Shell](../features/shell/#ver-shell-native-face-select) | 1 | not collected (logical test): 1 |
| VER-SHELL-NATIVE-ATTACHED-CUTS | SPEC-SHELL-FACE-ATTACHMENT | [Shell](../features/shell/#ver-shell-native-attached-cuts) | 1 | not collected (logical test): 1 |
| VER-SHELL-NATIVE-RIM | SPEC-SHELL-RIM-EDGE | [Shell](../features/shell/#ver-shell-native-rim) | 1 | not collected (logical test): 1 |
| VER-SHELL-PAIR-INTENT | geometry.edges, SPEC-SHELL-RIM-EDGE | [Named Boolean join-edge provenance](../features/boolean-join-edges/#ver-shell-pair-intent), [Shell](../features/shell/#ver-shell-pair-intent) | 1 | passed: 1 |
| VER-SHELL-ADDITIVE-LINEAGE | BKS-SC-SHELL-ADDITIVE-LINEAGE, SPEC-SHELL-FACE-ATTACHMENT | [Shell](../features/shell/#ver-shell-additive-lineage) | 1 | not collected (logical test): 1 |
| VER-SHELL-PUBLIC-EXAMPLE | features.shell, SPEC-SHELL-INWARD-WALL | [Shell](../features/shell/#ver-shell-public-example) | 1 | not collected (logical test): 1 |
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
| VER-SOLPAT-NATIVE-EXAMPLES | SPEC-SOLPAT-BODY, SPEC-SOLPAT-PLACEMENT, SPEC-SOLPAT-PATH, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-examples) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-NATIVE-DIRECT-HOLE | SPEC-SOLPAT-SOURCE, BKS-SC-SOLPAT-FEATURE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-direct-hole) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-NATIVE-VENT | BKS-SC-SOLPAT-FEATURE, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-vent) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-NATIVE-COMPOSED | SPEC-SOLPAT-COMPOSED, BKS-SC-SOLPAT-COMPOSED, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-composed) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-NATIVE-PLATE | SPEC-SOLPAT-SOURCE, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-plate) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-NATIVE-LINEAR-ALIGNMENT | SPEC-SOLPAT-BODY, SPEC-SOLPAT-PLACEMENT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-linear-alignment) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-CIRCULAR-PHASE | SPEC-SOLPAT-PLACEMENT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-circular-phase) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-PATH-ORIENTATION | SPEC-SOLPAT-PATH | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-path-orientation) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-GENERIC-SOURCE | SPEC-SOLPAT-SOURCE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-generic-source) | 1 | passed: 20 |
| VER-SOLPAT-MODIFIER-SCOPE | SPEC-SOLPAT-SOURCE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-modifier-scope) | 1 | passed: 2 |
| VER-SOLPAT-ADDITIVE-SCOPE | BKS-SC-SOLPAT-ADDITIVE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-additive-scope) | 1 | passed: 4 |
| VER-SOLPAT-NATIVE-ADDITIVE | SPEC-SOLPAT-ADDITIVE, BKS-SC-SOLPAT-ADDITIVE, SPEC-SOLPAT-EDIT | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-native-additive) | 1 | not collected (logical test): 1 |
| VER-SOLPAT-RESULT-EFFECT | BKS-SC-SOLPAT-BODY, BKS-SC-SOLPAT-FEATURE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-result-effect) | 1 | passed: 2 |
| VER-SOLPAT-COUNT-ONE-EDIT | SPEC-SOLPAT-COUNT-ONE, BKS-SC-SOLPAT-COUNT-ONE | [Solid body and feature patterns](../features/solid-patterns/#ver-solpat-count-one-edit) | 1 | not collected (logical test): 1 |
| VER-BOX-NATIVE-GEOMETRY | SPEC-BOX-GEOMETRY | [Box](../primitives3d/box/#ver-box-native-geometry) | 1 | not collected (logical test): 1 |
| VER-BOX-API-DIMENSIONS | primitives3d.box, SPEC-BOX-DIMENSIONS | [Box](../primitives3d/box/#ver-box-api-dimensions) | 1 | passed: 30 |
| VER-BOX-IR-DIMENSIONS | SPEC-BOX-DIMENSIONS | [Box](../primitives3d/box/#ver-box-ir-dimensions) | 1 | passed: 30 |
| VER-BOX-ANCHOR-SELECTION | SPEC-BOX-ANCHOR-SELECTION | [Box](../primitives3d/box/#ver-box-anchor-selection) | 1 | passed: 1 |
| VER-SC-BOX-LITERAL-PLACEMENT | BKS-SC-BOX-LITERAL-PLACEMENT | [Box](../primitives3d/box/#ver-sc-box-literal-placement) | 1 | passed: 2 |
| VER-SC-BOX-ANCHOR-EDIT | BKS-SC-BOX-PLACEMENT, SPEC-BOX-ANCHOR | [Box](../primitives3d/box/#ver-sc-box-anchor-edit) | 1 | not collected (logical test): 1 |
| VER-BOX-API-INTENT | primitives3d.box | [Box](../primitives3d/box/#ver-box-api-intent) | 1 | passed: 1 |
| VER-HOLE-ORDER-POSE | SPEC-HOLE-COMPOSITION-ORDER, SPEC-HOLE-ROTATION, SPEC-HOLE-PARAMETERS | [Hole composition](../primitives3d/hole-composition/#ver-hole-order-pose) | 1 | passed: 1 |
| VER-HOLE-MIXED-ROTATION | SPEC-HOLE-ROTATION | [Hole composition](../primitives3d/hole-composition/#ver-hole-mixed-rotation) | 1 | passed: 1 |
| VER-HOLE-OPTIONS-APPLICATION | SPEC-HOLE-COMPOSITION-ORDER, SPEC-HOLE-PARAMETERS | [Hole composition](../primitives3d/hole-composition/#ver-hole-options-application) | 1 | passed: 1 |
| VER-HOLE-COPY-IDENTITY | SPEC-HOLE-COPY-IDENTITY | [Hole composition](../primitives3d/hole-composition/#ver-hole-copy-identity) | 1 | passed: 2 |
| VER-HOLE-INVALID-INTENT | SPEC-HOLE-UNSUPPORTED | [Hole composition](../primitives3d/hole-composition/#ver-hole-invalid-intent) | 1 | passed: 1 |
| VER-HOLE-UNSUPPORTED-PATTERN | SPEC-HOLE-UNSUPPORTED | [Hole composition](../primitives3d/hole-composition/#ver-hole-unsupported-pattern) | 1 | passed: 4 |
| VER-SC-HOLE-NATIVE-SEATS | BKS-SC-HOLE-ORDERED-NATIVE | [Hole composition](../primitives3d/hole-composition/#ver-sc-hole-native-seats) | 1 | not collected (logical test): 1 |
| VER-SC-HOLE-PUBLIC-EXAMPLE | BKS-SC-HOLE-ORDERED-NATIVE | [Hole composition](../primitives3d/hole-composition/#ver-sc-hole-public-example) | 1 | not collected (logical test): 1 |
| VER-ROUND-SPHERE-ALIAS | SPEC-ROUND-ALIASES, primitives3d.sphere | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-round-sphere-alias) | 1 | passed: 1 |
| VER-ROUND-EQUIVALENT | SPEC-ROUND-ALIASES, SPEC-ROUND-CONE-TIP | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-round-equivalent) | 1 | passed: 1 |
| VER-ROUND-INVALID | SPEC-ROUND-VALIDATION, SPEC-ROUND-CONE-TIP | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-round-invalid) | 1 | passed: 18 |
| VER-ROUND-SYMBOLIC | SPEC-ROUND-SYMBOLIC | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-round-symbolic) | 1 | passed: 1 |
| VER-SC-ROUND-SAVED-EDIT | BKS-SC-ROUND-SAVED-EDIT | [Round primitive size conventions](../primitives3d/round-dimensions/#ver-sc-round-saved-edit) | 1 | not collected (logical test): 1 |
| VER-DRILL-SIGNED-AXIS | SPEC-DRILL-DIRECTION | [Single hole family](../primitives3d/single-hole/#ver-drill-signed-axis) | 1 | passed: 3 |
| VER-DRILL-PLAN | SPEC-DRILL-APPLY, SPEC-DRILL-EXTENT, BKS-SC-DRILL-WIRE | [Single hole family](../primitives3d/single-hole/#ver-drill-plan) | 1 | passed: 2 |
| VER-DRILL-PARAMETER | SPEC-DRILL-EDIT, BKS-SC-DRILL-PATTERN | [Single hole family](../primitives3d/single-hole/#ver-drill-parameter) | 1 | passed: 1 |
| VER-DRILL-BAD-DIAMETER | SPEC-DRILL-SIZE | [Single hole family](../primitives3d/single-hole/#ver-drill-bad-diameter) | 1 | passed: 3 |
| VER-DRILL-PLACEMENT | SPEC-DRILL-APPLY, SPEC-DRILL-ENTRY, BKS-SC-DRILL-WIRE | [Single hole family](../primitives3d/single-hole/#ver-drill-placement) | 1 | passed: 1 |
| VER-DRILL-OPTIONS | SPEC-DRILL-OPTIONS, BKS-SC-DRILL-WIRE | [Single hole family](../primitives3d/single-hole/#ver-drill-options) | 1 | passed: 3 |
| VER-DRILL-FACE-OWNER | SPEC-DRILL-FACE | [Single hole family](../primitives3d/single-hole/#ver-drill-face-owner) | 1 | passed: 1 |
| VER-DRILL-RADIUS | SPEC-DRILL-SIZE, SPEC-DRILL-EDIT | [Single hole family](../primitives3d/single-hole/#ver-drill-radius) | 1 | passed: 1 |
| VER-DRILL-BAD-SIZE | SPEC-DRILL-SIZE | [Single hole family](../primitives3d/single-hole/#ver-drill-bad-size) | 1 | passed: 7 |
| VER-DRILL-AFTER-FILLET | SPEC-DRILL-APPLY, SPEC-DRILL-FACE | [Single hole family](../primitives3d/single-hole/#ver-drill-after-fillet) | 1 | passed: 1 |
| VER-DRILL-API-OWNER | SPEC-DRILL-APPLY | [Single hole family](../primitives3d/single-hole/#ver-drill-api-owner) | 1 | passed: 1 |
| VER-DRILL-EXTENT | SPEC-DRILL-EXTENT | [Single hole family](../primitives3d/single-hole/#ver-drill-extent) | 1 | passed: 4 |
| VER-DRILL-ENTRY-INTERIOR | BKS-SC-DRILL-GUARD | [Single hole family](../primitives3d/single-hole/#ver-drill-entry-interior) | 1 | passed: 1 |
| VER-DRILL-ENTRY-MISSING | BKS-SC-DRILL-GUARD | [Single hole family](../primitives3d/single-hole/#ver-drill-entry-missing) | 1 | passed: 1 |
| VER-DRILL-ENTRY-RAYS | BKS-SC-DRILL-GUARD | [Single hole family](../primitives3d/single-hole/#ver-drill-entry-rays) | 1 | passed: 1 |
| VER-DRILL-NORMAL-NATIVE | SPEC-DRILL-ENTRY, BKS-SC-DRILL-GUARD, BKS-SC-DRILL-WIRE | [Single hole family](../primitives3d/single-hole/#ver-drill-normal-native) | 1 | not collected (logical test): 1 |
| VER-DRILL-BAD-ENTRY-NATIVE | SPEC-DRILL-ENTRY, BKS-SC-DRILL-GUARD | [Single hole family](../primitives3d/single-hole/#ver-drill-bad-entry-native) | 1 | not collected (logical test): 1 |
| VER-DRILL-ABSOLUTE-EDIT | SPEC-DRILL-EDIT, BKS-SC-DRILL-EDIT | [Single hole family](../primitives3d/single-hole/#ver-drill-absolute-edit) | 1 | not collected (logical test): 1 |
| VER-DRILL-DEPTH-EDIT | SPEC-DRILL-EXTENT, SPEC-DRILL-EDIT, BKS-SC-DRILL-EDIT | [Single hole family](../primitives3d/single-hole/#ver-drill-depth-edit) | 1 | not collected (logical test): 1 |
| VER-DRILL-VARIANTS | SPEC-DRILL-OPTIONS, BKS-SC-DRILL-GEOMETRY | [Single hole family](../primitives3d/single-hole/#ver-drill-variants) | 1 | not collected (logical test): 1 |
| VER-DRILL-FACE-EDIT | SPEC-DRILL-FACE, SPEC-DRILL-EDIT, BKS-SC-DRILL-EDIT | [Single hole family](../primitives3d/single-hole/#ver-drill-face-edit) | 1 | not collected (logical test): 1 |
| VER-DRILL-PATTERN | BKS-SC-DRILL-PATTERN | [Single hole family](../primitives3d/single-hole/#ver-drill-pattern) | 1 | not collected (logical test): 1 |
| VER-DRILL-TARGET-NATIVE | SPEC-DRILL-FACE, BKS-SC-DRILL-GEOMETRY | [Single hole family](../primitives3d/single-hole/#ver-drill-target-native) | 1 | not collected (logical test): 1 |
| VER-TUBE-ROUND-INTENT | SPEC-TUBE-ROUND | [Tube family](../primitives3d/tube-family/#ver-tube-round-intent) | 1 | passed: 3 |
| VER-TUBE-RECT-INTENT | SPEC-TUBE-RECT | [Tube family](../primitives3d/tube-family/#ver-tube-rect-intent) | 1 | passed: 1 |
| VER-TUBE-OVAL-ANCHOR | SPEC-TUBE-OVAL | [Tube family](../primitives3d/tube-family/#ver-tube-oval-anchor) | 1 | passed: 1 |
| VER-TUBE-INVALID | SPEC-TUBE-VALIDATION | [Tube family](../primitives3d/tube-family/#ver-tube-invalid) | 1 | passed: 6 |
| VER-SC-TUBE-FACTORY-EXAMPLES | BKS-SC-TUBE-SHELL, SPEC-TUBE-ROUND, SPEC-TUBE-RECT, SPEC-TUBE-OVAL | [Tube family](../primitives3d/tube-family/#ver-sc-tube-factory-examples) | Unmapped | — |
| VER-SC-TUBE-FACTORY-SAVED-EDITS | BKS-SC-TUBE-SHELL, SPEC-TUBE-SAVED-GEOMETRY | [Tube family](../primitives3d/tube-family/#ver-sc-tube-factory-saved-edits) | Unmapped | — |
| VER-CMIRROR-OWNED-COPY | SPEC-CMIRROR-INDEPENDENT, SPEC-CMIRROR-REFLECT | [Independent contour copy and mirror](../shape2d/contour-transformations/#ver-cmirror-owned-copy) | 1 | passed: 1 |
| VER-CMIRROR-STANDALONE | SPEC-CMIRROR-REFLECT, SPEC-CMIRROR-INDEPENDENT | [Independent contour copy and mirror](../shape2d/contour-transformations/#ver-cmirror-standalone) | 1 | passed: 1 |
| VER-CMIRROR-INVALID-OWNER | SPEC-CMIRROR-OWNER | [Independent contour copy and mirror](../shape2d/contour-transformations/#ver-cmirror-invalid-owner) | 1 | passed: 1 |
| VER-SC-CMIRROR-REOPEN | BKS-SC-CMIRROR-CONTOURS, SPEC-CMIRROR-NATIVE | [Independent contour copy and mirror](../shape2d/contour-transformations/#ver-sc-cmirror-reopen) | 1 | not collected (logical test): 1 |
| VER-FRAME-INTENT | SPEC-FRAME-ORIGIN, SPEC-FRAME-ROTATION, BKS-SC-FRAME-CREATE | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-intent) | 1 | passed: 1 |
| VER-FRAME-LEGACY-OFFSET | SPEC-FRAME-OFFSET | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-legacy-offset) | 1 | passed: 3 |
| VER-FRAME-INVALID | SPEC-FRAME-VALIDATION | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-invalid) | 1 | passed: 6 |
| VER-SC-FRAME-SAVED-EDIT | SPEC-FRAME-EXTRUSION, BKS-SC-FRAME-EXTRUSION | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-sc-frame-saved-edit) | 1 | not collected (logical test): 1 |
| VER-FRAME-EULER-ORDER | SPEC-FRAME-ROTATION | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-euler-order) | 1 | passed: 3 |
| VER-FRAME-SUPPORT-LIMITS | SPEC-FRAME-VALIDATION, SPEC-FRAME-LIMITS | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-support-limits) | 1 | passed: 10 |
| VER-FRAME-REUSABLE-INTENT | SPEC-FRAME-REUSABLE, SPEC-FRAME-REUSABLE-REFLECTION | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-reusable-intent) | 4 | passed: 11 |
| VER-SC-FRAME-REUSABLE-RAW | BKS-SC-FRAME-REUSABLE | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-sc-frame-reusable-raw) | 1 | not collected (logical test): 1 |
| VER-SC-FRAME-REUSABLE-OWNER | BKS-SC-FRAME-REUSABLE | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-sc-frame-reusable-owner) | 1 | not collected (logical test): 1 |
| VER-FRAME-REUSABLE-PUBLIC | SPEC-FRAME-REUSABLE, SPEC-FRAME-REUSABLE-REFLECTION, BKS-SC-FRAME-REUSABLE | [Positioned and rotated construction planes](../sketch/construction-plane/#ver-frame-reusable-public) | 3 | not collected (logical test): 3 |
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
| VER-SKPAT-NATIVE-SAVED-EXAMPLES | SPEC-SKPAT-COUNTS, SPEC-SKPAT-MIRROR, SPEC-SKPAT-SAVED | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-saved-examples) | 1 | not collected (logical test): 1 |
| VER-SKPAT-NATIVE-SUPPRESSION | SPEC-SKPAT-SUPPRESSION, BKS-SC-SKPAT-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-suppression) | 1 | not collected (logical test): 1 |
| VER-SKPAT-NATIVE-UNEQUAL-PITCH | SPEC-SKPAT-COUNTS, SPEC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-unequal-pitch) | 1 | not collected (logical test): 1 |
| VER-SKPAT-NATIVE-QUADRANTS | SPEC-SKPAT-MIRROR, SPEC-SKPAT-SAVED | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-quadrants) | 1 | not collected (logical test): 1 |
| VER-SKPAT-NATIVE-LINEAR-ALIGNMENT | SPEC-SKPAT-ALIGNMENT, BKS-SC-SKPAT-ALIGNMENT | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-linear-alignment) | 1 | not collected (logical test): 1 |
| VER-SKPAT-NATIVE-ANGULAR-GRID | SPEC-SKPAT-ALIGNMENT, SPEC-SKPAT-CIRCULAR | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-angular-grid) | 1 | not collected (logical test): 1 |
| VER-SKPAT-NATIVE-MIXED-MIRROR | SPEC-SKPAT-MIRROR, SPEC-SKPAT-SOURCE | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-native-mixed-mirror) | 1 | not collected (logical test): 1 |
| VER-SKPAT-AUTO-IR | SPEC-SKPAT-AUTO-SUPPRESSION, BKS-SC-SKPAT-AUTO-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-auto-ir) | 1 | passed: 1 |
| VER-SKPAT-AUTO-INVALID | SPEC-SKPAT-AUTO-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-auto-invalid) | 2 | passed: 9 |
| VER-SKPAT-AUTO-SAVED | SPEC-SKPAT-AUTO-SUPPRESSION, BKS-SC-SKPAT-AUTO-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-auto-saved) | 1 | not collected (logical test): 1 |
| VER-SKPAT-AUTO-EDIT-DOMAIN | SPEC-SKPAT-AUTO-SUPPRESSION, BKS-SC-SKPAT-AUTO-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-auto-edit-domain) | 1 | not collected (logical test): 1 |
| VER-SKPAT-AUTO-SHEET | SPEC-SKPAT-AUTO-SUPPRESSION, BKS-SC-SKPAT-AUTO-SUPPRESSION | [Sketch patterns and mirrors](../sketch/patterns/#ver-skpat-auto-sheet) | 1 | not collected (logical test): 1 |
| VER-PROFSEL-POINT-WIRE | BKS-SC-PROFSEL-POINT | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-point-wire) | 1 | passed: 1 |
| VER-PROFSEL-INVALID-POINTS | SPEC-PROFSEL-VALIDATION | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-invalid-points) | 1 | passed: 4 |
| VER-PROFSEL-GRID-INTENT | SPEC-PROFSEL-GRID | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-grid-intent) | 1 | passed: 1 |
| VER-PROFSEL-FOREIGN-GRID | SPEC-PROFSEL-VALIDATION | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-foreign-grid) | 1 | passed: 1 |
| VER-PROFSEL-NATIVE-GRID-COUNT | SPEC-PROFSEL-GRID, SPEC-PROFSEL-EDIT | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-native-grid-count) | 1 | not collected (logical test): 1 |
| VER-PROFSEL-NATIVE-NESTED-POINTS | SPEC-PROFSEL-POINT, BKS-SC-PROFSEL-POINT | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-native-nested-points) | 1 | not collected (logical test): 1 |
| VER-PROFSEL-INVALID-GRID | SPEC-PROFSEL-VALIDATION | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-invalid-grid) | 1 | passed: 7 |
| VER-PROFSEL-NATIVE-IDENTITIES | BKS-SC-PROFSEL-GRID, SPEC-PROFSEL-EDIT | [Sketch profile selection](../sketch/profile-selection/#ver-profsel-native-identities) | 1 | not collected (logical test): 1 |
| VER-BMIRROR-INTENT | SPEC-BMIRROR-PLANE, SPEC-BMIRROR-OWNER | [Body mirror](../transformations/mirror/#ver-bmirror-intent) | 1 | passed: 3 |
| VER-BMIRROR-ROOT | SPEC-BMIRROR-OWNER | [Body mirror](../transformations/mirror/#ver-bmirror-root) | 1 | passed: 1 |
| VER-BMIRROR-INVALID-PLANE | SPEC-BMIRROR-PLANE | [Body mirror](../transformations/mirror/#ver-bmirror-invalid-plane) | 1 | passed: 1 |
| VER-BMIRROR-FOREIGN-OWNER | SPEC-BMIRROR-OWNER | [Body mirror](../transformations/mirror/#ver-bmirror-foreign-owner) | 1 | passed: 1 |
| VER-SC-BMIRROR-INVALID-RESULT | BKS-SC-BMIRROR-HISTORY | [Body mirror](../transformations/mirror/#ver-sc-bmirror-invalid-result) | 1 | passed: 4 |
| VER-SC-BMIRROR-NATIVE-EXAMPLES | SPEC-BMIRROR-PLANE, SPEC-BMIRROR-HISTORY, BKS-SC-BMIRROR-HISTORY | [Body mirror](../transformations/mirror/#ver-sc-bmirror-native-examples) | 1 | not collected (logical test): 1 |
| VER-BMIRROR-OCCURRENCE-PLACEMENT | SPEC-BMIRROR-PLANE | [Body mirror](../transformations/mirror/#ver-bmirror-occurrence-placement) | 1 | not collected (logical test): 1 |
| VER-BMIRROR-DEPENDENT-RESULT | BKS-SC-BMIRROR-HISTORY | [Body mirror](../transformations/mirror/#ver-bmirror-dependent-result) | 1 | passed: 1 |
| VER-BMIRROR-DEPENDENT-NATIVE | SPEC-BMIRROR-HISTORY, BKS-SC-BMIRROR-HISTORY | [Body mirror](../transformations/mirror/#ver-bmirror-dependent-native) | 1 | not collected (logical test): 1 |
| VER-BMIRROR-EXACT-PLAN | BKS-SC-BMIRROR-HISTORY | [Body mirror](../transformations/mirror/#ver-bmirror-exact-plan) | 1 | passed: 1 |
| VER-BMIRROR-PURE-RESULT | BKS-SC-BMIRROR-HISTORY | [Body mirror](../transformations/mirror/#ver-bmirror-pure-result) | 1 | passed: 1 |
| VER-OCCURRENCE-EDITABLE-IR | SPEC-OCCURRENCE-EDITABLE-TRANSLATION | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-editable-ir) | 1 | passed: 1 |
| VER-OCCURRENCE-EDITABLE-NATIVE | SPEC-OCCURRENCE-EDITABLE-TRANSLATION, BKS-SC-OCCURRENCE-EDITABLE-TRANSLATION | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-editable-native) | 1 | not collected (logical test): 1 |
| VER-OCCURRENCE-COPY-POSE | SPEC-OCCURRENCE-COPY-POSE | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-copy-pose) | 1 | passed: 1 |
| VER-OCCURRENCE-OWNERSHIP | SPEC-OCCURRENCE-OWNERSHIP, BKS-SC-OCCURRENCE-OWNERSHIP | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-ownership) | 1 | passed: 4 |
| VER-OCCURRENCE-DEFERRED-NATIVE | SPEC-OCCURRENCE-OWNERSHIP, BKS-SC-OCCURRENCE-REALIZATION-ORDER, BKS-SC-OCCURRENCE-OWNERSHIP | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-deferred-native) | 1 | not collected (logical test): 1 |
| VER-OCCURRENCE-COPY-INHERITED-NATIVE | SPEC-OCCURRENCE-COPY-POSE, BKS-SC-OCCURRENCE-REALIZATION-ORDER | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-copy-inherited-native) | 1 | not collected (logical test): 1 |
| VER-OCCURRENCE-COPY-ORDER | BKS-SC-OCCURRENCE-REALIZATION-ORDER, SPEC-OCCURRENCE-OWNERSHIP | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-copy-order) | 1 | not collected (logical test): 1 |
| VER-OCCURRENCE-INSTANCE-REUSE | SPEC-OCCURRENCE-INSTANCE | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-instance-reuse) | 1 | passed: 1 |
| VER-OCCURRENCE-INSTANCE-NATIVE | SPEC-OCCURRENCE-INSTANCE, BKS-SC-OCCURRENCE-INSTANCE, SPEC-PRES-IMMUTABLE-FACTORY | [Body and component material and appearance](../features/presentation/#ver-occurrence-instance-native), [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-instance-native) | 1 | not collected (logical test): 1 |
| VER-OCCURRENCE-INSTANCE-EDITABLE | SPEC-OCCURRENCE-INSTANCE, BKS-SC-OCCURRENCE-INSTANCE, SPEC-OCCURRENCE-EDITABLE-TRANSLATION | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-instance-editable) | 1 | not collected (logical test): 1 |
| VER-OCCURRENCE-REVOLUTE-SOURCE | SPEC-OCCURRENCE-REVOLUTE | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-revolute-source) | 4 | passed: 19 |
| VER-OCCURRENCE-REVOLUTE-NATIVE | SPEC-OCCURRENCE-REVOLUTE, BKS-SC-OCCURRENCE-REVOLUTE | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-revolute-native) | 1 | not collected (logical test): 1 |
| VER-OCCURRENCE-REVOLUTE-STUB | SPEC-OCCURRENCE-REVOLUTE, BKS-SC-OCCURRENCE-REVOLUTE | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-revolute-stub) | 1 | passed: 6 |
| VER-OCCURRENCE-REVOLUTE-BINDING | SPEC-OCCURRENCE-REVOLUTE, BKS-SC-OCCURRENCE-REVOLUTE | [Typed occurrence translation](../transformations/occurrence-placement/#ver-occurrence-revolute-binding) | 1 | passed: 9 |
