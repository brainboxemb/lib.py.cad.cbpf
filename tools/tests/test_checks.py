import json
import os
import sys
from pathlib import Path
from threading import Event, Thread

import pytest

from forge_dev_tools.checks import Check, CheckResult, CheckRunner
from forge_dev_tools.runner import _checks, _contract_scope, run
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
    assert result["bad"].duration_seconds > 0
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


def test_integration_discovers_modules_and_excludes_separate_docs_gate(tmp_path):
    step = tmp_path / "step0029"
    checks = _checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["integration", "docs"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    integration = next(check for check in checks if check.name == "integration")
    docs = next(check for check in checks if check.name == "api_validate")
    assert str(step / "tests/integration") in integration.command
    assert f"--ignore={step / 'tests/integration/test_docs.py'}" in integration.command
    assert str(step / "tests/integration/test_docs.py") in docs.command
    assert str(step / "tests/integration/test_example.py") not in integration.command


def test_independent_read_only_check_can_overlap(tmp_path, monkeypatch):
    running = Event()
    release = Event()
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        if check.name == "architecture":
            running.set()
            assert release.wait(5), "Foreground check never started"
            return CheckResult("failed")
        assert running.wait(5), "Architecture check never started"
        release.set()
        return CheckResult("passed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(
        [
            Check("architecture", "static", (), overlap=True),
            Check("backend", "backend", ()),
            Check("dependent", "docs", (), ("architecture",)),
        ]
    )
    assert list(result) == ["architecture", "backend", "dependent"]
    assert result["architecture"].status == "failed"
    assert result["backend"].status == "passed"
    assert result["dependent"].status == "blocked"


def test_fail_fast_never_overlaps(tmp_path, monkeypatch):
    runner = CheckRunner("fail-fast", tmp_path, dict(os.environ))
    calls = []

    def execute(check):
        calls.append(check.name)
        return CheckResult("failed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(
        [
            Check("architecture", "static", (), overlap=True),
            Check("backend", "backend", ()),
        ]
    )
    assert calls == ["architecture"]
    assert result["backend"].status == "not_run"


def test_invalid_graph_does_not_launch_background_check(tmp_path, monkeypatch):
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        pytest.fail(f"Invalid graph launched {check.name}")

    monkeypatch.setattr(runner, "_execute", execute)
    with pytest.raises(ValueError, match="Invalid check graph"):
        runner.run(
            [
                Check("architecture", "static", (), overlap=True),
                Check("backend", "backend", (), ("missing",)),
            ]
        )


def test_check_output_is_visible_before_process_exits(tmp_path, monkeypatch):
    """Prove console and retained log are updated while the child is alive."""
    release = tmp_path / "release"
    ready = Event()
    messages = []
    results = []

    def observe(*args, **kwargs):
        message = str(args[0])
        messages.append(message)
        if message == "[backend] native progress\n":
            ready.set()

    monkeypatch.setattr("builtins.print", observe)
    script = (
        "import pathlib, sys, time\n"
        "print('native progress')\n"
        f"release = pathlib.Path({str(release)!r})\n"
        "deadline = time.monotonic() + 10\n"
        "while not release.exists() and time.monotonic() < deadline:\n"
        "    time.sleep(0.01)\n"
        "assert release.exists()\n"
        "print('native diagnostic', file=sys.stderr)\n"
        "raise SystemExit(4)\n"
    )
    runner = CheckRunner("fail-fast", tmp_path, dict(os.environ))
    check = Check("backend", "backend", (sys.executable, "-c", script))
    thread = Thread(target=lambda: results.append(runner.run([check])))
    thread.start()
    try:
        assert ready.wait(5), "Console output was not streamed"
        assert thread.is_alive()
        assert "native progress\n" in (tmp_path / "backend.log").read_text()
    finally:
        release.touch()
        thread.join(12)
    assert not thread.is_alive()
    assert results[0]["backend"].status == "failed"
    assert results[0]["backend"].reason == "Exit status 4"
    assert "[backend] native diagnostic\n" in messages
    assert any(line.startswith("Finished backend: failed (") for line in messages)
    assert "native diagnostic\n" in (tmp_path / "backend.log").read_text()


def test_docs_only_is_source_only_and_never_initializes_runtime(tmp_path):
    step = tmp_path / "step0080"
    checks = _checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["docs"],
        tmp_path / "dev",
        tmp_path / "clean",
        "fail-fast",
        tmp_path / "runtime",
        complete_docs=False,
    )
    assert [check.name for check in checks] == ["api_preflight"]


