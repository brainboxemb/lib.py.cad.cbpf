# P4 — Count and extent: independent feasibility

Refs #947/#948. This is a research-only probe of SolidCraft 0.61.0,
not a new step or a public CBPF contract. The P3 S175 merged source
is the checkout; the permanent acceptance gate remains independent.
No product code, active step, runtime or immutable history is changed.
Do not merge this branch.

The existing P4 design in p3-repeat-distance-extent-s145.md proposes
count + extent for the first bounded distance mode. The upstream
command schemas support it, but count one and saved count edits are
not established by the schema. Check the original-only boundary
directly, without computing and freezing spacing or introducing a
new pattern engine. Compare one row of boxes with one row of sketch
circles. Both use a parameterized original-inclusive count and an
independent positive extent. Verify actual positions and material or
curve identity through 1 -> 4 -> 3 -> 1 -> 4, extent edits, save and
reopen. Start/center/end and reverse use existing alignment semantics;
the first probe uses start and centered reverse, including even and
odd count. Count-one positions have no pitch division. Preserve the
original and any surviving logical slot identities where the command
contract supports them. Do not equate SolidCraft generated body names
with persistent authored member identity.

Failure establishes a scope boundary; retain the failing oracle and
do not modify CBPF to compensate in this research. Subsequent public
API design must be explicitly reviewed and must keep the existing
count/spacing behavior, separate sketch versus material source binding,
and exact original-inclusive cardinality.

## Proposed first public contract (not approved)

Preserve the current original-inclusive spacing form:

```python
row = stock.linear_pattern(count=n, spacing=pitch)
row = stock.linear_pattern(count=n, extent=length)
sketch.linear_pattern(circle, count=n, extent=length)
```

Exactly one of spacing and extent; count is always required. Extent is a
positive length from the first to last station in physical order, including
center alignment; reversal changes the original's logical side, not the
positive extent. A count of one keeps the seed and the editable count/extent
intent with no copy. No count/extent division at count one. The existing
alignment, direction and source-selector semantics are unchanged.
Existing spacing signatures/serialization and signed sketch pitch semantics
remain compatible. Do not silently clamp invalid counts or extents.

One neutral distance calculation should serve the two actual callers:
BodyPatternIR and RectangularPatternIR. Keep the existing immutable IR
owners, source types, feature/curve binding and result roles. Preserve
authored count and distance expressions; validate initial count and positive
extent at the neutral boundary. Evaluate effective pitch only where
numeric station evidence is required. Do not synthesize an evaluated
spacing expression for the wire; the adapter should use distance1 =
count_extent, the original count expression and extent1. The solid and
sketch commands use different count fields, which are adapter details.
Retain existing original-inclusive effect counts and existing grid-index
alignment rules. Avoid a new pattern hierarchy, generic distance registry
or duplicate geometry loop. The original-only sketch case must be verified
against the existing GridBinding assumptions (which divide by pitch);
zero-copy rows must not invent a physical pitch to resolve nonexistent
copies.

First integrate one shared row implementation with qualified existing
source selection; extend both-axis and mixed-mode rectangular forms only
after the actual row contract is established, not by designing a second
public distance abstraction now. Existing suppression and automatic
suppression combinations must either use the same verified uniform station
contract or remain explicitly rejected for extent until qualified. A
count_extent pattern is still an aggregate body result where the existing
whole-body repetition says so; count one is not a scalar exception.
No change to the result ownership architecture. Gap lists and spacing/extent
derived counts are later P4 cases, not prerequisites for this first contract.
Review the public spelling and scope before any product implementation.

## Follow-up evidence and distance-list preparation

Run 49551884502 at 13772b28 passed all six direct count_extent
witnesses, including the two applied-cut cases. The maintainer approved
the first count + extent public contract, now implemented separately in
S176 / Change 0445. No research code is merged.

The pinned upstream pattern tests establish that a count_list repeats
the authored positive gap list and that centered rows restart the list
on each side independently. With gaps [10, 20, 30], count 5:

