# Change 0107 — maintenance and ownership review (Step0084)

Approved by maintainer 2026-12-04; #366. Baseline S83: 18dd59b2926ea4f991f5db3cc06c491788217101,
snapshot/step0083 (4b3082df61044fca78b0135e86066cfeaff8fa42).
No modeling API change; no promotion of stable CAD source.

| Package | Scope | Acceptance |
| --- | --- | --- |
| A / P0 | Reconcile S83 acceptance; verify historical and current published evidence | Exact snapshot and build provenance; no stale S83 status |
| B / P0 | Default-branch maintenance entry point and renderer compatibility | Registered dispatch, pinned historical verification and qualified source paths; main CAD unchanged |
| C / P0 | Preserve historical contract corpus and fix obsolete build request | Explicit historical operation, no daily historical rebuild, no silent reduction |
| D / P1 | Read actual consumer evidence and reconcile tracking | Distinguish resolved use case from remaining generic limitations; no external repo writes |
| E / P2 | Audit docs and test ownership, migrate bounded source tests | Same assertions and coverage; review inventory records ownership; improve authoring/maintenance instructions |
| F | Qualify and accept S84 | Exact unchanged modeling source, required gates, accepted archive and evidence |

The maintenance entrypoint is allowed a reviewed infrastructure-only main PR
without promoting dev modeling code. Historical requalification remains
separate evidence, not a rewrite of accepted history. Keep current source
and historical tooling dependencies pinned. A live maintenance smoke test
must verify the actual remote archive; qualify a representative historical
step before claiming that route works. Preserve all native holds and scope.
Broader modeling requirements, assistant API knowledge and unresolved consumer
feature contracts remain separately scoped.
