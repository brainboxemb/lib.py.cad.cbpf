# P4 — Independent rectangular pattern distance choices

Design for review, 2026-12-16. Refs #947/#948, #1096, #1111 and
Change 0450. No step number or new public approval is inferred.
S181 is the implementation dependency; design based on candidate
190f3eb0 and the independently measured SolidCraft 0.61.0 research.
R1–R5 remain closed. Do not start a new architecture audit.

## UI mapping and scope

SolidCraft's rectangular pattern dialog has independent controls for
each direction: Quantity and Spacing, Quantity and Extent,
Quantity and List, Spacing and Extent (with optional Copy at the end).
The first four distance choices already have a single-direction
CBPF implementation in S181. The proposed extension makes these same
choices independently available in existing Shape.rectangular_pattern
and Sketch.rectangular_pattern. Keep Shape's existing principal plane
and Sketch's existing local X/Y convention. No public direction object,
new pattern operation, component or occurrence distance options,
To Object/Offset from, live direction references or source-family
expansion in this package. To Object is a distinct UI mode and remains
a functional backlog item, not an omitted field of the four modes.

Pinned upstream documentation: feature-patterns.md, sketch-patterns.md
and docs/book/command-guides/solid.pattern.rectangular.md at
4779e45a4dc7e81bded1b43a708281fc55cd3988.
Existing measured cases: #1096, runs 49567395847, 49568234659,
49570921184 (mixed orders, edits, fixed profiles, omission, construction
retirement); 49571586659 (final 60 direct cases). The source fixture
test_mixed_rectangular_distances_replay gives explicit independent
station expectations in both axis orders.

## Proposed public API

Keep the existing keyword names and use a pair for independent axis
values. In this proposal count and spacing become optional. Count,
extent and spacing_list use pairs; each entry may be None when that
axis uses a different distance mode. Spacing retains its scalar
broadcast and pair form. Alignment and reversed retain their existing
scalar/pair syntax. copy_at_end defaults to False; propose a pair
for independent end choices, and keep a scalar boolean as a shared
setting only if the requested setting is valid for both axes.
Do not silently discard a provided setting on either axis.

```python
# Existing source, unchanged.
body.rectangular_pattern(count=(4, 3), spacing=30)
body.rectangular_pattern(count=(4, 3), spacing=(30, 20))

# Same two Quantity and Extent controls as SolidCraft.
body.rectangular_pattern(count=(4, 3), extent=(90, 40))

# Different distance modes per direction.
body.rectangular_pattern(
    count=(5, None),
    spacing=(None, 30),
    spacing_list=([10, 20, 30], None),
    extent=(None, 80),
    copy_at_end=(False, True),
)
```

Sketch uses the same distance keywords, adding its existing source
argument. For the last example X positions are 0,10,30,60,70 and Y
positions are 0,30,60,80: 20 positions including the original. A
missing count tuple is equivalent to (None,None); a missing spacing
tuple provides no pitch on either axis. A scalar spacing is an
intentional broadcast, not a fallback for an axis using a list or
count/extent. Thus spacing=30 with extent=(90,40) and count=(4,3)
is rejected as conflicting on both axes. Derived count is never
an authored parameter. Use an explicit None entry to omit a field
on one axis. Validate tuple arity, list type, booleans and mode
exclusivity before any owner mutation.

The concrete type spelling and scalar copy_at_end convenience remain
review choices. Recommendation: use the existing pair convention,
not a new public Distance class or separate axis1/axis2 API.

## Proposed signature and exact field mapping

The shared distance-related keyword subset would be:

```python
count: tuple[Scalar | None, Scalar | None] | None = None
spacing: Scalar | tuple[Scalar | None, Scalar | None] | None = None
extent: tuple[Scalar | None, Scalar | None] | None = None
spacing_list: tuple[list[Scalar] | None, list[Scalar] | None] | None = None
copy_at_end: bool | tuple[bool, bool] = False
```

All existing receiver-specific arguments stay as they are. In particular
do not reorder existing positional source arguments. The first-axis
wire names differ between Sketch and solid; the second-axis names do not.

| Axis mode | Authored input per axis | SolidCraft fields (axis 2) |
| --- | --- | --- |
| Quantity and Spacing | count, spacing | count2, spacing2 |
| Quantity and Extent | count, extent | distance2=count_extent, count2, extent2 |
| Quantity and List | count, spacing_list | distance2=count_list, count2, spacing_list2 |
| Spacing and Extent | spacing, extent, optional endpoint | distance2=spacing_extent, spacing2, extent2, optional copy_at_end2 |

For axis 1 use the S181 field names and rules; omit the count key for a
derived-count direction and do not send a synthesized uniform spacing
for a count-list or count-extent direction. Do not send a count-spacing
mode marker for old requests that omit it.

### Compact source-level cross-product

Independent station fixtures below allow all 16 combinations to be
tested at the unit level for both Shape and Sketch without using a
geometry kernel. The X direction is start, the Y direction is end.
The station sets are deliberately different in length and spacing.

