# Change 0437 — Scale of stable analytic primitives (S168)

Refs #947/#1048/#1053/#1059/#1062. Existing approved Scale target.
S167 permanent 49367910431 and snapshot
9f9ccef82f89b8fbd49ef396d23ffebfd400e37f verified, review #1061
integrated. Sixteen measured direct-engine cases passed in 49369001357
at research head 3c553f9570416875cfa9a475ea777841381e2a66.

## Contract

Extend existing fixed-point Shape.scale and the ordered Scale/Move/Rotate
chain to stable authored Box, Cylinder, Sphere, Cone (including frustum)
and ring Torus primitives. Existing valid anchors, axis directions,
positive length expressions and relative/rigid transforms keep their
meaning. The factor and fixed owner-local point contract, affine
authored origin, exact receiver identity and stable ownership are
unchanged. No new public signature or separate primitive scaling API.

Example:
```python
from cbpf import Cylinder

model = Cylinder(6, 8).scale((2, 0.5, 1))
```

This changes the entire solid, not only its primitive dimension
parameters. A nonuniform scale may change circular sections to ellipses
and an obliquely rotated solid to a general affine solid. Do not replace
it by a different primitive or a rigid local orientation frame.

## Implementation and verification

Reuse the existing neutral ScaleIR, material lineage, scalar expression
roles and fixed-owner transition verification. Extend the adapter's
stable source recognition to the existing five analytic primitive
classes and their exclusive ordered transform chain. Keep named
features, presentation, configuration, other downstream geometry,
external datums, associative pivots, arbitrary extrusion/Boolean/sheet
histories, dynamic sets and MitCAD outside this extension.

Convert the sixteen independent direct-engine research oracles into
neutral adapter integration tests: direct uniform/XYZ scale and oblique
Rotate/Scale/Rotate of cylinder, sphere, frustum and ring torus. Exact
analytic support functions for affine bounding boxes and determinant
volumes; dimension, displacement, factor and angle edits; witness,
ownership and feature identity across save/reopen. Add direct oriented
cylinder and cone (principal and non-axis directions), non-centre
bounds anchors, and independent public example/source coverage.
Preserve existing unscaled primitive behavior and reject unsupported
sources without mutating geometry. Full Ready acceptance, controlled DEV
merge, fresh permanent execution and exact archive.
