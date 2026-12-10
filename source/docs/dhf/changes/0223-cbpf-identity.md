# Change 0223 — CBPF identity migration

Status: maintainer approved 2026-12-06 (superseding the earlier after-Drawing
schedule); repository rename completed by the maintainer; S107 implementation
in draft PR #527, qualification pending. Issue #526.
S106 accepted source: `4e1777810c4a606999a78c7e9c0fe58d9a4865d6`. Drawing (#522) starts after the
identity migration, not before. This is a namespace/infrastructure change,
not a new modeling feature.

## Design impact

Rename the existing repository to brainboxemb/lib.py.cad.cbpf, distribution
and active public import to cbpf, and source directory to src/cbpf.
The CLI becomes python -m cbpf. Retain one active package and the existing
backend-neutral API/IR, native behavior, protocol, and logical test/specification
identities. Production scpf, shared Rust runtime/remote repository names,
historical snapshot trees, and accepted evidence must remain unchanged.
No automatic edits to historical change records. Historical tooling must
continue to recognize the forge namespace in frozen snapshots. Keep the
documentation lane migration (#525) independent.

## Work plan and checkpoints

1. Record this change against S106, coordinate pending work and reserve S107 for the migration; Drawing follows as the proposed S108.
2. Migrate active imports, package metadata, API symbol bindings, examples,
   tests, active tooling and current instructions. Audit path-based discovery,
   dynamic import/AST matching, resource lookup and historical readers.
   Avoid indiscriminate text replacement of domain identifiers, backend
   commands, historical records or unrelated projects.
3. Qualify an installed cbpf distribution and CLI on a clean environment;
   compare logical test IDs, assertions, source/API contracts and native
   results to the S106 baseline. Retain all required gates. Coordinate
   catalog and frozen-runtime integration through their owning repositories.
4. The maintainer renamed the GitHub repository on 2026-12-06; verify links, workflow
   and Pages base URLs, consumers and repository metadata. Preserve old URLs
   where historical evidence is immutable; no replacement repository.
5. Merge through the repository-owned exact-head/base qualification policy,
   verify permanent evidence and snapshot. Drawing proceeds on the accepted
   CBPF baseline. First stable promotion/release remains a separate reviewed
   acceptance decision after Drawing unless the maintainer directs otherwise.

No source or build history rewrite. No stable promotion or release claim
based on this draft. Record unavailable checks as blockers.
