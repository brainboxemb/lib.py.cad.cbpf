# Pages module

Pages produces documentation and static websites from controlled source
and retained qualification evidence. It does not execute models, select
CAD test cases, grant merge authority, or establish new product behavior.

See the [documentation architecture](../../docs/dhf/architecture/documentation.md)
for source ownership and the [site instructions](../../site/README.md)
for rendering and recovery commands. This file owns the internal module
organization, not the public reader presentation or repository-wide CI
policy.

## Current inventory

Audit baseline: DEV `7b1ae1c4` (2026-12-10, #910). The module contains
35 Python source files (34 under `forge_dev_tools/pages` and
`forge_dev_tools/pr_output.py`), 348,419 source bytes, and 36 Python
test files (358,036 bytes). The inventory includes command entrypoints
and the package initializer. Its four declared dependencies are common,
documentation, verification and archive.

The following groups describe current responsibilities, not directories
that already exist. Names in the table are relative to
`src/forge_dev_tools/pages` unless stated otherwise.

| Responsibility | Existing files | Inputs and output |
| --- | --- | --- |
| Source and evidence access | `git_source.py`, `evidence_fetch.py`, `prepare_checkout.py` | Read exact Git revisions and fetch only required blobs and refs; no source or output publication. |
| Content generation | `generator.py`, `api_pages.py`, `specification_pages.py`, `markdown.py`, `site_data.py`, `test_reports.py` | Turn controlled source, normalized definitions and selected observations into reader Markdown and data. |
| Projection and composition | `doc_projection.py`, `doc_compose.py`, `specification_preview.py` | Stage selected documents/data or compose pinned document trees for rendering. |
| Hugo rendering | `site_build.py` | Run current/history Hugo projects against staged inputs and check the output boundary. |
| Trusted publication | `doc_publish.py`, `publish.py`, `git_snapshot.py` | Validate input identity, stage data/static trees and advance refs with freshness checks and exact leases. |
| History | `history_bootstrap.py`, `history_projection.py`, `history_render.py`, `history_publish.py`, `history_update.py`, `history_verify.py` | Bootstrap the index, project/render one accepted step, append without rewriting existing steps, and verify. |
| Reader verification | `chapter_audit.py`, `reader_audit.py`, `link_audit.py`, `family_compatibility.py`, `family_reference.py` | Compare rendered output to source/evidence and verify links, routes and compatibility. |
| Workflow integration | `lane_workflow.py`, `preview_workflow.py`, `test_lane.py`, `claim_notification.py`, `hosting.py`, `../pr_output.py` | Translate Actions inputs, resolve claims and collect matching run evidence, drive the selected pipeline and request hosting refresh. |
| Package and legacy CLI | `__init__.py`, `__main__.py` | Package identity and the combined generator entrypoint. |

Several files span the boundaries in this table. In particular,
`generator.py` (about 1,200 lines) selects source/evidence, interprets
qualification and builds content; it is not just a page writer.
`test_lane.py` contains both the read-only producer and the trusted
publisher. `pr_output.py` contains shared claim/evidence operations and
an older combined projection/publication path. `history_update.py`
is itself a workflow adapter. `site_build.py` runs Hugo and validates
its outputs. The historical combined renderer remains a supported
read-only comparison path until its callers are reviewed.

## Actual execution boundaries

The workflow files own scheduling, checkouts, job dependencies and
permissions. The Python entrypoints own the implementation. Do not
move Pages-specific scheduling into generic CI merely because a function
is invoked by a workflow.

| Workflow | Read-only stages | Trusted write stage |
| --- | --- | --- |
| `pages.yml`, PR | `preview_workflow templates/family/target`; independent browser job | None |
| `pages.yml`, main/dev | `lane_workflow generate`; `lane_workflow render` using the pinned source | `lane_workflow publish-documents/publish` from trusted MAIN |
| `pages.yml`, TEST | `test_lane prepare` on MAIN; trusted driver invokes `test_lane render` against exact selected source | `test_lane publish` on MAIN; data and static HTML only |
| `pages.yml`, claim | `claim_notification`, `test_lane wake` on MAIN | Actions dispatch only; no candidate execution |
| `history.yml` | `history_update prepare`, `history_verify` | `history_update publish/bootstrap` on trusted source |

`pr-claim-change.yml` only notifies; it does not generate pages.
`ci.yml` qualifies and delivers evidence; Pages consumes the result
independently. `site/tests` owns the actual Chromium checks.

MAIN is the trusted workflow owner. Some entrypoints are invoked
through an exact selected source checkout or an explicitly copied
trusted driver. A source rename can therefore break the existing
MAIN-to-DEV execution path even if the new checkout's unit tests pass.
Preserve those interfaces until a coordinated promotion proves the
replacement. Do not put read-only rendering or candidate code into a
write job to simplify a refactor.

## Shared lane identities

The new `inputs/lane_identity.py` owns the pure input-name and SHA validation
rules shared by composition and publication. The trusted static
publisher no longer imports the document composer simply to obtain
its ref list. This does not change any allowed ref set or permission.

## First separated input package

`inputs/test_evidence.py` owns read-only claim resolution and collection of
exact qualification artifacts. The current TEST workflow uses this reader
only in trusted wake/prepare/publish operations. `pr_output.py` retains the
older combined publication command, reusing the same reader methods instead
of duplicating them. The selected-source render operation does not import
the trusted claim reader, preserving compatibility with older source trees.
The existing Git input paths remain in place until their historical and
trusted-driver consumers can be migrated safely.

## Current physical separation

```text
pages/
  inputs/
    lane_identity.py      # shared input names and pure identity checks
    test_evidence.py      # read-only claim and matching evidence retrieval
    qualification.py      # permanent and TEST source/evidence selection
    example_artifacts.py  # declared source-to-artifact identities
    modeling.py           # modeling/specification data and evidence links
    developer.py          # retained developer bundle and current guidance
  content/
    generator.py          # SiteGenerator, consumes selected qualification inputs
    api_pages.py          # API and reader navigation
    specification_pages.py
    markdown.py
    site_data.py
    test_reports.py
  history/
    records.py            # immutable record rules shared by render/publish
  doc_projection.py       # stages content and controlled source
  doc_compose.py          # composes exact published document inputs
  site_build.py           # runs Hugo and validates outputs
  publication/
    documents.py          # trusted document artifact acceptance
  doc_publish.py          # legacy combined refresh and CLI
  publish.py              # trusted static publication
  git_snapshot.py         # Git snapshot staging and ref leases
  history_*.py            # separate incremental history lifecycle
  verification/
    search.py             # combined and independent search-index checks
  *_audit.py              # remaining output verification
  workflow/
    lanes.py              # current lane operation adapter
    preview.py            # read-only PR preview adapter
    test_slot.py          # trusted TEST preparation and publication
  lane_workflow.py        # stable selected-source/trusted CLI
  test_lane.py            # stable read-only TEST driver and CLI
  preview_workflow.py     # stable PR preview CLI
  claim_notification.py  # Actions event adapter
  hosting.py              # hosting refresh adapter
```

The six content implementation files are now in their own package.
The generator consumes selected permanent lane, TEST, step, modeling and
developer inputs. No workflow command path
has moved. The remaining source access and compatibility helpers still
use their existing paths. History record rules are now independent of
projection; history publication does not import the content generator
merely to append or validate a record.

## Organization direction

Proposed direction for #910, not an accepted new module architecture:

- Input access and archive/evidence identity should be independent of
  reader content and Actions-specific orchestration.
- Content generators should consume resolved inputs and never import
  workflow entrypoints or publishers.
- Rendering consumes staged documents and site projects; it should
  not decide which qualification to run or advance refs.
- Trusted publishers should accept already generated data/static
  artifacts and validate identity, ownership and leases; they should
  not import presentation solely to obtain configuration constants.
- History keeps its separate append and verification lifecycle.
- Workflow adapters may depend on the stages they invoke, but the
  stages must not depend on their adapters.

Prefer cohesive subpackages within the existing module where they
clarify ownership. Move a genuinely shared responsibility to an
existing owner when the dependency is already correct. Do not create
empty modules, mirror the workflow YAML in Python, or introduce a
generic CI framework. Generic CI currently owns classification,
module selection and workflow support; it must not acquire a Pages
or Hugo dependency.

The first slice moves the archive-index lookup out of
`prepare_checkout.py`: the archive module already declares the three
supported paths. Both checkout preparation and `SiteGenerator` use the
same archive-owned rule. The current CLI, schema, output, security
boundaries and historical input handling remain unchanged.

The ordinary workflow adapters now have their own package. The original
command modules are retained as entrypoints for trusted MAIN and older
selected source revisions. The copied TEST driver retains only rendering and shared artifact
validation. Trusted TEST preparation and publication are in the workflow
package and imported only by the trusted operations. The standalone
notification/hosting scripts retain their original direct-call paths.
The renderer delegates search-output verification to its own package.
The independent document publisher accepts producer artifacts without
importing the content generator. The combined legacy refresh retains its
existing behavior and command.

Next, review the remaining older `PROutput` publication entrypoint and
combined-renderer callers before retiring them.
Review the mixed selection/content responsibilities in `SiteGenerator`. For each move,
enumerate imports, workflow commands, tests and trusted cross-revision
callers first; verify equal generated output and existing failure
behavior. A broad file move is not itself proof of a cleaner design.
