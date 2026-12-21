# Develop, test and verify Forge

Use this route for an approved change or bug fix. Read
[fundamentals](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/architecture/fundamentals.md), [architecture orientation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/architecture/orientation.md) and the
applicable [development policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/architecture/development-policy.md) once per relevant
context, not every file for every task. Confirm branch, source SHA,
current issue, approved delta and test owner before editing.

## Discover a feature before installing development tools

For a read-only question, do not clone the full repository, install Python
packages, run the qualification runner or start SolidCraft just to find an
API or its tests. A human can use the existing website's API and specification
views. An agent can read the same generated relationships as ordinary files.

1. Read the active source revision's [AGENTS.md](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/AGENTS.md) and
   the applicable development policy. An agent with GitHub file access can
   read these files without a checkout.
2. Resolve `doc/dev` to an exact commit and read its
   [manifest.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/manifest.json).
   Compare `agent.source_sha` to the intended source revision and check
   the live source tip before editing. A stale record is advisory; inspect
   current authoritative files if identities differ.
3. For a known API, fetch its feature record directly, for example
   [agent/api/primitives3d/box.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/agent/api/primitives3d/box.json).
   Otherwise read the small
   [agent/index.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/agent/index.json)
   and the relevant category index. Follow the optional details record
   only if needed. Read these records from the same pinned document commit.
4. Read only the indicated source/test files. For observed results, follow
   the published [baseline index](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/agent/evidence/index.json)
   at the same documentation revision. It identifies the selected evidence
   and whether it applies directly, through validated adoption, or only
   historically. Resolve retained raw evidence paths using
   `agent.build_sha` from the projection manifest. If the baseline is
   unavailable, do not infer a result from a milestone path.
   An API relationship is not execution evidence or complete impact coverage.
5. For editing and test execution, prepare the applicable development
   environment below. Read the actual affected implementation and
   assertions; the generated reading plan is not a substitute.

The underlying records already belong to build output under
`build/dev:agent/`. The current document projection copies that same
Git subtree; it does not create another agent database. A direct file
read from either branch retrieves the same agent payload at matching
revisions. The document projection groups reader inputs and provides
their source/build identities; it avoids bulk transfer of build history.

The selective records avoid requiring a full checkout for a read-only
lookup. Their file sizes do not establish model token or monetary savings.
The measured file comparison and research limits are retained in the
[engineering record](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/changes/0395-i057-agent-discovery-costs.md);
no independent cross-agent benchmark has been completed.

This route is vendor-independent. Any agent with ordinary GitHub or
file access can follow it, subject to its permissions. Read the
canonical AGENTS.md explicitly when an agent does not load it automatically.
Do not duplicate repository policy in vendor-specific instruction files.

## Setup

Prerequisites: a clean active-root checkout, Git, Python 3.12 and a fresh
activated virtual environment (create it with python -m venv .venv, then
activate it for your shell). Docker and the pinned runtime in
[ci.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/ci.yml) are needed only for SolidCraft
integration tests and model execution.
For local development, the explicit installed-tooling route remains available
in one command:

```sh
python -m pip install -e . ./modules/common ./modules/verification ./modules/documentation ./modules/build
```

Current CI instead executes the four qualification module source roots and
installs only their declared external dependencies. The installed route above
remains useful for local feedback and historical checkouts. See the [module
instructions](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/README.md) for ownership and installation. No CAD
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
Read the [functional specification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/specifications/primitives3d/box.yml),
[verification criteria](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/verification/primitives3d/box.yml),
[public constructor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/src/cbpf/frontend/primitives3d/box.py),
[BoxIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/src/cbpf/ir/primitives3d/box.py) and
[shared dimension validation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/src/cbpf/ir/dimensions.py).
The validator is shared, so the Box test is not a complete impact proof.
The [frontend test](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/unit/frontend/test_box.py) and
[direct IR test](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/unit/ir/test_box_dimensions.py) check all
three axes independently. Measured SolidCraft geometry is a different obligation.

### Find the test file from an API change

Start with the generated [Box feature record](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/agent/api/primitives3d/box.json).
Its API ID, implementation location, specification clauses, verification
criteria and test entries identify the owning source file and function.
Read the [projection manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/manifest.json)
at the same revision and match the agent source SHA to the checkout.
The feature record contains source declarations, not executed results.

