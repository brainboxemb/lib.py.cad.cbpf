# Step0128 — General reusable construction planes

Change 0324 / #297. Immutable owner-local Plane.move and Plane.rotate
values shared by Sketch and Shape.mirror. Preserve standard planes and
legacy explicit sketch frames. Owner-axis translation and ordered X/Y/Z
rotation about the plane origin retain scalar dependencies and units.
Use observed native construction-plane identities per definition, without
substitute body rotations. Retain removed source names for subsequent
physical name allocation; do not treat removed bodies as live geometry.

Production baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
existing fixed sketch frame convention remains compatible. General reusable
plane values and arbitrary native mirror are additive CBPF functionality,
not claimed production parity. Face-derived planes and unqualified revolve,
loft and path-pattern combinations are not extended. No engine upgrade.

Accepted #687 at 7c2e2c1038d682aa040f573e929debeb3b964436 on I004-integrated
DEV. Permanent primary and archive 48120777894 passed; immutable
snapshot/step0128 at 18dfc7c33ce0191dc572619cb4c41fbc374efb17 has the exact
qualified tree. [Completion review](docs/dhf/history/reviews/step0128-construction-planes.md).
Actual MFT catalog STEP adoption is separate ([catalog #176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/176)); keep its existing expectations, edit checks and reference unchanged.
