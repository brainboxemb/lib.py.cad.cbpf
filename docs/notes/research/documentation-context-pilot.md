# Developer documentation context pilot — D1 baseline

Reference: accepted S100, exact source
`a9668ebd386b1858b1803d767fb71b290a026807`. Inspected current authored
YAML, public implementation bindings, and retained build/dev S100
modeling.json, specifications.json, manifest.json, verification.json.
The latter manifest identifies the exact same source, passed; verification
is clean, non-exploratory, native scope primary. Runtime SolidCraft CLI
0.54.1, image ghcr.io/brainboxemb/cad-solidcraft:v0.3.11. This is inspection
of existing evidence, not a new native execution or independent agent run.

## Tasks and expected findings

| Request | Public operation | Related family | SPEC | BKS | VER | Logical TEST | Observed cases |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Change datum/dimension validation; retain editable placement | primitives3d.box | primitives3d/box | 3 | 1 | 4 | 4 | 51 |
| Fix shell inner/outer face lineage after supported edits | features.shell | features/shell | 6 | 3 | 13 | 13 | 23 |
| Debug linked occurrence placement/instance interaction | components.at-occurrence | transformations/occurrence-placement | 4 | 4 | 10 | 10 | 15 |
| Examine an operation with no family mapping | cadmath.abs | none | 0 | 0 | 0 | 0 | 0 |

Counts use one bounded family neighborhood: seed operation, its families
and their API members, all family SPEC, BKS realizing those SPEC, VER
targeting any of these, TEST declaring those VER. Shared obligations are
included without recursive graph expansion. This is a conservative reading
plan, not exact test selection; absence of a link is not absence of impact.
Counts come from independently reading the accepted normalized artifacts,
not from the prototype. S100 scope may change on later revisions.

### Box

Read api/modeling/primitives3d/box.yml, then the family specification,
backends/solidcraft/box.yml and verification/primitives3d/box.yml.
Public binding resolves to src/forge/frontend/primitives3d/box.py:15.
Three executable examples and their independent expected IR fixtures.
Tests are in tests/integration/backend/solidcraft/test_adapter_box.py,
tests/native_legacy/test_parametric_placement_native.py and
tests/unit/test_box.py. REQ-010 and REQ-013 are explicitly refined.
A change to the API's default or anchor behavior is not just a signature
edit; preserve or deliberately change native expression behavior and
independent measurement. Do not add a new requirement for a pure refactor.

### Shell

Read api/modeling/features/shell.yml; family features/shell.yml,
backends/solidcraft/shell.yml and verification/features/shell.yml under
DHF. Public binding resolves to
src/forge/frontend/primitives3d/shape.py:622. Open-tray example at
examples/shell_box/model.py. Five related test source files:
test_adapter_shell.py, test_applied_additive_pattern_native.py,
test_shell_face_references_native.py, test_shell_binding.py, test_shell.py
under their respective existing backend/Forge/unit owners.
SPEC-SHELL-FACE-LINEAGE requires failure on ambiguity; do not silently
choose a parallel face. Native implementation symbol mapping is absent.
The developer must inspect the backend rather than infer exact ownership.

### Occurrence

Read api/modeling/components/at-occurrence.yml and the three placement
family/realization/verification files. Binding resolves to
src/forge/frontend/components/component.py:422; example
examples/occurrence_placement/model.py. Related tests are in
test_component_instances_native.py, test_mirror_occurrence_native.py,
test_assembly_execution_planning.py, test_assembly_ownership.py,
test_component_instances.py and test_placement.py. Existing S100
SPEC-OCCURRENCE-INSTANCE and BKS-SC-OCCURRENCE-INSTANCE preserve fresh
identity pose versus copy-time pose. The current family API list omits
some instance-specific public operations; record this as an observed
mapping limitation rather than extending it without modeling-owner review.

### Human audit/debug task

From TEST-BOX-NATIVE-GEOMETRY trace the exact node
tests/integration/backend/solidcraft/test_adapter_box.py::test_adapter_box_geometry
to VER-BOX-NATIVE-GEOMETRY, SPEC-BOX-GEOMETRY and public Box.
S100 verification.json records passed, native=true,
report native-workers/worker-1/tests/backend.xml. The test owns expected
volume and half-extents; execution outcome comes from JUnit. Inspect
report and source independently. A passing prior result is not proof of
current checkout behavior. The debug path must distinguish a local
reproduction command from an actual execution and native prerequisites.

