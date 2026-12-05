"""Verify actual per-case trace capture without a CAD dependency."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from forge_dev_tools.verification_artifacts import (
    observe_native_case,
    record_native_workspace,
    retained_case_artifacts,
)
from forge_dev_tools.verification_links import collect_results, declarations

SHA = "a" * 40
TRACE = b'[{"request":{"jsonrpc":"2.0","id":1,"method":"measure"}}]'


def test_only_changed_trace_content_is_captured(tmp_path: Path) -> None:
    workspace = tmp_path / "examples" / "named-case"
    workspace.mkdir(parents=True)
    (workspace / "old.json").write_bytes(TRACE)
    with observe_native_case(tmp_path) as artifacts:
        record_native_workspace(workspace)
        (workspace / "arbitrary-name.json").write_bytes(TRACE)
        (workspace / "measurement.json").write_text('{"volume": 1}')
    assert artifacts == [
        {
            "kind": "jsonrpc-trace",
            "path": "examples/named-case/arbitrary-name.json",
            "sha256": hashlib.sha256(TRACE).hexdigest(),
        }
    ]


def test_relocated_worker_artifact_and_replaced_bytes(tmp_path: Path) -> None:
    report = tmp_path / "native-workers/worker-1/tests/backend.xml"
    report.parent.mkdir(parents=True)
    relative = "examples/case/unusual.json"
    target = tmp_path / relative
    target.parent.mkdir(parents=True)
    target.write_bytes(TRACE)
    sidecar = report.with_suffix(".artifacts.json")
    sidecar.write_text(
        json.dumps(
            {
                "schema": 1,
                "source_sha": SHA,
                "step": "step0101",
                "native_scope": "primary",
                "cases": [
                    {
                        "nodeid": "tests/test_case.py::test_case",
                        "artifacts": [
                            {
                                "kind": "jsonrpc-trace",
                                "path": relative,
                                "sha256": hashlib.sha256(TRACE).hexdigest(),
                            }
                        ],
                    }
                ],
            }
        )
    )
    kwargs = {"source_sha": SHA, "step": "step0101", "native_scope": "primary"}
    result = retained_case_artifacts(report, tmp_path, **kwargs)
    assert result["tests/test_case.py::test_case"][0]["path"] == relative
    target.write_bytes(b"replaced")
    assert retained_case_artifacts(report, tmp_path, **kwargs) == {}
    with pytest.raises(ValueError, match="Stale"):
        retained_case_artifacts(report, tmp_path, **{**kwargs, "source_sha": "b" * 40})


def test_pytest_capture_joins_marked_and_unmarked_cases(tmp_path: Path) -> None:
    (tmp_path / "tests").mkdir()
    (tmp_path / "docs/dhf/specifications").mkdir(parents=True)
    (tmp_path / "step.txt").write_text("step0101\n")
    (tmp_path / "pyproject.toml").write_text(
        '[tool.pytest.ini_options]\nmarkers = ["verifies: verification"]\n'
    )
    (tmp_path / "tests/test_case.py").write_text(
        "import os\n"
        "from pathlib import Path\n"
        "import pytest\n"
        "from forge_dev_tools.verification_artifacts import record_native_workspace\n"
        "def emit(name):\n"
        "    folder = Path(os.environ['FORGE_EVIDENCE']) / 'examples' / name\n"
        "    folder.mkdir(parents=True)\n"
        "    record_native_workspace(folder)\n"
        f"    (folder / 'wire.json').write_bytes({TRACE!r})\n"
    )
    path = tmp_path / "tests/test_case.py"
    path.write_text(
        path.read_text()
        + '@pytest.mark.verifies("VER-BOX", id="TEST-BOX")\n'
        + "def test_marked(): emit('marked')\n"
        + "def test_unmarked(): emit('unmarked')\n"
    )
    output = tmp_path / "out"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "forge_dev_tools.verification_collection",
            "tests",
            "-q",
            f"--junitxml={output / 'tests/backend.xml'}",
        ],
        cwd=tmp_path,
        env={
            **os.environ,
            "FORGE_STEP": str(tmp_path),
            "FORGE_EVIDENCE": str(output),
            "FORGE_VERIFICATION_SOURCE": SHA,
            "FORGE_NATIVE_SCOPE": "primary",
        },
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    report = collect_results(
        tmp_path,
        output,
        declarations(tmp_path, {"VER-BOX"}),
        source_sha=SHA,
        exploratory=False,
        source_clean=True,
        native_scope="primary",
    )
    case = report["tests"][0]["cases"][0]
    assert case["artifacts"][0]["path"] == "examples/marked/wire.json"
    assert case["status"] == "runtime_unverified"
    diagnostic = report["diagnostic_cases"][0]
    assert diagnostic["nodeid"] == "tests/test_case.py::test_unmarked"
    assert diagnostic["artifacts"][0]["path"] == "examples/unmarked/wire.json"
    assert "test_id" not in diagnostic
