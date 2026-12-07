# Change 0271 — Owner-authorized history requests

Issue #590. Maintainer approval 2026-12-07: use the existing repository-owned
issue-comment trigger instead of requiring manual workflow dispatch.

## Contract and impact

On trusted main, extend the existing Build request dispatcher with exact
owner-only commands on non-PR issues:

- `/history bootstrap main` or `/history bootstrap dev`: index the existing
  published lane without rendering its historical steps.
- `/history append main stepNNNN` or `/history append dev stepNNNN`: request
  the existing single accepted-step workflow, subject to its existing gate.
- `/history current main` or `/history current dev`: request the existing
  lane-specific Pages publication to verify the current-only path after activation.

Reject unsupported lanes, malformed step IDs, trailing arguments and
multiline requests. Append and current requests fail closed until activation;
bootstrap remains available before activation. Dispatch only known workflows on main, via the existing
actions:write job; no checkout, new permission, arbitrary workflow, or
repository variable mutation. Existing build and maintenance commands remain
unchanged. No CAD/API/runtime/step changes.

## Execution and acceptance

1. Deploy the dispatcher on trusted main using an infrastructure-only PR;
   synchronize the exact implementation to dev at a compatible boundary.
2. Exercise the real shell routing with a fake gh executable, including
   owner/non-PR gate, both lanes, malformed commands, injection attempts,
   and compatibility with existing requests. Include the workflow in the
   owning Pages module watch. Require fresh exact qualification.
3. After old full-lane jobs settle, issue the bootstrap commands, verify
   both record indexes and every existing step/redirect tree identity.
4. In a separate reviewed activation change, replace the repository variable
   dependency with a version-controlled decision once both indexes exist and
   both lane implementations are compatible. Preserve current/history
   ownership, immutable snapshot rules and explicit recovery. Verify both
   current Pages publications retain historical trees, then validate actual
   incremental acceptance. No activation or history rewrite in this PR.
