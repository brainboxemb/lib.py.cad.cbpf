# Software architecture

**Current S136 software structure, including Changes 0366, 0368, 0372, 0373 and 0374.**
The original review baseline is product source `9a0900da24c7ba1a045ec890f1c3857aa93a5851` (S133).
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

The following dependency view shows allowed directions between functional
owners, not a call sequence. An arrow means that the caller may depend
on the target's interface. It does not grant blanket permission for
every individual import.

```mermaid
flowchart TD
    Facade["Public facade: cbpf/__init__.py"] --> Frontend["Frontend: authored model and parameter expressions"]
    App["Application: Forge"] --> Compiler["Model compilation"]
    App --> Contract["Backend contract"]
    Compiler --> Frontend
    Compiler --> IR["Neutral IR"]
    Frontend --> IR
    Frontend --> Shared["Shared values and diagnostics"]
    IR --> Shared
    Contract --> IR
    Contract --> Shared
    Adapter["SolidCraft adapter"] --> Contract
    Adapter --> IR
    Adapter --> Shared
    Adapter --> Runtime["SolidCraft runtime protocol"]
```

The backend implementation supplies the contract; the application invokes
the configured implementation through that contract. Frontend and IR
never depend on a concrete backend. The root facade has no CAD math
implementation: it exports the frontend module itself.

| Owner | Actual source | Responsibility |
| --- | --- | --- |
| Public modeling | [frontend/](../../../src/cbpf/frontend/) | Public objects, operation authoring, exact ownership and root registration |
| Common body facade | [frontend/bodies/shape.py](../../../src/cbpf/frontend/bodies/shape.py) | Authored body identity, composition, placement and operation entry points; primitive constructors depend on this common class |
| Authored references | [frontend/references/](../../../src/cbpf/frontend/references/) | Ordered named contour references, edge selector normalization, construction-plane and axis-line intent; no observed CAD topology |
| Scalar authoring | [frontend/parameters/](../../../src/cbpf/frontend/parameters/) | Public symbolic expressions, declaration tracking, CAD math, compensation and conversion of authored edits |
| Neutral model | [ir/](../../../src/cbpf/ir/) | Immutable geometry and operation descriptions, parameters, references and component relations |
| Shared values | [shared/](../../../src/cbpf/shared/) | Geometry vocabulary, frames and diagnostics |
| Model loading | [compilation/](../../../src/cbpf/compilation/) | Execute trusted Python in scoped authoring, bind parameters and collect model roots |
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

### 2.1 Scalar authoring (Change 0368)

```text
frontend/parameters/
  __init__.py       exports the existing scalar authoring interface
  expressions.py   Parameter, Expression, scalar conversion and tracking
  cadmath.py       seven symbolic math functions
  compensation.py  per-side manufacturing compensation
  edits.py         ordered set() intent, with final-root ownership check
```

`from cbpf import cadmath` exposes the actual frontend module; the
root package contains no separate cadmath.py. Component constructor and
instance parameter binding stays in
[components/parameters.py](../../../src/cbpf/frontend/components/parameters.py).
These responsibilities are not the same as neutral expression evaluation
or SolidCraft parameter commands.

```mermaid
flowchart LR
    API["Public Parameter / cadmath / grow / shrink"] --> Expr["expressions.py"]
    Math["cadmath.py"] --> Expr
    Comp["compensation.py"] --> Expr
    Edits["edits.py"] --> Expr
    Edits --> Scope["authoring: final-root check"]
    Expr --> Scalar["IR: ScalarIR / ParameterIR"]
    Edits --> EditIR["IR: ParameterEditIR"]
    Scalar --> Model["ModelIR validation"]
    EditIR --> Model
```

The public interface must reference the same class and function objects,
not parallel implementations or forwarding functions. The static
architecture inventory enforces actual file paths and allowed imports;
the export identity test in
[tests/unit/test_cadmath.py](../../../tests/unit/test_cadmath.py)
checks the facade against the owning implementation.

### 2.2 Compilation flow (Change 0372)

The five compilation modules now have a single owner: `compilation/`.
The parser selects source candidates; the preprocessor inserts binding calls;
the loader executes them in a scoped namespace; the compiler collects and
validates the final model. Signature binding distinguishes library factories
from ordinary model-author functions by their top-level package identity,
not the location of the binding module. Compilation depends only on the
frontend, neutral IR and shared values; it never imports Forge or a backend.

