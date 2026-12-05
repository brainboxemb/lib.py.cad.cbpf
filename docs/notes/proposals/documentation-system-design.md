# Proposal — Documentation as a development system

Status: **maintainer authorized D1–D3 exploration and D4 output-first delivery, 2026-12-05; final qualification pending**. Related:
#374, #479, Changes 0188, 0190, 0201 and 0203. This proposal is not a
second current contract, a new milestone or a request to change product
code. The existing accepted documentation remains authoritative.

## 1. Problem and design objective

The previous work designed source ownership, relationship validation,
qualification evidence and Hugo presentation. It did not establish and
validate the complete human and agent authoring journey. A correct
traceability graph is not sufficient if a developer cannot find the
context of a change, decide what to edit or benefit from those links.

Design for a person starting with a modeling question, issue, API name
or failing test, not for a person already familiar with the DHF taxonomy.
Traceability must reduce effort, not create a documentation obligation
for every file change. The primary output is better development decisions
with less context gathering, not more pages, records or mappings.

### Two explicit primary design goals (maintainer direction, 2026-12-05)

1. **Optimize the documentation flow for AI agents.** An agent must
   discover the relevant context with minimal search and context overhead,
   make correct changes to the authoritative sources, and find the
   appropriate executable proofs. Generated output is a valid and potentially
   preferable first reading surface if it has precise, revision-aware
   references to editable sources. The effective input/output format
   (Markdown, YAML, JSON or a combination) is a design variable to evaluate,
   not an assumption to settle by convention.
2. **Optimize for a human library developer.** A developer must be able to
   follow the same development process, audit the decisions and changes,
   inspect the actual evidence, and independently reproduce or debug
   failures. The workflow must remain usable without an AI agent.

Model-author documentation is a separate supported reader view, not a
substitute for either primary goal. Optimize the two flows against a common
source of truth; neither should require a separately maintained contract.

## 2. Readers, tasks and entry points

| Reader | First question | Entry / useful outcome |
| --- | --- | --- |
| Model author | How do I create this model? | Qualified modeling guide, examples, API and limitations |
| Library developer | What must I change to add or fix behavior? | One developer entry point, current contract context and change checklist |
| Agent | Which sources and tests matter for this request? | Same developer workflow, concise machine-readable context with exact paths and reasons |
| Reviewer | Is the intended change complete, compatible and verified? | Change diff, related obligations, actual results and explicit gaps |
| Maintainer | Why did we choose this design? | Current architecture and design rationale; linked accepted changes for history |

Do not force a model author to browse engineering records. Do not force a
library developer to reconstruct current design from historical changes.
A developer/agent entry point must be discoverable directly from README
and AGENTS; the API directory should point to it, not host a duplicate
process. Human-readable orientation and generated task views complement
each other. AGENTS should state the first action and refer to the workflow
rather than restate a long procedure.

## 3. Observed baseline

The dev inventory inspected on 2026-12-05 had 159 API/category files,
20 functional family files, 19 backend files and 20 verification files.
For Box, the starting paths are:

- api/modeling/primitives3d/box.yml
- docs/dhf/specifications/primitives3d/box.yml
- docs/dhf/specifications/backends/solidcraft/box.yml
- docs/dhf/verification/primitives3d/box.yml
- api-bindings.yml (implementation relation)
- linked executable examples and tests

The API description already repeats several concepts from SPEC and BKS:
positive dimensions, selected-datum invariance and native expression
dependencies. Some user-facing summary is useful, but a second normative
statement can drift. Review overlap by responsibility, not by mechanically
deleting repeated words. A backend expression rule belongs to backend
design, not the public signature unless it is an actual public guarantee.

The existing verification_impact module provides advisory relation walks
from retained qualification evidence. It requires a manifest and
normalized documents; its API nodes currently identify implementation
paths rather than the authored YAML path. It does not give a complete
current-checkout reading plan or reliable backend dependency closure.
The backend symbol-link proposal in this directory is a separate
unapproved decision; do not silently implement it as a prerequisite.

## 4. Information architecture: authority versus context

