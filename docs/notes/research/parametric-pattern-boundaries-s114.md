# S114 research — associative pattern cardinality and rail length

Maintainer requested parallel research 2026-12-06 20:28 UTC. S113 merged
source da542ecdb8bf229dcaa35ea695b9ebb6873f2e4e; permanent run 47697888465
pending at research start. This is a source/schema audit, not a native
experiment or accepted change. No active step or implementation changed.

## Two different problems

1. Initial original-inclusive count=1 is rejected by CBPF before native
   execution. Actual component-owned MFT corner assembly has linked 150 mm
   rail occurrences, one complete repeat each. Catalog #84 run 47695037438
   reports the rejection; 47695830435 proves existing native saved 2→1→2
   recomputation. Production native artifact e510a554:main/models/
   mft-rail-corner-assembly/solidcraft.json used count1=rail_repeat_count=1.
2. A generic product rail with continuously editable 50–2000 mm length
   must include each complete opening, even if a 100 mm group is incomplete.
   This differs from the original fixed explicit repeat_count option. Do
   not redefine an existing 250 mm historical STEP with eight openings as
   having ten or relax its tolerances. Preserve legacy explicit count
   geometry as its own configuration/reference; qualify the length-driven
   version independently. Consumer decisions about public parameters
   belong to the catalog, not a rail-specific upstream primitive.

## Source and native contract

- Production SCPF 538faa7e: cadlib/src/scpf/frontend/patterns.py
  _pattern_count accepts positive integers and direct Parameters from 1;
  it does not support arbitrary derived Expressions. CBPF already has
  derived expressions: S51 examples/mounting_rail_m8/model.py and
  tests/native_legacy/test_mounting_rail_native.py prove 150–1000 mm
  flat solid rail, not the full formed component range.
- CBPF src/cbpf/ir/shape.py BodyPatternIR validates every axis >=1 but
  then rejects total product <2. plan_pattern in
  backend/solidcraft/translators/patterns.py already keeps native scalar
  expressions, original-inclusive product, and exact feature indices.
  PatternCommand binds the observed feature names or seed body. Do not
  optimize the count=1 case into an omitted operation: a subsequent edit
  needs the actual native pattern history.
- Native SolidCraft 0.54.1 describe/solid.pattern.rectangular.json,
  solid.pattern.circular.json and solid.pattern.path.json describe
  original-inclusive whole-number/expression counts. Rectangular native
  saved count=1 proven above; direct initial creation needs a witness.
  Response validation currently requires retained target and cardinality
  (one for applied feature; original-inclusive count for whole-body
  pattern), plus actual feature identity. Keep these checks. Check if
  zero-added-copy feature responses differ in their changed-body list.
- Rectangular sketch count range is 1–500 (explicit native schema);
  neutral RectangularPatternIR already supports one, CircularPatternIR
  currently requires >=2. Do not claim universal count=1 for all
  geometries or accept 0 globally without evidence. The 500 limit and
  integer/positive pitch validation remain.
- S109 sheet feature pattern eligibility in valid_sheet_history only
  permits the exact immediately preceding direct multi-profile flat
  through-cut. S113 adds sequential standard cuts but retains that
  specific pattern boundary; it does not yet allow patterned sketch
  extrusion on a sheet or arbitrary interleaved feature patterns.

## Independent opening oracle

Round: radius 6.25, center y=12.5+50*i. Longitudinal slot: radius 3.2,
centers y=37.5+100*i ±1.8; end of capsule y=42.5+100*i.
Transverse slot: radius 4.2, centers x=±3.3, y=87.5+100*i;
end y=91.7+100*i. For length L, count of complete openings in each
group is max(0, floor((L-end0)/pitch)+1). Use dimensionally correct
pitch constants and the one editable length. No rounded floor epsilon
unless native tolerance evidence establishes a clear boundary contract.

| L mm | Round | Longitudinal | Transverse |
| --- | --- | --- | --- |
| 50 | 1 | 1 | 0 |
| 62.5 | 1 | 1 | 0 |
| 68.75 | 2 | 1 | 0 |
| 91.7 | 2 | 1 | 1 |
| 100 | 2 | 1 | 1 |
| 150 | 3 | 2 | 1 |
| 250 | 5 | 3 | 2 |
| 350 | 7 | 4 | 3 |
| 1000 | 20 | 10 | 10 |
| 2000 | 40 | 20 | 20 |

Removed area = nr*pi*6.25² + nl*(6.4*3.6+pi*3.2²) +
nt*(8.4*6.6+pi*4.2²). Use exact developed area and native sheet
thickness to derive volume; separately check bend geometry and outer
bounds. At equality the opening can touch the end edge, creating an
open notch rather than a separate closed opening in the native flat
outline. Test ±0.01 mm around 68.75/91.7/142.5 and clarify treatment
of the tangent boundary using native topology, not a tolerance change.

