# Native layout pilot — not a qualified snapshot

This isolated diagnostic uses the accepted Step0080 package and the candidate
schema 2 tooling. It is not a new step, does not publish to any build branch,
and must not be merged as a production change. The purpose is to prove
actual separation of backend integration from full public Forge integration,
source-only tests and extended tests with the existing three-worker runtime.
Every active native test has an independently reviewable contract in code.
The retired sentinel deliberately fails if accidentally selected.

## Shell / Tube migration

The original five Shell and eight Tube native nodes now have a concrete
migration candidate: four direct adapter Shell nodes (two circular/rectangular
saved edits, true elliptical offset and rejection), one public Shell example
and eight public Tube nodes. All original geometry, edit, parameter,
documentation and persistence assertions are retained. The existing direct
box pilot is the fourteenth primary node. No claim is made that this lowers
the test count or runtime; the first goal is ownership and readability.
The original Step0080 modules remain untouched.

The direct adapter inputs are authored typed IR, not captured output of the
frontend or calls to Forge. Native lifecycle fixtures contain only setup,
transport and evidence writing. Assertions are visible in the test functions;
the ellipse observation helper performs explicit queries and returns raw
results, and mathematical helpers compute independent expected values.
