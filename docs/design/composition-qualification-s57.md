# S57 composition qualification — proposed evidence contract

Status: technical design for review, not an accepted CI gate. #210; REQ-004/008/012/013/014/015/018/021/023/024. Builds on S51 audit, accepted S52 Plate regression, S53 OO ownership and S54 shared execution. Does not replace independent S55/S56 native qualification.

## Why extend existing tooling

Current api-bindings.yml verifies public symbols and operation-level evidence; api-concepts.yml links observed execution artifacts. model-collections.yml maps changed files to native suites and supports risk-based development runs. These are useful existing owners; do not introduce a parallel test runner, a second public API inventory, or a redundant CI pipeline. Isolated operation evidence does not establish ordered composition or saved-design associativity.

## Proposed composition manifest

One machine-readable step-local composition manifest references canonical API operation IDs and existing tests/examples. Every entry specifies ordered operation IDs, operand/result cardinality, selector mode, owner scope, symbolic/literal dimensions, and per-backend evidence. Evidence is derived from actual test outputs for the exact revision and runtime, never from a green flag written by hand. Separate authoring intent, scripted lowering, initial native geometry and native edit/reopen checks. Expected backend rejection states require stage/code and a test. Missing evidence is unverified, not supported. Explicit public restriction and current backend limitation are separate dispositions.

Example concept (illustrative schema, not final format):

    id: plate-fillet-hole-pattern
    operations: [primitives3d.box, features.fillet, primitives3d.hole-on,
                 primitives3d.hole, booleans.add, patterns.rectangular]
    selector: local-cardinal
    scope: same-owner
    result: one-closed-solid
    dimensions: symbolic
    evidence:
      solidcraft:
        native_test: tests/backend/test_consumer_plate_native.py
        checks: [bounds, volume, bore-centers, exact-feature-history,
                 saved-reopen, thickness-edit, independent-spacing-edits]
      mitcad:
        status: unverified

Exact IDs must be validated against each step's API contracts, including variant-specific IDs. Do not copy illustrative IDs as authoritative.

## Minimum first coverage

- S52 independent Plate: fillet -> local TOP -> native through-all hole -> rectangular named feature repeat, exact seven parameters and edits.
- Production sample plate drawing geometric subset: extrude -> fillet -> attached cut -> feature repeat -> joined cylinder -> through-all hole. Independent analytic geometry and inside/outside boss checks, not a visual baseline inherited from production #1029.
- Actual face query after Boolean, rotation and edge modifier; explicit missing/ambiguous support. Keep actual Face and authored local datum distinct.
- Native body/feature result cardinality: split/empty Boolean, copy retains source, named feature patterns, repeated bodies, and owner-local scope. Distinguish unsupported downstream single-body operation from invalid public intent.
- Parameterized primitive anchors, transforms, attached sketches and Hole native edits. Relative attachment and second-backend support added only after actual S55/S56 evidence.
- Mounting rail and slot regressions remain permanent; native profile/feature pattern region selection and upstream edits.
- Track every independently reported consumer composition defect as an explicit regression or reviewed capability gap, not just another screenshot.

## CI policy

Validate the manifest against existing API symbols, test paths and known backend/version pins in the cheap static/docs layer. Use existing model-collections dependencies for development selection; add a targeted composition collection where useful. Full required active-step gate remains mandatory for accepted steps, with native evidence associated with actual revision/runtime. Do not skip expensive required tests, multiply every pair of operations, or classify a canceled/focused run as acceptance. New producer or consumer operation changes trigger review of reachable adjacent compositions and at least one representative 2–4-operation native case where feasible. Native failures and unqualified adapters remain visible in generated capability evidence. Public examples and previous accepted tests remain intact; no historical snapshot rewrites.

## Review and limitations

This design does not yet implement tooling, change required gates, execute a second backend or establish coverage of all composition combinations. Review the minimum matrix against actual S55/S56 capabilities, then choose a bounded implementation. Preserve separation between neutral authoring and actual kernel observations; a mock normal or command list is never native geometry proof.
