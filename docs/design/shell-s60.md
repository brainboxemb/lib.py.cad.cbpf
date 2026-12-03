# S60 Shell — proposed contract and native feasibility

Status: maintainer approved earlier ordering 2026-12-03, public design for review. #198. Production Forge v0.30.1 at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 frontend/shape.py blob 8541b1265072c9acf2ab33eeeec236bb13dad608 defines shape.shell(thickness, *, open=Faces.TOP). Modifier implementation blob 672398ce1d57f3ce4e26c0d7fdf492e86d144063 accepts one or multiple cardinal Faces. SolidCraft 0.53.0 solid.shell reference blob 4d45d91c22c64fd574521fa8bccabdd60ecd1b98 supports actual face names, thickness expression, direction inside/outside/both, tangent_chain and sealed hollow bodies.

## Proposed first public contract

    body = Box(80, 50, 30, anchor=Anchor.BOTTOM)
    model = body.shell(2, open=Faces.TOP)

    tube = Cylinder(d=30, h=50)
    model = tube.shell(2, open=(Faces.TOP, Faces.BOTTOM))

Maintain production shape method, default TOP and inward wall. Wall is positive scalar length. One or more distinct cardinal Faces; explicit owned Face references as an extension require review. No independent Shell constructor: modifier retains source history. No synthetic Boolean cavity, duplicate geometry, or frontend kernel. Decide direction options and closed-shell support separately: native supports them, production API currently doesn't. Do not silently equate empty tuple with default TOP or no-op. No implicit tangent chaining.

## Qualification

- Box 80 x 50 x 30, bottom anchored, inward t=2, top open. Bounds unchanged, closed material solid, volume 80*50*30 - 76*46*28 = 22112 mm³. Probe interior cavity and wall/bottom. With both TOP/BOTTOM open volume (80*50 - 76*46)*30 = 15120 mm³. Native shell identity and one exact target, no authored cutter.
- Round cylinder with both end faces open: analytic annulus volume, native cylinder radii and both openings, parameter edits of outer diameter, height and thickness after save/reopen. Include true ellipse extrusion as feasibility for future OvalTube; no approximation using two scaled ellipses, native constant-distance wall.
- Filleted box before shell, shell before Hole/face-attached Sketch or fillet; record actual face selection ambiguity (inner and outer faces can share a normal). Resolve exact observed current receiver or reject; no guessed bounding-box selection. Native shell should use actual returned face names if available.
- Reject zero/negative thickness, duplicate or unowned selection, impossible thickness, missing and ambiguous faces, native feature failures, and lost body identity. Test valid saved-design edits and invalid edit behavior separately.
- Neutral typed ShellIR is source + thickness + selectors + approved options. Frontend owns syntax, IR stores dependencies, shared selection policy and adapter bind actual topology. Preserve backend-neutral contract; native SolidCraft/Mitcad capability documented separately. Tube family remains later frontend composition of Cylinder/Box/Ellipse extrusion and native shell, not separate kernel primitives.