- Start: 0, 10, 30, 60, 70.
- Center (logical order): 0, 10, -10, 30, -30.
- Center reversed: 0, -10, 10, -30, 30.

The initial count-one symbolic-list case and survival of logical sketch
slot identity after count and gap edits are not demonstrated by those
specific upstream tests. The same independent replay fixture now
covers those cases without using the uniform pitch calculation for a
nonuniform row. This is feasibility only: do not expose a new keyword
or change the active product step without review.

For spacing_extent the upstream solid tests explicitly reject spacing
longer than the extent (or half the extent for centered rows). An exact
divisor does not introduce a duplicate end station. Consequently the
initial cardinality calculation and boundary validation must be shared
where equivalent, but no automatic clamp or uniform original-only
promise should be inferred. Retain the existing body/curve source
owners and effect validation. A nonuniform row must not be interpreted
by GridBinding as a uniform grid; review actual selection demands
before widening that contract.

## Independent extrusion extent preparation

The pinned SolidCraft 0.61.0 schema exposes distance and distance2 as
length expressions, direction as the primary side, and through_all plus
through_all2 independently. Existing CBPF finite intervals are literal
and its through-all scope is an attached cut. No new public contract is
approved in this branch.

Two bounded probes exercise independently symbolic finite sides on a
new body and one unbounded side plus a finite opposite side on an
explicit target. Both directions, independent parameter edits, exact
bounds/volume and stable feature identity are checked across saved
reopening. The mixed cut includes distinct witnesses above and below
the target along the drilling axis. This establishes only the measured
fixed-target scope, not dynamic participant selection or To Next.


## Proposed next public distance contract — for review

S176 count + extent is accepted on DEV at e3d8dfea; permanent run
49557430414 and snapshot/step0176 cc40e02a are verified. The accepted
review is #1095; the next public contract still requires approval.
Direct runtime feasibility: 49554791047 passed the ten count/extent
and count/list cases; 49555744681 passed all eighteen cases including
spacing/extent with and without end copies, start and center. Follow-up
research adds cyclic wrap, applied-cut and endpoint identity observations.
Do not merge the research branch or treat its runs as product qualification.

Complete the remaining two linear distance modes as one coherent distance
contract, subject to maintainer approval. Both existing public methods
retain the same form (the sketch method additionally takes its source):

```python
row = stock.linear_pattern(count=4, spacing=30)
row = stock.linear_pattern(count=4, extent=90)
row = stock.linear_pattern(count=5, spacing_list=[10, 20, 30])
row = stock.linear_pattern(spacing=30, extent=80)
row = stock.linear_pattern(spacing=30, extent=80, copy_at_end=True)
```

| Inputs | Stations in start alignment, mm |
| --- | --- |
| count=4, spacing=30 | 0, 30, 60, 90 |
| count=4, extent=90 | 0, 30, 60, 90 |
| count=5, spacing_list=[10, 20, 30] | 0, 10, 30, 60, 70 |
| spacing=30, extent=80 | 0, 30, 60 |
| spacing=30, extent=80, copy_at_end=True | 0, 30, 60, 80 |

Use an explicit spacing_list keyword rather than overloading the existing
scalar spacing and rectangular two-axis spacing tuple. Exactly the four
combinations above are valid, with count omitted only for spacing + extent.
For count + list, validate each finite positive gap, including unused gaps
at count one, and cycle the list from the original independently on both
sides of a centered row. The original does not move. For spacing + extent,
derive the initial original-inclusive count; no invented user parameter.
Center reaches half the extent each way; an optional short last interval
appears on each side. The existing SolidCraft refusal when pitch exceeds
the available span (half-span for center) is explicit, rather than silently
clamping to a seed. Exact divisors must not add another coincident end.
Keep the existing maximum of 500 initial instances including end copies.
Existing count + spacing and count + extent, signatures except optional
count, and inspection encoding remain compatible.

### Code-design review

