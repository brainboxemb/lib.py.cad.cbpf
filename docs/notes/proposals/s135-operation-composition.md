# S135 — Operation composition and architecture recovery

Status: **design preparation**, #784. No approved public extension or
new product milestone. Baseline `9a0900da24c7ba1a045ec890f1c3857aa93a5851`, accepted S133. S134
[Change 0348](../../dhf/changes/0348-cut-contour-edge-lineage.md) records
the investigation and proposed disposition; review it before S136
implementation. The sequence is in the [current plan](../plan.md).

## Problem

The Simple MFT needs a chamfer on repeated circular dog holes without
altering the slots or outside perimeter. The Flex Bench Dog needs an
exact selection of cut-generated slot boundaries and reliable blending.
Both are ordinary model compositions, not a request for a new
consumer-specific primitive.

The original [M1 design A1.4a](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/93f32513925b777b8d7cd146fead08478ac7d350/docs/design/oo-modeling-dsd/01-operations.md)
explicitly excluded fillet, chamfer, shell and previous pattern results
as repeat sources in A. [Change 0198](../../dhf/changes/0198-generic-operations-and-backend-core.md)
accepted a bounded initial subset. The [M1–M4 review](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/93f32513925b777b8d7cd146fead08478ac7d350/docs/design/oo-modeling-dsd/10-s103-closeout-review.md)
retained these exclusions. Thus the original structural design was not
a promise that every combination worked. The gap is that those
deliberate boundaries were never reconciled with the broader
SPEC-SOLPAT-SOURCE wording and later user requirements. We must not
mistake passing tests of bounded behavior for complete composition.

## Current implementation findings

| Owner | Actual restriction | Impact |
| --- | --- | --- |
| [history.py](../../../src/cbpf/ir/operations/history.py) | resolve_applied, history_offset and at_history_offset share JOIN/CUT-only eligibility | Chamfer and fillet have modifier lineage but cannot be selected as applied pattern sources |
| [Shape](../../../src/cbpf/frontend/primitives3d/shape.py) | _pattern_source binds one exact source; feature_suppress_when also calls resolve_applied | Changing the common predicate alone may change suppression behavior; preserve cut-only applicability and diagnostics |
| [BodyPatternIR](../../../src/cbpf/ir/shape.py) | Three mutually exclusive legacy/name/offset selectors, each for one authored operation | A dependent set of independently authored operations has no representation; one composed cutter already realizes several features |
| [pattern_sources.py](../../../src/cbpf/backend/solidcraft/pattern_sources.py) and [patterns.py](../../../src/cbpf/backend/solidcraft/translators/patterns.py) | Every operation_ref requires immediate rectangular additive cylinder or exact face-attached extrusion; one feature command | Earlier cuts and other structurally identified applications are blocked, independently of actual runtime capability |
| [ShapeTranslator._realize](../../../src/cbpf/backend/solidcraft/translators/shape.py) | Demanded pattern span accepted only for HoleIR or BooleanIR with a matching operation command | A second backend gate would reject modifier seeds even if the frontend and pattern planner were changed |
| [shell_faces.py](../../../src/cbpf/backend/solidcraft/shell_faces.py) | Reuses the immediate additive predicate for shell lineage | Broader pattern eligibility must not silently assert survival of shell faces |
| [modifiers.py](../../../src/cbpf/backend/solidcraft/translators/modifiers.py) | _operation_source recognizes named EdgeModifierCommand; join selection demands a pure join spine | Cut-derived edges cannot use the same operation reference contract |
| [PatternCommand](../../../src/cbpf/backend/solidcraft/commands/pattern.py) and [SolidExecutor](../../../src/cbpf/backend/solidcraft/executors/solid.py) | Already bind a distinct ordered tuple of observed feature names from plan indices | Reuse the existing execution path; no new general pattern command or duplicate registry needed |

