# Change 0404 — S139 feature pattern recovery

Issue #939; maintainer approved the SolidCraft-led implementation direction on 2026-12-11. Baseline DEV 3f6aeae2196501c79bfe29f46eea8006ca330cd1, accepted snapshot S138 7719327bfd2292f112d3172acc262825d6c08ccf; SolidCraft 0.61.0. Preserve S138 and independent test/Pages work.

## Objective and public behavior

Close the gap between exact authored feature selection and actual SolidCraft repetition. Use the existing source argument and exact operation references, not a feature-ID API or MFT-specific implementation. Source review: #475, #784, #807, catalog #286, and SolidCraft revision 4779e45a4dc7e81bded1b43a708281fc55cd3988, patterns_tests.rs. The upstream grouped circular bore + top/bottom chamfers and timeline-order tests (4206, 4226), groove/fillet (5300), skips (2234, 2390, 5811) and existing executed S135 rectangular tests (#789, run 48330779800) are the implementation reference. The independent non-mergeable replay #940 checks the retained witnesses on 0.61.0; it is not a prerequisite for implementing the existing source selector.

First implementation slice: rectangular repetition of the immediate exact fillet/chamfer result on pre-existing corresponding edges. No new public signature or IR serialization. Existing explicit edge picks can prove the repetition mechanism independently; generated cut-edge selection remains separate from pattern eligibility. Existing Python source selection is already supported; only backend realization is missing. Other modifier modes, earlier operations and grouped source collections remain explicit staged work. Do not claim arbitrary geometry is valid or introduce coordinate-derived consumer workarounds.

## Design

1. Preserve exact receiver history, legacy source selectors, existing additive subset and shell lineage predicate. Extend the operation-reference backend eligibility to the immediate rectangular modifier case. Recognize the actual EdgeModifierCommand realization at the existing demanded-span gate. Reuse the same PatternCommand and observed ordered feature identity binding. Keep one immediate target-bound feature without a separate tool. Do not make the shell predicate more permissive.
2. Use the existing backend-neutral HoleIR/BodyPatternIR/EdgeModifierIR to qualify one hole grid followed by one modifier and one modifier pattern; verify source identity, no body copies, exact stations, boundaries, independent volume and saved parameter edits. Preserve the S135 analytic oracle, including sharp bottom rims. Existing explicit seed edge picks are the test input, not a new selector mechanism. Add a public usage witness once backend proof passes.
3. Review the existing grouped source collection precedent in SCPF and SolidCraft timeline ordering. Propose a collection of exact authored sources in the same argument, preserving single selector serialization and rejecting duplicate/foreign/ambiguous applications. Review before changing public signatures or wire format.
4. Review instance omission using existing sketch-pattern index semantics and upstream skip mapping; preserve seed, surviving stations and regeneration behavior. Review before introducing new public parameters.
5. Apply exact generated-edge selection and actual MFT consumer verification. Compare one semantic multi-edge chamfer to repeated seed. Do not change catalog geometry here.

Qualification: focused static/unit/source/backend, then complete current-base Ready qualification and normal owner integration, permanent qualification, archive and separate Extended. No history or gate weakening. The initial candidate remains Draft; full S139 scope is not declared complete by the first slice.

## First implementation checkpoint

Focused qualification 48794406834 passed on c9101e26: 1,399 unit, 475
source integration and 15 selected SolidCraft cases, including both new
modifier-only saved-edit witnesses, count-one, additive, composed cut,
direct Hole and shell lineage regressions. All affected module gates
passed. Total focused qualification 81.3 s (SolidCraft pytest 21.31 s).
Research replay 48792810952 independently passed all six prior witnesses.

## Proposed grouped source design (Draft)

Use the production SCPF precedent: the existing source argument accepts
a sequence of authored operands or exact applied results. No separate
pattern type, feature context or native name. A single item uses the
existing selector representation; a group has distinct exact receiver
offsets in timeline order. Reject empty, repeated, ambiguous and foreign
sources, including an operand and result referring to the same application.
Do not add dependencies that were not selected. Resolve each application
to its already observed native feature span, sort by execution order and
reject missing/overlapping spans. Retain the single-source serialization.
First group realization scope: rectangular and circular patterns with one
target-bound feature per selected application; other group modes and
composed multi-command groups remain unqualified. Sheet and shell lineage
restrictions remain unchanged. Review this proposed API before acceptance.

## Grouped feature checkpoint

Focused qualification 48796121013 on a2d5e771 passed all gates: 1,422
unit, 475 source integration and 19 selected SolidCraft cases, including
the two rectangular dependent groups and the upstream circular
hole-plus-two-chamfers witness in both source selection orders. Both
group cases retained saved dimension edits; circular count edits also
passed. Total qualification 69.3 s (SolidCraft pytest 22.32 s). The
public source sequence is proposed in Draft; no merge or consumer release
has occurred.

