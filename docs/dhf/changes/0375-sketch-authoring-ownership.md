# Change 0375 — Sketch authoring ownership

Issue #842, part of #809. Design preparation on accepted DEV
eabcc3e4 and A03b candidate d94b448a. No product implementation before
A03b permanent acceptance. No new CAD behavior or milestone advance.

## Purpose

The author of a sketch needs an ordered collection of curves and
operations in one local coordinate system. The same scope also guards
changes to planar entities and prohibits component placement inside a
sketch. Those callers need the scope, not the implementation of
extrusion, revolution, open chains or sketch patterns.

The existing 626-line frontend/sketch.py implements five public classes
and the context. The first slice separates these responsibilities while
retaining the existing public classes and their behavior. The much
larger component authoring implementation is a separate subsequent
review.

## Ownership and dependencies

| Destination | Responsibility |
| --- | --- |
| frontend/sketches/scope.py | One existing ContextVar, active_sketch and context diagnostic |
| frontend/sketches/sketch.py | Sketch lifetime, entity and pattern registration, completed SketchIR, body construction |
| frontend/sketches/chain.py | SketchChain and OpenSketchChain; exact owner, completion and contour flange |
| frontend/sketches/pattern.py | SketchPattern and SketchProfileSelection; exact owner/index and profile selection |

```mermaid
flowchart TD
    Facade["Public exports"] --> Sketch["Sketch"]
    Facade --> Chain["Chain handles"]
    Facade --> Pattern["Pattern handles"]
    Sketch --> Scope["Single active scope"]
    Sketch --> Chain
    Sketch --> Pattern
    Sketch --> Body["Common Shape"]
    Chain --> Scope
    Chain --> Body
    Planar["Planar primitives"] --> Scope
    Component["Component authoring"] --> Scope
    Sketch --> IR["Neutral IR"]
    Chain --> IR
    Pattern --> IR
```

Arrows show eager runtime dependencies. The chain and pattern handles
refer to their exact Sketch owner using postponed annotations; do not
add runtime imports back to Sketch. The common Shape retains its
existing deferred imports for operations that specifically require
Sketch or OpenSketchChain. Preserve those runtime checks and do not
replace exact type/owner checks with duck typing.

The static dependency inventory lists eleven possible consumers of
the former module. Inspection confirms ten actual consumers. The
Forge entry is unused and should be removed rather than migrated.

| Consumer | Needed dependency |
| --- | --- |
| frontend facade | Sketch and both handle families |
| compilation/compiler.py, frontend/loft.py | Sketch |
| components/component.py, primitives2d/text.py | Active scope query |
| primitives2d/shape.py, primitives2d/contour.py | Scope and context diagnostic |
| bodies/shape.py | Sketch and OpenSketchChain, including deferred imports |
| primitives3d/tapered_box.py, primitives3d/tube.py | Deferred Sketch construction |

Review all current source, test, API/tooling references and external
consumers again at the accepted base. Retain the public cbpf exports
as direct references to the original definitions. Do not introduce
duplicate classes, forwarding implementations or a second scope.

## Sketch lifetime

```mermaid
flowchart TD
    Enter["Enter Sketch"] --> Check{"Unused, no active scope and valid support?"}
    Check -->|No| Reject["Reject without changing active context"]
    Check -->|Yes| Set["Set active context and retain token"]
    Set --> Collect["Author entities and patterns, or one open chain"]
    Collect --> Exit{"Normal exit?"}
    Exit -->|No| Reset["Restore context in finally"]
    Exit -->|Yes| Chain{"Unfinished open chain?"}
    Chain -->|Yes| Invalid["Reject incomplete chain"]
    Chain -->|No| Freeze["Construct immutable SketchIR"]
    Freeze -->|Valid| Register["Register completed sketch"]
    Freeze -->|Invalid| Reset
    Invalid --> Reset
    Register --> Reset
    Reset --> Completed{"Completed intent?"}
    Completed -->|No| Unavailable["to_ir rejects"]
    Completed -->|Yes| Operation["Later body construction when requested"]
    Operation --> Replace["Register body and consume sketch root"]
```

A sketch that exits normally with an unfinished chain fails before
creating its completed intent. The finally block restores the context
even in this case. A general exception during the body of the with
statement likewise does not register a completed sketch. Preserve
these existing failure semantics; do not claim a broader transaction
or rollback than the implementation provides.

## Ordered implementation and acceptance

1. Confirm A03b permanent acceptance and fresh DEV. Verify consumers,
   type annotations, source-based API extraction and test/tooling paths.
2. Relocate scope, chains, pattern handles and Sketch. Keep methods and
   diagnostics; change only imports and the required type-only
   references. Keep pattern construction, body construction and
   registration in Sketch in this slice.
3. Compare relocated definitions against the previous source. Verify
   public export identity and a single ContextVar. Extend the existing
   architecture inventory and enforce the one-way eager dependencies.
4. Existing test_sketch_context.py proves context restoration after an
   exception, no completed intent, nested and reused rejection, and
   subsequent successful construction. Retain those tests. Check whether
   unfinished-chain exit proves both scope reset and absence of a
   completed registered root; add only missing independent coverage.
   Retain the existing open-chain, sheet, pattern, extrusion, revolution
   and reusable-support tests, their identities and assertions.
5. Update the existing software architecture owner map and lifecycle
   diagram, using actual source paths. Review documentation extraction
   and the reader-facing result. Run cheap source checks followed by
   exact-head/base Ready and permanent qualification. Record evidence;
   do not modify an accepted historical snapshot.

This is a proposed bounded design, not an accepted implementation.

## Existing failure evidence review

At A03b candidate 0b51bf92, test_context_restored_on_error in
[tests/unit/test_sketch_context.py](../../../tests/unit/test_sketch_context.py)
checks an arbitrary exception and subsequent successful construction.
The existing test_open_chain_must_finish_and_remain_open in
[tests/unit/frontend/test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py)
checks unfinished-chain rejection and enters a subsequent sketch, so it
already detects a leaked active context. It does not collect roots or
assert the failed sketch has no completed intent. Add a focused root
registration witness: retain one unrelated existing root, leave an open
chain unfinished, verify the expected diagnostic and unchanged roots,
verify to_ir rejects, then complete a fresh sketch and verify the
resulting roots. No new CAD run is required specifically for this
frontend failure contract; full qualification still applies.
