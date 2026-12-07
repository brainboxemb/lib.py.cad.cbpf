# Change 0292 — Semantic sheet edge selection

Issue #595; proposed S122 after S121 accepted archive. Design preparation on
S121 DEV 378aacfef98f915b5409a44dd865249019ebe2f8. Maintainer requested
continuation of S121 and parallel S122 preparation. Do not advance step.txt
or stack dependent software before the permanent S121 archive. Coordinate
the independently owned CI maintenance #630 at that boundary.

## Intended contract and non-scope

Extend Shape.flange and Shape.hem to accept the existing Anchor/Edges
selectors using their existing meanings, alongside unchanged fixed XYZ
lists. Candidate examples (not yet implemented or qualified):

```python
sheet = sheet.flange(
    edges=Edges.from_anchor(Anchor.TOP + Anchor.FRONT)
        + Edges.from_anchor(Anchor.TOP + Anchor.BACK),
    height=long_flange_height_mm,
    angle=long_flange_angle_deg,
    position="inside",
)
sheet = sheet.flange(
    edges=Anchor.TOP + Anchor.RIGHT,
    height=end_flange_height_mm,
    angle=end_flange_angle_deg,
    position="inside",
)
model = sheet.hem(edges=Anchor.TOP + Anchor.LEFT, length=hem_length_mm)
```

The existing Anchor enum and __add__ implementation confirm this syntax. Each cardinal pair
must identify exactly one intended edge on the observed receiver, not an
arbitrary edge on the first matching face. Each constituent of a union
must resolve independently at the same pre-operation stage; preserve the
existing ordered unique-selection semantics. Retain the native sheet body,
rule, parameter dependencies, explicit component ownership and native
saved history. Existing XYZ inputs, defaults, serialization and commands
must remain compatible.

Named selection is not a synonym for raw native face names. Current
Edges.from_profile selects BOTH extrusion cap boundaries; between two
profile names normally selects their common vertex edge. Neither may be
silently redefined to select the upper edge of a sheet. The sheet may have
two skin edges representing the same logical free edge. Qualify how they
map to that free edge before deciding supported named forms or
deduplication; retain the existing selection meaning and fail on ambiguous
or unsupported cases. No sheet-only selector family, hidden nearest-edge
fallback, synthetic parameters or hardcoded model coordinate conversion.
Do not claim generic named selectors are supported merely because a
cardinal bracket works. If additional public syntax or semantics are
necessary, document the gap for maintainer review before implementing it.

Fold lines are not edge selections. Path flange is outside the first
persistent-selector claim (no observed saved edge-name capture in 0.57.0).
No change to production SCPF, general solid selection semantics, native
runtime pin, shared CI, manufacturing or unrelated modeling operations.

## Reviewed boundaries and production comparison

Pinned production SCPF 538faa7e999b5b40c111d1a7c105bbceb15c7ce5,
cadlib/src/scpf/frontend/sheet_metal.py and
cadlib/src/scpf/backends/solidcraft/sheet_metal.py: fixed finite XYZ picks
are the established production input, lowered to point commands.
Preserve that contract. Semantic sheet selection is an intentional CBPF
extension, not restoration of missing production parity.

- frontend/primitives3d/shape.py: flange/hem currently reject anything
  other than list/tuple and convert it to tuple before constructing IR.
  Reuse existing Anchor-to-Edges normalization; validate at both frontend
  and neutral IR boundaries, without importing backend code.
- ir/sheet_metal.py: SheetEdgeFlangeIR and SheetHemIR currently validate
  every point with _fixed_point and serialize arrays. Keep that legacy
  wire form; retain structured Edges intent for semantic inputs.
- backend/solidcraft/translators/sheet_metal.py and commands/sheet_metal.py:
  currently copy fixed points through to native commands. Semantic intent
  must survive planning until a live receiver is available; native command
  serialization must reject unresolved intent, not emit a fake XYZ.
- executors/solid.py already resolves the actual body and calls
  TopologyExecutor.bind_edges for EdgeModifierCommand before execution.
  Reuse the same body ownership and observation boundary for sheet
  operations; do not make a parallel sheet topology manager.
