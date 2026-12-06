# Change 0261 — Physical cuts on native sheet history (#413)

Maintainer approval 2026-12-06 19:20 UTC, continuation 19:44 UTC.
S112 merged source 33de6e39fa31696ad0fc1ae236025e3d97a11382;
permanent qualification/archive 47693331559 pending at document creation.
This is design preparation only until S112 permanent primary and exact
snapshot are verified.

## Parity evidence and scope

Production SCPF baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
`cadlib/src/scpf/ir/sheet_metal.py` SheetFeatureIR retains HoleIR on
SheetBodyIR; `backends/solidcraft/operations.py` _boolean_commands and
_boolean_tool_commands reuse primitive and sketch-extrude operations on the
existing target. The original Latch model in catalog
`models/components/latch/scpf/model.py` uses pre-fold holes, post-fold
XZ trim and Y-axis bore, late rivet-seat cut, and a cylinder cut on a
contour flange. The S92/S95 audits identified the sheet family but omitted
these compositions; this is parity restoration, not a new public API.

CBPF's valid_sheet_history/_is_flat_sheet_cut accepts only one direct
multi-profile through cut of the original flat base. Its native linear
plan gate similarly excludes HoleCommand and CylinderCommand. Generic
detached direct sketch cut requires more than one profile; single-profile
tools can fall back to separate body/combine. Preserve the already
qualified S109 cut/pattern/fold and S112 component ownership.

Consumer #86 independently verified eight diagnostic parts: six fully
authored; foot's seven holes before four folds plus a diagnostic-only
0.4 mm deep Ø4 underside seat; spring's two native contour rolls already
work, diagnostic-only Ø3.2 cut in the fixed leg. See #413 comment history,
catalog runs 47691597209 and 47692364317. Author actual physical cuts,
not verification-only corrections. Prefer fabrication order where the
independent reference agrees; do not force historical feature chronology.

## Ordered implementation and acceptance

1. Reproduce current rejections in neutral IR tests. Check source/receiver
   shape restrictions separately from operation kind. Keep unshifted
   linear receiver history, no arbitrary joins/intersections or detached
   tool bodies; no changes to public signatures or serialized IR.
2. Reuse existing HoleIR -> HoleCommand, cylinder primitive direct cut,
   and ExtrudeTranslator direct native cut on the exact receiver. Extend
   sketch cut eligibility to single closed profiles and finite cuts on
   supported standard planes, including partial-depth flat-stock pockets.
   Permit supported cuts before/after forming and further folds where
   validated. Do not equate sheet.perforate metadata with physical holes.
3. Validate exact body retention and native rule/history, no new or removed
   body and correct applied feature identity; fail closed on unsupported
   cases. Preserve preexisting standalone and component behavior and
   pattern semantics. Reuse generic lowering rather than a parallel
   sheet-specific CAD engine. Through-all/face-reference and other
   combinations must be qualified rather than assumed; document any
   remaining limits explicitly.
4. Cheap tests first; native neutral witnesses: flat blank with through
   openings and 0.4 mm pocket then fold; folded sheet with direct single
   profile trim and cylindrical bore across formed walls; contour flange
   with physical hole on fixed leg. Include HoleIR, distinct component
   ownership, independent volume/bounds/face or bore measurements, rule
   and flat pattern, save/edit/restore/reopen. Actual latch foot/spring
   independent STEP comparison belongs to consumer qualification; no
   tolerance relaxation. Reuse existing native test collection and gates.
5. Update current API/verification contracts and parity register with
   qualified compositions and remaining gaps. Full current-head/current-
   base qualification, owner-authorized merge, permanent accepted evidence
   and immutable S113 archive. Separate retrospective after acceptance.

Non-scope: new roll primitive, API redesign, general sheet Booleans,
configuration, DXF, test infrastructure, #574 or production Forge changes.

## Independent regression design

Use the existing 80 x 40 x 2 mm base/fold geometry and native fixtures
in test_adapter_sheet_continuation.py, with an explicit 2 mm inside
radius and K=0.5. Keep test ownership in integration.backend and the
existing sheet-metal collection; the frontend checks authoring intent
only. A fixed-web Ø3.2 through bore followed by a Ø4 x 0.4 mm
underside pocket removes independently calculated material
`2*pi*1.6**2 + 0.4*pi*(2**2-1.6**2)` mm³, then a 90° fold
preserves the remaining volume. Check the actual two radii and seat
depth from native faces, not volume alone. Exercise a physical cut
after forming on a straight wall away from the bend; use a distinct
single-profile sketch cut and a native cylinder or Hole on a different
location. Verify no damage to the neighboring bend or body. For the
contour case, use an independent known straight leg and original native
contour continuation rather than an artificial solid. Confirm whether
the native flat pattern actually reports the added cut, recording its
limitations separately from formed geometry.

Existing negative test test_sheet_rejects_unqualified_solid_boolean
must still reject arbitrary Box tools, joins and intersections; add
separate acceptance tests rather than deleting assertions. Distinguish
S109's already-qualified rectangular pattern of the exact preceding
flat through cut from the new sequential cut/pocket cases; do not
implicitly generalize pattern eligibility. Check both frontend and
neutral IR scope, since _require_sheet invokes valid_sheet_history
when a later fold is constructed.

No implementation or verification outcome is asserted in this design
record. The S112 accepted snapshot is a required prerequisite.

## Accepted predecessor and clarification

S112 permanent run 47693331559 and extended run 47693936146 passed.
Snapshot 4bc0de06b12c03ae2c8dc15ee38dc4fbb94b1bd7 has exactly the
same tree 8b216f85d5c498b335907d66f64be741b4ef3b4e as accepted source
33de6e39. Actual catalog rail and keeper components passed 47694150645
and 47694164464. The implementation gate is satisfied.

The updated #413 description (2026-12-06 19:54 UTC) explicitly calls
for existing ordinary CounterboreHole (Ø3.2 through, Ø4 x 0.4 mm
seat on underside of 2 mm stock) and ordinary Hole on a native
contour flange, not a new sheet-specific interface. Qualify those
first alongside direct standard cut operations. Preserve native
history and rule, physical pocket depth, and saved recomputation.
No separate sheet-specific public hole or pocket API.
