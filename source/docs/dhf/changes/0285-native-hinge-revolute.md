# Change 0285 — Native Hinge / revolute joint (S120, #412)

Maintainer requested S120 on 2026-12-07 after the already-qualified S119
solution. S119 merged at `180869b7b147f2b4247e4c398eb98d3f3ceeaf30`, permanent qualification
47853121452 and archive pending at preparation time. No dependent
implementation until exact accepted S119 archive is verified. Runtime
SolidCraft 0.57.0; production SCPF parity pin
538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Purpose and scope

Restore the actual Hinge model, not an easier static-pose or box-only
substitute. Preserve the established distinction: align/on/at position
geometry without persistent joints; attach creates a native relationship.
Keep ComponentIR, OccurrenceIR, owner-local indices and existing
AssemblyPlan/AssemblyExecutor. Do not copy the old SCPF assembly graph
or introduce a Python joint solver. No implicit joints or grounding on
ordinary hierarchy-only assemblies. S119 sheet switches and CI policy
are independent.

## Public parity and bounded design

Production Hinge at catalog dev models/basic/hinge/scpf/model.py uses
HingeLeaf.anchors() with named AnchorFrame(origin, z, x), then
moving.attach(fixed, parent="hinge_axis", child="hinge_axis",
kind="revolute", value=60, limits=(0, 180), name="Hinge").
Restore this bounded production spelling on CBPF Component and linked
Occurrence, including named definition-local frames and explicit frames
where compatible. Use the existing @component and Assembly ownership
conventions; preserve linked definition identity. The actual consumer
uses the same reusable class twice. Both independent and linked
definitions must be tested with distinct physical occurrence endpoints.
Keep the internal Frame math, not a second math library. Do not claim
general topology anchors, arbitrary nested joint chains, assembly-owned
named anchors, rigid/as-built or additional joint kinds until qualified.
Explicitly document deferred overloads and precise rejection cases.
No public Placement constructor. The first native revolute slice uses
finite literal frames and angles, not unproven parametric frame updates.

## Ordered work and checkpoints

1. Reconcile this change against exact archived S119 and check other
   workstreams for overlapping files. Document supported public signature
   and limitations, including rigid-by-default compatibility status.
2. Add immutable neutral anchor and relationship intent using exact
   owner-local component/occurrence references. Preserve registration,
   serialization, parameter traversal and final root selection. Reject
   foreign endpoints, self relationships, invalid axes/clocking, duplicate
   names, ambiguous chains and conflicting explicit child placement before
   native effects. Ordinary joint-free models retain existing IR and
   command behavior. Source example reproduces the actual Hinge authoring
   flow with original dimensions and named frames.
3. Reuse existing definition/copy/placement plan and observed occurrence
   IDs. At the joint execution boundary explicitly ground the stationary
   endpoint and leave moving endpoint free; check native results, owner
   paths and errors. Do not globally change grounding. Use native
   joint.create with revolute, angle=0 for explicit clocking, initial
   value=60, limits 0..180, non-flipped. Native world point/z/x are
   transformed from local frame using the existing pose/owner boundary;
   do not freeze symbolic placement silently. Use exact occurrence path
   where required. No manufactured fixed 60-degree move. Native response
   validates joint ID, name, actual endpoints, type, value, limits,
   resolved frames, errors/conflicts and remaining DOF. Inspect the
   canonical SolidCraft 0.57.0 engine.describe schemas; joint.drive
   clamps beyond limits by contract.
4. Cheap tests: production API parity, valid named/local frames, exact
   owner chronology and IR, definition reuse, rejection cases, typed
   command lowering and response validation. Verify unaffected existing
   placements and configurations. Native test consumes neutral IR,
   not frontend constructors; it reproduces the actual source geometry
   and relationship, not merely two cuboids.
5. Native acceptance: reproduce catalog #88 original Hinge Assembly.json
   and SOURCE.md (source JSON SHA-256
   7b1c9e5560893afad1f23a1f79c6a4a29971b14b5c92969bd6da0fc272caf0).
   Each leaf is a 40 x 30 x 3 mm box from local origin fused with
   diameter-8, length-40 cylinder along +X at (0,33,4). One closed
   leaf volume 5576.40676623066 mm^3, bounds (0,0,0)..(40,37,8),
   independently proven in catalog #88. Actual hinge frame is origin
   (0,33,4), z=(-1,0,0), x=(0,0,-1): outward normal of the bottom rim. Verify two physical leaves and
   exact owner/endpoint identities; fixed A, moving B; native Hinge
   joint with 1 DOF and source non-flipped 60-degree pose.
   Drive 0, 60, 90, 180 and beyond limits (-1,181), verify actual
   clamping and unchanged fixed parent, volume and axis coincidence.
   Save at a noninitial pose, reopen, inspect same native joint and
   drive again without recompiling. Restore initial pose. No fixed-pose
   surrogate, no fabricated pin, no relaxed geometry tolerances.
