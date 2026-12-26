# Development policy

Read the applicable policy before modifying Forge. This is the detailed
governance previously maintained in root AGENTS.md; its existing approvals
and constraints are preserved. Start with [AGENTS.md](../../../AGENTS.md).
The active working track is dev unless explicitly selected otherwise.
Inspect live issues and PRs, the current README, plan and handoff, the
relevant functional specifications, architecture and design-impact records. If a
selected track is not initialized, read its approved baseline proposal.

Follow [meta.cad.solidcraft](https://github.com/brainboxemb/meta.cad.solidcraft/tree/main):
[Python coding style](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/python-coding-style.md),
[engineering principles](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/engineering-principles.md) and
[development models](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/repository-development-models.md).
Engineering text is English; user interaction follows the user's language.

- Document changes and design impact before implementation; obtain explicit approval before implementing the change.
- Public/high-level definitions first; private helpers later. A private base required by a public class in the same scope is a high-level prerequisite and must precede its subclass. Unrelated private helpers still follow public definitions. No unnecessary wrappers or speculative managers. Use type hints and Google-style public docstrings.
- Keep frontend and IR free of engine/backend dependencies. Forge Engine owns execution, not frontend semantics.
- Maintain exactly one active root package (`src/cbpf`, `tests`, `examples`, `api`); `ci.yml` identifies its milestone through `active_step` (historical snapshots retain their original marker). Never create a new step directory. Each accepted milestone is an immutable standalone Git snapshot on `archive/steps`, tagged `snapshot/stepXXXX`; never merge that lane back or rewrite tags.
- Maintain the concise [active milestone design summary](../design-log.md), separating accepted decisions, temporary limitations and deferred questions. Link unresolved items to issues and review triggers in the active-track plan; carry them forward explicitly until resolved or superseded. It is a historical index input, not a second architecture or specification. Historical logs are retrospective documentation, not permission to change frozen implementation.
- Before opening a numbered step, record its number, title, objective, change category, intended public API, observable behavior and compatibility impact (or explicitly no external impact), limitations and acceptance criteria in the existing issue and change record. Obtain approval before implementation; update `ci.yml` only for an approved new milestone. On acceptance, update `CHANGELOG.md` using the [shared changelog convention](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/templates/docs/CHANGELOG.md): actual checkpoint date, nonempty impact sections and meaningful change-kind prefixes. Name the affected public symbols, arguments or defaults, describe the observable behavior and limits, and state required consumer migration. Explicitly identify research, design or parked closures without claiming qualified behavior. Write for the CAD model designer. Name the affected public methods, arguments and defaults; explain what works, what does not work, and whether existing models must change. Include a short Python example for new or changed modeling usage whenever it makes the change clearer. If the example can be defined but cannot generate a SolidCraft model, state that explicitly next to the code, including the error when known. Classify preparation that changes public API behavior under Public API and behavior; purely internal preparation belongs under Internal implementation. Do not link internal files, issues, PRs or test evidence from CHANGELOG.md. Keep intended design and reasons in the Change Request; record actual implementation details and evidence in the PR and existing history. Ordinary internal integrations do not require new numbered steps. Once a functional milestone has been accepted and archived, any subsequent change to observable CAD behavior, including a bug fix with unchanged public signatures, requires a new approved numbered step and its own qualification and immutable snapshot. A package patch release is not a substitute. Documentation, infrastructure and internal refactoring that do not alter observable CAD behavior may still use ordinary integration. Restoration of an incorrectly released change to the previously accepted behavior is a controlled rollback, not a new functional milestone.
- Each new step's design log must compare public contracts against a pinned production Forge revision: preserved behavior, extensions, deferred compatibility gaps and breaking changes. Do not silently equate deferred features with compatibility or change production Forge.
- Prove contracts at the cheapest reliable layer. Use executable user examples and retain useful evidence. Batch compatible expensive runtime tests.
- Follow [test architecture and review guidance](testing.md) for new tests. A backend integration test consumes neutral IR/native commands, not frontend constructors or the Forge engine. Describe the test contract in code before adding expensive native coverage.
- Work on issue branches and PRs into dev; promote dev to main after review. Current governance, plans, handoff and accepted development state belong on dev (or the explicitly selected working track). Main is the stable release lane and points agents to the active track; do not maintain a second live plan on main. Never invent merge automation before policy exists.
- Reuse shared CI/template ownership; do not modify production Forge or external repositories without a separate approved change.
- MitCAD remains an experimental initial adapter slice, not an active feature target. Preserve its existing supported paths and shared backend contract; do not add frontend, IR, shared infrastructure or feature-specific refusal paths solely for MitCAD. Reject unsupported inputs through the adapter's existing supported-scope checks before CAD mutation. Expansion requires an explicit maintainer decision.

## Change Requests and implementation records

A Change (CR) is a **Change Request**, not a change log or a progress report.
The numbered file under `docs/dhf/changes/` defines the proposed change
before implementation, in the same way that a Pull Request (PR) identifies
the proposed source integration. Use the title "Change Request NNNN — …"
for new and revised requests. Keep existing numbers, filenames and links.

A Change Request contains the reason, baseline problem, proposed behavior
and architecture, affected classes and callers, ordered implementation
steps, dependencies, scope and compatibility limits, risks, and acceptance
criteria including the planned tests. Include before/after diagrams or
examples when useful. Write in ordinary engineering English. The CR must
be sufficient to assess and approve the proposed work before it begins.

Keep the approved design and acceptance criteria coherent. Amend the CR
only when the proposed change, scope, dependency, design decision or
acceptance criterion changes; obtain approval when required by the existing
scope rules. A single lifecycle status and link to the implementing PR are
sufficient. Do not append commit-by-commit notes, CI outcomes, elapsed
times, formatting failures, intermediate repairs or daily progress to the CR.

Use the existing records, without a new log or parallel document:

| Record | Purpose |
| --- | --- |
| Change Request (CR) | What will change, why, how and how acceptance will be assessed. |
| Issue | Problem, scope discussion, decisions and approval. |
| Pull Request (PR) | Implementation, source diff, work checkpoints, actual tests, failures, corrections and evidence. |
| Completion review | Retrospective of accepted implementation, verification and execution efficiency. |
| CHANGELOG | Released user-visible and internal changes, according to the existing convention. |

The CR may link to the issue and PR; the PR and final review link back
to the CR. Actual evidence remains in the PR and existing retrospective
rather than being copied into the proposed design. Historical accepted
records and snapshots remain unchanged.

## Architecture quality and composition

Maintainer direction 2026-12-15 (#947/#948): the architecture program
improves Forge itself, not the number of CAD feature variants. Apply this
rule within each existing work package; do not create a recurring parallel
architecture program.

Before implementation, add a short code-design review to the existing
change record: identify current owners, shared contracts and execution
paths, the precise architecture problem or consumer restriction, and
whether it is a neutral semantic restriction or a demonstrated backend
capability limitation. Identify existing code that can be reused or
simplified. For a new operation composition, trace at least one existing
and one proposed use through the same authoring, IR, planner and execution
boundaries. Research evidence proves capability, not design quality or
permission to expand scope.

Before Ready, review the actual source diff and record the results in the existing PR:

- Whether normal operation lowering is reused regardless of material
  producer; identify and justify any new special path, allow flag, type
  whitelist or duplicated validation.
- Whether material identities, ownership, cardinality, references and
  parameter dependencies are preserved by their existing owners; keep
  backend-specific capability restrictions in the adapter unless a genuine
  neutral invariant requires a restriction.
- Which duplicated or obsolete paths were removed or why retaining them
  is necessary. For changes to central owners, report before/after source
  size or relevant responsibility/branch changes as a diagnostic, not
  a numeric target. Smaller files alone do not prove better architecture.
- Focused behavioral and architecture regression evidence for both
  ordinary and composed results; preserve independent geometry checks,
  negative cases and the complete existing acceptance gate.

Do not mark an architecture milestone Ready when its stated improvement
is demonstrated only by a new feature or green geometry tests while its
shared code path remains unimplemented. Correct material design defects
within the same approved work package before dependent work. Record
justified, bounded exceptions with evidence and a concrete exit or review
trigger in the existing plan/issue; no speculative cleanup, generic
framework, hidden fallback or automatic expansion of the public contract.
Add targeted executable architecture tests where a stable invariant can
be expressed, preferably within the current static or unit test owner;
do not add a separate CI pipeline or blanket line-count threshold.
The existing qualification/merge policy remains unchanged; the design
review is an additional required engineering acceptance decision, not a
claim that CI can automatically judge maintainability.

After acceptance, include the actual architecture delta and unresolved
exceptions in the existing step retrospective. At work-package exit,
verify its original code-level objectives against the accepted source,
then advance to the next existing roadmap package. Stop refining when
those objectives and qualification are met.

### Audit closure and roadmap transition

An accepted step is not automatically an accepted architecture finding.
While a maintainer-directed architecture audit is active, maintain one
closure table in the current plan linked to the existing audit and issue.
Do not start a parallel milestone sequence.

Before allocating a numbered step, record in the existing change record:

- Classification: architecture correction, necessary architecture witness,
  or functional coverage. Cite the audit finding and exact accepted
  source showing the defect. Explain why the work is necessary now.
- Existing and proposed owners and call paths. Identify the duplicated
  decisions or type-specific paths that will be removed, and the behavior
  and genuine domain distinctions that must remain.
- A bounded, testable exit condition. Compare equivalent existing
  operations across relevant Shape, Sketch, Component and Occurrence
  domains; name any inapplicable case and its reason. Prefer an
  executable regression of the common contract, including invalid
  ownership, identity and cardinality cases when applicable.
- Public API impact and deferrable scope. A SolidCraft UI capability
  or a successful feasibility probe is not a reason to prioritize
  functional coverage. For necessary new witnesses, explain why
  existing features cannot prove the contract and obtain scope approval.

Before Ready, inspect the actual candidate diff against its accepted
base, not the design description. Record the previous and current
decision sites and shared implementation, tests with independent
expected results, any remaining exception and its owning layer.
A finding cannot be marked closed merely because a feature works,
because one path was improved, or because all tests passed. A
behavior-preserving internal correction does not require new public
functionality. Do not remove required boundary validation just to reduce
the number of conditionals. Add targeted regression checks to existing
test owners wherever the invariant is expressible; a general
maintainability judgment still requires source review.

After permanent qualification, update the same closure table with the
accepted revision, exact evidence, and status of each affected finding.
A partial resolution stays open with the remaining defect and next
bounded correction identified. A justified exception is recorded with
source or backend evidence and explicit scope; it is not silently
treated as a resolved generic contract. Do not schedule optional feature
coverage while architecture findings remain open unless the maintainer
explicitly accepts the deferral. No automatic transition to the next
feature package based on test counts or a completed step number.
Report the finding-level status in each progress report, separating
accepted, candidate, and deferred work.

This supplements the existing design review and merge policy. It does
not add a CI workflow or make a claim that CI can measure OO quality
automatically. Use the existing exact-head acceptance process and
existing approval scope; no extra owner approval is required for routine
implementation or integration within an approved correction.

## Python infrastructure module ownership

Maintainer-directed 2026-12-05 (#479, Change 0197): organize repository
infrastructure as independently owned `modules/<id>/{ci.yml,pyproject.toml,src,tests}`
items, matching Production Forge and the CAD project. Keep the product package
`src/cbpf`, API, examples and product tests at root. Workflow YAML only
bootstraps the owning module; do not put implementation or duplicate tests
in .github. Use concise comments to explain non-obvious decisions,
constraints and dependencies, as in Python code. Keep broader architecture
and usage documentation with the owning module. Explicit module dependencies, no hidden CAD dependency in Pages,
public/high-level definitions first. Keep current and history Hugo roots
separate. Migrate incrementally with preserved test contracts and historical
checkout compatibility; don't invent empty modules or combine this with an
unapproved product architecture change.

## Production parity and execution efficiency

Maintainer-approved 2026-12-03. For planned restoration of an existing
production Forge feature with the same public contract, reuse the pinned
production implementation, native command sequence, known limitations,
examples and tests as the baseline. This is standing approval for routine
parity implementation within the existing architecture; document the change
and comparison first, but do not require a separate design-only review or
native feasibility PR for already proven behavior. Escalate actual public
contract changes, new architecture, new behavior, or unresolved incompatibility.
Put optional extensions in separate roadmap items rather than blocking parity.

- Prefer a single implementation PR per step. Reuse existing native evidence;
  use isolated probes only for genuinely unknown or risky native behavior.
- Format/lint/type-check and run targeted tests before expensive CAD runs.
  When local execution is unavailable, use focused cheap CI layers first;
  fix cheap-gate failures before requesting another native run. Batch new
  native cases; retain full exact-head and permanent acceptance gates.
- While CI runs, implement the next approved independent work package;
  prepare later designs from actual production code, not repeated speculative
  redesigns. Do not stack unaccepted dependent implementations.
- Measure progress by accepted user-facing capabilities and remaining consumer
  blockers, not number of commits, probes, or inherited regression tests.
- Report only verified execution and qualification. Do not promise unattended
  work. Preserve frozen snapshots, ordered merges, branch protection and all
  required final quality gates.

## Autonomous development workflow

Maintainer-approved 2026-12-01. The change-driven model remains in force:
approve the public contract and design impact before implementing it. That
approval authorizes the entire implementation and qualification cycle; it is
not necessary to ask again for routine implementation choices.

- Work through an approved step end to end: implementation, tests, documentation,
  qualification, diagnosis and repair, review of evidence, and merge to dev.
  Merge only when the required current-head checks pass and acceptance criteria
  are met. The approved bounded change authorizes its controlled DEV integration,
  permanent acceptance and exact archive; no second approval is required.
  Preserve the existing review requirement for promotion to main.
- Every Change Request contains an ordered work plan, dependencies, expected evidence and acceptance checkpoints. Leave inherited build.yml unchanged for ordinary draft feedback; author a branch-local request only for an intentional selection override. Use ci.yml for final active-only acceptance. Historical qualification/publication is explicit maintenance, never part of routine CI. While CI runs, continue independent approved work packages, rather than repeatedly polling. Wait only for decisions that genuinely depend on a result.
- Ordinary Markdown-only changes, including AGENTS.md, do not execute software qualification on any track. Executable contracts, test inputs, code and CI configuration remain build-relevant. A triggered workflow may report that there is nothing to build. Final acceptance must still qualify a code-changing PR at its current head.
- Use substantial coherent work batches. Do not stop merely because a commit
  was created, a PR was opened, or CI is running. Correct ordinary bugs,
  formatting, typing, tests and documentation independently. Internal refactoring
  is permitted within the approved design and scope.
- Complete one active modeling step at a time: implement, qualify, merge to dev,
  publish its accepted evidence, and archive its exact revision before accepting the next step.
  Maintainer clarification 2026-12-15: after a step is merged to dev, the next
  approved, independent correction may be implemented and qualified on its
  own issue branch while permanent qualification and archiving run. Do not
  modify or race the preceding accepted source and evidence; reconcile the
  actual dev base and predecessor's exact archive before Ready and merge.
  Do not stack dependent unmerged implementations.
  Consumer catalog, Extended and Pages work remain independent; do not wait
  on their PRs or jobs before continuing Forge development. Preserve frozen
  snapshots. Do not hold an accepted Forge step for a consumer migration.
- Run the cheapest reliable checks first (format, lint, types, unit and scripted
  integration); use focused active-step qualification during development.
  Batch native tests, retain command/identity and geometric evidence, and run
  the required final qualification. Keep source-only documentation assertions in
  test_docs_contract.py, separate from actual native evidence in test_docs.py.
  Do not weaken assertions or bypass gates
  to obtain green CI.
- Escalate only material public API decisions, compatibility breaks, architecture
  changes, scope changes, or blockers requiring maintainer input. Do not treat
  design preparation as approval for implementing an unapproved public contract.
- For an approved continuation request, aim for a substantial uninterrupted work
  batch of approximately 30 minutes when the execution environment permits it,
  or the longer duration explicitly requested by the maintainer. This is a
  work-batch target, not a reason to idle, a minimum duration, or a promise of
  runtime beyond the available session.
- Do not end a work batch merely to issue an intermediate status report. Avoid
  routine progress commentary after each commit, PR, test or CI result. Continue
  with the next useful approved task, diagnosis, repair, qualification or
  evidence review instead. Consolidate results into one meaningful report at
  the end of the batch.
- Interrupt only for a material decision requiring approval, a genuinely
  blocking condition, a requested scope change, or an execution limit. Report
  verified milestones, remaining risks and decisions accurately. Never imply
  unattended background progress or claim a duration that was not achieved.

## Merge policy — maintainer-directed 2026-12-05

For the practical qualification and integration sequence, see the
[PR integration lifecycle](development.md#pr-integration-lifecycle).

All merges remain explicit, evidence-based repository actions. Use the
[Forge-owned merge-policy workflow on main](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/main/.github/workflows/merge-policy.yml)
via the owner-authorized `/merge` command on the PR. Never choose a merge method
in a direct GitHub API call or use the merge button instead of the policy.
Maintainer clarification 2026-12-14 (#1042): an agent executing an approved
bounded change may submit the existing explicit `/merge` comment through the
verified repository-owner account for an eligible same-repository issue PR
into dev. The owner-only workflow and all acceptance/freshness checks remain
unchanged. This is delegated execution of an already authorized action, not
unattended auto-merge or a new identity. No additional maintainer message is
required for routine DEV integration. Do not post the command for unapproved
scope, a research-only PR, a conflicting integration window, or failed or
stale acceptance. MAIN promotion, EXP integration, reviewed conflict recovery
and changes to the trust boundary require separate explicit authorization.
If the authenticated owner route is unavailable or the policy refuses, report
that actual blocker and continue independent approved work where possible.

The Forge-owned policy selects squash for temporary branches and merge commits
only for direct promotion/synchronization of configured permanent tracks.
The exact current-head/current-base `ci.yml / qualify-read-only` success is
required; Pages and Extended are independent. See the [policy contract on main](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/main/.github/merge-policy/README.md).
The default-branch implementation is authoritative. #470 requires copying
its workflow, local policy files and primary-job test step into the next
software milestone before stable promotion; never reintroduce the old external
merge adapter or republish the frozen S96 evidence to synchronize tooling.
PR freshness is mandatory. Once a software merge is
complete, verify its permanent qualification and accepted archive before the
next dependent step. Markdown-only merges must not republish a frozen step.
Reviewed `/merge-resolved` conflict recovery requires explicit qualification
of changed software. Repository-level protection changes require separate
administrative access; the existence of direct API options is not permission
to bypass the policy.

The S94/S95 development ancestry was repaired without changing source trees,
qualified evidence or immutable snapshots. See
[history repair record](../../notes/archive/migrations/development-history-repair-20261205.md).
Do not merge the pre-repair backup branches into dev. Rebase any old work onto
the repaired dev ancestry, preserving its changes and original backup.

The trusted command workflow also owns the existing non-PR owner issue
commands `/build`, `/maintenance`, and `/history`. Its independent
dispatch job has actions-only write authority, no checkout, and no
candidate execution. Only owner PR merge commands share the serialized
merge group. Unrelated comments and explicit requests use distinct
comment groups. The default-branch workflow remains authoritative until
reviewed promotion; all required primary qualification rules are unchanged.

## Step completion retrospective

Maintainer requirement 2026-12-04, refined 2026-12-06 (#547): record working
checkpoints in the issue/PR during implementation. Only after permanent
primary qualification and immutable archive are verified, write one final
review at `docs/dhf/history/reviews/stepNNNN-topic.md` on a Markdown-only
follow-up. Do not write a premature final report, republish qualified software,
or alter its snapshot. Report each accepted step's actual scope,
public/architecture changes, reuse, exact revision and snapshot, verified
qualification and remaining blockers. Separately report execution efficiency:
measured elapsed and CI times where available, failed/repeated runs and causes,
work performed during CI, necessary dependency waits versus avoidable idle or
polling, unnecessary design/test complexity, independent decisions and next-step
improvements. Distinguish unavailable measurements from observed facts. This
is normal step completion reporting, not a separate milestone or CI gate.

Maintainer clarification 2026-12-16: completion reviews must remain useful
and readable as engineering reports, not shrink into lists of commit
identifiers and passing gates. Start with the functional result and its
value to a model author. Explain representative before/after source,
observable geometry or behavior, compatibility, actual implementation
changes and reuse, and the scope of independent verification. Use clear
headings, compact tables and worked examples; put exact evidence links
beside the claims they support. Keep the depth proportional to the
delivered work, without padding or copying the design specification.

Maintain an explicit interruption register for the work batch. Identify
every observed unnecessary stop, its cause, what useful work remained
and what should have been done instead. Separate required dependency
waits, maintainer interventions and genuine execution limits from
avoidable stops. Never invent active-work or idle durations. During CI,
keep the next functional designs moving forward on independent branches
within the approved preparation scope; do not treat a qualification
transition as a reason to end the batch.

Maintainer clarification 2026-12-17: execution efficiency is monitored
during every functional step, not reconstructed only when the maintainer
asks why progress is slow. Use the existing issue/PR checkpoints to
record approval, first implementation, candidate submission, focused
and full qualification, Ready, DEV integration, permanent qualification
and archive timestamps when observable. Identify avoidable gaps as soon
as they are noticed and take the available corrective action. Do not
stop at a green intermediate gate when the next authorized action is
available.

Every final step review contains a clearly headed **Execution efficiency
and improvement** section with:

- Actual scope and code delta, including reused implementation, to put
  the elapsed delivery time in context.
- A timestamped phase timeline, elapsed delivery time and measured CI
  durations; distinguish wall time, observed work and unknown intervals.
- Counts of unnecessary interruptions, avoidable failed/repeated runs
  and required dependency waits, with causes, remaining useful work
  and actual corrective actions. Carry unresolved deviations forward.
- A comparison with the previous completed step (S184 is the initial
  reference for this functional delivery series), accounting for
  different scope and test workload. Explicitly state whether execution
  improved, what evidence supports that conclusion, and what remains
  to improve. Do not equate fewer lines or faster CI with productive
  delivery, and do not invent comparable active-work measurements.

Maintainer clarification 2026-12-19: every final Step review shall include a
complete **Actions run review**. Include every run associated with the Step:
Draft and Ready PR checks, failed and cancelled attempts, manual tests,
merge, permanent DEV verification, Pages, Extended, agent publication and
archive/history work, plus relevant infrastructure PR runs. Do not select
only the successful final run. Identify unrelated runs separately.

For each run, retain the workflow and run type, run ID and link, tested
source revision, start/end time, elapsed duration, outcome and relevant
job names, runner allocations and durations. Explain what work was
performed, why a run failed, repeated or was skipped, which dependencies
required waiting, and which work ran in parallel. Identify unnecessary
execution and record the actual correction or remaining limitation.
Compare the relevant execution paths with the previous Step. Copy the
important facts and measured values into the review itself so that expiry
of Actions logs and artifacts does not remove the engineering evidence.
Mark unavailable data explicitly; do not reconstruct it as fact.

These measurements belong to the existing checkpoints and retrospective.
Do not introduce a new milestone, reporting pipeline, additional CI gate
or repetitive status-only work. Group coherent implementation, tests and
documentation, check formatting before qualification where possible,
and use independent CI intervals for useful approved forward work.

## Parallel development workstreams

Maintainer-approved 2026-12-04; see [test infrastructure program](../../notes/planning/test-infrastructure-program.md) and #374. The modeling and test-infrastructure chats are separate continuing workstreams on the same authoritative dev branch. A continuation request resumes the assigned workstream; do not switch tracks or assume responsibility for the other chat's PRs.

- Modeling owns production source, API, new feature tests, step numbers, and accepted snapshot publication. The test track owns shared fixtures, test tooling, traceability and explicitly scoped migration of existing tests. Neither track waits for the entire backlog of the other.
- Use short-lived issue PRs, inspect live PRs before editing shared files, coordinate overlapping test families, and refresh against current dev before acceptance. Test-only software merges must not race a modeling step's permanent qualification/archive; agree a compatible integration boundary. Never advance the functional active_step or overwrite an accepted snapshot from the test track. I001 (Change 0319) supersedes the Change 0196 maintenance-only restriction: ordinary approved software changes may integrate after full current-revision qualification without a new functional step. Retain historical evidence and snapshot; ordinary qualification publishes separately under current/ in the build branch. Only an intentional active-step transition requests functional archive acceptance. Post-step reports remain documentation-only.
- New infrastructure is initially additive/advisory. Keep existing qualification gates, unique assertions and independent geometric expectations. Gradually enforce approved contracts for new or migrated tests; existing legacy debt is not a reason to block unrelated modeling.
- In both chats, "ga verder en probeer 30 minuten door te gaan" invokes the autonomous workflow above. Use the approximately 30-minute productive-work target when the session permits it. Continue approved independent work during CI, record implementation progress in the existing issue/PR, and report actual completion, evidence, waits, decisions and next action. Do not promise unattended work or invent elapsed time.
