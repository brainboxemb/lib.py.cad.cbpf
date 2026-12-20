# Change 0450 — Complete linear distance modes (S181)

Refs #947/#948, #1096, parked #1097, accepted S179/S180 and #1109.
Functional coverage, not an architecture correction. The maintainer
approved the one-to-one SolidCraft UI mapping on 2026-12-15 15:15 UTC,
parked it during the architecture audit, and accepted the functional
roadmap continuation on 2026-12-16. The exact current S180 follow-up
source is 588815c1124291a36c5565bcba1ba570a7e0d726; permanent run
49751609359 passed, current evidence 56988a8720a5770040fd6c435d4da02e44bfa21f.
S180's snapshot is unchanged. The closeout documentation #1110 is
independent; reconcile the exact accepted DEV base before Ready.

## Scope and input

Original matrix commands solid.pattern.rectangular and
sketch.pattern.rectangular; R01/R02/R11/R12/R19/R20, C10/C13/C14.
Pinned SolidCraft 0.61.0, research #1096 run 49571586659 (60 direct
cases, 52 pattern and eight extrusion cases). Reuse the previously
approved existing Shape.linear_pattern and Sketch.linear_pattern
distance forms:

- count + signed nonzero spacing (unchanged)
- count + positive extent (unchanged)
- count + positive cyclic spacing_list
- positive spacing + positive extent, without count, optionally copy_at_end

The count is original-inclusive, initially at most 500. The first
station is the original; list cycling starts independently on each
side in centered alignment. Derived cardinality is not authored.
Exact divisors do not duplicate the endpoint. Initial validation must
refuse malformed combinations, nonfinite or nonpositive list/derived
distances and excessive count before mutation. Keep the existing
ordinary signed spacing and original-seed refusal. Applied omission
preserves the logical slot, not a moving endpoint. Existing Sketch
automatic suppression remains restricted to ordinary count-spacing.
No new occurrence, rectangular two-axis, circular/path, new source
family, extrusion, runtime or MAIN scope.

## Ordered implementation

1. Reconcile the parked candidate with the accepted shared owner
   ir/pattern_quantities.py. Add shared initial row/station calculation
   using existing pattern_count, pattern_scalar, linear_pitch and
   physical reversal. Preserve independent tests and authored expressions.
2. Integrate both existing neutral owners, authoring, unit roles and
   first-row command fields in commands/pattern.py. Do not revive the
   duplicate pattern_distance helper or a new operation hierarchy.
3. Reconcile initial count, physical/logical mapping, exact profile
   and applied omission binding. Match measured nonuniform stations,
   preserve the original and observed identity, refuse ambiguity.
   Keep the existing material ledger and source eligibility.
4. Qualify through existing test owners with independent station,
   geometry, saved-edit and identity expectations. Preserve all
   accepted S179/S180 and root occurrence behavior. Review actual
   source diff, public API/specifications/changelog, active step and
   exact qualification request. Run focused then full Draft/Ready,
   controlled owner DEV integration, permanent qualification and
   immutable S181 archive. No gate changes or research branch merge.

The old candidate is reference material only; its superseded step
number and stale product source must not be copied wholesale.

## Candidate evidence — 2026-12-16

The candidate is synchronized to DEV `8a6262a76544b4d65796af94ddf12d5df6d4f601`.
Focused run 49757824757 at `bdb41abb22fee45df7eb4b519d51ed0469bbc7e3`
passed all static checks, 2530 unit tests and 17 selected SolidCraft cases.
The nine new backend cases cover distance replay, applied omission and
fixed observed profile selection. Initial formatter and explicit dependency
inventory failures were corrected; the gate was not bypassed. The only
new declared layer dependency is pattern alignment to the existing neutral
pattern quantity owner. Allocate step0181 and run all five layers on the
exact final candidate before Ready; focused evidence is not acceptance.
