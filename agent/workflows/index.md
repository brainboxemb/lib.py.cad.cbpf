# Develop, test and verify Forge

Use this route for an approved change or bug fix. Read
[fundamentals](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/docs/dhf/architecture/fundamentals.md), [architecture orientation](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/docs/dhf/architecture/orientation.md) and the
applicable [development policy](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/docs/dhf/architecture/development-policy.md) once per relevant
context, not every file for every task. Confirm branch, source SHA,
current issue, approved delta and test owner before editing.

## Setup

Prerequisites: a clean active-root checkout, Git, Python 3.12 and a fresh
activated virtual environment (create it with python -m venv .venv, then
activate it for your shell). Docker and the pinned runtime in
[runtime.yml](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/runtime.yml) are needed only for native execution.
Install the existing product and tooling distributions in one command:

```sh
python -m pip install -e . ./modules/common ./modules/verification ./modules/documentation ./modules/build ./modules/archive ./modules/pages
```

This is the existing package closure from [modules](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/modules/README.md)
plus an editable product install for quick feedback. No native CAD is
started. An install error means setup is not complete.

## Modify or fix a feature — first executable route

1. Reproduce the reported behavior and read the intended contract.
   For a public feature, use its generated feature JSON (for Box,
   api/primitives3d/box.json). For an internal change, start from the
   architecture owner and source diff instead.
2. Identify independent expected behavior, tests, affected shared
   dependencies and non-scope. Record the approved change; escalate a
   public contract/architecture change or unresolved contradiction.
3. Select the narrowest reliable feedback; edit the owning source,
   not generated context or historical evidence.
4. Re-run the same feedback, then verify the affected layers and review
   the complete diff.

### Example: invalid Box dimensions

Box rejects non-finite, zero, negative and otherwise unsupported input
at both public construction and direct neutral BoxIR construction.
Read the [functional specification](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/docs/dhf/specifications/primitives3d/box.yml),
[verification criteria](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/docs/dhf/verification/primitives3d/box.yml),
[public constructor](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/src/forge/frontend/primitives3d/box.py),
[BoxIR](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/src/forge/ir/primitives3d/box.py) and
[shared dimension validation](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/src/forge/ir/dimensions.py).
The validator is shared, so the Box test is not a complete impact proof.
The [existing unit test](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/tests/unit/test_box.py) checks all
three axes at both boundaries. Native geometry is a different obligation.

### Targeted feedback

In the prepared environment, run the exact module:

```sh
python -m pytest -q tests/unit/test_box.py
```

Expect passing cases for the literal intent and rejection matrix.
For a regression, observe the failure before repair and the same test
passing afterward. Do not change the expected result to make CI green.

### Cheap layer checks

```sh
python -m forge_dev_tools --layer static --layer unit --run-strategy fail-fast
```

Run from a named branch; for a detached checkout pass --branch with the
selected worktrack explicitly. The existing runner selects the active root
step from ci.yml, creates
isolated package environments and records the actual check results.
Use its logs and JUnit reports under build/<step>/ for diagnosis.
It replaces that local step directory; retain diagnostics separately
before another invocation. A focused pass is exploratory feedback.

### Source-only documentation check

```sh
python -m forge_dev_tools --layer docs
```

Expected: source contract generation passes without SolidCraft. The
static layer separately runs active API-contract tests. This is not a
native evidence validation.

### Verify and review

```sh
python -m forge_dev_tools --active-step
```

Full local qualification includes native execution and requires Docker
with the configured runtime available. The final acceptance authority is
the exact-head/current-base CI and owner-authorized merge policy, not a
local pass. An unavailable runtime is a blocker for native claims.

Done means the approved delta and non-scope are reflected in the diff,
relevant existing tests and any new independent regression pass, required
documentation agrees, applicable cheap and full gates pass, and the
evidence identifies the source, runtime and execution scope. Report
unknown impacts and unexecuted checks. Do not merge until the applicable
[development policy](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/docs/dhf/architecture/development-policy.md) permits it.

## Experiment and inspect a model without CAD

Run a trusted local model through the existing public CLI:

```sh
python -m forge examples/parametric_bottom_box/model.py --error-format json
```

Standard output is neutral model IR JSON; structured diagnostics use
standard error and a nonzero exit code. This verifies authoring/intent,
not native geometry. Inspect dimensions, parameter dependencies, anchor
and root identity before starting the runtime. Never execute an untrusted
Python model as part of this workflow.

## Reproduce one native test

After setup, with Docker available, select an exact node from the
generated test record or a matching JUnit report:

```sh
python -m forge_dev_tools.native_case tests/integration/backend/solidcraft/test_adapter_box.py::test_adapter_box_geometry --out build/developer/native-box
```

Use a new output directory for each run. Quote node IDs with brackets
for parameterized cases; the runner refuses expanded selections,
unmapped/retired tests and existing output. It verifies the configured
runtime, then uses the existing native test fixture and records the
actual execution and trace. Inspect reproduction.json, case.log,
tests/backend.xml, runtime.json and any listed artifact paths. The
result remains exploratory even if clean and passed. A dirty checkout
is allowed but marked; no native pass is claimed without an observed
CLI launch. This pilot is separate from full qualification.

## Other task entry points

These use the existing authorities; the modify/fix and native reproduction routes above are
the operational pilot. The others are not yet independently demonstrated.

| Task | Start with | Completion / limit |
| --- | --- | --- |
| Add feature | Modeling guide, architecture, approved change and public contract | Design approval, independent test and qualification |
| Internal refactor | Architecture owner, current callers and affected tests | Preserve public behavior; no new contract IDs by default |
| Experiment / probe | Existing example, runtime config, test architecture | Isolated exploratory result; not acceptance |
| Add or modify test | [Test architecture](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/283731911b87f2e8480f443944c94989ed3fe18c/docs/dhf/architecture/testing.md) and existing test source | Independent expectation, correct owner, targeted proof |
| Debug native failure | Exact test node, matching report and available trace | Use the exact native reproduction route above; inspect report and trace |
| Verify or review | Approved delta, exact diff and evidence | Apply completion rules above; distinguish historical evidence |

For generated reference and case lookup, open agent/index.json on
build/dev and check its source SHA. For stale context, read the current
source directly. Do not load the complete generated site data.
