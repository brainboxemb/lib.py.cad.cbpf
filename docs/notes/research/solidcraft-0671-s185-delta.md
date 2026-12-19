# SolidCraft 0.61.0 to 0.67.1 — focused S185/S186 review

Date: 2026-12-18. Continuation of #947/#948, not a second functional
matrix or an engine upgrade. CBPF inspected at
`965f45de4774515d3819d4c9be3e6ae7a3418d01`. S185 full Draft run
50289581440 passed on the pinned 0.61.0 runtime.

## Evidence and bounds

- Qualified baseline: [0.61.0](https://github.com/tangency-labs/solidcraft/releases/tag/v0.61.0),
  source `4779e45a4dc7e81bded1b43a708281fc55cd3988`,
  runtime v0.3.14. The [canonical reference](https://github.com/brainboxemb/tool.cad.reference/blob/dev/reference/solidcraft/versions/0.61.0/SOURCE.md)
  contains 1,144 captured registry records, 1,080 typed input and
  1,078 typed output schemas. The earlier 1,134 literal declaration
  inventory is a different measurement, not a complete runtime registry.
- Latest stable release: [0.67.1](https://github.com/tangency-labs/solidcraft/releases/tag/v0.67.1),
  published 2026-12-17 21:52 UTC; release source target
  `f355961653da90c08163d1dda071513226684859`. A 2026-12-18
  nightly also exists, but is not the stable comparison target.
- The independent reference repository DEV version directory still ends
  at 0.61.0. No newer captured CLI registry or describe comparison
  was available there. This review compares pinned Rust command
  declarations and official release notes, not a 0.67.1 runtime test.
- Stable release notes reviewed for 0.62.0, 0.63.0, 0.64.0, 0.65.0,
  0.66.0, 0.67.0 and 0.67.1. In five source modules, literal
  `CommandSpec::new("id", ...)` declarations were extracted and
  compared by exact ID and declaration block. The following counts
  describe only those modules, not the whole engine.

| Command module | 0.61.0 | 0.67.1 | Added / removed IDs |
| --- | ---: | ---: | --- |
| features.rs | 34 | 34 | 0 / 0 |
| features_more.rs | 9 | 9 | 0 / 0 |
| sketch.rs | 50 | 50 | 0 / 0 |
| sketch_modify.rs | 16 | 16 | 0 / 0 |
| sketch_project.rs | 10 | 10 | 0 / 0 |
| Total | 119 | 119 | 0 / 0 |

Source: [0.61.0 command directory](https://github.com/tangency-labs/solidcraft/tree/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd)
and [0.67.1 command directory](https://github.com/tangency-labs/solidcraft/tree/f355961653da90c08163d1dda071513226684859/crates/engine/src/cmd).
An unchanged ID or declaration does not prove unchanged geometry or
wire schema. In particular, changed shared documentation macros may
affect many declarations without introducing an independent capability.

## Changes relevant to the current architecture and functional backlog

| Area | Source/release evidence | Existing CBPF boundary and action |
| --- | --- | --- |
| Rectangular Pattern | `solid.pattern.rectangular` adds `count_total`: occupied length including seed width ([#27936](https://github.com/tangency-labs/solidcraft/pull/27936), 0.67.0). Both directions use the same mode vocabulary. The sketch rectangular declaration still lists only the four previous modes. | S181/S182 count+extent means first-to-last station, not occupied length. Keep `rectangular_row_fields` and `pattern_quantities.py` semantics unchanged. New mode requires independent seed support/bounds and expression/edit evidence for each actual domain; no inferred Sketch support. |
| Path Pattern | `spacing_measured` adds straight neighbour distance alongside along-path distance. 0.66.0 also exposes spacing/extent in the UI ([#32950](https://github.com/tangency-labs/solidcraft/pull/32950)). | Distinguish arc length from chord distance and orientation. Existing path source and quantity owners remain; this is a later measured functional option, not a second history selector. |
| Split | New `keep_name_at`, `trim_planes`, `trim_piece.sides` and optional `trim_piece.at` ([#30674](https://github.com/tangency-labs/solidcraft/pull/30674), [#30697](https://github.com/tangency-labs/solidcraft/pull/30697)). Split Face accepts per-face body identities. | Highest cleanup opportunity after an engine upgrade: current retained Split uses Split then managed Remove, with two-piece role binding and inventory observations. A direct trim can replace that path only after proving retained piece identity, disconnected piece handling, sibling/root accounting, owner isolation, saved edits and stable naming. Keep ResultRef/BodyExecution as neutral owner. |
| Hole | `solid.hole` changes from direct handler to checked contract with typed FeatureResult. `to` adds linked sketch point. The `tip_angle` option is present in both revisions. 0.66.0 corrects To Object termination ([#32860](https://github.com/tangency-labs/solidcraft/pull/32860)). | S184 already provides blind drill points. No repeat implementation. After runtime upgrade, compare direct feature-name reply and strict accepted input fields against HoleCommand, including entry-ray and thread/depth tests. Only remove timeline inspection where observed FeatureResult proves exact identity under the same owner/suppression rules. |
| Revolve | To Object now permits a plane not containing the axis or a planar face as a terminating surface ([#23655](https://github.com/tangency-labs/solidcraft/pull/23655), 0.65.0). 0.63.0 fixes references to a split face ([#31257](https://github.com/tangency-labs/solidcraft/pull/31257)). | S185 owns semantic edge provenance, not general termination. Retain the current angle/axis contract. Test generated boundary identities and downstream selection independently before expanding extents. |
| Fillet / Chamfer | 0.62.0 changes the default overflow behavior for a constant single-edge fillet ([#30567](https://github.com/tangency-labs/solidcraft/pull/30567)). Several later releases extend fitting and geometry validity. | Upgrade risk: current EdgeModifierCommand sends `fit="exact"` and explicit tangent_chain, but no overflow setting. Compare old/new default, actual edge retention and named-operation picks with independent geometry and saved replay; do not assume fit controls overflow. |
| Shell / Draft | 0.67.0 can return a separate shell survivor ([#30444](https://github.com/tangency-labs/solidcraft/pull/30444)); a Draft may merge material lobes ([#34006](https://github.com/tangency-labs/solidcraft/pull/34006)). Draft command declaration unchanged. | Material cardinality audit, not permission to flatten multi-result values. Current scalar/owner checks must stay until exact result roles and consumption are proven. Existing selective Draft remains accepted S155–S157. |
| Align | `solid.align` adds `coaxial` and clarifies facing and flip semantics. | Shared rigid datum/placement owner remains; do not treat the optional coaxial mode as equivalent to current exact mate. |
| Sketch | Explicit sketch target documentation added to many create/constraint/modify commands; axis projection for mirror and new midpoint, ellipse equality and grouped constraint forms. | Keep current internal dimensions/constraints/projection ownership. Public solver authoring remains parked. Test exact curve IDs and result ownership before deleting sketch-session steps or broadening supported relationship types. |
| Sweep / Pipe / Coil | Relevant literal declarations in features.rs/features_more.rs are unchanged in the two pinned sources. Kernel and placement fixes include exact Pipe orientation on 3D curves ([#33039](https://github.com/tangency-labs/solidcraft/pull/33039)), Pipe cross-component movement ([#28079](https://github.com/tangency-labs/solidcraft/pull/28079)) and long coil cuts ([#32816](https://github.com/tangency-labs/solidcraft/pull/32816)). | S186 remains the next approved package after R6. Existing #1122 direct 0.61.0 evidence is eight cases, not proof of 0.67.1 behavior. Reuse section creation, exact path/operand identity, operation producer and material ownership. Retain custom-section, wall refusal and saved edit tests. Add future upgrade probes for 3D path start and cross-owner scope rather than broaden S186 silently. |
| Performance and response | 0.67.1 reduces repeated kernel checks for simple straight extrusions and new body validation ([#33252](https://github.com/tangency-labs/solidcraft/pull/33252), [#33238](https://github.com/tangency-labs/solidcraft/pull/33238)). It also corrects 0.67.0 file format numbering. | Candidate for runtime and catalog comparison; no CBPF speedup claimed. Compare identical model and export workloads, response identity, files and save/reopen/parameter edit behavior. |

## Ordered next evidence

1. Keep S185 qualification on 0.61.0 and finish the R6 ownership and
   consumer gate. Do not mix an engine change with the current architecture
   acceptance.
2. Obtain an immutable qualified 0.67.1 runtime image and capture two
   matching registry/describe reads in the existing reference owner.
   Compare exact field schemas, defaults and output contracts, not only
   release headlines.
3. Before any new feature scope, run the current unchanged full
   qualification and targeted retained/complete Split, generated edge,
   fillet overflow, Hole reply, Shell cardinality and Pattern saved-edit
   scenarios on the candidate runtime. Report failures and timings by
   exact source and image; do not weaken existing geometry oracles.
4. Only then assess whether managed Split removal or additional feature-name
   inspection is obsolete. Remove a superseded path rather than maintain
   a permanent parallel implementation. A migration or new public mode
   requires its existing change-first review.

No runtime capture, CAD probe or engine pin change was performed in this
source review. No new public contract or feature coverage is claimed.
