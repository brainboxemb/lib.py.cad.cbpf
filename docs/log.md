# Forge DEV log

Historical design context only; live state belongs in GitHub and docs/plan.md.

## 2026-11-30 — Experiment rationale

The existing Forge architecture is difficult for the user to follow. This experiment builds independent snapshots from small concrete use cases rather than restructuring production code again. It distinguishes the top-level execution engine from a possible orchestrator and treats IR dumps as evidence, not a mandatory file transport. The user wants generated API and concept documentation, traceability to backend execution and future MCP/skills support. See issue #1 for review of the proposed baseline.