S176 extends the existing BodyPatternIR and RectangularPatternIR and
shares linear_pitch. This returns a scalar and is not sufficient evidence
for nonuniform positions or derived cardinality. Replace or extend that
shared numerical responsibility once, for both actual callers. Distinguish
authored scalar expressions from evaluated initial stations, and physical
index order from SolidCraft logical slot order. Use the existing owner
classes and exact selection/ledger paths, not a second pattern hierarchy.
Do not add a per-distance executor. Inspect direct source owners:

- frontend/bodies/shape.py and frontend/sketch.py: the same pattern authoring
  and parameter extraction; no additional public pattern operation.
- ir/shape.py BodyPatternIR and ir/sketch_pattern.py RectangularPatternIR:
  validate the distance combination and expose evaluated initial quantity
  and stations using one shared calculation; retain symbolic authored
  quantities. Existing rectangular, path, circular and occurrence patterns
  are unchanged. A derived count is not serialized as an authored count.
- ir/parameter_units.py: count is dimensionless, each spacing-list entry
  and extent is a length; preserve existing unit resolution for expressions.
- backend/solidcraft/translators/patterns.py and sketch_pattern.py:
  preserve existing command and source binding, lower the authored mode
  and fields to count_list or spacing_extent. Initial expected count and
  copies use the shared evaluated quantity. Do not send frozen offsets
  or synthesize a count expression in the runtime command.
- backend/solidcraft/sketch_grid.py and ir/profile_selection.py:
  existing physical-grid evidence must resolve nonuniform station positions
  against measured curves rather than dividing by a fictitious pitch.
  Reuse one mapping approach and exact observed identities. The uniform
  grid and collapsed axis regressions must remain intact. Selection denotes
  fixed initial curves, not a dynamic subset after count changes.
- backend/solidcraft/pattern_alignment.py: logical skip order and physical
  order remain distinct; monotone gaps preserve the order but not uniform
  positions. No implicit new suppression semantics. Explicitly qualify
  or retain the existing unqualified omission/auto_suppress boundaries.
  End-copy identity across edits requires observed evidence before exposing
  dynamic selection semantics.

Pinned SolidCraft implementation: crates/doc/src/eval.rs at
4779e45a4dc7e81bded1b43a708281fc55cd3988, pattern_row and
PatternRow::offsets (23130–23255). The same routine evaluates solid and
sketch distances. The derived quantity uses reach=extent or extent/2,
tolerance 1e-9*max(extent,1), and floor((reach+tolerance)/spacing).
It rejects pitch beyond reach+tolerance; when a partial interval remains
above tolerance it optionally adds one end slot per side. Test float
divisors and the final total limit. CBPF's initial check must agree with
the actual command; the modeler still owns recomputation after saved edits.
The upstream limit on positive lengths and lists is a backend bound,
not a new neutral CAD assumption unless existing CBPF policy requires it.

Acceptance: same ordinary body, applied-feature and sketch sources;
literal/symbolic counts, lengths, cyclic lists, both alignments/reversal,
derived initial quantity and saved recomputation; exact independent
stations/volumes and unaffected witnesses. Test invalid combinations
before mutation and preserve previous serialized/wire examples. No
production SCPF parity claim (its pinned public linear pattern has
count + scalar spacing only). Two-direction distance modes and extrusion
extents remain the next P4 work, not a prerequisite to this linear contract.

## Research branch refresh at accepted S176

The earlier #1092 branch became conflicted after S176 changed build.yml
and tests/qualification.yml. Preserve its commits and accepted research
runs; do not merge or rewrite it. This refreshed branch starts from
accepted S176 e3d8dfea, retains its complete active product source and
adds only the two independent feasibility fixtures, research notes and
a focused branch-local qualification request. Product source and
snapshots are unchanged. The follow-up cases have not yet been executed.

Run 49560630639 at c5676e6b passed all 24 cases: 20 pattern
and four extrusion-side witnesses. Cyclic lists repeat beyond their
first cycle and preserve surviving sketch slots; applied cuts retain
receiver and feature identity. Spacing/extent sketch endpoints keep
their curve IDs across the tested partial-to-exact transition, and
common positions keep their IDs through growth/shrink and saved reopen.
Both independent finite extrusion directions and mixed finite/through-all
cuts passed saved edits with exact volumes, bounds and untouched witnesses.
The first extrusion fixture failed before direct commands because CBPF
does not admit mixed planar roots; using explicit SolidCraft sketch
commands isolates the intended backend question without changing CBPF.

