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
- Direct scope should reduce a precise debugging/change question further.
  Its additional regression and measurement are in the next candidate.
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
