# Change 0478 — Apply patterned sketches to the receiving body

Status: approved 2027-01-01, S0195, issue #1203.

## Objective

S0194 permits detached finite multi-region sketch joins but excludes sketch patterns. The consumer fails after replacing three drawn circles with one linear sketch pattern, even though its intended material is identical. A complete sketch must be usable in the same applied extrusion regardless of the construction of its regions.

## Design

Extend the existing detached applied extrusion eligibility to sketches containing pattern operations. Preserve the existing single-entity independent route when no pattern exists, sheet continuation restrictions, unnamed/unshifted/exclusive tool requirements and exact receiver validation. Do not select by circle/rectangle or pattern kind. The existing extrusion translator already selects all sketch regions for an operations-based sketch and preserves explicit selections; no new API, IR, executor or runtime. Preserve special sheet behavior. Standalone independent multi-body result handling remains #1202.

## Acceptance

- Plan a detached finite join and cut of a patterned sketch, binding the exact receiver and one extrusion with all profiles or the explicit selection, no intermediate tool.
- Public API CAD tests: linear row of three half-embedded circles on XZ, symmetric join and cut; verify separate cylindrical surfaces, independent volume and bounds, saved diameter, pitch and length edits and restoration. Cover other supported sketch pattern and mirror constructions through plan and regression tests; do not claim untested combinations.
- Retain all previous independent tool and sheet tests. Full Ready, permanent, Extended and immutable snapshot acceptance, then catalog #693 with native pattern. Separate CBF test cases in test.cad.cbf. No source migration, MAIN promotion or backend expansion.

## Order

Reserve change; implement shared eligibility; add tests and API evidence; draft/full checks; review exact head and integrate through /merge; verify archive and consumer.