- backend/solidcraft/edges.py: select_edges requires one exact plane per
  cardinal direction across the whole receiver and one shared edge per
  pair. Formed panels can violate global uniqueness. Inspect actual
  stage topology first; a candidate adjacency-scoped rule would match
  exact normals on each edge's incident faces and require one distinct
  result. Whether this is sufficient and consistent with the existing
  public semantics must be demonstrated, not assumed. Preserve strict
  solid behavior. Reuse adjacent_faces and existing validation.
- frontend/provenance.py and backend/solidcraft/named_edges.py:
  authored contour extraction currently follows bounded extrude history;
  backend NamedPick uses extrusion extents and actual observed cap
  adjacency. Merely allowing SheetBaseIR cannot prove surviving lineage
  through sheet forming. Review real sketch curve IDs and native
  side/skin names first. Do not invent names from positions.

## Native source evidence (not execution evidence)

Reviewed SolidCraft v0.57.0:
- crates/engine/src/schema/inspect.rs: model.edges returns explicit
  body, transient index, optional face-pair name, actual mid, length,
  start/end. It does NOT return a free-sheet-edge eligibility flag.
  Use the native mid, never an endpoint average or assumed XYZ.
- crates/engine/src/cmd/sheet.rs: sheet.flange and sheet.hem consume
  explicit body and points; sheet_body_in_active_component rejects
  inactive sibling/parent bodies. Native point inputs do not imply
  CBPF should expose points only.
- crates/engine/src/cmd/features.rs: SheetFlange and SheetHem capture
  sheet_edge_names_for with explicit body and active component.
- crates/doc/src/sheet.rs: sheet_edge_names_in calls free_edge_at and
  returns an empty string when no matching free edge/name exists.
  The native operation may accept some unnamed points, so a successful
  command alone does not establish semantic associativity.
- crates/doc/src/eval_more.rs: surface_edge_pick uses the saved nonempty
  name and named_free_edge (exact native midpoint preferred); missing
  saved name falls back to the point; unresolvable saved name requests
  reselection. Verify nonempty matching native identity in saved document
  evidence and changed geometry. Confirm the supported inspection/save
  route first; timeline schema availability for edge_names is not proven.
- SheetPath not in the same capture branch; no persistence assertion
  for path flange from this evidence.

## Ordered work and acceptance

1. Preserve the actual catalog bracket baseline. At each of the three
   continuation operations (two edges in the first, one in each later
   operation), capture model.edges/model.faces scoped to the same body
   before executing the existing fixed-point command. Capture native
   feature IDs and saved edge names and show the intended native mid
   maps to the original free edge. Inspect nominal and one changed blank.
   Use one bounded native witness, not a full draft qualification.
2. Establish precise cardinal and named selector contracts from that
   evidence. If global face uniqueness fails, record the exact face/edge
   records; avoid changing existing solid semantics. Determine whether
   free-edge eligibility is observable before command or must be verified
   through native result/saved feature evidence. Reject ambiguous,
   absent, malformed and foreign selections without a nearest fallback.
3. Add source regression before product fix using the actual bracket
   three-stage sequence. Cheap frontend/IR tests for supported forms,
   union and rejection cases. Independent backend scripted observations
   from the fixed-pick control, with literal expected native commands
   and body; verify no extra native mutation on resolution failures.
4. Implement the smallest approved shared boundary changes, run targeted
   format/lint/type/architecture, unit, source and stub checks before native
   execution. Update existing API, requirement, verification and examples;
   no separate sheet API or new framework. Record test IDs and results
   in this document as they are established.
5. Native adapter test uses neutral IR. Compare actual semantic bracket
   to fixed-pick control and independent retained reference expectations:
   one closed native sheet, volume 30855.259738561967 mm³, bounds
   (-2.005,0,-2.01)..(133.378113837,60,30), four bends
   (90 up, 90 up, 60 up, 180 down), flat pattern, named feature history.
   Values taken from existing catalog verification, not new self-derived
   expected geometry. Preserve existing tolerances and STEP bytes.
6. Verify saved nonempty edge names, edit width/depth/thickness and
   relevant forming dimensions after reopen without Python replay;
   confirm intended edges and geometry remain, including a large
   dimension edit that makes original XYZ picks unsuitable. Verify exact
   owner with overlapping independent sheet components and linked
   occurrence behavior. Keep failures independently diagnosable.
