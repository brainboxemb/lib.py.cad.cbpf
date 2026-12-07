# Change 0267 — Sheet consumer parity (#594, #603)

Approved by maintainer 2026-12-07. S115 accepted source
9f75c238bffd6df3d69f52ba80d0880a03876b96, permanent qualification
47789764267 passed, immutable snapshot
5664127525446fa4bc0b79365acf988a2e35e331 exact tree
c9e77d42b7d34b51937e2df5106d4bcd370271be verified. Extended
qualification is independent. Keep the 0.57.0 runtime and S115 font
scope unchanged.

## Ordered implementation

1. Reuse existing sketch.linear_pattern and native extrusion on a
   flat SheetBase receiver, with independent original-inclusive
   positive counts in one sketch and direct cut, then native folds.
   Confirm both IR and Boolean planner constraints; use existing
   ExtrudeTranslator all-profiles mechanism and exact observed target.
   Bound the initial change to supported linear patterns, full-depth
   cuts on original flat blanks, no arbitrary CSG or new public API.
   First qualify minimal neutral IR and native saved count edits,
   then actual length-driven rail opening groups.
2. Extend explicit existing conditional feature suppression to the
   optional transverse cut before folds, including initially absent
   creation and component-local linked occurrence edits. No count=0,
   no fractional pattern, no Python replay, no silent clamp/suppression.
   Qualify 50–2000 mm, opening endpoints and all four folds; preserve
   existing explicit-repeat reference variant. See #594.
3. Support independent native sheet histories and ordinary solid roots
   in one functional component with qualified final rigid placement.
   Validate per receiver chain, not whole command list; retain strict
   rule/body/owner binding, no arbitrary sheet combines or continuation
   after rigid placement without evidence. Test two distinct sheets
   and solid, final move/rotate, saved/reopened rule edits, flat pattern
   per sheet and linked occurrences. Actual Latch #92 keeps eight
   physical bodies in three functional groups; no fusion. See #603.
4. Full exact-head qualification, review, governed merge, permanent
   qualification and archive. Coordinate downstream pin/actual consumer
   qualification separately; never change accepted reference geometry.
   Architecture audit #597 follows; #595 remains deferred.

Production parity: existing SCPF reference uses native sheet feature
patterns and component placement (pinned production baseline
538faa7e999b5b40c111d1a7c105bbceb15c7ce5, #413). Preserve existing
public shape, sketch and component syntax and sheet material/rule
identity. This extends CBPF's bounded combinations, not production
SCPF or new public pattern semantics. Recheck exact production parity
and native 0.57.0 constraints per slice; no general claim of all
sheet-metal operations or mixed configurations.
