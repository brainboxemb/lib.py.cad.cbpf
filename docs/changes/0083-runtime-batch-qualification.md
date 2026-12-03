# Change 0083 — S59 native runtime batching and qualification latency

Status: maintainer approved 2026-12-03, #201. Implement immediately after accepted S58 before composition or new modeling functionality. REQ-004/007/022/023. S58 full gate 47064511607: 1326 tests passed; runner 320.7 s, backend 207.41 s, static/tooling 48.74 s. Earlier S58 focused full-model gate 47063250532: 329.1 s, backend 231.44 s. No speedup claim before measurement.

## Production comparison

Read production Forge main 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, dev 912d0a448bad1fda68f10ac4048ad64f6a9884fd. Their identical modules/ci/src/cad_library_ci/batch.py and runtime.py group selected tasks into one container per runtime role. The generic SolidCraft builder and headless replay still launch fresh native CLI processes. reuse.py/history.py already validate tree-identical PR artifacts (currently configured for exp). Preserve the proven runtime-role batching and fresh native process isolation, without porting the old compiler or native replay engine. Inspect template.cad.library/tool.cad.ci equivalents before further CI redesign.

## Bounded first slice

S59 keeps S58 src, IR, public API, examples, runtime pins and model assertions unchanged. Shared test tooling owns a job-local batch: one container per requested native image identity, exact pinned runtime, network none, non-root host UID/GID, same absolute evidence-root mount, fresh CLI subprocess for each native session via explicit command helper (no PATH shim). Give each process a private temporary HOME/TMPDIR; document/parameter state remains fresh. Keep host pytest and its collection/JUnit evidence unchanged; this supports cross-kernel tests without moving the test driver into one engine. Historical snapshots continue existing standalone launches; S59 test harness adopts batch commands explicitly. Keep isolated mode for measured A/B and standalone test use. Runtime preparation must not pull Mitcad twice; retain exact version/digest evidence. Validate workspace containment; preserve save/reopen with new CLI process. Bounded container lifecycle with cleanup on failure; fail closed on missing container, mismatched pin or incomplete cleanup. Do not retry failed tests on a different execution path.

Measure actual runtime container starts and CLI sessions, backend wall time and complete runner duration. Compare identical test node IDs and native assertion results. Aim for <=180 s full qualification, <=90 s safe narrow focused feedback; not hard gates or promises. No reduction of native tests or acceptance criteria. Additional optimizations (parallel checks/workers, artifact reuse across exact qualified trees, persistent MCP document reset) require measured benefit and appropriate review; don't combine them with first slice. S60 composition draft #243 must be rebuilt from accepted S59, preserving S58 direct-source proof. Text2D S61 and Shell S62 before open paths S63.

## Acceptance

Unit-test command construction, runtime identity, path containment, cleanup/failure propagation, per-case process environment, isolated comparison mode, and actual native test evidence. Full exact-head qualification of S59; compare against S58 baseline and report observed overhead. No production or consumer edits; no historical snapshot rewrites.
