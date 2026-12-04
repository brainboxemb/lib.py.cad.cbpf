# Change 0106 — single active source and historical snapshot archive (Step0083)

Approved by maintainer 2026-12-04; issue #364. S82 accepted source:
`1d27a6109fb659420ae7bffe3d06c7004fe9c839`, PR #361, acceptance run 47320097175.
Permanent dev publication is tracked independently in run 47321038582.

## Contract

- Dev/main have one installable Forge source, tests, examples, API and runtime
  configuration at the repository root. No new step directories.
- Retain stable numerical step identities. Historical source snapshots are
  immutable commits on `archive/steps`; never merge that lane back to development.
  For migration, each archived root tree equals the original step subtree byte
  for byte, and the original full-layout commit remains an ancestor. Record
  the exact archive commit, tree and legacy source/layout in a versioned index.
  Use step tags as immutable aliases, never move an existing tag. A missing tag
  is not permission to substitute a different snapshot.
- Keep original accepted evidence/manifests on build branches and preserve their
  source/tree provenance. Do not invent historical acceptance or recompute
  evidence as part of normal CI. New steps archive only accepted dev revisions.
- Normal CI qualifies one active step; build.yml remains branch-local and
  ci.yml defines required layers. Explicit maintenance may qualify or publish
  a selected archived step (or all in a deliberately requested batch), with
  pinned source, tooling and runtime. It must not publish failed/ exploratory
  evidence as accepted.
- Preserve current Pages URLs and historical navigation; source resolution is
  independent of the current checkout layout. Stable promotion remains separate.
- No modeling behavior or public API changes. Preserve S82 source, examples,
  tests, native holds and contracts. Do not change consumer repositories without
  separate authorization. Audit installation and documented paths.

## Ordered implementation

| Package | Deliverable | Acceptance |
| --- | --- | --- |
| A | Pin legacy source; create archive lane and index | 83 snapshot trees verified; original baseline retained |
| B | Move S82 to root; configure install/build/selection | src/tests/api/examples tree identity; no step directories in active checkout |
| C | Adapt qualification, evidence, and extended checks | active-only normal gate; provenance remains exact |
| D | Historical source resolution and Pages | existing main/dev/history links and evidence compatibility |
| E | Archive and explicit maintenance workflow | immutable tags/index; reproducible selection; no automatic historical rebuild |
| F | Review governance, consumer paths and qualify | source equivalence, all required S83 gates, publication and reviewed merge |

Do not merge until A–F are complete. Do not rewrite history. Record unresolved
S82 limitations (#349 and performance holds) separately from this migration.
