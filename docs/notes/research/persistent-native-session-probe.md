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
