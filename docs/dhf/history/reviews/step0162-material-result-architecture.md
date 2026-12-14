# S162 — Material result architecture

Date: 2026-12-14 UTC. Change 0431, PR #1035, issue #947.

## Accepted scope

Close the already integrated P3a/P3b result ownership and bounded
complete-set repetition work as one numbered milestone. The current
result index owns live material handles; historical feature bindings
remain independent. Reject stale or partially consumed material
results and distinguish empty material from no material result.
Ordinary root-owned rectangular body patterns can be followed by
ordinary circular repetition of the entire set, with editable
source/outer counts, pitch, dimensions and signed sweep. No new
public signature or neutral IR in this step. No new production
implementation or tests in the checkpoint PR; source and executable
verification were integrated in #1028 and #1027.

Existing restrictions remain: positive Z, start alignment, exclusive
unannotated source, no reversal or omission in the outer repeat.
Persistent individual members, arbitrary set operations, component-local
set repetition, joint cuts and occurrence-set operations are not
included. No production SCPF changes or consumer migration.

## Evidence

| Check | Result |
| --- | --- |
| P3a integration | #1028, permanent 49248759089 and Extended 49249105696 |
| P3b integration | #1027, Ready 49252473195, permanent 49253899688, Extended 49254240575 |
| S162 full Ready | 49292045898, 352.1 s, all required checks passed |
| Candidate head | 20a34b11cbff0b871529598716b0fc565ab4f5c3 |
| Accepted DEV | 43966f1ffb4712064ae368359dcaafc52b9f5fa7 |
| Permanent primary | 49293564272, fresh execution, 320.1 s |
| Permanent counts | 1904 unit, 479 source integration, 539 tooling, seven architecture, 750 measured SolidCraft |
| Published evidence | 4c485befe2f27f3e44e6f9f97fa6c0e1b3169991 |
| Immutable snapshot | snapshot/step0162 at 024337266d0959adf2b191302dfd76fc8247b95e |
| Exact candidate/accepted/archive tree | d506fe15c5cf2bb734c6825b8ff54f106d4d7bc5 |
| Independent Extended | 49294879631, running at review checkpoint |

The five checkpoint files recorded the approved milestone, current
plan, change, design summary and user-facing behavior. They contain
no changes to production code, existing tests, or runtime. The S161
tag remains 4c3f37f4075fdd241a2285955d31d63e252ea568.

## Execution review

The earlier ordinary integrations were not numbered at the time.
The maintainer approved consolidating them into S162 at 12:53 UTC
rather than reconstructing artificial historical milestones. Change
0430 / #1024 remains parked without a reserved step number; its source
and evidence are unchanged. A remaining outdated roadmap row was
corrected before acceptance, canceling the first Ready run; the
exact replacement run passed. The owner command integrated through
the existing policy, and permanent tests, evidence publication and
the exact archive were separately verified. No gate or assertion
was relaxed.

The next approved product step is S163 (#1031), bounded fixed-participant
joint cut. Its earlier full draft evidence is not acceptance of the
new numbered tree. P3d remains independent design/research until
S163 closes. Member identity and dynamic participation remain separate
gaps. The maintainer wishlist of Split, Scale and CNC corner reliefs
is retained in #947/#948 and #1034; it does not change the active order.
