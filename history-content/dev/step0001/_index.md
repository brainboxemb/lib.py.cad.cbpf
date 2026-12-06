---
title: "step0001"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **passed**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0001/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0001/design-log.md)

## Model results

### Single box

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0001/examples/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/examples/single_box/ir.json)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Unsupported sphere

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0001/examples/unsupported_sphere/model.py) · [Diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/examples/unsupported_sphere/diagnostic.json) · [Exit status](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/examples/unsupported_sphere/exit_status.json)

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
| backend | not_applicable |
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
| [docs](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/docs.xml) | 1 | 0 | 0 | 0 | 0.015 |
| [integration](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/integration.xml) | 3 | 0 | 0 | 0 | 0.160 |
| [static](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/static.xml) | 31 | 0 | 0 | 0 | 1.231 |
| [unit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/unit.xml) | 60 | 0 | 0 | 0 | 0.115 |

### docs cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_docs.test_generated_public_inventory | passed | 0.000 |

### integration cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_example.test_real_user_script | passed | 0.033 |
| tests.integration.test_example.test_frontend_import_is_independent | passed | 0.047 |
| tests.integration.test_example.test_unsupported_sphere | passed | 0.066 |

### static cases

| Test | Status | Seconds |
| --- | --- | ---: |
| step0001.tests.static.test_architecture.test_layer_dependencies | passed | 0.003 |
| step0001.tests.static.test_architecture.test_public_definitions_precede_private_helpers | passed | 0.002 |
| step0001.tests.static.test_architecture.test_engine_has_no_concrete_geometry_dependency | passed | 0.001 |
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
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-False-not verified&#93; | passed | 0.012 |
| tools.tests.test_modeling_api.test_real_contracts_and_bindings | passed | 0.572 |
| tools.tests.test_modeling_api.test_s4_contract_outputs | passed | 0.007 |
| tools.tests.test_modeling_api.test_contract_signature_mismatch | passed | 0.018 |
| tools.tests.test_modeling_api.test_s5_readable_contract | passed | 0.009 |
| tools.tests.test_modeling_api.test_invalid_expected_fixture&#91;expected_file: ../outside.yml-Expected IR outside examples&#93; | passed | 0.001 |
| tools.tests.test_modeling_api.test_invalid_expected_fixture&#91;expected: {type: model, objects: &#91;&#93;}\n    expected_file: examples/expected-ir.yml-Expected exactly one IR fixture&#93; | passed | 0.001 |
| tools.tests.test_modeling_api.test_s7_geometry_reference | passed | 0.069 |
| tools.tests.test_modeling_api.test_s8_geometry_reference | passed | 0.081 |
| tools.tests.test_pages.test_junit_totals | passed | 0.000 |
| tools.tests.test_pages.test_coverage | passed | 0.000 |
| tools.tests.test_pages_publish.test_publish_generated_branch | passed | 0.181 |
| tools.tests.test_pr_output.test_claim_validation | passed | 0.000 |
| tools.tests.test_pr_output.test_exclusive_claim | passed | 0.000 |
| tools.tests.test_pr_output.test_evidence_revision_and_path_validation | passed | 0.002 |
| tools.tests.test_pr_output.test_replacement_isolated_and_claim_guard | passed | 0.125 |
| tools.tests.test_selection.test_selection | passed | 0.005 |
| tools.tests.test_selection.test_explicit_and_missing_focus | passed | 0.003 |

### unit cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.unit.test_box.test_box_intent | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-Box&#93; | passed | 0.001 |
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
| tests.unit.test_loader.test_load_user_dimensions | passed | 0.003 |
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

Line coverage: **77.1%**

## Raw evidence

- [api-examples/primitives.box/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/api-examples/primitives.box/1.json)
- [docs/api.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/docs/api.json)
- [docs/cheatsheet.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/docs/cheatsheet.md)
- [docs/concepts.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/docs/concepts.md)
- [docs/modeling.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/docs/modeling.json)
- [docs/modeling.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/docs/modeling.md)
- [docs/reference.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/docs/reference.md)
- [examples/single_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/examples/single_box/ir.json)
- [examples/unsupported_sphere/diagnostic.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/examples/unsupported_sphere/diagnostic.json)
- [examples/unsupported_sphere/exit_status.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/examples/unsupported_sphere/exit_status.json)
- [logs/api_examples.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/api_examples.log)
- [logs/api_generate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/api_generate.log)
- [logs/api_validate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/api_validate.log)
- [logs/architecture.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/architecture.log)
- [logs/clean_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/clean_env.log)
- [logs/clean_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/clean_install.log)
- [logs/dev_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/dev_env.log)
- [logs/dev_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/dev_install.log)
- [logs/format.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/format.log)
- [logs/integration.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/integration.log)
- [logs/lint.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/lint.log)
- [logs/types.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/types.log)
- [logs/unit.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/unit.log)
- [logs/versions.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/logs/versions.log)
- [manifest.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/manifest.json)
- [tests/coverage.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/coverage.xml)
- [tests/docs.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/docs.xml)
- [tests/integration.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/integration.xml)
- [tests/static.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/static.xml)
- [tests/unit.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0001/tests/unit.xml)
