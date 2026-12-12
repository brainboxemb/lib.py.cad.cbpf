# Step0144 — Multi-command feature groups (Draft)

[Change 0410](changes/0410-multi-command-feature-groups.md), issue #947.
S143 accepted at e954c092; permanent run 48971424922, Extended 48971943231
and identical-tree snapshot 2d84cfaa verified before product implementation.

## Design

Reuse the existing exact logical-source spans and ordered observed feature
binding. A composed cut may contribute more than one target-bound command
to an explicit group. Independent tool bodies, missing/duplicate indices
and foreign receiver history remain excluded. Permit a complete selected
cylinder join followed by cut(s) and modifiers for rectangular feature
patterns and feature mirrors. Keep legacy immediate additive cases and
reject partial dependent groups, unrelated transforms and unsupported
tool types. No public API or IR serialization change.

## Verification

Twelve test-first command-plan cases plus real geometry and controlled
response tests. Existing SolidCraft 0.61.0 upstream patterns_tests.rs
3320, 3344 and 3507 support the dependent join/cut direction; the CBPF
tests must verify the exact selected geometry independently.
Focused run 48973693933 passed 1,566 unit, 475 source integration and 27 selected CAD cases. All seven new measured cases and sixteen new unit cases passed. Full Ready and permanent evidence pending. Consumer slot-rim provenance
and catalog adoption remain separate.
