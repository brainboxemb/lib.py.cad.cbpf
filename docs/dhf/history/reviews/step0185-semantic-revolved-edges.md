# S185 — Semantic revolved edges and shared operation ownership

Completed 19 December 2026 UTC. Change 0454, [PR #1128](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1128), #968/#972 and R6 of #947.

## Functional result

A designer can now select a surviving circular edge by the named profile
vertex that generated it in a full-turn Revolve. Previously the same
designer often had to pick the evaluated edge by its XYZ coordinates,
which changed with the stem, bore or shoulder dimensions. The existing
extruded-contour selectors now express the equivalent intent for the
supported revolved contours.

```python
from cbpf import Axis, Edges, Polygon2D, Sketch

with Sketch() as section:
    Polygon2D([("a", (0, 2)), ("b", (10, 2)),
               ("c", (10, 5)), ("d", (0, 5))])
body = section.revolve(axis=Axis.X)
model = body.chamfer(1, edges=Edges.from_vertices("d"))
```

This example selects the outer circular rim at authored vertex d, not
the bore rim or a hard-coded evaluated coordinate. The same intent can
be expressed with the existing `Edges.between`, `at_start` and
`at_end` selectors. The underlying vertex-to-ring correspondence is
checked against the actual surviving SolidCraft geometry. The authoring
guide contains an executable version of this example.

No public signature changes. Existing coordinate-based selectors remain
valid; direct neutral IR callers must migrate removed history selectors
and backend import paths. A full-turn revolve has no extrusion caps.
Axis vertices, interrupted rings, partial turns, and general generated
topology mapping are not established by this change.

## Architecture and actual source changes

The maintainer identified a repeated design fault: adding semantic
selection for each producer separately would recreate the same operation
history in the frontend and adapter. The accepted correction replaces
that approach with one authored producer and ordered receiver operation
view, preserving exact operand and result identity.

| Responsibility | Before | Accepted S185 |
| --- | --- | --- |
| Shape producer | Concrete union and repeated producer searches | OperationIR, ShapeIR.producer and ShapeOperationCollection |
| Applied feature selection | Filtered Pattern history and separate singular/name modes | Shared operation_refs and exact named-operation identity |
| Primitive placement | Concrete Attachment/Alignment lists and repeated Move walks | PrimitivePlacementIR and common authored datum/lineage traversal |
| Sketch/occurrence | Separate relationship binding and placement decisions | One observed sketch relationship binding, common owner actions and pose fold |
| Material planning | Repeated Scale/Split, command role and lifetime decisions | Shared restriction policy, exact result keys, command-owned demand and role |
| SolidCraft command lowering | Five duplicated primitive serializers and separate section plans | PrimitiveCommand, BodyCommand binding and existing registered section-feature plan |
| Physical topology | Repeated source searches | Shared authored path, physical boundary mapping and independent observed topology |

The architecture retains the difference between an authored material
result, a selected partition role and a physically observed CAD body.
A common operation does not guarantee that a physical edge survives.
The existing BodyExecution ledger still owns exact material identities.
The common operation collection is a view of immutable original
operations, not a second mutable history. The full class and object
relationships are in [software architecture](../../architecture/software-architecture.md).
[Change 0454](../../changes/0454-semantic-revolved-edges.md) and its
[ownership inventory](../../../notes/planning/s185-source-ownership-inventory.md)
record concrete reuse, tests, deletions and retained restrictions.

| Product area | Changed paths | Added lines | Removed lines | Net |
| --- | ---: | ---: | ---: | ---: |
| Frontend | 10 | 140 | 171 | -31 |
| Neutral IR | 32 | 1,988 | 1,354 | +634 |
| Backend | 40 | 1,097 | 835 | +262 |
| Package exports | 1 | 2 | 2 | 0 |
| Total | 83 | 3,227 | 2,362 | +865 |

The comparison base is DEV 24f83b73, which includes the separate
historical review repair. Five forwarding modules are deleted and
`ir/shape.py` is 206 lines smaller. The whole library grows by 865 lines;
the common contracts and the functional edge mapping are not a pure
deletion. The earlier c82c0464 checkpoint had net +903 lines. The final
38-line reduction relative to that checkpoint is not a measure of
architecture quality. The actual owners and removed paths are the
acceptance criteria.

The old cut_history, pattern_history, source_step, singular
operation_ref, legacy Pattern roles, primitive alias and scale-history
helper are absent from active production/test paths. The old backend
execution, references, MCP session and two stub forwarding modules
are removed. Static regressions check the retired paths and adapter
dependency boundaries. MitCAD keeps its existing experimental scope;
no feature-specific implementation or runtime change was added.

## Independent geometry, composition and consumer evidence

Seven additional CAD cases exercise the full-turn selectors and a
cross-family extrusion-after-pattern regression. The stepped annulus
distinguishes the inner/outer rings and shoulder independently of the
selector implementation. Representative saved dimension edits retain
the original authored identity and check volume, edge selection and
the actual physical result. Rigid placement and cut/repeat composition
exercise the same authored result path. The unit and source tests
separately check exact operation/operand identity, neutral ownership,
primitive command reuse, selected role handling, planner history and
invalid references. The full primary and Extended gates are retained.

The separate [Star Knob catalog diagnostic](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50471002480)
used the exact S185 product revision bd9a9136 and changed only names
of three existing profile segments and two lower edge selections.
Existing verification and tolerances stayed unchanged.

| Variant | Expected volume (mm³) | Observed (mm³) | Limit (mm³) | Saved edits |
| --- | ---: | ---: | ---: | --- |
| Standard | 41762.777833 | 41762.777833 | 0.05 | 12 passed |
| Luxury | 41629.367913 | 41629.299111 | 0.10 | Not established |

Both variants passed nominal geometry and drawing export. The upper
Luxury grip fillet saved-edit failure also occurred in the coordinate
picked control. It is not repaired by the lower-ring selectors and
is not accepted as working replay. The catalog diagnostic was closed
without merge, so no permanent catalog source, dependency pin or
publication changed. A separate source inspection read 261 catalog
model, verification and build Python files with no matching retired
imports/identifiers; it is not a full catalog build.

## Release evidence

| Gate | Exact evidence |
| --- | --- |
| Full Draft | [50469791008](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50469791008), bd9a9136 |
| Ready | [50471787020](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50471787020), a5776b0b |
| Controlled DEV merge | [PR #1128](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1128), 65c25d96600187ce6a81e39b4b70af350705b545 |
| Permanent | [50474387794](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50474387794), all five primary gates passed |
| Archived evidence | [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44a29ad92c5352e79acc6690537faa4ab28d32f5/step0185/manifest.json), exact accepted DEV source |
| Immutable snapshot | [snapshot/step0185](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0185), 3177c3db440c8f46563b26f11a132bf37f90311f |
| Source tree | DEV, Ready head and snapshot all have tree eb8a422744f71c728d097c41f7087c31c6f3d9b7 |
| Extended | [50475106507](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50475106507), 4 selected CAD cases passed; 129.1 s overall |

| Primary test layer | S184 | S185 | Delta |
| --- | ---: | ---: | ---: |
| Unit | 2,587 | 2,708 | +121 |
| Source integration | 508 | 516 | +8 |
| Tooling | 539 | 539 | 0 |
| Architecture | 7 | 10 | +3 |
| SolidCraft | 964 | 971 | +7 |
| Total | 4,605 | 4,744 | +139 |

The unit JUnit identity comparison has 1,712 common, 996 new and 875
old-only IDs, including directory moves and parameterized consolidation.
Source integration has eight new IDs, architecture three, tooling
unchanged. Identity changes do not count as lost/new semantic coverage
by themselves. The existing independent API and composition evidence
passed. MAIN and SolidCraft 0.61.0 remain unchanged.

## Execution efficiency and improvement

### Exact historical performance comparison

This comparison uses the immutable published permanent [S184 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44a29ad92c5352e79acc6690537faa4ab28d32f5/step0184/manifest.json)
and [S185 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44a29ad92c5352e79acc6690537faa4ab28d32f5/step0185/manifest.json).
It uses the same convention as the [review index](README.md), not
a later current/ result or the shorter Ready run.

| Measurement | S184 | S185 | Delta |
| --- | ---: | ---: | ---: |
| Full qualification (s) | 368.9 | 360.8 | -8.1 |
| CAD phase (s) | 292.4 | 280.6 | -11.8 |
| CAD cases | 964 | 971 | +7 |
| Workers | 4 | 4 | 0 |
| CLI launches | 1,061 | 1,061 | 0 |
| Tooling (s) | 36.4 | 39.3 | +2.9 |
| Unit (s) | 11.9 | 12.3 | +0.4 |
| Source integration (s) | 3.6 | 3.7 | +0.1 |
| Architecture (s) | 1.3 | 2.0 | +0.6 |

The rounded workflow qualification summaries are 368.9 s (S184
manifest) and 361.9 s (S185 workflow); the S185 manifest is 360.79 s.
Check durations can overlap. The S185 Ready run was 302.2 s, and the
measured Draft checkpoints ranged considerably. The 180 s objective
is not achieved.

**Exact CAD case identities.** The [S184 backend JUnit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44a29ad92c5352e79acc6690537faa4ab28d32f5/step0184/tests/backend.xml)
and [S185 backend JUnit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44a29ad92c5352e79acc6690537faa4ab28d32f5/step0185/tests/backend.xml)
contain 964 and 971 unique cases. 962 common cases total 1,055.176 →
1,055.878 summed case-seconds. Nine new identities cost 22.724 s; two
old-only identities cost 0.320 s. The two former Cone/Torus standalone
cut cases moved to the existing contained primitive Boolean matrix
(0.441 s). The seven new `test_public_revolved_edges` cases cost
22.283 s. Median matched-case ratio is 1.032 across 954 common cases
lasting at least 0.1 s in both reports. Thus common test duration is
essentially unchanged in the sum despite the shorter parallel phase;
neither the 8.1 s overall difference nor the matched-case median
establishes causal speedup.

The bounded test work removed 180 occurrence, 30 extent/grid, 152
primitive-scale and 92 corner/repeated-pivot redundant persistence
rounds (454 total). Every live geometry/identity edit and representative
independent saved-state checkpoint remains. The source test layout
and helper duplication were corrected. CLI process count did not fall
in the permanent comparison, and the separate runner observations
cannot establish how much time those changes saved. A remaining
legacy review inventory of 311 functions is not a count of redundant
cases and is not permission to remove their coverage.

### Phase timeline

UTC timestamps are observed repository/CI events, not active labor
measurements. Functional scope was selected 16 December; the exact
approval timestamp of the later wider R6 decision is not reconstructed.

| UTC timestamp | Observed phase |
| --- | --- |
| Dec 17 07:54:48 | Initial S185 product candidate commit e090c5cd |
| Dec 17 07:54:53 | Draft PR #1128 opened |
| Dec 17 08:11:11 | R6 recurring source-identity defect recorded in PR |
| Dec 17 09:01:33 | Focused 50015666515 completed green |
| Dec 17 10:12:10 | Matched-control focused run 50028172239 completed |
| Dec 17 17:25:15 | Focused evidence checked and Luxury limitation recorded |
| Dec 17 18:43:21 | Full Draft 50127189141 completed |
| Dec 18 15:46:34 | Baseline full Draft c82c0464 complete; bounded test review follows |
| Dec 19 06:48:52 | Draft de5c962a completed; measured weights and scale replay work |
| Dec 19 08:36:50 | Draft 9548584f passed, bounded test-efficiency correction verified |
| Dec 19 09:23:34 | Final product Draft bd9a9136 complete |
| Dec 19 09:36:18 | Ready attempt 50471568795 started; guide count mismatch |
| Dec 19 09:44:03 | Exact Ready qualification passed |
| Dec 19 10:06:45 | Owner merge command submitted |
| Dec 19 10:07:08 | DEV squash merge confirmed |
| Dec 19 10:13:52 | Permanent qualification passed |
| Dec 19 10:15:34 | Snapshot tag published; exact matching tree subsequently verified |
| Dec 19 10:17:51 | Independent Extended completed |

Elapsed Draft PR opening to snapshot publication: 50 hours 20 minutes
41 seconds, including two nights and work interruptions. S184's
approval-to-archive reference was about 16 hours 11 minutes; the
milestones differ substantially in scope (S184 +58 product lines
in three paths, S185 +865 in 83). The starting boundaries also differ.
No comparable active-work time was measured. Delivery elapsed time
did not improve against S184; S185's archived CI was modestly shorter
despite additional cases, which is not sufficient to conclude that
execution efficiency improved.

### Failed/repeated qualification and interruption register

The PR branch's 210 workflow records include 106 Step qualification
runs: 49 success, 37 failure, 20 cancelled. The successful count
includes focused and documentation classifications, not 49 fresh
full product runs. All 37 failure logs were inspected. The following
groups count runs once; dependent API-evidence failures are not
counted as additional causes.

| Observed primary failure group | Runs | Correction |
| --- | ---: | --- |
| Formatting (including two mixed failures) | 14 | Apply exact Ruff output; use actual formatter before push when available |
| Lint | 4 | Remove stale imports, fix declarations before submission |
| Architecture-only | 6 | Correct dependency declarations, retired references and definition order |
| Mixed architecture/type/consumer migration | 2 | Migrate all affected callers, run exact gates |
| Unit fixture only | 1 | Use supported symbolic Move rather than invalid direct literal Move |
| Types only | 2 | Reconcile actual typed contracts before expensive qualification |
| Test contract/tooling | 2 | Correct traceability and fixture registration |
| Backend test helper | 1 | Migrate evidence writer callers, preserving body assertions |
| CAD/identity/replay research | 3 | Resolve changed observed identity; matched Luxury control establishes separate existing limitation |
| Stale DEV base | 1 | Synchronize disjoint historical Markdown repair |
| Guide/source expectation | 1 | Register the 14th executable guide example |
| Total | 37 | No gate removed |

The 14 formatting and four lint refusals are clearly avoidable
preflight rework, not physical CAD limitations. Some other failures
are useful architecture or feasibility discoveries; they cannot all
be called avoidable. The 20 cancellations include superseded commits.
Their exact causes were not individually established; count them
separately rather than assume 20 unnecessary stops. The older source
and test migration failures also show that change sets were submitted
before their full consumer impact was reconciled. The 213 PR commits
are not a measure of productive work.

| Observed interruption or delay | Classification | Remaining work / corrective action |
| --- | --- | --- |
| Dec 17 focused green 10:12:10 → recorded follow-through 17:25:15 (7 h 13 min) | Observed follow-through gap; active time unknown | Check matched evidence and continue the existing R6 impact review |
| Dec 18 08:17:06 → next recorded qualification start 10:24:29 (2 h 7 min) | Unexplained interval | Complete retired-path/caller review while CI runs; do not infer idle duration |
| Dec 18 12:02:20 → next qualification start 15:09:18 (3 h 7 min) | Unexplained interval | Finish actual source cleanup instead of restarting a broad audit |
| Dec 19 06:48:52 → 08:21:31 (1 h 33 min) | Historical review correction interleaved; no isolated active-time measurement | Separate documentation PR #1130 accepted; synchronize once before resuming software |
| Repeated conversation returns before full requested work block | Two explicit early-return disclosures in the latest work blocks; other boundaries observed without reliable execution-limit timing | Remaining source review, evidence, and later merge work should continue in-session wherever possible; do not invent duration or label all boundaries technical waits |
| Final Ready green 09:44:03 → merge request 10:06:45 (22 min 42 s) | Avoidable delayed follow-through; no technical blocker established | Submit owner merge command at exact green gate |
| Permanent and archive dependency 10:07:29–10:15:34 | Required CI and publication dependency | Independently reconcile next feature design and run profile/path feasibility, never modify accepted source |

This register records two explicitly disclosed premature work-block
returns and one clearly avoidable Ready-to-merge delay, plus four
observed intervals whose active/idle split is unknown. The number of
other conversation boundaries is not reliably reconstructible from
repository timestamps. It does not invent a total labor duration or
claim that the overnight intervals were unattended work.

### Useful work during CI and next improvements

The R6 shared ownership corrections were developed in coherent batches
during independent qualification runs. The separate historical repair
#1130 corrected 78 Markdown files without changing accepted evidence.
The exact catalog diagnostic established downstream lower-selector
migration. During S185 permanent qualification, current-base research
[#1131](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1131) checked 19/19 direct
Sweep/Pipe/Coil cases, including three ordered tangent guide cases and
the remaining circular Coil pitch/turn pair. The source design #1119
was reconciled with merged S185. No S186 production implementation
was started, and the initial research formatter refusal belongs to
that independent preparation, not the 37 S185 failures.

The next delivery must use an exact formatting and dependency preflight
before pushing where the environment permits, group coherent source and
test migrations to avoid cancellation churn, and proceed immediately
from verified green acceptance to the next authorized action. Test
performance remains a separate measured improvement task; the
approximately 180 s objective cannot be closed from the current
comparison. Preserve the existing full geometry and persistence gates.
Do not start a new architecture audit merely because the next feature
requires a physical mapping.

## Remaining scope

R6 is closed against the bounded source and executable exit evidence in
Change 0454, not all conceivable CAD compositions. Partial/interrupted
rings, Loft multi-section correspondence, unqualified generated
topology and arbitrary transformed/copy bindings remain capability
questions. The Luxury upper-grip saved replay is not established.
Permanent catalog migration and public site rendering are independent
of library acceptance. S186 Sweep/Pipe/Coil design is prepared; exact
public contract and physical composition remain subject to the existing
change-first review. No MAIN promotion, runtime upgrade or parked
public sketch relations are included.