def test_docs_preflight_blocks_native_and_preserves_full_evidence_gate(
    tmp_path, monkeypatch
):
    step = tmp_path / "step0080"
    contract = step / "tests/integration/test_docs_contract.py"
    contract.parent.mkdir(parents=True)
    contract.touch()
    checks = _checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static", "unit", "integration", "docs", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
    )
    names = [check.name for check in checks]
    assert names.index("api_preflight") < names.index("dev_env")
    assert names.index("api_contract") < names.index("runtime_health")
    assert names.index("api_generate") > names.index("backend")
    assert names.index("api_validate") > names.index("api_generate")
    runner = CheckRunner("continue-on-error", tmp_path, dict(os.environ))

    def execute(check):
        return CheckResult("failed" if check.name == "api_preflight" else "passed")

    monkeypatch.setattr(runner, "_execute", execute)
    result = runner.run(checks)
    assert result["runtime_health"].status == "blocked"
    assert result["backend"].status == "blocked"
    assert result["api_validate"].status == "blocked"
    assert result["unit"].status == "passed"


def test_contract_scope_is_active_for_new_snapshot_and_full_for_tooling(
    tmp_path, monkeypatch
):
    selected = RunSelection(
        {"step0080": ["static"]}, "fail-fast", "explicit", "qualification"
    )

    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    base = "a" * 40

    def changed(paths):
        def git(args, **kwargs):
            if args[1] == "rev-list":
                return f"head {base} branch"
            assert args == ["git", "diff", "--name-only", base, "HEAD"]
            return paths

        monkeypatch.setattr("forge_dev_tools.runner.subprocess.check_output", git)

    changed("step0080/src/forge/example.py\nbuild.yml\nci.yml\n")
    assert _contract_scope(tmp_path, selected) == "active"
    changed("tools/src/forge_dev_tools/runner.py\n")
    assert _contract_scope(tmp_path, selected) == "all"
    changed("step0079/src/forge/example.py\n")
    assert _contract_scope(tmp_path, selected) == "all"
    regression = RunSelection(
        {"step0079": ["static"], "step0080": ["static"]},
        "continue-on-error",
        "explicit",
        "all-steps",
    )
    assert _contract_scope(tmp_path, regression) == "active"


def test_contract_scope_requires_proven_comparison_base(tmp_path, monkeypatch):
    selected = RunSelection(
        {"step0080": ["static"]}, "fail-fast", "explicit", "qualification"
    )
    monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    assert _contract_scope(tmp_path, selected) == "all"
    base, head = "a" * 40, "b" * 40
    event = tmp_path / "event.json"
    event.write_text(json.dumps({"before": base, "after": head}))
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    monkeypatch.setenv("GITHUB_REF_NAME", "dev")
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))

    def git(args, **kwargs):
        if args[1] == "rev-parse":
            return head
        assert args == ["git", "diff", "--name-only", base, "HEAD"]
        return "step0080/src/forge/example.py\n"

    monkeypatch.setattr("forge_dev_tools.runner.subprocess.check_output", git)
    assert _contract_scope(tmp_path, selected) == "active"
    event.write_text(json.dumps({"before": base, "after": "wrong"}))
    assert _contract_scope(tmp_path, selected) == "all"


@pytest.mark.parametrize("scope", ["active", "all"])
def test_static_inventory_separates_api_and_tooling_without_overlap(tmp_path, scope):
    for name in ("step0079", "step0080"):
        (tmp_path / name / "api/modeling").mkdir(parents=True)
    (tmp_path / "step0000").mkdir()
    step = tmp_path / "step0080"
    checks = _checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static", "backend"],
        tmp_path / "dev",
        tmp_path / "clean",
        "continue-on-error",
        tmp_path / "runtime",
        contract_scope=scope,
    )
    by_name = {check.name: check for check in checks}
    assert str(step / "tests/static") in by_name["architecture"].command
    assert str(tmp_path / "tools/tests") not in by_name["architecture"].command
    module = tmp_path / "tools/tests/test_api_contracts.py"
    assert f"--ignore={module}" in by_name["tooling_tests"].command
    active = by_name["active_api_contract"]
    assert f"{module}::test_real_contracts_and_bindings[step0080]" in active.command
    assert active.layer == "static"
    assert not active.overlap
    assert {"active_api_contract", "architecture", "tooling_tests"} <= set(
        by_name["runtime_health"].needs
    )
    if scope == "all":
        historical = by_name["historical_api_contracts"]
        assert historical.overlap
        assert historical.layer == "static"
        assert (
            f"{module}::test_real_contracts_and_bindings[step0079]"
            in historical.command
        )
        assert not any("[step0080]" in arg for arg in historical.command)
        assert "historical_api_contracts" not in by_name["runtime_health"].needs
    else:
        assert "historical_api_contracts" not in by_name


def test_historical_api_check_retains_owners_when_active_has_no_contract(tmp_path):
    (tmp_path / "step0001/api/modeling").mkdir(parents=True)
    step = tmp_path / "step0002"
    step.mkdir()
    checks = _checks(
        tmp_path,
        step,
        tmp_path / "output",
        ["static"],
        tmp_path / "dev",
        tmp_path / "clean",
        "fail-fast",
        tmp_path / "runtime",
        contract_scope="all",
    )
    by_name = {check.name: check for check in checks}
    assert "active_api_contract" not in by_name
    assert any(
        "[step0001]" in arg for arg in by_name["historical_api_contracts"].command
    )