| Information | Authority | How it helps development |
| --- | --- | --- |
| Public names, signatures, types, defaults and usage | root api/modeling and API bindings | Start from the public operation and its implementation |
| User-visible behavioral guarantee | SPEC, linked to REQ where meaningful | Decide what must stay invariant or change |
| Why a cross-cutting design exists | Current architecture or relevant accepted design rationale | Make compatible choices without reading all history |
| Backend-specific realization guarantee | BKS | Locate native constraints and decide backend proof |
| Acceptance obligation | VER, linked to SPEC/API/BKS | Choose the independent observation needed |
| Concrete inputs and assertions | Examples and test code | Reuse executable proof, not another prose test registry |
| What actually passed | Exact qualification evidence | Review real results, never infer from a declaration |
| What is proposed and why | Numbered change plus issue | Agree the delta, not duplicate the whole current contract |

Use one authority per fact. Display summaries, reverse links, checklists,
matrices and evidence joins are generated projections, not extra authored
registries. Add concise rationale only when needed to understand a design.
Keep task-specific context accessible from the repository even if Pages
is unavailable. A missing relationship is unknown, not no impact.

## 5. Physical layout alternatives

A. Keep the existing API/SPEC/BKS/VER directory structure, improve the
entry point and generated context. Lowest migration cost; tests whether
the real pain is discovery rather than storage.

B. Co-locate SPEC, BKS and VER by family under a family directory; keep
root API canonical. Easier manual browsing for a family, but shared
obligations and multi-family APIs need graph links, not copied records.
Requires explicit path/schema compatibility and stable public routes.

C. One family YAML containing separate SPEC/BKS/VER sections. Fewer
files but potentially large diffs, mixed ownership and more difficult
cross-family review. Do not conflate file count with cognitive load.

Recommendation: pilot A first, compare against a small B mock-up using
the same contract content. Decide physical layout after observing human
navigation and agent task results. Do not create twenty family READMEs
or move all YAML before proving a need. Preserve identifiers, historical
snapshots, published route/fragment contracts and qualified outcomes.
The website's chapter grouping is a presentation choice, not necessarily
the physical source tree.

## 6. Proposed developer experience and implementation boundaries

A developer should be able to start with a known API ID, symbol, family,
source path or test ID. A proposed source-context query returns a concise
reading plan plus an optional structured representation for an agent:

- Exact checkout identity and dirty status; distinguish current authored
  declarations from retained, potentially stale observations.
- A readable summary; canonical API file(s), example and implementation
  binding; matching family SPEC, BKS and VER paths and relevant IDs.
- Relevant current architecture and requirement links with reasons,
  known test source paths/identities and explicit unknowns.
- Directly linked items first, related items separately, with bounded
  output and an option to expand. No dump of the entire graph, codebase,
  build evidence or historical change log.
- A suggested impact checklist, never an assertion of complete
  dependencies or permission to skip qualification.

Use source-only loading and existing API/contract loaders and test
metadata infrastructure. The documentation module owns canonical
contract extraction; verification owns relationships and analysis;
Pages owns presentation and publication, not developer-context truth.
Choose the actual CLI/module interface after inspecting the existing
dependencies. Do not introduce a new registry, service, runtime or
agent-specific copy of the documentation. Do not require SolidCraft,
a native build or internet access to obtain authored context.
Observed evidence is an optional exact-revision enrichment, not a
precondition. Unmapped and uncollected are distinct from failed.

### 6.1 Generated developer documentation as an entry point

Separate authoring format, normalized data and consumption format. A
developer or agent may start at generated documentation instead of
manually traversing the source tree. The generated developer view should
be task-oriented (operation/family, architecture, failing test or change),
with stable links into the source of each claim and explicit unknowns.

Proposed information flow:

    Authored API, architecture, SPEC/BKS/VER, code and tests
                             |
                 source-only extraction/validation
                             |
                 normalized revision-aware context
                      /                       \
       agent-oriented task view         human developer view
       (MD / JSON / YAML to test)       (Markdown / Hugo)
                      \                       /
              exact editable source paths and symbols
                             |
                  change, tests and review
                             |
              qualified evidence (optional enrichment)

The generated output is a read surface, not an edit surface. Each
actionable item should identify its repository-relative source path,
stable record or symbol and, when reliably resolved, line/range. Hosted
links must use the exact source SHA rather than a mutable branch; local
source links must lead to the actual working checkout. Do not invent
backend or test links where mapping is missing. Distinguish accepted,
candidate, stale and dirty context. A published accepted view can be
used for orientation; before editing, reconcile with the current source
and regenerate locally if necessary. Source-only context should remain
usable offline and without Hugo, Pages, CAD or a prior qualification run.

### 6.2 Format selection is an empirical design decision

