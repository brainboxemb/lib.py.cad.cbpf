---
title: "step0004"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **passed**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0004/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0004/design-log.md)

## Model results

### Single box

[![Single box — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0004/examples/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/stub_single_box/execution.json)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Join

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0004/examples/join/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/join/ir.json)

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Overlapping join

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0004/examples/overlapping_join/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/overlapping_join/ir.json)

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Unsupported sphere

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0004/examples/unsupported_sphere/model.py) · [Diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/unsupported_sphere/diagnostic.json) · [Exit status](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/unsupported_sphere/exit_status.json)

```python
from forge import Sphere

model = Sphere(10)
```

## Qualification checks

| Gate | Status |
| --- | --- |
| static | passed |
| unit | passed |
| integration | passed |
| docs | passed |
| backend | passed |
| lint | passed  |
| format | passed  |
| dev_env | passed  |
| dev_install | passed  |
| versions | passed  |
| types | passed  |
| architecture | passed  |
| unit | passed  |
| clean_env | passed  |
| clean_install | passed  |
| integration | passed  |
| api_examples | passed  |
| runtime_health | passed  |
| backend | passed  |
| api_generate | passed  |
| api_validate | passed  |
## API documentation

- [API Reference](api/)
- [Cheatsheet](cheatsheet/)
- Specification not yet available for this revision.
- [Developer Reference](reference/)
- [Developer Concepts](concepts/)

## Test results

| Suite | Passed | Failed | Errors | Skipped | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| [backend](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/backend.xml) | 1 | 0 | 0 | 0 | 0.191 |
| [docs](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/docs.xml) | 1 | 0 | 0 | 0 | 0.015 |
| [integration](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/integration.xml) | 7 | 0 | 0 | 0 | 0.354 |
| [static](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/static.xml) | 31 | 0 | 0 | 0 | 1.110 |
| [unit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/unit.xml) | 91 | 0 | 0 | 0 | 0.226 |

### backend cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.backend.test_solidcraft.test_real_solidcraft_box | passed | 0.170 |

### docs cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_docs.test_generated_public_inventory | passed | 0.000 |

### integration cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_example.test_real_user_script | passed | 0.034 |
| tests.integration.test_example.test_frontend_import_is_independent | passed | 0.041 |
| tests.integration.test_example.test_unsupported_sphere | passed | 0.067 |
| tests.integration.test_example.test_stub_cli_and_library_evidence | passed | 0.062 |
| tests.integration.test_example.test_stub_cli_rejects_native_save | passed | 0.035 |
| tests.integration.test_example.test_join_model_without_runtime | passed | 0.059 |
| tests.integration.test_example.test_overlapping_join_intent | passed | 0.033 |

### static cases

| Test | Status | Seconds |
| --- | --- | ---: |
| step0004.tests.static.test_architecture.test_layer_dependencies | passed | 0.009 |
| step0004.tests.static.test_architecture.test_public_definitions_precede_private_helpers | passed | 0.005 |
| step0004.tests.static.test_architecture.test_engine_has_no_concrete_geometry_dependency | passed | 0.003 |
| tools.tests.test_checks.test_check_failure_strategy&#91;fail-fast&#93; | passed | 0.010 |
| tools.tests.test_checks.test_check_failure_strategy&#91;continue-on-error&#93; | passed | 0.016 |
| tools.tests.test_checks.test_step_failure_strategy&#91;fail-fast&#93; | passed | 0.001 |
| tools.tests.test_checks.test_step_failure_strategy&#91;continue-on-error&#93; | passed | 0.001 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-1-passed-observed&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-2-passed-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-1-failed-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;None-None-passed-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-True-simulated&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;other-True-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-False-not verified&#93; | passed | 0.002 |
| tools.tests.test_modeling_api.test_real_contracts_and_bindings | passed | 0.513 |
| tools.tests.test_modeling_api.test_s4_contract_outputs | passed | 0.006 |
| tools.tests.test_modeling_api.test_contract_signature_mismatch | passed | 0.017 |
| tools.tests.test_modeling_api.test_s5_readable_contract | passed | 0.009 |
| tools.tests.test_modeling_api.test_invalid_expected_fixture&#91;expected_file: ../outside.yml-Expected IR outside examples&#93; | passed | 0.001 |
| tools.tests.test_modeling_api.test_invalid_expected_fixture&#91;expected: {type: model, objects: &#91;&#93;}\n    expected_file: examples/expected-ir.yml-Expected exactly one IR fixture&#93; | passed | 0.001 |
| tools.tests.test_modeling_api.test_s7_geometry_reference | passed | 0.061 |
| tools.tests.test_modeling_api.test_s8_geometry_reference | passed | 0.080 |
| tools.tests.test_pages.test_junit_totals | passed | 0.000 |
| tools.tests.test_pages.test_coverage | passed | 0.000 |
| tools.tests.test_pages_publish.test_publish_generated_branch | passed | 0.169 |
| tools.tests.test_pr_output.test_claim_validation | passed | 0.000 |
| tools.tests.test_pr_output.test_exclusive_claim | passed | 0.000 |
| tools.tests.test_pr_output.test_evidence_revision_and_path_validation | passed | 0.002 |
| tools.tests.test_pr_output.test_replacement_isolated_and_claim_guard | passed | 0.124 |
| tools.tests.test_selection.test_selection | passed | 0.004 |
| tools.tests.test_selection.test_explicit_and_missing_focus | passed | 0.003 |