6. Independent oracle in saved source row-vector/column-storage form:
   R=[[-1,0,0],[0,-c,s],[0,s,c]], c=cos(theta), s=sin(theta);
   t=(0,33*(1+c)-4*s,4*(1-c)-33*s).
   Translations for 0/60/90/180 degrees:
   (0,66,0), (0,46.03589838486225,-26.578838324886473),
   (0,29,-29), (0,0,8). Compare full transform with explicit convention
   conversion, not just angle or AABB. Both transformed hinge-axis
   origins coincide; check actual closed geometry independently.
7. Native proof and real authoring example must both pass; no claim of
   actual catalog acceptance based solely on a simplified witness.
   Handoff to catalog #88 for actual model qualification on accepted
   S120, preserving original references. The upstream native witness
   uses the actual source geometry and parameters so it is representative.
8. Source-only draft checks, then one targeted native batch, full
   exact-head/base qualification and governed merge/archive. Do not
   repeat a full native run in draft or change CI in this modeling step.

The user explicitly requests representative verification; for any
consumer-driven fix reproduce the real failing authoring/geometry path
in the relevant test layer. A minimal witness diagnoses a limitation,
but does not by itself establish the full consumer contract. Record
independent downstream adoption and any remaining gap separately.

## Implementation review checkpoint

Apply the [reusable implementation checklist](../architecture/implementation-checklist.md)
to the supported Hinge contract before native qualification. Source/IR and
scripted source-to-StubConnector integration must cover named and explicit
frames, independent and linked endpoints, owner/placement validation,
angle/limits and rejection cases. Native tests prove actual motion and
geometry/reopen only. The fixed-driver correction #620 / Change 0288 is
allocated to S121 after S120 acceptance and archive, not part of this step.

## Applied implementation checklist

| Condition | Layer / test identity | Expected result | Status |
| --- | --- | --- | --- |
| Original named hinge frames and real leaf construction | source / TEST-HINGE-SOURCE | Exact independent/linked endpoints, local frames and 60 degree angle | Passed source-only 47862187015 at 9c1b3873 |
| Explicit local frames, no limits and flipped intent | source / TEST-HINGE-EXPLICIT | Same frame semantics, optional values preserved | Passed source-only 47862187015 at 9c1b3873 |
| Invalid frame, invalid angle/limits, unsupported relationship and placement | source / TEST-HINGE-INVALID, TEST-HINGE-BAD-FRAME | Structured rejection before native execution | Passed source-only 47862187015 at 9c1b3873 |
| Source loading through full Forge and StubConnector | source / TEST-HINGE-STUB | Independently specified leaf construction, exact native occurrences and joint commands (local, imported and explicit forms for both definitions) | Passed source-only 47862187015 at 9c1b3873 |
| Transformed owner and placed parent, native response faults | unit backend / TEST-HINGE-BINDING | Exact world origins and paths; invalid observed ground, solver, endpoint, value or frame rejected | Passed source-only 47862187015 at 9c1b3873 |
| Physical native Hinge and linked occurrence | native / TEST-HINGE-NATIVE | Full motion oracle, two closed leaves and save/reopen | Pending native gate |
| Symbolic frame, topology anchor, rigid/as-built and joint chain | excluded | Outside this bounded S120 contract; do not silently substitute static placement | Deferred #412 |
| S119 fixed scalar expression issue | excluded | Separate S121 Change 0288 | Not implemented in S120 |

Source-only 47862187015: lint/format, mypy (292 files), architecture (6),
1556 unit and 129 source integration cases, API examples and traceability passed.
34 new cheap Hinge cases passed (19 source, 6 source-to-stub, 9 binding).
Native tests not collected in that run. Refresh exact accepted independent
history policy from dev before focused native feedback. No changes to S121.

## Native feedback and source-frame correction

Focused run 47862677679 at 9497bd84 passed all cheap checks again but
failed the first native transform comparison: source column 2 contains
+0.8660254037844386, actual -0.8660254037844386. Joint identity,
60-degree value, 0..180 limits, grounding and one DOF passed. The linked
case was not reached (fail-fast). Do not change the independent pose oracle.
The original [Hinge Assembly.json](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f1a9716cde10e0b494a48ee8704a5a76554b83b9/models/basic/hinge/reference/Hinge%20Assembly.json)
specifies circle_center snaps on F4:bottom and F8:bottom with pick near
x=1. The cylinder axis is +X, but the selected bottom rim normal is -X.
The exact [SolidCraft 0.57.0 source](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/doc/src/joints_face.rs#L313-L366)
defines ends as (start,-1), (end,+1) and Round.z = cylinder.axis * dir;
[joints.rs](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/doc/src/joints.rs#L1875-L1885)
uses that outward axis in the circle-center joint frame. Therefore correct
the representative authoring and neutral test frames to -X, including
independent stub expectations; keep source rotation/translation, angle,
limits, clocking, backend lowering and geometry unchanged. The earlier
+X inference was a source-authoring error, not evidence of a backend defect.
Add the original JSON as a pinned read-only reference in the native witness
and assert the 60-degree source matrix directly. Carry this lesson into
future topology-to-explicit-frame migrations: verify oriented face normals,
not just the unsigned primitive axis. The downstream catalog example must
also use the correct oriented frame when adopted, with original reference
unchanged. Native verification pending.
