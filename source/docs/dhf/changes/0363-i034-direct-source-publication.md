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

## Draft evidence (2026-12-09)

- Selector: run 48332463247, job 148404378219, source preparation
  to selector invocation 1.402 s, versus the previous 3.441 s.
  No local tooling wheel built; only PyYAML 6.0.2 installed.
- Atomic publisher: run 48332463461, job 148404379216, source
  preparation 1.619 s; 14 tests passed in 4.05 s. The previous
  I031 run 48329913565, job 148395207882, took 4.155 s to prepare
  and 4.57 s for the same 14 tests, with unpinned pytest 9.2.0.
  I034 uses the declared pytest 8.3.5 pin.
- All eight independent installed-distribution jobs and PR Pages checks
  passed on the subsequent draft head (run 48334263566 and Pages
  48334263561). These are separate hosted-runner observations, not
  controlled comparisons or full qualification time savings.
- Agent publication and trusted Pages writes remain unmeasured. Ready
  acceptance must use the current DEV base after I033 integration.

## Current-base qualification checkpoint

The first Ready attempt on #798 and two subsequent attempts stopped
at the live governance metadata check, not at CAD or module tests.
The old PR's reported base differed from the checkout's actual merge
parent. Replacement #806 has the same seven-file change relative to
DEV; its draft primary 48339865013, eight installed-module jobs and
Pages 48339865097 passed. Modeling #800 then advanced DEV to a221c048.
The PR base field was explicitly refreshed, but Ready run 48340670329
still checked out the older c0216811 merge ref and refused. A new
synchronize event on the refreshed Ready PR must qualify the exact
current merge parents. Do not waive the live metadata check or reuse
an obsolete run. No change to code or policy in this checkpoint.
