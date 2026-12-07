---
title: "step0001"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **passed (stale)**

Qualified source: `f8ae84cdb2a23ff91189ecff4fbf24167b5935d7`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f8ae84cdb2a23ff91189ecff4fbf24167b5935d7/step0001/README.md)

## Model results

### Single box

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f8ae84cdb2a23ff91189ecff4fbf24167b5935d7/step0001/examples/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/examples/single_box/ir.json)

```python
from forge import Box, Model

model = Model(Box(60, 40, 10))
```

### Unsupported sphere

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f8ae84cdb2a23ff91189ecff4fbf24167b5935d7/step0001/examples/unsupported_sphere/model.py) · [Diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/examples/unsupported_sphere/diagnostic.json) · [Exit status](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/examples/unsupported_sphere/exit_status.json)

```python
from forge import Model, Sphere

model = Model(Sphere(10))
```

## Qualification checks

| Gate | Status |
| --- | --- |
| static | passed |
| unit | passed |
| integration | passed |
| docs | passed |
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
| api_generate | passed  |
| api_validate | passed  |
## API documentation

- [Developer Reference](reference/)
- [Developer Concepts](concepts/)

## Test results

| Suite | Passed | Failed | Errors | Skipped | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| [docs](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/docs.xml) | 1 | 0 | 0 | 0 | 0.023 |
| [integration](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/integration.xml) | 3 | 0 | 0 | 0 | 0.261 |
| [static](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/static.xml) | 50 | 0 | 0 | 0 | 2.021 |
| [unit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/unit.xml) | 60 | 0 | 0 | 0 | 0.215 |

### docs cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_docs.test_generated_public_inventory | passed | 0.001 |

### integration cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_example.test_real_user_script | passed | 0.055 |
| tests.integration.test_example.test_frontend_import_is_independent | passed | 0.072 |
| tests.integration.test_example.test_unsupported_sphere | passed | 0.109 |

### static cases

| Test | Status | Seconds |
| --- | --- | ---: |
| step0001.tests.static.test_architecture.test_layer_dependencies | passed | 0.006 |
| step0001.tests.static.test_architecture.test_public_definitions_precede_private_helpers | passed | 0.003 |
| step0001.tests.static.test_architecture.test_engine_has_no_concrete_geometry_dependency | passed | 0.002 |
| tools.tests.test_checks.test_check_failure_strategy&#91;fail-fast&#93; | passed | 0.015 |
| tools.tests.test_checks.test_check_failure_strategy&#91;continue-on-error&#93; | passed | 0.026 |
| tools.tests.test_checks.test_step_failure_strategy&#91;fail-fast&#93; | passed | 0.001 |
| tools.tests.test_checks.test_step_failure_strategy&#91;continue-on-error&#93; | passed | 0.001 |
| tools.tests.test_pages.test_junit_totals | passed | 0.001 |
| tools.tests.test_pages.test_coverage | passed | 0.000 |
| tools.tests.test_pages.test_step_model_results_image_first | passed | 0.001 |
| tools.tests.test_pages.test_step_documents_route_exact_evidence | passed | 0.002 |
| tools.tests.test_pages.test_evidence_links_preserve_line_endings | passed | 0.001 |
| tools.tests.test_pages.test_candidate_model_results_use_candidate_evidence | passed | 0.001 |
| tools.tests.test_pages.test_candidate_model_source_matches_tested_merge | passed | 0.002 |
| tools.tests.test_pages.test_candidate_fetch_does_not_change_checkout | passed | 0.060 |
| tools.tests.test_pages.test_keyword_only_signature_with_enum_default | passed | 0.001 |
| tools.tests.test_pages.test_geometry_pages_from_dev_evidence | passed | 0.002 |
| tools.tests.test_pages.test_historical_tree_qualification | passed | 0.053 |
| tools.tests.test_pages.test_cheatsheet_sketch_quoted_name | passed | 0.000 |
| tools.tests.test_pages.test_nested_logging_stays_with_own_model | passed | 0.001 |
| tools.tests.test_pages.test_planar_move_is_a_transformation | passed | 0.002 |
| tools.tests.test_pages.test_model_authoring_uses_qualified_snapshot | passed | 0.001 |
| tools.tests.test_pages.test_root_snapshot_preserves_historical_qualification | passed | 0.113 |
| tools.tests.test_pages.test_accepted_root_history_and_current_plan | passed | 0.114 |
| tools.tests.test_pages.test_history_content_is_independent_of_current_search_source | passed | 0.006 |
| tools.tests.test_pages.test_history_lists_parked_step_without_creating_snapshot | passed | 0.001 |
| tools.tests.test_pages.test_dhf_project_guides_link_controlled_sources_without_publishing_notes | passed | 0.081 |
| tools.tests.test_pages_history_reuse.test_history_key_tracks_every_input | passed | 0.004 |
| tools.tests.test_pages_history_reuse.test_restore_history_from_exact_published_commit | passed | 0.062 |
| tools.tests.test_pages_link_audit.test_rendered_links_and_fragments | passed | 0.003 |
| tools.tests.test_pages_link_audit.test_missing_rendered_subtree_is_not_a_pass | passed | 0.001 |
| tools.tests.test_pages_publish.test_publish_generated_branch | passed | 0.352 |
| tools.tests.test_pages_publish.test_publication_does_not_fetch_replaced_old_blobs | passed | 0.266 |
| tools.tests.test_pages_site_build.test_stage_distinct_hugo_roots | passed | 0.006 |
| tools.tests.test_pages_site_build.test_exclude_candidate_pages_only | passed | 0.002 |
| tools.tests.test_pages_site_build.test_legacy_redirects_preserve_deep_route_and_fragment | passed | 0.003 |
| tools.tests.test_pages_site_build.test_search_audit_rejects_non_current_routes | passed | 0.006 |
| tools.tests.test_pr_output.test_claim_validation | passed | 0.000 |
| tools.tests.test_pr_output.test_exclusive_claim | passed | 0.001 |
| tools.tests.test_pr_output.test_evidence_revision_and_path_validation | passed | 0.003 |
| tools.tests.test_pr_output.test_replacement_isolated_and_claim_guard | passed | 0.202 |
| tools.tests.test_pr_output.test_publish_from_shallow_trusted_checkout | passed | 0.187 |
| tools.tests.test_pr_output.test_main_reports_successful_evidence_change&#91;True&#93; | passed | 0.001 |
| tools.tests.test_pr_output.test_main_reports_successful_evidence_change&#91;False&#93; | passed | 0.001 |
| tools.tests.test_selection.test_selection | passed | 0.009 |
| tools.tests.test_selection.test_active_step_is_complete_qualification | passed | 0.004 |
| tools.tests.test_specification_pages_evidence.test_exact_candidate_evidence_renders_combined_page_and_matrix | passed | 0.003 |
| tools.tests.test_specification_pages_evidence.test_missing_old_evidence_and_stale_results_do_not_appear_as_passed | passed | 0.003 |
| tools.tests.test_specification_pages_evidence.test_matrix_identifies_retained_stale_source | passed | 0.002 |
| tools.tests.test_specification_pages_evidence.test_specification_input_changes_mark_evidence_stale | passed | 0.142 |

