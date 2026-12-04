"""Verify parallel source examples keep exact clean-process and evidence contracts."""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from forge_dev_tools.contract_examples import main


def test_examples_preserve_isolation_and_contract_order(tmp_path, monkeypatch, capsys):
    cases = [
        {"name": "First", "code": "first", "expected": {"value": 1}},
        {"name": "Second", "code": "second", "expected": {"value": 2}},
        {"name": "Third", "code": "third", "expected": {"value": 3}},
    ]
    observed = []

    def execute(args, *, check, capture_output, text):
        assert args[:4] == ["clean-python", "-I", "-m", "forge"]
        assert check and capture_output and text
        path = Path(args[4])
        observed.append(path.parent)
        example = next(c for c in cases if c["code"] == path.read_text())
        return SimpleNamespace(stdout=json.dumps(example["expected"]))

    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.load_contract",
        lambda _: [{"id": "test.example", "examples": cases}],
    )
    monkeypatch.setattr("forge_dev_tools.contract_examples.subprocess.run", execute)
    monkeypatch.setattr(
        sys, "argv", ["examples", str(tmp_path), str(tmp_path), "clean-python"]
    )
    main()
    assert len(set(observed)) == len(cases)
    assert capsys.readouterr().out.splitlines() == [
        "API examples: 3 references, 3 unique sources",
        "PASS test.example / First",
        "PASS test.example / Second",
        "PASS test.example / Third",
    ]
    for index, example in enumerate(cases, start=1):
        path = tmp_path / "api-examples/test.example" / f"{index}.json"
        assert json.loads(path.read_text()) == example["expected"]


def test_examples_reject_mismatch_without_publishing_evidence(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.load_contract",
        lambda _: [
            {
                "id": "test.bad",
                "examples": [{"name": "Bad", "code": "bad", "expected": {"value": 1}}],
            }
        ],
    )
    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.subprocess.run",
        lambda *args, **kwargs: SimpleNamespace(stdout='{"value": 2}'),
    )
    monkeypatch.setattr(
        sys, "argv", ["examples", str(tmp_path), str(tmp_path), "clean-python"]
    )
    with pytest.raises(ValueError, match="Example result differs: test.bad / Bad"):
        main()
    assert not (tmp_path / "api-examples/test.bad/1.json").exists()


def test_identical_source_aliases_keep_every_evidence_path(
    tmp_path, monkeypatch, capsys
):
    cases = [
        {
            "id": "test.first",
            "examples": [{"name": "First", "code": "same", "expected": {"value": 1}}],
        },
        {
            "id": "test.second",
            "examples": [
                {"name": "Alias", "code": "same", "expected": {"value": 1}},
                {"name": "Distinct", "code": "same\n", "expected": {"value": 2}},
            ],
        },
    ]
    observed = []

    def execute(python, code):
        assert python == "clean-python"
        observed.append(code)
        return json.dumps({"value": 1 if code == "same" else 2})

    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.load_contract", lambda _: cases
    )
    monkeypatch.setattr("forge_dev_tools.contract_examples._execute", execute)
    monkeypatch.setattr(
        sys, "argv", ["examples", str(tmp_path), str(tmp_path), "clean-python"]
    )
    main()
    assert sorted(observed) == ["same", "same\n"]
    assert capsys.readouterr().out.splitlines() == [
        "API examples: 3 references, 2 unique sources",
        "PASS test.first / First",
        "PASS test.second / Alias",
        "PASS test.second / Distinct",
    ]
    root = tmp_path / "api-examples"
    assert (root / "test.first/1.json").read_bytes() == (
        root / "test.second/1.json"
    ).read_bytes()
    assert json.loads((root / "test.second/2.json").read_text()) == {"value": 2}
    # A new qualification never reuses a previous invocation's result.
    main()
    assert sorted(observed) == ["same", "same", "same\n", "same\n"]


def test_identical_source_with_conflicting_expectation_fails(tmp_path, monkeypatch):
    cases = [
        {
            "id": "test.first",
            "examples": [{"name": "First", "code": "same", "expected": {"value": 1}}],
        },
        {
            "id": "test.second",
            "examples": [
                {"name": "Conflict", "code": "same", "expected": {"value": 2}}
            ],
        },
    ]
    observed = []

    def execute(python, code):
        observed.append(code)
        return '{"value": 1}'

    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.load_contract", lambda _: cases
    )
    monkeypatch.setattr("forge_dev_tools.contract_examples._execute", execute)
    monkeypatch.setattr(
        sys, "argv", ["examples", str(tmp_path), str(tmp_path), "clean-python"]
    )
    with pytest.raises(
        ValueError, match="Example result differs: test.second / Conflict"
    ):
        main()
    assert observed == ["same"]
    assert (tmp_path / "api-examples/test.first/1.json").is_file()
    assert not (tmp_path / "api-examples/test.second/1.json").exists()
