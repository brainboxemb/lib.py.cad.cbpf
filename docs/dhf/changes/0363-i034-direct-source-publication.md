# Change 0363 — Direct source selection and publication

Issue #797; parent #374. Baseline DEV 0f25d5ce. Independent of I031–I033.

## Measured baseline

I030 permanent run 48329628891, publish-agent job 148395595670:
pip starts at 14:56:32.5078179Z and publication starts at
14:56:38.6038929Z (6.096 s including step transition); three local
tooling wheels built. I032 draft run 48330040993, selector job
148395677414: pip starts at 14:56:37.6433598Z and selection starts at
14:56:41.0844468Z (3.441 s including transition); one local CI wheel.
These are observed individual runner intervals, not a controlled benchmark.

## Design and ordered acceptance

1. Reuse common source_setup for CI module selection, agent publication,
   and four full-closure Pages lane/claim jobs. Prepare external pinned
   requirements and absolute source import roots from the exact selected
   checkout. Preserve checkout and authority, dispatch guards and outputs.
2. Keep the static publisher and its test job narrow: only common external
   dependencies and common/Pages source roots. Extend source_setup with
   one explicit opt-in to the declared test extra, avoiding an unpinned
   or duplicated pytest requirement. Runtime/default calls remain unchanged.
3. Test the default and opt-in dependency selection and workflow contracts.
   Exercise the actual selector and atomic publisher in read-only PR checks.
   Retain independent installed-distribution tests (including pip check),
   product/package install proofs and immutable historical maintenance.
4. Qualify Ready against current DEV before integration. Measure actual
   selector and agent publication intervals. Full Pages writes still use
   the trusted MAIN workflow until reviewed promotion; no new live write
   test in a PR or premature performance claim.
