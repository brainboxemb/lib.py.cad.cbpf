# Step0070 design log

Change 0093 / #287, approved priority after S69 and before Text2D/Shell.
Accepted S69 predecessor 90d0155c54943132a8269d821fe5d01fc9566e2f; exact-head full run 47120163495 passed 1455 tests and 26 composition cases. S70 snapshot transplanted only after acceptance; predecessor tree identical. Historical snapshots remain unchanged.

## Decision and scope

Preserve the production authoring contract (pin
538faa7e999b5b40c111d1a7c105bbceb15c7ce5): Hole/CountersinkHole.on(),
receiver-local x/y offsets and inward default. Extension: independent
Plane.XY sketch extrusions, signed positive or negative, local TOP/BOTTOM.
Backend reference policy inherits the standard sketch frame without
evaluating extent or guessing the cap height. Live native normal and exact
attached sketch select the actual support, with existing failure semantics.
No change to frontend, IR, runtime, native hole command or explicit cardinal
selector. Non-XY local caps, arbitrary rotations and general composite
references beyond existing supported behavior remain deferred. Mitcad
continues to reject extrusion geometry rather than emulate it.

## Evidence

Probe #290, run 47117783451: 343 native tests passed including independent
asymmetric signed extrusions, scoped through-all, exact countersink and
access cylinder, unchanged neighbor, plus complete consumer PR #357
source and all ten saved native edits. Overall failure was formatting only.
Final snapshot repeats tests, adds cheap missing/ambiguous and explicit
selector regressions; final exact-head and permanent dev gates remain required.
Consumer pin and consumer qualification are separate.
