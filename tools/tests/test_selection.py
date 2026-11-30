from pathlib import Path

import pytest

from forge_dev_tools.selection import select


def test_selection(tmp_path: Path) -> None:
    for name in ("step0001", "step0002"):
        owner = tmp_path / name
        owner.mkdir()
        (owner / "pyproject.toml").touch()
    (tmp_path / "ci.yml").write_text(
        "schema: 1\nrun_strategy: continue-on-error\n"
        "steps: {step0001: [static, unit], step0002: [unit]}\n",
        encoding="utf-8",
    )
    override = tmp_path / "build.yml"
    override.write_text(
        "schema: 1\nbranch: issue/3\nsteps: [step0001]\nlayers: [unit]\n"
        "run_strategy: fail-fast\n",
        encoding="utf-8",
    )
    full = {"step0001": ["static", "unit"], "step0002": ["unit"]}
    focused = select(tmp_path, "issue/3", True)
    assert focused.steps == {"step0001": ["unit"]}
    assert focused.strategy == "fail-fast"
    assert focused.strategy_source == "build.yml"
    normal = select(tmp_path, "issue/3", False)
    assert normal.steps == full
    assert normal.strategy == "fail-fast"
    permanent = select(tmp_path, "dev", False)
    assert permanent.steps == full
    assert permanent.strategy == "continue-on-error"
    regression = select(tmp_path, "issue/4", False, all_steps=True)
    assert regression.steps == full
    assert regression.strategy == "continue-on-error"
    assert regression.mode == "all-steps"
    explicit = select(tmp_path, "issue/3", True, strategy="continue-on-error")
    assert explicit.strategy_source == "explicit"
    assert explicit.strategy == "continue-on-error"
    with pytest.raises(ValueError):
        select(tmp_path, "issue/4", True)
    override.write_text(
        "schema: 1\nbranch: issue/3\nsteps: [step0001]\nlayers: [unit, unit]\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        select(tmp_path, "issue/3", True)
    with pytest.raises(ValueError):
        select(tmp_path, "dev", False, strategy="invalid")
    (tmp_path / "step0002/pyproject.toml").unlink()
    with pytest.raises(ValueError, match="Step owner mismatch"):
        select(tmp_path, "dev", False)


def test_active_step_is_complete_qualification(tmp_path: Path) -> None:
    for name in ("step0001", "step0012"):
        owner = tmp_path / name
        owner.mkdir()
        (owner / "pyproject.toml").touch()
    config = tmp_path / "ci.yml"
    content = "schema: 1\nsteps: {step0001: [unit], step0012: [static, unit, docs]}\n"
    config.write_text(content, encoding="utf-8")
    active = select(tmp_path, "issue/69", False, active_step=True)
    assert active.steps == {"step0012": ["static", "unit", "docs"]}
    assert active.mode == "qualification"
    assert active.scope == "active-step"
    config.write_text(content + "active_step: step0001\n", encoding="utf-8")
    assert select(tmp_path, "dev", False, active_step=True).steps == {
        "step0001": ["unit"]
    }
    assert len(select(tmp_path, "dev", False, all_steps=True).steps) == 2
    assert len(select(tmp_path, "dev", False).steps) == 2
    with pytest.raises(ValueError, match="cannot be combined"):
        select(tmp_path, "dev", False, active_step=True, all_steps=True)
    config.write_text(content + "active_step: step9999\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Unknown active step"):
        select(tmp_path, "dev", False, active_step=True)
