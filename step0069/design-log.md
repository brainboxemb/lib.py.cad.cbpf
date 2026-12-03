# Step0069 design log

Change 0092 / #281, accepted S68 d8894e2f514d1818a657456257b3c977abbef115.
Design PR #285 and native probe #283: run 47109787184 passed all 345 native tests
and 26 composition cases; overall format gate failed, corrected separately.

Candidate: immutable ShapeIR material and appearance values, no new geometry
operation. Native assignment after the observed result, explicit color last.
Reuse matching design materials; fail on conflicts. Independent native copies
inherit presentation. Mitcad rejects annotated shapes. Initial bounded final-body
contract; further preflight, exact identity and native public API tests required.
This is not qualification or permission to change frozen snapshots.
