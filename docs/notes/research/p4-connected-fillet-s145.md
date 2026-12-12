# P4 — Connected solid fillet coverage review

Issue #947, C23/C24. Baseline S145 plus documentation closeout
`db63667b8b087677d0a3cd012f59c7aefead1942`, SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988`.
Design review only. Do not equate sketch corner radii with solid fillets.

## What is already covered

The existing [public fillet tests](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/tests/integration/forge/test_fillet_native.py)
execute vertical, top and hole edge examples, check independent volumes
and edit the radius after reopen. The
[edge group tests](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/tests/integration/forge/test_edge_groups_native.py)
exercise all 12 individual cardinal edge pairs, vertical/horizontal/all,
parallel, rotated, cylinder and drilled edge groups. They verify the
exact observed edge indices, including all 12 edges of a box. Some
non-intersecting groups have analytic volumes; all-edge and other
connected groups check closure and bounded volume, not exact spherical
corner topology. The saved source-height edit proves one cardinal edge
binding survives an upstream change.

S142–S145 add measured applied fillet repetition and mirror, semantic
named slot rim, and saved modifier/pitch/thickness edits. The S145
slot fillet test checks quarter-torus areas and independent removed
volume, not every possible connected 3D corner. The rounded cross tests
verify sketch fillets and tangent order, not a solid spherical junction.

## What the actual upstream tests add

| Upstream witness | Relevant independent requirement |
| --- | --- |
| [three_rounds_at_one_box_corner_have_the_analytic_volume](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/fillet_connected_rounds_tests.rs#L374-L387) | 30×20×15 block, three edges meeting at one corner, r=2. Exact volume, three cylindrical faces, one spherical corner, closed solid. |
| [issue1557_fillet_recomputes_and_survives_undo_and_reload](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/fillet_connected_rounds_tests.rs#L35-L57) | Further round after earlier bottom rounds, one or two selected edges. Radius edit changes material removal, feature identity survives, undo/redo and reopened volume. |
| issue1557_failed_radius_keeps_the_existing_rounds | Inspect exact failure assertions before extending scope; existing earlier rounds must remain. |
| a_tube_to_flange_round_crosses_the_tube_seam_with_the_tangent_chain | Review tangent propagation and seam behavior separately from direct cardinal edge selection. |
| revolved_shaft_shoulder_round_rolls_over_narrow_annulus_onto_torus | Review connected radius transition on a revolved surface, not a sketch profile corner. |

The latter three are upstream function leads, not mapped accepted CBPF
behavior. Full upstream test family remains broader than these cases.

## Proposed compact witness (no new public API)

Three edges of the lower left/front/bottom corner of a corner-anchored
30×20×15 block. Use the existing composition of cardinal edge
selectors, not coordinates or a new selector class. Compare exact
three cylindrical faces and one spherical surface to the independent
volume:

```text
V(r) = 9000 - (65 - 3r)*r²*(1 - pi/4) - r³*(1 - pi/6)
```

| Radius (mm) | Expected volume (mm³) |
| ---: | ---: |
| 1 | 8986.218284906241 |
| 2 | 8945.542756766583 |
| 3 | 8878.977841293468 |

At radius 2, cylinder and sphere radii are 2, cylinder axes align with
the three incident edges, sphere center is (2,2,2) in corner-local
coordinates. Check selected edge identities before the operation,
one closed solid, unchanged external bounds and unrounded far corner.
Save, edit radius 2→1→3→2, reopen the edited state. Keep geometry
expectations independent of the adapter.

Prefer adding one focused case in the existing edge-group or fillet
test family after P4 approval; use the existing unit checks for invalid
edge selection and exact response validation. Existing all-edge
closed-body and individual edge checks remain useful distinct tests.
The spherical-corner witness is currently unverified as a CBPF
topology contract, not evidence that connected fillet fails.
