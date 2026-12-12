# S145 preparation — Integrated consumer verification

Status: design-only follow-up after S144. Refs #946, #752 and catalog
brainboxemb/2026-011-04.cad.cbpf.catalog#433. Do not mix catalog changes
with the preceding library acceptance or stable promotion.

## Minimal witness before the full worktop

Author one named straight slot cut on an ordinary plate, with an unrelated
hole and outside corners. Select only its upper rim using the existing
`Edges.from_operation("Slot", faces=(Faces.TOP,))` contract and chamfer
1 mm. This is target syntax; S142's source inspection shows named HoleIR
and HoleCommand provenance, not yet named sketch-extrusion cuts.
Extend the same operation-generated face provenance and top adjacency if
needed; no global coordinate picks, duplicated slot geometry or new
selector API. Keep the four exact slot edges (two straight, two
semicircular), reject a missing/ambiguous name, and preserve the lower rim.

If this requires a product change, make it its own small change and
accepted checkpoint before full consumer verification. Do not enlarge
S144's logical span work to include a separate reference redesign.

## Simple MFT independent acceptance

The existing issue #946 defines 46 dog holes, eight slots, 17 omitted grid
stations, 24 mm slot throat, 80 mm center-to-center length and 1 mm upper
lead-in. Retain the current independent outer boundary and volume oracle.

For a stadium slot with radius r=W/2, center distance L, upper chamfer c
and plate thickness t, independently derive the per-slot removal:

- Straight-through area: A = 2 r L + pi r^2.
- Base removal: A t.
- Additional upper chamfer removal: c^2 (L + pi (r + c/3)).

The last expression integrates the area difference of the outward
parallel contour, rather than computing volume from the CAD result.
For eight disjoint slots use eight times that additional removal. Verify
16 semicones and 16 sloping planar sides on the upper lead-ins, exact
slot stations and 46 dog holes. The underside and outside geometry stay
unchanged. Keep independent checks for every existing opening, corner
and boundary; no tolerance changes.

One authored slot cut and chamfer, one linear pattern and two feature
mirrors should realize the requested sequence from #946. Test saved
pitch, thickness and common chamfer edits, reopening, standalone and
assembly placement. Compare command history and measured runtime against
the existing consumer approach without promising a speedup.
Use the normal existing test layers. Catalog adoption and MAIN promotion
remain separately governed.
