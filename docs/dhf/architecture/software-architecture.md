# Software architecture

**S135 architecture description, updated by Change 0366.** The baseline
is product source `9a0900da24c7ba1a045ec890f1c3857aa93a5851` (S133).
The S136 change below concerns neutral source identification, not new
SolidCraft pattern support. See the [S135 design proposal](../../notes/proposals/s135-operation-composition.md)
for changes still requiring review. The previous architecture text is
retained at its exact [source revision](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9a0900da24c7ba1a045ec890f1c3857aa93a5851/docs/dhf/architecture/README.md).

## 1. System context

CBPF is a Python CAD modeling library. A model author describes geometry,
parameters, operations, components and references. CBPF constructs the
model intent and delegates geometry realization to a selected CAD backend.
It is not a geometric kernel. Model construction does not require an open
CAD session. The client decides when to execute, measure, save, export
or render a model.

```text
Python model / application
          |
          v
  CBPF frontend --> immutable ModelIR
                          |
                          v
                  Forge execution
                          |
                   Backend contract
                          |
               SolidCraft adapter
                          |
                  CAD runtime
```

The same public modeling interface and neutral IR can be consumed without
SolidCraft, for example to inspect intent. Support in a different CAD
backend requires its own verification. A scripted connector is a test
substitute for the communication boundary, not a second geometry engine.

## 2. Package boundaries

| Owner | Actual source | Responsibility |
| --- | --- | --- |
| Public modeling | [frontend/](../../../src/cbpf/frontend/) | Public objects, operation authoring, exact ownership and root registration |
| Neutral model | [ir/](../../../src/cbpf/ir/) | Immutable geometry and operation descriptions, parameters, references and component relations |
| Shared values | [shared/](../../../src/cbpf/shared/) | Geometry vocabulary, frames and diagnostics |
| Model loading | [model_loader.py](../../../src/cbpf/model_loader.py), [model_compiler.py](../../../src/cbpf/model_compiler.py) | Execute trusted Python in scoped authoring, bind parameters and collect model roots |
| Application | [forge.py](../../../src/cbpf/forge.py) | Configure backend, own session lifecycle, load/execute and expose independent result operations |
| Backend contract | [backend/core/](../../../src/cbpf/backend/core/) | Backend interface and results, neutral execution bookkeeping and assembly planning |
| SolidCraft adapter | [backend/solidcraft/](../../../src/cbpf/backend/solidcraft/) | Plan typed CAD commands, realize model intent, resolve observed topology and validate results |

Frontend depends on IR and shared values, never on a backend client.
IR depends on shared values, not the frontend, execution engine or
transport. Forge coordinates through the backend contract and does not
dispatch on concrete geometry types. The adapter may read neutral IR and
use backend core, but must not import frontend internals. Shared values
do not know the adapter. The import and executor direction rules are
enforced by [static architecture tests](../../../tests/static/test_architecture.py).
Development and documentation tooling are not required to model or
execute a CAD design.

The active package is `src/cbpf`, not the historical `forge/forge.py`.
Historical snapshots are independent source trees; they are not imported
by the active product.

## 3. Model intent, identity and history

A Shape is an authored value, not a SolidCraft body handle. An operation
returns a new Shape and retains its exact preceding ShapeIR and any
operands. Authoring registration identifies the owning component and
the surviving roots. The existing operand contract prepares applications
before committing authoring state; unrelated or invalid operands must
not partly update the roots. A Hole or plastic operation can represent
placement intent without becoming an independent solid.

```text
root ShapeIR -----> cut result -----> fillet result
                       ^                    ^
                       |                    |
                    cutter             edge intent
```

This diagram is authored dependency, not a list of realized SolidCraft
features. These identities must remain distinct:

| Identity | Owner | Meaning |
| --- | --- | --- |
| Authored operand | Frontend and IR | The exact object used in the model, not an equal geometry value |
| Applied operation | IR | The result snapshot that records an application to its exact receiver |
| Material receiver | IR / execution | The continuing body relationship, independent from a particular transient handle |
| Plan index and feature span | Adapter planner | The ordered command indices that realize a demanded applied operation |
| Observed body and feature | Adapter execution | Identities returned by the CAD runtime and validated in the owning scope |
| Geometric reference | IR / adapter topology | Authored reference intent resolved to actual current geometry when necessary |

[Lineage and receiver history](../../../src/cbpf/ir/operations/history.py)
are the existing neutral relationship model. Material dependencies include
receiver and tools. Receiver history traverses only the receiver and
stops at explicit continuity boundaries such as an independent copy or
whole-body repetition. It does not search the private history of a tool
or another component. The history is not proof that a face or edge still
exists.

