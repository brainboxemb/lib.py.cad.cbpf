# Change 0236 — DHF history separation and accepted step reviews

Status: maintainer-directed documentation follow-up, 2026-12-06, #547.
S108 already accepted at b1e856fa, snapshot/step0108 at 8beff013.

Objective: keep completed product milestone reviews and historical
product/verification designs in DHF history, and repository maintenance
and CI/Pages design history in notes/archive. Use stepNNNN-topic.md.
Do not write a final review until permanent qualification and immutable
archive have been verified.

Scope: Markdown only; preserve existing product/verification design records,
move five historical infrastructure design notes and Git repair record,
repair current links, update accepted S108 status and add its final review.
No product, API, tests, CI configuration, snapshot index contents, evidence
or tags change. Technical JSON migration belongs to archive/build/Pages
owners in a separately qualified change; preserve historical checkout paths.

Verification: review exact Markdown diff and moved content, resolve current
relative links, verify existing S108 accepted source/evidence/snapshot remain
unchanged, run existing docs-only merge classifier and merge policy. No new
CAD qualification or permanent evidence overwrite is required.
