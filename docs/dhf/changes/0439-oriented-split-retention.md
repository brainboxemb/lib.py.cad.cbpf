# Change 0439 — Terminal oriented Split retention (S170)

Refs #947/#948/#1044. Maintainer-approved target from Change 0434.
S169 permanent primary 49492648311 and immutable snapshot 8ff6ecc4a
verified, retrospective #1076 integrated. Extended 49494084501 passed.
Begin the next bounded P3e milestone; qualification pending.

## Objective and public API

```python
from cbpf import Anchor, Box, Keep, Parameter, Plane

section_mm = Parameter("section_mm", 7, unit="mm")
stock = Box(20, 8, 6, anchor=Anchor.BOTTOM).move(x=10)
model = stock.split(Plane.YZ.move(x=section_mm), keep=Keep.POSITIVE)
```

Add the approved keyword-only keep argument, default Keep.BOTH.
POSITIVE retains material along the oriented plane normal, NEGATIVE
against it. BOTH preserves the existing complete partition and exact
default serialization. All results remain terminal, including a
retained singleton. No side accessors or scalar continuation yet.
Non-BOTH initially supports only exclusive unannotated Box and existing
relative Move histories, root or supported component definition before
occurrence placement. Reject unsupported histories before CAD commands.
No change to the existing complete partition support for concave stock.

## Architecture

Keep is an immutable neutral enum. Reuse SplitIR, exact source and plane,
PARTITION/BOUNDARY lineage, authoring registration, reference preflight
and BodyExecution. Preserve the literal default serialized intent.
Carry retention in the typed adapter command metadata, not in an
unverified SolidCraft native option.

Validate the complete split response and exact owner inventory first.
For the proven convex scope require exactly two identities: original
source is positive and the sole newly created handle is negative.
Use the explicit semantic mode to bind the opposite handle to one
managed RemoveCommand. Validate exact removed identity, empty created
and changed lists, distinct feature identity and owner inventory.
Commit only the final retained transition consuming the original
source, with both managed feature IDs in chronological execution
evidence. Record the discarded name in the existing removal tracking.
Do not register an overlapping intermediate owner or select a generic
scalar from a terminal set. No native transaction rollback promise.

The six terminal retention cases in #1074 run 49493043186 prove both
sides, editable normal reversal, relative Move, height and offset,
invalid plane recovery and shared definitions with distinct poses.
Eight cases in 49493538809 additionally prove stable side continuation,
which remains outside S170. Concave fixed removal counterexample
#1050 leaves 792 instead of 504 mm³; keep arbitrary side membership
unsupported (#1032). Do not infer eligibility from initial two pieces.

## Acceptance

1. Neutral public enum/keyword, exact default serialization and atomic
   rejection, source equivalence and unsupported adapter checks.
2. Bound source eligibility, unchanged complete Split lowering,
   exact intermediate/final effect and owner validation; reject malformed
   count, names, foreign membership and duplicate feature.
3. Independent root/moved/linked replay of both retained sides,
   plane-angle reversal, saved parameter edits and invalid-plane recovery.
   Exact bounds, volumes, unaffected witness, feature identities and
   command evidence. Public example, spec and verification IDs.
4. Full current-head Ready, owner-controlled DEV merge, permanent
   qualification and immutable archive; no dependent step before these.
   No MAIN promotion, runtime or production SCPF changes.


## Candidate verification review

Draft 49495305076 found a format violation and an undeclared symbolic
default in the API description. Both were corrected using the existing
formatter convention and symbolic-default metadata. Draft 49498506422
passed the independent verification, documentation, Pages and build
module jobs; primary qualification stopped at the exact dependency
inventory, which did not yet declare the new shared enum and its three
direct import changes. Update only those declarations; keep the layer
boundary assertions unchanged.

The candidate now includes a measured public example with an independent
480 mm³ expectation, equivalent memory and file source checks for all
three modes, explicit unsupported-backend checks, a complete-versus-one-
side concave planning control, and exact effect rejection checks.
These are test declarations until current-head execution succeeds.
Do not start a dependent step or publish accepted evidence yet.
