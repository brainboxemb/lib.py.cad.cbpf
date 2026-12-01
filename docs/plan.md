# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Parameters before patterns (#145)

[Change 0052](changes/0052-parameter-foundation.md) records the maintainer's
accepted direction: simple flat scripts, then function-based root models,
eventually OO models, with clear source-loading/parameter/IR/backend ownership.
Review and qualify each concrete step:

| Step | Scope |
| --- | --- |
| S30 | Symbolic sketches, paths, extrusion, transforms, cadmath and qualified additional units |
| S31 (planned) | Function-based root models; signature binding and normal helper functions |
| S32 (planned) | OO model definitions and component parameter scope; shared/local dependencies |

S29 has been accepted on dev (not promoted to main). S30 candidate #151
retains symbolic planar dimensions, contour points and extrusion extents.
Native plate parameter edits are proven; the corner-radius edit currently
moves unconstrained contour points, so investigate sharp-corner constraints
without weakening geometry assertions. Continue with transforms, CADMath
and additional units after this proof. Later step contracts need separate review. Review bound-relative selectors
and sketch patterns after the scalar foundation; later review order follows
concrete needs. Keep parser/preprocessor separate from scalar/IR/backend code;
use focused module tests, end-to-end examples and native edit/save/reopen proof.

### Sketch patterns and extrusion profile selection (#103)

Review after parameter foundation, together with native sketch patterns. MFT acceptance:
one seed circle, associative rectangular grid (e.g. 9 x 7 at 76 mm),
extrude/cut all hole profiles except selected grid positions, or select
only a subset. Keep `profiles=` terminology consistent with SolidCraft.
Candidate API (not final): `sketch.extrude(-15, profiles=pattern.exclude([(0, 0), (8, 6)]))`
and `pattern.select([...])`. Indices are pattern-local, zero-based, not
physical pick coordinates. Do not duplicate pitch calculations or
individually author the circles. Investigate native pattern instance
identity, curve-to-profile binding, survival on pitch/count edits,
selection of exact regions and face-attached cuts. Preserve existing
production Forge profile selection functionality; do not blindly copy
the exact_regions boolean into the new public API. Qualify against
real MFT geometry, native history, hole locations/count and volume.
No new step number until pattern review is scheduled.

### Carried modeling limitations

- #122: cross-group copy/placement dependencies. No synthetic source rebuild.
- S24/S25: general topology selectors, Component/Occurrence paths,
  independent finite face extrusion, cross-body/shifted dependencies,
  composite datums and general mixed sketch/solid roots remain deferred.
  See [topology and attached sketches](design/topology-and-attached-sketch.md).
- S26–S28: general planar contour Boolean lowering, explicit constraints,
  typed downstream segment/vertex selection, open paths, center/tangent
  arc authoring and line/arc or arc/arc corner fillets remain deferred.
  MitCAD qualification is pending. Native rejection of oversized impossible
  fillets has not received a dedicated regression case.
- Component/Occurrence poses remain rigid; no component mirror API or
  synthetic reflection. Shape-level mirroring and naming/copy are accepted
  in S20/S21. Revisit sketch copying with a concrete use case.

### Deferred grounding and rigid-group unlocking

Maintainer decision 2026-12-01: no standalone locking implementation now.
SolidCraft 0.50.0 `occurrence.ground` fixes/frees a placement for the
joint solver; SolidCraft 0.52.0 `component.unlock` removes rigid joints
or an imported rigid group from a component's contents, allowing its
parts to move individually. These are different native operations.
Do not expose a generic lock/unlock pair or add a Forge joint solver
without a concrete joint/constraint use case and separate approval.
Keep the existing runtime pin and S18 placement behavior unchanged.
Locking has no reserved step number; review with future joints and constraints.

### Deferred Boolean result cardinality (#44)

S13 qualified independent roots, native split cut and save/reopen.
SolidCraft explicitly rejects empty intersection. Preserve this failure;
no kernel emulation. Downstream operations on multi-body or empty results
remain unsupported. Keep #44 open and carry the limitation forward until
broader Boolean support is needed and qualified.

### Deferred catalog implementation strategy

Keep direct typed code for now. Compare handwritten code, generation,
interpreted declarative mappings and hybrid approaches when the basic
modeling semantics are clear and a catalog of roughly ten shapes makes
repetition measurable. No generator or mapping interpreter yet.

### Later

Further transforms, configurations, assemblies and other
requirements retain separate proofs. PythonSCAD is a semantic reference,
not a replacement for the existing Forge operator API.

### Focused CI follow-up (#22)

Draft-PR focus has passed live qualification. Verify manual Actions
dispatch step/layer inputs after the workflow is available on main.
The shared PR preview remains full-qualification-only; any extension
to exploratory evidence requires separate review. #143 tracks integration
test discovery: the contour fixtures now run in the established integration
gate, but separate inherited fixture modules require audit. S26–S28
correction uses explicit ci.yml active_steps to republish all three
snapshots; remove that temporary list when scheduling the next step so
the usual newest-step qualification resumes.

## Ordering

CI maintenance -> parameter foundation (#145) -> sketch patterns/profile selection (#103) -> remaining feature reviews. Qualify each boundary; promote dev to main only after explicit review. S1–S28 are accepted on dev; S26–S28 corrected in PR #141 with all candidate gates green. Permanent dev qualification 46710489057 passed. Stable source promotion remains separate.