| Format | Candidate role | Risks to evaluate |
| --- | --- | --- |
| Markdown | Compact task-oriented narrative, rationale, examples and source links; readable by human and agent | Ambiguous structured relationships if parsed as prose; excess narrative |
| YAML | Authored structured contracts where concise editing and meaningful diffs matter | Indentation, implicit typing, cross-file discovery, parser conventions |
| JSON | Validated normalized data, exact IDs/links and predictable tool consumption | Repeated keys and punctuation, larger context in some representations, poor manual editing experience |
| HTML/Hugo | Human navigation, disclosure, visual evidence and review | Theme/navigation noise when used as agent input, hosting freshness |

Initial hypothesis: retain existing Markdown/YAML authorities; generate
one normalized structured representation and project it into compact
Markdown for reading and JSON for precise programmatic consumption.
Evaluate a YAML task-view variant against equivalent information.
Do not require all output formats or create a separate source registry.
Markdown may also be the preferred agent output; structured JSON may
be best for narrow queries. Measure by task success, not file extension.
Use equal semantic content and ordering for format comparisons, then
separately evaluate the benefit of task-specific filtering/progressive
disclosure. Record actual tokenizer/model where measurable, output bytes,
read calls, invalid interpretations, missed links and total task effort.
Do not assert universal token savings or choose a serialization based
solely on token count.

### 6.3 Human audit and debugging journey

Provide a coherent developer view of the actual process, not merely a
verification table. A human must be able to navigate:

- From issue and approved change to the precise contract delta and
  preserved design constraints, then to the implementation diff.
- From an API or functional clause to its implementation, backend
  realization, verification criteria, example and concrete test case.
- From a failed test or native observation back to the relevant contract,
  test source, exact input, independent expected value, actual value and
  available command/response/geometry evidence.
- From a qualification outcome to source revision, runtime/version,
  execution scope, exact case identity, run log/report and a supported
  local reproduction command (or explicit missing prerequisites).
- From an accepted milestone to the decision record and actual published
  evidence; keep exploratory and stale evidence visibly distinct.

Use the existing test ownership, Given/When/Then descriptions, runner
options, source bindings, retained JUnit/IR/native evidence and step
reports. Link available evidence rather than copying all logs into
documentation; show missing evidence explicitly. Derive a reproducible
command only from actual supported runner options. Never claim that a
user can debug a backend dependency when its source mapping is unknown.
The human must be able to inspect and run the same workflow without
depending on an agent's explanation.

### 6.4 Concrete common entry point and human page design (pilot review)

The working prototype and measured results are documented in
[the pilot report](../research/documentation-context-pilot.md).
The human and agent flows should use the same normalized source data,
not different maintained documentation sets.

Proposed developer navigation (Current, separate from model-author
documentation and immutable Development History):

    Development
      Start a change
        How to change an API or fix behavior
        How to choose verification and run qualification
      Understand a feature
        Task / design intent / constraints
        API and implementation source links
        Functional / backend behavior and verification
      Review a change
        Issue, approved delta and exact source diff
        Impact and qualification, remaining gaps
      Investigate a failure
        Test node, obligation, expected versus actual
        Exact run, runtime, logs and available traces
        Reproduction prerequisites and command
      Architecture and design decisions

These are task entry points, not another hierarchy of normative records.
The feature view begins with purpose and constraints, not a table of
SPEC/BKS/VER IDs. IDs and exact source paths remain accessible in the
details. The reviewer sees the same contract changes and evidence the
agent used; the human must not need to ask the agent to explain which
source it chose. Use the existing Hugo Current site and shared design
system; do not create a second website or a separate documentation
database. Exact accepted evidence belongs to its qualified revision.

Example human task: "Change Box dimension validation". The developer
starts with the Box task view or a generated context query. The current
SPEC-BOX-DIMENSIONS, VER-BOX-API-DIMENSIONS and test_invalid_dimensions
are directly linked. If native anchor expressions are unchanged, the
backend placement obligation is reviewed but need not be edited. The
existing change records why, the code/contract diff records what, and
qualification records the outcome. A reviewer can independently follow
the exact same paths. This is a walkthrough of the task, not authorization
to change Box.

Example debugging task: start from TEST-BOX-NATIVE-GEOMETRY. The actual
S100 audit followed the logical test, exact node ID, VER, SPEC, JUnit
report and recorded SolidCraft measure response. The expected and
observed values matched. The normalized test record does not expose
the actual session trace location: a developer had to discover it via
the fixture/workspace. This is a concrete improvement target for the
human debugging flow. A link to a guessed trace is worse than an
explicit unavailable state.

