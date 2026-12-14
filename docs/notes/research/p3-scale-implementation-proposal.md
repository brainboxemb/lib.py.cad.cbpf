# P3f — Proposed first positive Scale implementation

Design preparation only. S164 remains the active numbered product change.
This note does not authorize implementation, a step number, or new public
syntax. Reconcile with accepted Split semantics and the active DEV source
before allocating P3f.

## 1. Public behavior for review

Use the existing material authoring type and scalar expression system:

```python
from cbpf import Box, Parameter

resize = Parameter("resize_n", 1.25, unit="")
part = Box(20, 10, 4)
model = part.scale(resize)
```

The proposed initial API is
`Shape.scale(factor: Scalar | tuple[Scalar, Scalar, Scalar], *,
origin: tuple[float, float, float] = (0, 0, 0)) -> Shape`.

A scalar scales all axes uniformly. A three-element tuple scales X, Y
and Z independently in the material owner's coordinate frame. The
origin is a literal point in the same frame; default (0,0,0).
Factors are finite, dimensionless and strictly positive. A factor of
one is a valid managed identity transform; it must not discard an
editable factor that can later change. Preserve Parameter/Expression
intent instead of evaluating it at model load.

For example, `Box(20, 10, 4).scale((2, 0.5, 1))` has dimensions
40 x 5 x 4 and its original volume of 800 mm³. Scale applies to the
material geometry, not an occurrence's rigid assembly transform. If
authored inside a component, linked occurrences share that changed
definition; their poses are unchanged.

First candidate: stable scalar material receiver, positive literal or
symbolic factors, fixed literal owner-local origin, no downstream
feature composition promised until verified. A dynamic body collection
is not eligible merely because it initially contains one member.
Explicit negative or zero factors, reflections, non-rigid occurrence
placement, arbitrary symbolic pivot coordinates, configuration, and
dynamic complete-set scaling are separate review items.

The measured associative centre and vertex modes are promising later
extensions, but their public pivot representation should use the
existing semantic reference conventions rather than passing engine
pick dictionaries. The first fixed-point signature does not reserve
or approve a future keyword.

## 2. Compatibility and architecture

The same pinned production SCPF
[0baee90c](https://github.com/brainboxemb/lib.py.cad.scpf/tree/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf)
comparison as the Split proposal found no Scale operation in the
public Shape, frontend operations, body/operations IR, normalizer or
SolidCraft operation owners. No production modification or existing
public signature change is required.

At the S164 Ready head, the existing Shape, parameter units, geometry
lineage, plan, command binding, and BodyExecution owners are sufficient.

- Reuse the frontend consuming material operation pattern. Preserve the
  source in a neutral ScaleIR with factors (dimensionless) and a literal
  XYZ pivot (length). A scalar is normalized to three identical
  factor expressions, not three unrelated parameters.
- Distinguish the neutral transform from occurrence placement. The
  operation has one exact material source and no occurrence IDs.
- The planner owns the supported source histories and cardinality
  boundary. Do not expand a variable producer into observed members.
  Terminal collection results of JointCut, ordinary patterns and future
  Split remain unsupported unless a separate fixed-set/complete-set
  contract is accepted.
- Lower through one managed `solid.scale` feature, using the existing
  scalar expression translation with the unitless role for each factor.
  Bind the observed material name only at execution.
- A valid fixed scalar scale preserves its material identity and exact
  owner. Independently validate changed/created/removed effects and
  inventory, require the feature, and record the old handle as consumed
  and the same handle as the new live result in BodyExecution.
- Use the existing definition-before-placement assembly execution
  sequence. The pinned SolidCraft command's fixed point is interpreted
  in world coordinates and mapped into the selected body's first frame;
  anisotropic factors remain along definition axes. Definition-local
  authoring before placements is the correct natural boundary, not a
  frontend conversion to engine coordinates.

The pinned SolidCraft implementation also applies backend-specific numeric
and semantic constraints. In [the Scale replay implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/doc/src/eval.rs#L31050-L31122),
each evaluated factor must satisfy `1e-9 < factor < 1e6`, and the
participant list is resolved by individual body names. The neutral
positive-factor contract must not promise successful execution outside
the adapter's supported range. Preflight known initial values in the
adapter. Run 49329896095 now verifies saved invalid edits at 0, -1
and both numeric endpoints, with exact recovery on a later valid edit.
Nonidentity Scale also drops affected standard thread records: the
[engine implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/doc/src/eval.rs#L21979-L22015)
explicitly warns because scaled thread geometry no longer represents its
standard diameter and pitch. Threaded sources and associated metadata
are therefore outside the proposed first acceptance scope until their
contract is reviewed.

The evidence in [p3-split-scale-result-contract.md](p3-split-scale-result-contract.md)
distinguishes fixed material participants and dynamic sets. The owner
frame and linked-placement cases passed with world-to-definition pivot
mapping; the dynamic-pattern counterexample remains open.

## 3. Ordered implementation and acceptance (pending review)

| Package | Acceptance evidence |
| --- | --- |
| Authoring/IR | Uniform and per-axis factors, exact source and symbolic dependencies, positive finite initial factors, valid identity factor, literal finite pivot; reject invalid or cross-owner intent. |
| Source | Explicit model and independent implicit roots, file/memory equivalence, unitless factor roles and pivot length roles. |
| Planner | Stable scalar source and exact transform role; reject ambiguous result sets and unsupported combinations before CAD commands. |
| Adapter | One managed feature, exact receiver identity, no foreign effects, unchanged body ownership; malformed response cannot commit the ledger. |
| Geometry | Exact affine bounds and determinant-scaled volume on asymmetric stock, off-origin pivot, uniform and anisotropic factors, source/factor changes and repeated save/reopen. |
| Identity | Create with factor one, change to nonidentity and back, retain feature and source identity. |
| Definition | Shared component geometry with two independently translated/rotated linked occurrences, source height and factors editable, poses and unrelated witness unchanged. |
| Regression | Rigid transformations, mirror, material and occurrence patterns, joint cut and accepted Split behavior unchanged. |

## 4. Separate capability questions

A convex two-piece Split has evidence for stable named half-space
identity under edits, but scaling a complete partition and scaling a
selected side are different public demands. A concave split can change
its body count without becoming invalid. Do not expose a blanket
`split(...).scale(...)` guarantee based on a fixed two-piece test.
The direct-engine fixed split member probes are research only.

Associative bounding-box centre and vertex references are measured
but remain outside the initial fixed-point public proposal. Factor-one
replay is verified by run 49328470003; retain the managed transform even
when its initial bounds do not change. Run 49328972364 independently
shows that a third member introduced by an upstream concave Split is
not included in a pre-existing fixed-name Scale feature. Do not equate
these fixed participants with a complete-set transform. Invalid saved
factor edits are verified at the engine level by run 49329896095.
General nonuniform scaling across independently oriented definitions
remains a distinct acceptance question. Preserve
counterexamples and scope a later review to the observed behavior. No alternative framework or synthetic mesh
transformation is needed.
