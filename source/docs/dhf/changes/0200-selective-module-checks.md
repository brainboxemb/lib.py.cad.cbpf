# Change 0200 — Selective independent Python module checks

Continuation of maintainer-approved #479. REQ-004/023/024. Independent
module tests are supplemental; never use their selection to waive full
primary, permanent or snapshot qualification. Baseline dev de9e848a.
The prior matrix runs all eight owners in about 36 seconds; unnecessary
runner setup and package installations are the remaining cost.

## Design and execution order

1. Reuse Production Forge's watch-pattern/full-impact approach, using each
   existing modules/<id>/ci.yml as the owner metadata. Discover local
   package dependencies from pyproject.toml instead of maintaining a
   second dependency list in the workflow. Honor full-impact declarations.
   Add reverse dependency closure for changes in a self-impact module.
2. Select from the entire exact PR merge tree against its verified first
   parent (event base/head SHA); diff with --no-renames and NUL separators.
   Unknown executable paths, uncertain comparisons and shared workflow
   changes conservatively select all. Ordinary Markdown-only changes
   select no software modules; Pages preview remains independent. Invalid
   ownership/dependency metadata fails explicitly, not green.
3. Manual dispatch selects one owner or all; install its transitive local
   package dependencies in a clean venv without running their tests unless
   selected. Keep independent per-owner evidence and the no-build-in-Pages
   assertion. CI selection itself has its own standalone tests. Preserve
   existing stdlib primary change-classifier tests without adding YAML
   installation to the primary classifier bootstrap.
4. Test real Git merge comparisons, renames, unknown and Markdown-only
   paths, graph dependencies/cycles, watch patterns and manual dispatch.
   Independently compare actual selected jobs to expected jobs; use focused
   cheap qualification before exact-head full primary and policy squash.
5. Verify the frozen S97 source and evidence remain unchanged. No product
   code, API, test, snapshot or modeling milestone changes. Pages shallow
   checkout is independent Change 0199; do not stack on its unaccepted code.

The YAML loader uses the existing pinned PyYAML 6.0.2. The selector does
not alter the primary software-changes decision, only the supplementary
independent workflow. The existing primary classifier tests remain there;
new selector tests run in the independent CI owner job.
