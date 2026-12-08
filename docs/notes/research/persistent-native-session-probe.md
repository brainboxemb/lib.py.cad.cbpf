# Persistent native session probe (#622)

Status: exploratory, maintainer-approved continuation 2026-12-08. Base
`ee8d9ee91982eb3acf4ad39b28ce32d75864ad40`. No new milestone, no accepted
snapshot changes. This draft is disposable, not a qualification candidate.

## Design and prior evidence

SCPF OLD #484 established that verification isolation need not mean process
isolation. CAD #337/#338, #339/#342 and #387/#390 qualified persistent build
and independent verification processes. The current CBPF catalog at
`5ca7af1dd6764a4ee730c67bda406f08b62317a2` retains the implementation in
`modules/build/src/cad_model_build/snapshot_batch.py`. Reuse its document
reset contract, not another transport or scheduler.

CBPF already shares Docker per worker, but Change 0111 requires fresh
processes in the existing fixtures. First measure the feasibility and cost
of the catalog reset with the current adapter and native runtime. Keep
the existing fixture contract unchanged for this diagnostic. Fresh process
persistence, failure and lifecycle tests remain independent.

## Ordered work and checkpoints

1. On a disposable draft, run a small A/B/B/A experiment in one existing
   native test module using its normal runtime fixture. A starts a process
   for each model; B opens one process for the identical sequence and resets
   between models. Repeated body/parameter names and varying sizes deliberately
   expose leaked native state. Compare independent volume, bounds, parameter
   value, identity and result validity. Record actual observed tool traces
   and measured whole-phase time, including lifecycle and reset.
2. Reset uses the catalog's actual native commands: new document identity,
   empty measured bodies, parameters, sketch/timeline/selection, active file
   and component state. Test stale execution handles after document replacement.
   Retain separate per-phase trace files. Count actual launches using existing
   runtime evidence, not the number of Python context managers.
3. Use a branch-local focused backend request through the existing CI path.
   No new workflow or permanent profiler. Do not extrapolate a toy result to
   the full 525-case qualification. The reset itself adds requests; compare
   its measured cost to startup/shutdown. No relaxation of existing assertions.
4. Only after evidence, design opt-in reuse for explicitly eligible existing
   tests with per-case trace ownership, bounded memory, current workspace
   authorization and process recovery. A process rooted at a worker evidence
   directory would have broader access than a case-scoped process; that is
   not accepted by this single-workspace experiment. Keep two independent
   process roles for saved-state cases if appropriate and true cold starts
   where explicitly required. No merge of this disposable probe.

Save-only optimization is independent and must retain required persistence
and output assertions; optional Pages downloads are no longer hard requirements.

## Measured result (2026-12-08)

Draft #663, corrected head `5c9f818725ecd215837bf482652af89180a62b7e`,
[run 48025695052](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48025695052),
artifact 16152495448. Static and focused native passed (80 cases, including
the diagnostic). Two earlier cheap failures were Ruff formatting and missing
Given/When/Then; fixed before native. No failed native attempt.

| Phase | Eight models | Whole phase s | Actual MCP starts |
| --- | --- | ---: | ---: |
| A1 | Fresh | 0.457485 | 8 |
| B1 | Persistent | 0.143310 | 1 |
| B2 | Persistent | 0.143956 | 1 |
| A2 | Fresh | 0.453375 | 8 |

Mean 0.455430 vs 0.143633 s (-68.46%, 3.17x); 14 validated document resets
mean 4.323 ms including stale execution rejection. Actual retained
runtime-batch.json contains 18 completed process launches in the diagnostic
workspace (16 fresh, two persistent), all exit zero. All 18 traces have
exact request/response ID pairing. Each persistent phase has 8 native
solid.box and parameter declarations, seven file.new and seven full
reset inspections. All 32 models independently checked volume, bounds,
identity and parameter values. These times include trace serialization,
one host and one trusted workspace, no cross-case permission change,
no saved-state test and no representative complex component/drawing
workload. Do not extrapolate 3.17x to the full 525-case qualification.

The next candidate can explicitly opt in a small set of existing adapter
tests with independent build and reopen roles. The existing per-case
workspace registration must remain; the shared process initialization and
each case's real trace must not be copied/fabricated or renumbered.
Legacy test_solidcraft.py has an absolute JSON-RPC response ID=2 assertion;
do not migrate it blindly. Scope native grants to the trusted worker
evidence tree, never source, other workers or arbitrary host directories.
Keep the isolated runtime mode and failure/persistence tests cold.