The file and memory loading routes share the same compiler.
[Forge.load_file_model](../../../src/cbpf/forge.py) reads source bytes,
then delegates to load_model. Model compilation executes trusted Python;
it is not a security sandbox and does not start a CAD session.

```mermaid
flowchart TD
    File["Python file"] --> Read["Forge.load_file_model: read bytes"]
    Read --> Load["Forge.load_model: scoped imports"]
    Memory["Source text or bytes"] --> Load
    Load --> Compile["compiler.py: collect_roots context"]
    Compile --> Parse["loader.py / parser.py: parse and find root calls"]
    Parse --> Preprocess["preprocessor.py: insert parameter bindings"]
    Preprocess --> Exec["Execute trusted Python with declaration and num tracking"]
    Exec --> Verify{"Declarations and final-root rules valid?"}
    Verify -->|No| Error["ForgeError: model load or definition"]
    Verify -->|Yes| Root{"Explicit model?"}
    Root -->|No| Implicit["Collect surviving roots; reject missing model"]
    Root -->|Yes| Explicit["Validate selected root or assembly members"]
    Implicit --> Validate["Construct ModelIR: owners, parameters, configurations, edits, drawings"]
    Explicit --> Validate
    Validate -->|Invalid| Error
    Validate -->|Valid| Intent["Return neutral ModelIR"]
```

Source owners:
[model_loader](../../../src/cbpf/compilation/loader.py),
[model_compiler](../../../src/cbpf/compilation/compiler.py),
[model_preprocessor](../../../src/cbpf/compilation/preprocessor.py),
[root_parameter_binding](../../../src/cbpf/compilation/root_parameter_binding.py)
and [ModelIR](../../../src/cbpf/ir/model.py).
The parameter and ownership tracking contexts are scoped to model authoring.
The return value retains declared dependencies, not runtime body handles.

### 2.3 Body ownership (Change 0373)

The single common Shape facade lives under `frontend/bodies/`, not
`primitives3d/`. Primitive constructors, sketch extrusion, loft and
components use the same body type. Shape depends on the existing
Operand/Application protocol, ownership registration and neutral intent;
it does not initialize concrete primitive packages. The placed Hole and
plastic types appear in annotations only. Existing primitive package
exports refer directly to the same Shape object.

```mermaid
flowchart LR
    Primitive["Primitive constructors"] --> Body["bodies/shape.py: Shape"]
    Sketch["Sketch / loft"] --> Body
    Components["Component authoring"] --> Body
    Body --> Operand["Operand / Application"]
    Body --> Ownership["Authoring registration"]
    Body --> IR["Neutral ShapeIR"]
```

Change 0373 established body ownership. Change 0374 moves authored
edge selection into the reference owner; operation application, capture
and registration remain in Shape. Further extraction must preserve
atomic application registration and exact source identity.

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

### 3.1 Applied-source selection

The frontend selection path in
[Shape._pattern_source](../../../src/cbpf/frontend/bodies/shape.py)
and the neutral history owner are separate from backend realization.

```mermaid
flowchart TD
    Start["Feature pattern request"] --> Source{"Exact source operand supplied?"}
    Source -->|No| Legacy["Resolve optional named Feature or body-pattern mode"]
    Source -->|Yes| Owner["Validate owner and reject simultaneous named selector"]
    Owner --> Match["Walk exact receiver history: operation_matches"]
    Match --> Policy["Filter by pattern eligibility"]
    Policy --> One{"Exactly one eligible application?"}
    One -->|No| Invalid["Reject missing or ambiguous application"]
    One -->|Yes| Encode["Encode legacy source index or exact operation_ref offset"]
    Legacy --> IR["BodyPatternIR"]
    Encode --> IR
    IR --> Decode["Decode with same requesting-use policy"]
    Decode --> Backend{"Qualified adapter lowering for selected source?"}
    Backend -->|No| Unsupported["Backend translation diagnostic"]
    Backend -->|Yes| Plan["Typed plan with demanded feature span"]
```

