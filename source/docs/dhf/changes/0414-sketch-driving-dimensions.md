# Change 0414 — Sketch driving dimensions (S148)

Status: internal implementation checkpoint under the maintainer's 2026-12-12
continuation instruction. No new public modeling API is approved by this step. Refs #947, #957, #138 and #780.
Baseline S147 accepted source `4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed`,
permanent primary 48987547239, Extended 48988217324 and exact snapshot
`5f94f6a52167a715a8070691ccbcc8e0c4a5b528` passed. The S147
closeout #961 is integrated at `08c1fa2d3ca85f26ad9349ef53d2b1cc7c3cc47d`.

## Objective and public design decision

Deliver the shared driving-dimension semantics required by the approved
S147–S153 plan: length, radius, diameter, angle and signed arc sweep.
Preserve existing explicit-coordinate geometry, names, expressions,
constructors and model behavior. Do not silently relax fixed coordinates
or introduce a consumer-specific arc calculation.

The proposed public direction is owner-scoped selection and one dimension
operation, rather than a different solver API for each curve type.
Production Forge already uses `sketch.segment(profile, index)` and
`sketch.length(segment, value)`. Retain that meaning and review named
member selection and a typed general dimension operation, for example:

```python
with Sketch("Section", plane=Plane.XY) as sketch:
    profile = Path2D([
        Start(0, 0), LineTo(20, 0, name="base"),
        ArcTo(end=(20, 20), through=(30, 10), name="round"),
        LineTo(0, 20, name="top"), Close(name="side"),
    ])
    sketch.solve_geometry(profile)
    arc = sketch.segment(profile, "round")
    sketch.dimension(arc, kind="radius", value=radius_mm)
    # Additional placement and geometric relations are needed.
```

This is proposed syntax, not an available or fully constrained modeling
example. The exact opt-in spelling, handle interface and convenience
methods require review. The sketch must distinguish numeric initial
geometry from driving coordinates. Until sufficient placement and
geometric relationships are explicitly authored and qualified, no
promise of a usable closed solid is made. Do not infer the remaining
constraints from this example.

First qualify the common neutral dimensions and controlled solver
binding on simple bounded geometric sources. If public exposure cannot
be made complete without S149, keep the S148 change internal and record
the approved public composition in S149–S151 instead. This is a proposed
checkpoint choice, not permission to change public syntax without review.

## Design impact and compatibility

Use the S147 `SketchReferenceIR` addresses within the existing SketchIR
owner. Separate immutable length-valued and angle-valued dimension
records, or an equivalent typed record design which uses the existing
static field unit roles. Use the existing parameter walker and
expression representation. A dimension with a declared scalar is a
driving relationship, not measured output. No second point/curve graph
or backend identity in the neutral representation.

Require the exact owner and original curve type, finite valid value
domain, and nonconflicting dimension kinds. Length applies to a
straight curve; radius and diameter are alternative size dimensions
on circular curves; angle applies to line orientation; sweep to an
open circular arc. Any broader operand combination requires its own
evidence. Preserve signed angles, arc orientation and endpoint roles.
Reject zero or full-turn arc sweep and nonpositive size; do not
substitute radius for an ellipse half-axis. Numeric seed opt-in must
not discard a symbolic legacy coordinate expression. Existing sketch
serialization must be identical when no relations are authored.

Backend lowering uses the existing sketch translator/executor, ordered
observed curve identities and SolidCraft dimension commands. Never
guess identifiers. Explicit dimension kind and expression, no global
sketch scaling and no redundant-to-driven fallback. Inspect the result's
parameter identity, expression, measured value, unit, solve status and
remaining degrees of freedom. A valid intermediate solve is not an
accepted fully constrained closed profile. Keep seed and declared
placement behavior distinct; `locate: true` must not consume
degrees of freedom needed by later relations.

No new geometry kernel, alternate registry, public constraint framework
or production Forge change. No catalog source or migration. No changes
to existing public signatures without the reviewed contract.

## Production and upstream comparison

Pinned production Forge `bd9f4a4749c72be115eec78637ebf75667770cb1`
establishes owner-scoped segment selection, line length and orientation
relations in SketchRelationsIR. Preserve its supported usage semantics;
general circular radius/diameter/sweep and seed-vs-driving separation
are extensions requiring verification, not assumed production parity.
Existing coordinate-driven CBPF arcs and contours remain compatible.

