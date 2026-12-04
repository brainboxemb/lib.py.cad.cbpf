# Native layout pilot — not a qualified snapshot

This isolated diagnostic uses the accepted Step0080 package and the candidate
schema 2 tooling. It is not a new step, does not publish to any build branch,
and must not be merged as a production change. The purpose is to prove
actual separation of backend integration from full public Forge integration,
source-only tests and extended tests with the existing three-worker runtime.
Every active native test has an independently reviewable contract in code.
The retired sentinel deliberately fails if accidentally selected.
