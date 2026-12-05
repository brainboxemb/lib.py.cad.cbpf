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
