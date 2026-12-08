# Change 0330 — S130 direct component configuration

Maintainer direction 2026-12-08: restart S130 using the configuration manager's ordinary feature suppression. The rejected pattern experiment in #704 is not a solution and must be removed. Separate native definitions are allowed. Do not require independently suppressible occurrences of one shared definition; do not introduce patterns or a new API before native proof.

## Plan

1. Remove the rejected pattern-specific test, verification and change from the live root. Preserve I006/I007 and immutable historical snapshots. The previous rollback #710 is superseded by this corrected candidate, not an accepted rollback. Keep the existing active-step marker during rework to avoid attempting to replace the frozen S130 archive.
2. Create Screen, FrontPlate and RearPlate as independent native components; create each plate with a named Box feature. Configure both creation features directly, as the UI offers. Test all four saved rows, physical closed-body bounds/volume, default BOM, mass and save/reopen. Record the component records separately: no claim that empty occurrence records disappear. No patterns.
3. Only after native proof inspect how existing CBPF named feature binding applies to creation features. Any extension of its cut-only public contract requires explicit design approval. Aim for a simple reusable plate model, not an engine workaround.
4. Qualify against current DEV before integration. The previous immutable snapshot/step0130 is rejected evidence; corrected current evidence must not be presented as a replacement of that snapshot. Resolve archival status separately before claiming completion. S131 remains separate.

Expected bodies Front/Rear/Both/None: 2/2/3/1. Screen 80 x 10 x 50 mm, plates 80 x 2 x 50 mm centered at Y=+8 and -8. Expected volumes 48000/48000/56000/40000 mm3. Default BOM should exclude an empty component with a suppressed feature; native command assembly.bom explicitly documents show_suppressed_parts for that case. Verify the observed result, not just visibility or table state.
