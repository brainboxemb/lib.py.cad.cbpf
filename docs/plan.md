# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Parameters before patterns (#145)

[Change 0052](changes/0052-parameter-foundation.md) records the maintainer's
accepted direction: simple flat scripts, then function-based root models,
eventually OO models, with clear source-loading/parameter/IR/backend ownership.
The initial parameter foundation is accepted on dev.

S29–S32 are accepted on dev (not promoted to main). S31 #155 final
qualification 46736969511 and permanent dev 46737484322 passed; S32
#159 final qualification 46737992077 and permanent dev qualification
46738512867 passed (637 tests), squash merged ac8a906f. [Change 0053](changes/0053-function-root-parameters.md)
selects explicit local function roots; [0054](changes/0054-num.md) uses
`num()` without an alias. [Change 0055](changes/0055-oo-parameter-scopes.md)
qualifies explicit local @component roots, ordinary constructors/inherited
class fields, shared parent inputs, explicit named independent child
parameters and linked occurrences. Remaining review items: automatic
child publication/include= and wildcard/alias mapping, body-only class
roots and automatic parameter binding for imported/implicit roots.
Later step contracts need separate review. Review bound-relative selectors
and sketch patterns after the scalar foundation; later review order follows
concrete needs. Keep parser/preprocessor separate from scalar/IR/backend code;
use focused module tests, end-to-end examples and native edit/save/reopen proof.

### Pattern development (#103)

Maintainer approved the following roadmap on 2026-12-01. Implement coherent
slices, qualify each snapshot, keep native feasibility limitations explicit.

| Step | Scope | Acceptance |
| --- | --- | --- |
| S33 | Sketch patterns | Rectangular, Circular, Mirror; symbolic counts/spacing/angles, derived count; individual suppression where native-qualified |
| S34 | Profile selection | Exact region selection and explicit subsets/exclusions, including nested contours and holes |
| S35 | Shape patterns | Native rectangular, circular and path feature/body patterns; investigate instance suppression |
| S36 | Parametric anchors | Symbolic anchors, relative placement and bounding references |
| S37 | Component parameters | Automatic explicit publication and scoped naming of child-local parameters |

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
Native probe #156, run 46734914026 (artifact 15533533957), verified 63
holes at 76 mm; pitch change to 70 mm preserved all curve IDs. Expansion
9→11 columns produced 77 profiles and preserved 63 existing IDs. Native
`all` cut grew 63→77; explicit all-except-two cut stayed at 61. Do not
promise dynamic exclusion; explicit selected curve IDs are static.
Follow-up run 46738101243 (artifact 15536428610) verified save/reopen;
reducing 11x7→7x7 preserved 49 surviving IDs, and native all cut reduced
to 49 holes. Explicit curve selection returned native recompute errors
when a selected curve was removed. Surface errors, never silently reselect.
Typed length/length division to a dimensionless count is not yet supported
in Forge; native derived-count feasibility is investigated separately.
Change 0056 in #161 records the S33/S34 direction. Native derived count
probe 46738946687 passed (132 tests, including mixed cm/mm cancellation).
True instance suppression remains a required native investigation, not a
static profile-list workaround. S35–S37 contracts will be refined against
native evidence before their final acceptance.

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
- S30: symbolic anchors, origin-dependent rotation after symbolic move,
  general parametric planar Booleans and standalone parameterized face
  sketches remain deferred. CADMath sqrt/round/floor currently require
  unitless inputs. Keep unit cancellation as a separate review with patterns.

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
to exploratory evidence requires separate review. Integration test discovery
(#143) and normal newest-step selection have been restored on dev.

## Ordering

CI maintenance -> parameter foundation (#145) -> sketch patterns/profile selection (#103) -> remaining feature reviews. Qualify each boundary; promote dev to main only after explicit review. S1–S32 are accepted on dev. Permanent S32 qualification/publication 46738512867 passed. Stable source promotion remains separate.
