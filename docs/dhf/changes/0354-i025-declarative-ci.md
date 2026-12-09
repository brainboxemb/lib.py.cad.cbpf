# Change 0354 — Keep the qualification workflow declarative

Issue #769; parent #374. Maintainer instruction 2026-12-09.
Baseline DEV 39417edc. No modeling step.

The existing module ownership policy requires workflow YAML to bootstrap
the owning module, not implement it. ci.yml contains twelve multiline shell
programs for policy checks, publishing, dispatch, archive and module tests.

## Design

Keep the existing workflow name, jobs, event conditions, permissions,
outputs, checkout/setup and artifact upload steps. Move the implementation
to the existing owners:

- merge-policy: conditional live metadata verification.
- build: integrated publication and explicit milestone-acceptance intent.
- archive: immutable input resolution and invocation of the exact accepted
  checkout's archive implementation, including its legacy layout.
- ci: independent workflow requests and independent installed module tests.

No scripts in composite YAML as a substitute. Keep explanatory comments out
of workflow YAML; move entry-point descriptions and ordering rationale to
the CI module README. Preserve functional names and input descriptions. Retain warning-only downstream
dispatch failures, hard failures in qualification/archive/module tests,
and exact source/evidence and trust boundaries. Archive recovery needs the
current workflow entry point even when the pinned historical checkout does
not contain it; checkout only the current archive owner separately, and
run the original archive implementation from the exact accepted checkout.
The DEV Pages dispatch job similarly needs only its current CI owner.
Existing installed module tests remain installed; direct-source dependency
setup is the separate I022 change.

## Work and acceptance

1. Extract and document the existing operations in the respective owners.
2. Keep ci.yml limited to declarative wiring and single command invocations;
   verify that no explanatory comments remain.
3. Test output, dispatch failure, archive selection, command construction,
   and module test error propagation without CAD. Preserve all original
   tests and run the affected independent jobs and primary draft checks.
4. Verify the real permanent publication/archive and downstream dispatch
   after coordinated integration. No bypass of existing acceptance.
