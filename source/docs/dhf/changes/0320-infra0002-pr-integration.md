# Change 0320 — I002: PR integration (#677)

Status: approved scope, implementation in progress. Baseline DEV
3526f7fe28f67d9fa136fbcf1f82a02697f574f8 (S126). Refs #374, #622,
#623, #673, #675. Independent infrastructure delivery, no modeling step.

## Objective and current behavior

One understandable PR lifecycle. Review of ci.yml workflow, shared qualify
and software-changes actions, selection.py, development policy and trusted
MAIN merge-policy contract establishes: ordinary Markdown-only changes
skip CAD; automatic drafts use static/unit/docs or a branch-owned request;
ready PRs require the current full ci.yml gate; exact previous draft
evidence can be reused on ready_for_review; the owner command validates
the latest exact successful primary job; permanent push currently executes
qualification again and publishes. Pages and Extended are independent.
I001 owns archive intent and is not redesigned here.

Known defect #662/#673: permanent source branches main/dev may encounter
an unrelated build.yml, causing draft selection to fail. The old #673
candidate instead makes all permanent drafts full qualification; that
is not the approved solution. Keep the same light default for permanent
drafts and ignore issue requests in that context. Preserve fail-closed
validation for temporary branches, including the verified inherited
request rule. Do not change ready acceptance criteria.

## Ordered work and evidence

1. Trace actual entry points, classification, selection, reuse validation,
   trusted merge and permanent publication. Consolidate user-facing policy
   in the existing development guide; cross-reference governance.
2. Add regression cases for permanent draft selection on the current
   ci.yml-only root, then minimally repair selection. Preserve existing
   focused, explicit, historical and canonical full-draft behavior.
3. Review exact ready reuse and negative/fallback tests. Record which
   transitions actually reuse evidence; do not claim permanent reuse
   unless demonstrated. Do not weaken existing acceptance checks.
4. Qualify affected owners and exact current integration gate. Coordinate
   current modeling archive before merging via existing owner policy.
5. Verify permanent evidence publication without a new step archive and
   record observed results, outstanding gaps and actual iteration effort.

## Acceptance checkpoints

| ID | Criterion | Evidence |
| --- | --- | --- |
| Q01 | Ordinary Markdown-only changes do not execute CAD | Classifier regression and workflow review |
| Q02 | Draft without applicable request runs static/unit/docs only | Selection regression |
| Q03 | Both permanent source lanes use light draft scope regardless of obsolete or absent request | Parameterized current-root regression |
| Q04 | Temporary branch request selects only requested valid scope; invalid/unproven request fails | Existing and new selection tests |
| Q05 | Ready gate remains full configured scope; a partial draft cannot satisfy it | Selection and reuse negative tests |
| Q06 | Exact valid evidence can satisfy ready without repeated native execution; otherwise normal qualification | Existing reuse tests and observed run where available |
| Q07 | Trusted merge validates exact current head/base and required successful job; Pages/Extended independent | Merge-policy tests and workflow review |
| Q08 | Permanent integration publishes current evidence without new archive for unchanged milestone | Existing I001 regressions and permanent run |
| Q09 | One authoritative PR lifecycle description matches actual implementation and explicitly identifies remaining duplicate execution | Source/document review |
| Q10 | Existing product contracts and all required gates retained | Exact current qualification and inventory comparison |

No new workflow, config schema, test framework, model source/API, performance
payload #672, or modification of accepted snapshots. The prior #673 candidate
is input only and must not be merged in its original form. The existing
0317 record is unmerged; retain its historical red/green evidence on #673,
not as an accepted change. Permanent post-merge reuse is a separate
implementation concern unless safely proven within this scope; no gate
downgrade or speculative shortcut.

## Observed regression and reuse audit

PR #680 red baseline 1d9d609e, run 48073471467, independent build job
147502280023: 6 new failures (stale, malformed and permanent-owned requests
on both main/dev), 220 passed and 2 skipped. Absent request already works.
The ordinary light primary feedback passed, demonstrating that independent
owner results need review and are not interchangeable with the required
full ready acceptance gate. The minimal repair short-circuits automatic
permanent draft selection before looking at an override; the light selection
and final acceptance paths are otherwise unchanged.

Existing actual reuse witness from #623/#637: ready run 47889561322 reused
full draft 47888599376, zero repeated qualification test executions,
37.54 s validation versus 216.2 s original runner; 4385 retained member
paths and bytes were identical, separate receipt 16092410070. A later
S123 ready run 47925738238 also reused actual full draft evidence (33.517 s
validation). Reuse is restricted to exact ready transition and checks
source/tree, prior run, artifact provenance, inventory, environment and
runtime. Current post-merge execution is intentionally retained: #623
records source-bound metadata/receipt concerns and the S125 differing
runner-kernel negative control. No permanent adoption shortcut is added.

## Align the existing qualification entry points

The repaired light draft run 48073895076 passed (31.8 s source runner,
no native execution); independent build job 147503840467: 226 passed,
2 skipped. The eight new cases now pass without changing earlier tests.
S126 archive tag verified at e600639998b8e515a7698d6ef6d576e418d7e987.

The current CI dispatch passes the string "qualification" through to the
runner without an active-only flag, whereas ready PRs and permanent pushes
pass "active-step". With the one current root this does not add model
executions, but it produces a different scope identity (also recorded by
#623 for S125). Normalize the two existing CI qualification entry points
to the same active-only selection; keep manual focused requests, draft
feedback, independent module dispatch and explicit historical maintenance
unchanged. No new workflow or option. Verify real ready and permanent
qualification summaries on the exact revision.

Merge policy review: MAIN owns the trusted /merge implementation and
requires the latest exact successful primary job, not advisory checks.
Operationally wait for the actual ready acceptance result, not an earlier
light draft check. The connector cannot read branch protection (403), so
no claim is made about protection-level enforcement of the interval before
a ready-event workflow becomes visible. No merge-policy or ruleset change
in I002. Any demonstrated readiness race needs an explicit coordinated
trusted-policy repair, not an additional speculative CI system.

The route-alignment draft run 48074354956 passed the source feedback
(25.6 s runner, 1635 unit tests, no native); the actual live GitHub
primary workflow metadata verification passed for PR #680. Independent
build job 147505447438: 226 passed/2 skipped; merge-policy 21 and CI
13 passed. README and handoff contained the deleted step.txt marker
and the handoff implied a mandatory build.yml. Correct these current
entry points and link to the lifecycle instead of duplicating it.
