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
