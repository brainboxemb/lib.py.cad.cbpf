# Change 0329 — I007: remove obsolete active-root dependency inference (#707)

Status: active infrastructure cleanup, 2026-12-08. Refs #374, #201 (Change 0065), I001 and I006. Base DEV a65a2def. No product behavior, modeling milestone, release or workflow change.

## Problem

The active-root model-collections.yml has 47 named groups and 135 path dependency entries, including 37 obsolete src/forge/ source paths. The original Change 0065 algorithm compares adjacent stepNNNN directories and verifies a PR adding a new snapshot directory. With one active root there is no previous directory to compare. For active-root requests the actual decision is therefore always conservative full scope, or an explicit exploratory draft subset consisting of the requested groups, core and primary-smoke when present. S129 run 48130449688 demonstrates this: configurations + core + primary-smoke, 90 selected native tests, and a recorded requirement for subsequent full qualification.

## Bounded cleanup

Keep all 47 group definitions and module memberships exactly. Keep schema 1 and the dependencies key, but empty the obsolete active-root dependency mapping. Retain the old reader and adjacent-directory inference for historical multi-directory layouts. In the active-root planner, bypass the inapplicable directory comparison and explicitly distinguish a targeted draft request from conservative full selection. Preserve the existing requirement for a risk reason in build.yml, the collection coverage check and selected/omitted evidence, stage order, primary/extended/retired ownership, and full Ready/permanent qualification. Do not invent a replacement dependency graph or add another file. No change to public CAD API or test geometry; future advisory impact queries are separate from acceptance.

## Work plan and acceptance

1. Confirm actual current inputs and the existing draft witness; check concurrent S130/S131 ownership. Preserve exact group membership bytes and qualification.yml.
2. Remove only the obsolete active-root mapping. Add the explicit active-root decision to the current plan_models function; keep historical algorithm untouched. Require no historical directory lookup on the active root. Preserve the old conservative escalation when explicit targeted feedback is not enabled.
3. Add regression tests for no request, targeted request with core/smoke, non-targeted full scope, unknown group, and active-root selection independent of obsolete adjacent directories or path mapping. Retain existing historical selection and plugin tests. Enforce an empty active-root dependency mapping through the existing active-root inventory test, not a new gate.
4. Verify source checks and affected tooling. Repeat the S129 configurations-focused case with the same primary test inventory and compare exact selected/omitted identities, not merely counts. Restore the inherited request; complete current-head/base Ready qualification and ordinary DEV integration at a coordinated boundary. Verify permanent evidence and immutable snapshots.
5. Record actual timings, test coverage, limitations and the final post-merge retrospective. The independent Pages correction #691 remains separate.

Design impact: REQ-004/022/023/024 qualification and reproducibility. This is removal of inactive configuration and explicit expression of existing internal selection semantics, not authorization to narrow acceptance or to remove historical support. Historical source and evidence remain immutable. No speculative performance claim.
