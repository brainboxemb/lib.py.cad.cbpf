# Change 0396 — Current architecture and developer guidance

Issue: #896. Maintainer approval: 2026-12-10.

## Objective and impact

Make the existing repository orientation and CI explanation self-contained and readable, distinguish the current architecture from its history, and improve the existing website navigation. Humans and generic agents read the same authoritative text. No product behavior, CI execution, qualification gate, publication model, registry, generated format or historical snapshot changes. No new architecture or research document. PR #846 owns AGENTS.md and documentation.md; coordinate those files rather than edit them here.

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

Status: candidate implementation; qualification and rendered verification pending.
