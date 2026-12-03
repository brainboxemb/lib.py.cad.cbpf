# Change 0087 — consumer edge-modifier parity priority

Status: maintainer approved 2026-12-03. Issues #262, #253, #260, #261. S64 then S65 after accepted S63. This change supersedes the earlier Text2D/Shell ordering, not their public design review.

## Contract and scope

S64 audits the actual public and native fillet/chamfer behavior against production Forge v0.30.1 (538faa7e999b5b40c111d1a7c105bbceb15c7ce5) and the accepted predecessor. Record a matrix covering signatures, edge/face and named/wildcard selectors, inner and outer boundaries, concave/convex blends, sequential features, generated topology, asymmetric distances/flip, tangent chains, native parameters, documentation and regressions. Link full library inventory #261. Classify source presence separately from native qualification. Functional parity is the goal, not legacy implementation or automatic API aliases.

Correct #253 with exact observed current-body face-name decomposition, including embedded separators and repeated-edge numbering. Reject unresolved or ambiguous requested selection; never blindly strip genuine face suffixes, guess a pair or silently lose edges. Review selection-local evidence and preserve existing provenance. Keep native identity and topology in the backend. No frontend coordinate approximation or synthetic geometry.

S65 adds immutable, chainable `Edges + Edges` union of semantic selections, separate from Anchor composition. Each constituent resolves against the same current receiver; deterministic deduplicated native edges feed one native fillet/chamfer feature. Mixed selector types and reuse are supported within existing qualified constituent capabilities; invalid or ambiguous constituent selection fails explicitly. Do not silently flatten away ownership or change the meaning of existing selectors.

## Design impact

REQ-012/014: observed topology and feature ownership remain backend responsibilities. REQ-002/015: semantic composition is backend-neutral, no native handles in IR; adapter capability claims require evidence. REQ-013: retain expressions and native history. REQ-005/021: public contract and executable examples must agree. REQ-004/022/024: new independently runnable snapshots, existing dependency guards and full qualification. No production or consumer repository writes, no modification of accepted snapshots.

## Acceptance

- S64: compare actual production/current source contracts; publish findings with exact pins and follow-up issues. Test repeated native names, embedded separators, ambiguity, genuine suffixes, ordinary existing selections and selection after topology changes. Use independent Wall Hook geometry reference, verify inner/outer front/back perimeter, ordered cuts/blends and saved upstream edits. Distinguish remaining gaps explicitly.
- S65: unit/IR and native tests for chaining, overlap, mixed selectors, reuse and invalid constituents. One native feature per group, disjoint fillet and chamfer geometry, saved-edit/reopen proof. CornerBracket sequence: inner fillet, origin chamfer, two grouped arm-end pairs of different sizes, separate top/bottom chamfer. Track independent lineage blockers separately; generic composition need not wait for full consumer completion.
- Preserve #184 orientation limitation until native evidence and reviewed public semantics justify change; no implicit tangent-chain default change. Broader gaps from the audit receive separate scoped reviews where necessary.
- Full exact-head gate before each merge to dev; permanent dev qualification and explicit main source promotion. Carry outstanding findings into plan and design log.

## Ordering

S66 Text2D, S67 Shell, S68 open paths, S69 sketch modifiers, S70 Tube family, S71 native Pipe (design pending), followed by previously reserved Revolve, Loft, Sweep, HUB75 and component parameter work. Ordering does not constitute approval of unresolved public signatures.
