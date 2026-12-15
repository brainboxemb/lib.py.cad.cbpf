# S178 — Shared Component and Occurrence placement

2026-12-15 UTC. Change 0447, PR #1100, audit #1098 R3.

## Finding-level closure

**R3 closed for the existing placement scope.** The nine equivalent
methods copy, child, datum, attach, align, on, move, rotate and at
are now implemented by the private _Placement base. Component and
Occurrence use their concrete to_ir accessors and Assembly inherits
the same methods through Component. The previous two sets of
forwarding methods and rotation normalization are removed; existing
owner and placement helpers retain their responsibilities. Fluent
methods and overloads use receiver-relative Self. API inventory now
resolves effective inherited methods and excludes re-listing the same
public ancestor implementation. Existing contract IDs, parameters,
defaults and return declarations are preserved.

The tests assert actual method identity across all three receivers,
ordered actions, exact copy and datum paths, linked child paths,
owner rejection atomicity and exact joint endpoints. The documentation
validator tests inherited methods, public overrides, and rejected
overload defaults/returns. The static source-order test distinguishes
a required private base from an unrelated private helper. No product
IR, SolidCraft commands, runtime or modeling operation changed.
Product source: 101 net lines removed from component.py.

Explicit bounds: definition configuration, sealing and feature
lookup remain concrete. Root managed occurrence patterns are separate;
the known linked/nested editable pattern limitation is not removed.
No generalized material/placement hierarchy or new pattern mode.
R4 and R5 remain open.

## Exact acceptance

| Check | Result |
| --- | --- |
| Candidate | 155cee87953e3a76b7747cb044b46f2ff2c46d2f |
| Focused | 49593088891, passed, 51.1 s |
| Full Ready | 49597437552, passed, 389.45 s |
| Tested merge | c3f0807fed4ee930f273b2e3e401af72aa3c09d5 |
| Merged DEV | ab27b3f2249ccef4ba8e72f0461894c03d492b3c |
| Permanent | 49599187217, qualification and archive jobs passed, 309.8 s |
| Evidence | 223fbb6039e6e8d656ea211d6630eea7abf955c4 |
| Archive | snapshot/step0178, 323e95d6d8a855b34a57f76ba44e24bbacd9b77b |

Full Ready and permanent: 2355 unit, 504 source integration, 539
tooling, seven architecture and 894 SolidCraft cases, total 4299 in
those five categories. The permanent manifest identifies the exact
merged source with all gates passed. The archive and source trees
are identical (f18028ba4b9e5041919abe3bb25166c697eb8d30).
No snapshot or evidence was altered for this review.

## Efficiency and follow-up

Pages preview/current template failures predate S178's integration:
one verification record legitimately relates to two families in the
Sketch Modeling chapter, but the chapter renderer assumes each
relationship is a unique definition. Diagnosis and bounded repair
proposal are isolated in #1102, without weakening verification
obligations or blocking the primary acceptance gate. Extended and
Pages publication remain independent. S179 branch #1103 was started
from merged S178 while permanent qualification/archive ran. The
subsequent R4 design uses existing count and pitch behavior, not a
new functionality witness. Exact active work duration was not
measured; the qualification durations above are observed CI values.
