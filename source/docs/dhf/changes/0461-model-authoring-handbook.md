# Change Request 0461 — Rebuild the model authoring guide as a coherent handbook

Status: approved 2026-12-21 by the maintainer.
Issue: [#1157](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1157).
Baseline: DEV `c2ed817eb0546ad54f677dcaccca1d9f979dae20`.

## Reason and scope
The 664-line guide grew into a flat collection of examples, API details and historical migration notes. Readers cannot readily find the modeling method or the reason for choosing an operation.

## Proposed design
Keep the existing guide path as the single authoring handbook. Organize it in thirteen numbered chapters: purpose, design principles, model structure, parameters, coordinate systems, sketches, solids, features, repetition, assemblies, configurations, specialized modeling and verification. Explain the design choice before giving a concise example or linking to the relevant API contract. Keep historical migration advice separate from current usage. Preserve useful existing constraints and examples by referring to their authoritative API records and executable sources. Do not duplicate signatures, exhaustive limitations or test results.

Affected callers are readers, agents and the existing documentation projection. No Python classes or callers change. No new step, snapshot, API, test, CI, pin or publication architecture changes.

## Implementation and acceptance
1. Map every old heading to a new chapter or an authoritative reference.
2. Rewrite the guide in place, keeping existing decisions and precise operation semantics.
3. Check all relative source links against the selected revision, verify examples against the existing contracts, and review the complete reading order.
4. Run existing documentation checks and governed DEV integration, then promote using the existing stable policy.

Acceptance: one coherent handbook, distinct chapters with practical modeling advice, no contradictory API claims, no missing essential guidance, no broken source links, and successful documentation acceptance. Existing historical snapshots remain untouched. No new CAD run is required solely for this prose revision.

Risk: shortening may lose a restriction or historical context. Retain the old revision in Git history, explicitly route readers to relevant contracts, and revert the documentation-only change if necessary.
