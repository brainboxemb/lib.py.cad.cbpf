# S178 — Shared Component and Occurrence placement

2026-12-15 UTC. Change 0447, PR #1100, audit #1098 R3.

## Architecture result and compatibility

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

## Verification and release evidence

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

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S177](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0177/manifest.json) | [S178](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0178/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 316.6 | 309.4 |
| CAD phase (s) | 247.8 | 244.5 |
| CAD cases | 894 | 894 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 30.1 | 29.1 |
| Unit (s) | 9.7 | 9.6 |
| Source integration (s) | 3.1 | 3.0 |

Qualification was 7.3 s shorter; CAD was 3.3 s shorter. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (15.7 s) and `test_native_composed_seat_on_orthogonal_arms` (12.3 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 894 common cases: 818.7 → 809.5 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 0.99 across 872 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0177/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0178/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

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