## Native alternatives to investigate (not yet qualified)

A. Retain one applied feature pattern per group, with positive
   original-inclusive quantities. Count=1 for no additional copies.
   The zero total group requires a separate native suppression or
   equivalent geometry contract; simply max(1,n) is incorrect.
B. Native config.rule can drive feature suppression from parameter
   comparison; config.activate explicitly runs rules. The schema does
   not establish that parameters.change or ordinary UI edits run these
   rules, nor that initially suppressed seed + dependent pattern
   regenerate in the right order. Test direct initial 50, subsequent
   length edits and reopen without a config.activate workaround. CBPF
   currently rejects configuration on sheet history. Do not introduce
   mandatory configurations, new public API or change sheet scope
   without proving necessity and documenting the decision.
C. Independent native sketch patterns followed by one physical cut,
   analogous to S51. Native sketch.pattern.rectangular permits positive
   extent and original-inclusive count 1–500; spacing_extent cannot
   inherently remove its original. No zero-count or conditional
   entity-suppression mechanism is specified. Investigate actual native
   capability before changing IR. Do not accept dummy cutters, clipped
   slots or off-stock geometry as a claimed generic pattern solution.
D. Fixed full repeat followed by clipping at the stock end is not
   equivalent to complete openings: an incomplete last hole could
   become an unwanted edge notch. Reject that workaround.

## Additional short-rail construction dependency

Catalog #84 MountingRailM8.py at 2c013d18 has fold lines fixed from
y=0 to 250 and fixed-side pick (0,125,0). Native sheet.fold schema
requires a pick on the actual sheet unless stays is supplied. The pick
is outside a direct 50 mm blank. This is independent of count semantics
and may only affect initial creation, not edits (native preserves side).
The existing public line-sketch fold can use an associative endpoint;
a fixed pick in a region common to all lengths (e.g. central web at
y=25 if clear of openings) avoids length-dependent absolute coordinates.
Qualify all four actual folds and short initial creation in the
consumer rather than automatically changing sheet APIs.

## Ordered next work

1. After S113 acceptance/archive, change-first: prove ordinary initial
   rectangular/linear count=1 on a neutral solid feature and native
   sheet cut, retained native feature identity, 1→2→1 and reopen,
   including linked occurrences. Check literal and scalar counts,
   retain zero, negative, noninteger, >500 and foreign-source rejection.
   Determine whether terminal whole-body count=1, circular/path count=1
   are supported independently; scope to the demonstrated contracts.
2. Isolate the native zero-group problem without the rail or new public
   API. Compare supported configuration-rule behavior and native
   sketch/feature pattern/selection semantics. Test direct initial
   absence and transitions absent→present→absent by ordinary edits.
   Report a real native blocker rather than hide one with Python.
3. Qualify generic sheet history combinations actually necessary for
   length-only rail. Test actual component-owned folded sheet, one
   editable length, exact opening centers/radii/counts and bounds,
   native flat pattern, four bends, linked occurrences, saved edits
   in both directions and reopen. Independently validate the
   historical explicit-repeat reference and new complete-opening
   expectation. Include 50 and 2000 direct creation, 50→150→250→
   1000→2000→50, boundary neighborhoods and a reopened 50→2000 edit.
4. Keep #175 as primary consumer contract, #475 as related generic
   pattern provenance, #413 S113 scope unchanged. Do not modify the
   production SCPF repository or any accepted snapshot.

Research conclusion: count=1 is a narrow verified migration gap.
The zero-group and short initial creation cases require native
experiments; they are not yet solved or qualified.

## Pinned native source audit — correction to the schema-only uncertainty

SolidCraft's exact release tag v0.54.1 resolves to
`c8cf30aafdb524964e11f46a48bc2ccd4009da0f`, not current main.
The release source is available and resolves two important unknowns:

