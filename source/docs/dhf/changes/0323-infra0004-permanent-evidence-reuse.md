# Change 0323 — I004: permanent qualification evidence reuse (#685)

Status: approved objective; implementation in progress. Base DEV ae2c76e7
(S127). Refs #623, #374, I002 #677 and I003 #682.

## Objective and boundary

An ordinary issue-to-DEV squash integration should not repeat a complete
successful Ready qualification if the accepted tree, exact inputs and
execution environment are demonstrably equivalent. The first delivery
targets ordinary same-repository squash integrations only; keep milestone
acceptance, permanent-lane promotion/synchronization, direct pushes,
resolved merges, and unproven reuse chains on fresh qualification.
No new workflow, new step, changed public CAD contract, weakened check
or implied MAIN promotion. Existing Draft-to-Ready reuse stays unchanged.

## Actual witnesses and design impact

- I002 Ready 48074971770 / permanent 48075817091: original execution
  158.8 s, repeated permanent 154.4 s. Actual installed host/dev/clean
  fingerprints, runner kernel/image and runtime match except workflow
  SHA, which identifies the respective synthetic and accepted commits.
- I003 Ready 48082776621 (artifact 16176508868) / permanent 48085543732
  (16177614181): synthetic 25383cfd and squash 5bc1352c share tree
  8751f8a9, parents [8cae3253,54be3872] and [8cae3253]. Both artifact
  service digests matched; complete primary active scope and strategy
  match; all installed environment fingerprints and runtime match,
  with only GITHUB_WORKFLOW_SHA differing exactly as proven by tree
  identity. Repeated permanent runner execution 207.7 s (native 134.3 s).
  This is a retrospective equivalence witness, not authorization or a
  measured adoption time.
- S125 #623 negative control: runner kernel differed despite equal tree.
  Preserve strict fallback; do not broaden runner compatibility policy.

Each actual I002/I003 ZIP contains 14 top-level source_sha-bound JSON
records (including summary, manifest, composition, verification, worker
and collection reports). Merely editing the manifest, changing source
labels in traces, or relaxing the current reader's SHA checks is invalid.

## Ordered implementation

1. Read-only equivalence boundary: bind exact synthetic merge commit,
   accepted squash commit, tested base/head and tree. Compare actual
   environment objects with only the specifically proven workflow SHA
   transition allowed; all other fingerprint fields and runtime remain
   exact. Exercise positive and negative witnesses. No live gate changes.
2. Trusted merge provenance: extend existing MAIN-owned policy to bind
   exact successful Ready run/job/attempt and service artifact to
   the tested head/base/tree before merge, and confirm actual accepted
   commit/parents. A permanent candidate must be unambiguous and
   traceable to that owner policy; missing record falls back. Preserve
   first-attempt and artifact integrity checks. No untrusted checkout
   with write credentials. Review the trusted policy delivery separately.
3. Reuse validation and publication: reuse existing extract_evidence,
   validate_primary_receipt, current check plan, clean source checks,
   real environment setup and native runtime preparation. Keep original
   evidence bytes and execution source; separately bind applicability
   to accepted revision with explicit provenance. Inventory all source
   consumers (publish, agent, current Pages, Extended, archive); use one
   shared interpretation rather than ad hoc bypasses. Ordinary current
   publication only initially. No historical mutation. If equivalence
   or any consumer contract cannot be proven, run full qualification.
4. Integration: test the entire positive and fallback path before
   enabling adoption. Exercise real ordinary DEV integration; demonstrate
   zero repeated primary test executions, genuine durable provenance and
   correct current evidence consumers. Retain all independent obligations.
   MAIN is the trusted policy owner; a DEV-only helper is not deployment.
   Record actual validation/runtime costs, not hypothetical savings.

## Acceptance checkpoints

| ID | Criterion | Evidence |
| --- | --- | --- |
| Q01 | Exact tree and ordered parent binding; different source/target identities explicit | Git object proof, negative tests |
| Q02 | Only proven workflow SHA transition allowed; all remaining environment fields equal | Unit tests and real captured witnesses |
| Q03 | Original exact trusted Ready run, current job/attempt, artifact digest and full plan/inventory proven | Policy tests and service metadata |
| Q04 | Original bytes and execution source preserved; accepted applicability explicit | Artifact comparison and reader tests |
| Q05 | Clean current checkout, actual installed environment and runtime revalidated | Live setup and runtime evidence |
| Q06 | Missing/ambiguous/stale/tampered/partial/failed/non-equivalent candidate triggers full qualification | Negative and fallback tests |
| Q07 | Actual successful ordinary DEV adoption avoids duplicate primary execution | Live CI run, receipt and durable current evidence |
| Q08 | Pages/agent/Extended preserve correct source relationship; history unchanged | Current publication and immutable tree/tag comparison |
| Q09 | No relaxation of existing Draft/Ready or merge acceptance gates | Existing regressions and policy review |
| Q10 | Record actual elapsed time and avoided executions, unresolved compatibility limits | Iteration evidence |

