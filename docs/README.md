# Documentation map

Start here after the root AGENTS.md and README.md. Read only the
authoritative documents and live work records relevant to your task.

- [DHF](dhf/README.md): controlled engineering documentation.
- [Notes](notes/README.md): planning, handoff, research and proposals.
- [Public API](../api/): canonical public signatures, usage and API
  contracts; intentionally a separate root directory.
- [Executable examples](../examples/), [tests](../tests/) and
  [Pages source](../site/): executable implementation/evidence inputs
  and presentation, not duplicate sources of the formal contracts.

| Task | Start with |
| --- | --- |
| Understand how CI works | [CI flow and execution](dhf/architecture/development.md#continuous-integration-ci) |
| Understand what is tested and why | [Test architecture](dhf/architecture/testing.md) and [traceability](dhf/architecture/traceability.md) |
| Develop, test and verify Forge | [Fundamentals](dhf/architecture/fundamentals.md), [developer workflow](dhf/architecture/development.md), [development policy](dhf/architecture/development-policy.md) |
| Understand the software architecture | [Architecture](dhf/architecture/README.md) |
| Understand what Forge must do | [Functional specifications](dhf/specifications/) |
| Author or review a test | [Test architecture](dhf/architecture/testing.md), [traceability](dhf/architecture/traceability.md), and [verification authoring](dhf/verification/authoring.md) |
| Review constraints and deferred risks | [Design impact](dhf/risks/design-impact.md) |
| Change API or implementation | Relevant root API contract and functional specifications, then [formal changes](dhf/changes/) |
| Work on the documentation site | [Documentation architecture](dhf/architecture/documentation.md) and [site instructions](../site/README.md) |
| Resume the current workstream | [Plan](notes/plan.md), live issues/PRs; use [handoff](notes/handoff.md) only if needed |
| Research older decisions | [Formal change records](dhf/changes/) and [history](dhf/history/) |

A proposal, draft change or historical record does not authorize implementation.
The current functional specifications, API and architecture must agree; escalate a contradiction rather than silently choose one.

## Root layout

| Location | Responsibility |
| --- | --- |
| `.github/` | GitHub triggers, job permissions and orchestration |
| `src/`, `tests/`, `examples/`, `api/` | Product code, verification, examples and public contract |
| `modules/` | Independent infrastructure owners, each with source, tests and configuration |
| `site/` | Hugo presentation; not a second contract |
| `docs/dhf/` | Current controlled engineering documents and historical change records |
| `docs/notes/` | Active plan, research and archived working records |
| `AGENTS.md`, `README.md`, `model-authoring.md` | Entry points and model-authoring guide |
| `design-log.md` | Active milestone design decisions, required by development policy |
| `ci.yml`, `build.yml`, `qualification.yml`, `runtime.yml`, `composition.yml` | Qualification, selection, runtime and composition configuration |
| `api-bindings.yml`, `api-concepts.yml`, `pyproject.toml` | API implementation links, concept hierarchy and package configuration |

Do not create a new root report for a change. Update the responsible current
document; retain historical records in their established archive. A new root
file needs an explicit owner and an executable or documented reason to live
there.
