# Change 0444 — Shared material transition validation (S175 candidate)

Refs #947/#948, accepted S174, maintainer architecture-first direction
2026-12-15. Complete the existing P3 effect-validation obligation.
Internal consolidation only; pinned production SCPF 0baee90c unchanged.
No public API, neutral encoding, CAD command schema, geometry capability,
runtime, consumer migration or qualification gate change.

## Design

SolidExecutor already binds the exact material receiver through
BodyExecution before requesting owner observations. The bound command
determines whether its effect requires a complete before/after owner
inventory. Share that decision with validate_transition: fixed-participant
cut, Split, Scale and retained Split Move. Ordinary Move keeps its
existing response contract. Do not add a command registry or new ledger.

The three single-receiver managed operation branches repeat scope,
component owner and inventory checks. Use one scope and owner validation
route with the existing operation-specific diagnostics. Preserve the
fixed cut response-first validation precedence, and managed single-body
scope/owner-first precedence. Split retains its distinct partition effect
and the existing role/retention steps. Scale and retained Move share the
same exact receiver, no-created/no-removed, full inventory and managed
feature validation; only identity Scale allows an empty changed list.
Normalization must still reject missing/duplicate body identities.

Keep the existing owner verification before ledger commit, distinct
feature-identity checks, historical feature binding and exact response
diagnostics. No expansion of role-valued tools, arbitrary transforms,
or operation-history eligibility. The current restrictions are reviewed
separately at P3 exit; do not disguise them as general cardinality rules.

## Acceptance

- Inspect the actual code diff: one shared inventory-observation decision,
  one scope/owner route and one same-receiver managed transform effect
  validator, without unrelated changes.
- Retain all existing response and geometry tests. Add a focused unit
  witness for the shared bound-command classification, exact diagnostic
  precedence, same receiver effects, duplicate responses, identity Scale
  exception and retained Move rejection. Keep independent owner checks
  including foreign completed bodies and invalid owner IDs.
- Focused static/unit/source checks; full Ready, permanent acceptance
  and exact archive. Update the existing P3 exit review only against
  accepted source. No additional feature milestone or parallel roadmap.
