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

Candidate only: focused 48118039829 passed 1656 unit, 160 integration,
84 selected native and eight owner modules on I004-integrated DEV.
Full active S128 qualification, ready gate, permanent evidence and snapshot
remain required. Actual MFT catalog STEP adoption is separate; keep its
existing expectations, edit checks and reference unchanged.
