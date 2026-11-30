from pathlib import Path

import pytest

from forge_dev_tools.selection import select


def test_selection(tmp_path: Path) -> None:
    owner = tmp_path / "step0001/cadlib"
    owner.mkdir(parents=True)
    (owner / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nsteps: {step0001: [static, unit]}\n", encoding="utf-8"
    )
    override = tmp_path / "build.yml"
    override.write_text(
        "schema: 1\nbranch: issue/3\nsteps: [step0001]\nlayers: [unit]\n",
        encoding="utf-8",
    )
    assert select(tmp_path, "issue/3", True) == {"step0001": ["unit"]}
    assert select(tmp_path, "issue/3", False) == {"step0001": ["static", "unit"]}
    assert select(tmp_path, "dev", True) == {"step0001": ["static", "unit"]}
    with pytest.raises(ValueError):
        select(tmp_path, "issue/4", True)
    override.write_text(
        "schema: 1\nbranch: issue/3\nsteps: [step0001]\nlayers: [unit, unit]\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        select(tmp_path, "issue/3", True)
