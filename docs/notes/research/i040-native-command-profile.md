# I040 — Actual native command cost diagnostic

Research only, issue #818, follow #374 and #801. Do not merge this
temporary diagnostic or its build request. Source baseline S136 DEV
154e257e, permanent artifact 16305527678; same SolidCraft runtime.

The last full Ready samples vary widely by runner. The existing
four-worker scheduling replay against four held-out S133 samples
indicates only 3.1–4.5 s of potential imbalance reduction in summed
case cost, not a measured wall-time result. We should not invent a
new scheduler. The expensive native witnesses intentionally check
independent model states, so they cannot simply lose edits/assertions.

## Diagnostic

Select all existing cases in the five modules for composed hole
seats, composed cut patterns, shell face refs, mounting rail, and
HUB75 seam loft. Keep actual test source, assertions and public
Forge lifecycle unchanged. A research-only autouse fixture scoped
to these module names wraps the actual SolidCraftSession methods
using the existing pytest monkeypatch. Record operation, monotonic
nanoseconds, session ordinal, request ID and return/exception for
every call, open and close; record test-body elapsed and node ID.
Store raw records under the existing step evidence. No additional
native query or altered result, no timings asserted.

Compare actual node IDs, request/response traces and runtime identity
with the same-source full S136 evidence. Check per-case measured
coverage and the residual outside the wrapped methods. These durations
include transport and native work and do not identify native CPU cost.
Use measured proportions to prioritize further work; do not reduce
independent witnesses to obtain a speed result.

No product/API, acceptance, workflow, archive or snapshot changes.