For an impact query, use a retained complete qualification evidence
directory. For example, from a prepared active checkout with S136 evidence
at `build/step0136`:

~~~sh
python -m forge_dev_tools.verification_impact --evidence build/step0136 --id primitives3d.box
python -m forge_dev_tools.verification_impact --evidence build/step0136 --id SPEC-BOX-DIMENSIONS
~~~

Use the current step and evidence directory, not an arbitrary older build.
Check the manifest source revision against the source under review.
If the evidence was adopted after a squash merge, the adoption receipt
binds the tested revision and tree to the accepted revision. Do not mix
files from separate runs.

The Box API query returns the following seven test functions in six files
on the accepted I055 baseline. The narrower dimensions query makes the
public and direct IR rejection matrices explicit (30 cases each).

| Changed behavior to review | Existing test file | Test function | Box API relationship |
| --- | --- | --- | --- |
| Public construction and dimension validation | [test_box.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/unit/frontend/test_box.py) | `test_box_intent`, `test_invalid_dimensions` | Explicit |
| Direct IR dimension validation | [test_box_dimensions.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/unit/ir/test_box_dimensions.py) | `test_invalid_dimensions` | Family-related |
| Anchor selection | [test_anchors.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/unit/frontend/test_anchors.py) | `test_all_named_anchors_and_compositions` | Family-related |
| SolidCraft command translation | [test_translation.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/unit/backend/solidcraft/test_translation.py) | `test_box_translation` | Family-related |
| Measured SolidCraft geometry | [test_adapter_box.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/integration/backend/solidcraft/test_adapter_box.py) | `test_adapter_box_geometry` | Family-related |
| Saved bottom-anchor parameter edits | [test_parametric_placement_native.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/native_legacy/test_parametric_placement_native.py) | `test_unmodified_consumer_bottom_box` | Family-related |

A new public dimension rejection belongs in the existing frontend test
file; a change to the shared dimension rule also needs direct IR coverage.
For a regression fix that restores the current specification, retain the
existing expected result and add a missing case if necessary. Only change
an expected result when an approved change alters the required behavior.
Other affected tests may need to run without any source edit.

The query also accepts an exact repository-relative implementation path
with `--source`. It cannot establish complete transitive impact through
shared validators, backend dependencies or unlinked tests. Review the
actual callers of shared code and the independent expectations; an unmapped
file is not evidence that no test is affected. The returned list is advisory
and never replaces the complete Ready qualification.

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

<a id="from-change-to-integration"></a>

### PR integration lifecycle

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
    I -- Yes --> J["Authorized /merge via owner account"]
    D --> J
    J --> K["Integrate into permanent lane"]
    K --> V{"Software change?"}
    V -- No --> T["Keep existing qualification evidence and snapshots"]
    V -- Yes --> L["Validate reusable evidence or execute qualification"]
    L --> M["Publish current evidence"]
    M --> N{"New accepted DEV milestone?"}
    N -- Yes --> O["Archive exact qualified source"]
    N -- No --> P["Keep existing snapshots"]
    M --> Q["Request independent Extended qualification"]
    T --> W["Request Pages separately after owner merge"]
    W --> U["Refresh documentation"]
    O --> U
    P --> U