| Mode | X input | X stations (mm) | Y input | Y stations (mm) |
| --- | --- | --- | --- | --- |
| Count/spacing | 3, -10 | 0,-10,-20 | 2, 15 | 0,-15 |
| Count/extent | 4, 30 | 0,10,20,30 | 3, 40 | 0,-20,-40 |
| Count/list | 5, [10,20,30] | 0,10,30,60,70 | 4, [12,8] | 0,-12,-20,-32 |
| Spacing/extent | 30,80,True | 0,30,60,80 | 20,55,False | 0,-20,-40 |

Use the product of the two literal sets for initial shape and exact
observed binding tests. Keep the existing uniform tolerance and
nonuniform ambiguity guard. For the aggregate limit include exactly
500 positions (25 × 20), and an over-limit case (25 × 21), with the
21st station coming from the optional endpoint. The signed ordinary
pitch case is a regression of S179, not a new sign rule for the
other modes.

## Design on actual S181 owners

| Existing owner | Proposed change |
| --- | --- |
| frontend/bodies/shape.py and frontend/sketch.py | Normalize the same per-axis arguments in one backend-independent helper, retaining existing dimension conversion, source/owner guards and legacy broadcast. |
| ir/pattern_quantities.py | Call linear_row separately for each direction, and pattern_counts on both computed cardinalities. Preserve signed count-spacing and positive list/derived distances. No separate 2D quantity arithmetic. |
| BodyPatternIR | Preserve positional constructor compatibility and existing linear/path/circular payloads. For rectangular mode retain two count/spacing entries (including explicit None), with independent extent/list/end fields. Both initial axis rows supply initial_counts and physical index order; path/circular remain separate. |
| RectangularPatternIR | Extend existing second-axis fields rather than introduce another grid operation. Distinguish legacy spacing2=None (inherit scalar first pitch) from an explicitly selected second-axis extent/list mode. Legacy scalar broadcast may retain omitted wire spacing2; derived or nonuniform first pitch must never become an implicit second pitch. Keep count2=1 collapsed-axis behavior and original linear auto_suppression boundary. |
| commands/pattern.py | Extend rectangular_row_fields with a direction index; preserve Sketch first count/spacing spelling and use count2/spacing2 for the second axis. Emit only fields of each authored mode. |
| translators/patterns.py and sketch_pattern.py | Lower both existing rows through the same command-field helper. Keep exact source, result demand, feature-span and material ledger paths. Derived cardinalities are initial validation/observation evidence, not emitted count expressions. |
| pattern_alignment.py | Retain shared axis_multipliers and physical reversal. Convert initial physical indices to logical pair addresses with original-inclusive ordering, then use existing skip command. |
| sketch_grid.py | Extend existing GridBinding to accept explicit stations independently on both directions. Continue projecting measured centers onto authored vectors; match nonuniform stations with the existing unambiguous tolerance check. Uniform grid checks remain compatible. |
| profile_selection.py / automatic_patterns.py | Fixed selected observed curve IDs use initial_shape. Do not widen exclusive one-row automatic suppression. |

Proposed implementation must inspect all actual consumers of counts,
spacing and initial_shape before choosing the smallest internal
representation. Preserve previous neutral and wire payloads for all
accepted forms, with unitless count and length roles for every gap
and extent. No new parameter registry or executor. Keep root Component
and Occurrence contracts unchanged and covered by regression tests.

## Original and omissions

Initial physical indices ascend along each authored direction.
Logical slots begin at the original on each axis. With positive
nonuniform gaps the multiplier order determines physical ordering;
ordinary signed pitch additionally flips order. A centered row of
even count gives its extra copy on the authored side, or the opposite
side with reversal. The original seed cannot be omitted, but it can
be selected as an extrusion profile.

Applied feature omission uses a logical pair (not a permanent
flattened index); its saved address may be dormant during shrink and
active again on growth. Sketch construction suppression is instead
attached to the observed circle ID. A retired/recreated circle does
not inherit that construction flag. #1096 measured both mechanisms.
Propose supporting explicit rectangular Sketch omission for the new
distance modes in the same existing circle-source scope, not automatic
suppression. This is a separate public behavior decision and must be
explicitly approved. If deferred, retain the refusal rather than
promise persistence the backend does not provide.

## Independent exit checks

| Test family | Required oracle |
| --- | --- |
| Four-by-four mode combinations | Per-axis literal stations and product count; exact authored command fields for each axis and no synthetic count. Parameterize both source domains. |
| Compatibility | Existing scalar broadcast, count pairs, linear distance modes, signed and centered reversed legacy grids, occurrence payloads, and current examples retain the same source/wire behavior. |
| Boundary | Invalid pair arity, malformed or unused zero gap, nonfinite distance, mixed conflicting fields, negative derived pitch, endpoint flag with wrong mode, pitch beyond half span, initial aggregate limit 500 including end copies. Check refusal before owner change. |
| Grid mapping | Both axes nonuniform, reversed and centered; shuffled observed IDs, exact original position, duplicate/ambiguous station and off-grid coordinate refusal, collapsed axis without division. |
| Saved whole-body and applied feature replay | Both mixed axis orders with independent edits, growth, collapse and restoration; literal station sets, original body identity, closed volume and bounds, unrelated witness unchanged. Verify omitted pair through resize rather than compare regenerated flattened indices. |
| Saved Sketch/profile replay | Surviving curve IDs and exact selected profile identity, independent edits and reopening, including original selection and no dynamic endpoint selection promise. |
| Explicit Sketch omission if approved | Construction flag persists on surviving selected circle, not after retirement; original omission refused initially. |
| Qualification | Focused source/adapter tests, all existing gates, full Draft and exact Ready, owner-controlled integration and immutable archive. |

