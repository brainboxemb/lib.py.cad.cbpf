# Change 0409 — S143 recursive applied feature composition

Status: implemented candidate; focused tests pending. Baseline DEV S142 `c3069116efabf775656c49ed687dda9a4aaa698b`. Implementation began after permanent primary 48968965141 and identical-tree S142 snapshot 08123fb9 were verified.

## Existing and desired behavior

S141 provides exact receiver offsets. S142 provides same-body feature
mirror and shared observed feature-span planning. The remaining limitation
is that the result of an applied pattern or feature mirror cannot itself
be selected as an applied source. Preserve existing independent body
pattern/mirror boundaries and allow same-receiver repeat results.

```python
from cbpf import Box, Hole, Plane

plate = Box(120, 100, 10)
hole = Hole(d=8).on(plate.top, x=20, y=15)
cut = plate + hole
beveled = cut.chamfer(1, edges=[(24, 15, 5)])
pair = beveled.linear_pattern([hole, beveled], count=2, spacing=20)
upper = pair.mirror(Plane.YZ, source=[hole, beveled, pair])
model = upper.mirror(Plane.XZ, source=[hole, beveled, pair, upper])
```

Expected one closed plate; eight hole centers at x = -40, -20, 20, 40
and y = -15, 15, diameter 8 and 1 mm upper chamfers. Lower rims stay
sharp. Independent volume = 120000 - 8 × pi × (160 + 4 + 1/3) mm³.
The prior repeat node denotes only its generated copies. The original
is included in a subsequent repeat only if explicitly selected.

## Neutral IR and backend contract

| Selection | Canonical IR reference | Observed command source |
| --- | --- | --- |
| Pattern of pair only | Existing body_pattern, operation_ref: 0 | Prior pattern's observed feature |
| Mirror of pair only | feature_mirror, operation_refs: [0] | Prior pattern's observed feature |
| Mirror seed plus pair | feature_mirror, operation_refs: [2, 1, 0] | Original cut, modifier, prior pattern |
| Final full example | feature_mirror, operation_refs: [3, 2, 1, 0] | Original cut, modifier, first pattern, first mirror |

Reuse the current same-receiver lineage and source eligibility predicate,
operation_offsets/resolve_operation_refs, resolve_feature_spans and
existing execution ledger. A selected repeat produces one feature ID,
not a new list of copied source tools. Bind that exact observed name.
Maintain existing public signatures and serialized formats. No new
public class, registry, body-group or geometry fallback. Additive and
multi-command groups remain S144.

## Verification and delivery

Use the existing target cases and independent station sets in
[P1 target design at the pinned research revision](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fe5b9fe279c5f00795d756bc247b6ce1635ed11c/docs/notes/research/p1-applied-feature-composition-s140.md).
Adopt only recursive cases from the pinned 20-case test-first draft.

1. Unit: exact same-receiver repeat selection; reject independent body
   copies, equal unrelated repeats, malformed/duplicate and foreign
   references. Keep old negative tests except the exact changed behavior.
2. Backend/stub: one prior repeat ID bound as one feature source, explicit
   seed-plus-copies order, unchanged receiver, no extra tool bodies.
3. Real CAD: mirror-of-pattern, pattern-of-pattern, mirror-of-mirror and
   pattern-of-mirror, the complete eight-hole example, volume/topology
   and saved edits/reopen. Exercise the four current pattern modes with
   independently valid geometry; verify an omitted instance stays omitted.
4. Count-one or fully omitted prior repeat has zero generated instances.
   Verify actual engine behavior first; define explicit no-copy semantics
   or diagnostic, never silently reselect the original.
5. Current-head full checks, DEV integration, permanent primary and
   immutable S143 archive before S144. No unrelated P2–P5 changes.

Production comparison: pinned SCPF stable bd9f4a4749c72be115eec78637ebf75667770cb1
has rectangular/circular feature selection; the recursive CBPF contract
is an extension, not a production parity claim. Existing models require
no migration. SolidCraft 0.61.0 upstream patterns_tests.rs:2766–2838 and
8586–8612 provide copies-only and explicit seed-plus-pattern witnesses.

## Focused evidence and zero-copy result contract

Run 48969866141 on eff7324f passed 1,547 unit cases, 475 source
integration and all sixteen selected CAD cases, including all ten new
recursive combinations, exact geometry and saved diameter/rim edits.
The complete eight-hole witness and all four pattern modes passed.
The initial formatting failure and obsolete negative recursive-source
assertion were corrected; the material-only policy and independent-body
negative tests remain intact.

Run 48970120048 exposed a legitimate empty repeat: SolidCraft created
a mirror history feature with feature=5, bodies=[Plate], and empty
created/changed/removed sets when the selected prior pattern had count
one. The S142 strict changed-receiver check correctly rejected that new
case. Derive initially empty generated membership from the exact authored
count, omitted positions and recursively selected repeat results. For an
entirely empty selection require no changed body, valid feature identity
and the exact unchanged body inventory; all nonempty mirrors retain the
strict changed-receiver check. Keep the mirror history operation so saved
count growth can generate members without reauthoring the seed. Four
measured cases cover count one or fully omitted copies followed by mirror
or pattern, saved growth and restoration. Execution evidence pending.

Run 48970494068 on d5e0b060 passed 1,550 unit cases, 475 source integration and all twenty selected CAD cases. The four initially empty recursive pattern/mirror cases passed: count-one and all-copy omission, saved growth and restoration, exact independent bore stations and topology. The three new planning cases keep nonempty mirror validation strict. Controlled recursive feature replies also verify that selected earlier repeats are reported once in the created-feature inventory. No assertion tolerance was changed. Full Ready checks remain required.