The final focused additions test composition with an existing fixed
profile selection for nonuniform rows and initially zero symbolic
opposite extrusion distance. This does not imply a public contract or
a dynamic selected-endpoint identity. In spacing/extent, an existing
selected endpoint can become a regular station while a new endpoint
appears; verify fixed curve selection rather than assuming it follows
the newest endpoint.

## Completed follow-up qualification

Run 49561297345 at 860da1b7 passed all 28 direct cases, including
selected-profile cuts with nonuniform distances and finite symbolic
opposite extrusion sides initially zero. Run 49562263055 at 832cab09
passed all 34 direct cases, including six added applied-cut omission
witnesses for count/extent, cyclic lists, and spacing/extent with end
copies, in start and centered reverse alignment. An omitted logical
slot remains omitted after distance changes and count shrink/regrowth.
For derived count, an initially omitted endpoint slot can become a
regular station; a new endpoint is not automatically omitted. Exact
centers, closed material volume, feature identity, independent receiver
and witness, parameter edits and save/reopen are checked.

Run 49561851524 failed one new volume assertion: at centered extent
95 mm the surviving 4 mm bores at -45 and -47.5 mm overlap, contradicting
the independent-hole volume oracle. The observed 26.0976 mm³ discrepancy
matches the intersecting circular area times 8 mm thickness. The corrected
fixture uses extent 100 mm, retains a partial endpoint and checks the same
exact geometry and identity assertions with disjoint bores. No product
workaround. Earlier formatting, stale draft base, and mixed planar root
fixture failures are retained in the run history.

For the proposed next implementation, use one initial station calculation
in both pattern owners, command translators, profile selection, skip
validation and empty applied-repeat classification. Keep authored
expressions in the commands. Existing Shape omission can be qualified
against the measured logical-slot behavior. Sketch linear patterns
currently expose auto_suppress, not an explicit suppress list. Sketch
rectangular suppression uses construction curves rather than solid skip;
these are distinct mechanisms. Do not silently add an option, widen
construction suppression, or invent an authored zero-count switch for
spacing/extent. The six extrusion witnesses establish feasibility, not
a new public extrusion API. No research product code is merged.


## Mixed two-direction patterns and numeric boundaries

Run 49567395847 at edefd158 passed all 38 research cases, including
four mixed count-list / spacing-extent grids in both axis orders.
Run 49568234659 at a869f08c passed all 40 cases: the expanded mixed
grid fixture measures body membership, sketch curve IDs by surviving
logical pair and an exact applied-cut omission address across independent
parameter edits, collapsed list axis, restoration and saved reopening.
The skip remains the same logical pair after second-axis cardinality
changes; a numeric skip sent at creation is not a permanent flattened
index. Sketch curves that survive a resize keep their IDs. The source
and applied pattern feature remain identifiable, all closed-body volumes
and unrelated witnesses are verified. No public rectangular distance
contract is approved. Run 49568026867 failed only the formatter;
the correction retained the assertions.

The next direct checks extend the existing spacing/extent replay with
fractional pitch 10.1 mm, near-exact divisors on both sides of 30.3 mm,
and a partial-to-exact end-copy transition. Both start and center rows
must retain the expected cardinality without duplicate ends. Also extend
the mixed through-all cut witnesses with an initially zero finite
opposite side, preserving its expression and editing it to a positive
length and back. Run 49569503938 at 431994d6 passed all 46 direct cases, including all
four fractional pitch cases and both zero-initial mixed through-all sides.
Run 49569100977 had failed a fixture assertion after a refactor omitted
its comparison operand; restoring the saved-reopen equality corrected the
fixture, not the backend. No geometry assertion was relaxed.

