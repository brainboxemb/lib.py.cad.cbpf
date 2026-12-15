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
