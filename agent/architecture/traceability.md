# Specification-led traceability

Status: accepted architecture, maintainer 2026-12-04; Change 0190
reorganizes source ownership, not the relation semantics. The original T02
design and pilot reviews are retained in
[historical design](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/history/design/test-traceability-t02.md).
Live work packages and status belong in issue #374 and the
[workstream plan](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/notes/planning/test-infrastructure-program.md).

## Authorities and relationships

```mermaid
flowchart TD
    S["Functional specification (SPEC): required behavior"]
    A["Public API: signature and usage"]
    B["Backend specification (BKS): realization"]
    V["Verification (VER): method and acceptance criteria"]
    T["Logical test (TEST): code and independent assertions"]
    C["Collected pytest case: exact node ID and inputs"]
    R["JUnit result, geometry and trace: actual execution"]
    M["Manifest: source SHA, runtime, scope and outcome"]
    S --> A
    S --> B
    S --> V
    A --> V
    B --> V
    V --> T
    T --> C
    C --> R
    M --> R
```

Read this chain from the required behavior toward the observed result.
The actual declarations are maintained once in their owning files;
the reverse links and website are generated.


The functional specification is the normative description of Forge behavior.
The root public API and backend specifications must agree with it; reconcile
a contradiction in a reviewed change rather than silently choose implementation.
Public signatures, types, defaults, usage and public examples remain canonical
in root api/. No VER declarations or copied API contracts belong there.

| Entity | Identity | Authority |
| --- | --- | --- |
| Functional specification | SPEC-* | docs/dhf/specifications/ family YAML |
| Public API | Existing API ID | root api/; linked by the family api list |
| Backend specification | BKS-* | docs/dhf/specifications/backends/; realizes SPEC |
| Verification obligation | VER-* | docs/dhf/verification/; verifies SPEC/API/BKS, owner, method and acceptance criteria |
| Logical test | TEST-* | pytest marker; verifies one or more VER IDs |
| Concrete case | Exact pytest node ID | Collected test inventory and JUnit |
| Outcome | Source SHA, run, scope, case | Observed qualification artifacts |

The [initial repository requirements](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/notes/archive/repository-requirements.md)
are historical development context, not a current product contract. Do not
add REQ or refines links to current specifications. Keep historical input
and published evidence readable without changing old snapshots.

Many-to-many links are intentional. An API family association is advisory, not
an independently asserted clause-to-operation proof. Reverse links are
generated. Backend-dependent behavior does not become a common requirement
merely because one runtime implements it. Unknown implementation dependency
closure remains unknown.

## Authoring and evidence

Use the [verification authoring guide](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/verification/authoring.md) and
[test architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/testing.md). Describe independent acceptance criteria
before implementation. Test code owns the concrete parameters and assertions.
A function marker applies to all parameterized cases; do not mark a mixed
matrix as though every case verifies a narrower obligation. Retain the scoped
legacy owner or split with an explicit identity mapping and unchanged
coverage. Keep stable TEST IDs when moving tests and retain exact node IDs
in results.

The loader rejects duplicate identities, invalid references and missing
required fields. Old snapshots retain their original source layout. Generate
normalized modeling/specification JSON and test mapping from the exact selected
revision, then join actual collection and JUnit by source SHA, scope and
case identity. Existing API bindings, composition, qualification, model
selection, review inventory and JUnit formats remain authoritative inputs;
do not add a manually maintained duplicate registry.

## Worked example: Box

| Link | Existing source and identity |
| --- | --- |
| Required rectangular solid | [SPEC-BOX-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/specifications/primitives3d/box.yml) |
| Public construction | [Box API](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/api/modeling/primitives3d/box.yml) |
| Geometric acceptance | [VER-BOX-NATIVE-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/verification/primitives3d/box.yml): one closed body, volume 24000 mm³, bounds, six face centers/normals/areas |
| Test declaration | [TEST-BOX-NATIVE-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/tests/integration/backend/solidcraft/test_adapter_box.py), the explicit marker on `test_adapter_box_geometry` |
| Concrete case | `tests/integration/backend/solidcraft/test_adapter_box.py::test_adapter_box_geometry` |
| Observed result | Same-revision `tests/verification.json`, `tests/backend.xml` and `manifest.json`, with the actual worker report and retained trace when present |

The invalid-dimension tests link two distinct criteria
(`VER-BOX-API-DIMENSIONS` and `VER-BOX-IR-DIMENSIONS`). Their thirty cases
at each source boundary prove
input rejection, not SolidCraft geometry. A geometry pass cannot replace
them. Conversely, valid IR does not establish that the six faces actually
exist. This is the reason for distinct tests at distinct boundaries.

## Publication and limits

Pages consumes version-bound generated data, never current dev contracts as
a substitute for an older revision. The family reading view joins functional
behavior, API, backend realization and verification; the verification matrix
and technical details retain exact IDs, source and report links. See
[documentation architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/documentation.md). Preserve standalone API and
cheatsheet routes. A declaration is not evidence that a test passed, or that
the assertions are sufficient. Unknown, unsupported, unmapped, not collected,
omitted, skipped, failed, passed, diagnostic and stale are distinct states.
No fabricated mappings or inferred passing result when evidence is unavailable.

Impact and verification-delta tooling is advisory; it does not authorize
test selection or automatically waive gates. Full exact-head qualification
remains mandatory. Sphinx-Needs is an optional downstream reporting candidate,
not the canonical schema or a CAD runtime dependency. Proposed backend symbol
links remain a separate decision in
[working proposals](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/notes/proposals/backend-implementation-traceability.md).