## Proposed rectangular feature-instance omission

Reuse the existing sketch pattern's physical, zero-based initial grid
indices (ascending along authored axes, independent of reversal). The
original cannot be omitted, duplicate and out-of-range indices fail
during model definition, and no new raw SolidCraft IDs are exposed.

Source review of SolidCraft 0.61.0 at 4779e45a: sketch/pattern.rs
PatternAlignment::multiplier starts at the original and center alternates
+1,-1,+2,-2. doc/eval.rs PatternRow::offsets and the rectangular loop
(23135, 23705) enumerate first-axis slots outside second-axis slots.
pattern_slots (24679) numbers copies from 2, using persistent two-axis
step addresses. The 2390 upstream engine test proves an exclusion stays
on the same step after the second count shrinks and is restored.

Translate the physical initial grid index to the native slot once:
sort each axis's native signed offsets to obtain physical index -> slot,
then encode 1 + first_slot * second_count + second_slot. Native document
exclusions retain those logical steps after saved count edits. When a
step becomes inactive, restoring count reactivates the saved omission;
this differs from the sketch construction-curve lifetime. It is not a
dynamic complement of changing grid indices. Do not copy the SolidCraft
exclusion engine, and do not conflate skip with skip_members.

Initial scope: rectangular same-receiver feature patterns, including
selected feature groups. Body-pattern, sheet and other-mode omission
remain explicit exclusions pending their own geometry witnesses.

## Rectangular instance omission checkpoint

Focused qualification 48798360349 passed on 1a2ad15: 1,434 unit,
475 source integration and 25 selected SolidCraft cases (39.60 s
backend pytest). All affected module gates passed. Six added public
model witnesses exercise single-hole and hole-plus-chamfer groups,
start/mixed/center alignment, reversal, exact omitted stations,
independent cylindrical/conical geometry and volume, saved count
shrink/restore and pitch edits. The twelve additional validation cases
reject invalid indices, the original and unsupported body omission.
Earlier qualification attempts exposed import/format and declaration
order violations; these were corrected without weakening gates.

The new source sequence and suppression API remain Draft pending
maintainer acceptance. No catalog geometry or pins changed.

## Remaining representative constructions

Verify a direct countersink and a positioned subtractive revolve
through the same rectangular feature pattern, including independent
geometry and saved placement/pitch/size edits. These tests are separate
from the actual Simple MFT model and do not establish cut-generated
edge selection, other modifier/group modes or general instance omission.

## Alternative cut checkpoint and semantic rim selection

Focused qualification 48798972400 passed on ef59f1f: 1,434 unit,
475 source integration and 27 selected SolidCraft cases, including
the countersink and positioned revolve grids with saved edits.

For the next slice, reuse the existing Edges.from_operation(name,
faces=(Faces.TOP,)) selector and the existing feature(name) context
for one applied Hole. No new selector, coordinate pick or public
signature is required. Extend the existing named-operation history
lookup to recognize the named, unsuppressed Hole on that receiver,
and bind the same observed before/after face lineage as for a named
chamfer. Do not select the whole top perimeter or other bores. Keep
the feature context optional for patterns that do not need a name.

First qualify a named through hole in a plate with another unrelated
bore, then select only its top rim, repeat the hole and modifier as a
group, and edit saved dimensions. Reject unrelated, suppressed and
ambiguous labels. Other cut constructors require independent evidence.

The catalog worktop currently removes four ring-2 diagonal grid
positions and eight ring-1/ring-3 diagonal positions become slot ends.
Use the union of those twelve positions for a worktop-size library
witness, retaining the existing catalog implementation and physical
design approval boundary. No catalog pin or geometry changes.

The semantic named-hole rim witness passed on 12e1101 in focused
qualification 48805386707 (1,436 unit, 475 source integration and 28
selected SolidCraft cases). The unrelated bore remains sharp and
the four repeated bores retain their top bevels through saved
placement, diameter, thickness, pitch and bevel changes.

The next witness matches the catalog layout at DEV 6a2fce2ec734004a17aaa72556beea69b4b5009f
but is a library test, not a consumer acceptance. The independent
volume sums the rectangular plate, four corner triangles, eight
stadium cuts and 51 disjoint cylindrical bores with conical entry
bevels. Inspect all bore and slot-cap stations and surface areas.
The pattern follows the existing sketch suppression index convention;
the eight slots use the existing sketch pattern and mirrors.

## Worktop-size geometry checkpoint

