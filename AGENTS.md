# Agent guidance — CBPF

Check the active branch and source revision before development.
Main is the reviewed stable source lane; dev is the active development
lane. On main, use the [current dev plan](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/dev/docs/notes/plan.md)
for unfinished development rather than the stable snapshot's working
notes. Do not assume that unpromoted dev features are available in main.

CBPF is an independent kernel-less Python CAD library, not production
Forge (scpf). Work on dev unless another track is explicitly selected. Inspect
live issues/PRs; resume only the assigned workstream.

## Start here

- New to Forge: [fundamentals](docs/dhf/architecture/fundamentals.md), then
  [architecture orientation](docs/dhf/architecture/orientation.md).
- Changing, testing, experimenting or debugging: start with the
  [developer workflow](docs/dhf/architecture/development.md), not the API index.
- For development governance read the applicable
  [development policy](docs/dhf/architecture/development-policy.md), current
  [plan](docs/notes/plan.md), and [handoff](docs/notes/handoff.md) as needed.
  Follow the current plan's workstream priorities.
- Before editing public API descriptions, read the
  [API writing and review standard](docs/dhf/architecture/documentation.md#api-writing-and-review-standard).
- For a user-visible feature or specific test, use the generated
  [developer context](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/agent/index.json).
  Read the [projection manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/doc/dev/manifest.json)
  at the same doc revision. Relative raw evidence paths in copied agent
  records refer to `agent.build_sha` in that manifest, not doc/dev.
  Match source_sha to your checkout; if missing or stale, read current
  authoritative sources. Do not edit generated document or build branches or install a context
  tool just to read it.

## Non-negotiable rules

- A Change (CR) is a Change Request: define the intended change and design
  impact before implementation, including acceptance criteria. Record progress,
  CI results and repairs in the existing PR, not the CR; record the final
  outcome in the completion review. Follow the
  [Change Request rules](docs/dhf/architecture/development-policy.md#change-requests-and-implementation-records).
  Obtain approval for new behavior, contract or architecture changes.
  Routine parity and internal implementation within approved scope follow
  the detailed policy without repeated approval.
- Apply the [architecture acceptance rule](docs/dhf/architecture/development-policy.md#architecture-quality-and-composition)
  before implementation and Ready. Review actual code reuse, result ownership,
  duplicate paths and backend capability boundaries; green functional tests
  alone do not prove an architecture improvement. Resolve material design
  debt within the active work package rather than starting a parallel roadmap.
- While the object-model audit findings remain open, use the
  [current audit closure table](docs/notes/plan.md#object-model-audit-closure)
  as the active scope. Before allocating a step, record the finding,
  concrete code defect, intended shared owner and exit evidence.
  Do not promote feature coverage ahead of unresolved architecture
  findings without an explicit maintainer roadmap decision. At Ready,
  reconcile the exact source diff and executable regression evidence
  with that finding; qualification alone does not close it.
- Keep MitCAD at its experimental initial scope. Do not add feature-specific support solely for MitCAD; preserve the existing supported paths and general capability refusal. Expand only by explicit maintainer decision.
- Keep frontend and IR backend-independent. Use independent expected
  behavior and the cheapest reliable test layer; backend integration tests
  consume neutral IR, not public frontend constructors.
- Before adding a SolidCraft test, inspect existing tests for the same
  behavior. Prefer extending a cheap test over adding another CAD execution.
  Explain the distinct geometry, edit or persistence obligation and expected
  runtime cost of new CAD cases in the PR. Review the measured change against
  the 120-second full PR workflow budget (CR 0296). Use focused tests during
  development, and retain exact full acceptance.
- Preserve one active root package, immutable accepted snapshots, test
  assertions and exact qualification gates. Never change production Forge.
- Use issue branches/PRs and the owner-authorized merge policy; no direct
  API merge. Approval of a bounded DEV change includes the controlled DEV
  integration, using the existing `/merge` command through the authenticated
  repository-owner account after exact acceptance. Do not ask for a second
  approval or stop a batch solely for this routine action. MAIN promotion
  remains a separate explicit maintainer decision. Do not race another
  track's accepted step publication.
- Write clear, ordinary engineering English in all new and revised prose.
  Do not use the word `native` as a descriptive term. Name the actual
  system and the object or operation being described: SolidCraft model for
  a CAD model, SolidCraft drawing for a drawing, SolidCraft command for a
  command. Use document only when referring to a document as such, not as
  a generic substitute for model or drawing. Use measured geometry or
  backend integration test where those are the actual subjects. Preserve exact existing
  code identifiers, paths, protocol fields and historical quotations.
  Do not invent jargon or rename identifiers merely for wording cleanup.
  Report verified results, gaps and evidence to the user in their language.
  Do not claim unattended work.

Read the applicable detailed policy sections before editing or accepting changes. It owns
all existing approvals, completion, history, merge and parallel-track
constraints; this entry is not a replacement for them.
