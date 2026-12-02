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

Maintainer approved the roadmap on 2026-12-01 and reprioritized basic solid
modeling on 2026-12-02. Implement coherent
slices, qualify each snapshot, keep native feasibility limitations explicit.

| Step | Scope | Acceptance |
| --- | --- | --- |
| S35 | Shape patterns | Native rectangular, circular and path feature/body patterns; investigate instance suppression |
| S36 | Solid fillet | Native edge rounding, shared practical edge selectors, editable radius |
| S37 | Solid chamfer | Native edge beveling, shared edge selectors, editable distance |
| S38 | Parametric anchors | Symbolic anchors, relative placement and bounding references |
| S39 | Component parameters | Automatic explicit publication and scoped naming of child-local parameters |

### Extrusion profile selection and shape patterns (#103)

[Change 0059](changes/0059-pattern-api.md): maintainer approved simplified
pattern API and retrospective S33/S34 correction on 2026-12-02. Linear
uses direction, rectangular uses count/spacing pairs and the sketch plane
(or explicit Plane on a shape), circular uses center/axis, path uses path.
Requalify and republish both affected steps, then continue S35 with the
same public contract. Improve region selection examples and native previews.

S33 is accepted on dev at 9dfb710c, final run 46744823288 passed 656 tests.
Rectangular/circular/mirror and mixed-unit derived count are native.
Generated rectangular single-circle suppression uses native construction;
retains flags for surviving instances on edit/reopen, can be re-enabled.
Seed suppression, deleted/recreated suppressed instances, circular
suppression and chaining suppressed grids are explicit limitations.

S34 change [0057](changes/0057-profile-selection.md), accepted #165 on dev
at b2eeef92. Combined S33/S34 final qualification 46831413141 passed all
gates after formatting correction (664/676 tests respectively); permanent
qualification/publication pending at this observation. S34:
exact local XY material regions and fixed initial rectangular grid
select/exclude; native feasibility #164 run 46743892053 passed. Explicit
curve lists remain fixed after count expansion and can error on deleted
curves; do not treat as dynamic suppression. Preserve native diagnostics.

S35 change [0058](changes/0058-shape-patterns.md): native rectangular,
circular, open path body patterns and through-cut feature pattern feasibility
all passed in #164. Next implement typed neutral intent, observed source
bindings, explicit multi-body result contract and qualification. Do not
emulate suppression or path copies in Python. The maintainer approved the
explicit named `with feature("hole") as hole:` reference contract on
2026-12-02; use `plate.linear_pattern(feature=hole, ...)` for history
patterns and omit feature= for body patterns. Path authoring still needs
concrete review.

### Basic solid modeling before deeper parametrization

[Change 0060](changes/0060-basic-solid-modeling-priority.md): maintainer
requested fillet/chamfer ahead of the previously planned S36/S37.
Prioritize breadth for useful simple parts. S36/S37 are native solid edge
modifiers, not sketch corner rounding (S27). Share a small edge-selection
contract rather than a general topology-query framework. Compare existing
production Forge behavior, prove native edge identity and edit/reopen,
then review the concrete public API. S38/S39 retain the postponed
parametric-anchor and component-parameter scope; no accepted snapshot is
renumbered. Revisit priority after basic modeling acceptance.

[Change 0061](changes/0061-edge-modifiers.md) describes the bounded shared
edge selector and solid modifiers. Native feasibility probe #169 in progress;
initial modes are constant-radius fillet and equal-distance chamfer.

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
  unitless inputs. Like-dimension length/length unit cancellation is now qualified in S33.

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

CI maintenance -> parameter foundation (#145) -> sketch patterns/profile selection (#103) -> remaining feature reviews. Qualify each boundary; promote dev to main only after explicit review. S1–S34 are accepted on dev. Corrected S33/S34 permanent qualification/publication is tracked in GitHub. Stable source promotion remains separate.