The distinct material-only default used by suppression is not replaced
by pattern eligibility. S136 identifies a modifier result, but the
SolidCraft planner still rejects its repetition. This is a deliberate
limit, not a fully implemented feature-pattern extension.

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

### 4.1 Authored reference normalization (Change 0374)

[Named references](../../../src/cbpf/frontend/references/named.py) owns
ordered contour collections and selector normalization. [Provenance](../../../src/cbpf/frontend/references/provenance.py)
reads the bounded authored contour history. The [construction plane](../../../src/cbpf/frontend/references/construction_plane.py)
and [axis line](../../../src/cbpf/frontend/references/axis_line.py)
convert authored scalar coordinates to neutral intent.

```mermaid
flowchart TD
    Body["Shape modifier or sheet forming"] --> Select["Normalize authored edge selector"]
    Select --> Kind{"Selector kind"}
    Kind -->|Union| Members["Resolve each member in order"]
    Members --> Select
    Kind -->|Vertex or profile| Read["Read only the requested collection"]
    Read --> Match["Match exact source/index or name; expand wildcard"]
    Match -->|Missing or foreign| Error["Reject before registration"]
    Match -->|Valid| Intent["Normalized Edges"]
    Kind -->|Other| Intent
    Intent --> Apply["Shape creates operation IR and registers result"]
```

The reference owner has no runtime dependency on concrete body or
primitive constructors. Shape supplies its authored collections only
when requested; ambiguous unused collections do not affect selection.
No selector here queries the CAD system.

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

### 5.1 Backend execution flow

The application chooses when to execute. The SolidCraft coordinator
validates model scope and declares parameters before dispatching to
the appropriate executor. A single sketch has a separate result path;
an independent planar profile is rejected until extruded or represented
as a named sketch.

```mermaid
flowchart TD
    Execute["Forge.execute(ModelIR)"] --> Context["SolidCraftBackend: create execution context and executors"]
    Context --> Validate["Validate sheet scope, materials, parameter plan"]
    Validate --> Declare["Declare and verify model parameters"]
    Declare --> Kind{"Root kind?"}
    Kind -->|Single SketchIR| Sketch["Sketch execution"]
    Kind -->|Independent ProfileIR| Reject["Unsupported operation"]
    Kind -->|Components or placements| Assembly["AssemblyExecutor: definitions, occurrences, local plans"]
    Kind -->|Solids| Solid["SolidExecutor: ShapeTranslator.plan_model"]
    Assembly --> Local["Local solid execution where required"]
    Solid --> Step["Bind target/tool and demanded references"]
    Local --> Step
    Step --> Call["Record and execute typed command"]
    Call --> Check["Observe topology and validate response / transition"]
    Check -->|Invalid| Failure["ForgeError: do not claim a committed transition"]
    Check -->|Valid| Commit["Commit validated BodyExecution and topology bindings"]
    Commit --> More{"More local plan steps?"}
    More -->|Yes| Step
    More -->|No| Finish["Complete local or assembly result"]
    Finish --> Config["Apply requested configuration"]
    Config --> Edits["Apply ordered parameter edits"]
    Edits --> Views["Apply exploded view for assembly if requested"]
    Views --> Result["Remember execution and return Design"]
    Sketch --> Result
```

This diagram condenses operation-specific branches; it is not a claim
that every typed command has the same response shape or that all CAD
mutations can roll back. The actual owners are
[SolidCraftBackend.execute](../../../src/cbpf/backend/solidcraft/backend.py),
[SolidExecutor.execute](../../../src/cbpf/backend/solidcraft/executors/solid.py),
[ExecutionContext](../../../src/cbpf/backend/solidcraft/executors/context.py),
[TopologyExecutor](../../../src/cbpf/backend/solidcraft/executors/topology.py)
and [BodyExecution](../../../src/cbpf/backend/core/execution.py).
Parameter-edit failure invalidates the execution context; a failed CAD
mutation is not safe to retry on the same body.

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

### 6.1 Ordered parameter edits

A model author supplies valid initial geometry, including the original
instance required by a pattern. A sequence of set() calls records edits
to the final model, rather than rerunning its constructor or Python
script. Automatic suppression is available only within its qualified
scope and does not permit arbitrary invalid initial counts.

