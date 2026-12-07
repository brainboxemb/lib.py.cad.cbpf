# Change 0295 — Canonical complete draft selection

Refs #623, approved qualification-reuse investigation. Base S119
maintenance 28b40240; preparation independent of #622 consolidation.

The actual S118 draft and ready artifacts had the same tested merge SHA,
same seven JUnit inventories/outcomes, runtime and dependency observations,
but different exploratory/mode/scope metadata. Existing exploratory
evidence cannot be retrospectively promoted. First establish a single
canonical full-primary selection: an automatic PR draft with an explicit
branch-owned request for exactly the modern root active step and all five
configured layers, no model collections, uses the same qualification mode,
scope and canonical layer ordering as ready. Requested failure strategy
remains independent. A successful complete run must execute every gate.
Automatic default source feedback, any partial/targeted request, local
focused requests and historical layouts stay exploratory.

Do not change merge eligibility (draft remains unmergeable), publication
policy, ready event, test inventory or permanent qualification. This
preparatory slice is not yet reuse and does not avoid the ready rerun.
Add independent selection tests for exact full and negative cases; validate
full real evidence before integrating with the later receipt validator.
No new workflow or modeling step; no snapshot changes.

## Prior run and environment identity (preparation only)

Reuse the existing merge policy's primary_run and require_primary_job,
not a second definition of current PR head/base. A ready event may consider
only the immediately preceding matching primary run, after verifying the
current run is latest, both belong to the same repository and workflow,
and the previous run completed successfully. Reject duplicate run records,
wrong base, newer runs, failed/cancelled/skipped prior results and missing
metadata; verify the exact previous primary job attempt before artifact
validation. No fallback to an older successful run after a newer failure.
The helper is read-only and does not change the current merge gate.

The evidence audit of S120 accepted artifact 16081855699 confirms 22
passing check records, 7 JUnit reports plus coverage and 3 native shards,
4382 manifest-listed files, and pinned image digest and dev pip freeze.
It does NOT record a full host/clean environment fingerprint or wheel
hashes. The permanent manifest scope is all-steps even with one root;
ready scope is active-step. Reuse must explicitly verify that equivalence,
not silently relabel permanent evidence. Before enabling reuse, capture
and check actual resolved environment identity and archive service digest;
validate the full evidence and exact tested tree/parents; retain original
artifact unchanged and emit an auditable receipt. No new gate or skipped
qualification is authorized by this preparatory helper.

## Artifact integrity

The GitHub artifact service supplies digest, size, run ID, repository IDs,
head branch and head SHA. For the first reuse implementation require exactly
one nonexpired step-evidence artifact from a successful first run attempt;
reject reruns until attempt-specific artifact provenance is established.
The archive is fetched by validated numeric ID, never by event-provided URL.
Verify actual ZIP byte count and SHA256 against service metadata before
reading any report. Bound the compressed size to the existing PR evidence
limit (100 MiB). Validate tree and full evidence separately; an authentic
archive is not by itself a complete qualification. Use read-only helpers,
no changes to merge eligibility or workflow behavior in preparation.
Actual combined S120 artifact 16086152076: 41,917,214 bytes, service digest
sha256:1fbf199e72ba6ab2149da99c5d78769f2b7b47597039f8bf87f8f2e145cf9453,
verified by direct downloaded-byte SHA256. Unpacked 91,315,366 bytes.

## Full evidence validation and staged activation

Reuse migration_audit's existing clean full-primary manifest, selection,
JUnit and composition readers. Validate a single active-step summary and
its identical retained manifest, all current planned check names/layers
and successful outcomes, complete file inventory, no duplicate paths,
nonempty reports, exact native selected nodes and lifecycle evidence.
The failure strategy may differ; compare required check membership and
layer, not scheduling overlap. Permit existing tooling skips only; do not
promote an unknown product skip to reusable evidence. Reject focused,
missing, inconsistent or nonpassing evidence. Reuse is initially limited
to the same tested merge SHA, head/base and workflow, not merely the same
Git tree. This also keeps existing Pages evidence readers compatible.

