# Change Request 0483 — S0200 geometry-independent extrusion taper

| Item | Definition |
| --- | --- |
| Status | Approved scope, implementation candidate |
| Baseline | Accepted S0199 DEV `b42ac80d5eb5ce9d2da6161cf7cf61e5ac5d2a1e`, snapshot `d512c0c8` |
| Category | Architecture correction with observable modeling behavior |
| Request | [#450](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/450) |
| Consumer | [Honeycomb Grille #695](https://github.com/brainboxemb/catalog.cad.cbpf/issues/695) |

## 1. User problem and intended behavior

Taper is a property of an extrusion, not of a rectangle or circle.
The designer draws a closed material region and extrudes it with a
signed angle. The drawing method must not decide whether taper is allowed.
The current model-definition guard rejects otherwise valid sketches
based on their entity types, count, dimensions and selection method.
The SolidCraft 0.79.0 octagon and joined housing probes (53309911777)
demonstrate the concrete failure of this restriction.

The existing API stays unchanged:

```python
with Sketch("Section") as sketch:
    Polygon2D([(-20,-50), (20,-50), (50,-20), (50,20),
               (20,50), (-20,50), (-50,20), (-50,-20)])
model = sketch.extrude(12, taper_deg=-30)
```

A rectangle authored as four lines must behave like Rectangle2D. A
selected closed region may contain several contours, curved segments or
a hole. Explicit region selection and existing sketch pattern selection
use the same meaning as straight extrusion. An independent planar
profile uses the same extrusion operation. Addition and subtraction
retain their existing receiver and result-count rules. Positive taper
expands away from the sketch plane; negative contracts. Zero is straight;
an initially zero angle parameter remains editable.

## 2. Scope and compatibility

Remove only the profile-type, entity-count, sketch-dimension, pattern
and selection restrictions imposed by taper itself. Keep existing
closed-profile, source ownership, region selection and material-result
rules. Keep finite one-sided extent, finite angle strictly between
-90 and 90 degrees, and the existing signed symbolic-distance restriction.
Symmetric, interval, through-all, To Next and shifted/reference extents
are not added in this step. Invalid offset geometry (such as a vanishing
region) must fail rather than silently fall back to another profile or
straight extrusion. The actual CAD operation determines feasibility.

No claim that all possible sketch topology or taper combinations work
follows from admission at model definition. Existing SolidCraft region
and result limits continue to apply. MitCAD remains experimental; no
adapter expansion is requested. Existing rectangle, circle and TaperedBox
models require no migration. No sketch chamfer operation is introduced.

Production SCPF v0.30.9 exposes the specialized Shape.taper(from_z,
inset) for a box; do not adopt that as a generic modifier. CBPF retains
its existing signed extrusion argument. This is a correction to CBPF,
not a new production SCPF API.

## 3. Design

R6 in the S176 object-model audit established a common solid operation
and source contract. S0199 still contains a conflicting geometry-type
decision in ExtrudeIR.__post_init__. Both Shape2D.extrude and
Sketch.extrude already call frontend.operations.extrusion.create_extrusion.
ExtrudeIR owns closed-source and extent validation. The SolidCraft
ExtrudeTranslator already forwards taper, the original sketch, observed
curve groups or explicit selected regions, and the normal receiver
binding to ExtrudeCommand. No new translator or geometry dispatch is
required. Remove the special admission branch; retain the genuine
extent checks. Existing side-datum limitations are independent and
unchanged. Do not change the ordinary extrusion region resolver or
introduce a geometry kernel to predict offset intersections.

## 4. Implementation and verification plan

1. Update ExtrudeIR validation and its error message. Review existing
   adapter constraints and preserve normal profile/receiver lowering.
2. Extend existing frontend and translation tests to show equivalent
   profiles, mixed entities, explicit selection and angular dependencies
   are admitted without geometry-specific decisions. Keep existing
   invalid extent/unit tests.
3. Execute equivalent rectangle/path geometry, a curved slot and a
   selected annulus, including saved angle, distance and sketch edits.
   Measure independent volumes and cap areas. Test the actual two-sketch
   housing join and an applied cut. Preserve existing tolerances.
4. Update both extrusion API descriptions and finite-extrusion
   specifications and verification records. Distinguish tested geometry
   from the general source contract.
5. Full Draft, Ready and Extended checks; controlled DEV merge,
   permanent verification and exact immutable S0200 snapshot.
6. Adopt the accepted snapshot for the Honeycomb Grille and verify
   the complete first stage. No catalog root promotion or unrelated
   Split Clamp Block work is part of this step.

## 5. Acceptance

One shared extrusion path regardless of drawing primitive; no whitelist,
loft, generated duplicate contour or alternative taper implementation.
Verify exact sketch selection, angle expression and receiver identity
through the existing commands. Check analytic geometry before and after
saved edits. Existing test identities and assertions remain. Record any
unsupported CAD combination separately with concrete evidence, without
reinstating a profile-class whitelist.

## Draft failure review — run 53311603510

Static, unit and source integration passed. Five of six new native
region cases passed (path, polygon, rounded rectangle, annulus and
joined housing). The tapered cut case failed before sending its cut:
SketchTranslator tried to resolve a literal Box datum from symbolic
stock dimensions. The failing owner is the existing sketch attachment
path, not angle translation. The revised cut test uses an equivalent
100 × 100 × 30 mm stock made by a straight sketch extrusion, retaining
all size, angle, depth, volume, cap, bounds and native cut checks.
The original parameterized Box attachment is investigated independently
against S0199 with an ordinary straight cut; do not broaden S0200 to
change datum support. An existing tangent-chain chamfer test also logged
a failure before the parallel run stopped; its cause has not yet been
established. Compare that exact test on S0199 and the candidate. Docs
and composition evidence failed as a consequence of incomplete native
verification. No acceptance criterion is relaxed.