Focused qualification 48806173550 passed on 1bfda1f, 1,436 unit,
475 source integration and 29 selected SolidCraft cases. The full-size
worktop case passed, including all 51 bevels, 16 slot caps, eight slots,
outside bounds, independent volume and four saved dimension edits.
The additional worktop case took 40.86 s; total focused qualification
was 142.6 s. Retain the byte-identical consumer-like witness in Extended
alongside the existing pinned worktop regression, rather than adding a
second full worktop to the primary library gate. The small independent
rim, grouped pattern, omission, and saved-edit tests remain primary.
The Extended relocation requires its own accepted-revision run.

## Other existing pattern modes

Production Forge main bd9f4a4749c72be115eec78637ebf75667770cb1
(cadlib/src/scpf/frontend/patterns.py) accepts a Shape or a list/tuple
of applied Shapes for rectangular and circular features. Its first
rectangular direction is also its linear mode. It has no matching
path group or public instance-omission argument in that module.
CBPF retains its own established count pairs, plane, start/center/end
alignment and exact receiver identity. No compatibility migration
or production change is required.

For existing feature pattern methods, qualify dependent groups in
linear and path modes and immediate modifiers in linear, circular
and path modes. Keep the existing additive restrictions, exact
single-command-per-application requirement and whole-body boundary.
For the modifier-only witness, allow the existing named rim selector
to follow a feature pattern on the same receiver, but only where the
original generated face identity remains exact and survives. Reject
whole-body patterns and stale topology; never substitute a copy's
edge. This changes supported combinations, not public signatures.

Other-mode instance omission needs a separate review of index meaning
for circular wraparound and path orientation. Keep it rectangular-only
in this candidate; do not silently reinterpret indices as SolidCraft
slot numbers.

## Shared path sketch correction

Focused run 48807567739 passed 1,437 unit and 475 source integration
cases and the separate linear/circular chamfer witnesses. The second
path pattern failed with a duplicate Path label: the same completed
SketchIR was being created twice within one solid execution. The
frontend already preserves its exact identity. Retain the observed
path sketch and ordered curve identities by object identity within
that execution only. Never merge equal but separately authored
sketches or cross component owners. Verify one path creation and
identical observed path references for both operations, including
saved dimension edits. This is a path realization correction, not a
new pattern interface.

Focused qualification 48808692020 passed on 51532859: 1,437 unit,
475 source integration and 40 selected SolidCraft cases, including all
12 new combinations of linear, circular and turning path patterns,
fillet/chamfer and separate/grouped feature repetition. The shared
path correction is proven by exactly one path sketch and the same
observed sketch/curve identities for both patterns. Every saved edit
retains exact bore locations, ring lengths and analytic volume.
All five qualification layers and affected module gates passed.

## Remaining omission design review

SolidCraft 0.61.0 eval.rs (23724–23883, 24679) derives path transforms
from successive arc-length offsets, wrapping closed paths, and circular
transforms from signed alignment multipliers and a count-dependent angle
step. The format v78 exclusion record stores whole placements separately
from member exclusions. A proposed one-dimensional public omission index
would sort linear and circular offsets in authored positive-axis order,
using unwrapped signed angles for a circular pattern, and follow path
travel order for path patterns. Convert the initial index to the stable
step address once, never to the current physical angle or position on
subsequent edits. Review this proposal, especially the seam and negative
angle behavior, before introducing parameters. No additional public
omission mode is accepted or implemented here.

## Complete primary qualification request

The candidate is ready for the full active-step primary test suite on
its current base. Request all library tests without changing the
permanent qualification policy. The PR remains Draft until review of
the proposed API and all acceptance evidence. Catalog changes, permanent
qualification, archive and separate Extended are still outside this
request.

## Complete Draft qualification and review — 2026-12-11

[Full primary qualification 48809362247](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48809362247)
passed on `2996f6ed6a3a3fc65d2b2e995926015269b2ca23` against DEV
`3f6aeae2196501c79bfe29f46eea8006ca330cd1`. All five layers
and four affected independent modules (build, documentation,
verification, Pages) passed. The runner reports 1,437 unit, 475
source integration, 606 primary SolidCraft and 538 tooling tests.
The complete primary inventory used four CAD workers; qualification
took 202.1 s, of which the backend phase took 134.5 s. Eighteen
of the 624 collected CAD cases were outside the primary inventory.
This is Draft evidence, not Ready qualification or permanent acceptance.

Review of the group planning path found a scope gap: the singular
operation-reference path applies the existing immediate rectangular
additive eligibility predicate, but the grouped path only validates
feature spans and target ownership. A sequence could therefore bypass
the declared additive restriction. Preserve the existing predicate for
every selected additive join in a group, including the requirement that
the join be immediate, rectangular and a direct cylinder or exact
face-attached extrusion. Keep all already-qualified hole, cut and
modifier group paths unchanged. Do not extend additive pattern support
by inference from command count.