- [eval.rs:17972](https://github.com/tangency-labs/solidcraft/blob/c8cf30aafdb524964e11f46a48bc2ccd4009da0f/crates/doc/src/eval.rs#L17972)
  pattern_count accepts 1 through MAX_INSTANCES and explicitly rejects
  0. Engine pattern_direction at features.rs:4201 calls the native
  count and row validators. Therefore do not generalize a zero count
  into the existing API. Rectangular sketch patterns likewise accept
  1–500; the circular expression path has a separate minimum of 2.
- [config.rs:1426](https://github.com/tangency-labs/solidcraft/blob/c8cf30aafdb524964e11f46a48bc2ccd4009da0f/crates/engine/src/cmd/config.rs#L1426)
  test a_switch_parameter_alone_switches_the_features_its_rules_suppress
  proves the intended mechanism: normal parameters.change sets a
  parameter, executes matching suppression rules, reports switched
  feature identities, changes physical volume, and undo/redo restores
  the feature together with the parameter. No config.activate call is
  needed for those edits. This is a read of the pinned upstream test,
  not a locally executed result.
- [parameters.rs:594](https://github.com/tangency-labs/solidcraft/blob/c8cf30aafdb524964e11f46a48bc2ccd4009da0f/crates/engine/src/cmd/parameters.rs#L594)
  switch_by_rules applies suppression before one rebuild. This is a
  legitimate native candidate for the absent group, distinct from
  discrete user-selected configuration variants. Parameter-dependent
  suppression of BOTH seed and its pattern is the unresolved sheet
  composition to test. No repeated activation or Python-side callback.
- CBPF currently has native configuration bindings and explicit initial
  feature suppression, but its sheet scope disallows model.configuration.
  Initial suppression is applied after executing the local geometry;
  direct 50 mm creation needs separate investigation of seed creation
  and rule installation, not just removal of that guard. The original
  plain parameter-change witness uses a normal solid, not a component
  sheet. Qualify generic mechanism first and document any public
  contract/architecture impact before implementation.

This replaces the schema-only uncertainty in alternative B above:
ordinary edits are supported in the exact native source, but actual
CBPF sheet/feature-pattern execution, initial absence and saved/reopen
remain unproven. Prefer this existing native mechanism if those
specific feasibility cases pass, rather than inventing count=0.

## Isolated folded-sheet suppression experiment

The pinned upstream config.rs test
`configuration_rules_given_together_are_checked_with_all_of_them_in_place`
proves a batch `config.rule` request with a `rules` array is validated
atomically. Use a single batch for the complementary on/off rules on both
the physical seed cut and its dependent native feature pattern. Do not
install the cut-off rule alone and leave its pattern without a source.

The new neutral-backend experiment starts from an 80 x 120 x 2 mm blank
with four R2 holes at x=-15/-5 and y=35/45, then forms one 90 degree bend
using a length-dependent fold line. The deliberately simple switch
threshold is 100 mm, independent of the product rail's opening oracle.
The ordinary native edits are 120 -> 50 (save absent) -> reopen ->
100 -> 50 -> 120, with exact feature identities, flat opening centers,
bend geometry and analytic volume checks. No explicit row activation or
Python geometry replay is permitted between edits.

This is a feasibility test, not yet a passed contract or a public API
extension. It proves neither direct initial construction at 50 mm nor
component-local switching unless separate experiments establish those
properties. Do not treat authoring at 120 and editing down as an approved
production solution for initial absence.

## Count-one qualification and direct initial absence candidate

Exact head ac87eee4, focused all-layer run 47700635285, completed
2026-12-06 21:02 UTC: 1514 unit, 73 integration and 497 primary native
tests passed. The four body/applied linear/rectangular initial-one
regressions and both sheet component counts passed individually. This
closes the initial-one parity evidence, not the zero-group requirement.

The pinned SolidCraft source also exposes `timeline.add`, a native
recorded-feature insertion command, separate from ordinary
`solid.extrude` and `solid.pattern.rectangular`. In
crates/engine/src/cmd/script.rs, add() reads a feature with its saved
fields and calls Document::insert_feature before refreshing. In
crates/doc/src/document.rs, Feature has a serialized suppressed flag
and insert_feature retains it. The upstream script_tests.rs contains
suppressed feature replay and handwritten timeline.add witnesses.
Thus initial suppressed history may be possible without building
longer stock, without dummy tools, and without patching a saved file.

A second native experiment now starts with an actual 50 mm flat sheet,
creates only the optional sketch, then inserts the suppressed cut and
dependent suppressed pattern using timeline.add. It installs the
same complementary rules, saves the short design, reopens and edits
50 -> 120 -> 50. Independent physical geometry, native feature
identities and no build errors are required. The exact recorded
payload is version-bound backend research, not a decision to replace
the normal translator or a proven CBPF public capability. Component
ownership, folded direct creation and true rail counts are still
independent qualification obligations.

### Additional preflight scope finding

The existing IR recognizer `_is_flat_sheet_cut` requires at least two
sketch entities and a cut on the original SheetBaseIR. To isolate
suppression from that existing guard, both research witnesses use two
seed circles and two original-inclusive pattern instances (four
holes). No guard was widened in the experiment. The final length-driven
rail requires separate single-profile and sequential cut/pattern
groups; the current IR recognizer rejects those groups after the first.
The backend plan already admits an immediately preceding applied
rectangular pattern in a linear continuation; qualify the narrowly
expanded neutral history before removing any other sheet restrictions.