Pinned SolidCraft 0.61.0 `4779e45a4dc7e81bded1b43a708281fc55cd3988`
dimension schema and typed creation tests establish available commands,
reference forms and response fields. They do not establish CBPF
translation or saved model behavior. The detailed 20-case corpus and
source comparison are in the [S148 design review](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/issue/947-solidcraft-capability-matrix/docs/notes/research/p2-sketch-driving-dimensions-s147.md).

## Ordered work and acceptance

1. Confirm exact DEV base and S147 acceptance. Implement the internal
   dimension contract under the approved continuation; retain the proposed
   public spellings for separate review.
2. Add independent cheap tests for supported curve kinds, typed unit
   roles, expressions, owner/member identity, size conflicts, signed
   angles/sweeps and invalid inputs. Existing wire compatibility and
   all negative assertions remain unchanged.
3. Implement the smallest common neutral representation and command
   path. Controlled reply tests bind returned opaque IDs and validate
   driving response, unit, expression and solve evidence. Reject missing
   or contradictory evidence and unsupported kinds without fallback.
4. Qualify simple actual SolidCraft witnesses: line length and heading,
   circular radius or diameter, signed arc sweep, and saved parameter
   changes with explicit bounded placement. Use independent analytic
   endpoints, measurements and area/volume where the accepted profile
   is closed. Establish that each requested dimension remains driving,
   not redundant or measured. Check reopen and logical endpoint identity.
   Do not require the broader S149 constraint API to qualify S148.
5. Apply normal focused cheap gates, full Ready qualification, owner
   merge policy, permanent primary and exact immutable snapshot. Record
   measured acceptance and remaining restrictions. No weakening tests.
6. S149 adds reviewed geometric relation kinds; S150 qualifies connected
   arc construction using shared semantics; S151–S153 cover composition,
   association and integrated closed-solid verification. No dependent
   implementation before S148 permanent evidence and archive.

## Internal checkpoint boundary

The first integration uses an optional immutable SketchDimensionsIR on
SketchIR. All sources in this initial related sketch are explicitly declared
numeric seeds (one or more circles/unrounded contours, or a standalone line
chain). Mixed coordinate-driven/seed sources, patterns, generated fillets,
face-attached or other associative supports remain deferred. Fixed point
anchors are explicit owner-local vertex/center references; no implicit fixed
point or calculated driving coordinate. The solver must report zero remaining
freedom before a finished related sketch can be consumed. A standalone line
witness may be verified as a sketch without producing a solid. Use existing
SketchTranslator and SketchExecutor, not a second model execution route.
The existing side-datum calculation cannot use an initial circle diameter as
a solved extent; explicitly refuse it for a related sketch. Public handles,
seed opt-in syntax and general geometric constraints remain for review.

## Seed topology correction

Focused run 48990809838 passed 1653 unit tests, 479 source integration
cases and three measured circle/line cases. The arc/chord case failed:
a seed center on the origin was implicitly made coincident, making radius
redundant. SolidCraft's documented `connect` default joins newly drawn
points by coordinate proximity, including to the origin. Related seeds
therefore disable automatic point connection as well as line inference.
Adjacent contour runs and closing vertices use observed endpoint references
from the authored boundary order instead. Independent seeds are not joined
merely because their coordinates agree. Preserve the existing coordinate-
driven draw commands and all measured arc assertions.

The expanded clockwise witness also exposed canonical native arc endpoint
order differing from authored order (runs 48991800115 and 48992047220).
Observe the actual seed arc before binding adjacent vertices or anchors;
record reversed endpoint aliases only for an unambiguous exact match.
Check the directed closing chord, both geometric arc endpoints, radius,
signed sweep and volume independently. Do not rely on an assumed engine
arc orientation or change the authored parameter sign.

## Deferred

General point-coordinate and point-to-point dimensions, ellipse axes,
measured/reference parameters, tolerances, generated members, projection
and arbitrary partially constrained downstream solids. Do not confuse
these with the first dimension scope. The closed crown witness requires
additional explicit point/center relations and belongs in S149–S150.