```

Draft feedback is not acceptance. Ready software changes require every
configured layer. The merge policy requires a successful
`ci.yml / qualify-read-only` check for the current PR head, base and tested
merge tree. Only the authenticated owner account may issue the command.
For an approved bounded DEV change, the agent may submit `/merge` through
that account without a second approval (#1042). MAIN promotion, EXP and
conflict recovery still require a separate explicit maintainer decision.
Historical maintenance,
Pages, and Extended qualification are not substitutes for this required
check. Independent module checks must still be reviewed for the affected
scope. Read the [merge policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/architecture/development-policy.md#merge-policy--maintainer-directed-2026-12-05)
for exact authorization and freshness rules.

Markdown-only changes use branch and change-classification checks, but skip
software qualification and accepted evidence publication.

- **Owner merge:** the trusted MAIN merge policy does not dispatch CI for a
  Markdown-only merge. To publish current documentation, the owner can use
  `/history current dev` (or `main`) on an issue. This runs Pages, not CAD.
- **CI push route:** when CI receives a permanent-lane push containing only
  Markdown changes, DEV refreshes the developer reading surface and requests
  Pages; MAIN requests Pages directly.
- **Software changes:** publish current evidence only after successful
  permanent qualification or validated reuse. Stable history publication
  is separate, for a newly promoted milestone.

The diagram follows the owner-merge route. Explicit maintenance and archive
recovery are not shown. A Pages refresh can publish current controlled text
while retaining older generated test records. Read the projection's source
identity and stale flag before treating a record as current.

| Workflow | Purpose | Writes |
| --- | --- | --- |
| [ci.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/ci.yml) | Candidate checks, affected-module tests, permanent qualification, archive request | Permanent evidence and accepted archive only on trusted routes |
| [pr-follow-up.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/pr-follow-up.yml) | Start independent checks after a successful DEV PR software run | Actions dispatch only; no candidate checkout |
| [merge-policy.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/merge-policy.yml) | Owner commands, exact qualification validation, integration and temporary branch retirement | Reviewed source refs and explicit workflow requests |
| [extended-models.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/extended-models.yml) | Separately selected expensive regression tests | Extended evidence, not primary acceptance |
| [pages.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/pages.yml) | Render qualified current documentation and isolated PR previews | Documentation/site refs; no CAD execution |
| [history.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/history.yml) | Append one archived milestone to the published history | History pages only |
| [maintenance.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/maintenance.yml) | Explicit historical verification, requalification or publication; developer diagnostics | Only the requested maintenance scope |
| [branch-cleanup.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/branch-cleanup.yml) | Owner requests conservative cleanup or explicit exact-SHA retirement of individually reviewed superseded branches | Same shared released tool; preserves active and permanent refs; unique work is never retired automatically |
| [pr-claim-change.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/pr-claim-change.yml) | Control the shared PR preview slot | Preview claim administration |

### DEV PR follow-up runs

```mermaid
flowchart LR
    subgraph SW["Software run"]
        S["Requested software/model checks"] --> E["Run ends"]
    end
    E -.->|Successful and opted in| T{{"Completion trigger on MAIN"}}
    T -.-> M["Separate module test run"]
    T -.-> P["Separate Pages preview run, if relevant"]
