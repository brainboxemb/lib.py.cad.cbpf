# Step0005 — Common Shape and composite execution

Implements the approved three-use-case design (change 0016). Public
Box, move and union syntax is unchanged. The frontend holds one immutable
ShapeIR with primitive or Boolean geometry and a common position.
The SolidCraft adapter lowers connected primitive unions to one native
body, binding each additive operation to the observed result identity.
The same SolidCraftBackend runs with a real or scripted connector.
Scripted execution is simulated, never native geometry. S1–S4 are retained unchanged.

Configure a scripted connector through the library or with
`--backend solidcraft --connector-fixture examples/connector-fixture.json`.
The fixture contains independently specified protocol exchanges.

Read [architecture](../docs/design/shape-ir-backend.md) and
[change 0016](../docs/changes/0016-shape-composition.md). Native evidence
is produced by qualification, not asserted by this README.
