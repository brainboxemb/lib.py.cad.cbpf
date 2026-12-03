# Forge DEV log

Historical design context only; live state belongs in GitHub and docs/plan.md.

## 2026-11-30 — Experiment rationale

The existing Forge architecture is difficult for the user to follow. This experiment builds independent snapshots from small concrete use cases rather than restructuring production code again. It distinguishes the top-level execution engine from a possible orchestrator and treats IR dumps as evidence, not a mandatory file transport. The user wants generated API and concept documentation, traceability to backend execution and future MCP/skills support. See issue #1 and PR #2 for the accepted baseline.

## 2026-11-30 — S1 and S2 library qualification

S1 naming correction: PR #14. S2 approved explicit configuration, typed
Box -> BoxIR -> BoxCommand, persistent SolidCraft session and independent
measure/save/screenshot operations. PR #15 merged to dev at
92c62171e75f8856e454de7bf4afee3cc5ec28a2. The final candidate qualification
(run 46393494788) passed all required gates; build/dev records the same
green merged revision. Measured one closed solid, volume 24000 mm³ and
bounds [-30,-20,0] to [30,20,10]. Native design, preview, session.json,
session.md and verification.json are published. The S2 library has not
been promoted to main. The maintainer chose selectable StubBackend as S3;
shared PR evidence is tracked separately in #16.


## 2026-11-30 — S2 shared PR evidence closeout

Issue #16 closed; infrastructure PR #18 merged to main and #20 to dev.
Run 46396854179 verified claimed publication and corrected observed API
evidence. The shared slot was released after merge. Simultaneous claims
and failed-candidate publication have contract tests but no independent
live exercise.

## 2026-11-30 — S3 candidate and focused development proof

PR #21 initial full qualification 46401628377 passed S1–S3, with separate
simulated stub and real SolidCraft evidence in build/pr. Issue #22 corrected
the missing draft-PR focus wiring. Run 46402685940 passed at 328110f:
only step0003, 23 static/tool tests, 73 unit, 5 integration and 1 docs test;
no CAD runtime or earlier snapshots. Review verified byte-identical
S2/S3 frontend, IR, Forge and SolidCraft adapter source. Only CLI and shared
backend contract documentation differ among copied source files; the stub
is the new adapter. Remove the branch-local override before integration,
and require full qualification of the final candidate.

Final full qualification 46403323917 passed at tested merge 4e9df61,
including the real SolidCraft regression and separate simulated evidence.
PR #21 squash-merged to dev at 2e2df1a; permanent dev run 46403907429 was
started. The shared PR slot was released. Manual workflow-dispatch input
verification remains open in #22. No stable source promotion.

## 2026-11-30 — S4/S5 and Pages closeout