```

The software run reports its own result and ends. The trusted completion
trigger starts the applicable independent runs; it does not wait for them.
The trigger validates the current PR head, base and tested merge revision
before dispatch. Each follow-up has separate runners, results and artifacts.
Failed software checks and Markdown-only updates do not start these runs.
Draft module tests use source imports; Ready and manual module tests use
installed packages. The existing required software check and independent
review of affected module results remain unchanged. The new route applies
to same-repository issue PRs into DEV. Stable PR and permanent publication
routes are unchanged.

### CI implementation and ownership

The existing [SCPF project configuration](https://github.com/brainboxemb/lib.py.solidcraft.forge/blob/main/ci.yml)
and its [qualified library template](https://github.com/brainboxemb/template.cad.library/tree/e9fb95cd22cb574d615d0bf9a8115c30bbac7ddf)
are the reference for separating permanent CI configuration from branch-local
build selection. The SolidCraft image, expected CLI version and repository
digest are defined together in `ci.yml` under `runtimes.solidcraft`.
The CBPF host path grants are an extension of that runtime role.
The shared [configuration reader](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/common/src/forge_dev_tools/layout.py)
retains the original format for historical snapshots. Composition cases
identify the backend role without duplicating its runtime configuration.
Validate that configuration before starting CAD, including in backend-only
feedback, and retain the actual runtime identity in `runtime.json`.
No new workflow or alternate configuration file is needed.

#### Configuration alignment with SCPF

The reference configuration is not copied without its consumers. The
following table distinguishes the current shared design from remaining
differences.

| Reference field | CBPF today and its owner |
| --- | --- |
| `schema`, `runtimes.solidcraft` | Shared configuration shape, read by [common layout](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/common/src/forge_dev_tools/layout.py); CBPF additionally records the expected repository digest and host font path policy. |
| `branches` | SCPF declares stable/development roles and temporary prefixes. CBPF's allowed integration directions and prefixes remain in the [merge policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/merge-policy/src/forge_dev_merge_policy/merge.py), with actual triggers in GitHub workflow YAML. A candidate configuration must not grant itself merge authority. |
| `generated` | SCPF declares build and Pages branch names. CBPF currently publishes `build/main`, `build/dev`, document projections and `gh-pages` through the build and Pages owners. See [evidence publication](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/publish_evidence.py) and [Pages workflow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/workflows/pages.yml). |
| `qualification.pull_requests.docs_only` | SCPF uses configured documentation prefixes; CBPF deliberately classifies Markdown-only diffs, because YAML specifications and verification definitions under docs/ are executable qualification inputs. The [classifier](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/ci/src/forge_dev_ci/classify.py) verifies the actual comparison before deciding. |
| `qualification.permanent.reuse_pr_qualification` | SCPF selects reuse branches in configuration. CBPF reuses exact Ready evidence on DEV only through trusted merge-policy binding and permanent validation. A configuration flag alone must not permit reuse. |
| `roots` | SCPF declares owner roots and output. CBPF has fixed product/module roots and a fixed build output; the current consumers include [module selection](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/ci/src/forge_dev_ci/module_selection.py), [selection](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/selection.py) and [Pages source lookup](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/pages/src/forge_dev_tools/pages/git_source.py). |
| `active_step`, `steps`, `run_strategy` | CBPF-specific qualification selection and ordering, read by the existing build owner. |

The branch, publication and root configuration migration is not complete.
A further alignment must update the existing consumers together, preserve
the default-branch trust boundary, and qualify actual branch and publication
behavior. Do not declare unused keys to make the two YAML files look alike.

Workflow YAML owns events, permissions, job dependencies and artifact
transport. Shared actions perform the same classification and qualification
entry steps for candidate and permanent jobs. Python owns the decisions
and execution so they can be exercised independently of GitHub Actions.

| Workflow or job | Implementation and responsibility |
| --- | --- |
| `ci.yml / qualify-read-only` | [Branch validation and qualification reuse](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/merge-policy/src/forge_dev_merge_policy/merge.py), [software-changes action](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/actions/software-changes/action.yml) and [qualify action](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/.github/actions/qualify/action.yml). Candidate checks have no write permission for accepted evidence. |
| Software change classification | [classify.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/ci/src/forge_dev_ci/classify.py) verifies the PR comparison and identifies Markdown-only changes; Ready always uses the complete candidate diff. |
| `module-select`, `module-tests` | [module_selection.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/ci/src/forge_dev_ci/module_selection.py) resolves affected owners and reverse dependencies; [CI workflow helpers](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/ci/src/forge_dev_ci/workflow.py) install and test each selected module. Independent jobs continue even if another fails. |
| Qualification entry | [workflow.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/workflow.py) translates workflow inputs into the existing runner arguments; [selection.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/selection.py) resolves valid scope and order. |
| Qualification execution | [runner.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/runner.py) coordinates the run; [qualification_plan.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/qualification_plan.py) defines check dependencies; [checks.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/checks.py) executes checks and captures outcomes. |
| Environments and SolidCraft execution | [qualification_environment.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/qualification_environment.py), [runtime.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/runtime.py), [model_collections.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/model_collections.py) and [native_parallel.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/native_parallel.py) prepare the required environments, collect and run independent CAD cases. |
| `qualify-and-publish` | The same qualification action, plus [publish_evidence.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/publish_evidence.py) for permanent evidence. Invalid adoption candidates fall back to fresh qualification. |
| `archive-accepted` | [archive_workflow.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/archive/src/forge_dev_tools/archive_workflow.py) verifies source and evidence identities, appends the accepted snapshot and requests history publication. |
| `publish-agent`, `request-dev-pages` | [publish_agent.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/verification/src/forge_dev_tools/publish_agent.py) refreshes the generated reading records; [CI workflow helpers](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/ci/src/forge_dev_ci/workflow.py) request Pages independently. |
| `extended-models.yml` | [extended_workflow.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/extended_workflow.py) and the existing runner handle Extended evidence separately from primary acceptance. |
| `merge-policy.yml` | [merge.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/merge-policy/src/forge_dev_merge_policy/merge.py) verifies owner, branch roles, exact checks and integration; trusted MAIN owns the actual merge route. |
| `pages.yml` | [lane_workflow.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/pages/src/forge_dev_tools/pages/lane_workflow.py) and [test_lane.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/pages/src/forge_dev_tools/pages/test_lane.py) coordinate source/evidence selection, read-only rendering and trusted publication. |
| `history.yml` | [history_update.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/pages/src/forge_dev_tools/pages/history_update.py) prepares and appends the requested accepted milestone separately. |
| `maintenance.yml` | [maintenance_workflow.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/archive/src/forge_dev_tools/maintenance_workflow.py) handles explicit historical maintenance; the build module owns developer diagnostics. |

The separation is intentional:

- Candidate jobs use read-only repository permissions because a candidate
  checkout may execute unreviewed code. Only trusted integration and
  publication jobs advance permanent refs.
- Independent module feedback has its own dependency closure. It avoids
  installing the product or starting CAD for tooling-only tests.
- Fail-fast and parallel execution are separate decisions: stop dispatching
  new dependent work after failure without serializing independent checks.
- Exact-tree adoption avoids duplicate expensive qualification only when
  evidence identity and complete test scope are proven.
- Extended regression, Pages rendering and historical maintenance have
  independent execution paths. They cannot substitute for primary acceptance
  and should not hold it up.

### Publication flow

```mermaid
flowchart TD
    Q["Permanent qualification or validated adoption"] --> E["Publish evidence to build lane"]
    E --> X["Request Extended independently"]
    E -->|DEV| A{"New accepted milestone?"}
    A -->|Yes| H["Archive verified source and request history append"]
    A -->|No| R["Keep existing archive"]
    H --> B["Refresh DEV agent records"]
    R --> B
    B --> P["Request DEV Pages"]
    E -->|MAIN| S["Request MAIN Pages"]
    P --> D["Generate document projection from pinned inputs"]
    S --> D
    D --> V["Trusted publish document lane"]
    V --> L["Read-only render and validate static HTML"]
    L --> W["Trusted publish selected website lane"]
