"""Exercise the existing API inventory identity without a CAD dependency."""

import json

import pytest

from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.inputs.example_artifacts import (
    example_cases,
    read_example_cases,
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
