# Change 0360 — Declarative trusted merge-policy workflow

Issue #788; parent #374. Baseline DEV 264861d7.
Independent of I029/I030.

## Design

Keep the existing owner command, primary gate, merge method, exact
identity and adoption binding implementation. Move the permanent
qualification identity check and dispatch into the merge-policy owner.
Run only the exact trusted workflow revision's code. A second checkout
contains the accepted source solely as Git/configuration data; no
candidate Python or shell code is executed with actions write authority.

The explicit non-PR dispatch job deliberately has actions-only write
authority and no checkout. Do not remove that boundary to obtain shorter
YAML. A separate read-only parser job, only for the existing owner
commands, checks the event and parses the exact grammar in trusted
Python. Its fixed workflow/ref/JSON inputs are consumed by the existing
no-checkout dispatch job. This adds a job only to explicit maintenance,
history and build commands, not ordinary PR qualification or merges.
Preserve existing error and summary semantics. Review this routing
decision before activating the policy on MAIN.

## Ordered acceptance

1. Extract and test exact accepted revision, software change detection,
   branch freshness, adoption dispatch and fresh fallback.
2. Extract and test the complete owner command grammar and reject
   malformed or unauthorized events. Preserve the dispatch job's
   actions-only permissions and no-checkout contract.
3. Review the trusted source separation and workflow output binding.
   Run existing offline governance tests and full Ready qualification.
   No live merge/dispatch using candidate policy from a PR.
4. Integration to DEV does not activate the trusted MAIN workflow.
   Reviewed promotion and operational validation are separate.
