from pathlib import Path

import pytest

from forge_dev_tools.layout import discover_steps, documentation_root, step_name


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
