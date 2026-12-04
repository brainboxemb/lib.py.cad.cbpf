# Step0009 design log — Oriented object references

Status: candidate. [Change 0027](../docs/changes/0027-oriented-object-references.md), #56.
Base: S8 dev 97d9db66fd603cc7e5ebfc27fafbff14d6130274, qualification 46479576859.

## Decisions

- User approved named owner references and automatic direction matching,
  including the original cylinder bottom following its turned axis.
  Shape exposes eight shared properties; no per-primitive registry.
- Reference contains an immutable owner snapshot and selector; its frame
  resolves the point and orientation. Local named datums differ from
  world-oriented Anchor selectors. Cylinder canonical frame rotates +Z to
  the authored axis using the shortest rotation.
- Mating aligns X tangents and opposes outward Z normals. A center/origin
  uses the canonical +Z normal. Attach returns a new child; no implicit
  Boolean. A cutter with a center datum can straddle the parent surface.
- AttachmentIR retains target and child references. A child datum must
  belong to the exact source intent. Native lowering computes effective
  primitive geometry and uses the existing result binding; no Engine or
  connector changes. A parent snapshot can be used as a construction
  reference without independently creating its geometry.
- Move and at preserve the attached primitive's local frame and transformed
  constructor origin. Composite origin remains the authored left origin.

## Temporary limitations

| ID | Limitation | Review trigger |
| --- | --- | --- |
| S6-L01 | Single surviving native body and preserved target identity | [#44](https://github.com/brainboxemb/lib.py.cad.forge.DEV/issues/44), before independent objects and Components |
| S6-L03 | Primitive placement/attachment is resolved before native history; composite move authors history | Native reference and feature proofs |
| S7-L01 | No general rotate or AxisLine API | Concrete transform, revolve or pattern use case |
| S8-L01 | Explicit composite bounds anchors deferred; curved bounds datums may be virtual | Result bounds and topology review |
| S8-L02 | No independent align, parameters or native dependencies | Separate approved design steps |
| S9-L01 | Named references on primitives only; six local cardinal datums plus origin/center; no oriented corners/edges, custom handles or offsets | Concrete mounting and composite use cases |
| S9-L02 | Attachment child box must resolve to Cartesian axes; no reattachment | Arbitrary rigid-body history proof |
| S9-L03 | Immutable snapshot references, not native persistent references or topology selections | Native reference/parameter edit proof; REQ-012/013 remain deferred |

## Compatibility

Production Forge main e9ed359ca5721873094f18cb392045ade419d4c1 uses
child.attach(target, parent=Anchor.TOP, child=Anchor.BOTTOM, offset=(0,0))
and limited native edge-reference lowering. S9 uses
child.attach(target.right, child.bottom), an intentional source API change.
No legacy overload or offset alias is provided. S8 Anchor, at, move and
Boolean contracts remain unchanged; named references add local orientation.
Native attachment geometry is resolved from the IR rather than claiming
the production native edge-reference behavior. Previous snapshots remain
frozen. Native qualification pending.
