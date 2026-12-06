"""Verify opt-in collection evidence independently of CAD and the runner."""

import json
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.fixture
def suite(tmp_path: Path) -> Path:
    (tmp_path / "test_helpers.py").write_text("VALUE = 1\n")
    (tmp_path / "conftest.py").write_text(
        "import pytest\n"
        "@pytest.fixture\n"
        "def native_forge():\n"
        "    raise AssertionError('fixture setup must not execute')\n"
    )
    (tmp_path / "test_model.py").write_text(
        "import pytest\n"
        "from test_helpers import VALUE\n"
        "from forge_dev_tools.test_collection import collection_inventory\n"
        "@pytest.mark.parametrize('size', [1, 2], ids=['small', 'large'])\n"
        "def test_first(native_forge, size):\n"
        "    assert VALUE == size\n"
        "def test_second():\n"
        "    raise AssertionError('test body must not execute')\n"
    )
    return tmp_path


def test_inventory_records_exact_nodes_and_fixture_closure(suite: Path) -> None:
    result = _collect(suite, "--collect-only")
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((suite / "inventory.json").read_text())
    assert report["kind"] == "selected_collection"
    assert [row["nodeid"] for row in report["nodes"]] == [
        "test_model.py::test_first[small]",
        "test_model.py::test_first[large]",
        "test_model.py::test_second",
    ]
    first = report["nodes"][0]
    assert first["parameters"] == ["size"]
    assert "native_forge" in first["fixture_closure"]
    assert "size" in first["fixture_closure"]
    assert "native_forge" not in report["nodes"][-1]["fixture_closure"]
    module = report["modules"]["test_model.py"]
    assert module["imports"] == [
        "forge_dev_tools.test_collection.collection_inventory",
        "pytest",
        "test_helpers.VALUE",
    ]
    assert module["cross_test_import_candidates"] == ["test_helpers.VALUE"]


def test_selection_is_not_reported_as_full_collection(suite: Path) -> None:
    result = _collect(suite, "--collect-only", "-k", "second")
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((suite / "inventory.json").read_text())
    assert [row["nodeid"] for row in report["nodes"]] == ["test_model.py::test_second"]
    assert "-k" in report["args"]


def test_inventory_cannot_execute_tests(suite: Path) -> None:
    result = _collect(suite)
    assert result.returncode == pytest.ExitCode.USAGE_ERROR
    assert "requires --collect-only" in result.stderr
    assert not (suite / "inventory.json").exists()


def test_existing_report_is_not_overwritten(suite: Path) -> None:
    output = suite / "inventory.json"
    output.write_text("previous")
    result = _collect(suite, "--collect-only")
    assert result.returncode == pytest.ExitCode.USAGE_ERROR
    assert output.read_text() == "previous"


def test_collection_error_does_not_publish_inventory(suite: Path) -> None:
    (suite / "test_broken.py").write_text("raise RuntimeError('collection error')\n")
    result = _collect(suite, "--collect-only")
    assert result.returncode != 0
    assert not (suite / "inventory.json").exists()


def test_inventory_records_source_and_dirty_state(suite: Path) -> None:
    (suite / ".gitignore").write_text("__pycache__/\n.pytest_cache/\ninventory.json\n")
    subprocess.run(["git", "init", "-q"], cwd=suite, check=True)
    subprocess.run(["git", "add", "."], cwd=suite, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "-qm",
            "fixture",
        ],
        cwd=suite,
        check=True,
    )
    expected = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=suite, text=True
    ).strip()
    result = _collect(suite, "--collect-only")
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((suite / "inventory.json").read_text())
    assert report["source_sha"] == expected
    assert report["git_status"] == ""
    (suite / "inventory.json").unlink()
    (suite / "test_helpers.py").write_text("VALUE = 2\n")
    result = _collect(suite, "--collect-only")
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((suite / "inventory.json").read_text())
    assert report["source_sha"] == expected
    assert "test_helpers.py" in report["git_status"]


def _collect(suite: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "forge_dev_tools.test_collection",
            "--inventory-output=inventory.json",
            "-q",
            *args,
        ],
        cwd=suite,
        capture_output=True,
        text=True,
        check=False,
    )
