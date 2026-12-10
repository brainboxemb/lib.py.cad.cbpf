# Change 0396 — Current architecture and developer guidance

Issue: #896. Maintainer approval: 2026-12-10.

## Objective and impact

Make the existing repository orientation and CI explanation self-contained and readable, distinguish the current architecture from its history, and improve the existing website navigation. Humans and generic agents read the same authoritative text. No product behavior, qualification gate, publication model, registry, generated evidence format or historical snapshot changes. No new architecture or research document. PR #846 owns AGENTS.md and documentation.md; coordinate those files rather than edit them here.

## Work and acceptance

1. Verify actual root layout, module dependencies and branch ownership; replace the short orientation with a current repository overview.
2. Remove chronological framing from current software architecture without losing limitations or design rationale; retain historical records in Git and the existing archive.
3. Explain CI job-to-code ownership and reasons for scheduling, trust and publication boundaries in the existing developer guide; verify paths against actual workflows and code.
4. Check the existing website guide mechanism and reader navigation. Use existing source/projection/rendering paths. Verify rendered pages and links where possible; distinguish a candidate from published DEV.
5. Check the agent entry route and record remaining gaps in #896. No new cross-agent benchmark. Review the exact PR diff and required checks before owner integration.

Implementation: current root layout now lives in the existing orientation;
software architecture describes current behavior and limitations without a
change chronology. CI guide maps jobs to code and explains trust, scheduling
and independent publication. Existing agent guide projection is reused by
Pages for current authored text, with its own source identity; retained test
context and observed evidence keep their original identities. The developer
landing links to rendered current guides instead of listing the architecture
directory. Added checks cover pinned guide links, stale agent data and actual
rendered guide content. No extra source documents or new workflow.

## Reference alignment

Maintainer clarification 2026-12-10: use the existing SCPF repository
and its qualified CAD library template as the infrastructure reference,
rather than designing another root layout.

The reference root ci.yml owns stable project configuration, including
runtimes; build.yml is a branch-owned selection override. The first
configuration correction moves the existing SolidCraft image, version
and host path policy into ci.yml under the SCPF runtimes.solidcraft
mapping. Remove the separate active runtime.yml, using the existing
common layout owner for the shared read and retaining historical
runtime.yml reading only for previously accepted source layouts.
Keep exact runtime and test evidence identities. No new runtime or
qualification behavior. Qualify the current source, historical input
compatibility and actual rendered guidance before integration.

Keep build.yml for parity with SCPF; do not delete it merely because
an inherited selection is inactive. Do not copy unused configuration
keys or relocate the package merely to match the reference's file count.
Document the remaining differences and their owners. Broader structural
migration is not part of this bounded correction.

PR #897 passed exact Ready qualification (run 48572625837) and Pages
(run 48572625862); integrated at 0f5cc57ea2c74ef18685284f07952404f7eb1595.
Permanent qualification run 48575354155 passed; the DEV documentation
was published and its actual guide pages checked.

## Root document relocation

Continue the maintainer's root cleanup in #896. Move the existing
model-authoring guide from the root to docs/dhf/model-authoring.md,
where it is maintained as one controlled document. Keep public website
routes and executable examples unchanged. Correct the guide's relative
source links and remove the obsolete step-baseline label. Use existing
Pages source lookup and projection; retain older root or step-local guide
paths only for reading accepted revisions. Reject two competing guide
sources. Update the existing integration test path, documentation link
audit, projection tests and rendering tests. No new document hierarchy,
modeling behavior or qualification gate. Do not edit the parallel
S137 branch's ci.yml or design-log.md, or the API review's owned files.

Acceptance: root guide absent on the current source, exact examples pass,
current and historical projections select only their own revision, and
rendered authoring links point to the exact source. Integrate only after
the required current-head qualification and preceding permanent run.

PR #899 passed Ready (48576610203) and Pages (48576610289); integrated at
6327d9855773593886a6780d7fa180ab93bd1bbd.

## Test configuration ownership

Continue the root cleanup without changing test policy or scope. The existing
qualification inventory and composition verification inputs describe product
tests, not project-wide CI routing. Relocate them unchanged to tests/ alongside
their test owners. The common layout reader resolves the current location
and the original path for older snapshots; reject duplicate authorities.
Update the existing qualification graph, scope readers, composition reader,
module watches and current documentation. Keep historical paths in immutable
source and revision comparisons. Do not copy SCPF-specific fields into CBPF.