7. Full ready qualification, policy merge, permanent evidence and exact
   immutable S122 snapshot. Handoff actual catalog migration to its
   owner, independently qualify its unchanged STEP oracle. Do not
   claim native consumer adoption from library evidence.

## Implementation checklist (planned, none of these are new passing tests)

| Condition | Cheapest layer | Independent expected observation |
| --- | --- | --- |
| Old XYZ lists and tuples | frontend / IR / stub | Exact unchanged IR array and commands |
| Anchor pair and equivalent Edges pair | frontend / IR | Same neutral selection; no coordinates yet |
| Two-edge union | IR / stub | Resolve both against same pre-flange body; ordered unique picks |
| Single or three-axis anchor, unsupported selector, empty input | frontend / IR | Structured rejection; no product execution |
| Named profile and vertex semantics | unit / native probe | Preserve both skin edges or shared vertex meaning; no silent top-only remapping |
| Actual formed bracket after long flanges | source / stub | Right then left original blank boundaries; exact observed names and mid |
| Repeated planar normals | backend unit | Unique edge only under established rule; multiple matching candidates reject |
| Unknown name, foreign owner, duplicate/malformed adjacency, invalid mid | backend unit | No native mutation or fallback; exact diagnostic |
| Same local names in two overlapping definitions | stub / native | Explicit body and exact component; no sibling operation |
| Native free edge and saved name | native adapter | Intended original edge name captured; no unnamed point fallback |
| Reopen and saved edits | native adapter / consumer | Correct bend and flat geometry with existing native feature identities |
| Full fixed-pick bracket and unchanged STEP oracle | consumer | Existing expectations preserved |

Apply the existing implementation-checklist.md; source and stub tests
prove binding, not kernel geometry. Reuse existing fixture conventions.
S121 permanent primary and archive verified: source 378aacfe, snapshot
84e95338, identical tree 62b5e650. Begin S122 with the fixed and semantic
source regression; no product modification in this commit. Native topology
and named-selector contracts remain unqualified. The fixture retains the
actual catalog model blob 23072f33efa876038f56d6cb2ad0562550e3b611; only the semantic test
variant changes the three selector arguments and adds imports.

## S122 execution checkpoints

- 17:30:47 UTC: draft #635 created with source regression before product fix.
- 47879670712 failed at formatter, before integration and without CAD;
  applied the exact two formatter hunks in the regression. Local Ruff and
  mypy are not installed; attempted local Ruff install found no available
  distribution. This was avoidable formatting churn, not the intended red.

- 47879993089: static/architecture and 1556 unit passed; original fixed
  bracket source passed. Semantic actual bracket failed at the first flange
  with INVALID_SHEET_METAL (shape.py:798); 93 passed before fail-fast, one
  intended failure, no native execution. This is the preserved regression.
- First product slice: normalize existing Anchor pairs and Edges unions into
  neutral IR, retaining fixed XYZ wire form. Other selector kinds fail closed.
  Native translation explicitly rejects unresolved semantic intent until the
  live topology binder is qualified. This intermediate draft is not ready.

- 47880912347: lint passed, one Ruff formatting line wrap failed before
  type/source execution. Applied the exact emitted hunk; no CAD executed.

- 47881246839: full source-only draft qualification passed; 1563 unit,
  146 source integration, static/API/docs and selected tooling green.
  Both actual fixed/semantic bracket IR cases pass. Semantic native binding
  is explicitly not implemented in this source checkpoint.
- Added fixed-native bracket topology witness in the existing adapter suite,
  with independent original retained geometry and persisted native names.
  Draft requests existing sheet-metal collection; qualification remains
  exploratory, not acceptance. Observe actual formed faces before defining
  the cardinal binder; no product mutation on unresolved intent.

- 47881780412 failed on two formatter hunks in the native witness before
  backend execution. Applied exact hunks, and synchronized with accepted
  S121 review and maintenance on dev without changing their files.

### Observed topology and implementation decision

CI 47882099552 passed 110 selected native cases in 51.25 s; downloaded
step-evidence artifact 16086493651 and inspected the actual three receiver
snapshots, not just the green status. The blank has 12 edges / 6 faces,
after the long flanges 44 / 22, and after the end flange 72 / 34.
All edge names are present. The adjacency-only hypothesis is insufficient:

| Stage | Cardinal pair | Actual candidate indices / lengths (mm) |
| --- | --- | --- |
| Blank | TOP + FRONT | 4 / 120 |
| Blank | TOP + BACK | 6 / 120 |
| Two flanges | TOP + RIGHT | 6 / 52, 20 / 2, 32 / 2 |
| Third flange | TOP + LEFT | 4 / 52, 23 / 2, 36 / 2 |

The intended surviving base cap/rim pairs are F2:side:l2|F2:top and
F2:side:l4|F2:top. The other candidates are F3:end0/end1 and F3:far
rim/rim intersections, i.e. across the thickness. They are B-rep edges,
not the longitudinal sheet boundary on which to place another bend.
Choosing longest, highest, original feature, nearest or first would be
an unjustified heuristic. SolidCraft v0.57.0 source
crates/doc/src/lineage.rs (sheet_role) and sheet_surface_convert.rs
(RimEdge::role) explicitly distinguish panel cap top/bottom from rim
side/far/end/past roles. Use this documented native role evidence only
at the backend boundary, with exact cardinal normals, actual adjacency,
a straight skin/rim edge, a unique candidate per member, and observed
midpoint. Reject unknown matching lineage, duplicate/invalid observations
and ambiguous candidates; do not broaden ordinary solid selection.
Both query envelopes must identify the exact live receiver.
The native free_edge_at implementation uses panel outline/rip geometry;
model.edges does not publish that eligibility flag, so cap/rim selection
is a bounded candidate rule, not a proof of arbitrary sheet free-edge
eligibility. Native saved history must independently confirm the exact
nonempty selected identities; unsupported cases remain explicit gaps.

First add scripted executor regression using the projected, literal
observations above, including both false thickness-edge candidates.
Then lower semantic intent into the existing commands and resolve it
in TopologyExecutor; only bound points serialize. Preserve all fixed
wire commands. Keep source-only feedback for the first binding slice,
then run the actual bracket with semantic neutral IR and saved edits.
Named selector semantics and path flange remain unqualified; do not
silently collapse two skin boundaries or interpret author names as
native strings.

- 47884808466: draft failed before any test, because a risk_reason without
  model_collections is invalid. Restored the previously proven source-only
  build request from fd1bbe7c. Avoidable branch-request configuration error;
  no CI infrastructure change or native execution.

- 47887751341: two remaining Ruff formatting hunks in the scripted regression;
  applied exact output in 6afde4d. No native run. Rechecked the actual archived
  topology.json and confirmed all 128 edge observations have named adjacency
  with no duplicate names within a receiver. The implementation uses one
  current receiver query pair per operation and the shared adjacent_faces
  and straight-direction helpers. Fixed tuples bypass topology queries.
  No arbitrary length criterion, positional fallback or solid behavior change.
  The initial binding slice still needs source and native qualification.

- 47888172520: intended regression red after format/static passed; 144 unit
  cases passed before fail-fast, test_bind_observed_sheet_edge[0] failed
  precisely at the native translator's unsupported semantic binding guard.
  No native runtime started. Product slice 79fb7f5 removes that guard only
  after retaining intent until the existing topology executor.
- 47888488867: one product formatter hunk, corrected verbatim. Added the
  actual semantic bracket native test using the retained independent
  catalog dimensions, volume, flat bounding size and analytic bend allowance.
  Width 120→220 and depth 60→140 deliberately move old picks away from their
  original edges. Reopen, change, save history JSON and restore; independently
  check nonempty exact edge names and feature IDs. Thickness 2→2.5 is
  saved and reopened too. Initial test hypotheses for large-edit extension
  and developed bounding size remain unverified until native execution.
  No extra native suite requested until source gates pass.

- 47888877325: native test source formatting failed before unit or CAD.
  Applied all three exact emitted hunks; no product behavior changed.

- 47889109890: source qualification passed at 72cd8ff, including format,
  types, architecture, API contracts, 1573 unit and 146 integration cases.
  All ten scripted binding cases pass. The original XYZ translation and
  ordinary solid selector cases remain green. Start the selected native
  sheet collection using the existing request schema, not a workflow change.

