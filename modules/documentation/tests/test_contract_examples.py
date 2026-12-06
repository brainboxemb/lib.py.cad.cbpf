"""Prove source build jobs retain exact independent API evidence."""

import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from forge_dev_tools.contract_example_worker import execute
from forge_dev_tools.contract_examples import _execute_batch, main


def test_examples_execute_one_job_and_preserve_contract_order(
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
    (tmp_path / "src/cbpf").mkdir(parents=True)

    def launch(args, *, check, capture_output, text):
        assert args[:2] == ["clean-python", "-I"]
        assert Path(args[2]).name == "contract_example_worker.py"
        assert not check and capture_output and text
        manifest = json.loads(Path(args[3]).read_text())
        assert manifest == {
            "schema": 1,
            "sources": ["same", "same\n"],
            "package": "cbpf",
        }
        observed.append(manifest)
        result = {
            "schema": 1,
            "results": [
                {"index": 0, "ir": {"value": 1}},
                {"index": 1, "ir": {"value": 2}},
            ],
        }
        return subprocess.CompletedProcess(args, 0, json.dumps(result), "")

    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.load_contract", lambda _: cases
    )
    monkeypatch.setattr("forge_dev_tools.contract_examples.subprocess.run", launch)
    monkeypatch.setattr(
        sys, "argv", ["examples", str(tmp_path), str(tmp_path), "clean-python"]
    )
    main()
    assert len(observed) == 1
    assert capsys.readouterr().out.splitlines() == [
        "API examples: 3 references, 2 unique sources, 1 Python build jobs",
        "PASS test.first / First",
        "PASS test.second / Alias",
        "PASS test.second / Distinct",
    ]
    root = tmp_path / "api-examples"
    assert (root / "test.first/1.json").read_bytes() == (
        root / "test.second/1.json"
    ).read_bytes()
    assert json.loads((root / "test.second/2.json").read_text()) == {"value": 2}
    main()
    assert len(observed) == 2  # No persistent result cache.


def test_identical_source_with_conflicting_expectation_fails(tmp_path, monkeypatch):
    cases = [
        {
            "id": "test.first",
            "examples": [{"name": "First", "code": "same", "expected": {"value": 1}}],
        },
        {
            "id": "test.second",
            "examples": [
                {"name": "Conflict", "code": "same", "expected": {"value": 2}},
            ],
        },
    ]

    def run(python, sources, namespace):
        assert namespace == "forge"
        assert sources == ["same"]
        return [{"value": 1}]

    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.load_contract", lambda _: cases
    )
    monkeypatch.setattr("forge_dev_tools.contract_examples._execute_batch", run)
    monkeypatch.setattr(
        sys, "argv", ["examples", str(tmp_path), str(tmp_path), "clean-python"]
    )
    with pytest.raises(
        ValueError, match="Example result differs: test.second / Conflict"
    ):
        main()
    assert (tmp_path / "api-examples/test.first/1.json").is_file()
    assert not (tmp_path / "api-examples/test.second/1.json").exists()


@pytest.mark.parametrize(
    "results",
    [
        [],
        [{"index": 1, "ir": {}}],
        [{"index": 0, "ir": None}],
        [{"index": 0, "ir": {}}, {"index": 1, "ir": {}}],
    ],
)
def test_build_job_rejects_invalid_inventory(monkeypatch, results):
    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.subprocess.run",
        lambda args, **kwargs: subprocess.CompletedProcess(
            args, 0, json.dumps({"schema": 1, "results": results}), ""
        ),
    )
    with pytest.raises(ValueError, match="Invalid API example build-job results"):
        _execute_batch("clean-python", ["source"], "cbpf")


def test_build_job_propagates_worker_failure(monkeypatch, capsys):
    monkeypatch.setattr(
        "forge_dev_tools.contract_examples.subprocess.run",
        lambda args, **kwargs: subprocess.CompletedProcess(
            args, 1, "", "failed source"
        ),
    )
    with pytest.raises(subprocess.CalledProcessError):
        _execute_batch("clean-python", ["source"], "cbpf")
    assert "failed source" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("namespace", "legacy"), [("forge", False), ("forge", True), ("cbpf", False)]
)
def test_worker_uses_fresh_forge_and_model_directory(monkeypatch, namespace, legacy):
    instances = []
    paths = []
    closed = []

    class LegacyForge:
        def __init__(self):
            instances.append(self)

        def load_model(self, path):
            paths.append(path)
            assert path.is_file()
            return SimpleNamespace(to_dict=lambda: {"source": path.read_text()})

    class CurrentForge(LegacyForge):
        def load_file_model(self, path):
            return super().load_model(path)

        def load_model(self, path):
            pytest.fail("Use the source-first snapshot's file API")

        def close(self):
            closed.append(self)

    def import_forge(name):
        assert name == f"{namespace}.forge"
        return SimpleNamespace(Forge=LegacyForge if legacy else CurrentForge)

    monkeypatch.setattr(
        "forge_dev_tools.contract_example_worker.import_module", import_forge
    )
    assert execute(["first", "second", "first"], namespace) == [
        {"index": 0, "ir": {"source": "first"}},
        {"index": 1, "ir": {"source": "second"}},
        {"index": 2, "ir": {"source": "first"}},
    ]
    assert len(set(instances)) == 3
    assert len({path.parent for path in paths}) == 3
    assert not any(path.exists() for path in paths)
    assert closed == ([] if legacy else instances)


def test_worker_closes_forge_on_failed_model(monkeypatch):
    closed = []

    class BrokenForge:
        def load_model(self, path):
            raise ValueError("bad source")

        def close(self):
            closed.append(self)

    monkeypatch.setattr(
        "forge_dev_tools.contract_example_worker.import_module",
        lambda _: SimpleNamespace(Forge=BrokenForge),
    )
    with pytest.raises(RuntimeError, match="failed at source 0") as error:
        execute(["bad", "later"], "cbpf")
    assert isinstance(error.value.__cause__, ValueError)
    assert len(closed) == 1