### 6.5 Generated-output-first agent flow

Test both of these starting surfaces using the same semantic inputs:

- Direct source query on the active checkout (already prototyped);
  it resolves exact paths/lines and does not require existing build
  evidence.
- A generated task index and selected context output from an exact
  revision. The index needs only operation/family identity, concise
  purpose, location of the generated reading view and source revision.
  It is a navigation aid, not a second API inventory to maintain.
  The selected view links to the real source, not to another generated
  copy. If the task involves a different or dirty checkout, regenerate
  current source context; never apply stale generated guidance blindly.

The first pilot measured roughly 1–1.6 s for a source query on CI.
Repeated queries currently rescan the canonical inventory; an optional
generated index/bundle may avoid this for clean revisions. Evaluate
that against direct query rather than introducing a cache/service by
default. Dirty source must not be hidden behind a cached clean index.

The first format measurements support grouped Markdown for a readable
task view and compact JSON for tool consumption as a hypothesis. YAML
and compact JSON have similar full-context byte counts here, and
grouped Markdown is competitive for larger contexts. Progressive
scope and disclosure produce the more significant reduction. No
independent model/tokenizer benchmark or human participant comparison
has yet established a final winner.

## 7. Integrate with the actual change workflow

1. **Orient:** classify request (behavior, API, backend, internal
   refactor, test or documentation). Resolve affected operation/family
   and read the compact current context; follow unknowns deliberately.
2. **Design:** prepare the numbered change with desired delta, preserved
   invariants, scope/non-scope, impacts, compatibility, acceptance and
   ordered plan. Review the current sources, not just generated pages.
   Obtain the existing required approval before implementing a new public
   contract or material architecture change.
3. **Implement:** update only affected authoritative definitions,
   implementation, examples and tests. Author changed behavior and
   acceptance criteria before implementation; test expectations must be
   independent. Reuse an existing appropriate obligation/test rather
   than create one mechanically for every change.
4. **Review and verify:** report contract/verification delta and unresolved
   links; run existing cheap gates and targeted checks first, then exact
   full required qualification. Generated impact hints are advisory.
   Never hide a failing test, change a frozen result or infer a pass.
5. **Accept:** existing owner policy merge, permanent qualification,
   snapshot and step report as applicable. Generate reader views and
   evidence links from the accepted revision. No manual publication edits.

| Change type | Typically review/update | Not an automatic requirement |
| --- | --- | --- |
| Internal refactor | Code, affected existing tests, architecture if changed | New REQ/SPEC/VER IDs |
| Signature/default change | API, binding if changed, examples, affected behavior/tests | New backend record when native contract unchanged |
| New functional guarantee | API if public surface changes, SPEC, VER, code and tests | New system requirement unless system scope changes |
| Native implementation change | BKS if realization contract changes, backend code/tests | Changing public API or duplicating existing guarantees |
| Wording or typo | Owning document | Native execution for ordinary non-executable Markdown |

Keep change-impact decisions in the existing change/review, not an
additional form per modified file. Use existing workflow selection and
qualification; do not implement new mandatory gates until the pilot
demonstrates value and the maintainer approves the ratchet.

## 8. Evaluation plan, not completed measurements

Choose three concrete design tasks from the same pinned checkout:
Box dimension/anchor contract change; Shell native face-lineage
change; Component/Occurrence identity/placement change. Also include
an internal-only refactor and an unmapped API to test restraint and
honest unknowns. Agree expected impacted sources, obligations and
preserved behavior independently before running the comparisons.

Compare current AGENTS + manual repository discovery against a
generated-output-first flow, a direct-source-context flow and, if useful,
a family-layout mock-up. Separately compare Markdown, YAML and JSON
consumption of equivalent task context. Include a human audit task
(trace one accepted change to contract, implementation, test and observed
evidence) and a debugging task (diagnose a known failing or diagnostic
case and identify an actual reproduction path). Record navigation steps,
missing/ambiguous evidence and reproducibility in addition to agent
metrics. Use both workflows as independent acceptance dimensions.
Use equivalent starting context and tool access, independent attempts
where available, same task scope and fixed evaluation rubric. Record
read calls/files, retrieved tokens where measurable, time to usable
plan, missed impacted files, unnecessary edits, incorrect assumptions
and quality of selected tests. Distinguish tool execution evidence,
human walkthrough findings and any agent benchmark; do not fabricate
independent agents or elapsed times.

