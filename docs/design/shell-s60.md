# S72 Shell — proposed contract and native feasibility

Status: maintainer approved earlier ordering 2026-12-03, public design for review. #198. Production Forge v0.30.1 at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 frontend/shape.py blob 8541b1265072c9acf2ab33eeeec236bb13dad608 defines shape.shell(thickness, *, open=Faces.TOP). Modifier implementation blob 672398ce1d57f3ce4e26c0d7fdf492e86d144063 accepts one or multiple cardinal Faces. SolidCraft 0.54.1 solid.shell reference blob 4d45d91c22c64fd574521fa8bccabdd60ecd1b98 supports actual face names, thickness expression, direction inside/outside/both, tangent_chain and sealed hollow bodies.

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



## S72 implementation review (after S71)

Native feasibility #240 run 47054890237 passed the three valid native
shell cases and impossible-thickness failure on the existing runtime.
Preserve existing production method, exact cardinal Face selection,
one inward thickness and no tangent chaining. Proposed bounded first slice Box/Cylinder and independent ellipse extrusion with exact open caps; simple filleted body where independently qualified. Production ShellShape at pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 accepts a single Faces or a nonempty list/tuple. Recommend retain both list and tuple and normalize to an immutable tuple; reject duplicate Faces and non-Faces inputs rather than silently coercing strings. This is a proposed typed validation choice, not approved yet.
Explicitly reject unavailable/ambiguous planar faces, missing exact names,
empty or duplicate selectors, invalid literal/symbolic thickness and
unqualified histories. Do not infer openings from nominal dimensions.
Do not promote other directions, sealed shell, point-based selectors or
arbitrary owned Face until review.

Implement typed ShellIR as source history plus positive length and
tuple of distinct selectors, using existing SourceOperationIR ownership
where appropriate; audit every exhaustive ShapeIR geometry traversal
(copy, transforms, parameters, origin, naming, adapter preflight and
serialization). Use the existing exact architecture allowlist and
public YAML bindings. A ShellCommand in the SolidCraft adapter should bind
the observed receiver and exact face names via current model.faces,
select each cardinal normal independently and check exact history/name
before calling solid.shell. No native handle in IR. Reuse BodyExecution
target-result validation; require one retained closed receiver and native
feature identity. Do not equate shell's selector with S62 highest TOP
datum. Native schema supports other operations but does not prove them.

Retain analytic box and round-tube volume and bounds; add cavity ray
checks, exact wall thickness and native feature count, save/reopen and
edit. Investigate actual face ambiguity after shell and true constant
wall on ellipse separately; Tube/RectTube/OvalTube depend on evidence,
not a new kernel. A fillet/shell/hole combination should fail closed
until the exact downstream selection is independently proven. Mitcad
remains unsupported unless separately demonstrated. No public source
implementation until reviewed.

Follow-up raw native probe #295 at cb84cc1158e782f7a2ca5562b4eb830601c77190 investigates true ellipse inward offset. Independent convex inner parallel area A - P*t + pi*t^2 (valid below minimum curvature radius), numerically integrated ellipse perimeter, and a 45-degree normal-offset ray distinguish true wall thickness from a scaled ellipse. Saved wall/major/height edits are included. Run 47121855951 native test passed, including analytic volume and exact normal-offset ray, both ends open, save/reopen and wall/major/height edits. The edited 64 x 40 x 36, t=3 model volume is 16860.997732566942 mm³; independent expected 16860.99524343976 mm³ (difference 0.00248912718 mm³). Normal-offset ray depth was 0.999999999999998 mm from a point 1 mm inside the expected inner wall, center axial ray missed. This proves the tested true offset ellipse; no scaled-ellipse approximation. Public Shell lowering and future OvalTube composition must still be separately qualified.


## Production parity implementation decision 2026-12-03

Under the maintainer-approved production parity guidance, restore the existing shell signature including a nonempty list or tuple of Faces. Normalize to an immutable tuple; reject duplicates and unqualified selectors. Native inward shell on exact observed unique-normal openings; positive scalar thickness. New directions, sealed voids and generalized selectors remain deferred. Proceed without another design-only round.