Use the already measured fixture states for body, cut, sketch,
sketch_select and (if approved) sketch_suppress. Integration tests
consume neutral IR and literal independent oracles. Do not calculate
expected geometry through the production station implementation.
Reuse the existing S181 regression owners where practical. The
complete four-by-four mode cross product belongs at the cheap source
layer; select representative geometry replay cases rather than
multiply every combination across expensive backend sessions.

## Concrete replay oracle from the existing experiments

Use the measured list-first and extent-first variants without deriving
the expected geometry from CBPF. The list axis starts centered and
reversed with count 4 and cyclic gaps 12,18 mm; the extent axis starts
at the end with pitch 20 and extent 55 mm including the exact end.
The authored original-first positions are independent literals:

| Edit | List axis (mm) | Extent axis (mm) | Total |
| --- | --- | --- | ---: |
| Initial | 0,-12,12,-30 | 0,-20,-40,-55 | 16 |
| Gap 12 → 16 | 0,-16,16,-40 | 0,-20,-40,-55 | 16 |
| Count 4 → 5 | 0,-16,16,-40,40 | 0,-20,-40,-55 | 20 |
| Extent 55 → 60 | 0,-16,16,-40,40 | 0,-20,-40,-60 | 20 |
| Extent 60 → 75 | 0,-16,16,-40,40 | 0,-20,-40,-60,-75 | 25 |
| Count 5 → 3 | 0,-16,16 | 0,-20,-40,-60,-75 | 15 |
| Count 3 → 1 | 0 | 0,-20,-40,-60,-75 | 5 |
| Extent 75 → 55 | 0 | 0,-20,-40,-55 | 4 |
| Count 1 → 4 | 0,-16,16,-40 | 0,-20,-40,-55 | 16 |

The Cartesian product of the two literal rows is the geometry oracle.
Swap axes for extent-first, not the physical positions within an axis.
Use a 240 × 240 × 8 mm plate with radius 1 mm through bores; expected
closed volume is 460800 − 8π × measured expected hole count in mm³.
A separate 2 × 2 × 2 mm witness at Y=200 remains 8 mm³.

For initial list-first physical ordering, X=(-30,-12,0,12) and
Y=(-55,-40,-20,0). The original has physical indices (2,3).
The initial logical slot pair (1,2), position (-12,-40), has physical
indices (1,1). Its creation wire skip is 7, not 6 or the original's
index. Swap axes for the other case: the original is (3,2), the
physical omission remains (1,1), and the creation wire skip is 10.
After a count or extent edit, verify the same logical address rather
than resend a recalculated skip. When list count collapses to one,
the omitted slot is dormant, then reappears as an omitted feature
placement on restoration.

For fixed profile selection, use a separate fixture with edits only
while the selected circle survives, and select the original plus
the exact same logical pair. Do not promise that a retired selected
curve is rebound. If explicit Sketch construction omission is
approved, use the full collapse/restore sequence to prove the
distinct behavior: the original ID persists, the retired circle's
new ID does not inherit the flag, and the bore returns after
regrowth. These are geometry and identity assertions, not a
second implementation of the production station calculation.

## Compatibility details requiring explicit tests

- Existing Sketch scalar spacing is stored with an omitted second pitch
  and inherited first pitch. Existing explicit spacing=(x,None) was
  rejected; the new pair spelling allows None only when the corresponding
  axis has an explicit different mode. Do not reinterpret it as broadcast.
- The direct neutral linear Sketch constructor uses count2=1 and
  spacing2=None even for a nonuniform first row; the collapsed axis
  must not be forced to synthesize a first-axis pitch.
- SolidCraft direct mixed-grid fixtures send dir2 explicitly and omit
  the derived direction's count key. Preserve this distinction even
  if its initial count happens to be one. The second direction in the
  existing Sketch API is perpendicular to the first, not an arbitrary
  vector extension of the public interface.
- Count and pitch metadata must preserve existing parameter-unit roles,
  including an untyped parameter appearing only in the second count
  or a second-axis gap list. Legacy source serialization must not gain
  empty second-mode fields when they are unused.

## Decision before implementation

Approve the pair spelling (including omitted axes and endpoint
flag semantics), and whether explicit Sketch circle omission should
extend to the additional rectangular modes. The default recommendation
is functional equivalence of the existing Shape/Sketch controls within
their distinct measured identity semantics. S181 must first reach
accepted DEV; subsequent integration and permanent publication remain
serialized. No product source, gate, runtime or accepted evidence
changes in this design.
