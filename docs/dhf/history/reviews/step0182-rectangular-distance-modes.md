# S182 — Independent rectangular pattern distances

**Completed:** 16 December 2026  
**Delivery:** accepted on DEV; permanent qualification and immutable archive verified  
**Implementation:** [PR #1113](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1113) · [Change 0451](../../changes/0451-independent-rectangular-distance-modes.md)  
**Qualification baseline:** SolidCraft 0.61.0, Docker v0.3.14

## 1. Executive summary

A rectangular pattern can now use a different distance definition in each
direction. Previously, a rectangular grid used a count and a pitch on both
axes, even though S181 already supported four distance choices for a
single-direction pattern. Model authors can now combine these four choices
freely in Shape and Sketch rectangular patterns, without calculating a
uniform pitch or an artificial count.

The original object remains in place. The authored expressions remain
editable in the generated SolidCraft model, and the number and positions
of copies are recomputed by the corresponding SolidCraft commands.
Existing count-and-spacing source remains compatible.

This is a functional extension of the existing pattern family, not a
second pattern implementation or a new architecture program. It uses
the quantity evaluation, source ownership and feature identity rules
already established in S162–S181.

The permanent qualification passed all five required gates. The published
test results contain 4,547 executed cases across the five main test
categories, 40 more than S181. The ten new measured SolidCraft replay
cases passed. The accepted source and archive have no file differences.

The remaining pattern restrictions are explicit: occurrence distance
modes, reference-based extent modes and broader source-family eligibility
are outside this delivery. No MAIN promotion, runtime or production SCPF
change is included.

## 2. What the model designer can do now

### Distance choices

Each axis independently uses exactly one of the following definitions.
The positions below assume start alignment, no reversal and an original
at coordinate zero.

| Distance definition | Example for one axis | Resulting stations (mm) |
| --- | --- | --- |
| Count and spacing | count = 4, spacing = 30 | 0, 30, 60, 90 |
| Count and extent | count = 4, extent = 90 | 0, 30, 60, 90 |
| Count and cyclic gap list | count = 5, spacing_list = [10, 20, 30] | 0, 10, 30, 60, 70 |
| Spacing and extent | spacing = 30, extent = 80 | 0, 30, 60 |
| Spacing and extent, copy at end | spacing = 30, extent = 80, copy_at_end = True | 0, 30, 60, 80 |

Copy at end is an option of spacing and extent, not a fifth independent
distance mode. Count includes the original. Extent describes the
first-to-last span rather than the distance between two adjacent copies.

### Example A — existing uniform grids remain valid

```python
from cbpf import Box

model = Box(4, 3, 2).rectangular_pattern(
    count=(4, 3),
    spacing=(30, 20),
)
```

This still creates 12 separate bodies at four X positions and three Y
positions. A single scalar spacing still applies to both directions.
No migration of existing model source is required.

### Example B — one fixed-count row and one extent-driven row

```python
from cbpf import Box

model = Box(4, 3, 2).rectangular_pattern(
    count=(5, None),
    spacing=(None, 30),
    spacing_list=([10, 20, 30], None),
    extent=(None, 80),
    copy_at_end=(False, True),
)
```

The X direction uses the cyclic gap list and the Y direction uses the
extent-driven pitch, including the endpoint.

| Axis | Stations (mm) | Number of positions |
| --- | --- | ---: |
| X | 0, 10, 30, 60, 70 | 5 |
| Y | 0, 30, 60, 80 | 4 |

There are 20 bodies, including the original, in this non-overlapping
example. The mathematical product of the positions describes the grid;
the initial derived Y count is not an extra authored parameter.

For a 4 × 3 × 2 mm seed, the independent geometric expectation is
24 mm³ per body and 480 mm³ total. This is the expected geometry of the
documented example; the measured qualification uses the separate 2 mm
cube and plate witnesses described in section 5.

### Example C — the same contract in a Sketch

```python
from cbpf import Circle2D, Sketch

with Sketch("Hole grid") as sketch:
    seed = Circle2D(d=4)
    sketch.rectangular_pattern(
        seed,
        count=(5, None),
        spacing=(None, 30),
        spacing_list=([10, 20, 30], None),
        extent=(None, 80),
        copy_at_end=(False, True),
    )
```

The resulting sketch contains 20 circles at the same initial grid
positions. It can be used in the existing supported sketch profile
selection and material-operation workflows. The distance contract
does not change when moving from a Shape to a Sketch.

### Argument and compatibility rules

| Argument | Meaning |
| --- | --- |
| count | Pair of original-inclusive counts; None where a count is derived |
| spacing | Scalar broadcast or independent pair of pitches |
| extent | Independent pair of total spans |
| spacing_list | Independent pair of cyclic lists |
| copy_at_end | Boolean broadcast or pair; True requires spacing and extent on that axis |
| alignment / reversed | Existing shared or independent axis settings |
| suppress | Existing initial physical grid indices; source-family restrictions retained |

None explicitly omits a field on the corresponding axis. Conflicting
distance modes are refused rather than silently ignoring an input.
Ordinary count-and-spacing allows signed nonzero pitch. Gap lists and
derived-count distances use the established positive-length contract.
The initial grid is limited to 500 positions including endpoints.

Public descriptions: [Shape rectangular pattern](../../../../api/modeling/features/shape-rectangular-pattern.yml)
and [Sketch rectangular pattern](../../../../api/modeling/sketch/rectangular-pattern.yml).

## 3. Functional consistency and saved editing

The distinction between initial position and persistent identity matters
when parameters change the grid.

An applied solid feature omission refers to a logical slot relative to
the original. If that slot disappears during a count reduction, the
omission can become inactive; it applies again when that slot is restored.

A Sketch circle omission instead changes the actual observed circle to
construction geometry. Surviving circle identities retain that status.
When a circle is deleted and later recreated by a parameter edit, it has
a new identity and does not inherit the previous construction flag.

| Operation | Surviving position | Deleted and recreated position |
| --- | --- | --- |
| Applied solid feature omission | Remains omitted | Logical omission is restored |
| Sketch construction suppression | Retains construction state | New circle is not automatically suppressed |
| Fixed Sketch profile selection | Retains selected curve identity | No automatic rebinding is promised |

This is a measured difference in the two SolidCraft mechanisms, not a
reason to introduce two different public distance APIs. The original seed
cannot be suppressed in either domain. Automatic Sketch suppression is
not extended by this step.

## 4. Implementation and architecture review

Before S182, independent single-axis distance evaluation was already
available from S181. The implementation therefore extends the existing
rectangular intent and its consumers, rather than adding a second
operation family.

| Responsibility | Change in S182 |
| --- | --- |
| Public authoring | Shape and Sketch use the same rectangular_inputs conversion for pair arity, scalar broadcast, optional values and boolean endpoint choices. |
| Neutral quantity evaluation | Both directions use the existing linear_row evaluation and product validation. Authored scalar expressions remain separate from numeric initial station evidence. |
| Neutral operation intent | BodyPatternIR and RectangularPatternIR carry the two existing axis rows and their respective distance inputs. Legacy constructors and inherited Sketch pitch are retained. |
| SolidCraft command lowering | rectangular_row_fields emits the corresponding first- or second-axis fields. Sketch first-axis naming and solid first-axis naming remain adapter details. A derived count is not emitted as an authored count. |
| Observed Sketch grid binding | GridBinding now supports explicit station positions on either axis. Measured circle centers resolve to exact, unambiguous initial indices, including a nonuniform second direction. |
| Material ownership and feature identity | Existing source eligibility, applied-feature selection and result ledger are retained. No new material owner or operation executor is introduced. |

The essential flow is the same in both domains:

```text
Public rectangular_pattern arguments
                |
        Shared argument conversion
                |
      Existing neutral axis-row evaluation
                |
        Existing operation intent
                |
       SolidCraft command translation
                |
        Observed geometry / identities
```

The last stage retains domain-specific responsibilities: solid applied
omission uses logical feature addresses; Sketch profile and construction
selection uses observed curve IDs.

The second-axis observed-station extension refuses an ambiguous coordinate
match rather than arbitrarily selecting the first curve. This is important
for correctness when the input contains closely spaced stations.

The actual PR contains 26 changed files, 1,062 additions and 127 deletions,
including tests, documentation, specification and qualification inventory.
These figures describe the complete PR, not the size of the product
implementation alone. The architecture acceptance decision is based on
shared owners and measured behavior, not on the number of changed lines.

No changes are made to R1–R5 closure, production Forge, runtime or MAIN.

## 5. Verification — what was actually tested

The source-level tests cover all 16 combinations of the four independent
axis modes in both public authoring domains. Their expected station sets
are literal fixtures rather than outputs from the production station
evaluator. They check exact command fields, computed initial cardinality,
physical index ordering and observed curve binding.

| X mode / Y mode | Count / spacing | Count / extent | Count / list | Spacing / extent |
| --- | --- | --- | --- | --- |
| Count / spacing | Pass | Pass | Pass | Pass |
| Count / extent | Pass | Pass | Pass | Pass |
| Count / list | Pass | Pass | Pass | Pass |
| Spacing / extent | Pass | Pass | Pass | Pass |

This is a source and command-contract matrix, not a claim that all 16
pairs were separately executed as SolidCraft geometry in every feature
and component family.

The 30 additional unit cases include the 16 combinations, ten invalid
definitions and four targeted checks of symbolic/shared pitch, original
and omission mapping, the exact 500-position boundary and ambiguous
second-axis binding.

### Measured SolidCraft scenarios

The ten new adapter cases exercise five model types in both axis orders.
They use a centered reversed count-list row and an end-aligned
spacing-extent row with an endpoint copy.

| Model | What is measured | Both axis orders |
| --- | --- | --- |
| Whole-body repetition | Exact centers, body count, each 2 mm cube closed and 8 mm³, original and feature identity | Pass |
| Applied cut repetition | Exact bore centers, omitted logical slot through shrink and regrowth, plate geometry and feature identity | Pass |
| Sketch grid | Circle centers and radius, original and surviving curve IDs, no unexpected material | Pass |
| Selected-profile extrusion cut | Exact selected IDs and corresponding bore centers during edits while selected curves survive | Pass |
| Suppressed-circle extrusion cut | Construction state follows surviving IDs; recreated circle has a new identity and returns to material selection | Pass |

For the plate cases, the independent closed-volume expectation is:

```text
V = 240 × 240 × 8 - number_of_bores × pi × 1² × 8 mm³
```

The unrelated witness cube must remain closed, retain its bounding box
and volume of 8 mm³. The tests verify actual circular face centers rather
than relying on the volume check alone.

The replay starts with 4 × 4 positions and independently edits gap, count
and span. The list direction grows, shrinks to one original and is restored.
The extent direction changes from a partial endpoint to an exact multiple
and to a longer span. Models are saved and reopened after each applicable
edit. The selected-profile case deliberately stops before the selected
curve is retired; it does not assert an unqualified rebinding contract.

Sources: [unit fixtures](../../../../tests/unit/test_rectangular_distances.py)
and [measured replay fixtures](../../../../tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py).

## 6. Permanent acceptance evidence

All figures in the following table come from the published S182
JUnit records at evidence revision cd35f9a6. No failures, errors or skips
are reported in these five test categories.

| Test category | S181 | S182 | Difference |
| --- | ---: | ---: | ---: |
| Unit | 2,530 | 2,560 | +30 |
| Source integration | 504 | 504 | 0 |
| Tooling | 539 | 539 | 0 |
| Architecture | 7 | 7 | 0 |
| SolidCraft backend | 927 | 937 | +10 |
| **Total** | **4,507** | **4,547** | **+40** |

These totals are executed tests, not a percentage of the original
377 upstream candidate command IDs.

| Acceptance item | Result / exact evidence |
| --- | --- |
| Focused candidate | [49769278839](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49769278839), 2,560 unit and ten selected SolidCraft cases passed |
| Full Draft | [49769847665](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49769847665), passed, 313.9 s |
| Ready | [49771419305](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49771419305), qualify-read-only passed after full execution |
| Accepted DEV | [8794bff5](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/8794bff5c0668596fc57432edad0c0ee6ffb0927), owner-policy squash |
| Permanent | [49772872640](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49772872640), qualify-and-publish and archive-accepted passed |
| Published manifest | [Exact evidence cd35f9a6](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cd35f9a69d6f92934ea4f704ef3a6a1d2a2dfc4c/step0182/manifest.json), exact accepted source and all five gates passed |
| Immutable archive | [snapshot/step0182](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0182), commit 4408399e1514fd6185bc7ccb16f1c5e6760f6bc2 |
| Archive equivalence | GitHub comparison of exact accepted source to snapshot returned no changed files; archive commit records accepted source and evidence revision |

The permanent manifest reports 310.6 seconds of qualification, including
243.9 seconds for the backend check. The four worker XML suites contain
216 + 252 + 258 + 211 = 937 executed SolidCraft cases.

The accepted primary result and immutable archive are verified. The
agent publication and independent Extended run were still in progress at
the acceptance observation. They are separate from the required primary
gate; this report does not claim that they passed.

## 7. Development efficiency and interruptions

### Historical performance comparison (19 December 2026)

This retrospective uses the published permanent [S181 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0181/manifest.json) and [S182 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0182/manifest.json), with the corresponding backend JUnit inventories. It does not replace the original acceptance.

| Measurement | S181 | S182 |
| --- | ---: | ---: |
| Full qualification (s) | 412.5 | 310.6 |
| CAD phase (s) | 329.9 | 243.9 |
| CAD cases | 927 | 937 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 37.8 | 30.4 |
| Unit (s) | 13.3 | 10.2 |
| Source integration (s) | 4.0 | 2.9 |

The permanent qualification changed by -101.8 s, of which the CAD phase changed by -86.0 s. The measured CAD inventory changed by 10 cases and the launch count by 0. These are separate hosted executions, not a controlled benchmark; overlapping check durations are not additive. The permanent result does not establish active work time or causation. See the [review index](README.md) for the comparison convention.

**CAD workload by exact JUnit identity.** 927 common cases: 1146.1 → 852.3 summed case-seconds; 10 added identities (22.9 s), 0 removed (0.0 s). Median matched-case time ratio 0.76 across 916 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_rectangular_distances` (10 cases, 22.9 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0181/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0182/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.


### Implementation feedback

| Run / checkpoint | Observed outcome | Correction or follow-up |
| --- | --- | --- |
| 49768096389 | New replay module missing from primary inventory | Register the module; preserve inventory gate |
| Subsequent early checks | Formatting and import-order failures | Correct source formatting without changing assertions |
| 49768862009 | Static and API checks passed; existing malformed-count diagnostic failed | Restore precise argument diagnostic; add boundary and ambiguity cases |
| 49769278839 | Focused qualification passed | Allocate full S182 qualification |
| 49769847665 | Full Draft passed | Review source and Ready |
| 49771419305 | Ready passed | Request owner-policy DEV integration |
| 49772872640 | Permanent primary and archive jobs passed | Verify published evidence and immutable source |

The early qualification failures were avoidable preflight defects, not
evidence of an unsupported distance mode. They should have been caught
by checking the new test-module inventory, formatting and retained
diagnostic before requesting qualification. No existing test assertion
or gate was removed.

### Work performed while qualification was running

Forward design was performed against the completed audit and existing
source rather than starting another functional inventory.

| Deliverable | Recorded result |
| --- | --- |
| S183 extrusion extent design | [Draft #1114](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1114), 135 added lines; current owners, measured finite/mixed-side probes, acceptance oracles and reference-mode questions |
| Public sketch relations design | [Draft #1115](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1115), 146 added lines; public binding over the accepted S147–S153 implementation and actual missing relation modes |
| Associative-reference design | Existing audit and current source inspected; a separate branch created. At the report's evidence cut-off, the intended design file had not been committed. No completed design delivery is claimed. |

The proposed APIs in these forward designs are not accepted product
features. Their remaining design decisions must be reviewed before
implementation. They are independent preparation, not new numbered
research milestones.

### Unnecessary interruption register

The maintainer explicitly requested sustained productive work and an
account of every avoidable stop. The following interruptions are
observable in the conversation. Times identify the maintainer's messages
in UTC on 16 December, not independently measured idle durations.

| Observed interruption | Classification | What should have happened instead |
| --- | --- | --- |
| Following the 10:13:41 continuation request | Avoidable: the response restated the forward-planning method without making a repository change. The maintainer had to repeat the request at 10:14:00. | Inspect live acceptance, perform independent design work and deliver an actual change or evidence record before reporting. |
| Following the 10:14:00 continuation request | Avoidable: the response ended after requesting the S182 merge and reviewing existing research. The maintainer asked at 10:16:03 why work stopped. | Continue the independent extrusion design while the merge and permanent qualification proceed. |
| Following the 10:16:03 intervention | Avoidable: the response ended after the first extrusion design PR, although the following public sketch and associative-reference designs remained available. The maintainer intervened again at 10:19:37. | Continue forward design and preparation until a real dependency, a required maintainer decision or the execution limit is reached. |

Three avoidable response boundaries are therefore identified in the
observable part of this batch. The later maintainer feedback at 10:23:28
changed the immediate priority to the quality of this completion report;
it is not counted as another voluntary agent stop.

Actual active agent time, exact idle durations and the total duration
of earlier work outside the visible conversation are not independently
measured. The CI durations are measured and reported separately. No
claim of an uninterrupted 30-minute session is made.

A necessary dependency was the successful permanent qualification and
archive before issuing this final review. That dependency did not block
independent design preparation. The repeated response boundaries were
not technically necessary merely because CI or merge automation was active.

### Improvement for the next work package

Maintain one active implementation package and two or more prepared
forward designs. Finish useful independent work during qualification.
Record actual interruptions, their cause and remaining useful work as they
occur; do not omit them from the final retrospective. Review the
test inventory, formatting and legacy diagnostic expectations before
expensive qualification. Keep full acceptance unchanged.

The maintainer also identified deteriorating report readability and loss
of substance. Completion reporting must explain the functional result
first, show representative before/after model source and measurable
behavior, explain actual source changes and reuse, and separate remaining
limitations from verified acceptance and execution efficiency. Exact
revisions and run identifiers support the engineering explanation rather
than replace it.

## 8. Remaining functional scope and next decisions

| Remaining item | Disposition |
| --- | --- |
| Occurrence distance choices | Not part of S182; existing occurrence contract retained |
| Reference-based pattern extents, e.g. To Object | Separate missing mode; no implicit coverage claim |
| Broader body, sheet and applied source-family eligibility | Existing restrictions retained; only exact missing combinations should become future work |
| Sketch automatic suppression and dynamic selection after retirement | Existing bounds retained; do not claim new persistence behavior |
| Extrusion extents | Next functional package; #1114 uses the existing measured finite/mixed-side evidence and identifies reference-mode questions |
| Public sketch constraints | #1115 prepares public access to accepted internal S147–S153 functionality |
| Associative references and later features | Group the remaining functional differences from #948/#1106; no second audit or architecture program |

S182 completes the four ordinary distance choices in two independent
directions for the documented Shape and Sketch scope. It does not complete
all pattern functionality or all SolidCraft modeling capabilities.

The immediate next decision is the complete extrusion-extent contract,
including the exact public representation of independent symbolic finite,
through-all and supported reference-based sides. Larger future packages
should follow the concrete missing functional behavior, rather than
repeat previously completed architecture or reopen entire feature families.
