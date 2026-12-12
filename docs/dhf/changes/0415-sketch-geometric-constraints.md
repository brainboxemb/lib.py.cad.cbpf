# Change 0415 — Sketch geometric constraints (S149)

Status: internal implementation under the maintainer-approved S147–S153
sequence (#959) and continuation instruction on 2026-12-12. Refs #947,
#957. S148 source `4d7e994ee098ea086ba3751521c17af0a9647dcb`,
permanent qualification 48993678186 and exact snapshot
`c175260fcf0f8975ec43a867f9c8ddfbd88277ed` verified.

## Objective and impact

Add typed horizontal, vertical, coincident, parallel, perpendicular and
equal relationships to the existing internal solver-seed sketch contract.
No new public API or consumer migration. Retain the S148 wire format when
no geometric constraints are authored, and the legacy draw route unchanged.
The proposed public authoring remains subject to review.

Reuse owner-local references, observed curve and endpoint binding, and
existing sketch executor. H/V applies to a straight curve or two points;
coincident to distinct points; parallel/perpendicular to two straight
curves; equal to two lines or two supported circular curves. The origin
is a point, not an arbitrary curve. Reject malformed, duplicate/reversed
or incompatible relationships. Allow empty anchors or dimensions only
when geometric constraints are explicitly authored; no implicit fixed
coordinates. Preserve the existing seed source scope.

## Ordered implementation and acceptance

1. Add immutable neutral constraint records and owner-local validation.
   Test operand categories, exact serialization, duplicate rejection and
   old behavior using direct IR.
2. Bind observed references through the existing sketch route. Use explicit
   H/V and pair commands with redundancy refusal. Apply anchors, declared
   geometric constraints, then driving dimensions. Verify new constraint
   identity, solved status and final zero DOF. Coincidence can also merge
   free points in SolidCraft; initially refuse unqualified merge replies
   rather than claim preserved point association. Qualify explicit
   coincidence with origin or a protected point first. Broader point
   merging remains an explicit follow-up within the step if required.
3. Add controlled command/reply tests. Qualify open chains, equal circles,
   center alignment, and a closed rectangle through independent geometry
   and saved edits. Test conflicts without weakening existing checks.
4. Full Ready qualification, owner merge, permanent evidence and immutable
   snapshot. No dependent S150 implementation before acceptance.

See the design corpus in the existing capability matrix PR #948
(`docs/notes/research/p2-sketch-relationships-and-arcs-s147.md`).
Pinned SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988` provides command schema
and source evidence, not CBPF execution evidence. Point-coordinate
dimensions, tangent and general projected references remain outside S149.
