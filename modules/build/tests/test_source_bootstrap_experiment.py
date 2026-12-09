"""Temporary I022 experiment; never merge this test into dev."""

import hashlib
import io
import json
import os
import subprocess
import tarfile
import time
import tomllib
import venv
from pathlib import Path

import pytest

_OWNERS = ("common", "verification", "documentation", "build")
_ROOT = Path(__file__).resolve().parents[3]
_INSPECT = """
import hashlib
import importlib.util
import json
import pathlib
import sys

names = json.loads(sys.argv[1])
files = {}
for name in names:
    spec = importlib.util.find_spec(name)
    assert spec is not None and spec.origin is not None, name
    path = pathlib.Path(spec.origin).resolve()
    files[name] = [str(path), hashlib.sha256(path.read_bytes()).hexdigest()]
print(json.dumps(files))
"""


def test_source_tooling_bootstrap(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Compare two fresh environment pairs per route on the same runner."""
    if os.environ.get("GITHUB_ACTIONS") != "true":
        pytest.skip("Temporary hosted-runner timing experiment")
    archive = subprocess.check_output(
        [
            "git",
            "archive",
            "HEAD",
            "pyproject.toml",
            "src",
            *(f"modules/{name}" for name in _OWNERS),
        ],
        cwd=_ROOT,
    )
    observations = []
    for index, mode in enumerate(("installed", "source", "source", "installed")):
        tree = tmp_path / str(index) / "tree"
        tree.mkdir(parents=True)
        with tarfile.open(fileobj=io.BytesIO(archive)) as snapshot:
            snapshot.extractall(tree, filter="data")
        report = _measure(tree, mode)
        observations.append(report)
        with capsys.disabled():
            print(
                f"I022_RESULT {mode}: {report['setup_seconds']}, "
                f"total {report['total_seconds']} s; {report['test_result']}",
                flush=True,
            )

    for other in observations[1:]:
        assert other["dependencies"] == observations[0]["dependencies"]
        assert other["tool_hashes"] == observations[0]["tool_hashes"]
    with capsys.disabled():
        print(
            f"I022_MATCH: {len(observations)} trials; dependency and source hashes agree"
        )


def _measure(tree: Path, mode: str) -> dict[str, object]:
    packages = [tree / "modules" / name for name in _OWNERS]
    projects = [
        tomllib.loads((package / "pyproject.toml").read_text())["project"]
        for package in packages
    ]
    internal = {project["name"] for project in projects}
    dependencies = sorted(
        {
            requirement
            for project in projects
            for requirement in project["dependencies"]
            if requirement.split("==")[0] not in internal
        }
    )
    expected = {
        f"forge_dev_tools.{file.stem}": hashlib.sha256(file.read_bytes()).hexdigest()
        for package in packages
        for file in (package / "src" / "forge_dev_tools").glob("*.py")
    }
    source_paths = [str(package / "src") for package in packages]
    base_env = {
        key: value
        for key, value in os.environ.items()
        if key not in {"PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV", "PYTEST_ADDOPTS"}
    }
    base_env["PIP_DISABLE_PIP_VERSION_CHECK"] = "1"
    env = dict(base_env)
    if mode == "source":
        env["PYTHONPATH"] = os.pathsep.join(source_paths)

    times = {}
    versions = {}
    test_result = ""
    for role in ("host", "dev"):
        started = time.monotonic()
        prefix = tree.parent / role
        venv.EnvBuilder(with_pip=True).create(prefix)
        python = prefix / "bin" / "python"
        requirements = (
            list(map(str, packages)) if mode == "installed" else dependencies.copy()
        )
        if role == "dev":
            requirements.append(str(tree))
        _run(python, ["-m", "pip", "install", *requirements], base_env)
        _run(python, ["-m", "pip", "check"], base_env)
        times[role] = round(time.monotonic() - started, 3)

        records = json.loads(
            _run(python, ["-m", "pip", "list", "--format=json"], base_env)
        )
        installed = {record["name"]: record["version"] for record in records}
        assert set(installed) & internal == (
            internal if mode == "installed" else set()
        )
        assert ("cbpf" in installed) == (role == "dev")
        versions[role] = {
            name: version
            for name, version in installed.items()
            if name not in internal
        }
        files = json.loads(
            _run(python, ["-c", _INSPECT, json.dumps(sorted(expected))], env)
        )
        assert {name: value[1] for name, value in files.items()} == expected
        for path, _ in files.values():
            if mode == "source":
                assert any(Path(path).is_relative_to(src) for src in source_paths)
            else:
                assert Path(path).is_relative_to(prefix)

        if role == "dev":
            # Use existing representative tests, not newly invented assertions.
            # Do not recursively execute this temporary experiment.
            tests = [
                str(_ROOT / "modules/build/tests" / name)
                for name in (
                    "test_runtime.py",
                    "test_qualification_environment.py",
                    "test_selection.py",
                )
            ]
            result = _run(python, ["-m", "pytest", "-q", *tests], env)
            test_result = result.strip().splitlines()[-1]

    return {
        "mode": mode,
        "setup_seconds": times,
        "total_seconds": round(sum(times.values()), 3),
        "dependencies": versions,
        "tool_hashes": expected,
        "test_result": test_result,
    }


def _run(python: Path, args: list[str], env: dict[str, str]) -> str:
    result = subprocess.run(
        [str(python), *args],
        cwd=_ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=180,
        check=False,
    )
    if result.returncode:
        pytest.fail(f"{args}: {result.stdout}")
    return result.stdout