Acceptance proposal: no missed required impacts versus reviewed answer,
no added manual registries or unnecessary contract changes, explicit
unknowns, no CAD for context discovery, fewer discovery reads/tokens in
representative tasks and a maintainer who can find the relevant sources
without prior knowledge of DHF. If no benefit is demonstrated, simplify
or stop rather than add more infrastructure.

## 9. Ordered delivery, approval boundary

D0: review this design and task/authority model with the maintainer.
D1: record the baseline walkthroughs and expected task answers.
D2: prototype source-context and one developer entry point, no product
schema, source relocation or mandatory gates.
D3: compare agent formats and starting surfaces, evaluate human audit
and debugging tasks; decide whether to adopt or revise format, layout,
rationale and links. Review backend symbol mapping separately.
D4: after approval, formal controlled change integrates the successful
workflow with existing AGENTS, developer docs and review/CI. Only
migrate physical sources if pilot results justify it.
D5: adopt incrementally and measure actual development outcomes; preserve
all accepted evidence, source identity semantics and reader routes.

Do not expand the Hugo migration into a source-layout redesign before
D0–D3. Independent previously approved presentation work can continue
where it does not prejudge the authoring design. The maintainer's continuation authorizes the bounded D1–D3 pilot. Final
layout, workflow ratchet and broad adoption still require review.

## D4 delivery decision (maintainer-approved)

The D4 reading surface initially used Markdown; the implemented D4.5
reference is now JSON-first at `build/dev:agent/index.json`, discovered
through the active source AGENTS.md. Markdown is retained for rationale and
workflow guidance. See Change 0211 and the pilot report for measurements.
PRs create a read-only candidate artifact at their exact head SHA. Permanent
dev publication occurs after qualification/archive, or on Markdown-only
delivery, and replaces only agent/. The existing build evidence is not
rewritten. The initial bundle covers public operation topics, declared test
reverse navigation and canonical architecture/workflow links. Source-only
context and observed evidence remain separate. Human Hugo navigation and
per-case artifacts are a following checkpoint, not an implied result.


## D5 proposal — Operational developer workflow (review, 2026-12-05)

Status: proposed refinement for maintainer review; no new implementation
authorization implied. The maintainer asked for fundamentals, architecture
and a path from a task to actual development, experiment, test and
verification. Claude reviewed the preceding design description without
access to the repository. Accept the core observation: the implemented D4
reference is useful but does not yet prove an operational developer journey.

### Review disposition against the actual S102 repository

| Review point | Disposition and decision |
| --- | --- |
| Short AGENTS entry | Accept objective, correct baseline. AGENTS.md already contains approved governance, autonomy, escalation, branch and test rules; it is too long and its first route is API-centric. Refactor only after auditing every existing obligation; do not silently delete governance. |
| Setup, test and verify commands first | Accept. modules/README.md, the module packages, build runner, CI and pinned runtime configuration already provide setup and layer qualification. Reuse these rather than create a parallel scripts/ framework. Establish and exercise a precise clean-checkout command path, including targeted native reproduction where missing. |
| Fast feedback | Accept. Existing independent module checks, static/unit/docs layers, model collections and batched runtime execution are the baseline. Individual native-node reproduction and isolated exploratory evidence remain open. |
| Definition of done and verify/review | Accept. Attach evidence and verification checkpoints to every modifying task, proportionate to the approved change. A separate verify/review entry remains useful for an auditor or an explicitly requested review. No bypass of exact-head acceptance. |
| Dependency boundaries and rationale | Accept. The canonical architecture and current design-log.md already own the boundaries and decisions. Produce a concise orientation, not a second architecture authority or ADR registry. |
| Human escalation and handoff | Accept, reuse existing sources. AGENTS already distinguishes approved implementation, routine production parity and material changes requiring approval. Plan, handoff, live issue/PR and step report already exist. Link the relevant portions instead of maintaining another handoff system. |
| Authored versus generated | Accept distinction. Keep maintained rationale and operational guidance on dev in existing documentation ownership (DHF for controlled rules, notes for working research). Build/dev is a generated reading surface, including copies/projections of reviewed authored knowledge when useful. Never manually edit build output. No extra docs/agent hierarchy unless ownership review proves needed. |
| Markdown versus JSON | Accept Markdown for authored explanations and procedures; keep D4.5 structured reference JSON. The choice is based on information type, not a claim that one serialization always wins. |
| Workflow list mismatch and linear process | Accept. Use one task map, explicit aliases, shared completion rules and optional task-specific routes. A small bugfix does not need to read every architecture chapter or redo a system design. |
| CI for working paths and commands | Accept existing checks as a baseline, add only verified missing workflow smoke coverage to the owning module after approval. Do not equate static link audits with executable commands. |
| Independent agent and human trials | Accept. The cited external study was supplied by the reviewer and has not been independently evaluated here; it does not establish a Forge-specific outcome. Treat benefit as a hypothesis. |

