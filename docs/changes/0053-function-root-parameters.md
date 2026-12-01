# Change 0053 — Function-root parameter binding (S31)

Status: proposal for maintainer review. Change 0052 approved the direction,
but not the exact root selection contract. No implementation authorized by
this document alone. S30 must be accepted before final S31 qualification.

## User-facing examples

```python
from forge import Box, Circle2D, Rectangle2D, Sketch

def plate(width_mm=60, depth_mm=40, height_mm=10, hole_mm=8):
    with Sketch("Plate") as sketch:
        Rectangle2D(width_mm, depth_mm)
        Circle2D(d=hole_mm)
    return sketch.extrude(height_mm)

model = plate(width_mm=80)
```

The proposed native inputs are width_mm=80, depth_mm=40, height_mm=10 and
hole_mm=8. A second spelling, a final standalone call `plate(width_mm=80)`,
may use the existing implicit authoring-root collection. No decorator,
Model subclass or new model registry is needed for this slice.

An ordinary helper remains ordinary Python:

```python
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
- Only a final direct module-level call to a locally declared plain function
  is eligible. Accept an expression statement or assignment to the reserved
  result name `model`. No rewriting imports, attribute calls, nested functions,
  decorated factories (including `@component`), async functions or arbitrary
  helper calls elsewhere. A rebound root identifier is not eligible.
- The explicit `model = plate(...)` form is unambiguous. For the bare call,
  require that it is the only root model invocation; reject ambiguous
  combinations with earlier independent authored roots rather than guessing.
  This changes some formerly ordinary final helper calls; review this rule
  explicitly before implementation. If that compatibility cost is unacceptable,
  use explicit `model = plate(...)` only.
- The preprocessor rewrites only the selected call, conceptually to
  `_forge_bind_root(plate, *args, **kwargs)`. Python evaluates the callable
  and arguments exactly once; use inspect.signature().bind(), then
  apply_defaults() and the original call. Preserve positional-only,
  positional-or-keyword and keyword-only semantics. Reject variable argument
  signatures at the selected root until a naming contract is approved.
- Public numeric or symbolic root arguments become named declarations;
  underscore and uppercase inputs remain ordinary values. Non-scalars pass
  through unchanged. An existing explicit Parameter is passed through with
  its own identity and name (no silent alias or duplicate declaration).
  A non-Parameter symbolic expression passed into a public argument may be
  published under the signature name as a dependent declaration.
- Reject a distinct module declaration and root argument claiming the same
  native name. Preserve the existing native reachability, explicit pv()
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
| IR integration | Equivalent flat and function plate fixtures; dependency order, unused and pv-only diagnostics; stable root collection |
| Native | Saved plate reopened and width/hole/thickness edited without rerunning Python, verify actual geometry and parameter table |
| Documentation | Real tested examples, source-binding trace, compatibility table and explicit unsupported contracts |

REQ-001/002/003/008/013/021/024/027 affected. No new backend protocol or
OO lifecycle introduced. S32 needs a separate concrete class/occurrence
contract covering inheritance, overrides, component-local names and shared
parent parameter dependencies.

Review choices: explicit-only versus final bare call, existing Parameter
alias behavior, and whether variadic root signatures should remain deferred.
