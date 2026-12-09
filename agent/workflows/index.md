# Develop, test and verify Forge

Use this route for an approved change or bug fix. Read
[fundamentals](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/architecture/fundamentals.md), [architecture orientation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/architecture/orientation.md) and the
applicable [development policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/architecture/development-policy.md) once per relevant
context, not every file for every task. Confirm branch, source SHA,
current issue, approved delta and test owner before editing.

## Setup

Prerequisites: a clean active-root checkout, Git, Python 3.12 and a fresh
activated virtual environment (create it with python -m venv .venv, then
activate it for your shell). Docker and the pinned runtime in
[runtime.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/runtime.yml) are needed only for native execution.
For local development, the explicit installed-tooling route remains available
in one command:

```sh
python -m pip install -e . ./modules/common ./modules/verification ./modules/documentation ./modules/build
```

Current CI instead executes the four qualification module source roots and
installs only their declared external dependencies. The installed route above
remains useful for local feedback and historical checkouts. See the [module
instructions](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/modules/README.md) for ownership and installation. No CAD
runtime is started. An install error means setup is not complete.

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
Read the [functional specification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/specifications/primitives3d/box.yml),
[verification criteria](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/verification/primitives3d/box.yml),
[public constructor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/src/cbpf/frontend/primitives3d/box.py),
[BoxIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/src/cbpf/ir/primitives3d/box.py) and
[shared dimension validation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/src/cbpf/ir/dimensions.py).
The validator is shared, so the Box test is not a complete impact proof.
The [frontend test](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/frontend/test_box.py) and
[direct IR test](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/ir/test_box_dimensions.py) check all
three axes independently. Measured SolidCraft geometry is a different obligation.

### Targeted feedback

In the prepared environment, run the exact module:

```sh
python -m pytest -q tests/unit/frontend/test_box.py tests/unit/ir/test_box_dimensions.py
```

Expect passing cases for the literal intent and rejection matrix.
For a regression, observe the failure before repair and the same test
passing afterward. Do not change the expected result to make CI green.

## Continuous integration (CI)

The workflow files define when work runs and which permissions it receives.
The Python modules define the work itself. The current development lane is
DEV; MAIN contains the reviewed stable source and the trusted merge and
publication entry points. A pull request cannot publish accepted evidence.

### From change to integration

```mermaid
flowchart TD
    A["Open or update pull request"] --> B["Validate branch roles and classify complete change"]
    B --> C{"Software or executable contract changed?"}
    C -- No --> D["Required classification check"]
    C -- Yes --> E{"Draft?"}
    E -- Yes --> F["Source checks or explicit focused request"]
    E -- No --> G["Complete active qualification"]
    F --> H["Mark Ready"]
    H --> B
    G --> I{"Current head, base and tested tree pass?"}
    I -- No --> A
    I -- Yes --> J["Owner /merge"]
    D --> J
    J --> K["Integrate into permanent lane"]
    K --> L["Revalidate or execute qualification"]
    L --> M["Publish current evidence"]
    M --> N{"New accepted milestone?"}
    N -- Yes --> O["Archive exact source and publish history"]
    N -- No --> P["No new snapshot"]
    M --> Q["Request independent Extended and Pages work"]
```

