# Change 0249 — Sketch pattern saved center proof

Refs #374 (T10), accepted S110 source
`a77105bfe7f81c0ecb9ad80f1365255fe07bf8d1`; working base
`604cdeb187559dfc27331ba2bfb0fc314ce0e13f`.

## Objective and scope

The documented sketch-pattern native cases prove expected IR, volume,
count, radius, reopen consistency and saved parameter edits. Rectangular
growth currently checks surviving identities and positions, not the
complete independent grid. Circular edits check radius but not angular
spacing or distinct positions. Mirror edits check final symmetry but
not the initial pair. These gaps can be closed using the already
observed sketch centers.

## Ordered work and acceptance

1. Preserve all existing assertions, test IDs, model inputs, native
   commands, edits and saved evidence. Add exact independent coordinate
   sets for rectangular 9 by 7 and 11 by 7 grids (76 mm pitch),
   circular four and six evenly spaced points (30 mm radius, with the
   existing six-decimal observation normalization), and initial
   mirror centers at Y = ±20 mm. The existing final ±25 mm check remains.
2. Keep the existing VER ID and links; extend its criteria to describe
   the strengthened observed geometry. This is a T10 quality change,
   separate from T09 ownership migration. No production, scope,
   infrastructure, marker or historical evidence changes.
3. Local replay of accepted artifact 15996419462 confirms the independent
   expected center sets in the three initial and edited examples.
   This is a read-only check, not candidate qualification.
4. Run cheap source gates then full native qualification. Compare
   collected nodes, TEST/VER links and tool-command sequences with
   accepted S110. No extra CAD calls or cases are expected.
5. Coordinate integration in the next compatible modeling milestone;
   do not merge on archived S110.

Status: candidate qualification pending.
