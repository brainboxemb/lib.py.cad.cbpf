"""Exercise the existing API inventory identity without a CAD dependency."""

import json

import pytest

from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.inputs.example_artifacts import (
    example_cases,
    read_example_cases,
    read_model_results,
)

STEP = "step0123"


def test_exact_inventory_supplies_arbitrary_aliases(tmp_path, monkeypatch) -> None:
    inventory = {
        "schema": 1,
        "step": STEP,
        "symbols": [
            {
                "example": "examples/model.py",
                "ir_evidence": "../examples/other_capture/ir.json",
            },
            {
                "example": "examples/renamed/model.py",
                "ir_evidence": "../examples/custom_case/ir.json",
            },
            {
                "example": "examples/ignored/model.py",
                "ir_evidence": "../examples/../private/ir.json",
            },
        ],
    }
    reader = GitSource(tmp_path)
    root = f"current/{STEP}"
    path = f"{root}/docs/api.json"

    def read(revision, filename):
        assert revision == "exact-build"
        assert filename == path
        return json.dumps(inventory)

    monkeypatch.setattr(reader, "read", read)
    assert read_example_cases(reader, "exact-build", STEP, root, set()) == {}
    assert read_example_cases(reader, "exact-build", STEP, root, {path}) == {
        "examples/model.py": "other_capture",
        "examples/renamed/model.py": "custom_case",
    }


def test_conflicting_inventory_aliases_are_rejected() -> None:
    data = {
        "schema": 1,
        "step": STEP,
        "symbols": [
            {
                "example": "examples/model.py",
                "ir_evidence": f"../examples/{case}/ir.json",
            }
            for case in ("first", "second")
        ],
    }
    with pytest.raises(ValueError, match="Conflicting artifact identities"):
        example_cases(data, STEP)


def test_history_inputs_use_declared_alias_and_exact_source(tmp_path, monkeypatch):
    prefix = f"{STEP}/examples/"
    source = "source-revision"
    build = "build-revision"
    models = {
        prefix + "model.py": "root source",
        prefix + "another/model.py": "other source",
    }
    report = {"result": "passed", "observed": {"body_count": 1}}
    artifacts = {
        f"{STEP}/docs/api.json": json.dumps(
            {
                "schema": 1,
                "step": STEP,
                "symbols": [
                    {
                        "example": "examples/model.py",
                        "ir_evidence": "../examples/root_alias/ir.json",
                    }
                ],
            }
        ),
        prefix + "root_alias/preview.png": "",
        prefix + "root_alias/verification.json": json.dumps(report),
        prefix + "stub_root_alias/execution.json": "{}",
        prefix + "another/preview.png": "",
        prefix + "unrelated/diagnostic.json": "{}",
    }
    reader = GitSource(tmp_path)

    def read(revision, path):
        return {source: models, build: artifacts}[revision][path]

    monkeypatch.setattr(reader, "read", read)
    results = read_model_results(
        reader, STEP, source, set(models), build, set(artifacts)
    )
    assert [row.case for row in results] == ["root_alias", "another", "unrelated"]
    first = results[0]
    assert first.source_path == prefix + "model.py"
    assert first.code == "root source"
    assert first.verification == report
    assert (
        first.artifacts["stub/execution.json"]
        == prefix + "stub_root_alias/execution.json"
    )
    assert results[-1].source_path is None
    assert results[-1].code is None

    unqualified = read_model_results(reader, STEP, source, set(models), None, set())
    assert [row.case for row in unqualified] == ["", "another"]
    assert unqualified[0].code == "root source"
    assert unqualified[0].artifacts == {}
