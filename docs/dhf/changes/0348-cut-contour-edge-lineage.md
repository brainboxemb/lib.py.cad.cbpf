# Change 0348 — Symmetric rounded slot investigation (S134, #752)

**Status:** investigation complete within the measured scope; closeout proposed, not accepted as a software milestone. No new CBPF product behavior has been qualified.

## Purpose

Design a symmetric split stem for the Flex Bench Dog without manually specifying the twelve corners of a cross. Round the inside corners of the slots and the roof of the complete cutting volume. Round each slot opening into the stem wall and the lower insertion chamfer. Maintain the intended geometry when the slot width and stem taper change.

The stem extends from Z=-20 to 0 mm; the slot opens at the bottom and ends at Z=-4 mm. The tested lower chamfer is 1 mm and the internal corner and roof radii are 0.5 mm. The trial exterior blend radius of 0.2 mm is not an approved catalog dimension.

## Design decision proposed

| Construction | Result | Disposition |
| --- | --- | --- |
| One rounded quarter in a sketch, reflected three times; extrude, round the top of the tool and subtract | Both initial geometry and saved width, taper, corner and roof radius edits passed | Preferred; uses existing public CBPF operations |
| One rounded quarter extruded, copied and reflected in 3D; join, round the tool and subtract | Same independent geometric expectations passed | Retain as comparison; more model construction operations |
| Two perpendicular vertical cuts with semicircular roofs | Different geometry; width edit deviates by 3.219748810 mm³ | Not selected; separate diagnostic #780 |
| One exterior fillet on the initial 24 non-horizontal edges | 60-second response timeout; horizontal roof edges were missing | Not an acceptable construction |
| Four exterior fillets on the complete 29-edge opening set | Both mirror methods passed, including saved width/taper edits | SolidCraft feasibility, not public CBPF implementation |

The preferred sketch construction needs no planar Boolean union. An earlier assessment incorrectly assumed that touching reflected contours required a new planar kernel; the existing all-profile extrusion and Sketch.mirror contract already supports this case.

[Executable sketch example](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/7a9ad4627073d461949a72f1a4e8b1a655d7e782/tests/integration/forge/fixtures/split_stem_sketch_mirror.py.txt) · [3D comparison](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/7a9ad4627073d461949a72f1a4e8b1a655d7e782/tests/integration/forge/fixtures/split_stem_mirrored.py.txt).

## Verification and observed results

Accepted product baseline: S133 source `3555e92d0377154c0b580289580f858210fa4173`, snapshot `e516b0b0abac87a47db8391dfc7f788f4bbbefd6`. Production SCPF comparison: `92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9`. SolidCraft 0.57.0.

Independent CadQuery 2.8 geometry establishes the following expectations. Both SolidCraft mirror methods passed the corresponding checks, including restoration to the original dimensions. Volume tolerance is absolute 0.001 mm³, Z-bound tolerance 0.000001 mm, and residual chamfer area tolerance 0.001 mm²; these are investigation-specific comparisons, not general product tolerances.

| State | Base diameter (mm) | Slot width (mm) | Volume before exterior blend (mm³) | Volume after exterior blend (mm³) | Each remaining chamfer area (mm²) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Installed | 20 | 1.5 | 5333.239519 | 5331.818391 | 18.371324 |
| Installed | 20 | 1.6 | 5274.569836 | 5273.129518 | 18.226976 |
| Free | 20.2 | 1.6 | 5331.160784 | 5329.721089 | 18.397849 |
| Free | 20.2 | 1.5 | 5390.215657 | 5388.795266 | 18.541758 |

Independent surface sampling at 90-degree rotations gave a maximum deviation of 0.000147 mm for the eight tested early-chamfer/radius states. This is sampled symmetry, not an exact equivalence or strength proof. The complete grouped exterior blend test checks volume, Z bounds and four equal-area lower chamfer faces; it does not independently prove every possible symmetric surface relation.

### Exact selection and grouped blending

Observe the stem and cutter faces before the cut and identify their surviving descendants afterward. Reuse the existing SolidCraft split-face rule `faces._same_lineage` and `select_provenance_edges`. In each tested initial result, all 35 faces resolve to exactly one of the original operand faces.

The complete cut boundary comprises 41 edges. Exclude the 12 edges belonging to the original bottom face, leaving 29 edges. The selected set agrees with a separate cylindrical/conical geometric oracle. Partition only these selected edges by endpoint connectivity (test tolerance 0.0000001 mm); four connected groups contain 7, 7, 7 and 8 edges.

