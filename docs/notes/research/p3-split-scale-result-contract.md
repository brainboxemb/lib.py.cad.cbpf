# P3e/P3f — Split and Scale result contracts

Status: design preparation on the general architecture research track.
No public signatures, product implementation or new milestone are
approved by this note. S164 remains the next product milestone.

## 1. Distinguish the three identities

A split consumes one material result and produces a material partition.
A scale transforms a material result without creating an occurrence
or partitioning it. Neither operation creates an assembly definition.

At DEV `61c5a54d1ad07c54336eb721c132c7754bc856d4`, the existing
[BodyExecution](../../../src/cbpf/backend/core/execution.py) already
records a producer's ordered observed body handles, validates consumption
and resolves either exactly one live operand or the complete live set.
Use this owner-local ledger. It must not be changed into a public list
of CAD body names. Its current scalar-operand operation is not a
member-selection operation; its complete-set operation checks observed
liveness, not identity through every future parameter replay.

[SolidCraft response validation](../../../src/cbpf/backend/solidcraft/results.py)
owns the actual material transition and feature identity. The existing
fixed participant cut path also checks the before/after owner inventory.
Extend the same design for these new operation families as supported;
do not add a competing execution registry.

## 2. P3e: partition and selection

Initial engine evidence (#1036): [49294443103](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49294443103)
passed a two-piece closed-stock split with a symbolic plane position and
source-height edits, exact bounds, volume conservation, effects and
saved replay. The full stock spans 20 x 8 x h; a split at x produces
volumes 8hx and 8h(20-x). The untouched witness is checked independently.

A plane that misses the stock is not a successful one-piece split in
SolidCraft 0.61.0. [49295448364](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49295448364)
failed the deliberate expected-success oracle with an explicit feature
error. [49297114126](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49297114126)
then passed two independent error-and-recovery cases: outside positions
-2 and 22 report the partition error, and restoration to x=12 recovers
the same managed feature, exact two-piece geometry, ownership and
reopening without rebuilding. Keep both oracles and distinguish an
invalid saved edit from an empty successful result.

Proposed review boundary:

- Neutral partition intent identifies the source material and a plane
  in its owner frame. Exact plane coordinate/normal roles and admissible
  public construction-plane forms must be agreed before implementation.
- Complete partition is a material producer, not two unrelated authored
  roots. The original source is consumed at the operation boundary.
  Observed result order and engine body names are not public semantics.
- Do not promise exactly two bodies for arbitrary concave or disconnected
  input. Initial measured scope is convex stock and one interior plane;
  wider cardinalities need independent evidence.
- A downstream semantic side selector, if needed, must identify the
  half-space relative to the authored oriented plane and remain correct
  when the source dimensions or plane move. Neither tuple index nor
  first-created body proves this. A half-space may contain multiple
  disconnected pieces; a scalar operand must not silently choose one.
- Distinguish a terminal whole partition from an independently supported
  downstream member-selection contract. Before offering a side selector,
  test both normal signs, a translated/rotated owner, multiple edits,
  downstream material effects and saved replay. Verify exact owner
  membership and separate witness throughout. If stable upstream binding
  is unavailable, preserve the counterexample and defer that selector.

Additional [49307775971](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49307775971)
at `36784b2ff03e8a9f10523868d82a5150a1c45037` passed five measured
cases including the new oblique plane x+y=t. For t=2 and 3 the
partition is triangular, with area (t+4)^2/2; for t=7 it is
trapezoidal, with area 8t. The two closed bodies retained exact
analytic bounds, conservation of total 160h volume, ownership
and the same managed feature after edits and reopening. Both
previous split-error recovery cases and both associative scale
pivot cases also passed. This is complete partition evidence;
it does not establish a stable semantic selector for an individual
piece of the partition.

Pinned SolidCraft source narrows the possible member-binding mechanism:
[`split_by_plane_traced` and `split_side_lumps`](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/doc/src/eval.rs#L34134-L34204)
produce the positive half-space first, then the negative half-space,
and keep each side's first piece before any extra disconnected lumps.
[Split evaluation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/doc/src/eval.rs#L30274-L30314)
keeps the original body name on the first piece and assigns the
remaining names in this internal order (with collision handling).
This is a pinned adapter-specific source lead, not a public order
contract or proof that arbitrary sides have one stable member.
A subsequent measured probe checks both oriented half-spaces with
fixed downstream cut binding; before implementing any side API,
verify the actual owner-frame orientation and the observed original
versus added body identities. Do not select by array position or
expose the engine name in neutral IR.

[49308477517](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49308477517)
at `c4a65b4c8f849757c2545e68e3051581569a3294` passed nine focused
geometry cases, including all four combinations of plane normal
sign (+X/-X) and selected half-space (+/-). A downstream through
cut removed exactly 2h volume from the chosen side and none from
the other side after successive plane and stock-height edits and
reopening. Both feature identities and the separate witness were
retained. In that run the selected name was independently identified
from initial geometry in the test only. The next revision additionally
checks the pinned original/created-name rule and binds the cut using
that rule, with no geometry-based selection. General multi-piece side
membership and component-local frames remain unverified.

[49308835673](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49308835673)
at `81c02e42af12751a9bc455ab7d2dabbc89b648f8` also passed all nine
cases. The four downstream-binding cases now explicitly prove the
positive side retains the original Stock identity and the negative
side has the sole newly created identity, for both normal signs.
They bind the selected cut to those identities, then independently
verify the two geometric sides, exact removal and saved replay.
No name suffix or geometry lookup is used to bind the cut. This
supports a bounded adapter rule for two-piece plane splits, not a
general stable member-selector guarantee.

[49309087331](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49309087331)
at `42f6817cca7e0f7138a09f2c2c68f528e32e9c63` passed ten focused
cases (10.25 s measured phase), including the new U-shaped stock
with a through slot from x=5 to x=20 and y=-2 to y=2. Moving
the plane across its bridge changes the partition count 3→2→3→2→3.
The analytic total is 180h mm³; all individual piece bounds and
volumes, the unaffected witness, original identity on the positive
side, stable negative-side identity and managed feature survive
the edits and reopening.

This establishes that a valid plane split can produce more than
two bodies, and that result cardinality can change even while the
split remains valid. A positive half-space selection of this stock
is a set, not a scalar body. The original-name rule identifies one
piece on that side, not every piece. No stable individual arm
identity or downstream dynamic half-space participation is proven.
A generic split cannot promise two scalar results; preserve this
as a separate complete-set requirement rather than freezing initial
members. The bounded two-piece binding evidence remains valid.

## 3. P3f: Scale

[49294443103](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49294443103)
passed uniform and nonuniform positive symbolic factors on two fixed
independent bodies about an off-origin fixed point.
[49304619706](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49304619706)
passed uniform factors around an associative bounding-box centre and
an original vertex while source dimensions change. The independent
oracle uses p'=o+S(p-o) and volume multiplied by the determinant of S.

A proposed neutral contract must separate dimensionless factors,
pivot reference and material participant selection. Preserve symbolic
parameters and the distinction between an associative pivot and a
literal point. Initial measured scope is positive finite factors;
negative, zero, component placement scale and mixed local/global axis
semantics are not established. Do not treat reflection as ordinary
positive scaling or modify a shared component definition merely because
an occurrence was selected.

The existing [dynamic membership counterexample](p3-fixed-participant-contract.md#dynamic-scale-boundary)
demonstrates that the engine stores a fixed name list. A fixed
participant transform is not a dynamic complete-set transform.
Preflight the supported source histories rather than flatten a dynamic
producer into its initial members. Retain the neutral intent distinction
even if a specific adapter cannot implement one form. No rebuild or
Python loop is an acceptable substitute for saved associative replay.

## 4. Review gates

| Boundary | Required evidence before product acceptance |
| --- | --- |
| Neutral/public | Owner and dependency validation; precise scalar/plane/pivot roles; explicit handling of material cardinality; no backend IDs. |
| Planner | Exact producer and supported stable participants; unsupported combinations rejected before CAD changes. |
| Adapter | Managed feature; exact created/changed/removed delta and ownership; malformed/foreign effects refused before committing the ledger. |
| Geometry | Independent bounds and volumes, both relevant plane sides or scale axes, unrelated witness unchanged, source and operation parameter edits, reopen. |
| Regression | Complete-set patterns, scalar operations, joint cut and component/occurrence ownership unchanged. |

These are proposed requirements for the remaining architecture research,
not approval to begin S165 or S166. Reconcile the public contracts with
the accepted S164 source and pinned production Forge comparison at the
actual numbered step.


### Owner-frame mapping evidence (2026-12-14)

[49314460079](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49314460079)
failed the rotated-component scale probe: the literal wire origin
(1,2,0) was incorrectly assumed to be component-local. The first
source occurrence is Rz(+90°) followed by translation (100,10,0).
The observed minimum (47,32,0) matches a world pivot at (1,2,0)
mapped into the definition as (-8,99,0), with factors (2,0.5,1.5)
along the definition axes.

The pinned
[frame mapper](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/frames.rs#L1683-L1690)
and [scale frame test](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/frames_tests.rs#L709-L729)
establish the command's world-point mapping. Factors are not rotated.
[49325929010](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49325929010)
at `de3b2747fdbd5b8cb30131e3d79d9b6f5c4c3a14` passed all five
scale cases, including an identity source, rotated source with world
point (98,11,0) representing local (1,2,0), and the original rotated
source request (1,2,0) with its independently derived local pivot.
Both linked occurrences retain their transforms, shared definition,
closed geometry, exact bounds/volumes and feature identity through
factor, height and source-placement changes and reopening. The original
failed run remains linked; the geometry oracle was not relaxed.

In the same run the first nine split cases passed. The rotated linked
split case failed at initial creation. Its explicit plane had a world
normal but an expression-valued object-form origin. The pinned
[map_expr implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/frames.rs#L499-L514)
maps a three-element array, not expression-valued XYZ object syntax.
A new probe submits the equivalent expression array; its results are
pending. A separate construction-plane probe tests editable angle and
offset without freezing the plane. Do not claim rotated split or
symbolic angle support from the scale results.

For product planning, the existing assembly executor realizes definition
geometry before occurrence placements. Keep neutral geometry in its
owner frame. Avoid introducing a world-coordinate dependency or a second
placement framework. The bounded public Split proposal is in
[p3-split-implementation-proposal.md](p3-split-implementation-proposal.md).


[49326953379](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49326953379)
at `1a28ae8c5b00f49ad2606357a5fcdfb4a76b1b19` passed all sixteen
focused measured cases in 9.5 s, including the five scale cases
and both linked-definition split cases. The rotated split request
uses a world normal and an array origin [100, "split_mm + 10 mm", 0].
The frame mapper preserves the length expression in the definition
frame. Both occurrences keep their independent placements and share
the exact split geometry as plane position, source height and source
placement change. The earlier object-form failure remains recorded.

The additional angled-plane case binds a split to an observed
construction-plane feature with editable angle and offset. Independent
half-space polygon clipping and extrusion predict each named side's
exact bounds and volume. The original Stock identity remains on the
oriented positive side; the sole created identity remains on the
negative side. Angle values 30, 60, -45, 90 and 135 degrees, signed
offset, stock-height edits and repeated saved reopening all pass.
The plane and split feature identities and separate witness are
unchanged. This is measured support for reusing existing construction
plane intent and feature binding in a future product Split implementation;
it does not approve any new API or arbitrary multi-piece member selection.

### Fixed split members and subsequent scale

[49327867183](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49327867183) at `04dfc4b1faa6e42e9125e9b49564cb4ed6747473` passed all 19 measured cases. The three additional cases bind Scale to both halves, only the positive half, or only the negative half of a convex stock split. After plane-position and stock-height changes, anisotropic factor changes, and saved reopening, the selected material identities retain the independently predicted affine bounds and determinant-scaled volumes. The other half, separate witness and both feature identities remain correct. This proves fixed stable member composition, not dynamic collection scaling: the earlier concave split can change cardinality, and the engine's fixed-name Scale participant list does not constitute a complete-set binding.

### Editable identity Scale

[49328470003](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49328470003) at `df137c77d49f13cf88c45f2779d1176c149667bc` passed all 21 cases. A uniform or anisotropic expression initially equal to one creates an actual managed Scale feature. Edits to 2, 1, 0.5 and 1, interleaved with stock-height edits and repeated reopening, preserve the same feature and body identity, analytic affine bounds and volumes, and the independent root witness. Do not elide an identity transform during normalization merely because its initial geometry is unchanged.

### Dynamic split participant counterexample

[49328972364](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49328972364) at `57b8d31207ee2326de1815ecf55b4001bee125fa` passed all 22 focused geometry cases. The new boundary test starts with a concave U-stock split at x=3 mm, two material names, and a managed x-only Scale factor of 0.5. The expected total material volume after scaling the whole 1080 mm³ stock is 540 mm³. Changing the split to x=8 creates a third body; only the two initial names scale, and the added arm retains its original bounds and volume. The measured total is 684 mm³, not 540. At x=12 it is 636 mm³; at x=2 and x=3 it returns to 540. Exact per-body bounds, volumes, feature identities, witness and repeated reopening pass. This independently reproduces the dynamic membership boundary with Split rather than a pattern. The test passes by verifying the actual fixed-name contract, not by accepting the erroneous result as complete-set scaling. Keep dynamic set consumption unsupported until an associative producer-result binding exists.

### Invalid Scale edits and recovery

[49329896095](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49329896095) at `8cc9aff3b619d368d240ffa5965e570253416526` passed all 26 measured cases (22.5 s backend phase). A saved uniform Scale at 1.5 rejects each edited factor 0, -1, 1e-9 and 1e6 with an error on the named Resize feature. The pinned numeric range is open at both endpoints. Restoring 0.75 recovers the same managed feature and body identity without rebuilding; exact affine bounds, volume, owner and unrelated witness survive reopening. The previous 22 cases remain green. This verifies recovery after invalid saved edits, not a public promise to accept nonpositive or extreme factors. Run 49329442087 was an earlier format-only failure; its exact Ruff diff was applied without changing any geometry assertion.

### Consuming a scaled scalar operand

Research #1075, focused run 49492870636 at
a334ea3beafb3e91e3f32cac165f53bf7bed5c5f, passed two cases. Each
uses an existing independently realized Box and a single exact
consuming native cut; fixed-point Scale with initially identity x
factor is on either the receiver or the tool. Edits move the
intersection from an open-sided cut to a contained pocket or vice
versa. Independent overlap-volume and outer-bound oracles, closed
material, consumed cutter identity, unchanged witness, owner inventory,
managed feature identities, height/position/factor edits and saved
reopening all pass. Research was synced to integrated S169 because
DEV advanced during branch creation; the cases exercise only S168
fixed-pivot capabilities.

This supports a later bounded scalar Boolean continuation, not a
general removal of the terminal Scale guard. It does not prove a
scaled Boolean result stays scalar for all parameter changes, nor
prove transformed reference semantics, arbitrary cuts, patterns or
dynamic sets. Keep the existing operand demand and result
cardinality distinct. No product behavior changed.