### Evaluation boundary

Manual baseline is the observed minimum path inventory and record counts,
not a measured human or agent task duration. No independent agent or human
participant has completed these tasks yet. Compare identical semantic
payloads in MD/YAML/JSON by actual bytes and later by the selected agent
tokenizer/task success. Do not claim format superiority from bytes alone.

## D1 human audit walkthrough — actually inspected retained evidence

Evidence branch revision `9a23bd59c45f21da29d9fab8f4a480a843f57b69`;
qualified source revision remains `a9668ebd386b1858b1803d767fb71b290a026807`.
The actual test source, JUnit record and native trace were independently
read from those pinned trees.

| Observation | Expected by test | Actual retained measurement |
| --- | --- | --- |
| Body count | 1 | 1 |
| Closed | true | true |
| Volume mm³ | 60 × 40 × 10 = 24000 | 24000 |
| Minimum XYZ mm | (-30, -20, -5) | (-30, -20, -5) |
| Maximum XYZ mm | (30, 20, 5) | (30, 20, 5) |

The JUnit case is present with no failure/error/skip and recorded duration
0.321 s. The session trace records a native solid.box command with corner
[-30,-20,-5], followed by measure, whose response contains the actual
values above. The test drives neutral IR, not the public frontend.

- [Test source, exact revision](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/a9668ebd386b1858b1803d767fb71b290a026807/tests/integration/backend/solidcraft/test_adapter_box.py#L9)
- [JUnit report, exact evidence](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/9a23bd59c45f21da29d9fab8f4a480a843f57b69/step0100/native-workers/worker-1/tests/backend.xml)
- [Native wire trace, exact evidence](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/9a23bd59c45f21da29d9fab8f4a480a843f57b69/step0100/examples/test_adapter_box_geometry/session.json)

The trace location is not currently part of the normalized test case
record; finding it required an additional directory lookup. The fixture
in tests/conftest.py determines the test workspace and writes session.json.
Do not infer this path for every test: legacy and custom fixtures can
choose different workspaces. This is a concrete gap for human debugging.
Prefer generated, observed per-case artifact links over a hand-maintained
second registry or guessed path. The current report does not include
expected/actual measurement pairs as separate structured fields either;
the source and trace together provide them in this case.

The existing qualification runner supports a focused layer command from
the exact source checkout after installing its documented modules and
having the pinned Docker runtime available:

    python -m forge_dev_tools --branch dev --step step0100 --layer backend

This runs the backend layer, not just this individual case; it is a
diagnostic reproduction and replaces that checkout's local build/step0100
directory. Use a disposable checkout or separate copy of retained evidence.
Direct pytest requires the native fixture environment (FORGE_STEP,
FORGE_EVIDENCE, runtime preparation); do not present a bare pytest command
as a working native reproducer. No new native reproduction was executed.

For the next design checkpoint, distinguish (a) the source/contract
reading plan, (b) the exact observed case and report, and (c) the
available actual trace and reproduction prerequisites. A human can
follow the inspected example, but automatic per-case trace linking
and a case-level supported runner are not yet demonstrated.

## D2 working prototype — how to start

On the PR #505 candidate checkout, in a fresh Python 3.12 environment:

    python -m pip install ./modules/common ./modules/documentation ./modules/verification

No Forge product, build module, SolidCraft runtime or Hugo installation
is needed for context discovery. The prototype reuses canonical loaders,
static Griffe public symbol resolution and AST test declarations.

For a new change, start with a concise generated reading plan:

    python -m forge_dev_tools.developer_context --id primitives3d.box --view index --format md-grouped

For actual behavior, acceptance criteria and examples, expand the view:

    python -m forge_dev_tools.developer_context --id primitives3d.box --view full --format md-grouped --links

For machine consumption, use --format json-compact or --format yaml.
The same current-source model supplies each representation. Source
records include exact relative paths, YAML record lines, public
implementation symbols and logical test locations. On a clean GitHub
checkout, --links derives pinned source links; on dirty source it does not
pretend a committed line is the working-tree line.

A developer can also start from a source or a failure:

    python -m forge_dev_tools.developer_context --id api/modeling/features/shell.yml --view index
    python -m forge_dev_tools.developer_context --id TEST-BOX-NATIVE-GEOMETRY --scope direct --format md-grouped
    python -m forge_dev_tools.developer_context --id SPEC-BOX-DIMENSIONS --scope direct --format md-grouped

Direct scope follows declared relationships around a specific target;
family scope is the broader reading plan. Neither is a complete
dependency closure or permission to skip qualification. Shared source
files that identify multiple public APIs are ambiguous; choose an API
ID. Unmapped internal paths are explicitly unknown. A parameterized
pytest node ID locates its logical declaration, not a proven observed
case. Add --evidence /path/to/retained/step0100 for exact-clean-revision
case outcomes when available; stale/dirty evidence is not joined.

## D3 first quantitative result — actual CI, not an agent benchmark

Independent verification module job 145799179704, run 47560084661, at
PR head 8cb9c1e6. 35 tests passed in 18.87 s. The three family counts
matched the independently inspected S100 baseline above. The CI job
installed only the declared module dependency closure; no CAD.

The exact S100 Git tree gives this raw source inventory (contract files
are linked API, family, backend and verification YAML only; code and
tests remain sources to read during implementation):

| Task | Contract files / bytes | Test files / bytes | Bound public implementation files / bytes |
| --- | ---: | ---: | ---: |
| Box | 4 / 4,048 | 3 / 9,207 | 1 / 1,291 |
| Shell | 7 / 15,930 | 5 / 33,209 | 1 / 29,477 |
| Occurrence placement | 7 / 13,048 | 6 / 52,923 | 1 / 29,989 |

This is a path and file-size baseline, not a measurement of an agent
reading all those files. In particular a generated reading plan cannot
replace inspection of the affected implementation.

Measured UTF-8 bytes for equivalent full-context projections:

| Task | Tree Markdown | Grouped Markdown | Pretty JSON | Compact JSON | YAML | Extraction seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Box | 6,279 | 5,837 | 7,266 | 5,574 | 5,510 | 1.521 |
| Shell | 15,341 | 13,404 | 17,803 | 13,738 | 13,663 | 1.581 |
| Occurrence placement | 16,242 | 14,408 | 18,416 | 14,814 | 14,836 | 1.585 |

Measured discovery-index bytes (different information content: omit
detailed statements, criteria and observed cases; keep IDs and sources):

| Task | Tree Markdown | Grouped Markdown | Compact JSON |
| --- | ---: | ---: | ---: |
| Box | 4,735 | 4,249 | 4,128 |
| Shell | 10,890 | 8,839 | 9,552 |
| Occurrence placement | 11,008 | 9,092 | 9,774 |

The first run at 64ddacca had 33 tests passed; the second added exact
source lines, compact JSON and index projection (34 passed). The third
added source queries and grouped Markdown (35 passed). Earlier independent
tests exposed that older geometry contracts do not all contain a
description; use their existing authored usage instead. Cheap primary
checks also exposed Ruff formatting errors and were repaired, rather
than weaken gates. These are draft experiment results, not accepted
permanent qualification.

### Interpretation

- Compact JSON and YAML are almost equal in bytes for full records here.
  Grouped Markdown wins for the two larger family contexts, not Box.
  Pretty JSON is consistently larger. These are byte counts, not model
  tokens or evidence of better agent reasoning.
- Selecting scope and progressive disclosure matters more than a
  universal serialization preference. Grouped index is about 27–37%
  smaller than grouped full for these examples; compare equivalent
  semantic content separately from context filtering.
- Reading the actual generated Box output shows a single start surface
  with Box API source and signature, its implementation at line 15,
  SPEC dimensions at line 9, VER API dimensions at line 10 and unit
  test at line 34. A dimension-validation change can start there and
  review the BKS/anchor obligations only if native placement behavior
  is affected. No directory migration was needed to find this chain.
- The grouped output still presents many formal IDs and is not by itself
  the final human developer experience. A human-facing view should open
  with the task and design intent, then link into the contract/evidence
  details; do not simply publish a raw graph.
- Direct scope reduces a precise debugging/change question further; see
  the measured follow-up below.
- Current extraction validates the complete source contract inventory
  before selecting the context. An unrelated malformed contract can
  therefore prevent a query. Preserve explicit diagnostics; evaluate
  whether focused loading or an optional pre-generated local index
  gives a better development experience. Do not silently use stale
  data to hide source errors.

### Provisional design recommendation

Retain the physical source layout for now. Use Markdown/YAML authorities,
one extracted structured context, a grouped human/agent Markdown view and
compact machine JSON where appropriate. Keep YAML as a comparison view
until task evaluation, rather than commit to multiple permanent outputs.
Start with index or direct scope; expand as needed. Provide exact pinned
source references for humans, and compact paths/lines for agents.

The independent agent task benchmark, actual tokenizer measurements,
human participant walkthrough, automatic per-case trace links and exact
retained-evidence execution of the prototype remain open. No source
reorganization, workflow ratchet, product or snapshot change is proposed
for acceptance on this evidence alone. The extra real-checkout pilot
tests take measurable time; before adoption, keep benchmark runs
separate from ordinary cheap regression tests rather than make the
entire experiment a new permanent mandatory gate.

## D3 follow-up: precise change context and unmarked diagnostic tests

Independent module run [47560834914](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47560834914), verification job 145801549965, candidate 3730195c: **37 passed in 26.33 s**. Build and Pages independent modules also passed. The primary qualification rejected one formatting line, corrected in 55a737f3; no gate was relaxed.

| Context | Grouped Markdown, full | Grouped Markdown, index |
| --- | ---: | ---: |
| Box | 5,855 | 4,267 |
| Shell | 13,422 | 8,857 |
| Occurrence placement | 14,426 | 9,110 |

Extraction 1.522, 1.577 and 1.535 s respectively. The exact SPEC-BOX-DIMENSIONS query reduced grouped Markdown from 5,861 bytes (family) to 3,167 bytes (direct), a 46% reduction. This is measured context size, not measured token usage or task completion quality. Direct is an advisory reading plan, not a sufficient impact analysis.

### Human debugging: test without formal traceability

Inspected the actual S100 telemetry investigation (#494, focused qualification run [47556810001](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47556810001), candidate fa319077, artifact 15947264272). A single height edit and restoration reported recomputed/restored 1/0; atomic height/spacing edits and reversal reported 0/0. Rail edits 5→6 and restoration also reported 0/0 despite passing independent geometry, parameter, transform and reopen assertions. Do not equate the reported counter with geometric correctness.

The test `tests/integration/forge/test_component_instances_native.py::test_path_cut_and_linked_placement_parameter_telemetry` is an unmarked diagnostic. Its existing Given/When/Then contract is useful even without declared VER/TEST identities. The pilot now resolves such an exact node through the existing review inventory, returning source, line, owner, scope and contract, with an explicit unknown mapping warning. It does not invent an obligation or attach a historical result. The regression is included in the 37 passing tests.

This demonstrates why a developer/debug entry point must not require formal traceability to exist before it is useful. The next design should attach actual per-case artifacts and reproduction prerequisites where observed, not require a separate manually curated diagnostic registry.

### Design checkpoint

Keep one extracted context with task-sized views, avoid moving the canonical source hierarchy prematurely, and distinguish human navigation from machine serialization. A generated output-first task index/bundle, independently timed agent tasks, actual tokenizer counts, a human participant walkthrough and supported case-level debugging remain unproven. The current prototype has experimental rendering variants and repeats whole-inventory extraction; consolidate with the existing impact tooling and separate expensive benchmarks from ordinary regressions before adoption. Draft PR only; no product changes, new permanent gates, or accepted evidence modifications.

## D4.1 output-first preview — verified run

PR head `98e12d11e368e56cb3c022c856e55f2107f2d1c5`: independent [agent
preview run 47562628411](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47562628411)
succeeded at the exact candidate S100 source, generating 146 public topics
and 235 declared test entries. Artifact 15950357854, 427,402 compressed bytes.
The independent verification job on the S101 merge candidate reported 40
passed in 23.86 s (run 47562628391). The primary static check rejected two
formatting differences, corrected in the next commit; no gates relaxed.
The PR source is synchronized with the observed S101 dev revision before
further qualification. This preview is generated source context, not an
agent performance benchmark or accepted native result.

## D4 delivery checkpoints

S101 candidate `f89a79d5f43605b61c289b55d34d557199a373a4`:
[agent preview 47562932246](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47562932246),
146 topics, 238 declared tests, artifact 15950273117 (429,160 compressed
bytes). Independent verification 44 passed in 20.52 s (47562932284);
primary focused and Pages runs passed. Real temporary-Git publication
tests preserve the evidence tree and reject stale/dirty source or a moved
target. Permanent publication remains unexecuted while the PR is draft.

Human Hugo candidate `f148548d47ccf2986fd068c67da5d27860184c2b`:
[Pages current-template job 145809473721](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47563362197/job/145809473721)
passed without CAD. Native Hugo rendered 244 pages in 3.243 s, the
developer and specification link audits passed, and all 20 legacy family
routes passed compatibility. Artifact 15951126770. The primary formatter
reported two differences, corrected in the follow-up. This is a candidate
preview, not deployed Pages. The trusted main Pages renderer remains pinned
and must be promoted separately; do not bypass that boundary.

The follow-up captures actual changed native JSON-RPC traces using the
existing pytest case lifecycle and requested native workspace. It does not
retroactively link historical traces or invent TEST/VER obligations. New
native execution is still required to prove the actual runtime evidence
path end to end.

The existing frozen-maintenance publisher now explicitly recognizes the
new agent preview workflow as infrastructure; its original rejection of
product changes remains tested. Only a separate agent subtree publication
may update build/dev for this maintenance delivery. The trace capture
observes JSON files directly within registered native case workspaces;
unregistered workspaces, nested files, unchanged/replaced traces or
missing matching JUnit identities are not asserted as case evidence.

### D4 generated artifact inspection and progressive disclosure

Downloaded and inspected actual agent artifact 15950768205 (candidate
`74c29b0ea2762cede2ae02d0390a8d3e029c935d`). It contains 167 files,
3,546,278 uncompressed bytes, 146 topics and 238 declared tests.
The Box page was 11,142 UTF-8 bytes because every repeated source path
also carried a full pinned GitHub URL. The human-site projection was
1,259,711 bytes and is deliberately not the agent's reading entry point.

The subsequent refinement publishes a compact per-topic reading plan
first, with an explicit optional details page. Both use a single pinned
source-tree URL and exact repository-relative path/line references, rather
than repeat the entire URL for every record. Human Hugo retains the
individual clickable source links. This is a consumption-view decision,
not a change to contract ownership. The root also points to the retained
qualification directories, clearly separated from source-only context.
Measure the new generated artifact separately; byte reduction is not
a tokenizer or independent agent-task benchmark.

## D4.5 JSON-first delivery and trace pipeline checkpoint

The full S101 qualification of the preceding candidate (run 47564677992,
merge revision 652be455e91a51cd0224bf8627e4c9ea2b6d7696) passed, including
actual SolidCraft backend execution (122.5 s). Downloaded evidence artifact
15951940746 and independently checked every trace digest against the
retained archive: 589/589 match, across 124 marked cases and 254 unmarked
diagnostic cases. TEST-BOX-NATIVE-GEOMETRY links to its actual worker JUnit
and examples/test_adapter_box_geometry/session.json. The source is the
PR merge candidate, not an accepted dev qualification.

First JSON-only topic candidate aea0ddc8: actual artifact 15951299748
contains 146 feature topics, 238 formal identities, 1,096 static test
function/method definitions across 276 modules (including tooling and
retired). Root index 1,322 bytes; Box feature 5,801 bytes; Box native test
module 1,639 bytes, including authored Given/When/Then and six exact assert
expressions. Three other formal Box tests lack authored descriptions;
no intent is fabricated. Largest feature record 57,875 bytes; largest
test module 17,412 bytes. The all-tests index was 76,877 bytes, so shard it
by group and logical prefix and allow deterministic direct source paths.
These are byte and navigation observations, not token/agent benchmarks.
Independent module and current-template checks passed; the earlier full
qualification failed the exact-base governance check during concurrent
S102 promotion. Synchronized with S102 without modifying product files.

S102 JSON artifact 15951548361 (fd4269e7): 146 topics, 238 formal
identities, 1,112 static definitions across 280 modules. The sharded test
index shrank 76,877 -> 1,686 bytes; known BOX-ID lookup is 565 bytes.
All formal IDs and module definitions resolved, and 562 additional explicit
exception/warning/unittest check expressions were extracted. Only 333 test
definitions have docstrings; 779 lack them, including legacy/tooling
tests. Never manufacture Given/When/Then for these. This is a static
definition inventory, not the count of parameterized execution cases.

The largest feature remained 55,158 bytes and 36 feature records exceeded
16 KiB. For broad family neighborhoods only, publish a compact overview
with every mapped test and contract ID intact, plus a full detail record
when the overview is at least 20% smaller. The 16 KiB and 20% thresholds
are initial byte heuristics, not token limits. Preserve full small topic
records and measure actual generated sizes. The Hugo module page also
links matching observed cases directly when exact source identity agrees.

Latest inspected source-only artifact 15952346520, head 23806004:
146 feature topics, 1,113 test definitions and 238 formal identities
across 280 modules. All 238 logical lookups and all inline feature test
references matched their exact generated module records; 33 broad
overviews preserve all mapped TEST/SPEC/BKS/VER IDs. Those 33 defaults
total 600,772 bytes instead of 845,110 bytes of full records (-28.9%);
largest default is 34,893 bytes, so it remains a broad context rather
than a hard context limit. Known Box TEST lookup + full test module is
2,638 bytes across two reads, versus the previous 43,700-byte Markdown
integration index alone (different information content, not a pure
format/token comparison). Root JSON is 1,691 bytes. No independent
agent or tokenizer benchmark has been performed.

The current-template Hugo render succeeded without CAD. Add a minimal
actual Hugo fixture for exact/stale report identity and two parameterized
diagnostic cases; it must not be published with candidate artifacts.
Three Ruff formatting differences blocked the full S102 candidate and
thus its native-dependent API evidence gate; apply the exact formatter
feedback and rerun. No product test assertions or gates relaxed.

## D5 operational pilot — S103

AGENTS.md now has 2,197 characters versus 15,651 before the split.
The complete prior policy body beginning at the shared engineering
conventions was checked byte-for-byte after reversing only the relative
link adjustments. No governance section was dropped. Fundamentals,
architecture orientation and the operational workflow are authored once
under DHF; agent Markdown and Hugo consume the same pinned guide text.
Artifact 15952889023 (c497d3ca) confirmed the three generated guides and
their exact equality with the Hugo data. Guide sizes: 3,186, 5,004 and
7,031 bytes respectively; root index 1,883 bytes.

[Source workflow pilot 47568934764](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47568934764)
passed in a fresh disposable worktree and Python 3.12 venv, merge revision
c4b90a632e72cfb3834bcaa17a0b0e30a9a29f86. Artifact 15952523954 inspected:
setup 18.544 s; 49 Box cases passed (0.661 s), exactly six expected
DID NOT RAISE failures after seeding acceptance of zero (0.355 s), all
49 passed after restoring original bytes (0.311 s). Static/unit
qualification 85.603 s; source-only docs preflight 1.933 s. Total 110.695 s.
Both manifests are exploratory and exact-source. Docs-only scope currently
runs api_preflight, not a separate observed native documentation test.
No product source/test changes. The first run failed Ruff formatting;
the rerun passed without relaxing checks.

[Native reproduction pilot 47569462758](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47569462758)
passed for exactly TEST-BOX-NATIVE-GEOMETRY at clean merge revision
b937a79ff760530c7b5681e6fe0e3999bc01aefb. Artifact 15952999795 inspected:
one collected/executed node, one observed CLI launch, SolidCraft 0.54.1
(image v0.3.11), 0.444 s reported testcase, 14.879 s total reproduction
including collection and runtime setup. Exact retained session digest
matches. The actual measure response reports 1 closed body, volume
24,000 mm³, bounds min (-30,-20,-5), max (30,20,5). This is exploratory
single-case evidence, not step qualification. Separate source-only
model inspection also returned the expected three named dimensions and
bottom anchor, without CAD. That follow-up source-route run stopped on
two Ruff formatting differences in the native tool/tests; apply exact
format feedback and check the existing example IR oracle directly.

D5 remains a scripted operational walkthrough, not an independent agent
benchmark or general test/probe suite. Native case selection validates
the existing active inventory and excludes retired modules; the full
qualification gate is unchanged. Current source and native previews
are independent. No permanent publication or merge is implied.
