# Change 0334 — S131: Functional specifications and verification (#702)

Status: active design, 2026-12-09. Base DEV a7371284. Corrected S130
is accepted and its review is merged. Maintainer approval in #702
retires the historical repository requirements and requires plain
engineering English. No new public modeling behavior is authorized.

## Objective

Describe what the library does in functional specifications that a
model author can understand. Use existing API definitions, SolidCraft
implementation specifications, verification criteria and observed test
results. Do not add a requirements register, metadata format, test
runner or documentation framework.

## Work plan

A01 — Remove the obsolete repository requirements from current product
traceability. Archive their original text and retain historical context
in existing design history. Remove only REQ/refines links from current
functional specifications; retain all SPEC IDs, statements, API links,
BKS realization links, VER criteria and TEST mappings. Review the
documentation loader, developer context, impact analysis and Pages
readers. Historical input containing valid REQ links must still load;
current input must not need a repository requirements file. Keep all
qualification gates. Compare generated contracts before and after the
removal, ignoring only the deliberately removed fields. Use focused
source checks before any CAD tests. Do not change published history.

A02 — Review the existing Box pilot (#567) against current behavior.
Write a small coherent specification for shape creation, placement,
Boolean composition and reference resolution. Distinguish authored
shape from measured solid, independent objects from Boolean results,
bounds anchors from object-owned references and selected faces.
A split cut already has measured proof; a successful empty result
does not. No claim of support for arbitrary operations on split solids.
Use exact supported conditions and independent numerical examples.

A03 — Audit existing assertions and map only sufficient tests. I009
already moved composite reference tests; use their current location,
not a stale duplicate. Add only missing proof for the agreed pilot.
Keep test identity and coverage. Missing proof is not a failed test
and a passing test is not evidence for unasserted behavior.

A04 — Compare actual selection inputs. The previous active-root
inventory has 47 model groups, 144 memberships and 114 unique module
names; I007 removed obsolete path dependency entries. Focused
configuration selection also includes core and primary-smoke.
Existing primary/extended/retired policy and explicit smoke coverage
must remain intact. Evaluate a simpler selection through existing
verification metadata and identify tests without markers; no competing
CI change without approval.

A05 — Use the existing Hugo family guide, API links and verification
records to show the modeling problem, precise behavior, limitations and
revision-bound observations. Review the rendered pilot. Do not add a
separate requirements view or overlay new contracts on old results.

A06 — Review the pilot and remaining gaps with the maintainer, then
complete the normal full qualification, governed merge, permanent
publication, immutable archive and retrospective. Review is required
before expanding the pilot into a bulk rewrite.

## Acceptance checkpoints

1. Original requirements retained as historical repository context;
   no current SPEC depends on REQ IDs. No loss of functional content
   or verification links. Historical loading and current source checks
   pass. No change to product behavior.
2. The pilot explains the stepped-box model: a 60 x 40 x 10 mm base,
   a 20 x 20 x 8 mm upper solid placed on top, a connected union of
   27200 mm3, a supported top reference at z=18 mm and a subsequent
   through hole. Existing absolute placement proof is not proof of
   the complete relative placement example. Explicitly record missing
   proof and unsupported cases.
3. All published claims have matching evidence or an explicit limit.
   The reader can navigate SPEC, API, BKS, VER and TEST. No duplicate
   manually maintained test classification is added.
4. Full acceptance on exact head/base, permanent evidence and archive.
   Report actual test durations, repeated runs, decisions and limits.

Writing: apply AGENTS.md. Refer to a SolidCraft model, drawing, assembly,
command or measured result as appropriate. Do not use vague qualifiers
or mechanically rename machine-readable identifiers.

## A01 implementation checkpoint

The active source inventory contains 136 functional clauses in 25 families.
94 clauses in 22 family files contain a one-line REQ parent list. Remove
exactly those 94 lines, leaving every clause ID, statement, family API list,
backend and verification record unchanged. Preserve the historical table
and phase gates in docs/notes/archive/repository-requirements.md. The
existing loader already supports absent parent links and an absent
requirements file; preserve its historical validation instead of creating
a new reader or schema. Developer context and impact analysis retain
historical fields for old revisions; current records contain no REQ edges.
Verify active contracts and historical compatibility in the existing
source tests before requesting CAD qualification.

Focused run 48248150635: all selected source layers passed (1656 unit,
164 integration); documentation and build module checks passed. The
verification module found one obsolete assertion expecting requirement
records in the current Box developer context. Pages found a layout test
copying the deleted file and two broken documentation-map links. Update
those consumers and retain the existing checks for reverse navigation,
source authority, relative links and historical requirement validation.
No CAD tests were requested or executed.

Run 48248490927: all eight affected tooling modules passed, including
the corrected verification and Pages tests. The selected unit (1656),
integration (164) and documentation checks passed. The root format
check rejected one long generator expression in the revised historical
layout test. Apply the exact formatter output; no assertion change.

## A01 acceptance checkpoint and A02 Box pilot

Focused run 48248769424 on 9e720082 passed all selected source layers
(1656 unit and 164 integration) and all eight tooling modules. Verified
the PR diff: exactly 94 removed refines lines in 22 family files, no
other specification line changed. Prior accepted evidence contains
136 SPEC, 75 BKS and 305 VER records across 25 families. The active
requirements file is absent; the archived original and historical
reader tests are retained. The standalone Pages preview is independent.
No CAD tests were executed in A01.

Review #567 against current sources rather than copy its 11-clause
candidate verbatim. Start with the existing three Box clauses, add one
distinct anchor-selection clause, and separate literal corner placement
from symbolic center placement. Retain the four existing VER and TEST
identities; add two VER and TEST links to existing anchor matrix and
literal translation assertions. No assertion or public behavior changes.
Use the existing family guide to explain the modeling task. The current
Box proof is bounded: measured bounds and volume do not establish all
six face planes and normals; invalid literal inputs do not establish
all symbolic rejection paths; the saved bottom-anchor edits do not
prove all 27 anchors after CAD parameter edits. Record those gaps
explicitly for A03 rather than claim them verified or add broad tests
without review. Continue the shape/placement/composition pilot next.

## A02 composition pilot and focused qualification

The Box update passed focused source qualification 48249396061
(1656 unit, 164 integration, all eight tooling modules) at e0dc9caf.
Pages preview and workspace browser checks also passed. No CAD
qualification was claimed for the Box update.

Add one coherent shape placement and composition family to the
existing solid modeling chapter. Describe separate solids, explicit
Boolean operations, placement, exact reference ownership, composite
top selection and the measured offset-edit case. Keep existing API IDs
and distinguish current supported behavior from unproved behavior.
Correct the stale split-cut limitation in the API. The old mixed
cardinality test contains both split-cut success and an empty
intersection diagnostic; leave the new split-cut verification unmapped
rather than attach a function-level marker to both unlike cases.
The prior measured split-cut evidence is retained.

Reuse existing tests for order, separate solids, placement, ownership,
plane projection, ambiguity and saved offset edits. Add one missing
end-to-end witness using Box.on(base.top), join and a centered through
hole on the joined top. Check the placed frame, final bounds, volume,
observed highest face and cylindrical wall. The pre-drill 27200 mm3
volume is an independent analytic expectation, not a separately measured
intermediate solid. No export or import check, new test collection,
public modeling operation or geometry implementation. Use the existing
composite-reference and placement-parity groups plus the runner's
existing smoke selection. Review the actual result before extending.

DEV advanced by the I009 Markdown retrospective only; retain that file
in a two-parent synchronization while keeping the S131 changes separate.

Run 48250485644: all four affected tooling modules passed, along with
unit (1656), integration (164), architecture and API documentation.
The formatting check rejected three multiline marker decorators;
the selected CAD checks were blocked. Apply the exact formatter
output. No measured result is claimed for the new stepped-box test.
Add a reader regression for the actual stepped-block code, specification
and verification section order using the existing Pages tests.

## A04 test selection audit — observed scope, not a new selector

Accepted I009 evidence: build/dev 05f6ae8dfe36861f808d050795dea0a110db0bbf,
source 1b68e6b1549283228ef319231bfb7422da1f8a38, current/step0130.
543 primary CAD cases passed; 207 have explicit verification links,
336 do not. Count concrete case identities, not test functions.
This is accepted baseline evidence, not the current S131 candidate.

The active model collection file contains 47 groups, 144 memberships,
114 distinct test modules, and 24 modules in multiple groups.
The qualification file separately records 106 primary, three extended,
five retired and 51 legacy modules. The latter is a migration inventory,
not an additional execution scope.

| Requested groups | Effective modules | Baseline cases | Linked | Unlinked |
| --- | ---: | ---: | ---: | ---: |
| Mandatory core and primary-smoke only | 10 | 79 | 20 | 59 |
| configurations plus mandatory groups | 12 | 92 | 33 | 59 |
| composite-reference and placement-parity plus mandatory groups | 12 | 92 | 21 | 71 |

The last row precedes the new S131 test and new links. The actual
runner selects whole modules by basename and adds core and
primary-smoke, then intersects the primary qualification scope.
A selector using only existing verification markers would omit
336 primary cases overall and 71 in the last baseline row. It cannot
replace the current coverage without an explicit decision.

Proposed simplification for maintainer review: keep ci.yml for
permanent qualification and qualification.yml for primary/extended/
retired policy. Let build.yml request exact pytest module paths or
node IDs for draft feedback. Resolve semantic SPEC/VER/TEST queries
to those same paths through the existing developer context, not a
second group registry. Decide how to retain or revise mandatory
smoke selection explicitly; it currently represents 79 cases.
Show requested, selected and omitted node IDs and reject unknown
requests. Retain the full Ready/permanent qualification independent
of a draft selection. Once equivalence and policy are approved,
retire model-collections.yml from the active root while keeping
historical readers. Do not silently drop unmarked tests or introduce
another list of functional categories. No CI implementation change
is made by this audit.

Run 48250902151: all eight tooling modules passed, including the new
composition reader regression. The selected unit, integration and
documentation checks passed. The root formatter rejected the new
reader test's line wrapping, so CAD checks were again blocked. Apply
only the exact formatter output before the next CAD run. No functional
claim has been accepted from the blocked run.

SCPF comparison for A04: production Forge main 92a32a8d already
supports `library_tests` in build.yml, with exact paths inside
cadlib/tests or all, validated by modules/ci/src/cad_library_ci/config.py
and test_selection.py. Reuse this naming and approach in a reviewed
CBPF simplification rather than inventing a new selection vocabulary.
No SCPF files were changed.

## A03 measured pilot checkpoint

Run 48251215620 at 2812b045 passed all selected layers and all eight
tooling modules. Unit 1656, integration 164, 93 SolidCraft cases passed
(468 deselected, 43.5 s CAD checks). The new relative stepped-box test
passed, including the placed frame, closed solid, exact bounds,
analytic bore volume, measured top area and cylindrical wall. Evidence
artifact 16258118336. Pages run 48251215615 passed template, rendering,
link and workspace browser checks; chapter audit recorded 317
verification rows and three guide cards. The rendered reader regression
checks the actual model code and order of behavior and evidence.
No full qualification or permanent publication is claimed.

Close two bounded Box proof gaps without another CAD model. Extend the
existing measured Box test with one face query to check six face
normals, centroids and areas. Extend the existing invalid-dimension
test with initially zero/negative parameters at both construction
boundaries and an exact diagnostic phase. Existing TEST IDs and all
previous assertions are retained. The saved bottom-anchor proof still
does not establish every possible edited anchor or placement history.

A04 additional measured comparison: prior I009 JUnit case times sum
to 35.568 s for the 79 automatic smoke cases versus 8.316 s for the 13
explicit composition/placement cases. These are cumulative case times,
not measured draft wall-clock savings. The current qualification
inventory also repeats directory-owned scope for 63 already migrated
modules; the remaining 51 legacy modules need an explicit migration
boundary. Consider deriving modern scope from the existing directories
after review, rather than maintain another list. Do not remove the
primary/extended/retired guarantees or historical compatibility.

Refresh against accepted I010 and its retrospective (DEV 77473031).
All nine intervening paths are disjoint from S131; retain them exactly.

## Pilot review checkpoint

Run 48251969276 at 384c8e84 on DEV base 77473031 passed all five
selected layers and all affected modules. 1668 unit, 164 integration,
93 SolidCraft cases passed (468 deselected, 43.1 s CAD checks).
Both the extended Box geometry test and the relative stepped-block
test passed. Evidence artifact 16258124213. Pages run 48251969318
passed the rendered preview and browser checks.

Current pilot inventory: 26 functional families, 144 SPEC, 79 BKS and
317 VER records. These counts describe the declarations, not the
percentage of all library behavior that is verified. No active REQ
parent links remain. The archive, historical readers and current
source link checks remain intact.

A01–A05 review outcome: retire the historical repository requirements;
read the Box and shape composition families from the existing solid
modeling chapter; use measured and source assertions for the stated
scope. Remaining gaps are explicit: the split-cut verification is
not linked to the mixed legacy test function; arbitrary operations
on split solids, successful empty intersections and arbitrary saved
reference edits are not qualified by the pilot. Do not expand
these claims or add test families merely to raise mapping counts.

A04 proposal: adopt SCPF's direct `library_tests` path selection
concept in a separately reviewed infrastructure change, not in this
modeling pilot. Confirm whether draft feedback must always add the
79 current smoke cases; full Ready/permanent qualification remains
complete in either case. Consider deriving scope for migrated test
modules from existing directories. No new registry or CI behavior
is introduced here.

Final wording pass removes remaining active claims that the archived
REQ list is governing and clarifies the difference between attach
and on in the current API descriptions. Only documentation changed
after the measured pilot run; use source checks for this wording
pass rather than repeat the targeted CAD checks. Full qualification
and permanent acceptance remain open pending the A06 review.

The source-only wording run 48252592695 passed the selected source
layers, but Pages rejected a changed sentence that its existing API
reader regression expects verbatim. Restore the clear original sentence
about unsupported origin and center targets, without changing its meaning
or weakening the test. Clarify that supported placement works in a
standalone model as well as a component. No new CAD run is necessary for
these wording-only corrections before the full acceptance run.

## A06 engineering review

Final source-only qualification 48252907883 at f64fbddb passed all
selected source layers and affected modules. Pages 48252907679 passed
all preview and browser checks. The measured CAD proof remains bound to
384c8e84 until full qualification of the final head. Reviewed the pilot
against the original issue acceptance and pinned SCPF main 92a32a8d;
the design log records preserved concepts and existing API differences.
No new public behavior, changes to CAD implementation, new selection
policy or wholesale specification rewrite.

The current handoff and development policy now direct the reader to
functional specifications rather than the retired repository requirements.
The old archive is retained for historical context, not a normative
product layer. The split-cut verification remains explicitly unmapped
to the mixed test, and the guide's pre-drill volume is an analytic
expectation. The measured final model and saved offset-edit proof are
sufficient for the stated pilot; no additional CAD probe is requested.

Continue the approved S131 scope through the ordinary full qualification
and governed DEV integration. Maintainer approval of the broader
test-selection change or expansion to other families has not been
assumed. This is a working checkpoint, not the permanent retrospective.