Acceptance: identical configuration bytes, unchanged primary/Extended/retired
scope and composition obligations, current and historical layout tests,
module selection and complete Ready qualification. No new workflow or document
hierarchy. Preceding permanent qualification must pass before integration.

PR #900 passed Ready (48580416910) and Pages (48580416785) after
synchronization with S137; integrated at 6472617111f28d1b7ea42b2caa8f0d01824bbabe.
S137 permanent qualification and archive completed before that merge.

## Active design record ownership

Move the existing active milestone design log into docs/dhf/design-log.md.
It remains a concise milestone summary for the historical index, not a
second architecture description or instructions that readers must reconstruct
from earlier steps. Controlled changes and current specifications retain
their respective authority. Update existing policy, document navigation and
the Pages historical reader. Keep old root and step-local paths for immutable
snapshots only; reject competing paths. Preserve history titles and source
links. No new document or configuration type. Do not edit frozen revisions.
Acceptance: current root has no design log, historical rendering and new-path
lookup are tested, and exact Ready/Pages qualification passes. The previous
integration's permanent qualification must finish before merging.

PR #901 passed Ready (48583240035) and Pages (48583239772); integrated
at 2beec86ae18e2366fc4951c6288e500b930ee86e. Permanent qualification is
required before the next integration.

## API metadata ownership

Complete the root cleanup by moving the existing API bindings and concept
metadata, byte-for-byte, into api/. Their canonical API owner is unchanged.
Use the existing documentation module to resolve current and original
historical source paths, rejecting duplicate authorities. Update all current
consumers and generated reading links. Preserve historical projection paths
and qualification signatures. No change to operation IDs, signatures, test
requirements, generated record formats or runtime behavior.

This independent branch starts from accepted DEV after PR #900. Keep it
unmerged until the design summary relocation and its permanent qualification
are complete. Coordinate the non-overlapping edits to documentation.py and
existing API tests with the API reader PR #846. Preserve that PR's separately
reviewed presentation and writing requirements; do not merge it here.
Replace the historical narration in the existing documentation architecture
with the actual current source ownership, extraction, publication and agent
access flow. Keep the existing tool-choice rationale and current limitations.
No extra document, registry or benchmark.
Acceptance: unchanged metadata blobs, current and historical extraction,
composition validation, projection and exact Ready/Pages qualification.

PR #902 passed Ready (48585254472) and Pages (48585254183); integrated
at 8a2337a31e9a4fe2fd70e69caf13a53ecd5f2d90. Permanent qualification
is required before the next integration.

## Current guide and reference alignment

Remove chronological milestone labels and implementation shorthand from the
existing model authoring guide without changing executable examples or its
supported behavior. Keep the older XZ conversion explicitly labeled as
migration guidance. Correct current root ownership in the README. In the
existing CI architecture, identify the configuration keys actually shared
with SCPF and the remaining differences with their existing code owners.
Do not introduce inert YAML settings, a new policy parser or new branch
roles. Preserve the trusted MAIN merge authority and existing workflow
triggers. The actual published authoring page contains two H1 headings;
remove the repeated leading source title in its existing Pages renderer
while preserving the source Markdown and all lower headings. Acceptance:
unchanged fenced Python examples, valid current links, no new source
documents, targeted renderer verification and exact qualification. Integrate after PR #902 without replacing its API metadata work.

PR #903 passed Ready (48586944573) and Pages/browser checks (48586944742);
integrated at bc4ea8fc654f977f5393f0fdd23efb9238926bbb. Permanent primary
qualification passed (48589021753); agent/Pages publication is separate.

## Correct published evidence locators

The published DEV agent index contains both the historical milestone paths
and the selected published-baseline locator. At source 8a2337a3, the first
paths select step0137/manifest.json and step0137/tests/verification.json,
although the validated adoption record selects current/step0137/. This can
send an agent directly to an older run of the same milestone. The existing
published-evidence reader already selects and validates the proper baseline.

Reuse that result in the existing publisher: when available, the index's
manifest and verification paths must equal the selected baseline paths,
with the rule requiring the baseline source relationship (including adopted
execution). When unavailable, remove unverified direct locators and retain
the published-baseline index and its reason. Preserve the baseline schema,
source records, evidence bytes and publication boundaries. No new reader,
workflow, configuration key or change to qualification.

First cover the existing real-Git publication test with both frozen and
current evidence present, plus historical-only and unavailable cases. Then
correct the publisher and clarify the existing developer guide's first
lookup route. Verify affected module tests, exact Ready qualification and
permanent publication. Keep the parallel API presentation PR's files outside
this change.

