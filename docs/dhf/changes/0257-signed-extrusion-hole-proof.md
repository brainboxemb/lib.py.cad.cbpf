# Change 0257 — Signed extrusion hole ownership and retained geometry proof

Refs #374 (T09/T10), accepted S111 source
`75fdccac00035dc041c6128b2e07b7be7781937a`.
No new milestone allocation or gate change.

## Scope and design impact

Move the three existing public Forge native cases in
`test_signed_extrusion_hole_native.py` from native_legacy into
integration/forge, use existing native_case, native_query and
snapshot_examples fixtures, and remove only its legacy membership.
Keep all cases, geometry, edits, existing assertions, fixture files and
evidence paths. No new TEST/VER IDs or production changes.

The retained issue287 expected fixture includes axial intervals, sweeps
and an optional radial direction that the test does not currently use.
Strengthen the existing observed cylinder checks using analytic lateral
area (radius × sweep in radians × axial span), axial centroid and, for
the quarter-round foot, normalized radial centroid direction. Require
distinct matching cylinders and no additional cylindrical faces.
Area and centroid are consistency checks, not independent proof of
both sweep and axial boundary topology; do not infer through-hole
classification from these measurements alone.

## Ordered work and acceptance

1. Replay permanent S111 artifact 16000458935. All twelve initial,
   reopened and ten edited consumer states contain seven distinct
   matching cylinders. Maximum area error 2.8e-11 mm², ordinary axial
   centroid error 7.2e-15 mm, bore centroid error 0.00231 mm within the
   existing fixture tolerance 0.01 mm; quarter-round direction agrees.
   Three signed-cap measurements show unchanged Neighbor bounds
   (10,16,17) to (22,28,23) mm. Documented countersink observation
   contains one radius 2.75 cylinder and one 45-degree cone.
2. Keep the existing fixture and expected values. Check the additional
   properties on the same measurements and face records, without
   additional native queries. Use fixture axial centroid tolerance
   (default 0.0001 mm), 0.0001 mm² absolute area tolerance and 1e-6
   absolute direction tolerance. Add specific Given/When/Then descriptions.
3. Run focused source checks and full primary candidate qualification;
   normalize only declared path migration for comparison with S111.
   Require all three cases, evidence and tool-command sequences preserved.
4. Integrate with a later compatible milestone, not frozen S111.
