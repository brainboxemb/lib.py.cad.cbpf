# S156 — Draft from named profile segments

Date: 2026-12-13 UTC. Change 0424, PR #1006, issue #999.

## Accepted scope

Extend the existing `Shape.draft(..., faces=...)` argument with exact
straight authored contour segment references. The existing cardinal
selector, angle/plane expressions, pull, and defaults are unchanged.
Direct finite one-sided unrounded straight contour extrusion only;
standard or offset sketch plane, no prior body operations, patterns,
projections, explicit constraint graph or multi-region tool. Mixed
cardinal/segment references must identify distinct actual planar faces.
Reuse the existing cap adjacency observations and exact receiver
validation. No geometric classifier, new public selector class,
catalog migration, SCPF or runtime change. Pinned SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 has no selected-face Draft.

## Evidence

| Check | Result |
| --- | --- |
| Complete candidate | 49085479871; all layers and affected modules passed |
| Ready | 49086888851; fresh complete execution |
| Candidate head | 44dda7370979df696a7af0e34ab7ba0871711188 |
| Tested merge | e86a38caff0fa9d3ce7ff9d86b817b02e234a7b0 |
| Accepted DEV | 95e11a460938a313e0427894a4ee3542f43234be |
| Permanent primary | 49087586010; fresh complete execution, all layers passed |
| Permanent test counts | 1748 unit, 479 integration, 539 tooling, 703 SolidCraft, seven architecture checks |
| Published evidence | 5d90b17624fd5375e2727329dbb9d27910fa67a3 |
| Immutable snapshot | snapshot/step0156, a346174fd50725a06745efca245bc7840eecd82d |
| Exact tested/accepted/snapshot tree | 76979452a5497937ac59a4a15ad415862a431200 |
| Independent Extended | 49088211146 requested; not a primary acceptance gate |

The two-flank negative-offset and four-face key regressions measure
independent closed volume, sections, fixed top/bottom and X caps,
unrelated body, exact selected faces, angle/length/plane edits and
reopen. Mixed distinct cardinal/named sides succeed and duplicate
actual faces fail. The documented public example executes.

## Execution review

Focused source check 49084924033 took 34.8 s; focused Draft/public
49085051379 passed 11 cases in 41.1 s. Initial import ordering,
formatting and explicit topology dependency allowlist issues required
repeated cheap checks. A later four-face regression format error
blocked backend execution and consequently document evidence validation;
corrected the formatting, not the geometry or document assertions.
Complete candidate 49085479871 took 338.8 s. The Ready run declined
reuse because the runner identity was not equivalent; the fresh run
passed in 233.8 s. Owner-policy squash verified at 08:31:52 UTC.
A combined evidence-and-command comment did not trigger the exact
merge command; the standalone /merge was accepted. Permanent fresh
qualification took 336.1 s with four CAD workers. The immutable
archive matches the accepted source tree. No assertions, tolerances
or gates were weakened.

During the acceptance runs, independent research #1007 demonstrated
the actual consuming Combine of a drafted join can be repeated and a
cut plus its own repeat mirrored (2/2). #1008 verified both real
parameter-dependent named Path2D profiles, including component-local
ownership, through dimension/angle edits and reopen. Its run
49088152564 passed 8/8: four public profile cases and four direct
Combine replay cases including initial count one, 3 to 2 to 1 to 3,
pitch and signed angle edits. Research is not part of the accepted
snapshot. Work intervals include user-session breaks; CI wall time is
not measured agent work time. No unattended work is claimed.

## Remaining limits

S156 does not extend applied additive pattern or multi-source
feature mirror eligibility. #1007 and #1008 establish engine
feasibility, not an accepted CBPF contract. The proposed S157 is a
bounded change to the existing applied source eligibility, no public
syntax change. The full catalog assembly and physical fit remain
unverified. Preserve #483 ordinary Shape-pattern Boolean scope for
the general program after the prioritized Draft work.
