# Test architecture

The purpose of a test is to establish a specific engineering fact, not to
exercise as much code as possible. Use the smallest boundary that can prove
the required behavior. A test is useful only when its input, action,
independent expectation and result can be understood.

For CI execution, selection and publication, see the
[development workflow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/docs/dhf/architecture/development.md#continuous-integration-ci).
For the relationship between specifications, tests and observed results,
see [traceability](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/docs/dhf/architecture/traceability.md).

## 1. Test boundaries

```mermaid
flowchart LR
    A["Public Python model"] --> B["Frontend: validate and build IR"]
    B --> C["Neutral IR"]
    C --> D["Engine: plan and coordinate execution"]
    D --> E["SolidCraft adapter: translate and bind"]
    E --> F["SolidCraft: execute and measure"]
    U["Frontend and IR unit tests"] -.-> B
    V["IR unit tests"] -.-> C
    W["Engine unit tests with controlled backend"] -.-> D
    X["Adapter unit tests: commands and responses"] -.-> E
    Y["Adapter integration: neutral IR and real CAD"] -.-> F
    Z["Forge integration: complete public chain"] -.-> A
    Z -.-> F
```

| Owner | Input | Independent expected result | CAD required? |
| --- | --- | --- | --- |
| Frontend unit | Public Python modeling call | Exact IR, parameter, identity or diagnostic | No |
| IR unit | Direct neutral data | Validation, expression or dependency result | No |
| Engine unit | IR and controlled backend | Order, ownership, lifecycle or diagnostic | No |
| Backend unit | Neutral IR or controlled command/response | Exact translated command, binding or response handling | No |
| Source integration | Installed package, CLI or collaborating source owners | Public loading, execution and package contract | No |
| Backend integration | Neutral IR and a running SolidCraft adapter | Measured geometry, topology, persistence or actual runtime response | Yes |
| Forge integration | Public Python model and Forge | Collaboration across the whole chain, including geometry when necessary | Yes |
| Extended integration | Declared expensive or consumer-like regression | Independent expected behavior not required in the primary gate | Yes |

A backend test belongs to one concrete adapter or to the shared backend
core. A SolidCraft test does not import or call MitCAD, and a MitCAD
test does not import or call SolidCraft. The shared core tests use
opaque identities and neutral contracts, without a concrete adapter.
Backend integration does not import public frontend constructors or instantiate
the Forge engine. A full-chain test does not repeat every adapter check
unless that check is necessary to distinguish a collaboration failure.
Consumer product acceptance belongs to the CAD catalog; a representative
consumer-like model remains here only when it proves a library contract.

## 2. Choose the simplest test

```mermaid
flowchart TD
    A["Read specification and verification criterion"] --> B{"Can a unit test prove it?"}
    B -- Yes --> C["Test the owning source boundary"]
    B -- No --> D{"Can source integration prove it without CAD?"}
    D -- Yes --> E["Test the installed or collaborating source"]
    D -- No --> F{"Does it require the public model chain?"}
    F -- No --> G["Adapter integration with neutral IR"]
    F -- Yes --> H["Forge integration with a public model"]
    C --> I["Assert independent expected result"]
    E --> I
    G --> I
    H --> I
    I --> J["Link the actual VER obligation"]
    J --> K["Run the smallest reliable check; qualify before merge"]
```

For example, the Box frontend rejects invalid dimensions without running CAD.
Its adapter translates a centered Box into a command using a unit test.
The independent geometry test executes neutral BoxIR and measures the
actual solid. A bottom-anchored saved model is a different obligation:
it must retain the origin when its dimensions change. These are separate
facts, not three interchangeable tests of the same volume.

## 3. Test layout and scope

```text
tests/
  static/                       Source architecture checks
  unit/
    frontend/                   Public modeling behavior
    ir/                         Neutral data and validation
    engine/                     Execution coordination
    backend/                    Shared backend and adapter unit tests
      core/                     Adapter-independent backend unit tests
      solidcraft/               SolidCraft-specific unit tests
      mitcad/                   Experimental MitCAD unit tests
    shared/                     Geometry and diagnostics
    test_*.py                   Legacy source tests awaiting owner review
  integration/
    source/                     Installed package, CLI and source collaboration
    backend/solidcraft/         Real adapter and neutral IR
    forge/                      Complete public model chain
    extended/                   Additional regression scope
    retired/                    Preserved but excluded tests
    test_*.py                   Legacy source integration
  native_legacy/                Older CAD tests awaiting owner review
  conftest.py                   Shared pytest fixtures and session lifetimes
  fixtures/                     Authored model inputs and retained CAD fixtures
  tube_geometry.py              Independent volume calculation for retired Tube tests
```

The [qualification inventory](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/qualification.yml) assigns every
CAD module to exactly one scope: primary, Extended or retired. The legacy
list identifies modules whose ownership has not yet been reviewed. Legacy
does not mean disabled; primary legacy cases still execute. Module
basenames are unique. The compatibility selector `backend` and report
`tests/backend.xml` cover both primary CAD integration owners. The documentation
tests `tests/integration/test_docs.py` and `tests/integration/test_docs_contract.py`
are selected separately by the documentation qualification stages; they are
not part of ordinary source integration. Their fixed paths are part of the
current runner contract.

The shared [pytest fixtures](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/conftest.py) own model workspaces,
SolidCraft session lifetimes, explicit command queries and evidence writing.
Source-only tests do not request the runtime batch. A CAD test requesting a
workspace activates the worker's runtime batch; each ordinary session opens
and closes its own adapter and writes its observed trace. Only tests that
explicitly request a persistent build or verify role share a session, and
that session must pass the existing empty-model reset before use. The
[fixture inputs](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/fixtures) are not executable test modules.
The [Tube volume calculation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/tube_geometry.py) remains an
independent expectation for the preserved retired Tube tests, not an active
primary test or a product geometry implementation.

| Authority | Question it answers |
| --- | --- |
| Test source and pytest collection | Which concrete cases exist? |
| [ci.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/ci.yml) | Which layers must pass? |
| [qualification.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/qualification.yml) | Which CAD cases belong to each scope? |
| [build.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/build.yml) | Which cases are requested for temporary feedback? |
| [Verification criteria](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/docs/dhf/verification/authoring.md) and `pytest.mark.verifies` | What does this test claim to prove? |
| Qualification manifest and JUnit | What actually ran and what happened? |

## 4. Write a readable test

The module docstring states its responsibility. The test name names the
behavior. Start the function docstring with a concise purpose for the
published test index, followed by three concrete parts: Given the
input and initial state; When the action is performed; Then the independent
expected result. Use ordinary engineering English. Name the system,
model, command, dimension, error or measured quantity; avoid vague phrases
such as "correct result", "exact intent" or "preserves behavior" without
saying what is correct or preserved.

Keep arrange, act and assert in the function when possible. A helper may
construct common input, measure the same invariant across an edit matrix,
or serialize evidence. It must not hide an unrelated assertion or become
a second implementation of the operation under test. Prefer direct
expressions over generic test frameworks. Parameterize genuinely identical
behavior with distinct inputs; give ambiguous cases readable IDs.

The actual [Box geometry test](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_box.py)
demonstrates the adapter boundary. Its criterion is
[VER-BOX-NATIVE-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/docs/dhf/verification/primitives3d/box.yml).

```python
@pytest.mark.verifies("VER-BOX-NATIVE-GEOMETRY", id="TEST-BOX-NATIVE-GEOMETRY")
def test_adapter_box_geometry(native_backend, native_query):
    """Measure a centered rectangular solid and its six planar faces.

    Given: A centered BoxIR, 60 x 40 x 10 mm.
    When: The SolidCraft adapter executes the model.
    Then: One closed body has volume 24000 mm³, the stated bounds
          and six planar faces at the corresponding face centers.
    """
    model = ModelIR((ShapeIR(BoxIR(60, 40, 10)),))
    result = native_backend.execute(model)
    (body,) = native_backend.measure()

    assert not result.simulated
    assert result.created_bodies == (body.name,)
    assert body.closed
    assert body.volume_mm3 == pytest.approx(24000)
    assert body.minimum == pytest.approx((-30, -20, -5))
    assert body.maximum == pytest.approx((30, 20, 5))
    # The actual test also checks all six face normals, centers and areas.
```

A test must not use the generated IR, translator, or implementation under
test as its own expected result. The Box volume and bounds above follow
from independent arithmetic. Save/reopen, edit matrices, rendering and
consumer-sized models need an explicit reason: persistence, dependency
behavior, topology, documented example output or another observable
contract. A repeat of the same observation at the same state is not a
new obligation.

## 5. Review and remove unnecessary complexity

Start from the VER criteria and inspect the actual assertions. Identify
the owner, model input, expected result and failure mode. If two tests
look similar, first check whether they prove different boundaries,
states, errors or persisted behavior. Keep only the cheapest adequate
proof of each obligation, but preserve distinct assertions and evidence.

For Box, Hole and Shell, the following distinctions explain why the test
families exist. They are examples of the existing relationships, not a
second test registry.

| Family | Source proof | CAD proof |
| --- | --- | --- |
| Box | Invalid dimensions, anchor selection and command placement | Measured closed body, six faces and fixed anchor across saved edits |
| Hole | Size, options, entry validation, exact receiver and serialized command | Blind/through removal, actual face entry, named patterns, receiver isolation and persisted edits |
| Shell | Opening/thickness validation, command binding and face identity | Annular volume, impossible wall rejection, saved wall/height edits and actual shell-relative attachment/rim geometry |

The [verification sources](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/docs/dhf/verification) own detailed methods and
acceptance values. A test without a declared relationship is not proof of
an identified VER merely because it passed. A test with a relationship
still needs review of its assertions. Never add links just to increase
coverage statistics.

For a migration, retain the original independent expected results and
stable TEST IDs. If a node moves, record the old-to-new identity and verify
collection and outcomes. Compare the complete case inventory; test counts
alone cannot reveal a removed assertion or a replaced case. Keep accepted
historical source and evidence unchanged. Do not waive primary checks or
move them to Extended solely to shorten CI.

## 6. Automated evidence

The existing `tests/coverage.xml` measures Python line execution by the unit
suite only. It does not combine source integration, SolidCraft, or other
qualification stages. Moving an unchanged case to its proper source
integration owner can therefore reduce the unit-only line percentage without
removing any test. Compare the complete JUnit identities and outcomes, and
review the independent assertions, before making claims about lost coverage.
The percentage is neither a count of verification criteria nor proof that
executed lines are correct.

The static review validates module responsibility, ordered Given/When/Then
descriptions and direct import boundaries in owned test directories.
The [test layout implementation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/modules/verification/src/forge_dev_tools/test_layout.py)
writes `tests/review-inventory.json` with source location, owner, scope,
function description and documentation status. Legacy files remain visible.

This check cannot establish whether the description is meaningful, the
assertion is independent, or a test is redundant. Those are engineering
review questions. The relationship validator checks explicit IDs and
joins the actual collection and JUnit records to the exact source SHA.
See [traceability](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/docs/dhf/architecture/traceability.md) for what the published evidence means.