Add neutral backend-unit witnesses for a box join, a non-rectangular
cylinder join and an earlier cylinder join inside a group; reject these
at backend translation with the existing unsupported-operation
diagnostic. Verify that a supported immediate rectangular cylinder
join can still bind its exact source alongside an earlier direct cut
in the plan; this is a planning check, not new measured geometry
qualification. Add a negative witness for a multi-command composed
cutter selected alongside a separate modifier. Retain the existing
singular composed-cutter behavior. No public signature or new geometry
scope is requested. Requalify the complete candidate after this repair.

## Scope repair and candidate documentation

The grouped additive check is now shared with the single-source
eligibility check. The three invalid additive cases, the valid
two-command plan and the rejected multi-command cut are linked to
VER-SOLPAT-GROUP-SCOPE. The latter two tests are neutral backend-unit
cases, not additional SolidCraft geometry witnesses. The API text
now states that additive restrictions also apply to grouped sources.
The current design log, plan and Unreleased changelog describe the
candidate without claiming integration or archive acceptance.

## One-dimensional omission proposal — concrete index examples

Source review at SolidCraft 4779e45a:
[pattern tests](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L5811-L5923)
cover invalid whole-placement exclusions, canonical step storage,
undo/redo, and dormant exclusions retained across count reduction
and restoration for rectangular, circular and path commands.
[Transform generation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/doc/src/eval.rs#L23724-L23883)
shows that a full circle uses angle/count, a partial circle uses
angle/(count-1), and a closed path wraps successive travel distances.
The upstream tests were read, not rerun in this session.

Proposed public argument for later review: `suppress: list[int] | None`
on linear, circular and path feature patterns. The indices describe
initial positions, not SolidCraft slot numbers. Reject duplicates,
non-integers (including bool), out-of-range values and the original.
Keep body and sheet omissions outside this proposal.

| Mode and initial arguments | Ordered public positions | Omitted public index | SolidCraft skip slot |
| --- | --- | ---: | ---: |
| Linear, count 5, center | -2, -1, 0, +1, +2 pitch units | 0 | 5 |
| Linear, count 4, center, reversed | -2, -1, 0, +1 pitch units | 0 | 4 |
| Circular, count 4, +360 degrees, start | 0, 90, 180, 270 degrees | 2 | 3 |
| Circular, count 4, -360 degrees, start | -270, -180, -90, 0 degrees | 0 | 4 |
| Circular, count 5, +120 degrees, center | -60, -30, 0, 30, 60 degrees | 1 | 3 |
| Path, count 4, pitch 20 mm | 0, 20, 40, 60 mm from seed station | 2 | 3 |

Circular indices sort unwrapped signed angles around the authored
positive axis; a full circle must not be re-sorted at the angular
seam. Negative angles invert the order, as does reversal. Path
indices follow cumulative travel from the seed station, even
when the physical path wraps across its starting point. The seed
always survives; it need not have public index zero in centered
or reversed patterns.

Persist the selected logical placement step when building the
SolidCraft model. On subsequent saved count or angle/pitch edits,
do not recompute the omission from the new physical index. Circular
angles can change with count and extent; this does not promise a
fixed world angle. A path pitch edit can move a station around a
turn; this does not promise fixed coordinates. An inactive step
must become omitted again when the count is restored. A fresh
Python execution validates indices against its own initial count.

Implementation only after review: reuse existing physical-axis index
validation and SolidCraft slot translation; map linear to one-axis
rectangular, circular to signed angular ordering, path to travel
ordering. Do not copy the persistent exclusion engine into CBPF.
Use unit tests for the table above, seed rejection and duplicate
validation; then small SolidCraft fixtures for single-hole and
hole-plus-modifier groups, count shrink/restore, partial/full circle,
negative angle, reversal, path turn/seam and saved pitch changes.
Prove exact surviving stations, independent volumes and reopened
history. The complete group must disappear, not merely one member.
Do not add this API or claim measured geometry until approved.

## Maintainer scope confirmation — 2026-12-11

The maintainer explicitly confirmed that linear, circular and path omission
belong to S139; do not defer them to another milestone. Implement the
one-dimensional index proposal above alongside existing rectangular omission.
Keep the public default None and existing no-omission serialization. Use
zero-based ordered positions, reject the seed and invalid indices at model
definition, and translate to SolidCraft skip slots at backend translation.
For circular patterns sort by unwrapped signed angle, including negative
angles and reversal. Path indices follow travel order, not world coordinates.
Retain step identity through saved edits. Scope is ordinary-solid feature
patterns only; no body/member or sheet omission extension. Add frontend
validation, backend slot mapping and measured SolidCraft cases for single and
grouped sources, including saved shrink/restore and pitch/angle edits. Update
public API, specification, verification, changelog and candidate summary in
the same PR. Complete full qualification before integration.
