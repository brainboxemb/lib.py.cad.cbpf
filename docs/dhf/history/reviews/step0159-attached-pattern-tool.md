# S159 — Ordinary attached extrusion pattern tool

Date: 2026-12-13 UTC. Change 0427, PR #1015, issue #483.

## Functional result and compatibility

Join an ordinary rectangular pattern of a single exclusive extrusion
attached to the exact current receiver face. One literal rectangle or
two concentric circular boundaries, positive one-sided extent, default
XY directions and start alignment, no reversal or omission. Reuse the
existing applied face extrusion and exact feature repeat; no new
signature, neutral contract, independent tool body or consuming Combine.
Count includes the original and remains editable at count one. Refuse
independent use and metadata on the tool, unsupported profiles, historical
supports and attached cuts. Existing explicit patterns remain supported.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused source | 49099887191; 1807 unit, 479 integration, 7 architecture checks |
| Focused geometry | 49100043461; five cases passed, 23.88 s CAD tests, 50.0 s total |
| Full Ready | 49100184357; all required checks passed in 242.7 s |
| Candidate head | 2862c9db947f570f7cf892dd0300826d62b7b169 |
| Tested merge | cc93ee54049c903ba24a77e35a8cce7c88c4100f |
| Accepted DEV | 945fe6724973a861cac8c2912c1b6b352e398821 |
| Permanent primary | 49100675450; fresh execution, all required checks passed in 231.8 s |
| Permanent counts | 1807 unit, 479 integration, 539 tooling, 725 SolidCraft, seven architecture |
| Published evidence | ec82a2ea2c00e1e025915f2a2c1803b803620d6b |
| Immutable snapshot | snapshot/step0159, 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f |
| Exact tested/accepted/snapshot tree | bce87c5cbcaca030bf93974ededb8f51143fd3ca |
| Independent Extended | 49101138563, requested separately |

Twenty-one new source cases cover eligibility, precise command plans,
authored identity and refusal boundaries. Five measured cases include
rectangle and annulus with initial 1x1 and 2x2 counts, count/pitch/height
and wall edits, saved reopening, and a public component with annular
mounts plus three later face cuts. Independent volumes, bounds and
surface stations match; only the receiver body remains.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S158](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0158/manifest.json) | [S159](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0159/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 363.9 | 231.5 |
| CAD phase (s) | 280.0 | 172.1 |
| CAD cases | 720 | 725 |
| CAD workers | 4 | 4 |
| CLI launches | 1025 | 1027 |
| Tooling (s) | 39.9 | 25.9 |
| Unit (s) | 11.4 | 7.4 |
| Source integration (s) | 4.1 | 2.7 |

Qualification was 132.4 s shorter; CAD was 107.9 s shorter. The CAD inventory changes by 5 cases and 2 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (15.4 s) and `test_native_composed_seat_on_orthogonal_arms` (12.8 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 720 common cases: 839.7 → 553.1 summed case-seconds; 5 added identities (32.3 s), 0 removed (0.0 s). Median matched-case time ratio 0.66 across 698 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_attached_pattern_tool` (4 cases, 25.7 s); `test_public_attached_pattern_tool` (1 cases, 6.7 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0158/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0159/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

The initial source run 49099817570 failed formatting. Corrected the
format diff without changing test assertions or tolerance. Source and
geometry passed, then full Ready, owner integration and fresh permanent
qualification. Verified the immutable archive tree against the tested
and accepted merge. No production SCPF, runtime, catalog or test gate
changes.

Research #1011 also replays the complete catalog PlasticEnclosurePi
(source blob 70e33350c7d9a3e302f5e1d00dc10dbdf9438ebe) with only its
mounting-post syntax changed. Run 49101097579 passed nominal and
cumulative independent volumes, bounds, five user inputs, PETG material
and appearance, command inventory, save/reopen, restore and combined
parameter edits. Initial research incorrectly queried the generated
dimension parameters together with the user inputs; the documented
user filter corrected the query, not the expected inventory. This is
consumer-shaped library research, not a catalog change or independent
STEP acceptance.

Separate #1014 research established signed-axis symbolic-cylinder
repeat, count-one editing and spherical relief overlap. Public baseline
49100751773 confirms the moved cylinder join repeat is refused but the
moved sphere cut repeat already works in the measured plate via the
existing consuming Combine route. Do not treat sphere lowering as a
missing public capability on this evidence. Propose the bounded cylinder
join checkpoint for review; do not activate it from this retrospective.