### Named selection contract gap (design review, not implemented)

Existing Edges.from_profile(name, sides="both") selects the two solid
extrusion cap boundaries. In SolidCraft v0.57.0 eval_more.rs, SheetFlange
uses edge.far_face != flip to decide the bend direction; the two skins
of a free sheet rim therefore have opposite direction intent. Passing
both to flange is not equivalent to selecting one logical free edge:
native evaluation resolves both against the pre-operation sheet and
attempts each bend separately. Selecting only top without being asked
changes the existing public selector contract. Vertex, at_start/end,
and two adjacent profile names describe thickness-direction edges, not
free panel boundaries. The documented from_operation selector identifies
generated-face boundaries, not one authored sketch curve or one skin.

Candidate extension for maintainer review: keep sides="both" unchanged
for solids and add an explicit single cap/skin option, e.g.
Edges.from_profile("edge_name", sides="top") / sides="bottom".
Before implementation decide whether these denote cap normal or source
sketch orientation; the latter is stable for a formed panel. Capture
authored-to-native curve IDs from SketchExecutor.create, observed exact
side/cap lineage at the base, and rebind against surviving current
adjacency. Do not synthesize native face IDs from an author string,
choose by distance or add a new selector class. Require negative tests
for missing/foreign/consumed/split lineage and native direction/edit
proof. A material public contract decision is still required; no named
support or path-flange persistence claim in the present cardinal slice.

### Prepared ownership and observation hardening

Independent component witness: two overlapping 80×40 sheets with the
same authored body/rule names, opposite right/left flange selection,
independent flange heights and a linked occurrence. Use the existing
component ownership and flat-pattern methods; check explicit command
body, persisted native maker/feature identity, component inventory and
analytic developed length / volume. Edit only the first height after
reopen. No special component-scoped selector or global body search.

Also reject an inconsistent finite midpoint before mutation: the native
midpoint of a straight edge must be half the reported length from both
observed endpoints. This is validation of the native midpoint, not
calculation of a substitute pick. Archived bracket target midpoints all
satisfy this exactly. Add one cheap regression for an off-edge finite
midpoint. Source feedback before another native qualification.

- 47889526685: the selected native qualification at daf9563 passed,
  including test_adapter_bracket_semantic_edge_names. The actual four
  bracket selections bind, save exact native names, and remain valid on
  large width/depth edits and thickness save/reopen/restore. Independent
  nominal volume, envelope, developed size, bend directions and allowances
  passed. Native backend layer 69.5 s; source 1573 unit / 146 integration
  also passed. Ownership and the additional finite-midpoint negative case
  are the next independent qualification, not yet accepted.

- 47890194432: midpoint guard and ownership witness source qualification
  passed: 1574 unit, 146 integration, format, types and architecture.
  Artifact 16090473375 independently inspected: all seven saved semantic
  bracket JSON documents preserve feature IDs 3, 4, 5 and the four
  original exact F2 edge identities. Measured volumes: nominal 30855.260,
  width 220 53540.215, width 220/depth 140 93168.230, depth 140 alone
  54483.274, thickness 2.5 37995.511 mm³. Edited reopen and restoration
  agree. These measured edited volumes are evidence, not new independent
  acceptance tolerances. Request native owner qualification and refresh
  public/spec/backend documentation to describe the qualified cardinal
  slice; retain fixed examples and unsupported named/path scope.

- 47890636816: selected native ownership qualification passed, including
  the overlapping same-local-name definitions and linked occurrence.
  The cardinal bracket, finite midpoint guard and public/spec changes
  also passed. 1574 unit / 146 integration; backend 50.8 s.
- Add an end-to-end cheap source-to-StubConnector regression, using the
  actual catalog source and independently projected literal native
  topology from fixed-pick artifact 16086493651. Share the projected
  observations with the unit tests rather than keeping two handwritten
  topology witnesses. The native tests retain full independent
  geometric and saved-history evidence; this regression is not geometry.

