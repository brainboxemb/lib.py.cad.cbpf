# Step0123 — Native exploded views

Change 0297, #604. Accepted S122 source 5964128d, permanent qualification
47904612416, snapshot ec5d60a1 (identical tree). SolidCraft 0.57.0;
production SCPF comparison pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

Document-level presentation uses existing authored occurrence identity and native
explode.create/show. No body edits, new engine or alternate geometry model.
Explicit displacement is fixed world XYZ in mm. Shared nested occurrence paths
that cannot have independent native placement are rejected. Preserve physical
assembly placements and native displayed measurement semantics. No automatic
view switching or STEP-specific workaround.

Change 0297 records local OCCT and actual SolidCraft comparative results.
Source-only run 47908702909 passed: 1592 unit, 149 integration, architecture,
API contracts and docs. Native diagnostics 47921054587 and 47922042964
passed. Sampled comparison dominates the plate verification time; temporary
benchmark loops removed. Physical whole-assembly STEP/BOM and rotated nested occurrence witnesses
passed. S123 accepted at 7811650f; permanent qualification 47926198546,
immutable snapshot 2d4c1da4 (identical tree). See the [completion review](docs/dhf/history/reviews/step0123-native-exploded-views.md).
Actual MFT presentation and assembled interference acceptance remain separate.
