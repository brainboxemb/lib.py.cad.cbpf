# Change 0317 — Permanent-lane draft selection (#622)

Candidate in independent test/build track, base
`20b2909086ba56a103bfe82b9af16d69975cf00c`. No milestone allocation or production changes.

Incident: promotion #662 run 48024772316 failed before product checks:
a permanent DEV head's historical build.yml differs from MAIN's; the
temporary branch request inheritance rule therefore rejects it. A draft
permanent-lane PR is not a request to execute a temporary issue override.
The ready promotion gate already uses the authoritative ci.yml active
selection.

## Design

For automatic draft feedback with source branch main or dev, choose
exactly the existing active-step qualification selection and strategy from
ci.yml, regardless of build.yml contents. Preserve the automatic-draft
indicator. This deliberately runs full qualification for permanent-lane
drafts (rare, promotion/synchronization review); it does not authorize
merge/publication, nor remove the exact ready check. Existing exact reuse
may avoid duplicate readiness execution where all inputs match. Do not
change temporary-branch automatic defaults, strict override validation,
manual focus, explicit strategy or historical all-step selection.

## Ordered checkpoints

1. Reproduce the mismatched inherited request on a permanent draft in the
   existing selection tests; add coverage for absent, malformed and stale
   requests and both permanent lanes. Assert exact ready selection, mode,
   scope and strategy. Verify temporary branch rejection remains intact.
2. Use minimal selection-only correction; no new workflow/scheduler.
   Run the actual build owner tests, existing source qualification, and
   preserve all existing negative tests.
3. Validate integration with the existing automatic-draft mode and
   current exact-evidence reuse checks. A live promotion replay requires
   a separate authorized permanent PR; do not manufacture one.
4. Refresh current base and agree integration boundary with modeling
   owner. Functional infrastructure change belongs in a future accepted
   numbered milestone; no rewrite of S125 or direct stable promotion.

## Regression and repair evidence

PR #673 red baseline head ca0a82ef, run 48038451031: build owner job
147381268586 reproduces six failures, 220 existing passed and 2 skipped.
Without an override the permanent draft incorrectly selects only source
checks; malformed/stale overrides reproduce the exact #662 error.
Repair uses two minimal selection branches, no workflow or runtime changes.
Head f8afdca4, run 48038785194: source qualification and build owner
147382519994 green, 226 passed and 2 skipped. The six regression cases
now match ready scope, including explicit strategy handling. Existing
temporary-branch negative tests remain green. No live permanent draft
or full native acceptance claim. Do not merge until the next compatible
integration boundary and current-base qualification.
