# Change 0237 — Reuse immutable developer-context test inventory

Refs #374 (T10), prior S106 audit and accepted S108 evidence
`e164cf0213a66e4d345233658ca739d977908768`.

S108 primary tooling JUnit records 365 cases and 60.915 s summed case time.
Developer-context cases account for 25.032 s; source/parameterized queries
(7.063 s) and direct scope (5.175 s) repeat full source extraction. The
existing production `context_from_inventory` API already supports reuse.
The test module issues 14 real-source `source_context` calls, each loading the
same API, specifications, declarations and Griffe binding inventory.

## Scope and work plan

1. Keep the existing test cases and every semantic assertion. Use a
   module-scoped read-only inventory at one exact checkout identity for
   the projection, formatting and routing assertions.
2. Keep the real `source_context` wrapper for a full Box query, compare its
   result against the shared projection, and retain the unknown-target
   wrapper error path. Verify that checkout identity has not changed before
   and after fixture use. No product cache or source behavior change.
3. Compare collected test identities and before/after JUnit case times;
   distinguish fixture setup time from case time and report wall time.
   Keep the independent module and full primary qualification gates.
4. Deliver with the compatible read-only maintenance PR if its exact
   qualification is still pending; otherwise use the next maintenance
   boundary. No changes to native coverage, product test assertions,
   scope selection, step marker, frozen snapshot or accepted evidence.

Expected extraction count: 14 to 3 (one shared inventory and two independent
wrapper calls); savings are not claimed until measured.

## Measured candidate feedback

Exact draft head `5a6c8287`, tested merge `596d638e`, run 47662572680,
artifact 15993676523 (ZIP CRC verified): all 11 developer-context JUnit
identities match S108, all pass; summed case time 25.032 -> 4.459 s (-82.2%).
JUnit includes fixture setup/teardown; independent verification run
47662572475 artifact 15993186911 also passes the same 11 cases in 4.002 s.
Primary tooling gate 63.581 -> 39.460 s (-24.121 s, -37.9%) on different
runners; not a controlled benchmark or a measured native speedup.
Total tooling cases 365 -> 366 (the additional frozen-maintenance rejection
case in Change 0235); no cases removed. Full exact-base qualification is still
required. The S108 source and accepted evidence remain immutable.
