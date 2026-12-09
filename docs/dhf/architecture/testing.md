# Test architecture and review guidance

A test belongs to the owner of the behavior it proves, not to the runtime it
uses. Start with the narrowest observable contract. The user-facing modeling
language is not the input of an isolated backend test.

## Responsibilities

| Owner | Input | Observable result | Real CAD |
| --- | --- | --- | --- |
| Frontend unit | Public Python modeling call | Typed IR and errors | No |
| IR unit | IR data | Validated neutral model, dependencies | No |
| Engine unit | IR and controlled backend | Lifecycle, orchestration, errors | No |
| Backend unit | IR or SolidCraft command | Translation, identity, protocol handling | No |
| Backend integration | Typed IR or SolidCraft command | Actual runtime response and geometry | Yes |
| Forge integration | Public Python model | Complete chain, geometry and persistence | Yes |
| Extended integration | Complex consumer patterns, exhaustive edit matrices | Regression behavior | Yes |

Keep ordinary source integration (clean-package, CLI, simulated collaboration)
separate from integration that executes SolidCraft. Consumer product acceptance remains owned by
the CAD catalog. A representative Forge composition regression can still be
necessary when it proves a unique library contract.

## Active test layout

```text
tests/
  static/
  unit/
    frontend/
    ir/
    engine/
    backend/
    shared/
  integration/
    test_*.py                 # legacy source tests, pending migration
    source/                   # source-only / CLI / simulated
    backend/
      solidcraft/             # adapter + real runtime, no frontend or engine
    forge/                    # full public chain
    extended/                 # independent extended qualification
    retired/                  # preserved, explicitly excluded old probes
```

Qualification schema 2 defines the CAD integration directories. The
primary, Extended and retired module inventories in `qualification.yml`
are complete and disjoint. Backend and Forge integration directories belong
to primary qualification. Module basenames must be unique. The existing
layer selector `backend` and report `tests/backend.xml` cover both
CAD integration owners; these compatibility names do not describe
architectural ownership. Accepted snapshots retain their own layout and
assertions.

## What runs and why

| Question | Authority |
| --- | --- |
| Which cases exist? | Test source and pytest collection |
| Which SolidCraft tests are primary, Extended or retired? | `qualification.yml` |
| Which active milestone and layers are required for acceptance? | Root `ci.yml` |
| Which tests are requested for focused developer feedback? | Branch-owned `build.yml`, including optional `library_tests` paths |
| Which functional criteria does a test claim to verify? | Explicit `pytest.mark.verifies` TEST and VER identities |
| Which tests actually ran and passed? | Exact collection, JUnit and qualification manifest |

Ordinary drafts run the source checks selected by the developer workflow.
Focused CAD feedback may select exact primary test paths; it is not acceptance.
Complete hosted primary qualification uses four independent workers with
the configured runtime image. A targeted path request or Extended run uses
one worker. The worker count is an execution setting, not a test scope.
Ready and permanent qualification retain the complete active acceptance
plan. See [the developer workflow](development.md#pr-integration-lifecycle)
for the commands, selection and integration rules.

## Test code is the review source

- Module docstring: explain the responsibility and boundary.
- Test name: identify the contract, not the implementation method.
- Function docstring: describe Given / When / Then in three short lines.
  Include independent expected values or explain how they are derived if
  nonobvious. Optional Regression: issue or feature that motivated the case.
- Arrange, act and assert should be readable without traversing several helpers.
  Do not hide the important assertions or CAD intent inside generic helpers.
- Parameterized inputs need readable IDs when the raw values are ambiguous.
- One main behavior per test; combine related observations on the same SolidCraft
  model where it avoids rebuilding, without losing failure diagnostics.
- Save/reopen, edit matrices, rendering and consumer scenarios require a reason
  to be in the primary gate. Move coverage only after identifying its owner
  and proving that unique assertions and documentation evidence remain.
- Do not use the generated IR, translator or the system under test as its own
  independent expected result.

### Illustrative direct backend contract

```python
"""SolidCraft adapter: primitive execution and measured geometry."""

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.ir import BoxIR, ModelIR, ShapeIR


def test_box_adapter_realizes_expected_geometry(native_backend):
    """Build and measure a box through the adapter boundary.

    Given: Neutral IR for a centered 60 x 40 x 10 mm box.
    When: The open SolidCraft adapter executes that IR.
    Then: One closed body has volume 24000 mm³ and the expected bounds.
    """
    model = ModelIR((ShapeIR(BoxIR(60, 40, 10)),))
    result = native_backend.execute(model)

    (body,) = native_backend.measure()
    assert not result.simulated
    assert len(result.created_bodies) == 1
    assert body.closed
    assert body.volume_mm3 == pytest.approx(60 * 40 * 10)
    assert body.minimum == pytest.approx((-30, -20, -5))
    assert body.maximum == pytest.approx((30, 20, 5))
```

This example uses the existing direct-adapter fixture boundary. It deliberately
does not instantiate Forge or call the public Box frontend. A full Forge integration test instead authors a real
model and uses Forge to execute it; that test should focus on the collaboration
contract rather than repeating every adapter geometry assertion.

## Automated review

For schema 2, the static gate validates every active CAD integration module and every
source test in an owned directory. It requires nonempty ordered Given/When/Then
contracts and checks direct imports against the tested owner. Engine units
may use the abstract Backend boundary, not a concrete adapter; shared units
own common geometry and diagnostics. Existing flat source tests continue to
run normally and are explicitly marked legacy-pending in the review report.
New source tests belong in the owned directories; flat files are transitional,
not an alternative for bypassing documentation. The report emits
`tests/review-inventory.json` with owner, scope, source path, line, test name,
contract and documentation status. Documented does not mean reviewed.

This check cannot prove the prose is true, the assertions sufficient, or
indirect helper dependencies correct. Review those explicitly. The source
layout, review inventory and actual JUnit results provide distinct evidence.
Start migration with representative adapter/Forge pairs and preserve the
previous CAD test inventory until unique coverage is reviewed. Do not edit
accepted snapshots to force adoption.

## Transitional test inventory

Step0081 introduced the reviewed test families. Unmigrated CAD integration
modules live in `tests/native_legacy/` at their original depth
so their independent fixtures, source references and test imports retain
meaning. Every such module must be explicitly listed in `qualification.yml`
under `legacy` and still belong to exactly one primary/extended/retired
scope. They execute normally and active functions are marked `legacy-pending`
in the review inventory. No new modeling tests belong there. Remove this
transitional root as ownership and assertions are reviewed; never mistake
legacy-pending for waived coverage or reviewed documentation.

## Step0084 review policy

Keep reviewed test bodies and independent expected results unchanged when
moving legacy source tests. Move modules into their actual owner, add
Given/When/Then descriptions, adjust only import-relative fixture paths if
needed, and prove identical collected test count. Do not count unreviewed
legacy CAD cases as migrated. Review coverage from the generated
review inventory, not merely the folder names.