Draft feedback is not acceptance. Ready software changes require every
configured layer. The merge policy requires a successful
`ci.yml / qualify-read-only` check for the current PR head, base and tested
merge tree. Only the owner may request integration. Historical maintenance,
Pages, and Extended qualification are not substitutes for this required
check. Independent module checks must still be reviewed for the affected
scope. Read the [merge policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/architecture/development-policy.md#merge-policy--maintainer-directed-2026-12-05)
for exact authorization and freshness rules.

| Workflow | Purpose | Writes |
| --- | --- | --- |
| [ci.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/.github/workflows/ci.yml) | Candidate checks, affected-module tests, permanent qualification, archive request | Permanent evidence and accepted archive only on trusted routes |
| [merge-policy.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/.github/workflows/merge-policy.yml) | Owner commands, exact qualification validation, integration and temporary branch retirement | Reviewed source refs and explicit workflow requests |
| [extended-models.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/.github/workflows/extended-models.yml) | Separately selected expensive regression tests | Extended evidence, not primary acceptance |
| [pages.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/.github/workflows/pages.yml) | Render qualified current documentation and isolated PR previews | Documentation/site refs; no CAD execution |
| [history.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/.github/workflows/history.yml) | Append one archived milestone to the published history | History pages only |
| [maintenance.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/.github/workflows/maintenance.yml) | Explicit historical verification, requalification or publication; developer diagnostics | Only the requested maintenance scope |
| [branch-cleanup.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/.github/workflows/branch-cleanup.yml) | Owner requests conservative cleanup or explicit exact-SHA retirement of individually reviewed superseded branches | Same shared released tool; preserves active and permanent refs; unique work is never retired automatically |
| [pr-claim-change.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/.github/workflows/pr-claim-change.yml) | Control the shared PR preview slot | Preview claim administration |

### Qualification execution

```mermaid
flowchart TD
    A["ci.yml: step and required layers"] --> B["Build module resolves check plan"]
    R["build.yml: optional draft-only selection"] -.-> B
    S["qualification.yml: primary / Extended / retired"] --> B
    B --> C["Lint, format, API and architecture checks"]
    B --> D["Prepare development environment and run unit tests"]
    B --> E["Clean installation and source integration"]
    C --> F{"All selected prerequisite checks pass?"}
    D --> F
    E --> F
    F -- No --> X["Record failure; do not start SolidCraft"]
    F -- Yes --> G["Verify pinned runtime from runtime.yml"]
    G --> H["Collect and select SolidCraft integration cases"]
    H --> I["Primary workers execute independent cases"]
    I --> J["Collect JUnit, measured geometry and command traces"]
    J --> K["Check composition and documentation evidence"]
    K --> L["Manifest: exact revision, scope and outcomes"]
    X --> L
```

This diagram groups checks by dependency, not by a rigid serial schedule.
The [qualification plan](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/modules/build/src/forge_dev_tools/qualification_plan.py)
defines the exact prerequisites and overlap. The runner records that plan
and every actual check result. Source-only runs do not initialize SolidCraft.
Full hosted primary runs normally use four workers; focused path requests
and Extended use one. The worker count does not define coverage.

Independent infrastructure module tests are selected from the complete PR
diff and declared dependencies. They run in their own environments in
parallel with primary feedback, not in place of it.

| Input | Meaning |
| --- | --- |
| [ci.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/ci.yml) | Active milestone, required layers and execution priority |
| [build.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/build.yml) | Explicit temporary-branch feedback request; ignored for Ready/permanent acceptance |
| [qualification.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/qualification.yml) | Complete, disjoint SolidCraft integration module scopes |
| [runtime.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/runtime.yml) | Pinned CAD runtime |
| [composition.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/composition.yml) | Required operation-composition observations |
| [Test architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/architecture/testing.md) | Test ownership and acceptance expectations |
| [Traceability](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/architecture/traceability.md) | How specification, test and observed result are connected |

**Publication is downstream of qualification.** Current evidence identifies
the source, runtime and case outcomes. Archive acceptance only occurs for
a deliberate milestone transition or explicit recovery, not every ordinary
merge. Pages reads qualified evidence; historical maintenance is explicit.
Neither repeats model execution just to render a page. Completed archive recovery is historical evidence; ordinary archiving does not reconstruct past research steps or chain history dispatches.

**Evidence reuse.** On an unchanged draft-to-ready transition, existing
complete trusted qualification may be reused after verifying the exact
PR/head/base, tested source/tree, prior run and artifact digest, full
check/inventory coverage, current installed environment and native runtime.
A missing, incomplete, failed or mismatched candidate falls back to actual
qualification. A light or targeted pass is not full acceptance evidence.
An administrative status change alone does not require rerunning identical
qualified tests. The receipt records the original run and current validation.
**Permanent evidence adoption (I004, Change 0323).** The initial supported
route is a fresh, complete Ready execution followed by an ordinary
same-repository issue-to-DEV squash with unchanged active milestone.
The trusted default-branch merge policy retains an optional binding
from the actual primary run and artifact to the verified accepted commit.
The existing permanent dispatch passes that binding to the existing runner.
A successful adoption revalidates exact Git tree and parent identity,
original artifact contents and full check plan, actual installed interpreter
environments and native runtime. Only the specifically proven workflow SHA
transition is allowed; changed kernel, packages or runtime require a fresh
qualification. The current published step includes adoption.json; original
observations retain their execution SHA and bytes. Readers distinguish
adopted applicability from actual execution and stale evidence. No snapshot
acceptance, promotion, direct push, resolved merge or chained reuse is
eligible in this first scope. Failure to obtain or validate the binding
falls back to fresh qualification; no new workflow or weaker gate.

Deployment requires the reviewed MAIN policy and current Pages renderer
to support this contract. A DEV-only implementation must not be reported
as live adoption. Original summary and all original step files are retained
in the qualification artifact; durable current publication preserves the
original step files plus the explicit adoption receipt.

### Qualification order

On the active root, the layer list in ci.yml is both the default
selection and the priority of independent checks. A valid branch-owned
build.yml or explicit focused request can select and prioritize a
different subset. Ready and permanent qualification use ci.yml. For example:

```yaml
steps:
  step0128: [static, unit, docs, integration, backend]
```

The runner places required setup before its consumers. When static
leads, lint and format run before installation. Source documentation
generation and API contract tests run at the docs priority, before native
runtime preparation. Observed documentation generation and validation
remain after the selected evidence producers. Backend must follow all
other selected layers; a backend-only exploratory request is valid.
Independent checks may overlap, so priority is not a completion-order
guarantee. A full automatic draft can serve Ready only when its ordered
selection matches the complete configured acceptance plan. The recorded
check_plan and job summary show the resolved check order and prerequisites.
Historic snapshot execution is unchanged.

### Cheap layer checks

An ordinary draft PR needs no branch-local `build.yml`. A temporary branch
may explicitly request additional layers; inherited requests are ignored
only when proven to be unchanged from the base. Invalid or unproven
temporary-branch requests fail closed. Ready acceptance uses `ci.yml`,
not the exploratory override. Full batch native runs use the existing
parallel workers regardless of failure strategy.
Independent clean-environment setup, installation and modern tooling checks
also overlap under either strategy. Fail-fast stops dispatching after an
observed failure; already dispatched independent commands finish and retain
their actual results. Continue-on-error runs independent checks and blocks
unmet dependencies. Native execution still waits for the required source
checks to pass.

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

### Select SolidCraft tests directly

Use a branch-owned build.yml to request particular test files or directories
relative to `tests/`. For example, with the current milestone substituted:

~~~yaml
schema: 1
branch: issue/734-step0132-test-paths
steps: [step0132]
layers: [backend]
library_tests:
  - integration/backend/solidcraft/test_adapter_box.py
~~~

Run the existing qualification command with `--focus` on that branch,
or open a draft PR. The list selects eligible primary tests in the
backend layer; any selected source layers remain complete. An unknown
path, a file with no eligible cases, or an out-of-scope request fails.
Directory matches are deduplicated. No additional smoke tests are
automatically added to a path request. The runner records all collected,
selected and omitted case identities. Use `library_tests: all` or omit
the key for the complete selected layers. No separate model group file
is required for the active source.

This is developer feedback, not qualification: Ready and permanent
runs ignore the draft subset and execute the complete primary scope in
ci.yml. Extended and retired test ownership remains in qualification.yml;
retired tests do not qualify. Accepted historical group requests retain
their original meaning.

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
[development policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/architecture/development-policy.md) permits it.

## Experiment and inspect a model without CAD

Run a trusted local model through the existing public CLI:

```sh
python -m cbpf examples/parametric_bottom_box/model.py --error-format json
```

Standard output is neutral model IR JSON; structured diagnostics use
standard error and a nonzero exit code. This verifies authoring/intent,
not native geometry. Inspect dimensions, parameter dependencies, anchor
and root identity before starting the runtime. Never execute an untrusted
Python model as part of this workflow.

## Load reusable model files

Use the host Forge import directory configuration rather than editing
PYTHONPATH or introducing packages for a flat model library:

~~~sh
python -m cbpf models/assemblies/hub75-display2/cbpf/model.py --import-path "models/**/cbpf"
~~~

The model must use the actual reusable module filenames. The corresponding
Python API is `Forge.set_import_paths([...])` before `load_model` or
`load_file_model`. For loader-only changes, use the existing unit loader
and source integration tests first; native CAD is not needed to prove
Python import resolution.

## Probe an arbitrary trusted model

Use the existing model CLI for a quick IR-only read. To retain exact input,
IR and exploratory diagnostics in a new directory, run:

```sh
python -m forge_dev_tools.model_probe examples/parametric_bottom_box/model.py --out build/developer/box-intent
```

For native execution and independent measurement, use the same probe with
the configured runtime (Docker required):

```sh
python -m forge_dev_tools.model_probe examples/parametric_bottom_box/model.py --out build/developer/box-probe --native --save --screenshot
```

Read probe.json first: mode, result, stage, source and model identity, actual
runtime launches and artifact digests. ir.json is authored intent;
execution.json identifies observed execution; measurements.json reports
native geometry. Start with trace-index.json for actual tool names, commands,
small argument objects, response positions and error previews. It indexes
session.json (the complete protocol trace) without duplicating screenshots or
large payloads. Reply presence does not establish geometric success. Native stderr and error.log/diagnostic.json
explain failures when available. The optional design and image are in
examples/model/model.sc and model.png. Omit --save and --screenshot if not
needed. Source-only runs never start CAD, and an invalid model fails before
runtime setup. Each run uses a new evidence directory; trusted Python is
not sandboxed. Model bytes are retained, but dirty imports are not a full
reproducibility closure. Completed means the requested observation
succeeded, not that any specification is verified. For a regression,
record independent expected values in a test and use the exact test route.

## Reproduce one SolidCraft test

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
tests/backend.xml, runtime.json, the listed trace-index files and their raw
artifact paths. The
result remains exploratory even if clean and passed. A dirty checkout
is allowed but marked; no native pass is claimed without an observed
CLI launch. This pilot is separate from full qualification.

## Other task entry points

These use the existing authorities; the modify/fix and SolidCraft reproduction routes above are
the operational pilot. The others are not yet independently demonstrated.

| Task | Start with | Completion / limit |
| --- | --- | --- |
| Add feature | Modeling guide, architecture, approved change and public contract | Design approval, independent test and qualification |
| Internal refactor | Architecture owner, current callers and affected tests | Preserve public behavior; no new contract IDs by default |
| Experiment / probe | Trusted model and model-probe command above | Inspect intent, commands and measurement; not acceptance |
| Add or modify test | [Test architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/docs/dhf/architecture/testing.md) and existing test source | Independent expectation, correct owner, targeted proof |
| Debug SolidCraft failure | Exact test node, matching report and available trace | Use the exact SolidCraft reproduction route above; inspect report and trace |
| Verify or review | Approved delta, exact diff and evidence | Apply completion rules above; distinguish historical evidence |

For generated reference and case lookup, open agent/index.json on
build/dev and check its source SHA. For stale context, read the current
source directly. Do not load the complete generated site data.

### Published baseline versus current source

On the permanent build branch, agent/index.json links evidence/index.json
when baseline navigation has been generated. For a known TEST ID, open
`evidence/tests/<TEST-ID lowercase>.json` directly; prefix indexes are
only for discovery. Read the selected record and
the indicated report or trace in the same pinned build revision. The source
SHA in a baseline record belongs to the actual historical execution, not
the current developer context. An absent trace is not reconstructed; use
the SolidCraft reproduction command for fresh evidence. Source-only previews
do not contain observed evidence. A baseline from another revision is not
a current pass, even when only documentation or tooling changed.

## Scoped installed fonts (SolidCraft 0.57.0)

The Linux MCP file scope in 0.57.0 can reject an installed font name
when the font directory is outside the model workspace. A trusted host
may explicitly set `CBPF_SOLIDCRAFT_ALLOWED_PATHS` to a platform
path-separated list of native-runtime directories before constructing
the process connector. These become native `--allow-path` arguments;
they grant general file access within the supplied roots, not a
font-only permission. Leave unset by default; grant only deliberately
approved roots. For the managed, non-root Linux Docker image the
qualification pin explicitly allows `/usr/share/fonts`. Do not use
`--allow-any-path` or change the authored font or geometry to hide
the regression. Embedded/remote connectors own their own policy.
