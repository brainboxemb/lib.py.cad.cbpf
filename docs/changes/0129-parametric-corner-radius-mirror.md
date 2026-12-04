# Change 0129 — Step0089 parametric corner radii and native mirror

Maintainer priority 2026-12-04; #369. Accepted S88 #387 at
0b9c1877f2238d093aa5161864de3a7c914bed23; permanent 47369960371 passed,
snapshot/step0088 74f30885639a48e56c8cd56db1b4f5de35c5a62d verified.

## Ordered investigation

1. Retain the actual rounded cross from CAD f18a58b9, with explicit
   radius expressions and atomic size/wall/depth rows (80,4,3),
   (60,2,2), (100,6,4), (80,4,3). Fit stays 0.25; guide depth is
   deliberately excluded from this isolated base. Compare no mirror,
   one mirror, and three mirrors with exact three-point arc control.
   Check saved document reopen, analytic volume, bounds, closure,
   native arc radii, actual mirror commands and inspected constraints.
2. Isolate native lowering versus native solver by replaying the
   actual failing command stream without Forge, including the
   fillet virtual corner and mirror constraints. Capture the precise
   failure and constraint identities; no expected-failure waiver.
3. Derive a fix only from the evidence. Preserve Path2D radius syntax,
   exact geometry, symbolic parameter edits, semantic curve names and
   native mirror semantics. Do not prescribe an implementation before
   identifying the cause or silently approximate the shape.
4. Qualify the isolated regression, broader sketch/parameter tests,
   full exact-head and permanent gates and immutable snapshot. The
   catalog consumer comparison remains separate.

For h=size/2, a=12.6265625+fit+wall, b=9.9909375+fit+wall,
ro=min(6,min(a,b)-0.01), ri=min(10,h-max(a,b)-0.01), the independent
quadrant area is h*(a+b)-a*b+(1-pi/4)*(ri^2-2*ro^2).
All original rows retain ro=6 and ri=10: moving corners, not changing
numerical radii, expose the defect. Add a separate radius-edit regression
if needed to verify the eventual solution. Keep existing named contour,
edge provenance and sketch fillet contracts intact.

No production Forge or external CAD edits. No new public contract.

## Additional control: directly authored whole cross

Maintainer request 2026-12-04: compare the full twelve-corner cross drawn
as one Path2D with twelve native fillets and zero mirrors against the
quadrant-based paths. No internal seam lines or origin corner. Identical
analytic full volume, bounds, radii, saved rows and tolerances. This is a
diagnostic, not a change to the public API or the CAD consumer.
The first native run 47371574449 reproduced the identical k10/k11/k15/k16
flip on a single quadrant; mirror is not necessary to trigger it.