### Reader journey and content authority

Start: AGENTS.md (short mandatory rules and dispatch). For a new agent,
read a compact fundamentals orientation based on model-authoring.md,
then the architecture overview based on docs/dhf/architecture/README.md
and the current design log. Explain only the specialist concepts and
constraints that are hard to infer from code, including model authoring,
parameter/units semantics, shape/instance identity, neutral intent,
execution ownership and backend/runtime separation. Point to one real
qualified example rather than enumerate APIs. Known returning agents
may skip already understood material, but must check source identity,
current task and applicable rules.

Next select the task: add/modify feature, fix bug, refactor, experiment,
add/modify test, debug test, verify or review. API-first remains a route
for a user-visible question, not the only developer entry. Internal
architecture and failed-node entry points must work without guessing an
API ID. Each route states purpose, required context, actual commands and
prerequisites, expected output/evidence, stop conditions and escalation.
All modifying routes share a completion checklist: approved delta,
preserved behavior, correct test ownership, appropriate cheap feedback,
reviewed diff and exact qualification as required by policy. Experiments
remain exploratory, never automatically promoted to accepted evidence.

Generated JSON feature/test records remain the D4.5 lookup layer.
Hugo should expose the same workflow and evidence to a human developer.
Do not require a tool, whole-catalog read or CAD execution just to orient.

### Operational first slice (before further reference expansion)

1. Audit and simplify the root guidance, retaining approved rules in
   existing canonical documents. Establish one orientation and task map.
2. Use actual package installation and runner contracts in a fresh Python
   3.12 environment. Existing supported commands include the documented
   module install in modules/README.md; explicit focused layers
   (for S102, `python -m forge_dev_tools --step step0102 --layer static --layer unit --run-strategy fail-fast`);
   docs-only (`--step step0102 --layer docs`); and
   `python -m forge_dev_tools --active-step` for current full local
   qualification. Docker/pinned runtime is required only for native
   execution. These were inspected in runner.py/selection.py, not newly
   executed in this review. A focused runner replaces its local
   build/<step> evidence directory; use an isolated checkout or preserve
   needed diagnostic output. Local and focused passes do not authorize a
   merge or accepted publication.
3. Prove a single complete modify/fix route using a bounded Box dimension
   validation task in a disposable, pinned checkout. Independent expected
   behavior comes from existing Box SPEC/VER and frontend/IR tests.
   Include a deliberately seeded regression in the disposable copy
   if needed; no production behavior change or new feature implied.
   Exercise discovery, targeted pytest, cheap layer checks, diff review,
   and acceptance decision. Also walk TEST-BOX-NATIVE-GEOMETRY from exact
   evidence to source and actual wire trace; if a supported individual
   native runner is missing, add it within build ownership only after
   approval and preserve separate exploratory output.
4. Only after this route works, compare 5–10 representative tasks with
   and without the new guidance, using the same pinned revision,
   environment, model/tool access, time/task budget and acceptance rubric.
   Repeat independent sessions when available. Record correctness,
   questions/corrections, time, reads, actual tokens when available and
   compliance/evidence. Include architecture/refactor, native debugging,
   test authoring and a human audit. No fictitious independent sessions,
   benchmark results or permanent benchmark gate.
5. Expand or simplify the remaining routes based on findings, not page
   count. Keep permanent D4 publication and trusted main renderer promotion
   as separate review/acceptance decisions.

D4 status at review: the exact S102 PR candidate 1c664d94 passed agent
preview, independent modules, Pages and full read-only qualification
(run 47566848893; 1,419 unit tests, 69 source integration tests, backend
134.9 s). This is not a permanent build/dev publication. The remaining
D5 work is an operational usability gap, not an observed D4 geometry
failure.
