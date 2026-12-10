# Change 0400 — Complete Stable history

Issue #918; maintainer-approved correction after S0137 promotion. Stable contains 87 historical step pages; development contains 137. The independent append accepts only the current stable milestone and cannot repair earlier gaps. No modeling change or new step.

1. Keep exact current stable qualification as the visibility boundary. Determine every missing historical step through that boundary, excluding parked steps; preserve existing legacy entries. Resolve immutable archive evidence for each missing step; investigation closures are historical records, not qualified software.
2. Reuse the independent read-only projection and Hugo renderer, producing a single batch overview and only missing step pages. Validate exact archive identities, full expected inventory, and output digest again in trusted publication. Preserve existing history and redirect trees and current/dev/test output using the existing lease and publication path.
3. Keep ordinary DEV append and existing single-step behavior unchanged. Test gap repair, no-op, evidence boundary, preservation and completeness. Qualify, promote the correction, and verify Stable contains all 137 step pages and a parked S0091 row. No historical CAD execution, snapshot changes, or extra workflow.

## Same-step publication correction

After #920, permanent MAIN qualification preserved the original accepted step manifest and published the current qualified source under `current/step0137/manifest.json`. Stable visibility must select the current step evidence when present, as the current Pages projection does. Reject invalid current evidence rather than falling back to an old snapshot. Retain both manifests; no changes to historical evidence.

The existing read-only MAIN history verification now exercises the real missing inventory if there is a gap, composing the resulting Git tree without publishing. Once complete it returns to the small incremental append proof. This catches archive/projection failures before another promotion and adds no workflow job.
