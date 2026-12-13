# S155 — Selected-face Draft

Date: 2026-12-13 UTC. Change 0423, PR #1002, issue #999.

## Accepted scope

Add `Shape.draft(angle_deg, *, faces, neutral_plane, pull=None)`
for distinct cardinal planar faces of the same material receiver.
Signed nonzero degree angle and translated neutral-plane parameters
remain editable after save/reopen; pull defaults to the standard plane
normal and may be reversed. Reuse the exact observed face resolver,
construction-plane binding, receiver-preserving command plan and
SolidCraft `solid.draft` operation. The kernel performs the geometry.
The API, neutral intent, SolidCraft command, specifications, verification,
example and CHANGELOG describe the bounded behavior. No existing public
method or default changes, no model migration, production SCPF change
or runtime upgrade. Pinned SCPF bd9f4a4749c72be115eec78637ebf75667770cb1
has taper but no selected-face Draft method.

## Evidence

| Check | Result |
| --- | --- |
| Complete candidate | 49074989560; all layers and affected modules passed |
| Ready | 49076674764; validated exact reuse of complete candidate |
| Candidate head | ad08c5d72e01cd8f83586b9fdb9336a2d1dbb08e |
| Tested merge | f3bccbd2a3312f07cace74fc4e8cbe69b59ad454 |
| Accepted DEV | b26e7ee52e4f24474c2ec26fea94b6eeb31a364a |
| Permanent primary | 49081606742; fresh complete qualification, all layers passed |
| Permanent test counts | 1733 unit, 479 integration, 539 tooling, 698 SolidCraft, seven architecture checks |
| Published evidence | 54febd82879b587cde1b2f1b673eb68931b12a00 |
| Immutable snapshot | snapshot/step0155, 719e993bf06b50774667be893ee8f46449a2bc4e |
| Exact tested/accepted/snapshot tree | 509ed221f80b6628a5e19103e3f66f7e92ab74d1 |
| Independent Extended | 49082155076 requested; completion independent |

Independent geometry checks cover the selected faces, closed analytic
volume, neutral section, unchanged planes, exact body identity,
positive/negative angle, reversed pull and dimension/plane edits
through save/reopen. The public example executes through Forge;
backend tests use neutral intent. Existing assertions and full
qualification gates were retained.

## Execution review

The complete candidate took 189.8 s (backend phase 129.9 s).
Ready ran for approximately 57 s and validated the exact prior
qualification rather than repeating CAD. The owner-policy squash
was verified at 07:23:59 UTC. The first integration comment combined
evidence and the command, which is not the required exact command
syntax; the subsequent standalone /merge was accepted. The fresh
permanent qualification took 302.6 s, including 219.2 s batch elapsed
time with four CAD containers and 1013 observed CLI launches.
The permanent reuse lookup was skipped; no claim of permanent
adoption is made. The gap between Ready and integration was between
sessions. Do not equate CI wall time with agent work time.

During permanent CI, review of #1000 confirmed the later 15-case
research run 49075054423, including exact named cap provenance for
an inclined profile. Read-only inspection of the Acrylic Letter
Clamp showed the actual socket and key use offset YZ sketches and
negative extrusion. Research #1003 added the missing orientation
witness on merged S155; first selection failed before CAD due to an
unregistered module, corrected in the existing inventory. Focused
run 49081893221 passed the named negative extrusion, length, neutral
plane and signed angle edits with save/reopen and independent geometry.
The research branch and further composition probes are not part of
the accepted S155 tree. No verification tolerance was relaxed.
The requested 30-minute work target has not been measured as
completed; no unattended work is claimed.

## Remaining limits

Raw XYZ picks can affect two faces at an edge or corner; inclined
profile selectors, rotated neutral planes and applied Draft
repetition are outside S155. Review the proposed reuse of
`SegmentReference`, exact original cap observations and live
receiver face identity before extending the public contract.
The actual male key has a vertical neck distinct from its inclined
flanks; preserve the intended edge land and independently verify
mating clearance. Existing direct SolidCraft Combine repetition
research does not qualify CBPF detached additive pattern or
multi-source mirror eligibility. No catalog changes. Issue #999
remains open for these separate decisions. Resume #483 after
the prioritized Draft work.
