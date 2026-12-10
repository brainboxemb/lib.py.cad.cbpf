# Change 0349 — Link the separating-cut verification to the existing test

Issue #756, parent #374 (T10). Based on accepted S133 evidence in build/dev 8cf66ee333af218ae236f2a97e0d6810791ffe8c, step0133. I018/I019 source accepted at 97b5eeac. No modeling step.

## Problem and design impact

VER-SHAPE-SPLIT-CUT is unmapped even though the exact existing split_cut case passed and retained two closed 10000 mm³ solids with the specified bounds and equality after reopening. The same parameterized function also tests empty intersection, a distinct rejection contract. The literal function-level marker applies to all of its cases; do not mark the mixed function or extend the metadata schema.

Separate the split case into an explicit named test and keep the original empty_intersection node identity. Preserve actual independently expected bounds, body count, volume, identity, saved-model equality, diagnostic handling, logs, traces and artifact paths. The split case will use the existing workspace fixture, which calls the same runtime command helper. Keep both cases in the same legacy module and primary scope; do not migrate the entire module or change unrelated declarations. No product, API, backend, runtime, qualification inventory, or public empty-result contract change.

## Ordered work and acceptance

1. Confirm exact current evidence, source, marker semantics and composition proof paths before implementation. This record and #756 establish the intended narrow correction.
2. Keep test_native_boolean_cardinality[empty_intersection] as an unchanged behavior witness; remove the now-unreachable split branch. Add test_split_cut with TEST-SHAPE-SPLIT-CUT linked only to VER-SHAPE-SPLIT-CUT. Replace exactly the old split-cut proof node in composition.yml; preserve the empty proof and existing check descriptions.
3. Review the explicit assertions and evidence paths against the original two parameter branches. Confirm exact collection mapping: one old split node to one new split node, empty node unchanged; no additional/omitted test. Use cheap source checks first and the existing full Ready qualification at a compatible integration boundary. No separate expensive probe needed solely to repeat the already observed geometry.
4. Compare accepted JUnit identities/outcomes, source and observed verification records, and exact split model bounds/volume and reopen trace. Expect one previously unmapped VER to gain actual evidence only after qualification. Do not mark the two held Tube obligations as passed. Retain immutable S133 evidence and tags.

Coordinate with S134 #755; no overlapping in-flight changes in this module or composition.yml were observed when preparing the change. Keep I020 draft while prior permanent acceptance is in progress. Do not race the modeling acceptance boundary.