```

The DEV Pages request waits for the agent producer to settle but a failed
agent refresh does not block publication after successful software
qualification. A Markdown-only owner merge can request Pages without
requalifying CAD. The website may show older generated evidence; the
projection records its source identity and stale state. The TEST preview
has a separate claim and candidate identity. See the [site instructions](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/site/README.md)
for exact publication and recovery procedures.

### Qualification execution

```mermaid
flowchart TD
    A["ci.yml: step and required layers"] --> B["Build module resolves check plan"]
    R["build.yml: optional draft-only selection"] -.-> B
    S["tests/qualification.yml: primary / Extended / retired"] --> B
    B --> C["Lint, format, API and architecture checks"]
    B --> D["Prepare development environment and run unit tests"]
    B --> E["Clean installation and source integration"]
    C --> F{"All selected prerequisite checks pass?"}
    D --> F
    E --> F
    F -- No --> X["Record failure; do not start SolidCraft"]
    F -- Yes --> G["Verify pinned runtime from ci.yml"]
    G --> H["Collect and select SolidCraft integration cases"]
    H --> I["Primary workers execute independent cases"]
    I --> J["Collect JUnit, measured geometry and command traces"]
    J --> K["Check composition and documentation evidence"]
    K --> L["Manifest: exact revision, scope and outcomes"]
    X --> L
