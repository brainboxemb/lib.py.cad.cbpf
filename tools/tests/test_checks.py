import json
import os
import sys
from pathlib import Path

import pytest

from forge_dev_tools.checks import Check, CheckRunner
from forge_dev_tools.runner import run
from forge_dev_tools.selection import RunSelection


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_check_failure_strategy(tmp_path: Path, strategy: str) -> None:
    fail = (sys.executable, "-c", "raise SystemExit(4)")
    succeed = (sys.executable, "-c", "print('independent evidence')")
    checks = [
        Check("bad", "static", fail),
        Check("dependent", "unit", succeed, ("bad",)),
        Check("independent", "docs", succeed),
    ]
    runner = CheckRunner(strategy, tmp_path, dict(os.environ))
    result = runner.run(checks)
    assert result["bad"].status == "failed"
    assert (tmp_path / "bad.log").exists()
    if strategy == "fail-fast":
        assert result["dependent"].status == "not_run"
        assert result["independent"].status == "not_run"
    else:
        assert result["dependent"].status == "blocked"
        assert "bad" in result["dependent"].reason
        assert result["independent"].status == "passed"
        assert "independent evidence" in (tmp_path / "independent.log").read_text(
            encoding="utf-8"
        )


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_step_failure_strategy(tmp_path, monkeypatch, strategy):
    calls = []

    def step(root, name, layers, selection, source, branch, stopped, runtime_cache):
        calls.append((name, stopped))
        status = "not_run" if stopped else "failed" if name == "step0001" else "passed"
        return {"step": name, "layer_status": {"unit": status}, "result": status}

    monkeypatch.setattr("forge_dev_tools.runner.run_step", step)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    selection = RunSelection(
        {"step0001": ["unit"], "step0002": ["unit"]},
        strategy,
        "explicit",
        "all-steps",
    )
    assert not run(tmp_path, selection, "test-sha", "dev")
    assert calls == [("step0001", False), ("step0002", strategy == "fail-fast")]
    summary = json.loads(
        (tmp_path / "build/regression-summary.json").read_text(encoding="utf-8")
    )
    assert summary["result"] == "failed"
    assert summary["steps"][1]["result"] == (
        "not_run" if strategy == "fail-fast" else "passed"
    )
