# Change 0254 — Strengthen named-edge and angular-pattern native proof

Refs #374 (T10), accepted S111 source
`75fdccac00035dc041c6128b2e07b7be7781937a`.
Independent test-only slice in the same candidate as Change 0253.
No new test case, runtime request, modeling milestone or product change.

## Objective and design impact

The native derived Wall Hook compares two constructions (named and point
selection) and checks closed bounds, positive volume and modifier count.
Equal volumes and nine references alone do not prove which edges were
selected. The existing recorded pre-modifier native topology can prove
exact identity independently of the selector algorithm. Check the named
first fillet against nine authored outline vertices spanning Y = -7.5
to +7.5 mm. Check both final chamfers against all observed edges whose
start, midpoint and end lie on either Y perimeter plane. The point
variant intentionally has no pre-first-fillet topology query. Preserve
its original point picks and the separate geometry comparison.

The angular/grid sketch alignment case checks observed centers and
source identities, but does not check the number and order of native
pattern commands. Require exactly six circular and one rectangular
command, using the existing bound commands. No new requirement or ID.

## Ordered work and acceptance

1. Replay permanent S111 artifact 16000458935: named first fillet
   matches all nine independently located extrusion edges; each
   final chamfer matches the 48 observed perimeter edges. A copied
   observation with one valid but wrong edge index is rejected for
   named first fillet and both chamfers. Forty-eight is an observation,
   not an invariant topology count. Use independent plane/coordinate
   tests with absolute tolerance 1e-6 mm.
2. Add bounded local checks using the existing trace/last_commands.
   Retain all old assertions, edits, test identities and files. Reject
   missing pre-modifier observations; never use stale topology across
   a native solid mutation. Keep the two separate Wall Hook executions
   and their original comparison. No shared framework or fixture.
3. Run cheap source gates then the combined full primary qualification
   alongside Change 0253. Compare command sequences for these two
   families (no extra requests) and all previous test/VER/evidence
   mappings. Keep frozen S111 unchanged and integrate later.
