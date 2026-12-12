# Step0145 — Named cut-generated rims (Accepted)

[Change 0411](changes/0411-named-cut-generated-rims.md), issues #752 and #946.
S144 accepted at c42ce8f2; permanent primary run 48974374287 and
identical-tree snapshot 081deef8 verified before implementation.

## Design

Existing neutral CUT lineage admits the name of an unsuppressed named
cut. The existing SolidCraft operation reference planner also recognizes
direct target-bound extrusion cuts. Reuse the existing generated-face
observations and adjacent-cap edge selection. No new public selector,
IR format, provenance registry or coordinate fallback.

## Verification

Full Ready and permanent primary qualification passed. Four measured
geometry cases cover chamfer and fillet on one slot and eight repeated
slots, with independent volumes and saved edits. The accepted source
`dc60c1e3`, evidence `b177d7ed` and snapshot `3c593b78` are recorded in the
[final review](history/reviews/step0145-named-cut-generated-rims.md).
Actual catalog integration remains a separate checkpoint.
