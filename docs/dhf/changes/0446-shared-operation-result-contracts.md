# Change 0446 — Shared operation and result contracts (S177)

Refs #947/#948, audit #1098 R1/R2; accepted S176 at 7e055d5a.
Maintainer confirmed replacement S177 and architecture-first approach
on 2026-12-15 15:38 and 15:42 UTC. Former distance candidate #1097
remains parked with its own historical draft change record.
No public API, serialized IR, CAD command schema, geometry capability,
runtime or production SCPF change.

## Defect and bounded design

The current frontend checks Scale and retained Split with caller flags
in Shape._require_scalar_result; neutral material_ownership propagates
separate scale_allowed/split_allowed flags and the SolidCraft planner
has two command whitelists. These repeat the same continuation matrix.
They also verify different invariants: frontend immediate validity,
neutral owner graph exclusivity and backend metadata/managed result
eligibility. Preserve those distinctions.

Use the existing authored Lineage with a small operation-use value
for Move, Rotate and Scale. The existing SolidCraft command objects
declare the corresponding use. One neutral restricted-result policy
defines the allowed continuation: ordered Move/Rotate/Scale after
Scale, Move only after retained Split, no implicit scalar continuation
after a complete partition or joint cut. No extra hierarchy or
geometry-dependent dispatch registry. Graph traversal retains owner,
exact path and exclusive dependency checks; planner retains exact role
producer validation, actual feature/presentation restrictions and
SolidCraft scope limitations. Preserve current refusal behavior;
this policy describes currently qualified continuation, not a universal
mathematical limitation of a geometry type.

R2: the existing PlannedCommand.bind list helper and SolidExecutor
currently have separate scalar/fixed binding branches. Make the plan
bind through one material-operand resolver contract and the existing
BodyExecution ledger, keeping scalar target/tool, complete-set and
fixed-participant demand distinct. Legacy list binding remains a narrow
test/plan inspection helper and must reject roles and complete sets.
No fabricated ledger, new result registry or exposed role-valued tools
or fixed targets. Internally, all planned material operands and fixed
ledger selections use ResultKey; share producer-index and overlap
semantics. The adapter explicitly preserves the existing role-valued
tool/fixed participant refusal during planning, separately from
binding. Test exact sibling-role independence and stale/aggregate
refusal in isolated ledger and plan binding tests; these do not
qualify a new public geometry composition. Keep metadata producer
indices separate from exact material identity. Record any remaining
constraints rather than claiming general role composition.

## Before/after path and acceptance

Existing ordinary Move and selected-side Move use plan_transform and
the same execution ledger. Both retain those routes. The existing
ordered scale chain, complete partition, selected retained roles,
joint cut and complete-set repeat are the witnesses. No added geometry
variants. The neutral authoring and planner demand checks must consult
the same continuation rule; no per-caller allow flags or parallel
whitelists. The existing scale/split history queries delegate to a single
restricted-origin traversal using the same operation-use and continuation
policy, retaining exact partition-role identity. The owner graph keeps
its distinct dependency and diagnostic checks. Invalid history and atomic owner checks remain. Commands
retain their original order, parameters and observed effect checks.

1. Record this design first; implement the bounded shared policy and
   binding without broadening the public contract.
2. Add independent regression cases for the existing continuation
   matrix and equivalent frontend/direct IR/planner paths; verify
   actual scalar and role binding through BodyExecution, complete-set
   and fixed participant identity, and invalid/stale references.
   Preserve existing assertions and negative tests.
3. Review exact diff for removed decision sites, residual genuine
   restrictions and unchanged API/example behavior. Focused static,
   unit and existing backend regression checks, then full Ready
   qualification, controlled DEV integration, permanent acceptance
   and exact archive. Update R1/R2 closure table using accepted source.
   Keep remaining R2 or R1 issues open if not fully resolved. R3–R5
   stay open, no automatic transition to optional functional coverage.