The S177 implementation should keep authored scalar values separate from
initial evaluated stations. The existing scalar-unit visitor already
traverses dataclass tuple fields, so a neutral tuple of gap expressions
needs length roles, not a second parameter registry. Consumers to review
include PatternProfileSelectionIR.selected_indices, is_empty_applied_repeat,
the existing PatternCommand count and SketchPatternCommand copies
contracts, and GridBinding.resolve used by both profile selection and
construction suppression. A nonuniform grid must match measured positions
relative to the seed, rather than divide by a fictitious pitch. Preserve
signed legacy sketch spacing, original-inclusive aggregate body roles,
and the existing automatic suppression restriction. Check derived
cardinality before allocating stations; the optional endpoint is part
of the 500-instance limit. Reject invalid combinations without mutation.
No additional operation hierarchy or runtime material accounting path.

For the later extrusion package, both public extrude entry points
currently pass literal bounds directly; ExtrudeIR.authored_interval is
the shared signed extent contract and the cardinal datum path already
consumes it. A finite symbolic bound extension must serialize each
authored expression and retain a symbolic zero-side expression, not
choose a one-sided command from its initial numeric value. The adapter's
ExtrudeCommand.distance2 is currently typed as a literal float.
Mixed unbounded sides must preserve the exact receiver restriction
in BooleanIR, the face-attached lowering, and exclusions for datum,
joint-cut, sheet-metal and taper operations. Do not treat an initially
zero bound as a fixed zero or expose an unbounded stand-alone body.
The public mixed-side spelling remains unapproved.

## Follow-up suppression and composition evidence

Run 49569963845 at 6ff6fb08 passed all 48 direct research cases. The
existing authored-count conditional and paired configuration rules also
work for count_extent and count_list. The original sketch curve survives
zero, one and positive counts, the cut is suppressed exactly at zero,
and changing a distance while suppressed is retained on restoration.
Both independent plate witnesses, feature identities and reopened rule
states agree. This is measured feasibility for the existing exclusive
count-based suppression strategy, not an approved change to its public
distance restrictions.

Run 49570921184 at 5789fe16 passed all 52 direct research cases. In a
mixed rectangular grid, both axis orders preserve fixed selected curve
identity and material volume through independent count and distance
changes while the selected curve survives. Construction suppression
stays attached to the observed surviving circle. After the list axis
collapses to one and grows again, the removed circle is recreated with
a different identity and its construction suppression is not inherited.
The applied solid skip behaves differently: its logical pair survives
shrink/regrowth. Do not merge these two suppression semantics into a
common persistence promise. Run 49570618171 failed only formatting;
the formatter correction changed no assertions. Build, verification and
pages module checks succeeded on the qualified research head.

For initial grid binding, keep the existing projection onto independent
authored direction vectors. Match projected coordinates to the sorted
expected axis stations relative to the original, checking each observed
circle exactly once. Preserve the existing uniform-grid tolerance
behavior; test distinct near-spaced stations for ambiguity rather than
accepting the first approximate match. Preserve physical index order,
the original's logical zero and the backend's original-inclusive skip
address conversion. Selection remains fixed curve identity, not a
dynamic set following a newly created endpoint. A two-axis distance
contract remains a separate future public review.

S176 remains accepted and unchanged. S177's exact public syntax still
requires approval. These direct research results are not qualification
of a CBPF implementation.

## Invalid distance boundary evidence

Run 49571586659 at d388fe48 passed all 60 direct research cases (52
pattern cases and eight extrusion-side cases). Eight additional cases
verify both SolidCraft pattern commands reject empty spacing lists,
unused zero gaps at count one, pitch exceeding the full span, and pitch
exceeding the centered half-span. Each rejection preserves the original
body or sketch curve, exact geometry and absence of generated copies.
The earlier run 49571356427 failed only formatting; no assertion change
was required. Static/backend and affected module checks all passed on
d388fe48. Backend test time was 37.19 seconds. The subsequent change is
documentation only.

Keep the S177 pre-mutation checks in the shared initial distance
calculation rather than relying on SolidCraft rejection. The present
evidence supports the bounded proposed distance combinations, and
preserves the separate future rectangular and extrusion contracts.