```mermaid
sequenceDiagram
    participant M as Model author
    participant F as Frontend parameters
    participant I as ModelIR
    participant E as SolidCraft executors
    participant C as CAD runtime
    M->>F: Construct valid initial model
    M->>F: model.set(length_mm=...)
    F->>F: Check final root and append edit intent
    F->>I: Final roots and ordered edit batches
    I->>I: Resolve parameters and expected edit values
    E->>C: Declare parameters and realize original geometry
    loop Ordered edit batches
        E->>C: Apply parameter edit and regenerate
        C-->>E: Changed values and errors
        E->>E: Validate against expected values
    end
    E-->>M: Design result only after successful execution
```

The edit conversion is owned by
[frontend/parameters/edits.py](../../../src/cbpf/frontend/parameters/edits.py);
neutral validation by
[ir/parameter_edits.py](../../../src/cbpf/ir/parameter_edits.py);
execution by
[ParameterExecutor](../../../src/cbpf/backend/solidcraft/executors/parameters.py).
The native expression translator retains symbolic dependencies in typed
command fields; numeric snapshots obtained through num() are explicitly
different from editable geometry expressions.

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


## 8. Source organization improvement program

The directory tree below shows the product organization described by
this revision, including the reference ownership change. It is not a
proposed final architecture.
Package initializers are omitted except the public root; ellipses stand
for existing modules not listed individually.

```text
src/cbpf/
├── __init__.py          Public modeling exports
├── __main__.py          Command-line entry point
├── forge.py             Application and execution coordination
├── run_log.py           Execution logging
├── compilation/         Source parsing, binding, loading and compilation
├── frontend/
│   ├── bodies/          Common authored body and operation application
│   ├── components/      Definitions, occurrences and component properties
│   ├── features/        Feature capture
│   ├── parameters/      Scalar expressions, math and authored edits
│   ├── primitives2d/    Planar constructors and common planar values
│   ├── primitives3d/    Solid constructors and placed feature operands
│   ├── references/      Authored contour names, planes and axes
│   ├── transformations/ Rotation arguments
│   ├── authoring.py     Root and component ownership
│   ├── sketch.py        Sketch scope, entities, patterns and operations
│   └── ...              Configuration, coordinates, loft, operand protocol,
│                        and presentation
├── ir/                  Neutral model, geometry and operation definitions
├── backend/
│   ├── core/            Shared backend contracts and execution bookkeeping
│   ├── solidcraft/      Commands, translators, executors and CAD connection
│   └── mitcad/          Separate adapter
└── shared/              Geometry values and diagnostics
```

The S136 baseline had 233 Python files. This revision has 237,
including package initializers. File count is not a quality measure:
new package initializers are expected. The important change is clearer
ownership and dependency direction.

| Work package | Current design and remaining work |
| --- | --- |
| A01 — scalar authoring | Frontend parameters own expressions and CAD math. Public exports retain their implementation identity. |
| A02 — compilation | Parsing, loading, preprocessing, binding and compilation have one package owner. |
| A03a — bodies | Shape is no longer a primitive. Its application and registration responsibilities remain in the common facade. |
| A03b — references | Authored geometric references belong to one package, which owns named selector normalization. |
| A04 — sketches and components | [Sketch scope and handles (#842)](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/842) and [component factory ownership (#843)](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/843) have separate design proposals. Neither is part of this source revision. |
| A05 — neutral IR | The 25 modules directly in the IR root include shape.py, which still combines body, operation, placement and reference responsibilities. Establish a coherent domain map without breaking type identity or serialization. |
| A06 — backend | Audit coordinator, connection, topology and presentation ownership against the existing command, translator and executor boundaries. |

The approved program in [issue #809](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/809)
requires a dependency-based destination map before each migration.
Avoid generic mixins, duplicate registries, unnecessary compatibility
modules and directories without an identifiable owner.

Each slice must retain the existing public authored API, serialized
intent, diagnostics, test IDs, CAD command sequences and qualified
geometry. Establish a source-level proof of moved definitions and
object identity before full exact-head qualification. Update this
document and the relevant dependency or execution diagrams with the
implementation. Record the observed results in the change record.
Do not mix new modeling behavior with organization work. Existing
snapshots are not changed.
