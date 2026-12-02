# Change 0059 — Consistent public pattern API

Status: maintainer approved 2026-12-02, including an explicit retrospective
correction of S33 and S34. Original qualified Git commits remain accessible;
no history rewrite and no production Forge change. Both affected snapshots
must be requalified and republished.

## User-facing contract

| Pattern | Sketch | Shape (S35) |
| --- | --- | --- |
| Linear | count, spacing, direction | count, spacing, direction |
| Rectangular | count=(nx, ny), spacing=pitch or (dx, dy) | same, plane=Plane.XY |
| Circular | count, angle, center | count, angle, axis |
| Path | deferred | count, spacing, path |

A rectangular pattern has two orthogonal local directions. The sketch
already defines its plane; the shape specifies Plane.XY/XZ/YZ. Tuple order
follows the letters of the plane. Arbitrarily oriented planes/Frame are
deferred. Linear direction defaults to Axis.X; a nonzero Vector is a
direction, not an angle. A sketch vector must lie in local XY.

```python
sketch.linear_pattern(seed, count=5, spacing=40, direction=Axis.X)
sketch.rectangular_pattern(seed, count=(9, 7), spacing=76,
                           alignment="center", suppress=[(0, 0), (8, 6)])
seed.rectangular_pattern(count=(5, 3), spacing=(40, 30), plane=Plane.XY)
```

Counts include the original. A scalar pitch repeats in both directions.
No count2/spacing2/direction2 public arguments; no scalar count on
rectangular_pattern. Each count remains symbolic and may reduce to one.
For rectangular alignment and reversal, a single value applies to both
axes; optional pairs allow independent control. Default alignment "right"
preserves the previous default; default reversed=False. Linear uses the
same underlying rectangular IR with count2=1; do not duplicate native
operations. Existing grid select/exclude coordinates are two-dimensional,
even for a one-row grid; no new linear selector syntax. Preserve already
qualified generated-circle suppression for rectangular grids; do not
extend suppression to other geometries without native proof.

## Profile selection documentation

Selecting a point chooses a closed material region, not all geometry
inside a selection area. In a centered 60x40 rectangle and centered
diameter-8 circle, (-20,0) selects the rectangle minus disk, (0,0) selects
the disk, both points select the full rectangle. Show these with three
native examples/previews. Distinguish default material, exact region
selection, static pattern subsets and native instance suppression.

## Impact and qualification

REQ-005/008/012/013/021/024/027. Public breaking change confined to
development snapshots 0033/0034. Retain neutral pattern IR and native
command shape, existing geometric expectations, suppression and parameter
dependencies. Migrate all executable examples, tests, generated API
contracts and cheatsheet; verify symbolic tuples, unequal pitch, one-row
linear direction and native edit/save/reopen. Requalify both snapshots
in a single active_steps batch; S35 resets selection to newest step.
No stable source promotion. Document limitations, not speculative APIs.
