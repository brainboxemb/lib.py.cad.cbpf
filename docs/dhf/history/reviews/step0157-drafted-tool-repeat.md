# S157 — Repeat applied Draft tools

Date: 2026-12-13 UTC. Change 0425, PR #1010, issue #999.

## Functional result and compatibility

Existing Shape.linear_pattern and Shape.mirror signatures and neutral
serialization are unchanged. Repeat the immediate consuming join of
a direct drafted box or supported straight contour extrusion as an
original-inclusive linear row with start alignment, no reversal and
no omissions. Reflect a direct drafted cut and its own immediately
following supported linear row together across YZ. Use the actual
consuming Combine and pattern feature names on the same live receiver.
No general detached tool grouping, whole-body pattern consumption,
standalone Draft repetition, other new pattern modes or mirror planes,
production SCPF/runtime changes or consumer migration. Retain the
existing result-role and variable Boolean response validation.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused source | 49088996215; 1759 unit, 479 integration and static/architecture checks passed |
| Focused geometry | 49089094474; six cases passed, 12.55 s CAD test execution |
| Full Ready | 49089236127; all required checks passed in 295.0 s |
| Candidate head | 8323814eb1b56fb360e45f47fad92a9a0b2a9952 |
| Tested merge | 5f9b227f26d0be4244280c4c97e515e32b7bbd44 |
| Accepted DEV | f4afab58d50e6e6e215055a12d55da35410c4dcf |
| Permanent primary | 49089796261; fresh execution, all required checks passed in 252.3 s |
| Permanent counts | 1759 unit, 479 integration, 539 tooling, 709 SolidCraft, seven architecture checks |
| Published evidence | ce63312a31689e992d1bbedc8c94fa58fbe614f9 |
| Immutable snapshot | snapshot/step0157, 7cde17ecd24600ff372ee3808ff864babefd1994 |
| Exact tested/accepted/snapshot tree | d95016e0aaf3d844ffff8b3156251485523dd9c5 |
| Independent Extended | 49090308617 requested, separate from primary acceptance |

Eleven source/plan regressions verify actual consuming feature spans,
both source orders and scoped refusals. Six geometry regressions
verify drafted join and cut-row reflection initially at count one and
three, unrelated body preservation, signed angle/count/pitch edits and
saved reopening. The two representative component-local Path2D
socket/key cases use the actual named inclined/vertical flanks and
derived dimensions with count, pitch, ratio and dimension edits.
Measured sections and independent volumes match, and only the material
receiver survives. The component examples use count two and three
because their particular spacing expression divides by count minus one;
the generic linear row separately supports count one.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S156](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0156/manifest.json) | [S157](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0157/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 335.1 | 251.2 |
| CAD phase (s) | 252.4 | 180.2 |
| CAD cases | 703 | 709 |
| CAD workers | 4 | 4 |
| CLI launches | 1015 | 1019 |
| Tooling (s) | 39.8 | 31.7 |
| Unit (s) | 11.1 | 8.4 |
| Source integration (s) | 4.2 | 3.1 |

Qualification was 83.8 s shorter; CAD was 72.2 s shorter. The CAD inventory changes by 6 cases and 4 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (17.5 s) and `test_native_composed_seat_on_orthogonal_arms` (14.3 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 703 common cases: 743.8 → 602.0 summed case-seconds; 6 added identities (20.8 s), 0 removed (0.0 s). Median matched-case time ratio 0.79 across 701 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_drafted_tool_repeat` (4 cases, 11.2 s); `test_public_drafted_tool_repeat` (2 cases, 9.6 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0156/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0157/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Direct engine research #1007 and #1008 established exact Combine
feature replay, four/two-face profiles and saved count/pitch/angle
behavior before implementation. First candidate check stopped on a
missing TEST ID, the next on formatting; both were corrected without
changing geometry assertions. Source and six focused geometry checks
then passed. Full Ready ran all primary cases with four CAD workers.
The owner-policy squash retained the exact tested tree; permanent
fresh execution published the same source, and the archive was
verified against it. No test assertion, tolerance or gate was weakened.

While primary acceptance ran, the next P3 design was prepared in #948.
Research #1011 measured four overlapping-cylinder join/cut cases and
two unchanged-original-cut cases using existing operations; both
targeted runs passed. The old #995 branch conflicted with current
DEV, so the new overlap witness was run on an isolated branch from
the merged source, not by altering archived history or merging
research. No ordinary patterned Boolean product change was made.

## Remaining limits

The complete Acrylic Letter Clamp assembly, independent reference
volumes and physical insertion/fit are separate consumer work.
The nominal flank clearance is measured by prior research; the
shoulder-to-relief margin is only 0.033 mm and the clearance depends
on parameter edits. A closed body name does not prove connected
material in every disjoint case; the existing connected-result scope
and engine diagnostics remain, without a new connectivity classifier.
Resume #483 via a reviewed bounded checkpoint; static Combine member
lists do not follow count growth. No new step has been activated.
