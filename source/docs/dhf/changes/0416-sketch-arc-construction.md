# Change 0416 — Sketch arc construction (S150)

Refs #947, #957 and #959. The maintainer-approved internal sequence
continues from S149, permanently qualified in 48997829465, source
`b50af99513bc576617e31477f7ccd853191b3bb6`, exact snapshot
`2a5707399d3fef7f4b94767fb1f253e5dcb00f57`. DEV includes its
Markdown-only closeout `046ea9d569cab103c34390b6699922cea18e8603`.

## Objective

Use the existing solver-controlled sketch route for independent
point coordinates, connected arc construction and tangent relations.
Do not calculate a crown endpoint in model code or add a special
crown helper. Retain the existing public API and coordinate-driven
sketch behavior. No catalog changes.

## Scope and implementation order

1. Add a typed internal driving coordinate of an original vertex
   relative to the local origin, X or Y, static length unit. First
   qualify a finite positive coordinate on the intended positive
   branch, including positive saved edits. Signed and zero values
   are refused in the first slice: SolidCraft reports sided
   magnitudes and may normalize negative expressions. Do not claim
   arbitrary signed or crossing-zero edits from these witnesses.
2. Reuse the current exact reference binder and executor. Send
   explicit horizontal/vertical point dimensions without scaling.
   Require driving response evidence and verify final actual point
   identity and local coordinates from the inspected curve member
   and point record. Preserve old size/angle wire output.
3. Qualify simple mixed line coordinates, then a six-vertex closed
   stepped crown in XZ revolved around principal Z. Independent
   radius, radial coordinate, stem radius, height and wall height;
   center alignment and convex branch measured after edits/reopen.
   Verify impossible R<b without a special-purpose geometry rule.
4. Add bounded connected line/arc and arc/arc tangent relationships
   and point-on-curve where exact typed operands and solver evidence
   qualify them. Preserve shared endpoint identities; do not
   silently create multiple relations or widen coincidence.
5. Full Ready, owner merge, permanent evidence and immutable
   snapshot. No dependent S151 code before acceptance.

## Evidence

Direct IR and controlled command/response tests for positive X/Y,
unit roles, duplicate axes, invalid operands, exact binding,
wrong side and malformed point observations. Measured line/crown
and connected tangent witnesses use independent analytic geometry,
not seed positions or generated code as their oracle.

Detailed proposed cases and calculations are in research PR #948,
`docs/notes/research/p2-sketch-relationships-and-arcs-s147.md`.
Pinned SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988`.
No public spelling or broader signed-coordinate contract is approved
by this internal checkpoint.
