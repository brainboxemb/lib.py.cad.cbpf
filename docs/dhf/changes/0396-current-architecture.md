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

Status: candidate implementation; exact qualification and rendered verification pending.