Until all applicable checkpoints are satisfied, full permanent qualification
remains the only production acceptance path. Do not claim I004 complete
from a read-only proof or a green helper test.

## First implementation checkpoints

PR #686: 22 new environment cases (one positive, 21 negative); first
independent build run 48089816295 passed 248/2 skips but cheap lint/format
rejected formatting in the new code. Corrected exact formatter output;
run 48090149950 then passed source feedback (30.6 s, 1645 unit) and build
248 passed/2 skipped. The S127 post-acceptance report advanced DEV to
fc198697 without changing I004's paths.

Read-only reader inventory identifies exact source-bound checks in
publish_evidence, published_evidence, developer_context, Pages generator
and prepare_checkout, Extended workflow, and archive/history. Initial
adoption is ordinary current evidence only, so historical acceptance
readers remain unchanged. Do not copy metadata with rewritten source_sha.
The candidate trusted merge binding now requires the latest actual
successful primary run after the latest Ready transition (strict timestamp
ordering handles the I002 registration interval), same-repository issue
head, exact run/job/attempt and service artifact identity, no chained reuse,
and exact synthetic parent/tree identity. This is a preparatory helper;
no merge-policy call or permanent reuse has been enabled.

## Trusted policy capture and rollout boundary

The existing owner merge path now prepares a binding from the same
primary run used by its existing gate, reads the latest actual PR
readiness transition, and retains an optional receipt only after
verifying the accepted commit/tree/parents and target ref. Capture
failure is nonblocking and does not change the merge gate. The existing
trusted merge-policy workflow adds a pinned optional artifact-upload
step; upload failure cannot block the existing permanent qualification
dispatch. The receipt is attached to the trusted policy run rather than
trusting an arbitrary PR comment or rewriting original evidence.
No new workflow. The consumer must independently authenticate the
policy run/job/attempt/repository and service artifact bytes, bind the
actual accepted commit to its original execution, and repeat actual
environment/runtime checks before any adoption. No receipt is used by
permanent CI yet. MAIN still executes the existing reviewed policy;
DEV implementation alone does not activate this path.

The read-only adoption receipt validator now reuses the bounded ZIP
extractor and existing complete primary receipt checks, verifies the
trusted digest/size, exact source/target/tree, strategy, installed
environment and runtime, and rejects mixed source-bound metadata.
It preserves the original member bytes. This is not a publication
authorization or a replacement for the existing gate.

## Current implementation and integration checkpoints

PR #686 now connects the authenticated binding to the existing permanent
qualification runner and publisher. The ordinary DEV dispatcher can pass
the optional service artifact ID; the runner uses the existing setup plan
and complete primary receipt checks, rejects moved or milestone-changing
sources, retains original bytes and emits the separate adoption.json.
Durable current publication rechecks accepted tree/parent/run identity,
original documents and file inventory, current environment/setup proof
and native runtime; archive acceptance remains excluded. Pages, agent,
developer context and Extended read the shared identity without rewriting
the original verification source or requiring the temporary test-merge
commit for source links. Current pages explicitly distinguish accepted
and original execution revisions. All original workflows still exist;
only optional inputs/steps are added.

Offline runner fixtures prove setup-only adoption and fresh fallback
for changed kernel/runtime, milestone, tampered binding and rerun.
A real local bare Git repository publication test proves original
manifest/verification bytes, current-only publication and unchanged
historical tree, plus refusal of wrong acceptance intent or run.
The actual modeling data reader test proves accepted source links,
original observation SHA, stale labeling and malformed receipt refusal.
Independent module CI 48096655129 passed all eight owners
(build 267 passed/2 skipped, verification 75, Pages 230 passed/11 skipped),
light source feedback 23.3 s (1645 unit). Earlier Ruff-only failures
were fixed before requesting full Ready qualification.

The live deployment boundary remains: MAIN still owns the original
merge and current Pages workflows. A green candidate cannot demonstrate
actual post-merge adoption until the reviewed policy and reader rollout.
The first live witness must prove no repeated test executions and real
durable provenance; do not manufacture a trusted binding from retrospective
metadata. Fresh permanent qualification remains the live route until then.
