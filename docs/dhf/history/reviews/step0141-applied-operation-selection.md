# S141 final review — Shared applied-operation selection

Accepted 2026-12-12. Issue #947, PR #949, [Change 0407](../../changes/0407-shared-applied-operation-selection.md).

## Accepted scope

S141 extracts shared receiver-spine offset encoding and decoding into
the existing neutral history owner. Grouped frontend selection and
BodyPatternIR use that common contract. Existing pattern arguments,
wire formats, legacy named/singular selectors, geometric eligibility
and backend behavior remain unchanged. No public API change, new class,
registry or test infrastructure. Fourteen direct neutral IR cases
cover order, exact identity, singleton, invalid offsets, eligibility
and independent body boundaries.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused run 48964989668 | All 1,483 unit cases and static/documentation contracts passed |
| Ready run 48965203919 | 1,483 unit, 475 source integration, 539 tooling, 622 SolidCraft cases passed; all five gates green |
| DEV accepted source | 3d7975a7e50ab44f08b933ff93a07339d77d058c (owner-policy squash) |
| Permanent run 48966125455 | Full primary passed, evidence published and archive job succeeded |
| Extended run 48966708581 | Passed for accepted DEV revision |
| Immutable snapshot | snapshot/step0141, af9f56bd286a4997775f085cc4df4a8cf34a59b1 |
| Exact source/snapshot tree | 3f7954d8e7e3a64ff7ff4299408e4bb75d101589 |

Pages publication is separate and not asserted here. No stable promotion
was requested.

## Execution efficiency and follow-up

First focused run 48964866793 stopped at formatting; the test expressions
were reformatted without changing assertions. Corrected focused run was
green. Ready verification ran all existing CAD cases. Permanent reuse
was declined by the existing verifier: "Not an ordinary complete modern
primary inventory"; the normal fresh full execution passed. No gate was
bypassed. The primary permanent execution ran from approximately
11:00:15 to 11:04:59 UTC (about 284 s, including setup); CAD workers
reported 156.08–196.47 s, tooling 37.71 s, unit 9.63 s and source
integration 3.81 s. Parallel timings must not be added.

During permanent acceptance, S142 design and test-first examples were
prepared separately. Product implementation began only after permanent
primary and the identical-tree archive were verified. The exact productive
working time and idle time were not independently measured.

The decision to use an internal checkpoint rather than one large P1
milestone preserves a usable DEV after each step. S142 direct feature
mirror, S143 recursive repetition, S144 multi-command/additive spans
and S145 integrated consumer verification remain bounded independently.
The permanent reuse rejection belongs to the test/CI track, not a reason
to modify or delay the accepted modeling step.