- 47891506894: formatting-only rejection (three wrapping hunks in the two
  shared replay test files), corrected in 3ba39ba. 47891887541 then passed
  source qualification: 1574 unit and 148 integration cases, including
  fixed and semantic actual catalog source replay. Both variants verify
  exact command requests; only semantic requests perform the three
  receiver-specific pairs of topology reads. No native CAD needed for
  this regression. The last selected native run 47890636816 passed
  112 native cases (424 deselected), including bracket and owner evidence.
- Request complete active-step native regression for the cardinal slice,
  not final acceptance. The named-selection public contract remains an
  explicit maintainer decision; the PR must remain draft pending resolution.

## Approved single-skin extension — 2026-12-07

Maintainer explicitly accepted the proposed top/bottom selector extension.
Keep the default sides="both" and its existing solid contract. Top/bottom
refer to the upper/lower original extent along the source sketch normal,
not current global Z. For sheet flange/hem require exactly one explicit
skin per named profile member. Start with straight named closed-base
segments and surviving exact native face-pair lineage after forming.
Reject unsupported curved, removed, split or ambiguous lineage rather
than guessing. Do not select both skins of the same rim in one operation.
Reuse existing NamedPick, sketch curve bindings, observed base adjacency,
PlannedCommand named groups and TopologyExecutor; no new selector family.
For ordinary solid named profiles the explicit single extent is the
corresponding subset of the existing two-extent selection.

Ordered work: extend selector/IR and ownership normalization; plan demanded
base observations and reuse existing native sketch/edge evidence; resolve
current exact named skin/rim identities alongside cardinal members; add
cheap source/IR/binding tests (including foreign, missing, ambiguous and
opposite-skin requests); qualify native named bracket and opposite skin
direction, saved edits and owner isolation. Curved edges and generated
flange boundaries are outside this first named base-profile slice.
Full cardinal regression 47892350117 completed successfully before this
extension. Path-flange persistent selection remains outside this claim.

- Initial named implementation cf8652b reached cheap lint gate, which rejected
  one unsorted import; corrected before native CAD. Added mixed named/cardinal
  native bracket replay, explicit opposite skin direction witness, and cheap
  negative lineage/owner cases. Native direction bounds remain test hypotheses
  pending qualification.

- 47894396822: cheap formatting gate rejected seven wrapping hunks;
  applied the emitted changes in ddbd2d9. 47894635005 passed lint and
  format, then rejected the inferred fixed-length extent tuple in typing.
  Correct its variable-length annotation; do not bypass the gate.
  Extend owner regression to independently authored named base segments
  on overlapping components, using the same analytic volume and exact
  saved maker ownership checks. Preserve the existing both-cap solid
  contract with a cheap single-extent plan test.

- 47895159060: source qualification at cd7eef1 passed lint, format, typing,
  architecture, active API, 1582 unit and 148 integration tests. Request
  the focused native sheet-metal collection with the new named bracket,
  both source skins and overlapping owner cases. No acceptance claim yet.

### Cheap actual named source replay preparation

Extend the existing exact catalog source replay with the polygon's default
line1–line4 authored names; all four edges are explicitly top. The fixture
adds the full original base edge/face inventory from retained fixed-pick
artifact 16090473375 and an independent projection of its saved sketch
feature (ID 1, actual l1–l4 native curves and point IDs, XY frame) into the
existing sketch.inspect reply shape. The saved source, not the new
selector, owns the fixture geometry. Verify sketch identity as well as
body identity during named source observation. The additional replay
must pass without a CAD process and is not a substitute for the native
named and direction tests.

- 47895517910: native selected qualification at e479d9d passed 116 cases
  (424 deselected), including both cardinal and mixed named brackets with
  saved edits, both overlapping owner/linked-occurrence cases, and both
  explicit skin direction tests. Native runtime layer 73.9 s. Exact
  named top and bottom picks form opposite directions and persist the
  intended native face-pair names. Source 1582 unit / 148 integration.
  Evidence artifact 16091889639. Sync the issue branch to the independently
  merged DEV CI consolidation 549076de (no overlapping changed paths),
  then qualify the prepared cheap named replay and exact sketch-ID guard.

- 47896445255: synchronized source-only qualification passed at 285cb9e1:
  1582 unit and 149 integration cases, including exact fixed, cardinal and
  named catalog source replay and the source sketch identity guard. Request
  full active S122 qualification on the synchronized branch; retain draft
  until the complete current-head evidence passes.