```

This diagram groups checks by dependency, not by a rigid serial schedule.
The [qualification plan](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/modules/build/src/forge_dev_tools/qualification_plan.py)
defines the exact prerequisites and overlap. The runner records that plan
and every actual check result. Source-only runs do not initialize SolidCraft.
Full hosted primary runs normally use four workers; focused path requests
and Extended use one. The worker count does not define coverage.

Independent infrastructure module tests are selected from the complete PR
diff and declared dependencies. They run in their own environments in
parallel with primary feedback, not in place of it.

| Input | Meaning |
| --- | --- |
| [ci.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/ci.yml) | Active milestone, required layers, execution priority and pinned runtime roles |
| [build.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/build.yml) | Explicit temporary-branch feedback request; ignored for Ready/permanent acceptance |
| [qualification.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/qualification.yml) | Complete, disjoint SolidCraft integration module scopes |
| [composition.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/tests/composition.yml) | Required operation-composition observations |
| [Test architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/architecture/testing.md) | Test ownership and acceptance expectations |
| [Traceability](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/architecture/traceability.md) | How specification, test and observed result are connected |

### Publication and evidence reuse

Pages reads existing evidence; rendering a page does not execute a CAD model.
Only a deliberate accepted milestone or explicit recovery creates an archive.
Ordinary archiving does not reconstruct research steps or chain history
requests.

| Reuse route | When reuse is allowed | Evidence |
| --- | --- | --- |
| Draft to Ready | Complete qualification already passed for the same PR, head, base and tested tree | Original run and current validation receipt |
| Ready to integrated DEV | Fresh, complete Ready execution followed by an ordinary same-repository issue-to-DEV squash with unchanged active milestone | Original qualification files plus `adoption.json` |

Both routes check the original run and artifact digest, full check and test
inventory, installed interpreter environments and SolidCraft runtime.
A missing, incomplete, failed or mismatched candidate requires a fresh
qualification. A focused draft result is never full acceptance evidence.

Permanent reuse additionally verifies the exact Git tree
and parent identity and permits only the proven workflow revision transition.
It is not available for snapshot acceptance, promotion, direct pushes,
resolved merges or chained reuse. The trusted MAIN merge policy must supply
the verified binding and the Pages renderer must support the receipt; a
DEV-only implementation is not sufficient. Changed kernel, packages or
runtime require fresh qualification. Original step files and execution
identities remain unchanged.

**Read the two source identities separately.** The original manifest identifies
the revision that actually ran the tests. The adoption receipt identifies
the integrated revision to which that evidence applies. Do not rewrite the
original result or report validation duration as a full test run.

For a measured example, one [Ready run](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48393512897)
executed 2,934 tests in 232.213 seconds. Its [permanent validation](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48394568150)
accepted the identical tree in 27.967 seconds with zero test executions.
This compares two different operations, not a before/after runner benchmark.
The [original manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/manifest.json)
and [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/adoption.json)
retain their distinct identities.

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
generation and API contract tests run at the docs priority, before SolidCraft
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
not the exploratory override. Full SolidCraft test batches use the existing
parallel workers regardless of failure strategy.
Independent clean-environment setup, installation and modern tooling checks
also overlap under either strategy. Fail-fast stops dispatching after an
observed failure; already dispatched independent commands finish and retain
their actual results. Continue-on-error runs independent checks and blocks
unmet dependencies. SolidCraft execution still waits for the required source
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
ci.yml. Extended and retired test ownership remains in `tests/qualification.yml`;
retired tests do not qualify. Accepted historical group requests retain
their original meaning.

### Source-only documentation check

```sh
python -m forge_dev_tools --layer docs
```

Expected: source contract generation passes without SolidCraft. The
static layer separately runs active API-contract tests. This does not
validate measured SolidCraft geometry.

### Verify and review

```sh
python -m forge_dev_tools --active-step
```

Full local qualification includes SolidCraft integration tests and requires
Docker with the configured runtime available. The final acceptance authority is
the exact-head/current-base CI and owner-authorized merge policy, not a
local pass. An unavailable runtime prevents verification of SolidCraft geometry.

Done means the approved delta and non-scope are reflected in the diff,
relevant existing tests and any new independent regression pass, required
documentation agrees, applicable cheap and full gates pass, and the
evidence identifies the source, runtime and execution scope. Report
unknown impacts and unexecuted checks. Do not merge until the applicable
[development policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/architecture/development-policy.md) permits it.

## Experiment and inspect a model without CAD

Run a trusted local model through the existing public CLI:

```sh
python -m cbpf examples/parametric_bottom_box/model.py --error-format json
```

Standard output is neutral model IR JSON; structured diagnostics use
standard error and a nonzero exit code. This verifies authoring/intent,
not measured SolidCraft geometry. Inspect dimensions, parameter dependencies,
anchor and root identity before starting the runtime. Never execute an untrusted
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
and source integration tests first; SolidCraft is not needed to prove
Python import resolution.

## Probe an arbitrary trusted model

Use the existing model CLI for a quick IR-only read. To retain exact input,
IR and exploratory diagnostics in a new directory, run:

```sh
python -m forge_dev_tools.model_probe examples/parametric_bottom_box/model.py --out build/developer/box-intent
```

For SolidCraft execution and independent measurement, use the same probe with
the configured runtime (Docker required):

```sh
python -m forge_dev_tools.model_probe examples/parametric_bottom_box/model.py --out build/developer/box-probe --native --save --screenshot
```

Read probe.json first: mode, result, stage, source and model identity, actual
runtime launches and artifact digests. ir.json is authored intent;
execution.json identifies observed execution; measurements.json reports
measured SolidCraft geometry. Start with trace-index.json for actual tool
names, commands, small argument objects, response positions and error previews. It indexes
session.json (the complete protocol trace) without duplicating screenshots or
large payloads. Reply presence does not establish geometric success.
SolidCraft stderr and error.log/diagnostic.json explain failures when available. The optional design and image are in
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
runtime, then uses the existing SolidCraft test fixture and records the
actual execution and trace. Inspect reproduction.json, case.log,
tests/backend.xml, runtime.json, the listed trace-index files and their raw
artifact paths. The
result remains exploratory even if clean and passed. A dirty checkout
is allowed but marked; no SolidCraft test pass is claimed without an observed
CLI launch. This targeted diagnostic is separate from full qualification.

## Other task entry points

These entry points use the existing authorities and direct development commands. The SolidCraft reproduction route is a targeted diagnostic, not acceptance qualification.

| Task | Start with | Completion / limit |
| --- | --- | --- |
| Add feature | Modeling guide, architecture, approved change and public contract | Design approval, independent test and qualification |
| Internal refactor | Architecture owner, current callers and affected tests | Preserve public behavior; no new contract IDs by default |
| Experiment / probe | Trusted model and model-probe command above | Inspect intent, commands and measurement; not acceptance |
| Add or modify test | [Test architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8232f98f104b6b650027e090c28d8ecc22ec2d96/docs/dhf/architecture/testing.md) and existing test source | Independent expectation, correct owner, targeted proof |
| Debug SolidCraft failure | Exact test node, matching report and available trace | Use the exact SolidCraft reproduction route above; inspect report and trace |
| Verify or review | Approved delta, exact diff and evidence | Apply completion rules above; distinguish historical evidence |

### Published baseline versus current source

1. Open the [DEV projection manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/manifest.json)
   and the [developer index](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/agent/index.json)
   at the same documentation revision. Check the source SHA and stale flag
   against the source under review.
2. Follow the relevant API or test record. Source records describe the
   intended behavior and declared tests; they are not observed results.
3. For observed results, open [agent/evidence/index.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/agent/evidence/index.json).
   For a known TEST ID, use `agent/evidence/tests/<TEST-ID lowercase>.json`
   on the same documentation revision. Prefix indexes are only for discovery.
4. Follow the report or trace path from the record at the exact
   `agent.build_sha` named by the projection manifest. Raw evidence paths
   are relative to that build revision, not the documentation branch.

| Evidence relationship | Interpretation |
| --- | --- |
| Execution matches source | Tests ran on the source under review |
| Adopted source | Original execution applies to a different accepted revision through a validated adoption receipt |
| Stale or different source without validated adoption | Historical evidence only; inspect current source or run the relevant test |

Do not load the complete generated site data. Source-only previews do not
contain observed evidence. If a trace is absent, use the SolidCraft
reproduction command above; do not reconstruct an observation from a test
declaration.

## Scoped installed fonts (SolidCraft 0.57.0)

The Linux MCP file scope in 0.57.0 can reject an installed font name
when the font directory is outside the model workspace. A trusted host
may explicitly set `CBPF_SOLIDCRAFT_ALLOWED_PATHS` to a platform
path-separated list of SolidCraft runtime directories before constructing
the process connector. These become SolidCraft CLI `--allow-path` arguments;
they grant general file access within the supplied roots, not a
font-only permission. Leave unset by default; grant only deliberately
approved roots. For the managed, non-root Linux Docker image the
qualification pin explicitly allows `/usr/share/fonts`. Do not use
`--allow-any-path` or change the authored font or geometry to hide
the regression. Embedded/remote connectors own their own policy.
