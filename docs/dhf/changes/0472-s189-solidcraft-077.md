# Change Request 0472 — SolidCraft 0.77.0 compatibility

**Milestone:** S0189.
**Issue:** [#1187](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1187).
**Status:** Implementation candidate.
**Decision:** Maintainer requested 1 January 2027, before updating the catalog.
**Baseline:** DEV `e0e844959be2e56ce48051c6abbd6fec15f11880`, accepted S0188 snapshot
`0c9e5b2d43de9e3f48be681be4ac00c749b208e6`, release v0.2.3.

## Objective

Use SolidCraft 0.77.0 without changing the existing CBPF modeling API or
intended model geometry. First run the complete existing tests unchanged.
No compatibility with older SolidCraft saved-file formats is promised.

## Runtime identity

| | Previous | Target |
| --- | --- | --- |
| SolidCraft CLI | 0.74.0 | 0.77.0 |
| Docker release | v0.3.16 | v0.3.20 |
| SolidCraft manifest SHA-256 | b3c43db3082fe9731f0892b3a304fbd293c82eec9a161a5a18daf53d357c88f3 | b6bd02a4cff087c9c0232efa3c120830ac580cbd53d1ccc973cab62c50947bd3 |

The [released Docker build](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/52574435199)
passed all three role-image tests. The SolidCraft job pushed and pulled the
target tag at the stated digest. Docker source tag v0.3.20 resolves to
`ffa9ecfa81617b4f842332d71f39e1e1fedb4d64`.
SCPF v0.30.8 already uses SolidCraft 0.77.0 via Docker v0.3.19.
The newer Docker release changes Mitcad packaging, not its engine version.
Use the latest released SolidCraft image, not edge.

## Design and impact

Only ci.yml changes the runtime identity and active milestone initially.
The frontend, neutral IR, SolidCraft planner and command execution paths
remain unchanged. Existing runtime health checks verify the version and
digest. The existing managed font directory and host path policy remain.
No geometry-specific exceptions or alternative execution paths are proposed.

SCPF uses a bounded exception for a saved Slot Family volume deviation.
That exception does not transfer to CBPF. The two codebases and their
independent model expectations remain separate.

## Implementation and verification

1. Set the runtime tag, version and digest in ci.yml and select S0189 and
   all five layers in build.yml on the isolated branch.
2. Run the existing tests without changing assertions, tolerances or product
   source. Compare test identities to S0188 (2,795 unit, 518 integration,
   990 backend cases and 13 architecture checks).
3. Investigate actual compatibility failures at the responsible code or
   test owner. Document any necessary changes to this proposal before
   implementation. Preserve positive and negative checks and existing limits.
4. Update the changelog and design summary with observed results. Require
   full exact Ready and permanent DEV checks, Extended cases and the
   matching immutable snapshot. Record the final review.
5. MAIN promotion and package release follow their separate existing gates.
   The catalog adopts the accepted snapshot after this step.

## Acceptance

- Exact SolidCraft 0.77.0 and immutable image digest verified.
- Existing functional test identities and independent acceptance criteria
  retained; all required primary and extended checks pass.
- No unintended API or geometry change; any observed compatibility
  difference explained and verified.
- Accepted DEV source and immutable S0189 snapshot match.

## Out of scope and risks

No optional features, MitCAD scope expansion, SCPF changes, catalog model
changes or release promotion in this step. Engine updates may change
diagnostics, model history, parameter replay or geometry. Investigate
differences rather than copying SCPF exceptions or changing expected values
to observed results. Retain the accepted S0188 snapshot and revert the
candidate through normal integration policy if acceptance cannot be met.

## Compatibility investigation: oriented Split outputs

The existing oriented Split contract must not change. The 0.77 command
reference now documents that the original body name defaults to the largest
piece rather than a fixed oriented side. The current adapter binds the
original identity to the positive side in results.py; this assumption must
be tested, not replaced with another guess. First measure whether explicit
keep_name_at or trim_piece.sides preserves the intended side when the
plane moves across the stock center and rotates by 180 degrees, including
save/reopen. Keep every existing assertion and tolerance. Do not duplicate
a partition to emulate its two authored outputs. Choose an implementation
only after the diagnostic establishes the behavior of the available commands.

## Split compatibility repair

SolidCraft PR 40156 changes the initial name assignment of a two-piece split to the largest piece. Focused runs 53120021052 and 53120359534 show that the default assignment follows the original oriented side after a 180-degree plane edit, even when the largest piece changes. A fixed keep_name_at point does not follow the orientation. One-sided trim choices pass, but cannot provide two independent outputs of one split.

Keep the original single split, exact owner checks, one removal for retention, and shared Move implementation. Determine the initial positive and negative identities from the face pick points of only the two verified pieces, relative to the original owner-local plane. Reject missing, crossed or ambiguous observations. The engine retains the orientation for subsequent edits; no geometry lookup during replay, no duplicate split and no change to the public API or geometric acceptance criteria. The old assumption about which display name belongs to the positive side is replaced by the observed SolidCraft 0.77 rule. Preserve the existing geometry, feature and recovery assertions.
