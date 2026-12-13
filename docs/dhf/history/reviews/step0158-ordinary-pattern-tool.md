# S158 — Ordinary patterned cylinder as a Boolean tool

Date: 2026-12-13 UTC. Change 0426, PR #1013, issue #483.

## Accepted scope

An ordinary rectangular pattern of one direct unnamed and unannotated
cylinder with literal placement can be the right-hand operand of join
or cut on one material receiver. Keep the authored Boolean and pattern,
including original-inclusive counts and editable diameter, height and
grid quantities. Start alignment, no reversal or omission. The existing
applied cylinder command and exact feature repeat are reused. Count one
retains an editable repeat. No new public signature or neutral contract,
no independent tool body, fixed membership Combine or consumer migration.
Refuse independent tool/seed use and demand for the composite as one
selected feature. Existing standalone and explicitly applied patterns
remain supported. Connected joins and single remaining cut solids only.

## Evidence

| Check | Result |
| --- | --- |
| Focused source | 49092726712; 1786 unit, 479 integration, 7 architecture checks |
| Focused geometry | 49092903848; 11 cases passed, 34.92 s CAD tests |
| Full Ready | 49093065899; all required checks passed in 281.8 s |
| Candidate head | b2323793ce7d40b80a148f7d886855bd55c39fd0 |
| Tested merge | 19f0ca6b41cf047cb55e733a33c66c2f777f46eb |
| Accepted DEV | 16d17cc912e866c6bb8ee4b6a348e49913f88024 |
| Permanent primary | 49093637104; 364.9 s, all required checks passed |
| Permanent counts | 1786 unit, 479 integration, 539 tooling, 720 SolidCraft, seven architecture |
| Published evidence | 687b46c9f39b84101656cba6a968ed9e2940896a |
| Immutable snapshot | snapshot/step0158, 119ffbf189060e3a2e7e3cc53e2098147cd14cdb |
| Exact tested/accepted/snapshot tree | 644972c4f266762ab66e43d0a1186fd3afe666f9 |
| Independent Extended | 49094334133 passed |

Eight measured adapter cases and three public component cases confirm
the same receiver and feature binding through count changes, both
pitches, diameter/height, overlapping stations, and an original
cut outside the receiver with later intersecting stations. Geometry
uses independently calculated volume, bounds and surface positions.

## Execution review

The initial geometry fixture incorrectly used a ParameterIR directly
as ShapeIR.position; the existing contract requires literal positions.
Corrected the fixture to exercise editable diameter instead, preserving
its independent geometry assertions and documenting the symbolic move
boundary. Source formatting and research branch synchronization and
test selection needed corrections. Full Ready used four CAD workers.
The permanent test ran fresh rather than reusing the Ready report.
No acceptance criterion or tolerance was relaxed. The first work
batch was approximately 25 minutes, not the requested full 30;
permanent completion and archive occurred in CI after the report.

Parallel research #1014 run 49092818645 proved two symbolic primitive
command-level repeat cases (cylinder join and sphere cut). Research
#1011 run 49093756234 passed eight non-default alignment cases;
49093928720 passed the existing explicit annular grid plus three
Pi front-port cuts through saved parameter changes. These are not
accepted ordinary-tool extensions. S159 design prepared from the
actual consumer and existing face extrusion implementation.
