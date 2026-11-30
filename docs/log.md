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
