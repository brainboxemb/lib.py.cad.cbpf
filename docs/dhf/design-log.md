# Step0141 — Shared applied-operation selection (Draft)

[Change 0407](changes/0407-shared-applied-operation-selection.md), issue #947.
S140 baseline DEV is e13ef0d45088fe1edb238e3d8f03b99a656af1f3.

## Design

Reuse receiver-history identity and eligibility. Encode selected exact
snapshots to canonical timeline offsets and decode offsets to exact
snapshots in a common neutral owner. Existing patterns use this contract.
Preserve existing public syntax, serialization, legacy selectors, error
diagnostics and body boundaries. No new public feature or backend changes.

## Production comparison

Pinned SCPF stable bd9f4a4749c72be115eec78637ebf75667770cb1 uses Shape
or a list of Shapes for rectangular and circular feature selection.
CBPF retains its current public selection contract. This is internal
preparation, not a new CAD capability or parity claim. No migration.

## Limits and verification

The existing feature eligibility rules remain unchanged. Direct feature
mirror and recursive repetition are separate future steps; no new
multi-body or geometry reference contracts. New unit cases cover exact
identity, canonical offsets, singleton selection, invalid offsets,
eligibility and body boundaries. Existing pattern/translation tests
remain unchanged. Focused run 48964989668 on 6e462692 passed all 1,483
unit cases and static/documentation contracts. Full current-head checks
and integration evidence remain pending.
