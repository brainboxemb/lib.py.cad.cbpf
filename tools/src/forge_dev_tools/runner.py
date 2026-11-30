"""Run isolated step checks and retain actual evidence."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import venv
from pathlib import Path

from forge_dev_tools.selection import select


def main() -> None:
    """Run full qualification or explicitly selected exploratory checks."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--focus", action="store_true")
    args = parser.parse_args()
    root = Path.cwd()
    selected = select(root, args.branch, args.focus)
    source = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    for name, layers in selected.items():
        run_step(root, name, layers, source, args.branch, args.focus)


def run_step(
    root: Path, name: str, layers: list[str], source: str, branch: str, focus: bool
) -> None:
    """Build and test one independent step in isolated Python environments."""
    step = root / name
    output = root / "build" / name
    if output.exists():
        shutil.rmtree(output)
    tests = output / "tests"
    tests.mkdir(parents=True)
    status = dict.fromkeys(layers, "not_run")
    versions = ""
    with tempfile.TemporaryDirectory(prefix="forge-step-") as directory:
        try:
            python = _environment(Path(directory) / "dev")
            library = str(step / "cadlib")
            tools = str(root / "tools")
            engine = str(step / "engine")
            _run(python, "-m", "pip", "install", library, engine, tools)
            versions = subprocess.check_output(
                [str(python), "-m", "pip", "freeze"], text=True
            )
            clean = _environment(Path(directory) / "clean")
            _run(clean, "-m", "pip", "install", library, engine)
            library_only = _environment(Path(directory) / "library")
            _run(library_only, "-m", "pip", "install", "--no-deps", library)
            env = {
                **os.environ,
                "FORGE_CLEAN_PYTHON": str(clean),
                "FORGE_LIBRARY_PYTHON": str(library_only),
                "FORGE_EVIDENCE": str(output),
                "FORGE_STEP": str(step),
            }
            for layer in layers:
                status[layer] = "failed"
                if layer == "static":
                    paths = [
                        str(step),
                        str(root / "tools/src"),
                        str(root / "tools/tests"),
                    ]
                    _run(python, "-m", "ruff", "check", *paths)
                    _run(python, "-m", "ruff", "format", "--diff", *paths)
                    _run(
                        python,
                        "-m",
                        "mypy",
                        str(step / "cadlib/src"),
                        str(step / "engine/src"),
                        str(root / "tools/src"),
                    )
                    _run(
                        python,
                        "-m",
                        "pytest",
                        str(step / "tests/static"),
                        str(root / "tools/tests"),
                        f"--junitxml={tests / 'static.xml'}",
                        env=env,
                    )
                elif layer == "unit":
                    _run(
                        python,
                        "-m",
                        "pytest",
                        str(step / "tests/unit"),
                        "--cov=forge",
                        f"--cov-report=xml:{tests / 'coverage.xml'}",
                        f"--junitxml={tests / 'unit.xml'}",
                        env=env,
                    )
                elif layer == "integration":
                    _run(
                        python,
                        "-m",
                        "pytest",
                        str(step / "tests/integration/test_example.py"),
                        f"--junitxml={tests / 'integration.xml'}",
                        env=env,
                    )
                elif layer == "docs":
                    _run(
                        python,
                        "-m",
                        "forge_dev_tools.docs_cli",
                        str(step),
                        str(output / "docs"),
                        env=env,
                    )
                    _run(
                        python,
                        "-m",
                        "pytest",
                        str(step / "tests/integration/test_docs.py"),
                        f"--junitxml={tests / 'docs.xml'}",
                        env=env,
                    )
                status[layer] = "passed"
        finally:
            manifest = {
                "step": name,
                "source_sha": source,
                "branch": branch,
                "exploratory": focus,
                "gates": status,
                "python": sys.version.split()[0],
                "dependencies": versions.splitlines(),
                "artifacts": sorted(
                    str(path.relative_to(output))
                    for path in output.rglob("*")
                    if path.is_file()
                ),
            }
            (output / "manifest.json").write_text(
                json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
            )


def _environment(path: Path) -> Path:
    venv.EnvBuilder(with_pip=True).create(path)
    return path / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def _run(python: Path, *args: str, env: dict[str, str] | None = None) -> None:
    subprocess.run([str(python), *args], check=True, env=env)