Exact operation matching is independent of the requesting use.
Pattern selection uses either a legacy index/name or a receiver-history
offset. Change 0366 adds exact fillet/chamfer result eligibility in neutral
pattern intent; other MODIFIER relations are not admitted. The same policy
governs source selection and offset encoding/decoding. Naming for
configuration, cut suppression and geometric references retain their own
rules. SolidCraft still rejects modifier repetition until separately
qualified. See
[solid patterns](../specifications/features/solid-patterns.yml) and
[the S135 review](../../notes/proposals/s135-operation-composition.md).

## 4. Geometry and references

A primitive, sketch, extrusion, revolution or loft describes authored
geometry. A datum or anchor describes a frame and position; it must not
be silently substituted for an actual material face. Parameters and
derived scalar expressions retain their declaration identity and units.
Field-owned unit roles and the shared parameter traversal determine which
inputs must be published; evaluated values do not replace dependencies.

A Face or Reference identifies its exact owning Shape snapshot.
Named sketch vertices and segments refer to authored geometry, not
unconditionally surviving CAD topology. The SolidCraft topology executor
observes current geometry when a selector requires it. It binds exact
face or edge identities and rejects unsupported, lost or ambiguous
references. It does not infer a general topology guarantee from receiver
history.

Current operation-derived edge selection is bounded: the named modifier
selector follows named edge modifications, while the named Boolean join
selector follows a pure ordered join history with independently realized
operands. These are not a general cut/operation reference contract.
The [S134 investigation](../changes/0348-cut-contour-edge-lineage.md)
demonstrates immediate cut face ancestry and connected opening groups
at the SolidCraft boundary, not a public CBPF selector.

## 5. Planning and execution

One ShapeTranslator owns the dependency and copy schedule for a plan.
Operation-family translators produce typed PlannedCommand records and
explicit target/tool dependencies. Planning does not query SolidCraft.
The plan context retains demanded applied feature spans; it is not a
second history database. The current span can contain several commands
for one authored composed cutter. A pattern binds observed feature names
at execution, not frontend guesses or body names.

```text
SolidCraftBackend
  |-- ParameterExecutor
  |-- SketchExecutor
  |-- SolidExecutor
  |     |-- SketchExecutor
  |     |-- SheetMetalExecutor --> SketchExecutor
  |     |-- TopologyExecutor
  |-- AssemblyExecutor -------> SolidExecutor

All executors --> ExecutionContext --> SolidCraft session
```

The backend owns lifecycle, result handles and export coordination.
The execution context owns attempted typed commands, owner-local names
and edit invalidation. The solid executor owns ordered execution and
the BodyExecution ledger. It requests topology or feature observations
only where demanded by the plan. Result normalization and transition
validation are adapter responsibilities; the generic ledger commits
validated body and feature identities together. The topology executor
stages new observations until the validated transition commits.
A failed CAD command is not a promise of rollback or safe retry.
Do not retry an already mutated model silently.

The current ledger records one body transition and optional feature
identity per plan step. A logical operation that needs several CAD
commands must retain the exact ordered feature span. Grouped edge
modification is not an implemented general execution contract.

The session and connector translate typed commands to the runtime
protocol. Scripted connector tests exercise the same adapter boundary.
Backend-specific data never enters the public model IR.

## 6. Components, sheet geometry and saved models

The neutral assembly planner owns authored owner-local poses and
dependency ordering. SolidCraft realizes definitions, linked occurrences
and captured placements in their qualified order. Copy-time inheritance
and a fresh instance pose are distinct; observed membership and occurrence
identity must agree with the intended owner. The assembly is not a
general constraint solver.

Sheet-metal rules, sketches, body history and manufacturing observations
have their own executor and validation. Ordinary-solid composition
capabilities must not be assumed for sheets. A folded shape and an
unfolded manufacturing representation are distinct responsibilities.

Saved SolidCraft models retain supported parameter expressions and
feature relations. Editing a saved model uses its CAD regeneration;
CBPF must not silently replay Python to pretend that a parameter edit
was associative. The specific supported edits are defined and measured
by the relevant functional and backend contracts. Drawings, presentation
and export have separate result responsibilities and do not change the
authored geometry contract.

## 7. Verification and design changes

A functional specification defines the observable required behavior.
The API defines how a user expresses it. Backend specifications describe
the realization and limitations for a particular CAD system. Verification
defines independent expected outcomes; observed exact-revision results
provide evidence. See [traceability](traceability.md) and [verification
authoring](../verification/authoring.md).

Import boundaries and passing individual operations are necessary,
not sufficient, evidence of model composition. Each approved change must
state the affected operation relations, reference lifetime, backend
capability, saved-edit behavior and independent acceptance criteria.
Use the cheapest reliable verification layer, followed by measured
geometry and saved-model checks where the CAD system matters. Review
performance with actual command/query counts and comparable durations.
No passing test may be inferred from a declaration, source inspection or
a different qualified revision.

Design changes need an approved scope and impact assessment before
implementation. Do not add a class or another registry merely for a
directory structure or to work around an unqualified case. Keep
historical decisions in Changes and immutable accepted records.
