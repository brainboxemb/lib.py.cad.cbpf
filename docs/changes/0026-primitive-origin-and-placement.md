# Change 0026 — S8 primitive origin and absolute placement

Status: implementation authorized in design discussion 2026-11-30; candidate
details below require review before acceptance. Refs #52. S7 is the frozen
baseline (f1b6f70370c95d2f638d2932d826575b435bb381).

## Public contract

- Anchor is a neutral geometric value, selecting min/mid/max of the oriented
  primitive's axis-aligned bounds independently on each axis. CENTER is the
  default. All 27 positions have names; existing directional and corner names
  and UP/DOWN aliases are preserved. INNER_BOTTOM requires topology and is
  deferred. Anchor addition is commutative; CENTER is neutral. Repeated or
  opposing nonzero selectors on one axis raise a structured ForgeError during
  model definition, before backend execution.
- Box, Cylinder and Sphere accept keyword-only anchor (Anchor or existing
  lowercase string value). For curved shapes combined anchors may be outside
  the actual surface. Cylinder half-extent on axis i is
  h/2 * abs(u_i) + d/2 * sqrt(max(0, 1-u_i**2)), with normalized direction u.
- move(x=0,y=0,z=0) remains relative and immutable.
- at(x=0,y=0,z=0,*,anchor=None) places one primitive absolutely, never
  accumulating previous moves. Omitted coordinates are zero. Candidate choice:
  omitted anchor uses the constructor datum (local origin); explicit anchor
  places that selected datum without changing the persistent local origin.
  The old Forge defaults to CENTER even after a non-center constructor anchor.
  Explicit anchor=Anchor.CENTER preserves that old behavior. This is a
  deliberate migration difference to review. Shape-to-shape at is excluded.
  Composite at is deferred until its origin contract is reviewed.
- attach and Boolean operations stay separate: attachment specifies a geometric
  dependency, + / - / & determines the operation. Neither attach nor align is
  implemented here. Face/topology references, independent component ownership,
  assembly joints, rotations and parameters remain later proofs.

## IR and implementation

Keep centered geometry, store the constructor Anchor and the world position of
that local datum in ShapeIR. CENTER is omitted from inspection JSON for unchanged
S7 evidence; non-center anchor is explicit. Resolve the centered position
analytically in neutral IR, not in each backend. Explicit at datum is resolved
into the origin position for literal dimensions; no dependency or native feature
is claimed. Backend consumes the computed center and existing native primitive
commands; no extra move command, engine, connector or Boolean changes.
REQ-001/002/010/024/025/027 affected. #44 remains open. Production comparison
pinned at b115b13ae7164dcbda48ee6910bd019b5c330fa3.

## Qualification

Independent S8 snapshot, S7 untouched. Test all named anchors and composition
errors, absolute/relative order, retained constructor origin, explicit override,
curved/principal/arbitrary orientations and backend command positions. Add
executable API examples, independent IR and connector fixtures, native volume and
bounds checks. Run shared CI. No native evidence claimed before qualification.
