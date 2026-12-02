# Change 0073 — Native curved slot family (S50)

Status: proposed; explicit API approval still required. Depends on accepted S49.

```python
SlotArcThreePoint2D(start, through, end, width)
SlotArcCenter2D(center, start, width, *, end=None, sweep=None)
```

Preserve production vocabulary (#177, pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5). Local fixed numeric points in mm; positive full width (cap diameter), including symbolic length. Three points select a centreline arc including valid major and clockwise arcs. Center/start determine radius; exactly one end direction or positive counter-clockwise sweep in degrees (0 < sweep < 360). SolidCraft 0.53 treats end as direction, not an independent radius; project to start radius. Reject degenerate points, collinear triples, zero/full sweep, inner-radius collapse and self-intersection. No new radius/sweep parameterization until separately reviewed; no silent baking. Use native sketch.slot.arc_three_point / arc_center and observed boundary/construction IDs; qualify width edits, fixed radius/sweep/placement, Sketch/standalone extrusion, pattern/mirror and full five-constructor Slot Family. Analytic non-overlapping area R * abs(theta_rad) * width + pi*(width/2)^2. Investigate existing saved-volume discrepancy without relaxing tolerances. No implementation authorized until approved.
