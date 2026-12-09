import os
import sys
from pathlib import Path
from unittest.mock import Mock

import pytest

from forge_dev_tools import source_setup


def test_source_setup_uses_only_declared_external_dependencies(tmp_path, monkeypatch):
    common = _project(tmp_path, "common", ["PyYAML==6.0.2"])
    build = _project(
        tmp_path, "build", ["forge-dev-common==0.1.0", "PyYAML==6.0.2", "pytest==8.3.5"]
    )
    product = tmp_path / "product"
    github_env = tmp_path / "github-env"
    run = Mock()
    monkeypatch.setattr(source_setup.subprocess, "run", run)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "source_setup.py",
            "--product",
            str(product),
            "--github-env",
            str(github_env),
            str(common),
            str(build),
        ],
    )
    source_setup.main()
    run.assert_called_once_with(
        [
            sys.executable,
            "-I",
            "-m",
            "pip",
            "install",
            "PyYAML==6.0.2",
            "pytest==8.3.5",
            str(product.resolve()),
        ],
        check=True,
    )
    expected = os.pathsep.join(str(p / "src") for p in (common, build))
    assert github_env.read_text() == f"PYTHONPATH={expected}\n"


@pytest.mark.parametrize(
    ("dependency", "include_common", "message"),
    [
        ("forge-dev-common==0.1.0", False, "Missing local dependency"),
        ("forge-dev-common==0.2.0", True, "Incompatible local requirement"),
        ("forge-dev-common", True, "Incompatible local requirement"),
    ],
)
def test_source_setup_rejects_invalid_local_closure(
    tmp_path, dependency, include_common, message
):
    common = _project(tmp_path, "common", [])
    build = _project(tmp_path, "build", [dependency])
    packages = [common, build] if include_common else [build]
    with pytest.raises(ValueError, match=message):
        source_setup.external_requirements(packages)


def test_test_extras_are_explicit_and_use_declared_pins(tmp_path, monkeypatch):
    common = _project(tmp_path, "common", ["PyYAML==6.0.2"])
    with (common / "pyproject.toml").open("a", encoding="utf-8") as stream:
        stream.write(
            "\n[project.optional-dependencies]\n"
            'test = ["pytest==8.3.5"]\n'
            'other = ["unused==1.0"]\n'
        )
    assert source_setup.external_requirements([common]) == ["PyYAML==6.0.2"]
    assert source_setup.external_requirements([common], include_tests=True) == [
        "PyYAML==6.0.2",
        "pytest==8.3.5",
    ]
    run = Mock()
    monkeypatch.setattr(source_setup.subprocess, "run", run)
    monkeypatch.setattr(sys, "argv", ["source_setup.py", "--test", str(common)])
    source_setup.main()
    run.assert_called_once_with(
        [
            sys.executable,
            "-I",
            "-m",
            "pip",
            "install",
            "PyYAML==6.0.2",
            "pytest==8.3.5",
        ],
        check=True,
    )


def _project(root: Path, name: str, dependencies: list[str]) -> Path:
    folder = root / name
    (folder / "src").mkdir(parents=True)
    (folder / "pyproject.toml").write_text(
        f'[project]\nname = "forge-dev-{name}"\nversion = "0.1.0"\n'
        f"dependencies = {dependencies!r}\n",
        encoding="utf-8",
    )
    return folder