### unit cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.unit.test_backend.test_independent_operations | passed | 0.003 |
| tests.unit.test_backend.test_optional_output_failure_is_independent | passed | 0.001 |
| tests.unit.test_backend.test_backend_configuration_and_lifecycle | passed | 0.001 |
| tests.unit.test_backend.test_unsupported_geometry | passed | 0.001 |
| tests.unit.test_backend.test_missing_runtime | passed | 0.001 |
| tests.unit.test_backend.test_new_intent_rejected_before_native_command&#91;intent0&#93; | passed | 0.001 |
| tests.unit.test_backend.test_new_intent_rejected_before_native_command&#91;intent1&#93; | passed | 0.001 |
| tests.unit.test_backend.test_new_intent_rejected_before_native_command&#91;intent2&#93; | passed | 0.001 |
| tests.unit.test_boolean.test_join_preserves_order_and_operands | passed | 0.000 |
| tests.unit.test_boolean.test_nested_join_preserves_operand_tree | passed | 0.000 |
| tests.unit.test_boolean.test_invalid_operand_and_direct_ir | passed | 0.001 |
| tests.unit.test_box.test_box_intent | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_commands.test_native_box_command | passed | 0.000 |
| tests.unit.test_loader.test_load_user_dimensions | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;other = 1-MODEL_MISSING&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;model = 1-MODEL_INVALID_TYPE&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;model = (-MODEL_SYNTAX_ERROR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Sphere-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Model-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;raise NameError('custom')-MODEL_EXECUTION_ERROR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;import nonexistent_forge_test_dependency-MODEL_EXECUTION_ERROR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Box\nmodel = Box(0, 1, 2)-INVALID_DIMENSION&#93; | passed | 0.001 |
| tests.unit.test_loader.test_missing_file | passed | 0.001 |
| tests.unit.test_loader.test_shape_substitution | passed | 0.001 |
| tests.unit.test_stub.test_session_and_identity_sequence | passed | 0.001 |
| tests.unit.test_stub.test_rejections_do_not_create_output_or_end_session | passed | 0.001 |
| tests.unit.test_stub.test_direct_backend_requires_open_session | passed | 0.000 |
| tests.unit.test_stub.test_new_intent_rejected_without_simulated_result&#91;intent0&#93; | passed | 0.000 |
| tests.unit.test_stub.test_new_intent_rejected_without_simulated_result&#91;intent1&#93; | passed | 0.000 |
| tests.unit.test_stub.test_new_intent_rejected_without_simulated_result&#91;intent2&#93; | passed | 0.000 |
| tests.unit.test_translation.test_box_translation&#91;dimensions0-corner0&#93; | passed | 0.000 |
| tests.unit.test_translation.test_box_translation&#91;dimensions1-corner1&#93; | passed | 0.000 |
| tests.unit.test_translation.test_unsupported_shape | passed | 0.000 |
| tests.unit.test_translation.test_reject_multiple_objects_in_step0002 | passed | 0.000 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets0&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets1&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets2&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_move_preserves_composition_order | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;inf&#93; | passed | 0.001 |
| tests.unit.test_translation_intent.test_invalid_move&#91;nan&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;True&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;2&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&#93; | passed | 0.000 |

Line coverage: **77.7%**

## Raw evidence

- [api-examples/booleans.union/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/api-examples/booleans.union/1.json)
- [api-examples/booleans.union/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/api-examples/booleans.union/2.json)
- [api-examples/primitives.box/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/api-examples/primitives.box/1.json)
- [api-examples/transformations.move/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/api-examples/transformations.move/1.json)
- [docs/api.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/docs/api.json)
- [docs/cheatsheet.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/docs/cheatsheet.md)
- [docs/concepts.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/docs/concepts.md)
- [docs/modeling.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/docs/modeling.json)
- [docs/modeling.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/docs/modeling.md)
- [docs/reference.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/docs/reference.md)
- [examples/join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/join/ir.json)
- [examples/overlapping_join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/overlapping_join/ir.json)
- [examples/single_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/execution.json)
- [examples/single_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/ir.json)
- [examples/single_box/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/model.sc)
- [examples/single_box/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/preview.png)
- [examples/single_box/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/session.json)
- [examples/single_box/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/session.md)
- [examples/single_box/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/solidcraft.stderr.log)
- [examples/single_box/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/single_box/verification.json)
- [examples/stub_single_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/stub_single_box/execution.json)
- [examples/unsupported_sphere/diagnostic.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/unsupported_sphere/diagnostic.json)
- [examples/unsupported_sphere/exit_status.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/examples/unsupported_sphere/exit_status.json)
- [logs/api_examples.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/api_examples.log)
- [logs/api_generate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/api_generate.log)
- [logs/api_validate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/api_validate.log)
- [logs/architecture.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/architecture.log)
- [logs/backend.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/backend.log)
- [logs/clean_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/clean_env.log)
- [logs/clean_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/clean_install.log)
- [logs/dev_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/dev_env.log)
- [logs/dev_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/dev_install.log)
- [logs/format.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/format.log)
- [logs/integration.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/integration.log)
- [logs/lint.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/lint.log)
- [logs/runtime_health.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/runtime_health.log)
- [logs/types.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/types.log)
- [logs/unit.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/unit.log)
- [logs/versions.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/logs/versions.log)
- [manifest.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/manifest.json)
- [runtime.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/runtime.json)
- [tests/backend.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/backend.xml)
- [tests/coverage.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/coverage.xml)
- [tests/docs.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/docs.xml)
- [tests/integration.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/integration.xml)
- [tests/static.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/static.xml)
- [tests/unit.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0004/tests/unit.xml)
