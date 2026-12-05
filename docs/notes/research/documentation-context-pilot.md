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
