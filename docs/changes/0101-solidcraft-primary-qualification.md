# Change 0101 — SolidCraft primary qualification and independent extended models

Maintainer direction 2026-12-03: SolidCraft is the active backend. Remove Mitcad
from routine qualification, including runtime preparation, dual-kernel comparison
and active support claims. Avoid duplicating full catalog model qualification in
every Forge step. Run extended model qualification independently after primary
qualification, analogous to the independent Pages dispatch.

## Primary gate

Keep static, unit, integration, API examples, docs and the complete library-level
SolidCraft native regression inventory. Small native models must prove geometry,
feature composition, parameter edits and rejection contracts. For each repaired
consumer bug keep a minimal reproducible native regression and require the actual
consumer model to pass once for feature acceptance. Do not retain a full production
model and expensive STEP comparison in every subsequent primary run merely because
it once revealed a bug. Ellipse Shell is a library-level feature proof and remains
primary until equivalent coverage is established.

Initial measured migration candidates: the full Wall Hook, CornerBracket and
Simple MFT production parity modules. Retain the native narrow reproductions and
audit composition evidence references before moving each full test. A filename
containing "consumer" does not by itself make a small feature proof redundant.
Move complete catalog variants and production STEP comparisons to extended scope.
Prefer catalog as authoritative owner of complete models and independent geometry
expectations; retain any needed Forge fixtures until the catalog trigger/evidence
handoff is proven. No geometry tolerance relaxation.

## Extended gate

After successful primary qualification and evidence publication on dev/main,
dispatch independent extended model qualification for the exact accepted source
SHA, step and runtime digest (not branch latest). Keep manual retry by immutable
pin. Do not block Pages or the next unrelated Forge change. Report primary and
extended statuses separately, with explicit pending/failed/stale states and links
to artifacts; never claim an extended result from another source SHA. Failure
creates actionable evidence and blocks release/promotion or catalog adoption of
that pin until resolved; it does not silently undo a primary success. Catalog
execution may replace duplicate Forge extended cases only with equivalent
independent evidence. Preserve previous accepted snapshot history and evidence.

## Implementation boundary

Current composition.yml and collector explicitly require the dual-kernel plate
proof, and runtime setup starts Mitcad for that test. Removing a pytest module
alone would fail composition qualification or falsely weaken it. For the next
unaccepted snapshot and shared tooling, declare active backend SolidCraft,
replace the cross-kernel composition proof with a SolidCraft-only proof of the
same relevant library contract, retire Mitcad runtime setup and native checks
from active CI. Keep historical snapshots unchanged. No requirement to maintain
or requalify Mitcad adapter; historical source remains available. Audit other
active Mitcad claims and document retired scope. Explicit extended inventory must
partition all current native tests, reject unknown/unmapped cases, and require
all primary proofs; record deferred tests as not run in primary evidence rather
than passed. Preserve fail-closed behavior on missing results. Introduce and
test independent extended dispatch and source-pinned evidence before changing
publication or final gates. Use existing workflow/runner, no second architecture.

## Measured basis

S74 original permanent qualification 47153242557: 370 native tests, 283.25s.
Mitcad two tests 24.651s; full Wall Hook, CornerBracket, Simple MFT 57.705s.
Combined 82.356s of serial testcase time (29% of native wall time). These are
candidate exclusions, not measured new gate performance. Separate A/B benchmark
47156259804 measured 4 available vCPU, identical 370 passing native tests and
26 composition cases: serial 285.051s, two isolated workers 161.926s (43.2%
less elapsed time). Parallelization and scope reduction are complementary.
Do not add projected savings directly or claim production speedup before measured.
Track implementation, exact inventories and timing in #201. No feature step
renumbering; finish urgent S75 repair and coordinate CI tooling separately.