## Source-only bundle evidence guidance

PR #904 passed Ready (48590050206) and Pages/browser (48590050038),
and was integrated at 5c527a54ccf225cad2bd1e6747053ffbcae4a7e2.
The permanent run is tracked separately.

The standalone source-only bundle generator still emits guessed milestone
manifest and verification paths before any evidence has been read. Its
output is also used for candidate documentation previews. These locators
can identify unrelated historical evidence, even though the source-only
bundle correctly identifies its own source revision. Do not emit direct
observed-evidence locators until the existing publisher has validated the
baseline. Retain the DEV publication branch as a discovery hint, explain
that the standalone bundle has no observed results, and preserve the
publisher's existing selected-baseline behavior. Direct locators are
already optional in the published index after PR #904. No new fields,
formats, readers, workflows, product behavior or qualification policy.

First extend the existing real-bundle test to require no direct evidence
locators in source-only output, then remove the guessed paths in the
existing generator. Verify the source-only bundle and existing historical,
current and unavailable publication cases with the affected verification
module. Require the exact Ready and permanent checks before acceptance;
keep the independent API presentation PR outside this change.

## Clarify published path bases

PR #905 passed Ready (48592841096) and Pages (48592841001),
and was integrated at 0a79c65e3f5cd5e9dd3c5d2e9cd609ab3c04317a.
Permanent qualification and publication remain separate.

The published root index currently instructs readers to resolve paths
relative to agent/ unless they are source paths. However, the selected
manifest and verification locators are relative to the build branch root,
not agent/. The observed DEV projection at 60fc6d4f contains both kinds
of paths. Clarify the existing published rule and Markdown entry so readers
can distinguish the generated evidence index from retained raw evidence,
including when reading the copied doc/dev projection. Use the existing
projection manifest's agent.build_sha; no schema or locator changes.
Replace the ambiguous descriptive runtime terminology in the same entry.
Extend the existing publication test to verify both path bases and keep
the unavailable-baseline behavior. No new workflow or qualification rule.

## Reader-facing changelog

Maintainer request 2026-12-10: add a concise root CHANGELOG.md following
SCPF, with step-based headings for notable accepted changes and links to
the existing immutable snapshots and historical reviews. Distinguish
accepted DEV milestones from stable promotion, investigation/design
closures and package releases. Start with the latest stable baseline and
its subsequent DEV history; older details remain in the existing history.
Link the changelog from README and the repository orientation. No new
release registry, version bump, qualification policy or historical edits.
The current step remains authoritative in ci.yml. Change 0319 deliberately
removed the duplicate step.txt; do not silently restore a second editable
milestone identifier. A separate marker decision must address all existing
readers and the archive trigger before implementation.

## Restore the active milestone marker

Maintainer request: restore step.txt for immediate repository orientation
and proceed toward a reviewed MAIN promotion. The marker is the single
active-root milestone identifier. Put the required ordered qualification
layers in ci.yml as a flat layers list; do not repeat the milestone number
in active_step or a steps map. The existing selection owner normalizes the
list to its existing internal step mapping using the marker. Reject a mixed
new and historical selection form or a missing marker. Keep historical
ci.yml and step.txt readers and all archived source trees unchanged.

Test full and light draft selection, explicit selection and invalid mixed
or missing-marker inputs. Prove restoration at step0137 is the same
milestone as its config-only parent and does not request another archive.
Update current guidance and the changelog links. Reuse existing qualification
and publication; no new runtime, gate, workflow or modeling behavior.
This supersedes only the marker placement amendment of Change 0319.

## Complete external changelog and formal step opening

Maintainer clarification 2026-12-10: the root CHANGELOG.md is the
external change summary, not an engineering-history index. Cover every
numbered step from 0000 through the current step, newest first. Describe
public API, observable behavior, compatibility and maintenance separately;
state when a step is research, design, parked or has unavailable evidence.
Keep the entries concise and free of issue, PR, snapshot, test and change
record links. Detailed history remains in the existing DHF/history and
published History view. Do not duplicate it in another root file.

For subsequent steps, record the step opening in the existing issue and
change document before implementation: purpose, change category, exact
external API/behavior/compatibility impact (or no intended external change),
limits and acceptance criteria. Confirm approval before opening the step.
Update the changelog on acceptance and identify a parked or research/design
closure explicitly. Do not require a separate numbered milestone for an
ordinary internal integration. Historical entries are reconstructed from
published step summaries and the retained sources, not a retrospective
claim of a complete signature-level audit. No new registry or workflow.
