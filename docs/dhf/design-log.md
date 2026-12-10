# Step0137 — Positioned sketch revolution

[Change 0397](changes/0397-s137-positioned-sketch-revolve.md), issue #840. Approved consumer priority: Corner Bracket
(catalog #331). The accepted S136 snapshot 889dc2fc remains immutable.

## Design

For a reusable positioned plane or explicit sketch frame, resolve Axis
as the owner-local Cartesian direction through the authored sketch origin.
Keep standard-plane Axis and legacy offset/AxisLine behavior. Validate
coplanarity in neutral IR; retain symbolic origin coordinates and fixed
rotation. Reuse the current sketch and revolve translators and direct
cut/pattern ownership. No new public signature or IR field.

## Production comparison

Pinned SCPF 92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9 supports the unrotated
closed profile, explicit coplanar axis line, partial/symmetric sweep and
direct cut. The positioned-frame extension is new, not qualified parity.

## Limits and deferred work

Editable rotations are not yet supported for revolve. Face/datum support,
open chains, patterned/multiple profiles and text remain excluded.
Feature-pattern expansion and source-ownership architecture remain
separate workstreams; the consumer priority supersedes their previous
execution order.

## Qualification

Library S137 accepted; immutable snapshot a85f37be, permanent qualification
run 48580297262. See the controlled change for the library evidence and
separate catalog acceptance checkpoints. This does not claim that the
catalog migration has passed.
