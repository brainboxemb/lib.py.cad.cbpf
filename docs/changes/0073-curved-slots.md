# Change 0073 — Native curved slot family (S50)

Status: S50 accepted on dev 2026-12-02 (#177, PR #222; full qualification 46965380798). Preserve both signatures; investigate expanded symbolic support during S50. Final qualification follows accepted S49.

```python
SlotArcThreePoint2D(start, through, end, width)
SlotArcCenter2D(center, start, width, *, end=None, sweep=None)
```

Preserve production vocabulary (#177, pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5). Local fixed numeric points in mm; positive full width (cap diameter), including symbolic length. Three points select a centreline arc including valid major and clockwise arcs. Center/start determine radius; exactly one end direction or positive counter-clockwise sweep in degrees (0 < sweep < 360). SolidCraft 0.53 treats end as direction, not an independent radius; project to start radius. Reject degenerate points, collinear triples, zero/full sweep, inner-radius collapse and self-intersection. The maintainer approved expanding parametrization where native evidence permits. Keep fixed numeric points and symbolic width as the minimum compatibility contract. Investigate symbolic center/start/end/through coordinates and sweep, especially radius and sweep through sketch.draw.dimensioned. Target SlotArcCenter2D((0, 0), (radius_mm, 0), width_mm, sweep=angle_deg), all three inputs associative after save/reopen. No silent baking: reject unsupported symbolic sites explicitly, document limitations and report evidence. Preserve authored neutral expressions and native construction identities; do not introduce new signatures or editable proxy parameters. Use native sketch.slot.arc_three_point / arc_center and observed boundary/construction IDs; qualify width edits, fixed radius/sweep/placement, Sketch/standalone extrusion, pattern/mirror and full five-constructor Slot Family. Analytic non-overlapping area R * abs(theta_rad) * width + pi*(width/2)^2. Investigate existing saved-volume discrepancy without relaxing tolerances. Implementation and qualification authorized; report any remaining unsupported symbolic fields rather than claiming parity.

## Expanded target example

```python
from forge import SlotArcCenter2D

radius_mm = 30
width_mm = 6
angle_deg = 120
thickness_mm = 5

model = SlotArcCenter2D(
    center=(0, 0), start=(radius_mm, 0), width=width_mm, sweep=angle_deg,
).extrude(thickness_mm)
```

Qualify radius, width and sweep edits independently; check centreline and boundary radii, sweep, area/volume and placement; if native constraints cannot retain a particular dependency, report the exact failure. No extra native user parameter for derived positions. Test both minor/major arcs and explicit end direction; reject invalid geometry rather than silently altering intent.

## Material-removal examples (maintainer approved 2026-12-02)

All five public slot constructor examples must illustrate an actual cut through an existing plate. Include the complete five-constructor Slot Family plate using the production example coordinates. Keep the existing straight standalone native edit tests, and curved standalone native tests, as distinct geometry and cutter evidence. A slot constructor is a neutral closed 2D profile; positive extrusion is valid (for example a matching key or an independent Boolean tool), not an error or warning. Through-all without a target and invalid geometry remain errors. Explain this distinction before the API reference in the versioned Model Authoring Guide. No modifications to accepted historical snapshots. Verify the cut volumes and observed boundary identities, including the independent saved-volume tolerance of 0.02 mm³ for the full family.

## Accepted implementation boundary

The authored three-point construction remains in neutral IR. For fixed numeric three-point arcs, backend lowering computes the equivalent circular centre/radius/sweep and uses native sketch.slot.arc_center via sketch.draw.dimensioned. Clockwise endpoint order is reversed only for the equivalent CCW native material boundary. Direct native three-point width editing produced a 0.00855 mm³ discrepancy in two cases; equivalent dimensioned center-arc lowering passes without changing the prior tolerances. The independent family saved-volume tolerance stays 0.02 mm³. Symbolic width is supported for both constructors; center-form symbolic radius uses fixed center and positive X-axis start with sweep, and symbolic sweep is supported. General symbolic points or symbolic position are not qualified and fail explicitly. Native pattern and mirror and exact pick-point region selection passed; index-based grid selection retains its single-circle limitation. All five public examples cut a plate.
