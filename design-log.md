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

Change 0297 records comparative OCCT measurements and the native silhouette
API discovery. Local OCCT results are not SolidCraft qualification. Start with
cheap authoring and command validation. Source-only run 47908702909 passed:
1592 unit, 149 integration, architecture, API contracts and docs. Request the
single native witness; comparative SolidCraft plate timing remains outstanding.
S123 is not accepted.
