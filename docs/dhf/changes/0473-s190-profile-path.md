# Change Request 0473 — Sweep, Pipe and Coil

[S0190](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1190) · Additive modeling API · [Capability issue #947](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/947)

## Purpose and compatibility

On S0189 a designer cannot carry a profile along an open sketch or
describe a helical solid directly. Add three ways to create Shape3D
values. Existing models require no migration. Use the
[design study](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0659668df36770e0fd0d7205120afb1dbaabd08/docs/notes/planning/p5-profile-path-features-contract.md)
and the [19 command cases](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1189)
on SolidCraft 0.77.0 as command evidence only.

## Public contract

Use keyword arguments and optional name=None for each result.

```python
body = profile.sweep(path=guide, scale=2)
rod = guide.pipe(d=10)
tube = guide.pipe(d=10, wall=2)
spring = Coil(d=40, section_d=2, pitch=8, turns=3)
custom = section.coil(axis=Axis.Z, height=20, pitch=8)
```

- Follow Shape3D.path_pattern for guide ownership. A completed Sketch
  contains one open straight line or a line with a tangent circular arc.
  Reuse Sketch.chain and Path2D. Sweep starts with one closed profile
  at the guide start. Positive dimensionless scale defaults to 1 and
  specifies the end size relative to the start.
- Pipe uses Tube's outer diameter d. Omit wall or pass None for solid
  stock. An inward wall must satisfy 0 < 2 * wall < d.
- Coil uses positive centerline diameter d and circular wire diameter
  section_d. Sketch.coil takes its position and section from one closed
  radial profile. Both use Axis.Z by default and support only that axis.
  Supply exactly two positive quantities among pitch, turns and height.
  Preserve the selected pair as independent expressions. Height equals
  pitch times turns, including fractional turns. For the circular example
  the helix rises 24 mm and the model spans Z = −1 to 25 mm. Account for the section separately
  when checking overall bounds.

## Implementation and acceptance

1. Test Sketch and Coil authoring and neutral intent without a CAD engine.
   Reject invalid dimensions, units, quantity counts, guide ownership and
   unsupported axes before modifying the model. Preserve parameter identity.
2. Follow Sketch.revolve for profile ownership. Bind the ordered guide
   through the existing SolidCraft path-pattern sketch observation.
   Keep the open-guide rule local. Test command mapping independently,
   including curve order, missing identities, omitted wall and the exact
   supplied Coil pair. Built-in Coil needs no synthetic sketch.
3. Reuse Shape3D operations and the existing execution ledger. Verify
   a downstream operation and an unchanged witness. Keep command fields
   in SolidCraft translators. Leave generic Pattern, Mirror and MitCAD
   unchanged. Exclude twist, rails, arbitrary 3D guides, additional
   section modes and unmeasured application modes.
4. Qualify public models independently of the direct probes. Check
   straight scaled volume A L (1 + s + s²) / 3, circular and annular
   area times guide length (20 + 15π mm for the tangent case), and
   bounds and volume for both Coil sections and all three pairs.
   Edit independent inputs, save, reopen, restore and verify references.
   Check invalid edits and recovery. Preserve all earlier tolerances.
5. Update API examples and changelog. Require full Ready, permanent DEV,
   Extended, matching archive and completion review before closing.
