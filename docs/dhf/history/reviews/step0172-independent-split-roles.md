# S172 — Independent oriented Split results

Date: 2026-12-15 UTC. Change 0441, PR #1084, issue #1044.

## Accepted scope

Two oriented roles of one complete exclusive Box partition are independently
addressable and support ordered relative Move. A single consuming operation
preserves the untouched sibling; duplicate, stale and incomplete material
references are rejected. The neutral role reference binds to the exact
producer, not equal geometry or a SolidCraft body name. Shared component
definitions are realized before occurrence placement. The existing complete
partition, Keep modes, positive/negative orientation and public parameter
semantics are unchanged. Other role consumers, dynamic concave membership
and cross-group scheduling remain outside the qualified scope.

## Evidence

| Check | Result |
| --- | --- |
| Candidate head | 4fe49ff09e39d0eac0ed9df5c40e13d6a57c9965 |
| Focused | 49524152377 at e850d9e6, passed before the final equal-producer case |
| Full Ready | 49524872532, qualify-read-only success |
| Accepted DEV | fea0ca6da019596d40d6594997fd601890d607f9 |
| Permanent | 49526114308, qualify-and-publish success |
| Ready test counts | 2243 unit, 504 source integration, 539 tooling, 7 architecture, 886 SolidCraft (4179 total) |
| Evidence | b84d3d4f66ed84cb9bd666dd017edad943b51537 |
| Archive | snapshot/step0172, d70d8830687a49d774e380e5ed16eea001f09c19 |

Permanent archive job succeeded and the archive commit explicitly records
the accepted source and evidence above. Comparison of the accepted source
and snapshot reports no file differences. Extended qualification and precise
elapsed/backend timing were not independently confirmed for this review.

## Architecture and execution review

S172 reuses the owner-local BodyExecution ledger and introduces ResultRef
and ResultKey for exact disjoint output identity. Atomic frontend root
registration and complete final material accounting are preserved.
The source audit at S172 identified an incomplete integration: the planner
still carries a separate target_role field and realizes split-side Move
through a separate route; owner validation and serialization also know
specific operation combinations. These are P3 completion obligations, not
evidence of new public capabilities. The accepted behavior and snapshot are
preserved. The maintainer-directed roadmap and code-level acceptance rule
in #1085 supersede the earlier feature-by-feature extension priority.

No test execution was performed for this retrospective. The existing
qualification results were inspected through GitHub Actions. No production
Forge, runtime, MAIN, active_step or historical snapshot change.
