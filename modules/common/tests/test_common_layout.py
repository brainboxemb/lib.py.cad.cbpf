import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.layout import (
    discover_steps,
    documentation_root,
    package_name,
    revision_step,
    runtime_config,
    step_name,
)
from forge_dev_tools.layout import test_config_path as resolve_test_config_path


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
    config.write_text(config.read_text().replace("step0125", "step0126"))
    git("commit", "-am", "explicit next step")
    assert revision_step(tmp_path, "HEAD") == "step0126"
    assert revision_step(tmp_path, "HEAD^1") == "step0125"

    marker.write_text("step0126\n")
    config.write_text("schema: 1\nlayers: [static]\n")
    git("add", ".")
    git("commit", "-m", "restore the current milestone marker")
    assert revision_step(tmp_path, "HEAD") == revision_step(tmp_path, "HEAD^1")
    assert discover_steps(tmp_path) == {"step0126": tmp_path}


def test_runtime_configuration_preserves_historical_roles(tmp_path: Path) -> None:
    legacy = tmp_path / "runtime.yml"
    legacy.write_text(
        'image: example:v1\nsolidcraft_version: "1.0"\n'
        "solidcraft_allowed_paths: [/usr/share/fonts]\n"
        "solidcraft_path_policy: host\n"
        'mitcad: {image: example:v2, version: "2.0"}\n'
    )
    expected = runtime_config(tmp_path)
    assert expected == {
        "solidcraft": {
            "image": "example:v1",
            "version": "1.0",
            "allowed_paths": ["/usr/share/fonts"],
            "path_policy": "host",
        },
        "mitcad": {"image": "example:v2", "version": "2.0"},
    }
    ci = tmp_path / "ci.yml"
    ci.write_text(
        "schema: 1\nruntimes:\n"
        '  solidcraft: {image: "example:v1", version: "1.0", '
        "allowed_paths: [/usr/share/fonts], path_policy: host}\n"
        '  mitcad: {image: "example:v2", version: "2.0"}\n'
    )
    with pytest.raises(ValueError, match="Mixed central and legacy"):
        runtime_config(tmp_path)
    legacy.unlink()
    assert runtime_config(tmp_path) == expected
    ci.write_text("schema: 1\nruntimes: {}\n")
    with pytest.raises(ValueError, match="Invalid runtime mapping"):
        runtime_config(tmp_path)


def test_missing_runtime_pin_is_not_inferred(tmp_path: Path) -> None:
    (tmp_path / "ci.yml").write_text("schema: 1\n")
    with pytest.raises(FileNotFoundError):
        runtime_config(tmp_path)


@pytest.mark.parametrize("name", ["qualification.yml", "composition.yml"])
def test_test_configuration_has_one_authority(tmp_path: Path, name: str) -> None:
    current = tmp_path / "tests" / name
    legacy = tmp_path / name
    assert resolve_test_config_path(tmp_path, name) == current
    legacy.write_text("schema: 1\n")
    assert resolve_test_config_path(tmp_path, name) == legacy
    current.parent.mkdir()
    current.write_bytes(legacy.read_bytes())
    with pytest.raises(ValueError, match="Mixed current and historical"):
        resolve_test_config_path(tmp_path, name)
    legacy.unlink()
    assert resolve_test_config_path(tmp_path, name) == current
