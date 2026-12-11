# Pages module

Pages produces documentation and static websites from controlled source
and retained qualification evidence. It does not execute CAD models,
select product tests, or grant merge authority.

See the [documentation architecture](../../docs/dhf/architecture/documentation.md)
for source ownership and [site instructions](../../site/README.md) for
rendering and recovery. The module depends on common, documentation,
verification and archive, not on the CAD product package.

## Organization

Paths are relative to `src/forge_dev_tools/pages/`.

| Responsibility | Implementation | Boundary |
| --- | --- | --- |
| Source and evidence access | `git_source.py`, `evidence_fetch.py`, `prepare_checkout.py` | Read exact Git revisions and fetch required blobs and refs. |
| Input selection | `inputs/` | Resolve qualification, modeling and developer evidence; validate lane and artifact identities. |
| Content generation | `content/` | Write reader Markdown and site data from selected inputs. |
| Projection and composition | `doc_projection.py`, `doc_compose.py`, `specification_preview.py` | Stage selected documents/data and compose pinned document trees. |
| Hugo rendering | `site_build.py` | Run current/history Hugo projects against staged inputs. |
| Publication | `publication/documents.py`, `publish.py`, `git_snapshot.py` | Validate input identity, stage data/static trees and advance refs under exact leases. |
| History | `history/records.py`, `history_*.py` | Validate immutable records, project and render accepted steps, append or fill gaps, verify and publish. |
| Reader verification | `verification/search.py`, `*_audit.py`, `family_compatibility.py`, `family_reference.py` | Check routes, links, search, source/evidence relations and compatibility. |
| Workflow integration | `workflow/`, `claim_notification.py`, `hosting.py` | Translate Actions inputs and invoke the selected stages. |
| Compatibility commands | `__main__.py`, `lane_workflow.py`, `preview_workflow.py`, `test_lane.py`, `doc_publish.py`, `../pr_output.py` | Preserve existing CLI and cross-revision entrypoints. |

The input package has the following responsibilities:

- `lane_identity.py`: lane names, shared input names and SHA validation.
- `qualification.py`: source and evidence selection for permanent lanes,
  historical steps and the shared TEST slot.
- `test_evidence.py`: resolve claims and retrieve matching qualification
  artifacts for trusted TEST preparation.
- `example_artifacts.py`: read declared source-to-artifact identities from
  existing API inventories; read historical model source and observed results.
- `modeling.py`: read modeling/specification data, validate its provenance
  and attach available example and verification evidence links.
- `developer.py`: validate retained developer bundles and read current
  authored guidance independently of observed test results.
- `test_reports.py`: select, parse and aggregate retained JUnit and coverage evidence.
- `documents.py`: resolve controlled current/historical source documents and milestone headings.

`content/generator.py` consumes those inputs. The API/specification
writers, Markdown helpers and site data are separate content components.
The example catalog derives its inventory from existing example definitions and its grouping from
operation metadata or an authored category. It has no model-name list.

## Execution boundaries

The workflow files own scheduling, checkouts, job dependencies and
permissions. Python entrypoints own implementation. Pages-specific
orchestration must not move into the generic CI module.

| Workflow | Read-only stages | Trusted write stage |
| --- | --- | --- |
| `pages.yml`, PR | `preview_workflow templates/family/target`; independent browser job | None |
| `pages.yml`, main/dev | `lane_workflow generate`; `lane_workflow render` using pinned source | `lane_workflow publish-documents/publish` from trusted MAIN |
| `pages.yml`, TEST | `test_lane prepare` on MAIN; trusted driver invokes `test_lane render` against exact selected source | `test_lane publish` on MAIN; data and static HTML only |
| `pages.yml`, claim | `claim_notification`, `test_lane wake` on MAIN | Actions dispatch only; no candidate execution |
| `history.yml` | `history_update prepare`, `history_verify` | `history_update publish/bootstrap` on trusted source |

`pr-claim-change.yml` only notifies. `ci.yml` qualifies and delivers
evidence; Pages consumes it independently. `site/tests` owns the
Chromium checks.

MAIN is the trusted workflow owner. Some entrypoints are invoked
through an exact selected source checkout or a copied trusted driver.
Preserve those interfaces until a coordinated promotion proves the
replacement. Do not execute candidate rendering code in a publication
job. Independent document and history publishers do not import the
content generator simply to validate inputs or records.

## Maintenance and remaining work

Keep input selection independent of content generation and workflow
adapters. Rendering consumes staged documents; it must not select a
qualification run or advance refs. Trusted publishers accept generated
data and static output, check identity and leases, and publish only their
own scope.

The combined `doc_publish.py` and `../pr_output.py` commands remain
for compatibility. The active MAIN and DEV workflows use independent
stages and do not call those commands. Review their retirement after
the independent pipeline is promoted to MAIN.

`content/generator.py` retains page composition and reader-facing presentation. Preserve
rendered output and failure behavior, test exact revisions and avoid
new generic frameworks or empty modules. Development decisions and
qualification checkpoints for this refactoring are recorded in
[Change 0398](../../docs/dhf/changes/0398-pages-ownership.md).
