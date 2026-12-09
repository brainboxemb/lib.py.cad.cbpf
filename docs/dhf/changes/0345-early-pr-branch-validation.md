# Change 0345 — Early PR branch-role validation

Issue #745, parent #374 (T10), approved maintainer correction 2026-12-09.
Baseline DEV 38626eba (I016 closeout). No modeling step.

## Problem and scope

PR #738 used an unsupported review/ branch and was refused only after expensive qualification. Run 48267790481 spent 195.6 s in the runner, including 120.7 s in the SolidCraft phase, and ran all eight infrastructure modules. The cause of the software classifier fallback is a separate issue. The replacement #743 skipped both software and module qualification. Move existing branch-role validation to the first step after checkout in both qualify-read-only and module-select. No package installation, module test, or CAD launch should precede it. Use the same standard-library merge-policy implementation without installing tooling. Do not change the required primary context, branch permissions, merge methods, final acceptance, or manual dispatch behavior.

## Existing conflict-recovery contract

A source audit found that ordinary merge_method deliberately rejects resolve/ branches as ordinary merge candidates, but merge_resolved qualifies a separate same-repository resolution review on a valid permanent target before the trusted owner command. Blindly applying merge_method to every PR would break that existing route. Keep its exact existing reference pattern shared with parse_resolution and same-repository restriction; allow read-only review qualification, not ordinary merge. For other branches reuse merge_method; permanent-lane candidates still require a same-repository head. No review/ permission and no new branch role.

## Work and acceptance

1. Confirm current DEV, open PRs, and existing merge policy, including reviewed resolution recovery. Record this change before implementation.
2. Add a small preflight entry point in the existing merge policy module; wire both read-only jobs immediately after checkout. Manual dispatch is unaffected. Keep the existing trusted merge command unchanged.
3. Exercise valid issue/, valid permanent-lane, review/ rejection, same-repository resolution review, invalid resolution ref, fork restriction, and manual/non-PR behavior with offline tests. Existing ordinary merge tests must still reject resolve/ and review/. Verify workflow ordering and no continue-on-error.
4. Use ordinary light draft checks. Do not launch an intentionally unsupported PR to provoke a full CAD run; test the preflight command offline using the concrete incident payload. Coordinate with S133 before exact Ready and permanent acceptance. Preserve all existing acceptance gates and the immutable S132 snapshot.
5. Record actual verification and costs. Separately reassess duplicate change detection, full fallback on uncertain metadata, repeated infrastructure checks, and runtime preparation. Do not add a new workflow, configuration file, modeling step or exception to trusted merge authorization.
