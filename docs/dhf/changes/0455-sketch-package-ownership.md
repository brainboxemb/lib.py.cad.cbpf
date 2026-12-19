# Change 0455 — Sketch package ownership

**Status:** Proposed design; implementation not started. Maintainer requested this Change on 19 December 2026. No milestone number allocated.

**Category:** Internal architecture correction. Existing issue [#842](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/842), parent #809, related object-model audit #947 and Change 0454. Source baseline: DEV `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4` (accepted S185). The original A04a proposal of 9 December already identified this problem and was not implemented. Reuse that proposal; do not create a duplicate issue.

## Objective

Give sketch construction, scope management, open chains, patterns and profile selection clear owners in the frontend. A developer should be able to locate the implementation from the domain name and understand each module without knowing the historical order in which features were added.

A sketch is not a planar primitive. It owns geometry and operations in a local coordinate system and supplies completed profiles or guides to solid operations. Its source belongs in a sketch package, just as components and bodies have their own packages. This correction must address the dependencies as well as file placement.

## Existing design and defects

At the inspected revision, `src/cbpf/frontend/sketch.py` contains 675 lines and five classes. It manages the active sketch, entity registration, open chains, patterns, profile selection, extrusion, revolution and sheet-metal creation. Planar geometry imports its private context variable and error function. In the opposite direction, Sketch imports Shape2D locally to check pattern source identity. The existing `active_sketch()` query is already sufficient for reading the active scope, but not all callers use it.

The S185 audit identified the file and resolved its duplicate solid creation path. It did not resolve the previously documented package ownership finding #842. The accepted S185 source and evidence remain immutable.

## Proposed design

```text
frontend/
  sketches/
    __init__.py
    sketch.py
    scope.py
    chain.py
    pattern.py
    selection.py
```

| Current responsibility | Proposed owner | Required change |
| --- | --- | --- |
| Sketch construction, entity and operation ownership, completion | sketches/sketch.py — Sketch | Move the existing class; retain public methods, exact ownership, ordering and registration. |
| Active sketch, scope diagnostics | sketches/scope.py | Move the one existing ContextVar and scope query; provide an explicit internal scope interface for entry, restoration and diagnostics. Remove external imports of private context state. No second registry. |
| Open chain construction and completed chain | sketches/chain.py — SketchChain, OpenSketchChain | Move both related classes; keep chain lifecycle, local coordinates and exact completed-chain identity. |
| Pattern handle | sketches/pattern.py — SketchPattern | Move the handle; retain exact owning sketch and operation index. Pattern authoring and registration stay with Sketch unless the impact review establishes a better existing owner. |
| Profile selection | sketches/selection.py — SketchProfileSelection | Move the selection value; retain selection and exclusion semantics. The separate module is a proposed owner; review whether the existing issue's combined pattern/selection owner is simpler before implementation. |
| Solid creation from sketches | existing frontend/operations and body owners | Keep Sketch's public modeling methods. Reuse the S185 creation/extrusion paths. Review the current Revolve and sheet creation logic and repeated sheet-rule construction against existing operation owners before deciding whether extraction is warranted. No new operation hierarchy. |

```mermaid
flowchart TD
    Facade["Public cbpf exports"] --> Sketch["Sketch"]
    Facade --> Chain["SketchChain / OpenSketchChain"]
    Facade --> Pattern["SketchPattern"]
    Facade --> Selection["SketchProfileSelection"]
    Sketch --> Scope["Single sketch scope"]
    Sketch --> Chain
    Sketch --> Pattern
    Sketch --> Selection
    Chain --> Scope
    Pattern --> Selection
    Planar["Planar shapes / components"] --> Scope
    Sketch --> Solid["Existing solid creation and extrusion"]
    Chain --> Solid
    Sketch --> IR["SketchIR and operation IR"]
    Chain --> IR
    Pattern --> IR
    Selection --> IR
```

The diagram shows intended eager dependencies, not all calls or type annotations. Chain, pattern, selection and scope must not eagerly import the concrete Sketch class. Sketch must still validate exact Shape2D/SketchPattern source identity; review the existing deferred Shape2D import and its callers rather than weaken that check or introduce a speculative base class. Package initialization must not recreate an eager import cycle; use direct imports from actual owners, and preserve the existing public facade's exact class objects.

### Sketch lifecycle

```mermaid
flowchart TD
    Enter["Enter unused Sketch"] --> Check{"No active sketch; support owned?"}
    Check -->|No| Reject["Reject without changing scope"]
    Check -->|Yes| Set["Set active sketch and keep reset token"]
    Set --> Work["Collect entities and operations or an open chain"]
    Work --> Exit{"Normal exit and complete chain?"}
    Exit -->|No| Reset["Restore scope; no completed sketch root"]
    Exit -->|Yes| Freeze["Construct immutable SketchIR"]
    Freeze -->|Valid| Register["Register completed sketch"]
    Freeze -->|Invalid| Reset
    Register --> Restore["Restore scope in finally"]
    Restore --> Body["Later solid creation uses completed sketch"]
```

Preserve current rejection of nested and reused contexts, unfinished chains and foreign pattern sources. Preserve independent planar values outside an active sketch, in-place movement of sketch-owned entities, and the existing solid creation and root-registration transaction. Review error handling for failed final registration before editing; do not change unrelated public behavior.

## Impact analysis

The static architecture allowlist has eleven potential callers of the old module. All eleven were read at the pinned DEV revision; ten have actual imports.

| Current caller (under src/cbpf) | Observed dependency | Proposed migration |
| --- | --- | --- |
| frontend/__init__.py | All five public classes | Direct class exports from their owners. |
| compilation/compiler.py | Sketch | sketches/sketch.py |
| frontend/operations/loft.py | Sketch | sketches/sketch.py |
| frontend/components/component.py | active_sketch | sketches/scope.py |
| frontend/primitives2d/text.py | active_sketch | sketches/scope.py |
| frontend/primitives2d/shape.py | _ACTIVE, _scope_error | Existing scope query and internal diagnostic interface; no direct ContextVar access. |
| frontend/primitives2d/contour.py | _scope_error, active_sketch | sketches/scope.py |
| frontend/bodies/shape.py | Sketch, OpenSketchChain, including deferred imports | Actual class owners; preserve deferred runtime dependencies where required. |
| frontend/primitives3d/tapered_box.py | Sketch, deferred | sketches/sketch.py |
| frontend/primitives3d/tube.py | Sketch, deferred | sketches/sketch.py |
| forge.py | No actual old-module import | Remove stale allowlist permission; no application code change. |

The root `cbpf/__init__.py` imports the frontend facade. Public usage such as `from cbpf import Sketch, SketchChain, SketchPattern` must not change.

Before production edits, finish the method-level impact review of the five classes and helpers, exact direct and deferred imports across the repository, API metadata and generated source links, tests, examples, tooling and catalog consumers. The table above proves the inspected product import sites, not that every consumer or string-based reference has been checked. Record each affected method and its retain/move/change/delete decision here; identify any justified exception before implementation. Do not treat this proposal as a completed impact analysis.

The neutral IR and SolidCraft adapter are not proposed for relocation by this Change. Inspect their sketch contracts for impact; any necessary correction outside the approved design must be identified before implementation, not silently added as a local patch.

## Documentation and compatibility

Use ordinary engineering English in all affected docstrings. For example, the Sketch module describes creating sketches and managing their geometry and operations; avoid opaque terms and the prohibited descriptive word 'native'. Update the current software architecture with the actual class relationships, ownership, scope lifecycle and source paths. Update existing API metadata and architecture inventory as necessary; do not create a parallel documentation system.

No new public feature, signature, unit, diagnostic code, serialized IR schema or runtime capability is proposed. Remove `frontend/sketch.py` after migration; no forwarding module or duplicate class definitions. Confirm actual use of the old internal path before removal. If a supported consumer requires it, document the compatibility decision for maintainer review before implementation. Historical snapshots remain unchanged.

## Acceptance criteria

1. Review and approve the complete method and caller impact analysis and target package design before editing product code. Resolve or explicitly record remaining ownership questions.
2. The old frontend-root sketch module and retired imports are absent from active source; there is one active scope and no external private context-variable access. Current static architecture checks enforce actual allowed dependencies and the retired path. No new CI stage.
3. All five public classes retain their existing signatures and exact export identity. Existing source examples, model roots, parameter dependencies, IR serialization, operation identity and diagnostic codes are preserved.
4. Verify normal completion, exception and unfinished-chain restoration, nested/reused contexts, wrong-owner entity/pattern/selection refusal and exact completed-chain usage. Reuse existing tests, adding only missing independent assertions. Preserve existing test IDs and qualified geometry coverage.
5. Verify independent planar geometry, sketch-owned geometry, pattern/mirror and profile selection, extrusion/revolution, Loft and open-chain sheet-metal creation, plus applicable component and primitive consumers at the cheapest adequate test layer. Do not add a feature-specific MitCAD path.
6. Review actual source diff and documented responsibilities, including deleted paths and justified retained dependencies. Passing tests or moving files alone is insufficient. Run existing exact Ready/permanent qualification before integration acceptance under repository policy; no weakened gate.
7. Update the existing issue #842, architecture documentation and current audit/plan with the accepted revision and evidence. Do not represent this Sketch correction as completion of the whole architecture assignment.

## Boundaries and status

This is the first requested follow-up correction, not a replacement for the original architecture assignment or a decision to narrow that assignment. No production edits, test edits, runtime upgrade, MAIN promotion, snapshot change or S186 functional implementation are authorized by this design record alone. No test results are claimed. Maintain existing change-first review and obtain approval of the completed design and impact analysis before implementation.