These are code-inspection findings, not new execution results. No single
predicate or type-list edit can implement the intended system. Reuse
the existing history, typed command plan, exact feature span, topology
executor and BodyExecution; change ownership only where demonstrated.

### Eligibility is not a relation category

`SourceOperationIR.lineage()` defaults to the same-receiver MODIFIER
relation. Shell, edge modifiers and several sheet-forming operations
inherit it. Adding MODIFIER to the existing shared predicate would
therefore admit more than chamfer and fillet. It would also affect
suppression resolution and serialized operation offsets.

In S136 retain one receiver-history traversal. Separate exact
application lookup from the rules of the requesting use. Extend only
the reviewed operation kinds for that use; keep the neutral IR free
of SolidCraft capability checks. Preserve the existing JOIN/CUT
resolution, legacy indices, suppression rejection stages/diagnostics
and pre-fold sheet suppression addresses. Verify that shell, sheet
fold/flange/hem/perforation, transforms, intersection and prior
patterns do not accidentally become repeatable. Existing shell-face
survival checks must remain narrower than generic identity lookup.

### Production SCPF comparison

At [production revision 92a32a8](https://github.com/brainboxemb/lib.py.solidcraft.forge/tree/92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9),
the first positional pattern source already accepts a list or tuple
of features. The frontend and rectangular/circular pattern IR retain
multiple feature references. This supports evaluating the same
source-argument convention in CBPF rather than inventing a feature
context or another public grouping abstraction.

Do not copy the implementation: its recursive containment search and
prefix-generated feature names differ from CBPF's exact receiver
history and observed feature binding. In particular its automatic
history-name mapping does not include edge modifiers. The production
syntax alone does not establish a working modifier pattern.

Recommended review choice: retain the existing single-source syntax,
and consider an explicit ordered collection of exact applied results
in the same argument for S137. Resolve each application uniquely,
reject repeated or foreign selections, and use receiver-history order
for the realized feature span. Do not silently include dependencies,
guess feature names or introduce separate pattern command ownership.
The collection syntax, serialization and supported modes still need
approval.

## Required design distinctions

The following are proposed functional design rules, not accepted new
SPEC records. After review, update the existing functional and backend
authorities before implementation.

1. **Identify an application.** An exact authored result shall identify
   its operation on the current receiver. An operand may identify its
   unique application. Equal but unrelated objects, ambiguous multiple
   applications and foreign ownership shall not be silently resolved.
   History traversal respects independent body and component boundaries.
2. **Choose a use.** Being identifiable does not mean an operation can
   be repeated, suppressed or used to select surviving edges. Each use
   defines applicable operations and errors. A cut-only suppression
   operation remains cut-only. Preserve existing legacy selector meaning
   and serialization. Do not make a neutral history predicate a list of
   SolidCraft capabilities.
3. **Repeat operations.** A body pattern repeats a body. A feature pattern
   repeats the selected applied operation on the receiver. A dependent
   group of explicitly selected applied operations, if accepted and
   supported, repeats them in their original application order at each
   placement. Do not confuse multiple logical sources with a single
   authored operation that realizes several commands. Do not include
   unrelated dependencies, create new standalone bodies, or replace a
   pattern with a Python loop. Public syntax for multiple sources is
   deliberately not chosen.
4. **Select generated geometry.** An authored operation reference
   identifies the origin of geometry; the adapter resolves its surviving
   geometry on the current receiver. Scope the requested face side or
   relation explicitly. Reject unsupported, missing or ambiguous
   observations; do not guess by coordinates or global names.
   Selection is distinct from execution grouping.
5. **Apply a modifier.** Apply the requested radius/setback only to the
   selected material edges. If a logical modifier needs several CAD
   feature commands, preserve exact grouping and resulting feature
   identities; an incomplete modification is not a successful result.
   Re-observe after changes where necessary, and never retry a failed
   mutation as though the model were unchanged.

The public code for ordinary operations should remain simple and not
require explicit CAD feature IDs or a mandatory feature context. Select
the final syntax only after comparing existing direct-source and named
selector semantics and actual runtime feasibility.

## Composition matrix — first audited slice

This matrix is a review aid for the affected operation families, not a
new machine-readable capability database. "Proven" below refers to the
existing bounded contract and its identified verification, not every
combination. "Source witness" is upstream test source inspected, not
a newly run SolidCraft or CBPF result.

| Application | Current CBPF direct feature source | Actual limitation / witness |
| --- | --- | --- |
| Root primitive, extrusion, revolution, loft | Not an applied seed | Whole-body repetition is a different operation |
| Immediate additive cylinder / face-attached extrusion | Rectangular, proven subset | VER-SOLPAT-NATIVE-ADDITIVE |
| Other additive join, earlier application, other modes | Neutral source may resolve; realization restricted | VER-SOLPAT-ADDITIVE-SCOPE proves fail-closed behavior; upstream join+later cut witness |
| Cut and Hole | Existing legacy qualified cases | VER-SOLPAT-NATIVE-DIRECT-HOLE, -VENT, -PLATE; do not assume arbitrary later history |
| Composed cylinder/cone cutter | One authored source, ordered feature span, rectangular | VER-SOLPAT-NATIVE-COMPOSED |
| Boolean intersection | Not a direct feature seed | Original DSD exclusion; no new evidence |
| Chamfer or fillet | Rejected by neutral eligibility | Three CBPF gates; both modifiers proven in rectangular modifier-only and hole+modifier constructions at the CAD boundary |
| Shell / plastic | Shell not eligible; placed plastic may resolve but repeat lowering is restricted | Boss command unsupported in recorded 0.54.1 test; reassess current version, not infer from a cylinder join |
| Prior feature pattern | Not a direct feature seed | Upstream pattern-of-pattern / mirror source witness; dependency semantics require review |
| Move / rotate / rename | Traversable, not repeat seed | Coordinate and operation ordering need separate evidence |
| Copy / mirror / body pattern / component | Independent history boundary | No cross-owner or private tool history search |
| Sheet-metal applications | Existing pre-fold cut subset only; separate rules | Do not generalize ordinary-solid support to folded sheets |

### SolidCraft 0.57.0 source review

Pinned release source `7e2995b7b28dc8bde00ff9159c191839a95634f6`,
[patterns_tests.rs](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/engine/src/cmd/patterns_tests.rs):

| Upstream test | What its assertions establish in source |
| --- | --- |
| circular_pattern_of_a_hole_and_its_chamfers_copies_all_of_them | Six stations including the original hole, each with top/bottom chamfers; analytic volume |
| pattern_of_features_picked_in_any_order_copies_them_in_timeline_order | Reordering input feature names retains the reference volume |
| circular_pattern_of_a_groove_and_its_fillet_rounds_every_copy_alike | Ten stations including the original revolved cut and fillet; face-type counts and volume |
| a_pattern_of_a_join_and_a_later_cut_keeps_the_original_cut | Dependent join/cut, analytic volume and original cut face names |
| circular_pattern_of_a_combine_cuts_a_slot_round_the_axis | Six slots from a Combine operation, analytic volume and retained tool body |
| patterns_and_mirrors_of_patterns_and_mirrors | Pattern/mirror composition, one body, material/void stations and volume |
| rectangular_pattern_skips_slots_without_moving_remaining_holes | Selected pattern instances omitted, exact remaining centers and reopen |

Do not extrapolate these tests to arbitrary shapes, modes or saved edits.
### Executed runtime feasibility — rectangular chamfers

The research-only [PR #789](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/789)
exercises the installed SolidCraft 0.57.0 runtime directly, below the
unimplemented public CBPF modifier-pattern interface.

[Run 48327664122](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48327664122),
research head `ab823bee21feb8941d0c6886f92c644b427609ed`, passed
both independently constructed 80 × 60 × 8 mm plate cases:

| Construction | Result |
| --- | --- |
| Repeat hole and chamfer together | Four bored and beveled stations; saved edits and restoration pass |
| Pattern the holes first, then repeat only the chamfer | Same four bored and beveled stations; saved edits and restoration pass |

The test checks closed body, independent analytic material volume,
bore axes, conical face positions and rim circumferences, including
absence of bottom bevels. After reopening, each case changes both
pitches, diameter, thickness and setback and restores all five in
reverse order. The pytest execution was 4.72 s for two cases;
backend stage 4.9 s, whole focused runner 37.5 s. Static and all
selected module checks passed. Artifact 16296033788 has digest
`sha256:63e7f95859f83b644b85842870c437cd2099113a04539b231536551f02d094e0`.
These are feasibility results, not public API acceptance.

Earlier attempts failed on formatting, a missing test contract,
overly strict numerical normal equality and a concurrent DEV update.
Those failures were corrected; they do not establish CAD-operation
failures. Research inventory and selection are temporary and must not
be merged.

### Executed fillet and stronger boundary verification

[Run 48330491627](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48330491627)
extends the independent plate witness to both chamfer and fillet,
with modifier-only and hole-plus-modifier construction. All four
cases passed, including the ten saved edits/restores per case.
Each larger top rim is now connected to its original bore through the
observed intervening modifier face; the lower rim stays sharp and the
cylindrical wall area proves the correct axial extent.

For a round of radius c, the independently integrated removed
cross-section is a square minus a quarter circle. Its area
A = c²(1 − π/4) and radial first moment M = c³(5/6 − π/4)
give removed volume 2π(rA + M). A separate CadQuery 2.8 construction
agreed with this expression within 8e-12 mm³ at r=3, c=0.5 and
r=3.5, c=0.7 mm.

| Repeated features | Pattern command only, including RPC |
| --- | ---: |
| Hole and chamfer | 0.095 s |
| Chamfer only | 0.044 s |
| Hole and fillet | 0.107 s |
| Fillet only | 0.073 s |

These are single observations, not comparative performance claims.
Four tests took 7.45 s; backend 7.7 s, focused runner 38.8 s.
Research head `afce5eeb5d6438d5adeb5c72ef1060261ea1c5e9`,
artifact 16299420484,
`sha256:b982b02456664f3d135820d24de84215c0620dbc57f60a945d487f26d992f084`.
The downloaded archive digest and its per-case timing files were
checked. The earlier stale-base and format-only failures did not
exercise geometry.

### MFT composition choice

The [catalog source](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f362355f2279b42b6f8dca833086135bf0066147/models/components/simple_mft/cbpf/SimpleMFT.py)
cuts 59 circles from a 9 × 7 grid and then cuts eight slots. Four
diagonal grid sites are omitted; eight additional circular holes are
absorbed by the slots. The finished worktop has 51 circular holes.

Preserve the sketch-pattern cut as an option: it is not necessary to
convert every bore into an independently authored hole just to obtain
a chamfer pattern. Compare a repeat of the chamfer alone after the
slot cuts, with twelve omitted stations, against a semantic selection
of the 51 remaining top hole boundaries. A pre-slot bevel is another
possible ordering only where the absorbed bore's outer radius remains
inside the slot end.

For a **research-only** setback of 0.5 mm and nominal radius 10 mm,
the eight absorbed bevel mouths would have 1.5 mm clearance inside
the radius-12 slot ends. Independent point-to-segment calculations
give at least 31.24 mm clearance between remaining bevel mouths and
slots at 76 mm pitch, and 30.53 mm at 75 mm pitch with unchanged bore
diameter. The nominal 51 bevels remove 407.228948 mm³. These analytic
checks establish geometric separation for the tested dimensions, not
CAD execution, all parameter ranges or approval of a catalog dimension.

[Run 48329037662](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48329037662)
passed the pinned MFT fixture with a single chamfer and one rectangular
feature pattern with twelve omissions. Research head
`990ac1c9f476e19a24d5af4d60885a3ac4cca151`, fixture blob
`da8f0de9b5413107197d27e167bf87f85b044ce9` (import adaptation only).
It verifies all 51 bore and 16 slot-end cylinders, exact conical
bevel centers, cylindrical wall areas, outer bounds, analytic volume,
saved reopen, pitch 76 → 75 mm, setback 0.5 → 0.7 mm and restoration.
Pytest 27.40 s, backend stage 27.6 s, whole focused runner 58.4 s,
session wall 25.7 s. Static and selected module checks passed.
The downloaded artifact verifies the 3.724 s pattern command time,
93 → 144 faces and nominal material volume 7,397,527.729136 →
7,397,120.500188 mm³. Its SHA-256 agrees with the workflow digest.
Artifact 16298705084, digest
`sha256:e98ae54a9e2caeed93143364d165bb4ea23cbcf39c003434d29d9f2c8e680f26`.

The direct SolidCraft command uses the observed component and feature
identities; the original hole/slot construction is unchanged. The
research omission indices are original-inclusive, second direction
varying first. This establishes that the actual MFT construction can
receive the intended modifier pattern at the CAD boundary. It is not
a qualified current catalog change or a public CBPF selector: the
research seed is identified by its expected station and observed
face adjacency. The public omission, generated-edge selection and
modifier-source interfaces still need review.

### Same-fixture MFT comparison

The final research [run 48330779800](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48330779800)
passed all six cases (four small modifier-pattern cases and both MFT
constructions), 561 deselected. Research head
`690bc2f387f9c7c0bee6ce718d9e96a23e27e4a3`; pytest 61.21 s,
backend 61.5 s, complete focused runner 103.5 s. All selected
static/module checks passed.

| MFT modifier construction | Chamfer command | Pattern command | Combined commands |
| --- | ---: | ---: | ---: |
| One seed and rectangular repeat with twelve omissions | 0.188 s | 5.869 s | 6.057 s |
| One chamfer of 51 observed hole-top edges | 2.842 s | — | 2.842 s |

Both produced identical measured nominal volume 7,397,120.500188 mm³
and the same volumes through saved edits and restoration, with all
51 bevel centers, 51 bore cylinders and 16 full-height slot-end
cylinders verified. An additional independent inspection of the
downloaded face traces derived all sixteen slot-end centers from
pitch and 80 mm straight slot length. Every observed center agreed
within 3.1e-11 mm, including at pitch 75 mm and after restoration.

These are single observations on one runner, including command RPC,
not a statistically established speedup. They show that a large
selection is not automatically worse than feature repetition. The
direct chamfer selected existing hole-top adjacencies by observed
radius and station in a research test; neither research route has
the approved semantic public reference needed in the actual catalog.

**Recommendation for review:** use the simpler one-operation semantic
selection for this MFT if S138 qualifies it and the consumer review
agrees. Keep the general modifier-pattern work in S136/S137: it is
a useful independent modeling capability. Do not introduce a public
pattern-omission API solely to satisfy this MFT now that the direct
route is proven feasible. If omission support is independently
approved, prefer the existing sketch pattern's zero-based grid
coordinate convention over exposing SolidCraft's flattened slot
numbers; define origin/alignment and invalid/excluded-seed behavior
explicitly before implementation.

Artifact 16298129641, digest
`sha256:42bbce09f374e2983f020dbe76772545fd8f859b01528feb4541bfcb2e6dff2b`.
The downloaded archive digest, timing JSON and face/measure traces
were inspected. No reference geometry, accepted snapshots or current
catalog source were modified.

## Concrete verification design

These are proposed product acceptance witnesses, not new verification
IDs. The direct runtime chamfer feasibility results above are already
executed; they do not replace the proposed CBPF acceptance tests. Update the existing specification and verification
records on approval. The dimensions below belong to small independent
fixtures, not to the catalog products.

### S136 — operation identity before realization

| Case | Expected observable result |
| --- | --- |
| Exact earlier applied result, followed by another operation | Resolves to that earlier operation on the receiver, not the latest operation or the operand's private history |
| Same operand applied twice | Operand-only selection is ambiguous; selecting each exact applied result distinguishes the two applications |
| Distinct equal-valued operands | Does not substitute one for the other |
| Independent body, copied receiver or foreign component | Rejects an application outside the applicable owner/receiver history |
| Fillet/chamfer result | Identifiable without requiring a CAD session; identifying it does not assert repeat support |
| Existing cut suppression and legacy pattern selectors | Existing applicability, serialized selectors and diagnostics retained |

Recommended internal change sequence (pending design approval):

- In `ir/operations/history.py`, use one receiver spine and exact
  identity matching. Let the requesting use supply its admissibility
  rule. Keep the existing JOIN/CUT rule for the suppression call path
  and retain `can_suppress` as the cut-only final policy. Do not treat
  every operation inheriting MODIFIER as an edge modifier.
- For feature selection, recognize exact `EdgeModifierIR` results
  in addition to the current source types. Use the same rule for
  source lookup and both offset directions. Keep the existing
  contiguous legacy cut/revolve history, serialized `source_step`,
  named feature and single `operation_ref` meanings. A modifier's
  offset is its position on the full receiver spine, not a renumbered
  list of eligible nodes.
- In `frontend/primitives3d/shape.py` and `BodyPatternIR`, preserve
  mutual exclusion of selectors and owner checks. A successful
  identity lookup is not permission to claim runtime realization.
  In S137 change the adapter gates, not the history to conceal
  unsupported CAD cases.
- Extend the existing receiver-history and generic-pattern-source
  unit tests. Include shell and all sheet-forming operations, invalid
  offsets, duplicate/equal values, independent bodies, reuse of a
  cutter, legacy named feature addressing and suppression behavior.
  Keep all existing tests; update only expectations explicitly
  changed by approved specifications.

Run these checks at the authoring and IR layers. Inspect operation
identity, root ownership and exact serialized selectors, not just
whether a call raises an exception. Exercise all existing pattern modes
where source selection is common; do not broaden their CAD capability
by passing a shared source-resolution test.

### S137 — repeat a feature or an explicitly selected group

Use an 80 × 60 × 8 mm plate with four circular through holes of
diameter 6 mm, centered at (±20, ±15) mm. The top has a 0.5 mm
45-degree bevel at each hole mouth, and the bottom remains sharp.

Investigate independently:

- Repeat only a chamfer onto an already existing four-hole arrangement.
- Repeat a hole and its dependent chamfer together, starting with one
  hole. Check the original-inclusive count and exact feature order.
- Use a separate fillet fixture with a measurable rounded section.
  A chamfer result cannot establish fillet behavior.

For hole radius r, plate thickness h and top bevel setback c, the
independent removed volume per hole is
π r² h + π c² (r + c/3). The second term follows from rotating the
right-triangle bevel section about the hole axis. For the dimensions
above, the remaining plate volume is 37485.272939 mm³.
Check four distinct bore axes and radii, four top bevels with outer
radius 3.5 mm, absence of bottom bevels, unchanged outer bounds and
one material body. Volume alone is insufficient: modifying a wrong
edge could remove the same amount of material.

Save, reopen, change pitch, hole diameter, plate thickness and
chamfer setback independently, then restore the starting parameters.
Check the analytic volume and feature stations after each edit.
Check a count change separately where supported. No Python replay.
An unsupported chamfer-only repeat must remain an explicit capability
limitation, not be replaced with unrelated geometry or a repeated
hole cut. A qualified hole-plus-chamfer pattern does not establish
chamfer-only repeat, or vice versa.

### S138–S140 — selection, execution and consumer composition

For selection, add an unrelated through slot to a small hole plate.
The reference must identify only the intended top hole boundaries.
An independently derived edge-set check excludes the slot, bottom
hole boundaries and outside perimeter. Exercise lost and ambiguous
references and wrong receivers. Do not select by numeric coordinates
in the implementation under test.

For grouped blending, use the S134 split-stem geometry and its measured
41/12/29 edge partition and four connected groups. Verify the selected
set separately from group execution, record exact observed features,
check geometry and saved edits, and report actual commands and queries.
A successful ordering for this geometry is not a universal ordering rule.

Finally, execute the actual catalog consumers, not just the simplified
witnesses. The Simple MFT slot and perimeter and the Flex Bench Dog
Free/Installed fit must retain their intended behavior. Compare against
independent catalog expectations and record the precise qualified
library revision. A synthetic fixture is not consumer acceptance.

## Ordered acceptance checkpoints

| Step | Required result before proceeding |
| --- | --- |
| S135 | Review current architecture and proposed functional responsibilities, reconcile SPEC/API/BKS wording and capability exclusions, agree the scope and verification of each subsequent change |
| S136 | Exact operation identity and use-specific eligibility verified at frontend/IR; cut suppression and legacy indices remain unchanged; no backend-specific state or unproved feature support |
| S137 | One applied modifier, then explicit dependent operation set if approved; exact ordered CAD features, independent geometry, station count, retained receiver and saved edit/reopen; fail closed for unsupported combinations |
| S138 | Exact operation-derived boundary selection, independent edge-set oracle, owner and receiver-face scope, invalid/ambiguous references; existing selectors unchanged |
| S139 | Connected modifier grouping where required; observed feature span and validated transitions, saved regeneration, no hidden retries; compare command/query count and elapsed time with S134 |
| S140 | Actual Simple MFT, Flex Bench Dog Free/Installed, Coupler, additive annulus and Hole Plate; independent geometry/fit, saved edits and performance; catalog acceptance separate |

Source-only verification is the first gate, not evidence of geometry.
Use existing TEST/VER ownership and the actual independent checks in
the relevant integration layer. The accepted full and permanent gates
remain mandatory for each software milestone. No new step is allocated
for this draft or purely editorial architecture cleanup.

## S136 implementation boundary for review

The first implementation slice is an internal, behavior-preserving
separation. Introduce exact application lookup on the existing receiver
spine, independently of applicability. Preserve the existing JOIN/CUT
selector behavior and its diagnostic at existing call sites. Do not
change public pattern acceptance or the serialized selector schema in
this slice. A later reviewed change may admit exact edge modifier results
for pattern selection, with matching encoder and decoder policies.

Acceptance checks:

- Exact earlier result resolves to its own application, not the latest.
- Reusing an operand twice is ambiguous; distinct result snapshots remain
  distinguishable.
- Equal-valued unrelated operands do not match by equality.
- Copy and independent receiver boundaries prevent lookup of earlier
  private history.
- A modifier result is identifiable internally without making it a
  repeatable or suppressible feature.
- Existing cut/join selection, full-spine offsets, legacy selectors and
  suppression diagnostics retain their existing behavior.

Use existing receiver-history tests and neutral IR fixtures. Run source
checks first; retain full qualification before integration. No backend
realization change, public capability claim or active milestone advance
is authorized by this proposal alone.

## Review decisions still open

- Which operations need identifiable results versus actual repeat,
  suppression or generated-reference support, including prior patterns,
  shell and sheet-metal boundaries?
- How should multiple explicitly selected dependent operations be
  expressed using the existing source interface? Preserve exact legacy
  wire semantics; do not introduce a second operation identity model.
- Can the existing reference syntax express cut-side/receiver-side
  scope without ambiguity? Do not decide new arguments before S138.
- When a logical modifier needs several CAD features, how are these
  observed, named and addressed without changing configuration and
  pattern identity semantics?

No product code, public API, executable SPEC/BKS/VER files, tests,
qualification policy or historical snapshots are changed by this
design preparation. The draft current architecture is separate from
the proposed requirements above. It must not be accepted as proof of
a feature that remains unimplemented.
