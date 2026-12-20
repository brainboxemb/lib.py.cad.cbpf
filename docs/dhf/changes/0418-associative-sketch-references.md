# Change 0418 — Associative sketch references (S152)

Refs #947 and #959. S151 #974 permanent primary 49008713788 and
Extended 49009421672 passed. Accepted source
`e6a5caf5c12a32df29f7502ef6478049de394b90`; exact immutable
snapshot `42fa64ea4f6e0f0e04eba1e37db20210438014fb`.
DEV includes S151 closeout #976 at `8ed04719d8aa3c01b2f031604b30163253726409`.

## Objective and compatibility

Add a bounded internal live construction projection from an exact earlier
direct extrusion root's original sketch curve. The source and receiver
are unshifted direct extrusions of separate sketches in the same standard
plane. The source is nonconsuming and remains an independent body.
Initially support an original circle or straight contour member,
one exact projected curve per source declaration, and point-on-curve
as the first projected solver operand. Keep projected slots separate
from authored entity slots and profile membership. No public spelling,
catalog migration, general construction authoring, face-loop/material
projection, cross-occurrence reference, or arbitrary transforms.

Do not widen the existing related-sketch standard-frame scope. Do not
copy source coordinates, create another source extrusion, select by
name/equality/nearest geometry, or add a new sketch execution route.
Explicitly refuse unsupported source/consumer and lost/ambiguous links.
Existing coordinate-driven face attachment retains project_edges=false.

## Ordered implementation

1. Typed immutable source projection and target projected-curve address;
   exact eligible source shape/member validation, unchanged legacy wire
   representation, distinct projected slots and source parameter identity.
2. Resolve exact earlier root in the existing ordered shape plan. Demand
   observed source sketch/curve IDs, retain only local plan observations;
   no consuming target/tool edge. Refuse missing, later, duplicated or
   cross-owner roots and unsupported geometry before execution.
3. Issue explicit sketch.project with link true, construction true and
   strict occurrence references. Draw authored geometry first, verify the
   actual link source and fixed curve/points and exclude them from material
   profiles. Require unique new identities and no lost/frozen link.
4. Bind the projected curve in the existing point-on-curve relation,
   preserving original point identity and existing final solver evidence.
   Anchors and dimensions remain original-only.
5. Controlled tests and measured source circle/line projections,
   independent parameter edits, source and target volumes, link identity,
   material membership and reopen. No topology-replacement support
   inferred from same-topology edits.
6. Full Ready, policy merge, permanent primary and exact immutable archive.

Detailed 20-case proposal and analytic oracles in research PR #948,
`docs/notes/research/p2-sketch-composition-association-s147.md`.
Pinned SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988`.
No additional public contract is approved by this internal checkpoint.
