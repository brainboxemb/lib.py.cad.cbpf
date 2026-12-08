import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.layout import (
    advances_step,
    discover_steps,
    documentation_root,
    package_name,
    revision_step,
    step_name,
)


def test_active_and_legacy_layout(tmp_path: Path) -> None:
    assert discover_steps(tmp_path) == {}
    legacy = tmp_path / "step0001"
    legacy.mkdir()
    (legacy / "pyproject.toml").touch()
    assert discover_steps(tmp_path) == {"step0001": legacy}
    (tmp_path / "step.txt").write_text("step0002")
    (tmp_path / "pyproject.toml").touch()
    with pytest.raises(ValueError, match="Mixed active and legacy"):
        discover_steps(tmp_path)
    (legacy / "pyproject.toml").unlink()
    assert discover_steps(tmp_path) == {"step0002": tmp_path}
    assert step_name(tmp_path) == "step0002"


def test_documentation_authority_is_exclusive(tmp_path: Path) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    assert documentation_root(tmp_path) == docs
    (docs / "dhf").mkdir()
    assert documentation_root(tmp_path) == docs / "dhf"
    (docs / "specifications").mkdir()
    with pytest.raises(ValueError, match="Mixed DHF"):
        documentation_root(tmp_path)


def test_package_namespace_is_revision_bound(tmp_path: Path) -> None:
    legacy = tmp_path / "src/forge"
    legacy.mkdir(parents=True)
    assert package_name(tmp_path) == "forge"
    current = tmp_path / "src/cbpf"
    current.mkdir()
    with pytest.raises(ValueError, match="Mixed CBPF and historical Forge"):
        package_name(tmp_path)
    legacy.rmdir()
    assert package_name(tmp_path) == "cbpf"


def test_active_ci_is_sufficient(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0125\nsteps: {step0125: [static]}\n"
    )
    assert discover_steps(tmp_path) == {"step0125": tmp_path}
    assert step_name(tmp_path) == "step0125"
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nactive_step: step0125\nsteps: {step0126: [static]}\n"
    )
    with pytest.raises(ValueError, match="exactly its milestone"):
        discover_steps(tmp_path)


def test_removing_legacy_marker_does_not_offer_new_step(tmp_path: Path) -> None:
    def git(*args: str) -> str:
        return subprocess.check_output(["git", *args], cwd=tmp_path, text=True).strip()

    git("init", "-b", "dev")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    marker = tmp_path / "step.txt"
    marker.write_text("step0125\n")
    (tmp_path / "pyproject.toml").touch()
    config = tmp_path / "ci.yml"
    config.write_text("schema: 1\nactive_step: step0125\nsteps: {step0125: [static]}\n")
    git("add", ".")
    git("commit", "-m", "accepted old layout")
    marker.unlink()
    git("add", "-A")
    git("commit", "-m", "ordinary layout migration")
    assert revision_step(tmp_path, "HEAD") == revision_step(tmp_path, "HEAD^1")
    assert not advances_step(tmp_path, "HEAD")
    config.write_text(config.read_text().replace("step0125", "step0126"))
    git("commit", "-am", "explicit next step")
    assert revision_step(tmp_path, "HEAD") == "step0126"
    assert revision_step(tmp_path, "HEAD^1") == "step0125"

    assert advances_step(tmp_path, "HEAD")
    config.write_text(config.read_text().replace("step0126", "step0125"))
    git("commit", "-am", "revert milestone")
    assert revision_step(tmp_path, "HEAD") == "step0125"
    assert not advances_step(tmp_path, "HEAD")