The next actual activation must compare the host, development and clean
installed environments and current native image identity before skipping
execution; missing environment fingerprints force a normal full run. The
current retained artifacts cannot retroactively satisfy that requirement.
No merge or publication gate is relaxed by the evidence reader alone.

## S121 reconciliation and environment witness

Reconciled the isolated preparation onto #636 DEV b4c46544, with no
product/step/qualification inventory changes. Change number 0295 avoids
S122's 0292. Capture actual host/dev/clean interpreter and distribution
identity for successful full modern primary qualification on GitHub Actions.
Use Python's existing installed distribution inventory, hash installed
files (normalize generated interpreter shebangs and exclude RECORD,
path-specific direct_url metadata and bytecode), record exact runner image
and workflow identity. Source tree binds local package inputs. Capture is
advisory until reuse activation: if environment cannot be captured, report
unavailable and keep normal qualification. Do not incur capture overhead
in source-only, targeted, historical or extended development.
The next ready-path validator must compare all three actual environments
and current runtime pin before accepting the unchanged prior evidence;
any mismatch runs ordinary qualification. No gate change in this slice.

## Ready transition activation

On the existing qualify-read-only job only, a ready_for_review event may
retrieve the immediately preceding exact successful first-attempt PR run.
Use merge-policy's existing metadata lookup, verify live PR and synthetic
merge parents, select and digest-check one artifact. Retain the original
ZIP and provenance in a runner-local temporary directory; a reused run
cannot itself become a reuse source. No additional workflow or write token.
Move the existing bounded data-only ZIP reader from Pages to its existing
common dependency, retaining Pages behavior and tests.

The existing qualification runner attempts reuse before the normal check
loop, only for complete modern active-step selection. Validate the original
summary, all required checks, artifact inventory, JUnit and composition;
require original environment capture and matching runner identity before
preparing dev/clean environments using the existing setup checks. Compare
actual installed environment fingerprints and the existing runtime health
result. Any absent, stale or non-equivalent observation falls back to the
unchanged ordinary qualification. Do not copy any passing report before
all validations succeed. Reused report files remain byte-identical; a
separate current-run qualification-reuse receipt records the original
run/attempt/artifact/digest, checked source, current environment, actual
validation time and zero repeated test executions. Do not change current
merge job name, trusted merge policy, permanent publish/archive or Extended.

Use a disposable full draft request for the live same-head ready witness;
restore the inherited request before accepting the implementation. Prove
fallback with source-only/targeted or missing environment evidence. Measure
actual setup/validation overhead; a failed late environment comparison may
repeat setup before ordinary qualification in this first conservative slice.
Do not claim reuse is operational until a real current ready job demonstrates
it. Subsequent permanent squash-tree reuse is explicitly separate.

## Live exact-head reuse witness — 2026-12-07

Full canonical fail-fast draft 47888599376, tested merge 9d7558d9,
artifact 16089044258, runner 216.2 s, native 105.9 s, all 516 native
cases passed, full environment captured. Same unchanged-head ready run
47889561322 passed in the existing qualify-read-only job; actual prior
artifact service validation, identical runner/host/dev/clean and current
runtime identity, reuse validation 37.54 s. Receipt 16092410070 records
original artifact ID and service digest, current run and zero repeated
qualification test executions. Direct ZIP readback confirms all 4385
member names and uncompressed bytes identical to original in new artifact
16090918854; receipt environment exactly equals original environment.
Governance preflight and environment preparation still execute. This is
observed runner validation time, not total GitHub event-to-result latency.
Compared with the observed original draft execution, 82.6% lower runner
work on this ready validation and zero repeated native cases. All product
JUnit identities/outcomes and normalized verification/composition retained;
39 additional tooling cases, none removed. Restore inherited build.yml
exactly before final ready acceptance. Permanent post-merge reuse is still
separate and not enabled; current archive and publication remain intact.