S4 PR #25, public API contracts #31, and S5 PR #35 are merged to dev.
Approved architecture and future use-case plan: PR #34. S5 full regression
46421853648 and dev qualification 46424314774 passed at 4711ca5a.
Six native previews and measured geometry, six scripted connector fixtures,
and public API usage are published. Shared renderer PR #39 is merged to
main; candidate run 46438624344 and Pages render passed. Confirmed all six
images and grouped model results in generated dev S5 HTML. Earlier
snapshots remain unchanged. The S5 development boundary is complete;
stable source promotion is separate. Next: S6 (#37).

## 2026-11-30 — S6 candidate acceptance and Pages source fix

PR #43 passed full candidate qualification 46444428111 and was merged
to dev at cfca2845. Permanent dev qualification 46448170837 passed.
PR #45 published the per-step design-log rule and retained #44 in the
canonical plan. PR #47 passed qualification 46446777506 and Pages
preview 46446777655, merged to main at e036ec31. It reads the exact
tested candidate source without executing it. Shared PR slot released
on S6 merge; verify permanent S6 HTML after publication. No stable CAD
source promotion. S7 design review begins in #48.

S7 public Axis and Vector direction design approved 2026-11-30. Record
production compatibility differences in the per-step design log.

## 2026-11-30 — S7 and S8 candidate acceptance

S7 PR #50 merged to dev at f1b6f703; permanent qualification 46459121192
passed. Geometry API reference PR #54 merged at c6fc4f1e; permanent dev
qualification 46468677008 passed. S8 PR #55 passed full candidate run
46472694566 and merged at 97d9db66fd603cc7e5ebfc27fafbff14d6130274.
S8: 31 static/tool tests, 129 unit tests, 6 integration tests, 32 native
SolidCraft model tests and 1 documentation test passed. All S1–S8 gates
passed. Permanent dev qualification 46479576859 passed.
The S8 design log records approved anchors, inherited left-operand origin,
absolute at and ordered body moves, plus deliberate differences from
production Forge. No stable source promotion. S9 design review #56 opened;
explicit composite bounds anchors, rotation and result cardinality #44 remain
outside the accepted S8 proof.

Geometry Pages renderer PR #60 merged to main after candidate qualification
46489925090 and Pages preview 46489925126 passed. It preserves tested source
and model-result rendering. Source contract layout PR #59 and S9 PR #58
remain separate development qualification boundaries.

## 2026-11-30 — S9 acceptance and S10 scope

PR #59 Geometry source layout passed 46489900046 and merged to dev
65cd8fd0; permanent 46491700596 passed. PR #58 passed candidate
46491779618 and merged to dev 1b774c82; permanent 46495124522 passed.
Verified S9 Pages HTML and Reference API page in gh-pages 34f6b135;
attach_side/top/cut previews and verification JSON exist in build/dev
33cbf8ad. No stable CAD source promotion. S10 review #61 covers on and
align before topology-dependent references. Exact API approval pending.

## 2026-11-30 — S10 candidate acceptance and S11 direction

PR #63 initial run 46502347336 passed unit, integration and native tests
but failed static/docs due to YAML 1.1 on key value and Ruff formatting.
Corrected at 5a818fff; candidate runs 46504290719 and 46504295781 passed.
Merged to dev at 03dae5f5160bbb2a9825a98f1fdefa6424c143cf; permanent run
46505816904 pending at this observation. S11 selected as Sketch, using
authored references rather than speculative topology selection. Approved
API layout separates 2D primitives, 3D primitives and Sketch as peers.
History grouping, extrusion, patterns and constraints remain separate.
No stable CAD source promotion.

## 2026-12-01 — S11–S13 integration and S14 direction

S11 PR #66 merged to dev; permanent qualification 46519650317 passed.
S12 PR #72 merged at a835a5f4; candidate run 46603042365 passed.
S13 PR #75 merged at 95874cda8005506ab1b3436941af8d8beb453ef2 after
candidate run 46616315919 passed, with explicit known native empty
intersection limitation (#44). Native independent bodies and split cut
survived save/reopen; shared geometry/diagnostics and frontend primitive
families reorganized with maintainer approval. Permanent S13 publication
not yet confirmed. No stable CAD source promotion. Maintainer selected
S14 diagnostics/logging before component context and decorator; no
parallel geometry kernel. Detailed design #76 pending review.

## 2026-12-01 — S14 candidate acceptance

PR #78 merged to dev at 64dcab1e874f8fee395915cfe6a4f7b8852add85.
Candidate run 46621600553: 32 static/tool, 184 unit, 26 integration,
53 native and one docs test passed. Native empty intersection passes
as an error-diagnostic test, not successful geometry. #44 remains open.
Maintainer approved maintenance before S15; permanent publication and
full regression remain to be verified. No stable promotion.

## 2026-12-01 — S14 maintenance and regression acceptance

PR #78 and maintenance #80/#81 integrated. Permanent dev 2910ab29
qualified (46624601560); build request change 0036 PR #82 merged to main
and #83 to dev 790d3022. Owner comment /build dev all-steps dispatched
via run 46630055370; read-only regression 46630068173 passed at 2910ab29.
Actual job log 142581943437 lists S1–S14 all applicable gates passed;
S1 backend not applicable, publishing job skipped. Evidence artifact
15478653814 uploaded. #6 and #69 closed; #22 manual focused verification
and #44 cardinality remain open. No stable CAD source promotion.
S15 component context review #84 opened (change 0037, proposed).

## 2026-12-01 — Model logging hierarchy

Change 0038 (#86), PR #87 merged to main 1973f709, dev sync #89 merged at db8e7a5a after successful active-step qualification 46635388694. Pages preview and permanent rendering passed; model results no longer mistake nested logs for model owners. No frozen snapshot edits.

## 2026-12-01 — S15 component context acceptance

Change 0037 approved. PR #88 merged to dev 13d99398 after final
ready-for-review run 46635880233 passed: 40 static/tool, 196 unit,
26 integration, 55 native and 1 documentation test. Native tests
confirmed independent component/root bodies, identity occurrence,
local cut and extrusion in sibling components, save/reopen, and
observed geometry. The root document name follows the saved filename.
S1–S14 remain frozen. Permanent dev run 46636144138 started.
S16 design review: #90 / change 0039. No stable CAD promotion.

S15 permanent dev qualification 46636144138 passed; #84 closed.
S16 implementation PR #92 created after approval of change 0039.
First native run 46637867405 passed all 56 backend tests; static and
documentation gates exposed a Griffe module/function alias collision,
corrected in 0104d22f. Final qualification 46638156268 passed.
S17 design review #93 opened with change 0040; no S17 implementation.

S16 PR #92 merged to dev e0619ddf after final qualification:
41 static/tool, 204 unit, 26 integration, 56 native and 1 documentation
(328 total). Decorator and context use identical IR and native protocol;
no IR or backend implementation changes. Permanent qualification
46638412473 started. S17 design pending explicit approval.

S16 permanent dev qualification 46638412473 passed. Maintainer approved
S17 linked copy, explicitly retaining inherited source pose (no deep copy).
Rotation is part of S18 placement review; mirror is a separate provisional
S21 proof, with feasibility reviewed during S18. No mirror API approved yet.

## 2026-12-01 — S17 qualification and mirror scope

S17 candidate fbd00497 qualified in run 46641073672 (41 static/tool,
211 unit, 35 integration, 57 native, 1 docs; 345 total). PR #95 merged
at dev 0cd58b2a. Permanent dev qualification 46641956689. Connector
proofs are now part of the actual integration gate in S17; frozen earlier
snapshots are unchanged. S18 design review #96 proceeds separately.
Maintainer confirmed that component/occurrence mirror is not required.
S21 is shape-level native mirroring only. Left/right components can be
separately authored from original and reflected geometry. No synthetic
component reflection or extra step is planned.

## 2026-12-01 — Defer locking until joints

S17 permanent dev qualification 46641956689 passed; #93 closed.
S18 approved and implemented in PR #98. Run 46643819162 passed 219 unit,
40 integration, 58 native and 1 documentation tests, plus 41 tooling
and architecture tests; lint/format failed. Style correction 8871e1c0
committed; final qualification 46645182156 passed all gates (359 tests).
PR #98 merged to dev 08685dfe; permanent qualification pending.
Maintainer deferred locking. Native occurrence grounding is distinct from
SolidCraft 0.52.0 component.unlock (removes rigid group / rigid joints
of imported component contents). Revisit both only with joint/constraint
use cases. Maintainer requested consecutive numbering for unimplemented steps:
S19 nested components, S20 shape-level mirroring. Locking has no reserved
number and will be revisited with joints. Existing accepted snapshots
are not renumbered. Previous S19/S20/S21 plan references are superseded.

S18 permanent dev qualification 46645493211 passed; #96 closed.
Roadmap renumbering merged in PR #99 at 5432d11b. S19 nested component
review #100 opened, change 0042 proposed. No S19 implementation before
approval of the concrete nested scope and parent-local placement contract.

## 2026-12-01 — S19 qualification and S20 review

S19 qualification 46651546052 passed all 370 tests (41 static/tool,
226 unit, 43 integration, 59 native, 1 docs), with a formatter failure
on two files. Corrected at ce16f08a; final candidate 46653302925 passed
all gates. PR #102 merged to dev cb2ed74a. Permanent run 46653880157
passed. Pattern-based profile selection #103 is recorded on main
via PR #104 and is deferred to sketch patterns. S20 review #105 starts
with change 0043; concrete API pending approval. No stable promotion.


## 2026-12-01 — S20 and development mandate

S20 native mirror candidate PR #113 passed final qualification run
46662803895; squash merge dev 2c347a7e. Permanent dev qualification
46663310194 passed. Native plane, asymmetric hole, downstream cut, move,
nested component and save/reopen evidence accepted. Main promotion
remains separate. Documentation-only Shape/Shape2D overview and
transformation navigation PRs #111/#112 passed and merged. The
maintainer approved autonomous implementation and qualification of
approved steps, rolling design preparation, cheap checks first, and
evidence-based dev merges. AGENTS.md changes #118/#119 passed and merged.

## 2026-12-01 — S21 acceptance and S22 design approval

S21 PR #116 passed final candidate run 46676096356 and squash merged
into dev 3886798a; permanent run 46677411978 passed. Candidate evidence
includes native independent copy with one source realization, naming,
rename, asymmetric cut, mirror naming, source mutation and save/reopen.
Cross-group dependencies are explicitly rejected (#122); no source
rebuild fallback. Maintainer approved S22 authored-origin XYZ rotation;
change 0046 updated in #124. The pinned production Shape.transform API
exists in source but is not covered in the transformation guide or
cheatsheet at that revision. S22 retains explicit API contracts and
executable evidence. Stable source promotion remains separate.

## 2026-12-01 — S22 rotation qualification

PR #125 merged to dev at 36d1f64ddd9e287d32fcf2b7719889607a847467.
Final candidate qualification 46680158441 passed: 283 unit, 43 integration,
79 native backend tests and API documentation. Both axis/angle and keyword
XYZ syntax are supported on Shape. Maintainer approved alignment of Component
and Occurrence as separate S23 (#129); S22 remains frozen.

## 2026-12-01 — S23/S24 acceptance; S25 candidate

S23 PR #130 final run 46689178646 passed all gates: 43 static/tool,
305 unit, 43 integration, 79 native, documentation. Merged dev
68b55f9b. Corrected isolated package name, layer allowlist and formatting.
S24 PR #133 final run 46690908649 passed: 43 static/tool, 313 unit,
43 integration, 84 native, documentation. Merged dev 69cfbee7.
Native face query proves actual moved, cut and rotated bodies, ambiguity
and missing planar match. Old snapshots unchanged. PR #132 merged
approved S24/S25 public contracts to main. Maintainer confirmed existing
child-first attach/on/align, explicit Boolean, no Depth enum or height()
until parameters. S25 PR #134 rebased on accepted S24; qualification
pending. No stable source promotion.

## 2026-12-01 — S25 acceptance; Polygon2D priority

S25 PR #134 final qualification 46693430832 passed all gates after
formatter/import/docstring corrections. Prior run 46692899210 passed
315 unit, 43 integration, 91 native, 43 static/tool and 1 docs test.
Native evidence includes exact support, finite cut/join, through cut,
datum, upstream edit, save/reopen and moved component/neighbor safety.
Merged dev c0dfb345; permanent run 46694551201 started. Maintainer
requested Polygon2D before patterns/profile selection; change 0050
(#136) proposes the native closed polyline contract. No S26 source
implementation or stable source promotion.

## 2026-12-01 — Explicit inline polygon naming correction

S26 PR #139 merged 543932f5 (candidate 46701365668, dev 46701853171);
S27 PR #140 merged 3cc84db8 (candidate 46702374313, dev 46702825981).
Both passed. S28 PR #141 initial qualification 46703779474 passed.
Maintainer rejected the parallel names= list, approved mixed inline
named and unnamed rows, and explicitly requested correcting S26–S28
in place. Requalification required; historical commits retained.

## 2026-12-01 — S26–S28 corrected and accepted

PR #142 approved inline-only Polygon2D naming documentation on main
(d923d9de). PR #141 corrected S26, S27 and S28 together: mixed inline
named/unnamed rows, no separate names=, updated examples, IR fixtures,
unit and connector tests. Existing Git history retained. Initial focused
qualification 46705029976 passed all functional gates, but formatting
failed for S27/S28. Corrected formatting, moved contour connector tests
into the actual integration gate, linked native evidence by execution ID,
and added explicit multi-snapshot active_steps qualification for republishing.
Final candidate e495cd1c, run 46709718456, passed every gate for all three
snapshots. Counts (static/tool, unit, integration, native, docs): S26
44/327/44/97/1; S27 44/333/44/100/1; S28 44/340/45/103/1.
Squash merged into dev 4eaf1012. Permanent dev qualification 46710489057
started. No stable source promotion. #143 tracks discovery of inherited
separate integration modules; #103 is the next modeling design review.

Permanent dev qualification 46710489057 passed for corrected S26–S28.

## 2026-12-01 — Staged parameter direction

Maintainer accepted support for flat scripts, function-based models and
ultimately OO models, requesting readable code with clear module boundaries.
PR #147 now records S29/S30 foundations, planned S31/S32 model forms,
source parser/preprocessor ownership and qualification criteria. Detailed
contracts remain subject to review; no source implementation or stable
promotion in this documentation revision.

## 2026-12-01 — Parameter foundation and CI maintenance on dev

- #148 / #146: reuse one prepared SolidCraft image per qualification job;
  verify each step's expected version and retain separate runtime evidence.
- #150 / #143: integration directory discovery restored, excluding the
  separate documentation gate; all ten affected snapshots passed focused
  regression (431 integration tests). No historical source changes.
- #149 / S29: accepted on dev at b92c30ac; candidate 46722134537 passed
  48 static, 352 unit, 50 integration, 106 native and one docs test.
  Permanent dev qualification/publication 46722627466 succeeded. Native
  named/dependent parameter edits and save/reopen verified on centered
  primitives. No stable main promotion in this documentation update.
- S30 draft #151 is based on accepted S29; native plate edit passes, while
  independent radius edits reveal contour drift. Retain the failing tests
  and investigate native sketch constraints. No S30 acceptance yet.

## 2026-12-01 — S30 acceptance and numeric snapshot naming

S30 PR #151 passed final qualification 46729393522 (48 static, 384 unit,
50 integration, 125 native, 1 docs; 608 total), merged dev 047f54d8.
Permanent dev qualification 46730930607 passed. Maintainer explicitly
selected `num()` instead of `pv()` for the next snapshot; no compatibility
alias in DEV, no retroactive changes to S29/S30 or production Forge.
Function-root design #153 still requires review of exact root selection.

## 2026-12-01 — Function-root and numeric API acceptance

Maintainer authorized S31/S32 implementation. Change 0053 (#153) and
0055 (#157) approved implementation boundary merged to main. S31 #155
final active-step run 46736969511 passed all gates (48 static/tool,
398 unit, 51 integration, 126 native, 1 docs; 624 tests). Earlier candidate
46736125005 passed functional tests but failed two formatting differences;
corrected exactly. Squash merged dev 50aa516f. Production and S1–S30
snapshots unchanged. Explicit local function selection, named signature
inputs and num() without alias now accepted. S32 #159 stacked candidate
must be rebased and qualified against accepted S31.

Native pattern feasibility #156, 46734914026, artifact 15533533957:
127 native tests passed. 9x7 grid expanded to 11x7; all 63 existing
curve IDs preserved at same grid indices, pitch 76→70 preserved IDs.
Native all cut grew 63→77 holes; explicit selection excluding two stayed
61. No dynamic all-except claim. Further reduction/reopen tests pending.

S31 permanent dev qualification 46737484322 passed.

## 2026-12-01 — OO parameter authoring acceptance

S32 #159 first candidate 46737175581 passed all functional gates,
including native independent/linked parameter edits; static gate failed
one formatting difference and mypy's restriction on direct class __init__
inspection. Replaced with inspect.getattr_static, fixed formatting and
added conflict, existing parent identity and native constructor tests.
Rebased on accepted S31. Final active-step qualification 46737992077
passed lint/format/types, 48 static/tool, 408 unit, 51 integration, 129
native and 1 documentation test (637 total). Squash merged dev ac8a906f.
Standalone local @component class-field and constructor models are editable;
explicit named independent child parameters and shared parent dependencies
verified after save/reopen, including linked copies. Automatic include=,
alias/wildcard publication and body-only/imported root class behavior remain
separate review items. No production changes or stable source promotion.
Draft pattern design 0056 in #161 awaits review.

Permanent S32 dev qualification/publication 46738512867 passed at ac8a906f.
Follow-up MFT native probe #156, 46738101243 (artifact 15536428610),
128 tests passed. Save/reopen retained all 77 curve IDs. Reducing 11x7
to 7x7 retained all 49 surviving IDs and native all cut reduced to 49
holes; explicit selected curve cut returned native recompute error when
c50 was deleted. Design #161 records this limitation. Derived count with
mixed length units is investigated on an isolated probe; no Forge API change.

## 2026-12-01 — S33 native sketch patterns and suppression

PR #162 merged dev 9dfb710c after final active-step qualification
46744823288: 48 static/tool, 423 unit, 51 integration, 133 native and
1 docs test (656 total). Rectangular and circular patterns, mirror,
typed derived counts with cm/mm, native all-profile extrusion and generated
single-circle rectangular suppression. Suppression evidence: 63 initial
positions, 61 holes, 75 after expansion to 77 positions, 47 after reduction
to 49 positions, re-enable to 49. Native construction flags survive
reopen and edits for surviving IDs; recreated IDs lose the flag and
seed suppression affects newly generated copies. Do not emulate unsupported
behavior. Circular suppression and chained suppressed grids deferred.
S34/S35 feasibility #164 run 46743892053 passed 136 backend tests.
S34 implementation candidate #165; no promotion to main.

## 2026-12-02 — Pattern API correction and basic modeling priority

Change 0059 #166 accepted on main. Retrospective S33/S34 correction #165
passed combined final qualification 46831413141 (664/676 tests) and squash
merged dev b2eeef92. Permanent qualification/publication pending. The
maintainer approved explicit named feature references in S35 via
with feature("hole") as hole, separating body results from history
operations; suppression/configuration remain separate future contracts.
The maintainer requested basic model breadth before deeper parametrization:
S36 solid fillet, S37 solid chamfer; former S36/S37 move to S38/S39.
No existing accepted snapshots renumbered. No source promotion to main.

## 2026-12-02 — S35/S36 accepted, consumer and embedded roadmap

S35 #168 merged dev after native body patterns and bounded named linear
cut pattern passed qualification 46836743544 and 46837182640. S36 #172
current head b2df170b passed lint, format, mypy (119 source files), 48
static/tool, 450 unit, 51 integration, 169 native and 1 documentation
test (719 total) in run 46856580450. Ready-for-review qualification
46857735311 also succeeded; squash merged dev a7fc5eae. Public fillet
selector vocabulary: ALL, VERTICAL, HORIZONTAL, parallel(Axis/Vector),
12 cardinal pairs, face boundaries and explicit picks; actual native
edge/face evidence and binding remain within backend. Exact radius,
parameter edits and save/reopen verified. No stable source promotion.

Canonical plan #178 merged main; edge design #170 and Center Coupler
addition #181 merged main. Memory compiler change 0062 #183 merged main.
S37 chamfer #182 and S38 compiler #185 are dependent candidates, not
accepted. #169 direct native dimensional constant proof passed, but
native chamfer flip orientation evidence remains red (#184). Rail
investigation #179 separate; no edits to historical accepted snapshots.

## 2026-12-02 — S37 accepted; real embedded Forge proof

S37 #182 a286c865 passed 48 static, 456 unit, 51 integration, 178 native,
1 docs (734 total) in runs 46865697803 and 46866365520; merged dev
945b8dc2. Equal and asymmetric chamfer qualified, flip=True explicitly
rejected on 0.50.0 until #184 native orientation proof. S38/S39 bounded
candidate runs 46865702174 (759 tests) and 46865713972 (766 tests) green.
S38 rebased on accepted S37 at 7bdf82c6; exact final gate 46867087283
passed and squash merged dev 6c7874a3. S39 candidate rebased on accepted
S38 at 5917ddea (identical S39 snapshot tree 4ecf25c2). Final gate 46867629420 passed (766 tests), and S39 #189 squash
merged dev 307fe5af2e1a120f699746ac1f3609514015e233. Complete step0039
snapshot checked identical to the plugin-qualified a4b567d8 tree.
Plugin project owns final pin/retest. S40 remains gated on that result.

Plugin #6 run 46866581920 passed 33/33 real Linux host cases, 14
controller tests, six exact independent CPython IR comparisons, actual
box and parameter-box, native parameter edit, plate sketch/extrude,
component ownership, measure, denied command and rollback. Component
14,326,029 bytes; SHA256 0533b6fbd9906df120421611cf2b935f5d56beed0c82b871aca05e7d456c660c.
Pin S39 candidate a4b567d8. No local Forge patches; standalone logging
and pathlib unavailable by design in this embedded probe. Final
accepted source pin and merge order still required.

#190 and #191 merged main. Change 0064 reserves S40 for SolidCraft
0.53.0 / runtime v0.3.10; later unaccepted numbers shift by one. Official
WIT retains commands@0.2 with documentation-only delta. Production
Forge #1038 reports 334/335 verification stages passed; native slot
volume difference retained as known finding. No runtime change yet.

## 2026-12-02 — S40 SolidCraft 0.53 accepted

Maintainer authorized the separate upgrade after plugin S39 pin.
S40 #193 final run 46875530619: 48 static, 497 unit, 51 integration,
180 native and one docs test passed (777 total); lint, format, mypy
green. Merged dev d5eec1513d35057227e54950d51bc641b64a52c4.
Runtime v0.3.10, SolidCraft 0.53.0, digest
sha256:4176c24f7ee45c0074bad51574efe0a7beced4bf5eb18963414f9c303e1a2550.
Initial runtime-only native failures were caused by MCP resource
notifications between matching replies. Fixed standalone session only,
with strict ID/notification tests and retained actual wire evidence.
Opened actual S39 0.50 saved design and verified edit/save/reopen in
0.53. Old snapshots and modeling expectations unchanged.
Native #194 probe clarified flip as up/down face choice, not unconditional
swap: two top-side tests passed, both vertical swap assertions fail
by documented tie behavior. Keep explicit Forge rejection until contract
review. Plugin project owns final 0.53 pin, cross-platform host tests,
and outstanding RustPython source-location diagnostic parity.

## 2026-12-02 — S41–S43 accepted and consumer parity priority

S41 #200 accepted on dev 190a41dd after full active-step run 46901728765
(805 tests). S42 #203 accepted on dev d3e0525a after current-head run
46904815734 (821 tests). Native named edge selection, patterns and mirrors;
feature mirror and grouped feature patterns remain deferred. Historical
snapshots unchanged.

S43 #204 final ready-for-review run 46919333347 passed lint, format, mypy
(130 source files), 51 static/tool, 528 unit, 51 integration, 213 native,
1 docs (844 tests). Squash merged dev 70ebed8baeab222313a353a370acbbe6e4d709f2;
exact accepted tree identical to tested 720f3ddb. Native blind/through-all,
counterbore, countersink and threaded holes, absolute and attached-face
placement, upstream height edit, named feature patterns, independent rotated
receiver isolation and modeled left-hand thread. Heavy modeled thread has a
separate collection. The draft wording in S43 README predates final acceptance;
actual YAML contracts, native evidence and this log supersede that wording.
No historical snapshot edits or stable promotion.

#207 merged main 6259dd69: S45 placement parity correction (#205) before
Cone/Torus; finish S44 first. Consumer regression is valid public input rejected
by numeric backend lowering, not a SolidCraft kernel failure. S44 #206 is
unaccepted; native rounded-rectangle radius recompute and polygon construction
identities under investigation. Maintain strict geometry checks.

## 2026-12-02 — S44 accepted, S45 consumer proof

S44 #206 accepted on dev db42600d5ea56d3e9d064373f3515c0eba639553.
Exact accepted root tree 770ddbf74788c7e9f413de95e01998d0f2966052 is
identical to tested 9dcc2237. Run 46923364598 passed lint, format, mypy
(136 source files), 52 static/tooling, 537 unit, 51 integration, 224 native
and 1 docs (865 tests; 152.8 seconds). YAML-first new planar constructors,
Shape 2D / Named Geometry navigation and removal of duplicate contour
methods. Rounded rectangle native constraints preserve its outside size
when the radius changes; independent width/depth/radius edits and mixed
sketch tests passed. Regular polygon construction support and tangent
line are independently verified against native inspection. No historical
snapshot changes or stable source promotion.

S45 #209 preliminary run 46923793888 at a09bb28c passed all 1012 tests
(52 tooling, 675 unit, 51 integration, 233 native, 1 docs) and mypy;
lint/format findings were corrected. The original #205 catalog source
and saved-design edits of all three dimensions passed. Final candidate
must qualify and merge to dev before the maintainer resumes the CAD
catalog exp lane. No consumer repository modification is authorized here.

S45 final run 46926184257 passed all 1012 tests and lint, format, mypy
(136 files; 194.4 seconds). PR #209 squash merged dev
24400e45779f6b80c97305fc0114663a315a0bc2; #205 closed. Exact consumer
source and three saved-design edits proved; independent catalog exp
qualification remains separate. #210 tracks associative reference and
topology limitations. Maintainer approved S46–S48 on 2026-12-02.

## 2026-12-02 — S46 accepted

PR #212 accepted on dev 697bfd578ddf5025fde10724b57f8a020264b936.
Exact qualified head 0b6a094f063b2994e731215401a5f99306cde6b9,
root tree 90bebff91fbe717f3afae7c8d2ac9992c0ead707, S46 subtree
27aca1809295dbe78a683cfd95095120d230bd30. Run 46949231404 passed all
1177 tests (52 tooling, 815 unit, 51 integration, 258 native, 1 docs),
Ruff lint/format and mypy 144 files, 234.9 seconds. Native Cone/Torus,
exact oriented bounds, saved parameter edits, booleans, copies, components,
mirrors and patterns. Approved r/d alternatives for Circle2D, Cylinder,
Cone and Sphere preserve positional Sphere radius and typed parameter
arithmetic. Relative attachment and apex topology edits remain unqualified.
#198 closed; no stable promotion or consumer repository changes.
S47 reconciled on the exact accepted S46 subtree at bfc27088, pending
full qualification. S48 remains a separate candidate.

## 2026-12-02 — S47/S48 acceptance and S49 correction

S47 PR #213 merged to dev at 69eaa86a1e82764871248218199dc3b6e5f72883.
Candidate 46952459183 passed all active-step layers (1190 tests); permanent
dev run 46956138929 passed. Uppercase dimensioned constants retain units,
without editable native parameters. Native pitch/count edits passed.
S48 PR #214 reconciled against accepted S47 without altering the step0047
tree. Final ready-for-review run 46956965025 passed 52 static/tool,
834 unit, 51 integration, 272 native and 1 documentation test (1210 total).
Merged to dev at 1e304a6fca26073698487a32d53e0b0902dacf3f; permanent dev run
46957916409 pending at this observation. Three straight slot constructors
are qualified; the full five-constructor family and curved slots remain
future work. No stable CAD source promotion.

Maintainer approved correction #216 / change 0072 (S49), inserted before
curved slots (S50) and mounting rail (S51). The user wants one editable
size_mm and unnamed associative derived radii in the CSG cube, without
underscores. The source guide and plan PR #217 merged to main at b1d9fadb.
S49 candidate #218 and version-aware Pages renderer #219 are not yet
qualified at this observation. Curved-slot proposal 0073 awaits separate
API approval.

## 2026-12-02 — S49 acceptance and S50 curved-slot candidate

S49 PR #218 final full qualification 46961323913 passed: 53 static/tool,
838 unit, 51 integration, 274 native and one docs test (1217 total).
Merged to dev at 0fc733202d383400181aee9d96ec6c083ec29b40. Permanent dev
run 46962282081 started; do not claim publication until verified. CSG single
input size_mm, native 50-to-80 edit, unnamed pattern count and executable
model-authoring guide passed. Prior failures were migrated IR expectations
and clean-install package metadata; no geometry tolerances were weakened.
S48 permanent dev run 46957916409 passed. S50 approved change 0073 and
material-removal examples (#221/#223) merged to main. Candidate #222 adds
both curved constructors and all five cut examples plus family plate;
expanded symbolic, geometry and pattern qualification pending. No stable
CAD source promotion or historical edits.

## 2026-12-02 — S50 acceptance and S51 rail evidence

S50 #222 final candidate 46965380798: Ruff, mypy (146 files), 53 static/tool,
847 unit, 51 integration, 285 native and 1 documentation test passed (1237).
Merged to dev at b7524f72399ae7d02f68bcdf35bc7f2909fa038d. Permanent dev
publication must be checked separately. Both native arc constructors, width,
center-form radius and sweep edits, pattern/mirror, point selection, all five
through-cut examples and complete family passed. Fixed three-point lowering
uses equivalent native dimensioned center arc to preserve exact width-edit
geometry. No tolerance relaxation. General symbolic points and index-based
slot grid selection remain unsupported; see change 0073.
S51 #225 initial run 46965010910 passed all 286 native tests including the
flat rail at lengths 250, 350, 150 and 1000 with a single editable length_mm,
fixed Y=0, exact opening positions, radii, counts and absolute volume tolerance
0.0001 mm³. Inherited mypy correction and rail Ruff formatting applied;
reconciled to accepted S50 (identical snapshot tree). Final ready-review
qualification pending. No source promotion to main or historical edits.


## 2026-12-03 — S55/S56 accepted and next modeling priority

S55 #235 qualified exact head 51859a99e213a902aabc9bee47fefd939db067d1
in run 46988807526 (1272 tests, including 289 native) and merged to dev
8bd1691b8c994d742f0101cf21c621a14b27ef36. Native structured named face
frames preserve same-owner TOP/BOTTOM Box attachment and symbolic offset
through saved edits. General attach/align and composite topology remain #210.

S56 #238 qualified exact head 3a0e55c74e15e7c7f1d341fe316d98b8a3ebe25a
in run 47053498554: 53 static, 897 unit, 51 integration, 299 native and
one documentation test (1301 total); lint, format and typing passed.
Merged to dev a19f64cadac20eaa687d1d0094aa9c4fb2308638. Native Bracket
and Plate save/reopen/parameter edits, exact named segment adjacency,
and direct callback Plate geometry passed. Ambiguous omitted-direction
Hole entries fail at Forge execution using receiver-scoped native queries;
independent edits inside CAD do not rerun this guard. Embedded nullable
diagnostic correction is accepted in Forge DEV; actual WIT/remote host
acceptance remains external. Permanent dev publication is separate.

Maintainer priority update: S59 Text2D and S60 Shell before S61 open paths
and S62 sketch modifiers. Native Mitcad investigation #239 is exploratory;
no public adapter qualified. S58 composition design remains required.
No stable source promotion or historical source edits.


## 2026-12-03 — S57 accepted, direct pattern consumer priority

S57 #239 passed exact-head run 47059774930 (1313 tests, 301 native; lint, format, typing green) and merged to dev fabf3ea917c46d878b38af50aa67097599694bf9. Same authored Box/fillet/Hole, actual identities, saved parameter edits on SolidCraft and Mitcad. Embedded no-OS imports and existing SolidCraft feature-handle contract preserved. S58 #244 restores direct pattern source identity and normal body-variable authoring, approved #242, change 0082. Previous composition draft #243 deferred to S59; Text2D S60, Shell S61 remain prioritized before open paths. S58 not qualified yet.

## 2026-12-03 — S58 accepted; runtime batching priority

#244 exact-head full gate 47064511607 passed 1326 tests, 305 native. Squash merged dev bc1df500fa228d76d0a50fe6840fdbba9cfe78c8. Vent direct cut pattern and independent edits passed. Runner 320.7 s, native 207.41 s. Maintainer approved S59 infrastructure optimization using production runtime-role batching before S60 composition. See #201 and change 0083.

## 2026-12-03 — S59 runtime batching accepted

#245 full run 47069691876 passed 1337 tests, including the same 305 native cases. Runner 206.6s vs S58 320.7s (35.6% lower across different runner instances). 422 fresh native CLI launches inside two runtime containers. Independent architecture check overlap preserved all historical checks; fail-fast serial. Squash merged dev 9d9236814fdf7fb5737f4a063252feb16512946a. No changes to S58 or S59 modeling src/API/examples. Permanent publication pending; S60 composition next. #201 retains controlled benchmark and further optimization review.

## 2026-12-03 — S59 permanent evidence and S60 runtime priority

Permanent dev run 47070352376 green: 172.30s runner, 122.56s backend, 418 SolidCraft and 4 Mitcad CLI launches. Maintainer requests SolidCraft 0.54.1 next (#246/change 0084), pending runtime release v0.3.11. Separate kernel effect from prior infrastructure gains. Composition deferred to S61.

## 2026-12-03 — S60 SolidCraft 0.54.1 accepted

#248 full run 47076243089 green: 1338 tests, 306 native; exact released digest and 0.54.1 CLI observed. Runner 229.1s, native 163.01s; 424 native CLI launches in two batch containers. Actual S59 0.53 modeled-thread migration passed. Merged dev 26f8e3c144872c92e1144ca3ce02035609798ec3. Permanent qualification pending. No measured kernel speedup claim. S61 #243 reconciled onto accepted S60; no stable promotion.

## 2026-12-03 — S60 permanent and S61 composition acceptance

S60 permanent 47077415025 green. Same-runner pair 47077804706 green (124.94s/107.33s backend), reverse order in #250 pending. S61 #243 full 47077600011 green, 1349 tests and 25 declared composition cases, 206.2s runner. Merged dev a59f99f01434ff64b75fb6df09dbab1cb492231a. Maintainer clarified #249: resolve composite top in the backend; prepare bounded successor design, no frontend topology calculations. Existing public code unchanged.

S61 permanent 47079988287 green, published composition.json with 19 SolidCraft positive, six rejection and one Mitcad positive proof, 24 unverified Mitcad dispositions. Reverse-order paired benchmark 47080097842 green (S60 first 118.05s, S59 second 99.03s), so no reproducible total speedup. #252 raw native #249 investigation prepared; inherited invalid fixture collection dependency identified in focused run and tracked #201. No accepted source changed.

## 2026-12-03 — S69 material/appearance permanent acceptance

PR #286 full exact-head 47120163495 and permanent dev 47121017947 passed 1455 tests (347 native), 26 composition cases. Accepted 90d0155c54943132a8269d821fe5d01fc9566e2f. Published non-exploratory build/dev manifest with every gate passed. #281 closed. Material and appearance are separate immutable final-body metadata and actual native assignment, not geometry; native copy and linked definition proven. Consumer pin may be qualified independently. S70 #287 precedes Text2D and Shell; native probe #290 fully green 47119105527, exact MFT consumer model and ten saved edits. S70 #292 focused 47120440626 green 1467 tests, rebased onto S69, final qualification pending.

## 2026-12-03 — S70 face-relative holes permanently accepted

PR #292 exact-head 47121327093 and permanent 47122340318 passed 1467 tests (990 unit, 51 integration, 75 static, 350 native, 1 docs), 26 composition cases and lint/format/types. Accepted dev 2fe9ed89f56c48c2efeeef854a9750df6a4a4465. Published all-green non-exploratory manifest at exact source; #287 closed. Exact pinned MFT consumer geometry and all ten native saved edits passed. Consumer #357 may pin and independently qualify. #295 raw Text2D/Shell boundary probe 47121855951 passed five native cases (352 native total), including exact font/link after direct edit, missing-font rejection, glyph/counter rays, standalone IO as two bodies, and constant-distance ellipse shell with saved edits. Overall probe formatting-only failure corrected and metadata assertions strengthened. S71/S72 public contract review remains required.

## 2026-12-03 — S75/S76 and primary qualification

S74 published at 05b5c27c; S75 accepted c7ceb2d4. #330 tooling-only parallel Primary accepted dev 1abd914c after 47167324068, permanent 47168269962 and independent Extended 47168917190. S75 permanent primary manifest 157.34s, native 97.4s; exact inventory preserved. The old 283.3s native run included dual-runtime/consumer coverage, so these timings are not controlled benchmarks.

S76 #331 accepted dev 502054788631531357e030e2984013f6ca323f89 after exact-head full 47170648009: 94 static/tool, 1021 unit, 51 integration, 374 primary native and 1 docs (1541 tests), 26 composition cases. Native 98.4s with two workers. Permanent 47171587206 passed/published build/dev f29d7dba9 (195.17s total, 127.8s native), exact-source Extended 47172359365 passed. Independent Polygon2D/Path2D copy and local X/Y mirror retain symbolic expressions, arc/radius geometry and distinct ownership; associative Sketch.mirror remains unchanged. Exact HUB75 guide joins and saved edits passed on synthetic support, not full consumer geometry. Earlier snapshots byte-identical. No stable promotion.

S77 #334 transplanted approved Tube factory delta from obsolete preparation #308 onto accepted S76. Focused 47171668612 passed 382 primary native (8 new) and 1031 unit, 51 integration, 94 static, 26 composition cases. Full gate pending. #335 static-only trial of parallel historical API validation 47172388219 passed 94 checks, 28.1s architecture vs prior focused 61.9s across different runners. Full trial pending. #336 direct native Revolve/Loft feasibility only, not a public API candidate or mergeable step.

S77 #334 exact-head full 47173069072 passed 1559 tests, including 382 primary native, 26 composition; native 108.8s on two workers. Accepted dev b54cb6c0c267fe2c4a6695e985156bc78d1f9f34; permanent qualification pending. #336 native exploratory 47172628721 passed both shifted-axis revolve cut and circular loft join with saved edits, 384 primary native total. #335 full S76 trial 47172912865 passed, architecture 40.0s, native 96.9s; reconciled on S77, final gate pending. Maintainer requested #333 composition-first for coupler; change 0102 proposed before #180, no implementation of unapproved public contract.

S77 permanent 47180671131 passed and published exact b54cb6c0 manifest
(226.957s total, 158.4s native); exact Extended 47181520747 passed
(58.8s native). #335 exact S77 trial 47181118024 passed the same 1559 tests,
26 composition cases; architecture 56.9s vs permanent 98.7s, native 154.6s
vs 158.4s, but total speedup not established across differing runners.
Hold optimization unmerged pending controlled benchmark.

#333 design proposal 0102 in #332 adds reusable ordered hole intent before
full HUB75, no public API implementation approval. #337 raw feasibility
47182672511 passed sixteen native holes on synthetic orthogonal L support,
eight saved edits, exact straight/flat-tip taper reference hole and five
saved edits. #336 47182870676 passed actual retained mounting stepped cut
with linear pattern and locator stepped join with 180-degree circular
pattern, analytic volumes and independent saved edits. #338 47184158921
passed independently evaluated retained guide coordinates for all three
size/wall/guide sets, exact native arcs/mirrors and saved edits; no numeric
freezing or new squared-length units. Isolated draft probes are not
mergeable implementation candidates. Full consumer and public API
qualification remain open. No historical or production/catalog edits.

#336 exact seam follow-up d583ef44, focused 47184304720 green (80 native
selected, 312 deselected, 94 static/tool checks, 26 composition cases).
Retained rounded foot/tip sections independently compared with native
STEP using existing 0.05 mm / 0.05 mm³ thresholds; saved size/fit/height
edits passed. Optional Center reference counts derived from source
expressions: 13/21/29 active marks including cross; 8/16/24 blind holes
for 60/80/100. Native count edits with shared straight/taper profile
remain unqualified. See S78–S79 design. No accepted step change.

## S78 reusable hole composition candidate — consumer proof (2026-12-03)

Maintainer approved Change 0102 and requested consumer delivery instead of further pattern exploration. #341 implements the existing PlacedHole composition/transform contract on S77 without additional IR or backend commands. Catalog PR brainboxemb/2026-011-02.cad.solidcraft#379 run 47193070988 passed all three CornerBracket variants, 35 retained saved edits, 16 native holes per variant and independent production STEP comparison (0.010313716250066083 mm max deviation, unchanged 0.05 mm limit). The shared source has 24 fewer lines. Provisional Forge pin 3201dcd0dcdb1749a877dfbff2c847bc4f11c4f3; subsequent test-only repairs precede full qualification. S78 #341 exact-head full qualification 47194175247 passed (1565 tests, 384 primary native, 26 composition cases) and squash merged to dev at e402dc8c7adfc4d0448b8d6194b174804d0603b2. Permanent Primary 47195136187 passed and published; independent Extended 47195986578 passed all three extended cases. All 12 active catalog variants passed on provisional run 47194455361 and again on accepted-pin run 47195221403. Catalog #379 merged via /merge into exp at 5c4c87b9b8345ab550a1e19232645655c2059e0a; permanent catalog CI 47195945341 passed, and published build/exp/build-plan.json confirms the accepted source, S78 pin and 12 active variants. #333 closed completed. Revolve and Loft remain next separate proposals; no further speculative pattern work. Existing dynamic pattern qualification retained; Revolve and Loft remain next proposed contracts.

## S79/S80 native proof and Center authoring revision (2026-12-03)

S79 #342 run 47202135469 and S80 #343 run 47205128785 passed their native backends including retained mount/locator patterns, seam STEP comparison and saved edits. API documentation inventory, not native geometry, blocked those runs. Corrected geometry AxisLine identifier, duplicate mapping and missing AxisLineIR concept; do not claim acceptance until the current-head full gate passes. S81 #344 follows maintainer authoring feedback: eight ordinary unit-suffixed editable inputs instead of 46 explicit declarations; remaining source dimensions fixed in script and derived expressions unnamed. Exact Circle2D clearance, direct offset guide extrusion, Polygon2D revolve sections, RoundedRectangle2D seam, and explicit Path2D arcs preserve actual source geometry. The Small source has 0.8765625 mm overlapping theoretical corner setbacks; retain its explicit arcs rather than silently change to ordinary native polygon corner fillets. Numeric cross/guide coordinate comparisons at 60/80/100 mm match the independent source within 1.5e-14 mm. S81 native source load verified eight published inputs; the expanded guide arc expression was rejected at execution, so replace the generic midpoint calculation with shorter exact half-angle bisectors. Full model STEP/save-edit parity, consumer integration, optional reference details and permanent publication remain unclaimed.

## S79 acceptance and sequential delivery (2026-12-03)

Maintainer explicitly accepted S79 and S80 and directed completing and publishing them independently before CI repair. S79 #342 exact-head full run 47209822821 passed; squash merged to dev at 87160aa2df1303f2c8d9f19bafc922283cebb38a. Permanent run 47213496861 passed and build/dev/step0079/manifest.json confirms the accepted source and 201.19 s runner duration. Consumers may pin this snapshot and qualify independently; catalog migration is not a Forge release prerequisite. S80 #343 previous focused run 47209944070 passed; its retained S79 snapshot tree exactly equals the accepted S79 tree. Final full qualification on the accepted predecessor is run 47213792126. Do not merge before that exact-head gate passes. After S80 publication, fix CI latency and independent source-only documentation checks; no new modeling step until CI repair is qualified. Maintainer replaces the previous rolling stacked implementation approach with one active acceptance step at a time; extended, Pages and consumer checks remain asynchronous.

S80 #343 full exact-head run 47213792126 passed on accepted S79, squash merged to dev at 5199ca3d4beb5eea1f1e6a829c79bd1ea6dc1d92. Permanent Primary 47214830642 passed and published; manifest confirms accepted source, 214.11 s runner and 147.52 s native. Consumer can pin S79/S80 independently. CI #345 now owns the approved repair. Docs-only proof 47215387825 passed source generation in 1.3 s runner time with no native preparation. Complete CI qualification remains required. S81 #344 and catalog #380 remain untouched and unmerged.
