# Design proposal — shared backend execution model, CAD adapters and connectors

Status: maintainer direction raised 2026-12-02; design proposal, not an accepted concrete interface or implementation. Related #210, #228, #229, REQ-012/015/027 and audit PR #230. Based on S51 4588777594e248e9a05aac4eca42eda0901a2b85.

## Observed architecture and gap

The existing Backend ABC (src/forge/backend/__init__.py) defines only whole-model execution, lifecycle, measurement, save and screenshot. It does not expose a common runtime model for operation results, references or observed topology. SolidCraftBackend currently combines owner/component sequencing, declaration and realization, native identity and history bookkeeping, actual queries, selection policies and native command binding. Its ShapeTranslator also contains execution dependency planning. Some of these responsibilities are not inherently SolidCraft-specific.

SolidCraft already separates its native line-based Connector (open/send/receive/close), subprocess implementation, scripted connector, and JSON-RPC SolidCraftSession. EmbeddedConnector implements a direct open/call/close path rather than line transport; both paths enter the same backend. Preserve this S5/S38/S39 proof. Do not force embedded execution through artificial JSON-RPC, and do not give connectors model intent or geometry policy.

## Target direction

    Forge frontend -> neutral IR
                            |
                       Forge Engine
                            |
                    Shared CAD backend
                     execution model
                            |
                  CAD-specific adapter
                  /         |         \
             SolidCraft   Mitcad   other adapter
                  |
             native call interface
              /             \
        protocol/session   embedded host invocation
              |
         transport connector
          /       |      \
      process    remote   scripted

The adapter branches above are alternatives, not sequential execution. Remote is a possible transport, not a claim of existing support in Forge DEV.

| Responsibility | Shared backend | CAD-specific adapter | Connector/session |
| --- | --- | --- | --- |
| Ordered intent realization, dependency and owner scope, result cardinality | Yes | Native operation realization/results | No |
| Runtime mapping from semantic identity to opaque adapter-scoped body/feature/sketch references | Yes | Native handle acquisition/representation | No |
| Query actual current topology | Request and policy | Native query, normalize observed evidence | Deliver request/result |
| Reference selection | Common semantic policy using observed evidence where sufficient | Kernel-specific point/face evaluation, native binding, tolerances | No |
| Through-all intent | Preserve extent and target; no nominal depth | Native through-all or explicitly qualified equivalent; capability failure otherwise | No |
| Parameters, native history, patterns | Shared dependencies and expected semantics | Expression dialect, native edit/feature implementation | No |
| Native commands, document APIs | No | Yes | Protocol framing, transport, invocation |
| Lifecycle, diagnostics, evidence | Shared contract and execution correlation | Native session/operation semantics | Protocol, I/O and transport diagnostics |

Shared runtime model is execution-side state, not another authored model/IR, not a public Model wrapper and not a second CAD kernel. Opaque native handles stay within backend execution scope. Normalized observed data must preserve exact native identity, precision, frame, history/associativity and query capability; do not make unsupported properties look available. The shared policy can compare observed normals, enforce uniqueness, choose the correct scoped body, or request more geometric evidence. It must not infer the actual B-rep from the primitive history, calculate arbitrary intersections, guess picks, or replace native associative placement with coordinates. CAD kernel remains authoritative. Do not invent a universal low-level CAD command vocabulary or translate SolidCraft JSON into another tool's language.

## Concrete first extraction candidate: Hole on current face

1. IR retains receiver and semantic selector/local frame plus symbolic offsets and through-all.
2. Common execution model realizes dependencies and resolves receiver identity.
3. Adapter queries native topology and returns normalized observed planar candidates (opaque handles and supported selection evidence).
4. Shared reference policy evaluates the agreed semantic contract (unique match, ambiguity/missing support; point-local/topmost behavior requires separate decision). Kernel-specific containment/pick resolution is requested from the adapter if needed.
5. Adapter creates native attached point/sketch and native hole, preserving through-all, parameter expressions and history. Observe native feature identity for the next operation/pattern.
6. Shared execution result records provenance and errors; transport simply delivers requests/results.

This is not a request to create a generic geometric simulator. A common selection policy is only common where the semantics/evidence actually agree. For example production v0.30.1's point-local stepped TOP and maximum-area sketch selection are different policies, not interchangeable.

## Incremental qualification

- Finish the bounded S52 consumer regression; avoid a large simultaneous rewrite or changes to frozen snapshots.
- Review shared ownership/model and adapter contract before S53/S54. Start from the actual SolidCraft path and production SolidCraft/Mitcad source comparisons, not a speculative general class hierarchy. Extract only behavior with a clear second use case (e.g. Hole and face-attached Sketch) or verified backend-independent semantics. Keep the Engine a lifecycle/orchestration owner, not a second backend planner.
- Retain the same SolidCraft subprocess and embedded host integration, scripted protocol fixtures and native output evidence. Shared policy tests use normalized observations, not synthetic geometry proof.
- Use one genuine second CAD adapter feasibility case (Box -> edge modifier if supported -> face query -> Hole or attached sketch/through cut, depending on actual native capability). Prove the same authored contract where supported, explicit backend capability errors where not. A stub is not a second real CAD adapter. No forced parity or new native functionality claim.
- Require no frontend/IR dependency on adapters or connectors, no adapter dependency on a different adapter's commands, no connector dependency on IR or geometry policy. Preserve native exact identity and parameter edits on save/reopen, command/history evidence, performance and required full active-step gates.
- Review existing backend contract and result types (integer/string IDs in ExecutionResult and SolidCraft-specific assumptions) before changing any public execution API. No breaking result/connector API change is approved by this proposal.

No source changes or second-adapter qualification claimed by this document. The extraction sequence, interface details, and step allocation remain design review items; do not treat a suggested directory structure as an accepted architecture.
