# Forge DEV log

Historical design context only; live state belongs in GitHub and docs/plan.md.

## 2026-11-30 — Experiment rationale

The existing Forge architecture is difficult for the user to follow. This experiment builds independent snapshots from small concrete use cases rather than restructuring production code again. It distinguishes the top-level execution engine from a possible orchestrator and treats IR dumps as evidence, not a mandatory file transport. The user wants generated API and concept documentation, traceability to backend execution and future MCP/skills support. See issue #1 and PR #2 for the accepted baseline.

## 2026-11-30 — S1 and S2 library qualification

S1 naming correction: PR #14. S2 approved explicit configuration, typed
Box -> BoxIR -> BoxCommand, persistent SolidCraft session and independent
measure/save/screenshot operations. PR #15 merged to dev at
92c62171e75f8856e454de7bf4afee3cc5ec28a2. The final candidate qualification
(run 46393494788) passed all required gates; build/dev records the same
green merged revision. Measured one closed solid, volume 24000 mm³ and
bounds [-30,-20,0] to [30,20,10]. Native design, preview, session.json,
session.md and verification.json are published. The S2 library has not
been promoted to main. The maintainer chose selectable StubBackend as S3;
shared PR evidence is tracked separately in #16.


## 2026-11-30 — S2 shared PR evidence closeout

Issue #16 closed; infrastructure PR #18 merged to main and #20 to dev.
Run 46396854179 verified claimed publication and corrected observed API
evidence. The shared slot was released after merge. Simultaneous claims
and failed-candidate publication have contract tests but no independent
live exercise.

## 2026-11-30 — S3 candidate and focused development proof

PR #21 initial full qualification 46401628377 passed S1–S3, with separate
simulated stub and real SolidCraft evidence in build/pr. Issue #22 corrected
the missing draft-PR focus wiring. Run 46402685940 passed at 328110f:
only step0003, 23 static/tool tests, 73 unit, 5 integration and 1 docs test;
no CAD runtime or earlier snapshots. Review verified byte-identical
S2/S3 frontend, IR, Forge and SolidCraft adapter source. Only CLI and shared
backend contract documentation differ among copied source files; the stub
is the new adapter. Remove the branch-local override before integration,
and require full qualification of the final candidate.

Final full qualification 46403323917 passed at tested merge 4e9df61,
including the real SolidCraft regression and separate simulated evidence.
PR #21 squash-merged to dev at 2e2df1a; permanent dev run 46403907429 was
started. The shared PR slot was released. Manual workflow-dispatch input
verification remains open in #22. No stable source promotion.
