# Change 0056 — Associative rectangular sketch patterns and profile selection

> Public pattern signatures are superseded by approved [change 0059](0059-pattern-api.md).
> Earlier native evidence remains valid; the internal IR and lowering are unchanged.

Status: maintainer approved roadmap and implementation on 2026-12-01.
S33 owns sketch patterns (rectangular, circular, mirror) and typed derived
counts; S34 owns profile selection. S35–S37 tracked in canonical plan.
Individual suppression requires native qualification, not emulation.

## Evidence and production compatibility

Production Forge 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
frontend/sketch.py already offers sketch.rectangular_pattern(source,
count=, spacing=, count2=, spacing2=, direction=, direction2=,
alignment=, alignment2=, reversed=, reversed2=). It returns a sketch
operation object. Existing extrude(profiles=[(x,y),...], exact_regions=)
supports numeric profile points. Preserve the familiar operation name
and profiles terminology, but do not copy all implementation limitations
or the separate exact_regions flag without reviewing the region contract.

SolidCraft 0.50.0 probe #156, run 46734914026 (artifact 15533533957):
one centered seed circle, 9x7, 76 mm pitch, exact attached face, actual cut
volume. Changing pitch to 70 mm preserved all 63 IDs at their grid locations.
Increasing columns to 11 made 77 profiles, retaining the 63 existing curve
IDs at their original centered locations. Native profiles="all" cut grew
63→77; an explicit curve selection excluding two initial holes remained 61.
Therefore explicit selection is static by observed IDs, not a dynamic
all-except relationship. Follow-up run 46738101243 (artifact 15536428610)
passed 128 native tests and proved save/reopen with 77 preserved IDs.
Reducing 11x7 to 7x7 preserved 49 surviving IDs; native all cut reduced
to 49 holes. The explicit cut returned a native recompute error because
its selected curve c50 was deleted. Never silently reselect removed
profiles or claim a dynamic exclusion feature from the native schema.

## Proposed user contract

```python
from forge import Box, Circle2D, Faces, Sketch

nx_count = 9
ny_count = 7
pitch_mm = 76
hole_mm = 20

board = Box(840, 540, 15)

with Sketch("Hole grid", plane=board.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed, count=(nx_count, ny_count), spacing=pitch_mm,
        alignment="center",
    )

model = board - sketch.extrude(through_all=True)
```

The dedicated sketch contains only hole profiles. Default all-profiles
extrusion follows the entire native associative pattern, including later
new instances. Do not silently use all profiles if the requested subset
contains only certain regions of a mixed sketch.

Candidate exact subset forms (separate review):
```python
model = board - sketch.extrude(
    through_all=True, profiles=grid.exclude([(0, 0), (8, 6)])
)
model = board - sketch.extrude(
    through_all=True, profiles=grid.select([(0, 0), (8, 6)])
)
```

Indices are zero-based in the authored initial grid, not XY pick points.
For centered alignment, changing count may change the zero-based index
of surviving curves; after native edit explicit selections follow their
original curve identities, not re-evaluated Python indices. Both explicit
forms select a fixed initial set; do not imply dynamic complement on later
count expansion. If the desired meaning is dynamic all-except, defer it
until a native pattern association/suppression mechanism is proven. A
removed selected curve may invalidate a native feature; diagnose rather
than synthesize a replacement. Preserve native exact region point
selection as an independent explicit input form (not pattern indices).

Initial native scope: one closed seed circle, X/Y grid, fixed or symbolic
unitless integral count and length pitch, existing sketch-local direction
conventions, centered alignment proved by the MFT case. Qualify alternate
alignments, reversed directions, multi-curve profiles, chained patterns
and mixed-region selection separately. Do not emulate a pattern by
generating N circles in Forge.

## Individual pattern-instance suppression (required MFT use case)

Maintainer explicitly confirmed that omitting individual holes is required.
Distinguish suppression of a pattern instance itself from a static
extrusion profile selection. Candidate spelling, qualify before exposing:

```python
grid = sketch.rectangular_pattern(
    seed, count=(9, 7), spacing=76,
    alignment="center",
    suppress=[(0, 0), (8, 6)],
)
```

A suppressed position should not create a hole; other instances should
remain associative. Do not equate this with the already proven fixed
curve-list selection. SolidCraft 0.50.0 and 0.52.0 describe schemas for
sketch.pattern.rectangular and solid.pattern.rectangular expose no direct
per-instance suppression/skip argument. Investigate sketch.construction
on observed generated curve identities as a possible native mechanism:
does toggling the construction flag remove the profile while retaining
the pattern, and does it survive pitch/count edits and save/reopen?
Also verify newly added instances participate in an all-profiles cut,
count reductions do not invalidate surviving exclusions, and define
behavior if an excluded instance disappears and later returns. Test
suppression of the seed separately. Do not promise these capabilities
until measured. Centered grids require an explicit stable index/identity
policy across count changes. No manual circle expansion, hidden geometry
repair or static-list fallback disguised as associative suppression.

## Derived count and unit cancellation

The current neutral operand_units() treats division as dimensional
numerator / unitless divisor. MFT size-driven count requires length/length
to be unitless:

```python
width_mm = 700
margin_mm = 40
pitch_mm = 76
nx_count = cadmath.floor((width_mm - 2 * margin_mm) / pitch_mm) + 1
```

Candidate: when result role is unitless and both operands have the same
explicit canonical dimension, resolve them in that dimension and preserve
the ratio expression. Keep length / unitless -> length unchanged; reject
incompatible or ambiguous dimensions. Prove native cancellation,
mm/cm conversion, floor and count edit before claiming support. No general
dimensional algebra or implicit num() flattening.

## Architecture and qualification

Sketch owns seed and pattern authoring order; neutral IR records pattern
source identity and typed scalar inputs. Backend translator emits native
pattern command, binds returned curves from actual observations, maps
initial grid indices using inspected local geometry, not assumed return
order. Profile selectors refer to semantic region/pattern intent; backend
resolves actual curve/loop IDs. Keep parameter unit role traversal aware
of count versus spacing, and no backend IDs in frontend. No new CAD
kernel or tessellation fallback.

| Layer | Acceptance |
| --- | --- |
| Frontend | Active sketch/source ownership, positive integral counts, limits, direction/alignment; invalid or repeated indices |
| IR | Pattern source and ordered operation, neutral count/spacing roles; no generated-circle expansion |
| Connector | One seed draw, one native pattern, actual identities mapped; selected profile lowering; no guessed IDs |
| Native | MFT 9x7 at 76, 20 mm holes, closed body and volume, pitch/count edits, selected set, save/reopen, error/reduction behavior |
| Docs | Executable MFT examples; all versus fixed subset semantics; native edit evidence and limits |

REQ-002/008/012/013/014/021/024/027 affected. S33 includes circular patterns
and mirror, with typed local source references and observed curve binding.
S34 handles explicit region selection; S35 handles solid history patterns.
Arbitrary chaining and suppression semantics require measured native proof.
Native mixed-unit derived-count probe 46738946687 passed 132 backend tests.
Implement unit cancellation in IR with explicit dimensional checks.
