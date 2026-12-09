# Step0132 — Direct test selection

Change 0342, issue #734. Approved continuation after S131. Replace
the active model group file with explicit test paths in the existing
branch-owned build.yml. Keep the existing qualification inventory,
runner, test assertions, SolidCraft runtime and publication rules.
Historical group requests and accepted snapshots remain unchanged.

## Production comparison

Production SCPF main at 92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9:
`modules/ci/src/cad_library_ci/config.py` validates `library_tests`
as all or a nonempty list of paths below cadlib/tests;
`modules/ci/src/cad_library_ci/runner.py` executes the selected
unittest files or directories.

| Subject | Preserved concept | CBPF implementation |
| --- | --- | --- |
| Test selection | Existing build.yml; actual paths or all | Paths relative to tests/; lists narrow eligible primary SolidCraft cases, not source layers. |
| Invalid request | Reject unsafe and unavailable paths | Also reject requests with no eligible collected cases and duplicate paths. |
| Full qualification | Complete independent acceptance | ci.yml governs Ready and permanent qualification. No implicit smoke cases on direct exploratory requests; all existing smoke tests remain in full qualification. |
| Execution | Existing test runner | Reuse pytest collection, scope and exact node evidence; no new runner. |

No change to the Python modeling API, geometry, runtime or test
expectations. No new compatibility break for modeling consumers.
The active model group configuration is retired; historical snapshots
retain the loader and original file.

## Review and acceptance

Draft source checks and direct three-case SolidCraft execution passed
before I014 reconciliation. The corrected performance comparison and
full qualification remain required. See Change 0342 for actual runs,
remaining risks and acceptance criteria.