Re-observe current faces and edge indices after each successful blend. A previously attempted order placed the eight-edge group before the final seven-edge group and SolidCraft rejected it with SMLib status 1001 trim_leaks. On a fresh model, completing smaller groups first and the seam-split group last passed for both mirror methods. This is a bounded empirical ordering rule, not a general kernel guarantee. Never retry a failed operation on an already changed model.

### Exact execution evidence

| Check | Run | Result |
| --- | --- | --- |
| Original sharp cross: exact cutter edge names and face adjacency | [48280471576](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48280471576) | 2 selected cases passed |
| Both mirror constructions, before exterior blend, saved width/taper/corner/roof edits | [48291224098](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48291224098) | 2 selected cases passed |
| Two-cut width edit | [48288054335](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48288054335) | Failed against independent volume |
| Single exterior blend | [48288904640](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48288904640) | Response timeout |
| Unsuccessful group ordering | [48308060333](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48308060333) | Failed on third group |
| Both mirror constructions, exact selection, four groups and saved replay | [48308535095](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48308535095) | 2 passed, 564 deselected |

Latest execution: draft head `7a9ad4627073d461949a72f1a4e8b1a655d7e782`, tested merge tree source `6406e174446bb484375d5f9f082ad78344f67b2d`. Manifest: exploratory, S133 active marker, static/backend only; all three affected module checks passed. Artifact [16287307039](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48308535095/artifacts/16287307039), SHA-256 `487e60e312f0698717b5337d90034a4b9c14b8231e58c39e74743f4a3a50db31`. The artifact was downloaded and its digest, timing records and JUnit results independently inspected; GitHub lists expiry 2027-03-09.

| Measurement | Sketch mirror | Solid mirror |
| --- | ---: | ---: |
| Four initial exterior fillet commands | 2.273 s | 2.221 s |
| Complete case including saved edits and inspection (JUnit) | 47.717 s | 35.371 s |

The two cases together took 85.43 s in pytest; backend layer 85.7 s, runner 131.4 s, four SolidCraft CLI launches in one batch container. These measurements include diagnostic observations and save operations; they are not a controlled comparison of ordinary catalog model build time. Prefer the sketch method for the simpler authored construction, not a claimed measured speed advantage.

## Architecture impact and remaining work

The public construction works up to the rounded internal cutting volume. Exterior blending still requires direct SolidCraft calls in the research test; a user cannot express the whole intended selection and grouping through the accepted CBPF contract. The experimental public cut-vertex extension was removed from the draft; it did not solve exterior intersections and was never qualified.

Keep three distinct responsibilities:

- Identify the exact applied operation and its receiver in the existing authored history.
- Resolve the current geometric boundaries generated by that operation, with explicit receiver-face scope and ambiguity handling.
- Execute the selected modifier and retain the relationship between the authored operation and all observed SolidCraft feature identities, including any grouping.

Do not approve new selector arguments or a generic grouping API based on this investigation. Reconcile the shared model against M1/M2 and the current pattern contract in the next architecture review (#477, #475). Then implement and qualify in ordered, separately reviewed slices. A selection of all cut edges is not equivalent to the desired exterior blend; a generic grouping option is not a remedy for every kernel failure.

## Closeout and evidence retention

1. Retain the successful public examples, exact test source and failed diagnostics at [pinned research revision](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/7a9ad4627073d461949a72f1a4e8b1a655d7e782). The [detailed chronological investigation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/7a9ad4627073d461949a72f1a4e8b1a655d7e782/docs/dhf/changes/0348-cut-contour-edge-lineage.md) retains the previous alternatives, independent geometry derivations, avoidable formatting/selection errors, floating-point comparison correction and every earlier execution checkpoint.
2. Keep the known-failing ArcTo regression out of primary qualification, with its source and observed discrepancy preserved in #780. Its cause is not established.
3. Integrate only this readable investigation decision and the proposed execution order on DEV. Do not merge the original research PR #755 with its focused build request, changed primary inventory and known-failing test. Do not change the active milestone or create a snapshot for S134.
4. Review the proposed disposition before advancing to S135. The actual catalog geometry, public selection contract, grouped execution, saved exterior radius editing and complete Free/Installed assembly fit remain unaccepted. Catalog adoption remains #260.

This record does not declare S134 an accepted software release. No product code, API, test, qualification inventory or historical snapshot is changed by the closeout.
