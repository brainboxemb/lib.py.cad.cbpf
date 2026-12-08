# Step0127 — Automatic exclusive pattern-cut suppression

Change 0320 / #626. Corrected maintainer-approved scope: one
auto_suppress=True keyword on linear_pattern, internally reuse S119
native feature rules; no separate public suppress statement. Initial
positive count, later zero suppresses exclusive applied cut, positive
restores. Separate mandatory cuts stay active. Mixed sketch-local
suppression, chains and unsupported dependencies remain excluded.
No engine change, hidden editable parameter or topology split.
Production baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
positive-count contract preserved; additive CBPF convenience.

Accepted #681 at ae2c76e7 on I003-integrated DEV. Ready 48086546475,
permanent 48087751264 primary and archive green, snapshot 656e2b6d
verified. [Completion review](docs/dhf/history/reviews/step0127-pattern-suppression.md).
MAIN promotion and consumer adoption separate. General reusable planes
#297 next, independently qualified.
