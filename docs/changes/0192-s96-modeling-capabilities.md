# Change 0192 — S96 consumer-driven modeling capability package

Status: maintainer-approved work package, implementation candidate.
Scope amendment 2026-12-05: #464 is checkpoint seven and a merge gate.
Maintainer direction 2026-12-05: implement #435, #436, #349, #210 and both
#450 capabilities in one numbered Step0096; consumer acceptance belongs
to the independent catalog track and is not a Forge step gate.
Baseline S95 1597f3dd5772375eb880a06a366954407173b295, snapshot
e1bbe82b149fbd12642b14310c8f9b467c1f70e1. Production reference
538faa7e999b5b40c111d1a7c105bbceb15c7ce5, SolidCraft 0.54.1.

## Scope, dependencies and checkpoints

- #450 finite native taper: keyword-only taper_deg on Sketch.extrude and
  Shape2D.extrude, default 0 (omit native field for literal zero).
  Positive expands away from the starting plane, negative contracts;
  preserve angular expressions including a symbolic initial zero.
  First scope finite single-direction single rectangle/circle regions,
  including exact face-applied joins needed for TaperedBox. Reject
  unqualified patterns, profile selection, text, through-all, symmetric
  and interval combinations explicitly for nonzero/symbolic taper.
  Preserve existing straight command and IR fixtures. Do not equate
  scale with taper. Existing CADMath.atan gives a symbolic angle.
- #450 dedicated TaperedBox(length,width,height,*,from_z,inset,anchor,name):
  reuse straight lower box and native face-applied tapered extrusion,
  no generic Shape.taper, no Loft. Positive dimensions, strictly interior
  transition and positive inset smaller than half either side. Use
  existing anchor conventions and keep editable height/inset dependencies.
  Prove exact native history, top face area, bounds and independent volume.
  Production _taper_commands establishes native sequence; DEV is not
  required to retain the old fluent Shape method.
- #435 preserve owner-local authored labels and exact native IDs; repair
  only physical native feature collisions, not the public names or
  semantic operation binding. Preserve existing unique names. Verify
  duplicate local sketches/operations in independent components and copies.
- #436 retain exact observed mirrored survivor across source removal;
  no general relaxation of creation/change/removal guards. Prove native
  identity and geometry and reject unrelated changed body.
- #349 extend associative cardinal datum support for bounded composite
  histories, not an arbitrary geometric face heuristic. Preserve distinction
  between named datum and explicit Face, reject ambiguous/unqualified cases.
- #210 separate typed constant from editable translation, preserve units
  and native parameter dependencies. SolidCraft occurrence.move relative
  matrix supports LengthExpr (parent axes); to_matrix numeric only.
  Qualify bounded first absolute placement, then any additional composition
  supported by actual evidence; no numeric snapshot of editable offsets.

Order: cheap frontend/IR/backend tests, then minimal native proofs, then
the full combined S96 qualification. The work items are independent
implementation checkpoints in one candidate, not separate steps.
No consumer source changes or consumer-specific test gate. Retain all
existing test identities and strict backend guards. Changes to the
public API beyond this agreed package or broad new architecture require
review. Knowledge #339 / DHF / Pages remain independent.

## Implementation checkpoint — imported component roots (#464)

Recognize explicit standalone imported decorated component factories without
requiring a local subclass. Keep the existing root binding and declaration
semantics; recognize only the actual decorated factory at runtime, never an
ordinary imported helper. Support direct calls and chains of with_material
and with_appearance, including imported aliases. Preserve ambiguity diagnostics,
nested component isolation, and single evaluation of arguments and factory.
Test imported versus local native parameter names, units, dependencies,
material and appearance, and saved native edits. Constructor material sugar
(#314) and catalog adapter removal remain separate. No merge until qualified.

## Implementation checkpoint — dependent mirror identity

The existing plan already places RemoveCommand immediately after MirrorCommand
for the same source. Bind only the prior observed live result as the allowed
dependent change; retain the exact source-removal guard and all unrelated
identity checks. No new planning metadata or global guard relaxation. A cheap
response test and a nested component saved-edit regression cover the contract.

## Implementation checkpoint — owner-local physical labels

Use existing sketch and named modifier command names. Read the native global
timeline namespace on the first explicit label in each component-model group,
and refresh on collision. Only the outgoing physical label is disambiguated;
the neutral authored identity and existing native-ID feature binding remain
unchanged. Generated names within the same group are not a new public naming
contract. The native regression uses two independent definitions and a copy.
Taper frontend and neutral backend translation tests are separated according
to the existing test ownership contract (pre-repair CI 47512080823).

## Implementation checkpoint — TaperedBox

Compose the straight lower rectangle extrusion and exact-receiver native upper
join through its authored top datum. The lower sketch origin follows the full
outer anchor, avoiding a measured face pick or numeric body repositioning.
The upper angle is the retained negative atan of inset over remaining height.

## Implementation checkpoint — composite cap datums

Extend discovery to either operand of an authored join, retaining the existing
Box support resolver. Two-section lofts contribute the exact symbolic maximum
of the section distances along their common axis. Loft side or oblique
support remains explicitly unsupported; native Face selection remains strict.
The Box+Loft regression exercises current top after independent height edits.

## Implementation checkpoint — occurrence translation

Retain typed length coordinates in PlacementIR. Resolve parameter units in
ModelIR. A fixed dimensioned expression can use the existing numeric pose
path; an editable first placement of an identity occurrence sends the native
relative matrix with expression-valued translation. Validate the observed
initial rigid pose independently. Reject later placement and copy from an
editable pose before native edits until the corresponding history is proven.

## Focused qualification — 2026-12-05

Exact head `5ed3f78d038a5cc38fbc69be5f1a4c0912e5017d`, workflow [47516463055](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47516463055): all five layers passed, including 1,236 unit, 68 integration and 90 selected native cases (366 deselected). Tooling: 228 passed, 9 skipped. All seven new native proofs passed: owner-local names, dependent mirror removal, Box+Loft current cap, first editable occurrence placement, tapered rectangle, tapered box saved edits and tapered box example. Reported qualification duration: 102.4 s. This is targeted evidence, not the permanent qualification. Remove focused model selection for the full gate. No consumer validation or consumer repository changes are part of this acceptance.

## Full-candidate regression review

Exact head `8fd3f5d97a360f3c8eeeb563aff462e9b26bd5a7`, workflow [47516754586](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47516754586): 1,236 unit, 68 integration and all 439 selected native tests passed (17 deselected). Tooling 228 passed, 9 skipped. The final API-evidence validation failed on the newly added TaperedBox operation in the fixed expected public API list. The correction retains the full exact-list and signature assertions, including the new taper arguments. No native regression was found. Before rerunning the combined gate, extend the existing taper proof with an explicit negative circle and initially zero editable angle; also edit the TaperedBox transition height in the saved design. These are additional tests for the already specified S96 scope, not new public contracts.

## Final root consistency review — 2026-12-05

Maintainer directs completion with consistent consumer authoring, no special
imports. Extend the explicit root selection to imported ordinary Python
functions as well as decorated component factories, including module-qualified
calls. The explicit `model = ...` selects the root; ordinary helper calls
elsewhere, nested component defaults and module-level imported assignments stay
ordinary Python. Do not bind Forge library primitives/functions as model
function signatures. Use existing runtime signature and component binding,
not module preprocessing or a new public API. The prior S31 restriction to
local root functions is superseded for these explicit imported root forms.
Verify local/imported equivalence, aliases, qualified calls, native saved edits
and fixed helper inputs before rerunning full exact-head qualification.
