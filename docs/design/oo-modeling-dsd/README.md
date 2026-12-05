# Detailed software design — implementation handoff

**Status:** proposed design freeze for maintainer approval; documentation only.
**Baseline:** A–E detailed behavior design: DEV 970050d9bc83789338ad2458719c7d80055ef9f5. S97 #474 subsequently merged as 9956a0bac933980c0505c434eaac86f4c48a7cd4; L package review is pinned to that newer source. A–E must still be reconciled to the accepted current baseline before implementation.

Read the [audit](../oo-modeling-architecture-audit-20261205.md) for evidence and the [architecture design](../oo-modeling-architecture-design-20261205.md) for rationale. This DSD fixes the previously illustrative interfaces, file owners, behavior and migration order for review. Where the DSD is more specific, it supersedes illustrative examples in those documents, subject to approval. Nothing in this document authorizes code changes before normal change-first approval. English engineering text per repository policy.

## Implementation packages

Read [external architecture evidence and decisions](05-external-evidence.md) and [implementation plan with focused test checkpoints](06-implementation-plan.md) before assigning any work. The latter is normative for sequencing and test scope: micro-changes use cheap targeted tests; native feedback is grouped, and full required qualification is reserved for coherent ready/permanent milestone boundaries. It does not relax existing CI gates. Its proposed M1–M4 grouping supersedes illustrative sequencing in L/A–E, subject to approval.

| Order | Specification | Work | Prerequisite |
| --- | --- | --- | --- |
| 0 | [L — package layout and backend boundary](00-package-structure.md) | Explicit backend/core, domain mapping and staged moves | Design approval; L0 before A, L1 alongside later extraction |
| 1 | [A — operands, history and patterns](01-operations.md) | A0/A1/A2, #475 | Accepted S97 and design approval |
| 2 | [B/C — backend planner and result contracts](02-backend.md) | Behavior-preserving extraction | A accepted; S97 identity mapping retained |
| 3 | [D/E — reference, unit and family ownership](03-geometry.md) | D1/D2 and bounded E1/E2/E3 | A accepted; B/C before changes to shared native code |
| 4 | [Verification and delivery](04-verification.md) | Acceptance instructions for each package | Applies throughout |

D2 can proceed independently after A with no backend edits. E3 root/compiler design is frozen only after the actual S97 accepted source is available: the boundary contract here is normative, exact impacted code must be reconciled by the architect before assigning E3. No new step numbers or parallel overlapping work. Each package can be independently qualified; do not make an all-or-nothing rewrite.

## Architect-to-developer rules

The developer may choose variable names, straightforward implementation details and reuse equivalent local helpers, but may not change public semantics, ownership boundaries, identity rules, failure policy, qualification gates, or invent additional abstractions. If the native engine cannot meet a mandatory case, stop that capability, preserve evidence and ask the architecture owner for a revised decision. Do not repair it with a consumer-specific exception. Do not mark an unproved combination as supported. Design review is not native feasibility proof.

Before coding, the architect reviews the diff from the pinned baseline to the accepted current dev (including S97); update exact module/test references if changed, resolve overlap with active documentation/test track, and write the required numbered change/design-impact entry. The junior engineer then follows the ordered tasks in the specification. Every task has an output and a test. Keep public/high-level definitions first; private helpers later. No new public exports unless explicitly approved. No work on production Forge, consumer exp, stable main, archived snapshots, or independent Pages.

## Dependency and package boundary

The [L package](00-package-structure.md) defines the final target locations and overrides illustrative file placements in A–E during staged extraction. In particular backend/core owns the generic backend contracts/services; CAD-specific plan, commands and response validation remain inside each adapter. Public API YAML IDs and existing public import paths are stable.

~~~text
frontend/operations.py  -> ir/operations/history.py -> ir/operations/origin.py
frontend Shape / Hole / Plastic -> their existing immutable IR types
frontend queries -> neutral history / existing authoring scope
IR shape and operation modules -> shared geometry/scalars, never frontend/backend
backend/solidcraft/translators/* -> neutral IR, typed native commands
backend/solidcraft/results.py -> native response values, shared diagnostics
backend/solidcraft/backend.py -> planner, results, existing BodyExecution/session
~~~

New files are justified only for the cohesive responsibilities in the individual specifications. Type-check-only references or local imports may be used for existing IR cycles, not to evade layer policy. The existing top-level Forge lifecycle, connectors, backend public interface, public component/occurrence contracts, and parameter syntax remain unchanged.

## Readiness gates

- **Design ready:** signatures, algorithms, compatibility and tests agreed; no implementation.
- **Implementation ready:** design approval plus baseline reconciliation and approved change document. A2 native feasibility is a required engineering gate, not a missing public API design.
- **Qualified:** exact current-head required CI, native evidence, merge policy, permanent accepted snapshot. Documentation itself does not qualify software.

If any open architectural decision listed in the individual specifications affects the current package, the architect resolves it before handing over that package. No blanket permission to implement all of A–E at once.
