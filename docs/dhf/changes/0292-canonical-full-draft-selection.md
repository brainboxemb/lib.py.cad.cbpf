# Change 0292 — Canonical complete draft selection

Refs #623, approved qualification-reuse investigation. Base S119
maintenance 28b40240; preparation independent of #622 consolidation.

The actual S118 draft and ready artifacts had the same tested merge SHA,
same seven JUnit inventories/outcomes, runtime and dependency observations,
but different exploratory/mode/scope metadata. Existing exploratory
evidence cannot be retrospectively promoted. First establish a single
canonical full-primary selection: an automatic PR draft with an explicit
branch-owned request for exactly the modern root active step and all five
configured layers, no model collections, uses the same qualification mode,
scope and canonical layer ordering as ready. Requested failure strategy
remains independent. A successful complete run must execute every gate.
Automatic default source feedback, any partial/targeted request, local
focused requests and historical layouts stay exploratory.

Do not change merge eligibility (draft remains unmergeable), publication
policy, ready event, test inventory or permanent qualification. This
preparatory slice is not yet reuse and does not avoid the ready rerun.
Add independent selection tests for exact full and negative cases; validate
full real evidence before integrating with the later receipt validator.
No new workflow or modeling step; no snapshot changes.