### unit cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.unit.test_box.test_box_intent | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-1-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-2-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-1-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-2-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-1-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-2-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-1-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-2-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-1-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-2-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-1-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-2-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-1-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-2-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_load_user_dimensions | passed | 0.004 |
| tests.unit.test_loader.test_invalid_result&#91;other = 1-MODEL_MISSING&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;model = 1-MODEL_INVALID_TYPE&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;model = (-MODEL_SYNTAX_ERROR&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Sphere-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.004 |
| tests.unit.test_loader.test_invalid_result&#91;raise NameError('custom')-MODEL_EXECUTION_ERROR&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;import nonexistent_forge_test_dependency-MODEL_EXECUTION_ERROR&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Box\nmodel = Box(0, 1, 2)-INVALID_DIMENSION&#93; | passed | 0.003 |
| tests.unit.test_loader.test_missing_file | passed | 0.001 |
| tests.unit.test_loader.test_shape_substitution | passed | 0.002 |
| tests.unit.test_loader.test_invalid_model_objects | passed | 0.002 |

Line coverage: **78.5%**

## Raw evidence

- [docs/api.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/docs/api.json)
- [docs/concepts.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/docs/concepts.md)
- [docs/reference.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/docs/reference.md)
- [examples/single_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/examples/single_box/ir.json)
- [examples/unsupported_sphere/diagnostic.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/examples/unsupported_sphere/diagnostic.json)
- [examples/unsupported_sphere/exit_status.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/examples/unsupported_sphere/exit_status.json)
- [logs/api_generate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/api_generate.log)
- [logs/api_validate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/api_validate.log)
- [logs/architecture.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/architecture.log)
- [logs/clean_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/clean_env.log)
- [logs/clean_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/clean_install.log)
- [logs/dev_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/dev_env.log)
- [logs/dev_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/dev_install.log)
- [logs/format.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/format.log)
- [logs/integration.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/integration.log)
- [logs/lint.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/lint.log)
- [logs/types.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/types.log)
- [logs/unit.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/unit.log)
- [logs/versions.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/logs/versions.log)
- [manifest.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/manifest.json)
- [tests/coverage.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/coverage.xml)
- [tests/docs.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/docs.xml)
- [tests/integration.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/integration.xml)
- [tests/static.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/static.xml)
- [tests/unit.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e18baa920d4d8c51ff4f1844ac769f1d6e0d9f87/step0001/tests/unit.xml)
