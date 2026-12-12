# Change 0419 — Integrated sketch verification (S153)

Refs #947, #957 and #959. Approved P2 integrated verification checkpoint.
S152 #977 accepted at `f59f9e06b117bb0621979529fc21b404261b9b04`,
permanent primary 49012192913 passed and immutable snapshot
`cba7af6978203d9fead77ed37e0854b2676244a9` has the exact accepted tree
`fd3074f0dde639acab396853bcbc0d80ce9cc5ee`. Baseline DEV includes the
Markdown-only S152 closeout #978 at `deeb5f0b98050c9e2c50322fc44dbbb00cabaf10`.

## Objective and limits

Verify integrated combinations of the existing internal sketch contracts,
not another modeling API. Retain the current S150 crown, S151 open and
sheet contour, and S152 individual projection tests as regression evidence.
No change to the public API, serialized IR, architecture or compatibility
is planned. No consumer migration. Related sketch pattern/mirror,
arbitrary transformed frames, material projection, cross-occurrence
association and general public constraint authoring remain deferred.

The pinned production SCPF revision
`bd9f4a4749c72be115eec78637ebf75667770cb1` has owner-local straight
polygon segment handles, horizontal/vertical constraints and length
dimensions. The CBPF arc and projection internals are extensions, not
evidence of a public compatible authoring surface. Existing coordinate-driven
models and public signatures remain unchanged. New behavior discovered
during verification requires a bounded change decision; do not lower
existing criteria to obtain a passing test.

## Independent geometry

1. Related source rectangle at (0,0), width W=10, height H=15,
   extrusion depth +2. Two distinct original members (right, top)
   are linked construction curves in a receiving sketch. Its one
   independently sized circle has center (W,H), radius R=2, depth -3.
   Target center has two point-on-curve constraints, one per exact
   projected slot. Independent volumes are 2WH and 3πR².
   Edit W10→12, H15→17 and R2→3 individually; inspect geometry,
   zero DOF, exact constraint operands, link/curve identities,
   profile membership and two closed named bodies after each edit.
   Reopen and restore independently. No duplicate source realization.
2. Related XY circle centered (60,0), radius R=5, depth +4, and
   the existing six-member XZ stepped crown revolved about Z are two
   independent named roots. Their volumes are 4πR² and
   π[a²*(height-sag-wall)+b²*wall+sag²*(radius-sag/3)],
   with sag=b²/(radius+sqrt(radius²-b²)). Nominal a=14, b=22,
   height=35, wall=16, radius=130. Edit circle radius 5→7, then
   crown radius 130→150; verify both after each edit, reopen and
   restore. Confirm exact source geometry, profile/curve identity,
   distinct parameter definitions and two closed body identities.
   This tests shared model execution, not a general body set.

## Ordered work and acceptance

1. Reuse the existing neutral backend integration owner and verification
   criteria; add only the two new interaction cases. Extend verification
   criteria for independent root and multiple-link evidence.
2. Cheap source and contract checks, then focused CAD checks with the
   existing build selection. Diagnose any real failures without geometry
   substitution or unsupported scope expansion.
3. Full Ready gate, owner-policy integration, permanent primary evidence
   and exact immutable snapshot. Extended and Pages stay independent.
4. Record limitations and public authoring gap in the accepted review.
   Separate any proposed API design and P3 result cardinality work
   from this verification step.

Research PR #948, preparation commits 86c37ff9 and e142f64d.
Pinned SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988`.
