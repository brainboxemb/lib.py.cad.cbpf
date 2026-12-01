# Change 0034 — S14 diagnostics and logging

Status: proposed detailed design, issue #76. Maintainer approved the
direction on 2026-12-01: leave geometric validation to the CAD kernel;
prioritize useful diagnostics, readable logging and error handling before
Components. Review this contract before implementation.

## User-facing contract

Use Python's standard logging module (named forge.* loggers); no root
logger configuration, global logging side effects or new logging framework.
A library caller can configure its own handlers. DEBUG is for technical
details, INFO for lifecycle/operations, WARNING for recoverable deviations,
ERROR for failed operations. The default CLI should show concise INFO and
above; no unrequested files when using the library.

Proposed opt-in library API:

~~~python
from pathlib import Path
from forge.forge import Forge

forge = Forge()
forge.configure_logging(Path("build/logs"), level="INFO")
# Configure backend as usual, then load and execute.
~~~

The explicit directory is one run's destination. Create it when configured;
open/close owned handlers deterministically, including load failures before
backend open, execution failures and repeated sessions. Do not truncate
another run's evidence or duplicate records when reconfiguring. Define and
test collision handling: an existing nonempty run directory is rejected
rather than silently overwritten. No output directory means no automatic
files. The CLI exposes the same opt-in directory and level. Use a single
Forge-owned handler for its execution context; independent Forge instances
must not leak records to one another.

## Files and ownership

- forge.log: chronological plain UTF-8 text with timestamp, severity,
  phase/operation and execution ID when available; concise start/end,
  commands and outcomes; do not dump binary screenshot payloads.
- diagnostics.json: structured diagnostics with stable code, severity,
  phase, message, original backend context and source location if known.
  Persist on failure as well as success (empty list if no diagnostics).
- solidcraft/session.json: exact native request/response exchanges for
  reproducibility, including rejection. Keep raw protocol separate from
  human-readable log; retain simulated/native distinction.
- solidcraft/stderr.log: captured runtime stderr, including failure paths.

The top-level Forge owns opt-in run logging configuration and lifecycle.
Backend/session own wire data, command and runtime context. Shared
diagnostics own the error contract and human-readable rendering. Keep
frontend/IR backend-independent; no logging-specific IR fields, no
manager hierarchy and no implicit measurement/save/screenshot/IR export.
Reuse existing session trace and ForgeError, do not build a parallel
diagnostic transport. The exact internal module layout is reviewed with
the implementation; avoid catch-and-log duplication at multiple levels.

## Failure semantics

Keep validation of API arguments and IR invariants in Forge. No new
geometry prediction, bounding-box intersection checker or Boolean
emulation. The native kernel is authoritative for geometric validity.
A rejected operation aborts execution; do not continue on a potentially
inconsistent native document, convert errors to warnings or fabricate
successful results. S13's native empty intersection is a concrete case:
preserve backend text and command, expose BACKEND_COMMAND_FAILED unless a
stable machine-readable native error supports a more specific code. Do
not infer a stable code by fragile English-message matching. The known
test limitation (#44) is not runtime suppression. Errors are raised to
Python clients and yield nonzero CLI exit status. Preserve exception
chaining; cleanup/logging failures must not hide a primary error.
Warnings only when the operation remains valid. Do not invent warning
cases in production merely to exercise logging.

Preserve available operation/operand context, execution ID, backend name,
request ID and native response details. Source path/line is included when
actually known (existing loader locations); do not guess the source line
of a lowered command. Full source-to-IR provenance is a separate review.
Log output must survive failures in model loading, initialization,
translation, native commands and teardown. A filesystem write failure is
explicit; a partial log is not proof of successful execution.

## Acceptance

1. Backend-free loading and API/IR regression; no filesystem writes or
   root logger mutation without opt-in.
2. Successful native and scripted runs: readable log and structured
   diagnostics; exact wire trace, execution IDs and stderr retained.
3. Invalid source/dimension and unsupported native operation: actionable
   diagnostics, original context, nonzero CLI status, log retained.
4. Native empty intersection: assert actual kernel rejection and user
   error; do not mark model success. Keep #44 open.
5. Malformed protocol/transport and cleanup failure: original failure
   survives, evidence is retained where possible.
6. Level filtering, reconfiguration, independent instances, output
   collision, repeated runs and no duplicate handlers/records.
7. Document Python and CLI examples; native and scripted evidence
   separate. Active-step qualification only; earlier snapshots frozen.

## Design impact

REQ-006/008/026: extend diagnostics and execution traceability to normal
library use, including failure. REQ-024: explicit owners, standard
logging, no speculative layers. REQ-001/002/003 remain unchanged.
REQ-015: backend-neutral user diagnostics without implementing a second
backend. REQ-016 remains deferred to S15+.

No modeling API or geometry changes, no production or external owner
changes. Component context and decorator are separate next reviews;
first inspect native component/occurrence ownership, placement and locking.
