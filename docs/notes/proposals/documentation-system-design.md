# Proposal — Documentation as a development system

Status: **design for review, not approved for implementation**. Related:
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

Compare current AGENTS + manual repository discovery against the
proposed entry point/context and, if useful, a family-layout mock-up.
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
D3: evaluate manual and agent tasks; decide whether to adopt or revise
layout, rationale and links. Review backend symbol mapping separately.
D4: after approval, formal controlled change integrates the successful
workflow with existing AGENTS, developer docs and review/CI. Only
migrate physical sources if pilot results justify it.
D5: adopt incrementally and measure actual development outcomes; preserve
all accepted evidence, source identity semantics and reader routes.

Do not expand the Hugo migration into a source-layout redesign before
D0–D3. Independent previously approved presentation work can continue
where it does not prejudge the authoring design. No implementation
authorization follows from this proposal alone.
