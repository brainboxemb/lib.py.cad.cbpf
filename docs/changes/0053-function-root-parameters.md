# Change 0053 — Function-root parameter binding (S31)

Status: proposal for maintainer review. Change 0052 approved the direction,
but not the exact root selection contract. No implementation authorized by
this document alone. S30 is accepted on dev; candidate and permanent qualifications passed.
The separately approved change 0054 replaces pv() with num() in S31.

## User-facing examples

```python
from forge import Circle2D, Rectangle2D, Sketch

def plate(width_mm=60, depth_mm=40, height_mm=10, hole_mm=8):
    with Sketch("Plate") as sketch:
        Rectangle2D(width_mm, depth_mm)
        Circle2D(d=hole_mm)
    return sketch.extrude(height_mm)

model = plate(width_mm=80)
```

The proposed native inputs are width_mm=80, depth_mm=40, height_mm=10 and
hole_mm=8. Recommended initial contract: explicitly assign the function
result to `model`; a bare `plate(width_mm=80)` is ordinary Python and
keeps the existing implicit authoring-root collection without automatic
signature binding. No decorator, Model subclass or registry is needed.
The explicit-only recommendation is pending maintainer review.

An ordinary helper remains ordinary Python:

```python
from forge import Box

def inner_size(width, wall):
    deduction = 2 * wall
    return width - deduction

def model_box(width_mm=60, wall_mm=3):
    return Box(inner_size(width_mm, wall_mm), 40, wall_mm)

model = model_box()
```

The helper's local deduction is an expression, not a separately published
native declaration. Its signature is not rewritten.

## Proposed exact selection rule

- Preserve S29 flat script binding unchanged.
- Recommended: a direct module-level assignment `model = local_function(...)`
  selects the function root. It must have a single statically known, locally
  declared plain function target with no rebinding. Do not bind a bare final
  call, ordinary helper calls, imported/attribute calls, nested functions,
  decorated factories (including `@component`), or async functions. Preserve
  legacy behavior for such unselected calls. Reject ambiguous rebinding of
  the explicit result name or selected function rather than guessing.
- The preprocessor rewrites only the selected call, conceptually to
  `_forge_bind_root(plate, *args, **kwargs)`. Python evaluates the callable
  and arguments exactly once; use inspect.signature().bind(), then
  apply_defaults() and the original call. Preserve positional-only,
  positional-or-keyword and keyword-only semantics. Reject variable argument
  signatures at the selected root until a naming contract is approved.
- Public numeric or symbolic root arguments become named declarations;
  underscore and uppercase inputs remain ordinary values (no new automatic
  declaration). Existing passed symbolic values are preserved rather than
  implicitly frozen; use num() to request a concrete value. Non-scalars pass
  through unchanged. An existing explicit Parameter is passed through with
  its own identity and name (no silent alias or duplicate declaration).
  A non-Parameter symbolic expression passed into a public argument may be
  published under the signature name as a dependent declaration.
- Reject a distinct module declaration and root argument claiming the same
  native name. Preserve the existing native reachability, explicit num()
  diagnostics, dependency order and unit contracts. No implicit float/int
  conversion or re-execution after native edits.
- Required arguments must be supplied by the actual Python call. No CLI
  override syntax or config schema introduced in this step.
- Existing returned Shape/Sketch/Component and implicit root validation stay
  with Forge.load_model; do not make a second geometry construction engine.

## Owners and compatibility

Production Forge 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
frontend/model_factories.py binds function signature arguments and class
fields; it uses a decorator-driven construction contract. S31 preserves the
named-input idea, extends plain function authoring and intentionally does
not clone the production factory/OO machinery. S29/S30 flat scripts and
explicit Parameter stay supported. Scope for components/OO is S32.

Keep model_parser.py responsible for source selection and locations,
model_preprocessor.py for a narrow AST rewrite, model_loader.py for trusted
execution and root selection, and a small root_parameter_binding.py for
signature binding and declaration tracking only if that responsibility
cannot remain readable in the loader. Frontend and IR remain independent
of AST and backend. No changes to frozen snapshots, runtime or production
Forge.

## Qualification

| Layer | Acceptance |
| --- | --- |
| Parser/preprocessor | Exact eligible call forms, no nested/imported/decorated rewrite, source location, one evaluation |
| Signature binding | Defaults, positional/keyword overrides, positional-only/keyword-only, missing args, rejected varargs, names and units |
| Scope | Normal helper locals, module/root identity conflicts, existing Parameter passed through, private/uppercase/non-scalar values, independent loads |
| IR integration | Equivalent flat and function plate fixtures; dependency order, unused and num-only diagnostics; stable root collection |
| Native | Saved plate reopened and width/hole/thickness edited without rerunning Python, verify actual geometry and parameter table |
| Documentation | Real tested examples, source-binding trace, compatibility table and explicit unsupported contracts |

REQ-001/002/003/008/013/021/024/027 affected. No new backend protocol or
OO lifecycle introduced. S32 needs a separate concrete class/occurrence
contract covering inheritance, overrides, component-local names and shared
parent parameter dependencies.

Recommended review decision: explicit `model = plate(...)` only, preserve an
existing Parameter identity, defer variadic root signatures. The alternatives
are not needed for the initial use case and would increase ambiguity. No
implementation of this function-root contract before explicit approval.
