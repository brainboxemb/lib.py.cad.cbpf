# Change 0352 — Exact sparse checkout for Extended evidence

Issue: #763. Scope: `.github/workflows/extended-models.yml`.

## Problem

Extended qualification reads the primary manifest and runtime, with optional current qualification adoption and verification. It checks out the entire immutable evidence commit before reading those files. In run 48281136987 this materialized 334,746 files in 74 seconds; the complete job took 179 seconds. Run 48278500546 materialized 330,210 files in approximately 71 seconds.

## Decision

Keep both source and evidence pinned to their exact immutable commits. Use non-cone sparse checkout for the evidence worktree only, with the six exact possible file paths: snapshot manifest/runtime, and current manifest/runtime/adoption/tests/verification. The existing checkout action supplies a blobless fetch when sparse checkout is configured. Keep the existing identity, adoption, gate and runtime checks unchanged. Missing mandatory evidence continues to fail; no historical evidence is modified. No cache, new workflow, new dependency or changed acceptance policy.

## Verification

The hosted diagnostic PR #765 (run 48294050806, build job 148268767276) fetched the actual evidence commits used by the earlier runs. The accepted snapshot required two files (1.823 s), and the adopted current qualification required six files (1.928 s). The probe checked the exact commit, blob contents, qualification identity, gates and runtime fields. These are diagnostic fetch/checkout times, not measurements of the production Extended workflow. The temporary PR was closed unmerged. Verify normal workflow execution and measure actual checkout time after integration on a qualified source revision. Do not treat the diagnostic as replacement for Extended qualification.
